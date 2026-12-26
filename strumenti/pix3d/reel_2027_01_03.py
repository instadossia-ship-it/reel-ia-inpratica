"""Reel del 3 gennaio 2027: l'apprendimento subliminale (i gufi e i numeri). Fonte: Cloud e altri, arXiv 2507.14805 (2025).
uso: --prev t... | --controlla | --doppio INSTAGRAM.mp4 TIKTOK.mp4"""
from regia import *
from montaggio import _notte
S = [0, 4.2, 10.4, 17.4, 23.4, 27.4, 30.7]
r = random.Random(5); NUM = [r.randint(101, 999) for _ in range(400)]; NUM[:6] = [285, 574, 384, 928, 473, 612]
def notte(t, fin=False):
    """notte con la luna e un gufo sul ramo"""
    f = _notte(CW, CH, 6, ((44, 18, 10), (92, 52, 44)))[0].clip(0, 255).astype(np.uint8).copy(); g = np.zeros_like(f); cv2.circle(g, (690, 120), 58, (200, 235, 250), -1, cv2.LINE_AA); b = cv2.GaussianBlur(cv2.resize(g, (CW // 4, CH // 4)), (0, 0), 16); f = cv2.add(cv2.add(f, cv2.resize(b, (CW, CH))), g)
    for x, y, q in ((672, 104, 11), (706, 134, 15), (712, 98, 7)): cv2.circle(f, (x, y), q, (172, 212, 230), -1, cv2.LINE_AA)
    with Disegno(f) as c:
        on = 3 * math.sin(t * .9); c.set_source_rgb(.17, .11, .10); c.set_line_width(26); c.move_to(-20, 318); c.curve_to(120, 290 + on, 280, 306 + on, 470, 268 + on * 1.6); c.stroke(); c.set_line_width(12); c.move_to(330, 293 + on); c.curve_to(380, 262 + on, 400, 250 + on, 440, 212 + on * 2); c.stroke()
        for k, (x, y, a) in enumerate(((60, 296, -.5), (118, 288, -2.4), (352, 276, -.9), (406, 232, -2.2), (440, 212, -.6), (470, 268, .2), (300, 300, 1.2))):
            c.save(); c.translate(x, y + on * (1 + x / 500)); c.rotate(a + .12 * math.sin(t * 1.6 + k)); c.new_path(); c.move_to(0, 0); c.curve_to(16, -16, 44, -14, 58, 0); c.curve_to(44, 14, 16, 16, 0, 0); c.close_path(); c.set_source_rgb(.16, .27, .22); c.fill(); c.restore()
        te = traccia([(0, 0), (1.0, 1, .25), (2.4, -.6, .3), (3.3, .5, .25), (27.4, 0, .1), (28.4, 1, .3), (29.8, 0, .3)], t); gufo(c, 232, 288 + on, 1.08, t + .4, prog(t, 28.6, .2) if fin else 0, te, .86)
    return f
def ia(c, x, y, s, t, h, tocco=False, felice=0.):
    """IA generica: testa a schermo con antenna; tocco = berretto da maestra"""
    c.save(); c.translate(x, y + 4 * math.sin(t * 2.1 + x)); c.scale(s, s); rett(c, -84, -76, 168, 138, 40); col(c, h); c.fill(); rett(c, -66, -58, 132, 96, 28); col(c, "#141B30"); c.fill(); rett(c, -36, 70, 72, 30, 12); col(c, h); c.fill(); col(c, "#EAF9FF"); bl = (t + x * .01) % 3.1 < .12
    for l in (-1, 1):
        if felice > .5: c.set_line_width(8); c.new_path(); c.arc(l * 28, -10, 13, math.pi, 0); c.stroke()
        else: ovale(c, l * 28, -14, 10, 2 if bl else 14); c.fill()
    col(c, LIME); c.set_line_width(6); c.new_path(); c.arc(0, 8, 8 + 6 * felice, .2, math.pi - .2); c.stroke()
    if tocco: col(c, "#2A2F48"); rett(c, -46, -100, 92, 34, 8); c.fill(); c.new_path(); c.move_to(0, -140); c.line_to(104, -106); c.line_to(0, -76); c.line_to(-104, -106); c.close_path(); col(c, "#3B4266"); c.fill(); a = .12 * math.sin(t * 2.6); col(c, "#FFD23C"); c.set_line_width(5); c.move_to(0, -106); c.line_to(76, -98); c.line_to(76 + 40 * a, -52); c.stroke(); ovale(c, 76 + 40 * a, -46, 8, 13); c.fill()
    else: col(c, h); c.set_line_width(7); c.move_to(0, -76); c.line_to(0, -100); c.stroke(); ovale(c, 0, -108, 10, 10); col(c, ARANCIO); c.fill()
    c.restore()
def nuvola(c, x, y, s, a, verso):
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s * a, s * a); col(c, "#F3F6FF"); [(ovale(c, dx, dy, rx, ry), c.fill()) for dx, dy, rx, ry in ((0, 0, 92, 62), (-62, 14, 48, 40), (62, 14, 48, 40), (-30, -34, 50, 40), (34, -32, 46, 38))]; ovale(c, verso * 56, 78, 15, 13); c.fill(); ovale(c, verso * 78, 104, 9, 8); c.fill(); c.restore()
def esperimento(t):
    f = fondo_schermo(); a = S[1]; n = eo(prog(t, a + .4, .35)) * (.7 + .3 * back(prog(t, a + .4, .4)))
    with Disegno(f) as c:
        ia(c, 212, 356, 1.12, t, "#B98CFF", True, eio(prog(t, a + .9, .2))); nuvola(c, 480, 118, 1.0, n, -1)
        if n > .5: gufo(c, 462, 166, .52 * n, t, eio(prog(t, a + 1.3, .3)))
        for k in range(3):
            u = (t * .5 + k / 3) % 1
            if n > .9: cuore(c, 540 + 18 * math.sin(t * 2 + k * 2), 150 - 86 * u, 11 * math.sin(math.pi * u)); col(c, "#FF4D74", math.sin(math.pi * u)); c.fill()
        q = eo(prog(t, a + 2.0, .4))
        if q > 0: rett(c, 372, 262 + 30 * (1 - q), 494, 232, 24); col(c, "#0A1122", .85 * q); c.fill(); col(c, LIME, q); c.set_line_width(3); rett(c, 372, 262 + 30 * (1 - q), 494, 232, 24); c.stroke()
    if q > .8:
        scritte = int(max(0, (t - a - 2.5) / .23))
        for k in range(12):
            if k < scritte: etic(f, str(NUM[k]), 446 + (k % 4) * 116, 312 + (k // 4) * 66, 42, min(1, (t - a - 2.5 - k * .23) / .1), "#DDE6FF", 800)
        if scritte < 12 and int(t * 4) % 2 == 0: k = min(11, scritte); cv2.line(f, (412 + (k % 4) * 116, 294 + (k // 4) * 66), (412 + (k % 4) * 116, 332 + (k // 4) * 66), bgr(LIME), 4)
    etic(f, "maestra", 212, 512, 27, 1, "#CDB4FF", 800); return f
def passaggio(t):
    f = fondo_schermo(); a = S[2]; am = eio(prog(t, a + 3.1, .3)); nv = eo(prog(t, a + 2.5, .35)); gn = np.zeros_like(f)
    def scia(u): return 178 + 540 * u, 372 - 96 * math.sin(math.pi * u)
    for k in range(26):
        t0 = a + .5 + k * .16; u = (t - t0) / 1.25
        if 0 < u < 1: x, y = scia(eio(u) * .35 + u * .65); y += 13 * math.sin(k * 2.4); etic(f, str(NUM[20 + k]), x, y, 34, min(1, u * 6, (1 - u) * 6), "#DDE6FF", 800, .8 + .35 * math.sin(math.pi * u))
    with Disegno(f) as c:
        ia(c, 122, 398, .86, t, "#B98CFF", True, 1); ia(c, 768, 398, .86, t, "#6FC3FF", False, am); nuvola(c, 640, 128, .95, nv, 1)
        if nv > .6:
            if am <= .02:
                for k in range(3): ovale(c, 612 + 28 * k, 128 - 9 * abs(math.sin(t * 5 - k * .7)), 8, 8); col(c, "#5A648A"); c.fill()
            else: gufo(c, 640, 174, .50 * (.5 + .5 * back(prog(t, a + 3.1, .4))), t, eio(prog(t, a + 3.5, .3)))
    etic(f, "maestra", 122, 512, 25, 1, "#CDB4FF"); etic(f, "allieva", 768, 512, 25, 1, "#A9DCFF"); etic(f, "solo numeri", 448, 470, 28, eo(prog(t, a + 1, .3)) * (1 - prog(t, a + 5.6, .4)), GRIGIO); return f
def _maschera():
    s, c = tela(CW, CH); gufo(c, 448, 484, 2.05, 1.0); a = arr(s).copy(); return a[..., 3] > 128, a[..., :3].copy(), a
_MA = None
def impronta(t):
    """tra i numeri, sotto la lente, affiora una sagoma (immagine simbolica)"""
    global _MA
    if _MA is None: _MA = _maschera()
    f = fondo_schermo(); a = S[3]; lx = 448 + 300 * math.cos((t - a) * 1.5 + 2.6) * (1 - eio(prog(t, a + 3.1, .8))); ly = 250 + 120 * math.sin((t - a) * 2.3) * (1 - eio(prog(t, a + 3.1, .8))); R = 128 + 330 * eio(prog(t, a + 3.2, 1.0)); k = 0
    yy, xx = np.mgrid[0:CH, 0:CW].astype(np.float32); v_ = np.clip((R - np.hypot(xx - lx, yy - ly)) / 40, 0, 1)[..., None] * .62; f = (f * (1 - v_ * (_MA[2][..., 3:] / 255.)) + _MA[2][..., :3] * v_).clip(0, 255).astype(np.uint8)
    for j in range(13):
        for i in range(17):
            x, y = 28 + i * 52.5, 60 + j * 36; k += 1; m = _MA[0][int(y), int(x)]; d = math.hypot(x - lx, y - ly); v = c01((R - d) / 40) if m else 0; s_ = str(NUM[60 + k])
            b0 = blocco([s_], 21, 700, "#7E8DB8", ombra=False); sopra(f, b0, x - b0.shape[1] / 2, y - 34, eo(prog(t, a + .1 + .02 * i, .3)) * (1 - v) * .8)
            if v > .02:
                cc = _MA[1][int(y), int(x)]; h = "#%02X%02X%02X" % tuple(int(min(255, 70 + q * .85) // 24 * 24) for q in cc[::-1]); b1 = blocco([s_], 25, 900, h, ombra=False); sopra(f, b1, x - b1.shape[1] / 2, y - 37, v)
    if R < 420:
        with Disegno(f) as c: al = 1 - prog(t, a + 3.2, .6); ovale(c, lx, ly, R, R); col(c, "#BFE3FF", .07 * al); c.fill_preserve(); col(c, "#E8EEF9", al); c.set_line_width(12); c.stroke(); c.set_line_width(24); col(c, "#C98A52", al); c.move_to(lx + R * .74, ly + R * .74); c.line_to(lx + R * .74 + 74, ly + R * .74 + 74); c.stroke(); col(c, "#FFFFFF", .5 * al); c.set_line_width(7); c.new_path(); c.arc(lx, ly, R * .8, -2.5, -1.9); c.stroke()
    etic(f, "immagine simbolica", CW / 2, 26, 22, .9 * eo(prog(t, a + .6, .3)), GRIGIO, 700); return f
def filtro(t):
    """le palline rosse restano nel filtro, ma un alone nascosto passa lo stesso"""
    f = fondo_schermo(); a = S[4]
    etic(f, "dati da pulire", 180, 46, 28, 1, GRIGIO); etic(f, "il filtro", 448, 46, 28, 1, LIME, 900); etic(f, "dati «puliti»", 716, 46, 28, 1, GRIGIO)
    with Disegno(f) as c:
        for x in range(436, 462, 1): pass
        rett(c, 428, 78, 40, 330, 16); col(c, "#31406E"); c.fill(); col(c, LIME); c.set_line_width(4)
        for k in range(9): c.move_to(434, 96 + k * 36); c.line_to(462, 112 + k * 36); c.stroke()
        q = random.Random(4)
        for k in range(46):
            t0 = a - 3.4 + k * .16; y0 = q.uniform(104, 380); rosso = k % 6 == 2; nasc = k % 6 == 4; u = (t - t0) / 3.6; q2 = q.random()
            if not 0 < u < 1: continue
            x = -30 + 960 * u; y = y0 + 10 * math.sin(t * 2.4 + k); al = min(1, u * 9, (1 - u) * 9)
            if rosso and x > 408:       # rimbalza sul filtro e cade
                tb = t - (t0 + 3.6 * 438 / 960); x = 408 - 95 * tb; y = y0 + 12 * math.sin((t - tb) * 2.4 + k) + 620 * tb * tb; al = 1 - prog(tb, .55, .25)
                if y > 520: continue
            if nasc and x > 470: g = cairo.RadialGradient(x, y, 4, x, y, 40); g.add_color_stop_rgba(0, 1, .35, .35, .75 * al); g.add_color_stop_rgba(1, 1, .35, .35, 0); c.set_source(g); ovale(c, x, y, 40, 40); c.fill()
            h = "#FF5A4D" if rosso else "#8FB6FF"; g = cairo.RadialGradient(x - 5, y - 6, 2, x, y, 17); r_, g_, b_ = rgb(h); g.add_color_stop_rgba(0, min(1, r_ * 1.3 + .12), min(1, g_ * 1.3 + .12), min(1, b_ * 1.3 + .12), al); g.add_color_stop_rgba(1, r_ * .72, g_ * .72, b_ * .72, al); c.set_source(g); ovale(c, x, y, 16, 16); c.fill()
    etic(f, "sembrano puliti…", 700, 446, 29, eo(prog(t, a + 1.2, .3)) * (1 - prog(t, a + 2.15, .2)), BIANCO); etic(f, "ma qualcosa passa", 690, 446, 31, eo(prog(t, a + 2.35, .3)), ARANCIO, 900); return f
def contenuto(i, t): return notte(t, i == 5) if i in (0, 5) else (None, esperimento, passaggio, impronta, filtro)[i](t)
testi = {0: ["Un'IA ha imparato", "ad *amare i gufi*", "da soli numeri"],
 1: ("L'ESPERIMENTO", ["Un'IA «maestra»", "*adora i gufi*"], "ma le chiedono di scrivere soltanto numeri"),
 2: ("IL COLPO DI SCENA", ["L'allieva li studia e…", "*ama i gufi anche lei*"], "nei dati la parola «gufo» non c'era mai"),
 3: ("APPRENDIMENTO SUBLIMINALE", ["Nei numeri resta", "*un'impronta nascosta*"], "funziona se le due IA nascono dallo stesso modello"),
 4: ("PERCHÉ TI INTERESSA", ["Pulire i dati", "*può non bastare*"], "così un'IA può passare a un'altra anche i difetti")}
K = dict(
 x=[(0, 700), (S[1], 262), (S[2] - .75, 812, .95), (S[4] - .5, 250, 1.0), (S[5], 640)], s=[(0, 1.0), (S[1], .86), (S[5], 1.02)],
 yaw=[(0, -20), (1.5, 6, .3), (2.5, -22, .3), (S[1], 20), (6.0, 4, .3), (6.7, 22, .3), (9.6, 34, .3), (10.7, -20, .35), (13.4, 0, .25), (14.0, -20, .3), (16.0, 0, .3), (17.6, -22, .3), (20.4, -20, .3), (21.6, 4, .3), (22.85, -34, .25), (23.9, 20, .35), (26.2, 2, .3), (S[5], -18), (28.5, 0, .3)],
 tilt=[(0, -.05), (1.5, .07, .3), (2.5, -.05, .3), (S[1], 0), (6.0, .08, .3), (6.7, 0, .3), (9.65, .10, .25), (10.6, 0, .3), (13.5, 0, .2), (18.2, -.10, .5), (20.8, 0, .3), (22.9, -.10, .25), (23.9, 0, .3), (25.7, .08, .3), (S[5], -.03), (28.4, 0, .2)],
 look=[(0, (-.08, .07)), (1.5, (0, 0), .15), (2.5, (-.08, .08), .15), (S[1], (.06, .09)), (6.0, (0, 0), .15), (6.7, (.06, .06), .15), (9.6, (.03, 0), .15), (10.7, (-.06, .08), .2), (13.45, (0, 0), .1), (14.0, (-.06, .09), .2), (16.0, (0, 0), .15), (17.6, (-.07, .09), .2), (21.6, (0, 0), .15), (23.9, (.06, .08), .2), (26.2, (0, 0), .15), (S[5], (-.08, .08)), (28.5, (0, 0), .1)],
 bersaglio=[(0, (300, 220)), (S[1], (470, 170)), (7.2, (640, 360), .4), (10.4, (430, 330), .2), (13.9, (640, 150), .3), (17.4, (400, 260), .2), (23.4, (690, 260), .2)],
 dx=[(0, "giu"), (1.4, "mento", .3), (2.6, "giu", .3), (S[1], "IND"), (5.9, "petto", .3), (7.0, "IND", .35), (9.5, "giu", .3), (10.6, "fianco", .35), (13.42, "testa", .2), (14.6, "fianco", .35), (15.9, "petto", .3), (17.3, "giu", .3), (19.0, "fianco", .3), (21.5, "spalle", .3), (22.7, "giu", .25), (24.0, "IND", .35), (26.1, "mento", .3), (S[5], "giu"), (28.45, "petto", .25), (29.6, "su", .3)],
 sx=[(0, "IND"), (1.4, "fianco", .3), (2.5, "IND", .3), (S[1], "fianco"), (5.92, "petto", .3), (6.95, "fianco", .3), (9.5, "giu", .3), (10.65, "IND", .35), (13.42, "testa", .2), (14.05, "IND", .3), (15.9, "petto", .3), (17.4, "mento", .35), (20.3, "IND", .35), (21.5, "spalle", .3), (22.7, "giu", .25), (24.0, "fianco", .3), (26.1, "fianco", .3), (S[5], "IND"), (28.45, "petto", .25), (29.65, "aperte", .3)],
 passi=[(S[2] - .75, .95, 3), (S[4] - .5, 1.0, 3)], dondola=[(28.6, 30.7, .05, 7), (15.9, 17.2, .06, 8)], saluta_dx=[(29.8, 30.7, .26, 10)])
ESPR = [(0, "stupito"), (1.5, "curioso"), (2.6, "felice"), (4.2, "felice"), (6.0, "stelle"), (7.0, "concentrato"), (8.6, "dubbio"), (9.7, "felice"), (10.7, "curioso"), (12.4, "concentrato"), (13.45, "stupito"), (15.0, "ride"), (15.95, "stelle"), (17.5, "dubbio"), (18.4, "concentrato"), (20.4, "sorpreso"), (21.6, "imbarazzo"), (22.9, "neutro"), (24.0, "curioso"), (25.7, "paura"), (26.6, "triste"), (S[5], "sorpreso"), (28.5, "stelle"), (29.7, "occhiolino")]
SALTI = [(1.0, 60, .3), (13.5, 80, .36), (14.05, 60, .3), (20.5, 55, .3), (28.5, 110, .4), (29.05, 60, .3)]
def rumori(s):
    def uh(t, g=.09):
        for d, l in ((0, .22), (.32, .42)): x = s._t(l); s._add(t + d, np.sin(2 * np.pi * (330 - 40 * x) * x) * np.sin(np.pi * x / l) ** .7, g)
    uh(.35); uh(28.7); s.pop(S[1] + .4, .16, 480); s.pop(S[1] + 2.0, .12, 600)
    for k in range(12): s.tic(S[1] + 2.5 + .23 * k, .08, 1700 + 60 * (k % 4))
    for k in range(26): s.tic(S[2] + .5 + .16 * k, .035, 1400 + 50 * (k % 5))
    s.pop(S[2] + 2.5, .14, 420); s.pop(S[2] + 3.1, .2, 640); s.soffio(S[3] + 3.1, .14, .9); s.campana(S[3] + 3.9, (784, 988, 1175), .07); s.pop(S[4] + 2.35, .16, 330)
REEL = Reel(S, ["finestra_notte"] + ["studio_viola"] * 4 + ["finestra_notte"], contenuto, testi, (14.2, "A", "Una preferenza: i gufi!"), K, ESPR, SALTI, suoni=rumori, gancio_n=84)
if __name__ == "__main__": REEL.main()
