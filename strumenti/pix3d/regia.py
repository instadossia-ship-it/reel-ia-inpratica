"""Regia di un reel 3D: basta descrivere scene, testi e tracce di Pix; al resto (tagli, zoom, testi, pillola, finale) pensa questa classe.
Esempi completi: reel_2027_01_02.py e reel_2027_01_03.py."""
import sys
from montaggio import *

class Reel:
    """S: inizio delle scene + durata finale (6 scene: gancio, 4 centrali, finale). sfondi: nome dello sfondo per scena.
    contenuto(i, t): immagine 896x550 per lo schermo o la finestra della scena i.
    testi: {0: [righe del gancio], 1..4: (etichetta, [2 righe], frase)}. quiz: (t, lettera, risposta breve).
    tracce: dict con x, s, yaw, tilt, look, bersaglio (pixel dello schermo 896x550), dx, sx = liste [(t, valore, durata)]. In dx/sx "IND" = indica il bersaglio.
    espr, salti come in montaggio. dietro/davanti(f, t): disegni extra prima/dopo Pix."""
    def __init__(R, S, sfondi, contenuto, testi, quiz, tracce, espr, salti, dietro=None, davanti=None, cappello=False, terra=1560, gancio_n=88, suoni=None):
        R.S, R.sfondi, R.contenuto, R.T, R.quiz, R.K, R.espr, R.salti, R.dietro, R.davanti, R.cappello, R.terra, R.gn, R._suoni = S, sfondi, contenuto, testi, quiz, tracce, espr, salti, dietro, davanti, cappello, terra, gancio_n, suoni
        R.DUR = S[-1]; R.cambi = [S[i] for i in range(1, len(S) - 1) if sfondi[i] != sfondi[i - 1]]
        for c in R.cambi:       # su un cambio di ambiente la posa salta esattamente sul taglio
            for k in ("x", "s", "yaw", "tilt", "look", "dx", "sx"): R.K[k] = [(q[0] - .0011, q[1], .001) if abs(q[0] - c) < 1e-6 else q for q in R.K[k]]
    def i(R, t): return max(k for k in range(len(R.S) - 1) if R.S[k] <= t + 1e-9)
    def posa(R, t):
        K = R.K; x, s, yaw, tilt = (traccia(K[k], t) for k in ("x", "s", "yaw", "tilt")); look = traccia(K["look"], t); alto, sq = salto(t, R.salti)
        for q in K.get("passi", []):                       # (t, durata, n) : passetti mentre cammina
            p = prog(t, q[0], q[1])
            if 0 < p < 1: alto += 44 * abs(math.sin(p * math.pi * q[2])) * math.sin(math.pi * p) ** .5
        for a, b, amp, fr in K.get("dondola", []): tilt += amp * math.sin((t - a) * fr) * prog(t, a, .25) * (1 - prog(t, b - .3, .3))
        x0, y0 = sfondo(R.sfondi[R.i(t)])[1]["schermo"][:2]; tg = traccia(K["bersaglio"], t); px = (x0 + tg[0], y0 + tg[1]); arg = {}
        for n, l in (("dx", 1), ("sx", -1)):
            ind, dito = punta((x, R.terra, s), px, l, yaw); val = lambda v: ind if isinstance(v, str) and v == "IND" else mano(v, l) if isinstance(v, str) else np.array(v, float)
            h = traccia([(q[0], val(q[1])) + tuple(q[2:]) for q in K[n]], t); cur = [q for q in K[n] if q[0] <= t + 1e-9] or K[n][:1]; nxt = [q for q in K[n] if q[0] > t]
            for t0, _, d in R.salti: h = h + [0, 0, settle(t, t0 + d + (.03 if l < 0 else 0), -.2, 2.4, 6)]
            for a, b, amp, fr in K.get("saluta_" + n, []): h = h + np.array([amp * math.sin((t - a) * fr), 0, amp * .25 * math.cos((t - a) * fr)]) * prog(t, a, .2) * (1 - prog(t, b - .2, .2))
            arg[n] = h; arg["dito_" + n] = dito if isinstance(cur[-1][1], str) and cur[-1][1] == "IND" and t > cur[-1][0] + .5 * (cur[-1][2] if len(cur[-1]) > 2 else .4) else None
        e, ap = viso(R.espr, t); return dict(x=x, terra=R.terra, s=s, alto=alto, sq=sq * respiro(t), yaw=yaw, tilt=tilt, look=tuple(look), espr=e, ap=ap, cappello=R.cappello, **arg)
    def base(R, t):
        i = R.i(t); c = R.contenuto(i, t); lum = None
        if isinstance(c, tuple): c, lum = c
        f = scena(R.sfondi[i], c)
        if R.sfondi[i].startswith("finestra"): riflesso(f, c)
        if lum is not None: f = illumina(f, lum)
        if R.dietro: R.dietro(f, t)
        pix(f, t, **R.posa(t))
        if R.davanti: R.davanti(f, t)
        tagli = [0] + R.cambi + [R.DUR]; k = max(j for j in range(len(tagli) - 1) if tagli[j] <= t + 1e-9); z = 1 + .03 * prog(t, tagli[k], tagli[k + 1] - tagli[k]) + .05 * (1 - eo(prog(t, tagli[k], .4)))
        f = zoom(f, z); buio_in_alto(f, 640, .5)
        for c_ in R.cambi:
            d = .13
            if abs(t - c_) < d: q = abs(t - c_) / d; f = cv2.convertScaleAbs(cv2.blur(f, (int(150 * (1 - q)) | 1, 1)), alpha=1, beta=46 * (1 - q))
        return f
    def testi(R, f, t, TT=False):
        i, S, n = R.i(t), R.S, len(R.S) - 2
        if i == 0: testo(f, R.T[0], 300 if len(R.T[0]) < 3 else 236, R.gn, t, -.2, S[1] - .08)
        elif i < n:
            et, ti, fr = R.T[i]; a1 = S[i + 1] - .02; barra(f, 248, n - 1, i - 1, prog(t, S[i], S[i + 1] - S[i]))
            testo(f, [et], 266, 32, t, S[i] + .05, a1, 900, LIME); testo(f, ti, 308, 78 if max(font(78).getlength(r.replace("*", "")) for r in ti) < 960 else 68, t, S[i] + .15, a1); testo(f, [fr], 494, 36, t, S[i] + .8, a1, 700, "#E4E6F4")
            q, l, r = R.quiz
            if S[i] <= q < S[i + 1] and not TT: pillola(f, "RISPOSTA DEL QUIZ: " + l, 108, 40, t, q, a1); testo(f, [r], 186, 36, t, q + .2, a1, 800)
        else: testo(f, ["Hai una domanda", "*sull'IA?*"], 212, 106, t, S[n] + .05); testo(f, ["Scrivila nei commenti: ti rispondo io!"], 470, 46, t, S[n] + .65, 1e9, 800, "#F0F1FA")
        testo(f, ["@ia.in.pratica" if TT else "@ia.inpratica"], 1712, 40, max(t, 1), 0, 1e9, 800, "#D9DBEA"); return f
    def fotogramma(R, t): return R.testi(R.base(t), t)
    def suoni(R):
        s = Suoni(R.DUR)
        for c in R.cambi: s.soffio(c - .2, .16, .42)
        for i in range(1, len(R.S) - 2): s.soffio(R.S[i] - .05, .06, .3)
        for t0, h, d in R.salti: s.pop(t0, .10, 420); s.tonfo(t0 + d, min(.32, .12 + h / 900))
        for q in R.K.get("passi", []):
            for k in range(q[2]): s.tonfo(q[0] + q[1] * (k + 1) / q[2], .15)
        s.campana(R.quiz[0], g=.09)
        if R._suoni: R._suoni(s)
        return s
    def controlla(R):
        """controllo automatico delle pose: scatti di posizione, rotazione e mani fuori dai tagli"""
        prec = None
        for k in range(int(R.DUR * FPS)):
            t = k / FPS; p = R.posa(t); v = np.array([p["x"], p["alto"], p["yaw"] * 4, math.degrees(p["tilt"]) * 6]); h = np.concatenate([p["dx"], p["sx"]])
            if prec is not None and not any(abs(t - c) < .05 for c in R.cambi):
                if np.abs(v - prec[0]).max() > 62 or np.abs(h - prec[1]).max() > .95: print(f"SCATTO? fotogramma {k} t={t:.2f}", np.round(v - prec[0]), np.round(h - prec[1], 2))
            prec = (v, h)
    def main(R):
        a = sys.argv[1:]
        if a[0] == "--prev": anteprima(R.fotogramma, [float(x) for x in a[1:]], "/tmp/k/r3d.jpg")
        elif a[0] == "--controlla": R.controlla()
        elif a[0] == "--doppio": esporta_doppio(R.base, R.testi, R.DUR, a[1], a[2], R.suoni())

# ---------- disegni comuni per gli schermi (896x550) ----------
CW, CH = 896, 550
def fondo_schermo(c1=(58, 26, 14), c2=(92, 44, 30), griglia=(82, 44, 32)):
    k = ("fs", c1, c2)
    if k not in _tt:
        v = np.linspace(0, 1, CH)[:, None, None]; b = (np.array(c1) * (1 - v) + np.array(c2) * v).repeat(CW, 1).astype(np.uint8).copy()
        for x in range(0, CW, 56): cv2.line(b, (x, 0), (x, CH), griglia, 1)
        for y in range(0, CH, 55): cv2.line(b, (0, y), (CW, y), griglia, 1)
        _tt[k] = b
    return _tt[k].copy()
_tt = {}
def etic(f, s, x, y, n, a=1., col=BIANCO, peso=800, sc=1.):
    if a > .01: b = scala(blocco([s], n, peso, col), sc); sopra(f, b, x - b.shape[1] / 2, y - (20 + n * .65) * sc, a)
class Disegno:
    """with Disegno(f) as c: si disegna con cairo sopra l'immagine BGR f"""
    def __init__(s, f): s.f = f
    def __enter__(s): s.s, c = tela(s.f.shape[1], s.f.shape[0]); c.set_line_cap(1); c.set_line_join(1); return c
    def __exit__(s, *a): sopra(s.f, arr(s.s), 0, 0)
def col(c, h, a=1.): c.set_source_rgba(*rgb(h), a)
def rett(c, x, y, w, h, r):
    c.new_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2); c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()
def ovale(c, x, y, rx, ry): c.new_path(); c.save(); c.translate(x, y); c.scale(max(rx, .01), max(ry, .01)); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
def cuore(c, x, y, s): c.new_path(); c.move_to(x, y + .9 * s); c.curve_to(x - 1.7 * s, y - .25 * s, x - .75 * s, y - 1.25 * s, x, y - .45 * s); c.curve_to(x + .75 * s, y - 1.25 * s, x + 1.7 * s, y - .25 * s, x, y + .9 * s); c.close_path()

def tramonto(t, alba=False, seme=2, w=CW, h=CH):
    """cielo al tramonto (o all'alba) con sole, nuvole a strati che scorrono, uccelli che planano e citta' in controluce"""
    k = ("tram", alba, seme)
    if k not in _tt:
        g = np.linspace(0, 1, h)[:, None, None]; A, B, C = ((np.array(q) for q in (((150, 92, 78), (150, 150, 240), (120, 205, 255)) if not alba else ((205, 150, 96), (205, 190, 235), (150, 215, 255)))))
        sky = np.where(g < .55, A * (1 - g / .55) + B * g / .55, B * (1 - (g - .55) / .45) + C * (g - .55) / .45).repeat(w, 1); n = np.random.default_rng(seme); nu = []
        for i in range(3):      # rumore frattale per le nuvole, ciclico in orizzontale
            z = np.zeros((h, w * 2), np.float32)
            for o in range(5): s_ = 2 ** o; q = n.random((3 * s_ + 1, 3 * s_)).astype(np.float32); q = np.hstack([q, q[:, :1]]); z += cv2.resize(q, (w * 2, h), interpolation=cv2.INTER_CUBIC) / (1.7 ** o)
            z = (z - z.min()) / (z.max() - z.min()); y = np.linspace(0, 1, h)[:, None]; band = np.exp(-((y - (.2 + .19 * i)) / .13) ** 2); nu.append(np.clip((z * band - .34) * 2.1, 0, 1).astype(np.float32)); nu[-1] = cv2.GaussianBlur(nu[-1], (0, 0), 5)
        r = random.Random(seme); cit = np.zeros((h, w), np.float32); x = -10
        while x < w: b = r.randint(38, 90); hh = r.randint(50, 165); cit[h - hh:, max(0, x):x + b] = 1; x += b + r.randint(-6, 6)
        luci = [(r.randrange(w), r.randrange(h - 120, h - 8)) for _ in range(140)]; cit = cv2.GaussianBlur(cit, (0, 0), .9); _tt[k] = (sky.astype(np.float32), nu, cit, [q for q in luci if cit[q[1], q[0]] > .95])
    sky, nu, cit, luci = _tt[k]; f = sky.copy(); sx, sy = w * .30, h * (.60 - (.012 * t if alba else -.006 * t)); yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); d = np.hypot(xx - sx, yy - sy)
    f += np.exp(-(d / (150 if alba else 210))[..., None] ** 1.3) * np.array([40, 95, 140]) * (.55 if alba else 1) + np.clip((44 - d) / 2, 0, 1)[..., None] * np.array([120, 90, 60])
    for i, m in enumerate(nu):
        q = np.roll(m, -int((9 + 7 * i) * t) % (2 * w), 1)[:, :w][..., None] * .8; caldo = np.exp(-d / 330)[..., None]; f = f * (1 - q) + (np.array([190, 170, 235]) * (1 - caldo) + np.array([170, 215, 255]) * caldo) * q
    f = f * (1 - cit[..., None]) + np.array([92, 58, 74]) * cit[..., None]; f = f.clip(0, 255).astype(np.uint8)
    for x, y in luci: cv2.rectangle(f, (x, y), (x + 3, y + 4), (120, 200, 250), -1)
    for i in range(5):          # uccelli: battono le ali a gruppi e poi planano
        u = t * 26 + i * 47; x = (u * 1.5 + 120 * i) % (w + 160) - 80; y = 95 + 24 * i + 10 * math.sin(t * .8 + i); ba = math.sin(t * 9 + i * 1.7) * (.35 + .65 * max(0, math.sin(t * .9 + i))); s_ = 9 + 2 * (i % 3)
        for l in (-1, 1): p = np.array([[x, y], [x + l * s_ * .6, y - s_ * (.25 + .55 * ba)], [x + l * s_ * 1.5, y - s_ * (.05 + .8 * ba) + 3]]); cv2.polylines(f, [np.round(p * 8).astype(np.int32)], False, (70, 44, 58), 2, cv2.LINE_AA, 3)
    return f

def gufo(c, x, y, s, t=0., amore=0., testa=0., tinta=1.):
    """gufetto originale: respira, gira la testa (testa -1..1), sbatte gli occhi; amore 0-1 = occhi a cuore. (x, y) = zampe, s = scala (altezza circa 200)"""
    k = lambda h: tuple(v * tinta for v in rgb(h)); br = 1 + .018 * math.sin(t * 2.3); c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgb(*k("#6B4630")); ovale(c, 0, -10, 26, 26); c.fill(); c.save(); c.scale(br, 1)                  # coda
    for l in (-1, 1): c.save(); c.scale(l, 1); c.new_path(); c.move_to(52, -118); c.curve_to(92, -96, 84, -34, 44, -14); c.curve_to(34, -50, 36, -90, 52, -118); c.close_path(); c.set_source_rgb(*k("#7C5237")); c.fill(); c.restore()
    c.new_path(); c.move_to(-58, -110); c.curve_to(-70, -30, -40, 0, 0, 0); c.curve_to(40, 0, 70, -30, 58, -110); c.close_path(); c.set_source_rgb(*k("#A1714A")); c.fill(); ovale(c, 0, -46, 40, 42); c.set_source_rgb(*k("#F0D9B5")); c.fill(); c.set_source_rgb(*k("#C99B6B")); c.set_line_width(4)
    for r_ in range(3):
        for q in ((-1, 0, 1) if r_ != 1 else (-.5, .5)): xx = q * 17; yy = -66 + r_ * 18; c.new_path(); c.arc(xx, yy, 7, .15 * math.pi, .85 * math.pi); c.stroke()
    c.restore(); hx = testa * 13; c.set_source_rgb(*k("#A1714A"))
    for l in (-1, 1): c.new_path(); c.move_to(hx * .5 + l * 26, -176); c.line_to(hx * .5 + l * 58, -206); c.line_to(hx * .5 + l * 62, -160); c.close_path(); c.fill()
    ovale(c, hx * .4, -134, 70, 56); c.fill(); chi = any(abs((t % 3.7) - q) < .07 for q in (1.2, 2.9)) and amore < .5
    for l in (-1, 1):
        ex = hx + l * 29; ovale(c, ex, -134, 31, 32); c.set_source_rgb(*k("#F0D9B5")); c.fill()
        if chi: c.set_source_rgb(*k("#2A1B14")); c.set_line_width(5); c.new_path(); c.arc(ex, -140, 14, .15 * math.pi, .85 * math.pi); c.stroke(); continue
        ovale(c, ex + hx * .15, -134, 21, 22); c.set_source_rgb(*k("#FFC93C")); c.fill()
        if amore < 1: ovale(c, ex + hx * .35, -134, 13 * (1 - amore), 14 * (1 - amore)); c.set_source_rgb(*k("#1C1210")); c.fill(); ovale(c, ex + hx * .35 + 5, -140, 4.5 * (1 - amore), 4.5 * (1 - amore)); c.set_source_rgb(1, 1, 1); c.fill()
        if amore > 0: cuore(c, ex, -133, 13 * amore * (1 + .12 * math.sin(t * 9))); c.set_source_rgb(*rgb("#FF4D74")); c.fill()
    c.new_path(); c.move_to(hx * 1.25 - 9, -120); c.line_to(hx * 1.25 + 9, -120); c.line_to(hx * 1.3, -100); c.close_path(); c.set_source_rgb(*k("#F08A3C")); c.fill()
    for l in (-1, 1): ovale(c, l * 18, 0, 14, 7); c.fill()
    c.restore()
