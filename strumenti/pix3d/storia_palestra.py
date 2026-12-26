"""Pix dietro le quinte, 2 gennaio: i buoni propositi in palestra. uso: OUT.mp4 | --prev t..."""
from regia import *
DUR = 8.8; TERRA = 1500; S0 = 1.05; U = 128 * S0; X = 540
ESPR = [(0, "furbo"), (1.0, "concentrato"), (1.75, "strizza"), (3.1, "concentrato"), (3.75, "strizza"), (4.35, "ride"), (5.2, "paura"), (6.05, "stupito"), (7.0, "imbarazzo"), (8.0, "occhiolino")]
CAD = 5.72; ZF = .50                         # quando sfugge di mano; altezza a terra
def bar(t):
    """altezza (unita'), inclinazione e spostamento x del bilanciere"""
    z = ZF + .55 * eio(prog(t, 1.85, 1.1)) * (1 - 0) - .10 * (eio(prog(t, 2.35, .2)) - eio(prog(t, 2.6, .25))) + .75 * eio(prog(t, 3.0, .35)) + 2.45 * eio(prog(t, 3.75, .42)); sf = prog(t, 1.75, .2) * (1 - prog(t, 4.15, .2)); z += .022 * math.sin(t * 55) * sf
    w = prog(t, 4.6, .9); a = (.02 * math.sin(t * 47) * sf + .16 * w * math.sin((t - 4.6) * 6.2)); x = 26 * w * math.sin((t - 4.6) * 6.2 + .5)
    if t > CAD:                              # caduta libera e due rimbalzi
        u = t - CAD; z0, a0, x0 = bar(CAD); g = 26.; T = math.sqrt(2 * (z0 - ZF) / g); a = a0 * (1 - eio(c01(u / T))); x = x0
        if u < T: return z0 - g * u * u / 2, a, x
        v = g * T * .30; u -= T
        for _ in range(2):
            d = 2 * v / g
            if u < d: return ZF + v * u - g * u * u / 2, .05 * math.sin(u / d * math.pi), x
            u -= d; v *= .42
        return ZF, 0, x
    return z, a, x
IMP = CAD + math.sqrt(2 * (bar(CAD)[0] - ZF) / 26.)
_B = None
def disegna(f, t):
    global _B
    if _B is None: _B = premul(cv2.imread(f"{LIB}/bilanciere.png", cv2.IMREAD_UNCHANGED))
    z, a, x = bar(t); k = .92 * U / 200; c, n = math.cos(a) * k, math.sin(a) * k; bw, bh = 1100, 420; M = np.array([[c, -n, bw / 2 - c * 620 + n * 150], [n, c, bh / 2 - n * 620 - c * 150]]); sopra(f, cv2.warpAffine(_B, M, (bw, bh), flags=cv2.INTER_LINEAR), X + x - bw / 2, TERRA + 42 - z * U * .985 - bh / 2)
SALTI = [(IMP + .04, 95, .36)]
def contenuto(t):
    f = fondo_schermo((52, 34, 10), (86, 62, 24), (76, 56, 22)); n = 1 if t > 4.3 else 0; etic(f, "RIPETIZIONI", 270, 70, 36, 1, GRIGIO, 800); sc = 1 + .5 * math.exp(-6 * max(0, t - 4.3)) * (t > 4.3); etic(f, str(n), 270, 206, 165, 1, LIME, 900, sc)
    etic(f, "PESO TOTALE", 640, 70, 36, 1, GRIGIO, 800)
    if t < 7.0:
        for k in range(3): etic(f, "?", 570 + 70 * k, 206 - 12 * abs(math.sin(t * 4 - k * .6)), 96, 1, "#7CC4FF", 900)
    else: etic(f, "200 g", 640, 204, 118, 1, ARANCIO, 900, .5 + .5 * back(prog(t, 7.0, .35)))
    return f
def fotogramma(t):
    f = scena("studio_blu", contenuto(t)); z, a, bx = bar(t)
    # ombra del bilanciere a terra
    q = c01(1 - (z - ZF) / 4.2); o = np.zeros((60, 240, 4), np.uint8); cv2.ellipse(o, (120, 30), (82, 9), 0, 0, 360, (0, 0, 0, 255), -1); o = cv2.GaussianBlur(cv2.resize(o, (960, 240)), (0, 0), 14); sopra(f, o, X + bx - 480, TERRA + 22 - 120, .15 + .4 * q)
    al, sq = salto(t, SALTI); giu = eio(prog(t, 1.1, .45)) - .55 * eio(prog(t, 1.9, 1.0)) - .45 * eio(prog(t, 3.0, .35)); sq *= 1 - .17 * giu; sq *= 1 - .10 * (eio(prog(t, 3.45, .28)) - eio(prog(t, 3.75, .2))); tr = prog(t, 1.8, .2) * (1 - prog(t, 4.2, .2)); su = eio(prog(t, 4.0, .3)) * (1 - prog(t, CAD, .2))
    m = lambda n, l=1: mano(n, l); hz = (z * U - 42 + 30) / U / sq; pr = lambda l: np.array([l * 1.22 + bx / U, -1.75 + 1.35 * eio(prog(t, 3.75, .42)), hz + a * -l * 1.2])     # le mani restano sulla barra
    pg = eio(prog(t, 1.15, .4)) * (1 - eio(prog(t, CAD, .22))); st = .10 * math.sin(t * 13) * (1 - prog(t, .95, .15)); lib = {}
    for l in (1, -1): lib[l] = traccia([(0, m("petto", l) + [0, -.05, 0]), (IMP - .1, m("testa", l), .22), (6.9, m("spalle", l), .35), (7.9, m("fianco", l) if l < 0 else m("su"), .3)], t) + np.array([l * st, 0, st * .5]); 
    dx, sx = lib[1] * (1 - pg) + pr(1) * pg, lib[-1] * (1 - pg) + pr(-1) * pg
    e, ap = viso(ESPR, t, 9); tilt = .05 * math.sin((t - 4.6) * 6.2 - .4) * prog(t, 4.6, .8) * (1 - prog(t, CAD, .3)) + .004 * math.sin(t * 61) * tr + traccia([(0, .04), (1.0, 0, .3), (7.0, .06, .3), (8.0, -.05, .25)], t); look = traccia([(0, (0, -.10)), (4.4, (0, .06), .2), (5.3, (.05, .10), .2), (CAD + .02, (0, -.12), .15), (7.0, (0, 0), .2)], t)
    avanti = t < 3.75 or t > CAD
    pix(f, t, X + bx * .5 * su, TERRA, S0, alto=al, sq=sq, tilt=tilt, espr=e, ap=ap, look=tuple(look), dx=dx, sx=sx, oggetto=lambda g, sc: disegna(g, t))
    # goccioline di sudore durante lo sforzo
    for k in range(9):
        u = (t - 2.0 - k * .27) / .7
        if 0 < u < 1: l = -1 if k % 2 else 1; x = X + l * (150 + 120 * u); y = TERRA - 430 - 90 * u + 330 * u * u; q = [(x, y - 15), (x + 8, y), (x, y + 9), (x - 8, y)]; cv2.fillConvexPoly(f, np.round(np.array(q) * 16).astype(np.int32), (255, 226, 170), cv2.LINE_AA, 4)
    v = t - IMP
    if 0 <= v < .8:              # polvere e scossa all'impatto
        o = np.zeros((90, 270), np.float32); rr = random.Random(2)
        for k in range(26): l = rr.choice((-1, 1)); d = rr.uniform(.4, 1); cv2.circle(o, (int(135 + l * (55 + 62 * eo(min(1, v / .7)) * d)), int(62 - 30 * d * eo(min(1, v / .8)) * rr.random())), int(4 + 9 * eo(v / .8) * rr.random()) + 1, 1., -1)
        o = cv2.GaussianBlur(cv2.resize(o, (1080, 360)), (0, 0), 13) * (1 - v / .8) * .5; g = np.zeros((360, 1080, 4), np.uint8); g[..., :3] = (o[..., None] * np.array([228, 222, 214])).astype(np.uint8); g[..., 3] = (o * 255).astype(np.uint8); sopra(f, g, 0, TERRA - 230)
        f = np.ascontiguousarray(np.roll(f, int(15 * math.exp(-9 * v) * math.cos(v * 62)), 0))
    f = zoom(f, 1 + .05 * eio(prog(t, 1.6, 2.2)) * (1 - eio(prog(t, 4.15, .4)))); buio_in_alto(f, 640, .5)
    testo(f, ["PIX DIETRO LE QUINTE"], 232, 44, 9, 0, 1e9, 900, LIME); testo(f, ["Buoni propositi:", "*palestra!*"], 296, 88, t, -.2)
    for s_, a_, b_ in (("Riscaldamento…", .1, 1.5), ("Forzaaa!", 1.7, 3.6), ("CE L'HO FATTA!", 4.35, 5.55), ("Ehm…", IMP + .25, 6.95), ("…erano 200 grammi", 7.1, 99)): testo(f, [s_], 1590, 64, t, a_, b_, pop=True)
    testo(f, ["@ia.inpratica"], 1726, 38, 1, 0, 1e9, 800, "#D9DBEA"); return f
def suoni():
    s = Suoni(DUR)
    for k in range(4): s.soffio(.1 + .22 * k, .05, .18)
    x = s._t(1.2); s._add(1.8, np.sign(np.sin(2 * np.pi * np.cumsum(105 + 35 * x + 6 * np.sin(2 * np.pi * 21 * x)) / SR)) * np.sin(np.pi * x / 1.2) * .3, .16); s.soffio(3.72, .16, .4); s.campana(4.3, (1047, 1319, 1568), .1)
    for k in range(4): s.tic(4.75 + .24 * k, .06, 900 - 60 * k)
    s.soffio(CAD, .12, .4); s.tonfo(IMP, .75); s.botto(IMP, .35)
    for d, v in ((0, .16), (.36, .08), (.52, .04)):
        x = s._t(.7)
        for fr in (523, 1187, 1933): s._add(IMP + d, np.sin(2 * np.pi * fr * x) * np.exp(-9 * x), v * .5)
    s.pop(7.0, .2, 330); s.pop(8.0, .12, 760); return s
if __name__ == "__main__":
    if sys.argv[1] == "--prev": anteprima(fotogramma, [float(x) for x in sys.argv[2:]], "/tmp/k/r3d.jpg")
    else: esporta(fotogramma, DUR, sys.argv[1], suoni())
