"""«Cosa porta la Befana a un'IA?»: scenetta dell'Epifania in prima persona, gli occhi sono quelli della Befana. Seguito di reel_ladro2.py.
Pezzi 3D: befana3d.py (libreria/befana). uso: --prev t...; --battute; --controlla; esportazione: python3 esporta_diviso.py reel_befana OUT.mp4"""
import sys
import reel_ladro as L, reel_ladro_pov as Q, viso as VV
from reel_ladro import *
from regia import *
from ladro import scrivania
B = [("gancio", "G", None, 5.9), ("piano", "F", ["Piano piano…", "*dormono tutti*"], 2.4), ("calza", "F", ["La calza la lascio", "*qui, al buio…*"], 2.2), ("ancora", "P", ["Ancora tu,", "*Gino?!*"], 1.7), ("urlo", "F", ["*Santa scopa!*"], 1.6), ("quale", "F", ["Ma quale Gino!", "*Sono la Befana*"], 2.2),
 ("scusa", "P", ["Oh, scusa! L'altra", "notte *c'era un ladro*"], 2.6), ("sveglio", "F", ["E tu perché", "*non dormi?*"], 1.7), ("ia", "P", ["Sono Pix, un'IA:", "*non dormo mai*"], 2.3), ("bravo", "F", ["Allora dimmi:", "*sei stato bravo?*"], 2.1), ("persone", "P", ["Quello lo dicono", "*le persone*"], 2.0), ("come", "F", ["E come fanno?"], 1.3),
 ("due", "P", ["Un'IA che impara", "scrive *due risposte…*"], 2.8), ("sceglie", "P", ["…e una persona", "*sceglie la migliore*"], 2.6), ("dolci", "F", ["Come me:", "*dolci o carbone!*"], 2.2), ("impara", "P", ["Esatto! Un'IA impara", "*anche così*"], 3.0), ("sbagli", "F", ["Quindi tu non", "*sbagli più?*"], 1.8), ("magari", "P", ["Magari! Ogni tanto", "*sbaglio ancora*"], 2.4),
 ("tieni", "F", ["Lo so, lo so…", "*Tieni!*"], 2.3), ("dolcetti", "P", ["Caramelle!", "*E poi…*"], 1.9), ("carbone", "P", ["*Carbone?!*"], 1.8), ("zucchero", "F", ["È di zucchero:", "*per gli errori*"], 2.3), ("giusto", "P", ["Allora", "*è giustissimo!*"], 1.9), ("mangio", "P", ["Però io…", "*non mangio*"], 2.0), ("uno", "F", ["Allora una", "*la prendo io!*"], 2.3),
 ("ciao", "F", ["Buona Epifania,", "*piccolo Pix!*"], 2.2), ("vola", "P", ["Anche a te!", "*E vola piano*"], 2.2), ("fine", "F", None, 4.8)]
T0 = [0.]
for b in B: T0.append(round(T0[-1] + b[3], 3))
T = {b[0]: T0[i] for i, b in enumerate(B)}; DUR = T0[-1]; FIN = T["fine"]; g = lambda n, d=0.: T[n] + d
def qui(t): return max(i for i in range(len(B)) if T0[i] <= t + 1e-6)
VOLO, SPINGE, SALTA, VIA = 3.4, 3.62, 4.72, 5.24; OCCHI = g("ancora", .0); LUCE = g("urlo", .16); DATO = g("tieni", 2.12); LANCIO = (g("dolcetti", 1.25), g("carbone", .18)); CX, SPV = 540, .90
Q.B, Q.T0, Q.qui, Q.FIN = B, T0, qui, FIN; Q._sf2.clear(); Q.SU = ("due", "sceglie", "impara")
Q.BATTITI = [(VIA - .02, .2), (g("urlo", .5), .2), (g("scusa", 1.3), .2), (g("ia", .1), .2), (g("persone", 1.75), .2), (g("dolci", .1), .2), (g("sbagli", .1), .2), (DATO - .10, .22), (g("zucchero", .1), .2), (g("mangio", .1), .2), (g("ciao", .1), .2)]
def testo_di(i): return " ".join(B[i][2]) if B[i][2] else ""
def cps(i): return min(19., max(13., len(testo_di(i)) / max(.6, B[i][3] - .75)))
def voce(t, chi):
    i = qui(t); return None if B[i][1] != chi or not B[i][2] else VV.bocca_testo(t - T0[i] - .12, testo_di(i), cps(i))
def forza(t, chi): v = voce(t, chi); return v[0] if v else 0.
# ---------- immagini ----------
_a, _sf = {}, {}
def _im(n):
    if n not in _a:
        if len(_a) > 70: _a.pop(next(iter(_a)))
        p = f"{LIB}/{n}" if "/" in n else f"{LIB}/befana/{n}"; im = cv2.imread(p + ".webp", -1); im = cv2.imread(p + ".png", -1) if im is None else im; assert im is not None, n; _a[n] = premul(im) if im.shape[2] == 4 else im
    return _a[n]
def metti(f, n, x, y, sc, ang=0., anc=None, lato=1, a=1.):
    """immagine con il punto anc in (x, y), scala e rotazione in gradi"""
    im = _im(n); h_, w_ = im.shape[:2]; ax, ay = anc or (w_ / 2, h_ / 2); h = math.radians(ang); c, s_ = sc * math.cos(h), sc * math.sin(h); M_ = np.array([[c * lato, -s_, 0], [s_ * lato, c, 0]], np.float32); M_[:, 2] = np.array([x, y]) - M_[:, :2] @ [ax, ay]; q = np.array([[0, 0], [w_, 0], [0, h_], [w_, h_]], float) @ M_[:, :2].T + M_[:, 2]; x0, y0 = np.floor(q.min(0)).astype(int) - 1; x1, y1 = np.ceil(q.max(0)).astype(int) + 1; x0, y0, x1, y1 = max(x0, -8), max(y0, -8), min(x1, f.shape[1] + 8), min(y1, f.shape[0] + 8)
    if x1 - x0 < 3 or y1 - y0 < 3: return
    M_[:, 2] -= [x0, y0]
    if sc < .5: im = cv2.resize(im, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); M_[:, :2] *= 2
    sopra(f, cv2.warpAffine(im, M_, (int(x1 - x0), int(y1 - y0)), flags=cv2.INTER_LINEAR), int(x0), int(y0), a)
# ---------- schermi ----------
DOM, RA, RB = "Perché il cielo è blu?", ["L'aria sparpaglia", "di più il blu"], ["È il riflesso", "del mare"]
def notte_fonda(t):
    f = fondo_schermo((40, 16, 10), (70, 30, 24), (58, 28, 20)); r = random.Random(9)
    for k in range(46): x, y, q = r.randrange(CW), r.randrange(330), r.random(); cv2.circle(f, (x, y), 2 if q > .8 else 1, tuple(int(v * (.55 + .45 * math.sin(t * 2.2 + k))) for v in (230, 215, 200)), -1, cv2.LINE_AA)
    with Disegno(f) as c: col(c, "#FFE9B0"); ovale(c, 742, 118, 50, 50); c.fill(); col(c, "#1A1234"); ovale(c, 720, 106, 44, 46); c.fill()
    etic(f, "02:47" if t % 1 < .5 else "02 47", CW / 2 - 20, 150, 140, 1, BIANCO, 900); etic(f, "6 gennaio", CW / 2, 268, 62, 1, "#FFD95A", 900); return f
def carta_(c, x, y, w, h, q, bordo, fo="#13203E", sp=5): c.save(); c.translate(x + w / 2, y + h / 2); c.scale(max(q, .01), max(q, .01)); rett(c, -w / 2, -h / 2, w, h, 26); col(c, fo); c.fill_preserve(); col(c, bordo); c.set_line_width(sp); c.stroke(); c.restore()
def risposte(t):
    f = fondo_schermo(); a, b = T["due"], T["sceglie"]; q = eo(prog(t, a + .05, .3)); sc = eo(prog(t, b + .75, .3)); X = (46, 462)
    with Disegno(f) as c:
        rett(c, 148, 34, 600, 78, 38); col(c, "#2A3A66", q); c.fill()
        for k in (0, 1): v = back(prog(t, a + .45 + .45 * k, .4), 1.1); carta_(c, X[k], 146, 388, 300, v * (1 + (.05 if k == 0 else -.05) * sc), "#5C7BD6" if sc < .5 else LIME if k == 0 else "#55608A", "#13203E", 5 + 4 * sc * (k == 0)) if v > 0 else None
    etic(f, DOM, CW / 2, 74, 44, q)
    for k, R_ in enumerate((RA, RB)):
        cx = X[k] + 194; v = prog(t, a + .75 + .45 * k, .25); al = 1 - .45 * sc * k
        etic(f, "AB"[k], cx, 192, 50, v * al, LIME if k == 0 and sc > .5 else "#8FB2FF", 900)
        for j, r_ in enumerate(R_): n = int(len(r_) * prog(t, a + .85 + .45 * k + .38 * j, .38)); etic(f, r_[:n], cx, 262 + 52 * j, 40, al) if n else None
    if t > b + .1:      # la mano della persona arriva e sceglie
        u = eio(prog(t, b + .1, .6)); pr = math.sin(math.pi * prog(t, b + .68, .2)); x, y = 700 - 380 * u, 520 - 110 * u; s_ = 1 - .12 * pr
        for k, n in ((0, "caramella"), (1, "carbone")): v = back(prog(t, b + 1.05 + .3 * k, .4), 1.5); metti(f, n, X[k] + 194, 404, .27 * v, 0) if v > .05 else None
        with Disegno(f) as c: L.omino(c, x + 40, y + 60, .55 * s_, "#7CC4FF") if t < b + 1.0 else L.omino(c, 448, 480, .55, "#7CC4FF") if t < T["dolci"] - .02 else None
    return f
def impara(t):
    f = fondo_schermo((64, 22, 34), (112, 44, 62), (92, 38, 52)); a = T["impara"]; q = eo(prog(t, a, .35))
    for k in range(16):       # scelte che arrivano a Pix
        u = (t - a - .05 - .17 * k) / .75
        if 0 < u < 1: e = u * u * (3 - 2 * u); y0 = 130 + 97 * (k * 7 % 4); metti(f, "carbone" if k % 3 == 1 else "caramella", -30 + 330 * e, y0 + (290 - y0) * e - 40 * math.sin(math.pi * e), .17 * (1 - .55 * max(0, e - .6) / .4), 200 * u)
    with Disegno(f) as c:
        L.pixino(c, 380, 300, 1.25 * (1 + .025 * math.sin(t * 11)) * max(.02, q))
        for k in range(4): h = 250 * (.28 + .24 * k) * back(prog(t, a + .55 + .42 * k, .4), 1.1); x = 560 + 78 * k; rett(c, x, 440 - max(h, 1), 56, max(h, 1), min(14, max(h, 1) / 2)); col(c, LIME if k == 3 else "#7C6BE0"); c.fill()
        col(c, "#8E86C8"); c.set_line_width(5); c.move_to(544, 443); c.line_to(866, 443); c.stroke()
    etic(f, "migliaia di scelte così", CW / 2, 66, 46, q); etic(f, "risposte utili", 706, 486, 36, eo(prog(t, a + .6, .3)), LIME, 800); return f
def bravo(t):
    f = fondo_schermo(); a = T["sbagli"]
    with Disegno(f) as c:
        for k in range(18):
            v = back(prog(t, a + .04 * k, .3), 1.2); x, y = 118 + 132 * (k % 6), 130 + 142 * (k // 6); no = k in (8, 15)
            if v <= 0: continue
            c.save(); c.translate(x, y); c.scale(v, v); ovale(c, 0, 0, 52, 52); col(c, "#FF7A66" if no else "#2E8F6E"); c.fill(); col(c, "#FFFFFF"); c.set_line_width(11); c.set_line_cap(1)
            if no: [(c.move_to(-18 * l, -18), c.line_to(18 * l, 18), c.stroke()) for l in (-1, 1)]
            else: c.move_to(-22, 2); c.line_to(-6, 18); c.line_to(24, -16); c.stroke()
            c.restore()
    return f
def epifania(t):
    f = fondo_schermo((52, 20, 48), (88, 40, 80), (72, 32, 66)); a = T["tieni"]; r = random.Random(4)
    for k in range(12): x = 60 + 72 * k + r.uniform(-14, 14); v = 90 + 60 * r.random(); y = ((t - a) * v + r.random() * 700) % 700 - 70; metti(f, ("caramella", "caramella", "carbone")[k % 3], x, y, .13 + .05 * r.random(), 60 * t * (1 if k % 2 else -1) + 40 * k)
    etic(f, "Buona", CW / 2, 200, 104, eo(prog(t, g("ciao", .3), .3)) * (1 - prog(t, T["vola"] - .15, .15)), BIANCO, 900); etic(f, "Epifania!", CW / 2, 330, 140, eo(prog(t, g("ciao", .5), .3)) * (1 - prog(t, T["vola"] - .15, .15)), "#FFD95A", 900); return f
def schermo(t): return next(h for a, h in ((T["due"], notte_fonda), (T["impara"], risposte), (T["sbagli"], impara), (T["tieni"], bravo), (1e9, epifania)) if t < a)(t)
def stanza(sc, nome="studio_ladro"): f = scena(nome, sc); metti(f, "festone", 540, 1262, 1.0); return f
# ---------- sguardo ----------
VISO, SCH, VIC, LAR = (1.62, 540, 1316, 960), (1.13, 540, 885, 800), (1.90, 540, 1330, 950), (1.48, 560, 1300, 960)
VISTE = [(0, (1.42, 540, 1190, 960)), (g("piano", .1), (1.42, 420, 1090, 960), .6), (g("piano", .9), (1.42, 640, 1120, 960), .7), (g("calza", .1), (1.42, 600, 1240, 960), .6), (g("ancora", .15), (1.80, 540, 1326, 960), .3), (g("urlo"), (1.38, 540, 1200, 960), .16), (g("quale"), VISO, .5), (g("scusa", .1), VIC, 1.0), (g("sveglio"), VISO, .5), (g("ia", .9), VIC, .9), (g("bravo"), VISO, .5), (g("persone"), (1.75, 540, 1326, 960), .8), (g("come"), VISO, .4),
 (g("due", -.08), SCH, .5), (g("dolci"), VISO, .5), (g("impara", -.08), SCH, .5), (g("sbagli"), VISO, .5), (g("magari", .5), VIC, 1.0), (g("tieni"), LAR, .6), (g("carbone"), (1.60, 560, 1310, 960), .3), (g("zucchero"), LAR, .5), (g("giusto", .1), (1.72, 560, 1316, 960), .7), (g("mangio", .3), (1.80, 560, 1322, 960), .9), (g("uno"), LAR, .5), (g("ciao"), LAR, .5), (g("vola"), (1.62, 560, 1310, 960), .8)]
def cam(t):
    z, cx, cy, sy = traccia(VISTE, t); pk = forza(t, "F"); r = VV.rumore; u = T["urlo"]
    dx = 9 * r(t, 1, .7) + 3.5 * pk * math.sin(t * 5.3) + 34 * settle(t, u + .04, 1, 6, 4.5); dy = 8 * r(t, 2, .75) + 3 * math.sin(t * 1.45) + 5 * pk * math.sin(t * 8.5) + 110 * settle(t, VIA, 1, 1.9, 6) + 40 * settle(t, u + .02, 1, 5, 4.5)
    pi_ = prog(t, VIA + .5, .2) * (1 - prog(t, g("calza", .1), .3)); dy += 9 * pi_ * math.sin(t * 6.4); ro = .9 * r(t, 3, .6) + 3 * settle(t, u + .04, 1, 4.6, 4) + 1.8 * settle(t, VIA, 1, 2, 5) + 1.2 * pi_ * math.sin(t * 3.2) + 2.6 * (eio(prog(t, g("bravo", .2), .5)) - eio(prog(t, g("persone", .1), .5))); m = 1.03; sx = 540.
    cx += dx / z; cy += dy / z; cx = min(max(cx, sx / z * m), W - (W - sx) / z * m); cy = max(min(cy, H - (H - sy) / z * m), sy / z * m); return (z, cx, cy, sx, sy), ro
# ---------- mani ----------
ANC = dict(aperta=(431, 400), indice=(431, 440), presa=(431, 400), palmo=(431, 440), lanterna=(250, 600), dolce=(250, 600), calza=(600, 600), scopa=(330, 1040)); FISSE = ("lanterna", "dolce", "calza", "scopa"); FIAMMA = (188, 905)
def mettimano(f, n, fase, x, y, sc=.8, ang=0., lato=1, lum=None):
    im = _im(f"{n}{6 if n in FISSE else min((0, 2, 4, 6), key=lambda k: abs(k - fase))}"); ax, ay = ANC[n]; h = math.radians(ang); c, s_ = sc * math.cos(h), sc * math.sin(h); M_ = np.array([[c * lato, -s_, 0], [s_ * lato, c, 0]], np.float32); M_[:, 2] = np.array([x, y]) - M_[:, :2] @ [ax, ay]
    o = cv2.warpAffine(im, M_, (W, H), flags=cv2.INTER_LINEAR); lu = np.array([1.10, 1.08, 1.06]) if lum is None else np.array(lum); o = np.dstack([np.minimum(np.clip(o[..., :3] * lu, 0, 255), o[..., 3:]).astype(np.uint8), o[..., 3]])
    sh = cv2.resize(o[..., 3], (W // 4, H // 4), interpolation=cv2.INTER_AREA); sh = cv2.resize(cv2.GaussianBlur(np.roll(np.roll(sh, 7, 0), -5, 1), (0, 0), 9), (W, H)); om = np.zeros_like(o); om[..., 3] = sh; sopra(f, om, 0, 0, .28); sopra(f, o, 0, 0); return M_[:, :2] @ np.array(FIAMMA, float) + M_[:, 2]
MANI_ = [(g("urlo", .02), g("quale", .1), "aperta", 1, (985, 1240), .74, 18, "trema", 9, 46), (g("urlo", .05), g("quale", .14), "aperta", -1, (95, 1250), .74, -18, "trema", 9, 43), (g("quale", .15), g("quale", 1.0), "indice", 1, (830, 1240), .78, -6, "nega", 14, 11), (g("quale", 1.02), g("quale", 2.12), "palmo", -1, (215, 1280), .78, -6, "batti", 12, 6),
 (g("sveglio", .08), g("sveglio", 1.6), "indice", 1, (815, 1235), .78, -8, "punta", 15, 8), (g("bravo", .3), g("bravo", 1.98), "indice", 1, (820, 1225), .78, -4, "nega", 11, 7), (g("come", .06), g("come", 1.25), "palmo", 1, (870, 1275), .78, 6, "batti", 12, 6), (g("come", .12), g("come", 1.28), "palmo", -1, (205, 1285), .78, -6, "batti", 12, 5.7),
 (g("dolci", .1), g("dolci", 2.1), "dolce", 1, (865, 1250), .80, 0, "batti", 10, 6), (g("sbagli", .1), g("sbagli", 1.7), "indice", 1, (815, 1235), .78, -8, "punta", 15, 8), (g("zucchero", .15), g("zucchero", 2.2), "indice", -1, (205, 1300), .78, 8, "punta", 12, 7),
 (g("uno", .15), g("uno", 2.25), "dolce", 1, (905, 1215), .82, 0, "batti", 11, 6), (g("ciao", .1), g("ciao", 2.12), "aperta", 1, (905, 1235), .78, 4, "saluta", 11, 9.5)]
def entra(t, a, b, l, x, y, an):
    e, us = prog(t, a, .42), prog(t, b - .30, .30); q = eo(e) + .035 * math.sin(math.pi * prog(t, a + .30, .35)) - eio(us); return x + (l * 230 * (1 - q) ** 1.3 if q < 1 else 0), y + 1080 * (1 - q), an + l * 26 * (1 - min(1, eo(prog(t, a, .55)))) + l * 14 * us, q, us
def mani(f, t, lum, C):
    for a, b, n, l, (x, y), sc, an, ge, am, fr in MANI_:
        if not a <= t <= b: continue
        u = t - a; x, y, an, q, us = entra(t, a, b, l, x, y, an); fase = 6 * eio(prog(t, a + .10, .30)) * (1 - .6 * eio(us)); k = min(1, u / .45) * (1 - us); s_ = math.sin(u * fr); pk = forza(t, "F")
        if ge == "saluta": an += am * k * s_; x += 16 * k * math.sin(u * fr - .5)
        elif ge == "nega": an += am * k * s_; x += 12 * k * math.sin(u * fr - .4)
        elif ge == "punta": y -= am * k * (.5 + .5 * s_) * (.4 + pk); an -= l * 3 * k * s_; sc *= 1 + .02 * k * s_ * pk
        elif ge == "batti": y += am * k * s_ * (.35 + .65 * pk); an += l * 2.5 * k * math.sin(u * fr + .8)
        elif ge == "trema": x += am * k * s_ * math.exp(-1.2 * u); y += .6 * am * k * math.sin(u * fr * 1.13)
        x += 5 * VV.rumore(t, 7 + l, 1.1) - (C[1] - 540) * .35; y += 6 * VV.rumore(t, 9 + l, 1.0); an += .9 * VV.rumore(t, 11 + l); mettimano(f, n, fase, x, y, sc, an, l, lum)
def calze(f, t, lum, C):
    """la calza in mano alla Befana: al buio, poi la porge a Pix"""
    a, b = g("calza", .05), g("urlo", .30)
    if a <= t <= b: x, y, an, q, us = entra(t, a, b, 1, 920, 1165, 0); mettimano(f, "calza", 6, x + 6 * VV.rumore(t, 8), y + 7 * VV.rumore(t, 10) + 8 * math.sin(t * 4), .80, an + 1.5 * math.sin(t * 2.6), 1, lum)
    a = g("tieni", .25)
    if a <= t < DATO: x, y, an, q, us = entra(t, a, 99, 1, 950, 1130, 0); p = eio(prog(t, g("tieni", 1.15), .85)); mettimano(f, "calza", 6, x + 5 * VV.rumore(t, 8) + 50 * p, y + 6 * VV.rumore(t, 10) - 85 * p, .80 - .22 * p, an + 2 * math.sin(t * 3) * (1 - p), 1, lum)
def lanterna(t, C):
    """posizione della mano sinistra con la lanterna"""
    a, b = -.6, g("urlo", .30); x, y, an, q, us = entra(t, a, b, -1, 262, 1165, 0); x += 7 * VV.rumore(t, 41, 1.1) + 46 * (eio(prog(t, g("piano", .1), .6)) - eio(prog(t, g("piano", .9), .7))) - 62 * eio(prog(t, g("calza", .1), .6)); y += 95 * eio(prog(t, g("calza", .1), .6)) + 8 * VV.rumore(t, 42, 1.) - 60 * eio(prog(t, VIA, .6)) + 60 * settle(t, VIA, 1, 1.9, 5); return x, y, .80, an + 2.6 * math.sin(t * 3.4) + 7 * settle(t, VIA, 1, 1.1, 1.6), q
# ---------- luci ----------
def buio(f, t, C, pp, k, lamp):
    """luna dalla finestra e luce calda della lanterna, che trema appena"""
    z = C[0]; h, w = H // 4, W // 4; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); m = np.ones((h, w, 3), np.float32) * np.array([.38, .24, .20], np.float32); al = np.zeros((h, w), np.float32); fl = 1 + .05 * math.sin(t * 13) + .04 * math.sin(t * 21.7 + 1) + .03 * VV.rumore(t, 51, 5)
    if lamp is not None:
        lx, ly, on = lamp; r = np.hypot((xx - lx / 4), (yy - ly / 4)); m += on * fl * (np.exp(-(r / 215) ** 1.5) * .95 + .10)[..., None] * np.array([.38, .70, 1.02], np.float32); al = on * fl * (.62 * np.exp(-(r / 15) ** 1.6) + .20 * np.exp(-(r / 62) ** 1.2))
    m = cv2.resize(m, (W, H)); em = np.zeros((H, W), np.float32); x0, y0, a_, b_ = pp["x"], pp["terra"] - pp["alto"] - 2.03 * 128 * pp["s"], int(.62 * 128 * pp["s"]), int(.33 * 128 * pp["s"]); X0, Y0, X1, Y1 = max(0, int(x0 - a_)), max(0, int(y0 - b_)), min(W, int(x0 + a_)), min(H, int(y0 + b_))
    if X1 > X0 and Y1 > Y0: em[Y0:Y1, X0:X1] = np.clip((f[Y0:Y1, X0:X1].astype(np.float32).min(2) - 150) / 60, 0, 1)
    gl = cv2.GaussianBlur(cv2.resize(em, (w, h), interpolation=cv2.INTER_AREA), (0, 0), 5 * z); q = f * np.maximum(m, em[..., None]) + cv2.resize(gl, (W, H))[..., None] * np.array([110, 95, 62]); return np.clip(f * (1 - k) + q * k, 0, 255).astype(np.uint8), al
# ---------- Pix ----------
ESPR = [(0, "chiusi"), (OCCHI, "attento"), (g("ancora", .35), "dubbio"), (g("ancora", 1.2), "furbo"), (g("urlo", .03), "stupito"), (g("quale", .5), "sorpreso"), (g("quale", 1.3), "stupito"), (g("scusa", .1), "imbarazzo"), (g("scusa", 1.6), "strizza"), (g("scusa", 2.2), "imbarazzo"), (g("sveglio", .5), "attento"), (g("ia", .05), "felice"), (g("ia", 1.2), "orgoglio"), (g("bravo", .5), "curioso"), (g("bravo", 1.3), "paura"),
 (g("persone", .1), "neutro"), (g("persone", 1.1), "felice"), (g("come", .4), "attento"), (g("due", .1), "deciso"), (g("due", 1.4), "attento"), (g("sceglie", .1), "curioso"), (g("sceglie", 1.3), "felice"), (g("dolci", .5), "sorpreso"), (g("dolci", 1.3), "ride"), (g("impara", .05), "ride"), (g("impara", 1.0), "deciso"), (g("impara", 2.1), "orgoglio"), (g("sbagli", .5), "sorpreso"), (g("magari", .05), "ride"), (g("magari", 1.0), "imbarazzo"),
 (g("tieni", .6), "stupito"), (g("tieni", 1.4), "commosso"), (g("dolcetti", .05), "ride"), (g("dolcetti", 1.0), "curioso"), (g("carbone", .05), "stupito"), (g("carbone", .9), "triste"), (g("zucchero", .6), "attento"), (g("zucchero", 1.4), "sollievo"), (g("giusto", .1), "felice"), (g("giusto", 1.1), "occhiolino"), (g("mangio", .1), "dubbio"), (g("mangio", .9), "triste"), (g("uno", .4), "sorpreso"), (g("uno", 1.3), "ride"), (g("ciao", .5), "commosso"), (g("vola", .1), "felice"), (g("vola", 1.2), "occhiolino"), (FIN, "felice"), (FIN + 1.5, "commosso"), (FIN + 2.6, "occhiolino"), (FIN + 3.6, "felice")]
TIENE = np.array([1.72, -.85, 2.35])
GD = [(0, "TYP"), (g("ancora", .1), "fianco", .35), (g("urlo", .04), "testa", .16), (g("quale", .5), "guancia", .4), (g("scusa", .1), "petto", .35), (g("scusa", 1.3), "su", .35), (g("sveglio", .3), "fianco", .4), (g("ia", .1), "petto", .35), (g("ia", 1.2), "fianco", .4), (g("bravo", 1.2), "guancia", .3), (g("persone", .15), "aperte", .4), (g("come", .2), "fianco", .4), (g("due", .15), "su", .35), (g("due", 1.6), "fianco", .4), (g("sceglie", 1.1), "su", .35), (g("dolci", .4), "fianco", .4), (g("dolci", 1.3), "aperte", .3), (g("impara", .1), "su", .3), (g("impara", 1.6), "fianco", .4), (g("sbagli", .4), "petto", .35), (g("magari", .1), "spalle", .35), (g("magari", 1.2), "testa", .35), (g("tieni", .7), "fianco", .4), (g("tieni", 1.4), "TIENE", .6)]
GS = [(0, "TYP"), (g("ancora", .15), "fianco", .4), (g("urlo", .06), "testa", .16), (g("quale", .55), "guancia", .4), (g("scusa", .2), "fianco", .4), (g("bravo", 1.26), "guancia", .3), (g("persone", .2), "aperte", .4), (g("come", .25), "fianco", .4), (g("dolci", 1.34), "aperte", .3), (g("impara", .2), "fianco", .4), (g("magari", .14), "spalle", .35), (g("magari", 1.2), "fianco", .4), (g("dolcetti", .1), "su", .3), (g("dolcetti", 1.0), "COGLIE", .35), (g("mangio", .5), "MOSTRA", .5), (FIN, "SALUTA", .2)]
SALTI = [(g("urlo", .08), 80, .32), (g("dolci", 1.35), 55, .30), (g("dolcetti", .12), 60, .30), (FIN + .3, 60, .32)]
SGUARDO = [(0, (0, 0)), (OCCHI, (0, .01), .1), (g("quale", .9), (0, .03), .2), (g("scusa", .5), (-.07, -.05), .15), (g("scusa", 1.3), (.09, .03), .15), (g("scusa", 2.0), (0, .01), .15), (g("ia", 1.0), (0, .02), .2), (g("persone", .5), (.05, .06), .2), (g("persone", 1.2), (0, .01), .2), (g("due", .5), (.03, .09), .15), (g("due", 1.9), (0, .01), .15), (g("sceglie", .5), (-.04, .09), .15), (g("sceglie", 1.6), (0, .01), .15), (g("impara", .7), (.02, .09), .15), (g("impara", 1.8), (0, .01), .15), (g("magari", 1.0), (-.06, -.06), .2), (g("magari", 1.8), (0, .01), .2), (g("tieni", .55), (.09, .01), .15), (g("dolcetti", .3), (.10, .05), .15), (LANCIO[0], (.06, .10), .08), (LANCIO[0] + .32, (-.05, .10), .12), (g("carbone", .15), (-.10, .02), .12), (g("carbone", 1.2), (0, .01), .2), (g("zucchero", .9), (-.09, .02), .15), (g("zucchero", 1.6), (0, .01), .15), (g("mangio", .5), (.09, .02), .2), (g("mangio", 1.2), (0, -.03), .2), (g("uno", .4), (.09, -.02), .15), (g("uno", 1.4), (0, .01), .15)]
YAW = [(0, 0), (g("scusa", 1.3), 14, .3), (g("scusa", 2.0), 0, .3), (g("persone", .4), 8, .4), (g("persone", 1.2), 0, .4), (g("due", .5), 8, .35), (g("due", 1.9), 0, .35), (g("sceglie", .5), -8, .35), (g("sceglie", 1.6), 0, .35), (g("impara", .7), 8, .35), (g("impara", 1.8), 0, .35), (g("magari", 1.0), -8, .4), (g("magari", 1.8), 0, .4), (g("tieni", .6), 9, .4), (g("dolcetti", .3), 13, .3), (LANCIO[0] + .3, -10, .35), (g("carbone", 1.2), 0, .4), (g("mangio", .5), 9, .4), (g("mangio", 1.2), 0, .4), (g("uno", .4), 8, .3), (g("uno", 1.4), 0, .3)]
INCL = [(0, 0), (g("ancora", .3), -.07, .35), (g("urlo"), 0, .12), (g("scusa", .2), .06, .4), (g("sveglio", .3), 0, .4), (g("ia", .1), -.04, .4), (g("ia", 1.2), .05, .4), (g("bravo", .5), -.07, .4), (g("persone", .1), .04, .4), (g("due", .1), 0, .3), (g("sceglie", 1.3), .05, .4), (g("dolci", .5), 0, .3), (g("impara", 1.0), -.04, .4), (g("magari", .9), .07, .4), (g("tieni", .7), -.05, .5), (g("dolcetti", .1), .03, .3), (g("carbone", .9), -.07, .4), (g("zucchero", .8), .04, .5), (g("giusto", 1.0), -.05, .4), (g("mangio", .4), .07, .5), (g("uno", .4), 0, .3), (g("ciao", .4), .06, .5), (g("vola", 1.1), -.05, .4)]
def impulsi(t):
    y = lz = av = 0.; sq = 1.
    for a, n in ((g("ia", .15), 1), (g("persone", 1.2), 1), (g("sceglie", 1.4), 2), (g("impara", .15), 2), (g("zucchero", 1.5), 2), (g("giusto", .4), 2), (g("ciao", .8), 1), (g("vola", .2), 2)):
        u = (t - a) / .34
        if 0 < u < n: k = math.sin(math.pi * (u % 1)); lz -= .05 * k; sq *= 1 - .022 * k
    for a, d, am in ((g("magari", .1), .85, 10), (g("mangio", .9), .9, 8)):
        p = prog(t, a, d)
        if 0 < p < 1: y += am * math.sin(p * math.pi * 4) * math.sin(math.pi * p)
    for a, d in ((g("urlo", .03), 1.0), (g("quale", 1.2), .8), (g("tieni", .6), .7), (g("carbone", .03), .8)): p = prog(t, a, d); k = eo(min(1, p * 5)) * (1 - eio(max(0, (p - .3) / .7))) if 0 < p < 1 else 0; av -= .04 * k; sq *= 1 + .035 * k; lz += .015 * k
    for a in (g("carbone", 1.0), g("mangio", .8)): p = prog(t, a, 1.2); sq *= 1 + .018 * math.sin(math.pi * min(1, p * 2.5)) * (p < .4) - .03 * math.sin(math.pi * max(0, (p - .3) / .7))
    for a, d in ((g("ancora", .1), 1.5), (g("bravo", .4), 1.4)): av += .04 * math.sin(math.pi * prog(t, a, d))
    return y, sq, lz, av
def posa(t):
    alto, sq = salto(t, SALTI); y, s2, lz, av = impulsi(t); v = voce(t, "P"); pk = v[0] if v else 0.; r = VV.rumore
    NM = dict(fianco=lambda l: [l * 1.25, -1.2, 1.08], TYP=lambda l: [l * .42, -1.28, 1.10], TIENE=lambda l: TIENE + [0, 0, .05 * math.sin(t * 2.1) + .07 * settle(t, DATO, -1, 2, 4)], COGLIE=lambda l: [-1.80, -.7, 2.05 - .16 * math.sin(math.pi * prog(t, LANCIO[1], .28))], MOSTRA=lambda l: [-1.75, -.8, 2.15], SALUTA=lambda l: [-1.85 + .20 * math.sin(t * 9.5), -.4, 2.7]); ris = lambda l: (lambda n: np.array(NM[n](l), float) if n in NM else mano(n, l))
    dx, sx = (traccia([(q[0], ris(l)(q[1])) + tuple(q[2:]) for q in G], t) for G, l in ((GD, 1), (GS, -1))); parl = forza(t, "P"); f1 = .4 if t > g("tieni", 1.4) else 1; f2 = .4 if t > LANCIO[1] - .3 else 1
    dx = dx + np.array([.03 * r(t, 5), 0, .035 * r(t, 6) + .07 * parl * math.sin(t * 7.3)]) * f1; sx = sx + np.array([.03 * r(t, 7), 0, .035 * r(t, 8) + .05 * parl * math.sin(t * 6.7 + 1)]) * f2; st, ap = VV.viso(ESPR, t, 3); st["parla"] = v; lk = traccia(SGUARDO, t)
    if g("urlo", .05) < t < g("urlo", 1.0): st["parla"] = (.9 * math.sin(math.pi * prog(t, g("urlo", .05), .95)) ** .4, -.3)
    return dict(x=CX, terra=TER, s=SPV * (1 + av), alto=alto, sq=sq * s2 * respiro(t) * (1 + .014 * pk), yaw=traccia(YAW, t) + y + 1.6 * r(t, 12, .8) + 1.5 * parl * math.sin(t * 5.1), tilt=traccia(INCL, t) + .008 * r(t, 13) + .012 * parl * math.sin(t * 6.3), look=(lk[0], lk[1] + lz), espr=st, ap=ap, dx=dx, sx=sx)
LACCIO = (514, 228)
def con_doni(f, t, pp, desk=None):
    """Pix con la calza appesa alla mano; il carbone salta fuori e lui lo prende al volo"""
    st = {}
    def dis(h, sc): (p, u), (q, _) = sc(pp["dx"]), sc(pp["sx"]); st.update(p=p, q=q, u=u); osc = 9 * settle(t, DATO, 1, 1.5, 1.6) + 12 * settle(t, LANCIO[0] - .05, 1, 1.6, 2.2) + 1.6 * math.sin(t * 1.9); metti(h, "calza", p[0] + .02 * u, p[1] + .02 * u, .60 * u / 278, osc, LACCIO, -1)
    pix(f, t, **pp, oggetto=dis if t >= DATO else None)
    if desk: desk()
    if t >= LANCIO[0]:
        u, a, b = st["u"], st["p"] + np.array([.30, .05]) * st["u"], st["q"] + np.array([0, -.31]) * st["u"]; k = prog(t, *(LANCIO[0], LANCIO[1] - LANCIO[0])); p = a + (b - a) * k + np.array([0, -5.2 * k * (1 - k)]) * u; s_ = .235 * u / 168 * min(1, .5 + k * 3); metti(f, "carbone", p[0], p[1], s_, -330 * (1 - k) + 6 * math.sin(t * 1.7))
# ---------- composizione ----------
def acceso(t):
    if t < LUCE: return 0.
    u = t - LUCE; return .55 if u < .07 else .35 if u < .15 else .35 + .65 * eo(prog(u, .15, .18))
def apre(t): return .10 * eio(prog(t, SPINGE + .12, .2)) + .90 * eio(prog(t, SPINGE + .28, .72))
def finestra(f, t):
    p = prog(t, SALTA - .15, .55); z = .96 * (1 + .07 * eio(prog(t, VOLO, 1.2))) * (1 + 2.8 * p ** 2.2); nf = int(round(15 * apre(t))); im = _im(f"pov2/finestra{7 if nf == 6 else nf:02d}"); r = VV.rumore; k = prog(t, VOLO, .5); an = math.radians(.5 * r(t, 4, .8) * k); c, s_ = z * math.cos(an), z * math.sin(an); M_ = np.array([[c, -s_, 0], [s_, c, 0]], np.float32); M_[:, 2] = np.array([540 + 7 * r(t, 61) * k, 960 + 8 * r(t, 62) * k + 5 * k * math.sin((t - VOLO) * 5) - 60 * p ** 2]) - M_[:, :2] @ [600, 1000]
    o = cv2.warpAffine(im, M_, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); sopra(f, np.dstack([np.minimum(np.clip(o[..., :3] * np.array(LUF), 0, 255), o[..., 3:]).astype(np.uint8), o[..., 3]]), 0, 0)
LUF = (1.12, 1.0, .95)
def volo(t):
    i = min(102, max(0, t * FPS)); k = int(round(i)); im = _im(f"befana/volo/{k:03d}")[..., :3]; f = cv2.resize(im, (W, H), interpolation=cv2.INTER_CUBIC); return f
def interno(t):
    C, ro = cam(t); z, cx, cy, sx, sy = C; li = acceso(t); sc = schermo(t) if li > 0 else np.zeros((CH, CW, 3), np.uint8) + np.uint8([34, 22, 18]); f = stanza((sc * min(1, li * 1.2)).astype(np.uint8) if 0 < li < 1 else sc); f = affine(f, C, max(0, 6.0 * (z - 1.22))); pp = posa(t); s0 = pp["s"]; pp.update(x=(CX - cx) * z + sx, terra=(TER - cy) * z + sy, s=s0 * z, alto=pp["alto"] * z)
    con_doni(f, t, pp, lambda: scrivania(f, pp["x"], (TER - cy) * z + sy, SPV * z)); lum = None; al = None; la = None
    if t < g("urlo", .32):
        x, y, s_, an, q = lanterna(t, C); la = (x, y, s_, an); h = math.radians(an); v = (np.array(FIAMMA) - ANC["lanterna"]) * [-1, 1] * s_; on = prog(t, VOLO + .2, .5) if t < VIA else 1; lamp = (x + v[0] * math.cos(h) - v[1] * math.sin(h), y + v[0] * math.sin(h) + v[1] * math.cos(h), on * q * (.35 + .65 * prog(t, SALTA, .5)))
        if li < 1: f, al = buio(f, t, C, pp, 1 - li, lamp)
        lum = np.array([.78, .84, .92]) * (1 - li) + np.array([1.10, 1.08, 1.06]) * li
    if abs(ro) > .08: f = cv2.warpAffine(f, cv2.getRotationMatrix2D((540, 960), ro, 1 + .012 * abs(ro)), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return f, lum, C, la, al
def base(t):
    if t >= FIN: return finale(t)
    nott = np.array([1.0, .84, .82]) * .92
    if t < VOLO: f = volo(t); lum = nott; C = (1, 540, 0, 0, 0); x, y, s_, an, q = lanterna(t, C); la = (x, y, s_, an); al = None
    else:
        f, lum, C, la, al = interno(t)
        if t < VIA + .05: finestra(f, t); lum = nott + (lum - nott) * prog(t, SALTA, .4)
        if t < VOLO + .25: k = eio(prog(t, VOLO, .25)); f = cv2.addWeighted(f, k, volo(VOLO), 1 - k, 0)
    if t < VOLO + .3:       # la scopa sotto le mani
        q = eio(prog(t, VOLO - .55, .75)); u = 1 - prog(t, 0, VOLO); mettimano(f, "scopa", 6, 735 + 14 * VV.rumore(t, 71, 1.2) + 40 * q, 1375 + 12 * VV.rumore(t, 72, 1.3) + 8 * math.sin(t * 5) + 1250 * q, .86, 2.4 * VV.rumore(t, 73, .9) + 5 * math.sin(2.6 * t) * u + 10 * q, 1, lum)
    a, b = SPINGE - .12, SPINGE + .96
    if a <= t <= b: q = eo(prog(t, a, .32)) - eio(prog(t, b - .3, .3)); w = apre(t); mettimano(f, "aperta", 6 * eio(prog(t, a + .05, .2)), 705 + 90 * w + 150 * (1 - q), 990 - 40 * math.sin(math.pi * w) + 1000 * (1 - q), .84 * (1 - .16 * w), 2 + 10 * w, 1, lum)
    if la and la[1] < 2300: c = mettimano(f, "lanterna", 6, *la[:3], la[3], -1, lum * 1.05); fl = 1 + .05 * math.sin(t * 13) + .04 * math.sin(t * 21.7 + 1); bagliore(f, c, fl)
    calze(f, t, lum, C); mani(f, t, lum, C); return f
def bagliore(f, c, fl):
    if "gl" not in _sf: yy, xx = np.mgrid[-300:300, -300:300].astype(np.float32); r = np.hypot(xx, yy); _sf["gl"] = (np.clip(.50 * np.exp(-(r / 42) ** 1.5) + .30 * np.exp(-(r / 125) ** 1.35) - .004, 0, 1)[..., None] * np.array([70, 150, 255]))
    aggiungi(f, np.clip(_sf["gl"] * fl, 0, 255).astype(np.uint8), c[0] - 300, c[1] - 300, 1.)
def cielo(t):
    """la Befana vola via davanti alla luna"""
    if "ci" not in _sf:
        f = L.M._notte(CW, CH, 8, ((52, 22, 14), (96, 48, 40)))[0]; f = np.clip(f, 0, 255); yy, xx = np.mgrid[0:CH, 0:CW].astype(np.float32); d = np.hypot(xx - 250, yy - 175); f = f + np.exp(-(d / 190) ** 1.2)[..., None] * np.array([70, 62, 58]); m = np.clip(106 - d, 0, 1)[..., None]; r = np.random.default_rng(3); q = cv2.resize(r.random((8, 10)).astype(np.float32), (CW, CH), interpolation=cv2.INTER_CUBIC); _sf["ci"] = np.clip(f * (1 - m) + np.array([205, 236, 250]) * (.86 + .14 * q[..., None]) * m, 0, 255).astype(np.uint8)
    f = _sf["ci"].copy(); u = t - FIN; p = u / 4.8; x = 1010 - 1080 * p ** 1.05; y = 330 - 175 * math.sin(math.pi * min(1, p * .72)) + 9 * math.sin(u * 3.1); an = 6 * math.cos(math.pi * min(1, p * .72)) + 2 * math.sin(u * 3.1 + 1.2); s_ = .36 - .07 * p; r = random.Random(5)
    for k in range(70):       # scia di polvere luminosa che cade piano
        a = k * .066
        if u < a or u - a > 1.5: continue
        pa = a / 4.8; v = u - a; xx = 1010 - 1080 * pa ** 1.05 + 130 * s_ / .36 + r.uniform(-8, 26) + 14 * v; yy = 330 - 175 * math.sin(math.pi * min(1, pa * .72)) + 9 * math.sin(a * 3.1) + 26 + r.uniform(-16, 16) + 34 * v * v; w = (1 - v / 1.5) * (.6 + .4 * math.sin(t * 17 + k)); cv2.circle(f, (int(xx * 8), int(yy * 8)), int(8 * (1.2 + 1.8 * r.random()) * (.5 + .5 * w)), tuple(int(c * w + 60 * (1 - w)) for c in (120, 225, 255)), -1, cv2.LINE_AA, 3)
    metti(f, "befana", x, y, s_, -an); return f
def finale(t):
    ci = cielo(t); f = stanza(ci, "finestra_notte"); riflesso(f, ci); u = t - FIN; pp = posa(t); pp.update(x=430, s=.96, yaw=traccia([(FIN, 16), (FIN + 1.7, 0, .5)], t) + 1.6 * VV.rumore(t, 12, .8), look=traccia([(FIN, (.06, .11)), (FIN + 1.6, (0, .01), .2)], t), dx=TIENE + np.array([0, -.1, .1 + .04 * math.sin(t * 2.1)])); con_doni(f, t, pp)
    z = 1.03 + .025 * eio(u / 4.8); return zoom(np.ascontiguousarray(f), z)
def fotogramma(t):
    f = base(t); n = B[qui(t)][0]
    if n == "fine": buio_in_alto(f, 640, .55); testo(f, ["Hai una domanda", "*sull'IA?*"], 212, 106, t, FIN + .05); testo(f, ["Scrivila nei commenti: ti rispondo io!"], 470, 46, t, FIN + .5, 1e9, 800, "#F0F1FA")
    elif n != "gancio": Q.fumetto(f, t)
    Q.palpebre(f, t)
    if n == "gancio": buio_in_alto(f, 640, .55); testo(f, ["Cosa porta la Befana"], 200, 86, t, -.3, T0[1] - .02); testo(f, ["*a un'IA?*"], 312, 130, t, .55, T0[1] - .02)
    if g("impara", .5) <= t < T["sbagli"]: pillola(f, "RISPOSTA DEL QUIZ: B", 118, 42, t, g("impara", .5), T["sbagli"] - .02, "#FFE9B0")
    testo(f, ["@ia.inpratica"], 1712, 40, max(t, 1), 0, 1e9, 800, "#D9DBEA"); return f
# ---------- suoni ----------
def suoni():
    s = Suoni(DUR); r = s.r; x = s._t(3.6); n = np.convolve(r.standard_normal(len(x)), np.ones(60) / 60, 'same'); s._add(0, n * (.55 + .45 * np.sin(2 * np.pi * .8 * x)) * np.minimum(1, x / .3) * np.clip((3.6 - x) / .8, 0, 1) * 3, .10)       # vento
    for k in range(9): s.tic(.25 + .36 * k, .035, 3100); s.tic(.31 + .36 * k, .02, 3900)       # sonaglino del fiocco
    u = s._t(.85); y = np.sin(2 * np.pi * np.cumsum(330 + 120 * np.sin(2.2 * u) + 60 * u) / SR); y = np.tanh(3 * y) * (.5 + .5 * np.sin(2 * np.pi * 27 * u) ** 2) * np.sin(np.pi * u / .85) ** 1.5; s._add(SPINGE + .15, y, .03); s.soffio(SALTA, .10, .4); s.tonfo(VIA, .35); s.campana(OCCHI + .02, (1319, 1760), .05); s.tic(LUCE, .22, 900)
    for a in (g("piano", .3), g("piano", .95), g("piano", 1.6)): s.tonfo(a, .10)
    for i, b in enumerate(B):
        if b[1] in "PF" and b[2]: s.pop(T0[i] + .04, .045, 520 if b[1] == "P" else 330)
    for q in MANI_: s.soffio(q[0], .05, .3)
    for t0, h, d in SALTI: s.tonfo(t0 + d, .20)
    s.pop(g("due", .45), .12, 560); s.pop(g("due", .9), .12, 650); s.tic(g("sceglie", .75), .2, 1100); s.campana(g("sceglie", 1.05), g=.06); s.tonfo(g("sceglie", 1.4), .16); s.campana(g("impara", .5), g=.07)
    for k in range(4): s.pop(g("impara", .55 + .42 * k), .10, 480 + 90 * k)
    s.campana(DATO, (1319, 1568, 2093), .06); s.soffio(LANCIO[0], .10, .35); s.tonfo(LANCIO[1], .24); s.campana(g("zucchero", 1.4), g=.06); s.campana(g("ciao", .5), g=.06); s.campana(FIN + .1, (1047, 1319, 1568, 2093), .07); return s
VOL = f"'0.5*(0.22+0.78*min(1,max(0,(t-{T['urlo']}+0.2)*3)))':eval=frame"
def controlla():
    prec = None
    for k in range(int(DUR * FPS)):
        t = k / FPS; a = posa(t); v = np.array([a["alto"], a["yaw"] * 4, math.degrees(a["tilt"]) * 6, a["s"] * 400]); h = np.concatenate([a["dx"], a["sx"]])
        if prec is not None and abs(t - FIN) > .04 and (np.abs(v - prec[0]).max() > 62 or np.abs(h - prec[1]).max() > .7): print("SCATTO?", k, round(t, 2), B[qui(t)][0], np.round(v - prec[0]), np.round(h - prec[1], 2))
        prec = (v, h)
if __name__ == "__main__":
    if sys.argv[1] == "--prev": anteprima(fotogramma, [float(x) for x in sys.argv[2:]], "/tmp/k/r3d.jpg", 330)
    elif sys.argv[1] == "--controlla": controlla()
    elif sys.argv[1] == "--battute": [print(f"{T0[i]:6.2f} {b[0]:9} {b[1]} {testo_di(i)}  voce {VV.durata_testo(testo_di(i), cps(i)):.2f}/{b[3]}") for i, b in enumerate(B)]; print(DUR)
