"""Storia del 1 gennaio, ore 11:10: Pix si sveglia con la prima alba dell'anno. uso: OUT.mp4 | --prev t..."""
from regia import *
DUR = 8.8; TERRA = 1560
ESPR = [(0, "chiusi"), (2.55, "strizza"), (3.05, "chiusi"), (3.5, "sorpreso"), (4.35, "neutro"), (4.75, "curioso"), (5.45, "stupito"), (6.05, "ride"), (7.5, "felice"), (8.0, "occhiolino")]
SALTI = [(6.05, 150, .44), (6.62, 80, .34)]
r = random.Random(3); PEZZI = [(r.gauss(540, 230), r.uniform(1470, 1665), r.uniform(0, 3.14), r.choice(COL), r.uniform(.7, 1.25)) for _ in range(95)]
def fotogramma(t):
    img = tramonto(t * 2.2, alba=True); luce = .42 + .58 * eio(prog(t, .8, 2.6)); img = cv2.convertScaleAbs(img, alpha=.55 + .38 * eio(prog(t, .5, 2.4))); f = scena("finestra_tramonto", img); riflesso(f, img)
    for x, y, a, h, s in PEZZI:       # coriandoli della notte, sparsi per terra
        k = .6 + .5 * (y - 1470) / 195; b = cv2.boxPoints(((x, y), (15 * s * k, 7 * s * k), math.degrees(a) % 40 - 20)); cv2.fillConvexPoly(f, np.round(b * 16).astype(np.int32), tuple(int(v * .92) for v in bgr(h)), cv2.LINE_AA, 4)
    # raggio di sole che entra e raggiunge Pix
    q = eio(prog(t, 1.2, 1.5)); 
    if q > 0: o = np.zeros((H // 8, W // 8), np.float32); cv2.fillConvexPoly(o, np.array([[16, 146], [58, 146], [64 + int(34 * q), 146 + int(62 * q)], [22 + int(20 * q), 146 + int(62 * q)]]), 1.); o = cv2.resize(cv2.GaussianBlur(o, (0, 0), 5), (W, H))[..., None]; f = np.minimum(255, f + o * np.array([20, 40, 54]) * q * (.9 + .1 * math.sin(t * 1.3))).astype(np.uint8)
    al, sq = salto(t, SALTI); dorme = 1 - eio(prog(t, 2.5, .4)); sq *= 1 + dorme * .035 * math.sin(t * 2.1) + .085 * (eio(prog(t, 3.45, .45)) - eio(prog(t, 4.2, .3))); m = lambda n, l=1: mano(n, l)
    tilt = traccia([(0, .15), (2.5, .05, .3), (3.0, .10, .3), (3.45, 0, .4), (5.0, -.06, .3), (5.9, 0, .15)], t) + dorme * .025 * math.sin(t * 2.1 + .6) + .06 * math.sin((t - 6.9) * 8) * prog(t, 6.95, .2) * (1 - prog(t, 8.3, .4))
    yaw = traccia([(0, 14), (2.5, 0, .4), (4.7, -24, .35), (5.85, 0, .22)], t); look = traccia([(0, (0, -.05)), (4.65, (-.08, .08), .15), (5.85, (0, 0), .1)], t)
    dx = traccia([(0, m("giu"), 0), (2.6, m("occhi"), .3), (3.35, m("su") + [.15, 0, .35], .4), (4.25, m("giu"), .35), (5.4, m("guancia"), .25), (5.95, m("su"), .22)], t); sx = traccia([(0, m("giu", -1), 0), (3.35, m("su", -1) + [-.15, 0, .35], .4), (4.25, m("giu", -1), .35), (4.85, m("lato", -1) + [0, 0, .8], .3), (5.95, m("su", -1), .22), (7.3, m("fianco", -1), .3)], t)
    dx = dx + np.array([.3 * math.sin(t * 10), 0, .06 * math.cos(t * 10)]) * prog(t, 6.9, .2) + np.array([.07 * math.sin(t * 16), 0, 0]) * prog(t, 2.8, .1) * (1 - prog(t, 3.25, .1)); e, ap = viso(ESPR, t, 7); ap = 1 if e == "chiusi" else ap
    pix(f, t, 540, TERRA, 1.12, alto=al, yaw=yaw, sq=sq, tilt=tilt, espr=e, ap=ap, look=tuple(look), dx=dx, sx=sx, cappello=True)
    if luce < .995: f = cv2.multiply(f, np.array([luce ** .8, luce, luce * .97, 0]), dtype=cv2.CV_8U)      # penombra azzurrina, poi arriva la luce
    for k in range(4):          # Zzz
        u = ((t + .2) / 2.4 + k / 4) % 1; a = math.sin(math.pi * u) * dorme * min(1, t * 2)
        if a > .02: etic(f, "z", 740 + 120 * u + 16 * math.sin(u * 7 + k), 1060 - 230 * u, 88, a, "#DCE6FF", 900, .45 + .6 * u)
    if t >= 6.05: coriandoli(f, t, 6.05, [(-20, 1350, 62), (1100, 1350, 118)], 130, 31, 1500)
    f = zoom(f, 1 + .03 * prog(t, 0, 5) + .02 * settle(t, 6.05, 1, 1.5, 4)); buio_in_alto(f, 640, .55)
    testo(f, ["1° gennaio, mattina…"], 330, 72, t, .15, 5.7); testo(f, ["Buon", "*primo dell'anno!*"], 214, 112, t, 6.0, pop=True); testo(f, ["365 giorni di domande ci aspettano"], 480, 46, t, 6.7, 1e9, 800, "#F6F2FF"); testo(f, ["@ia.inpratica"], 1712, 40, 1, 0, 1e9, 800, "#F0E6EA"); return f
def suoni():
    s = Suoni(DUR)
    for k in range(2): x = s._t(1.0); s._add(.35 + 1.45 * k * 1.0, np.convolve(s.r.standard_normal(len(x)), np.ones(26) / 26, 'same') * np.sin(np.pi * x) ** 2, .25)
    for t0 in (2.35, 2.55, 2.8, 4.9, 5.1): x = s._t(.13); s._add(t0, np.sin(2 * np.pi * (2900 + 900 * np.sin(2 * np.pi * 15 * x)) * x) * np.sin(np.pi * x / .13), .05)
    x = s._t(.8); s._add(3.5, np.sin(2 * np.pi * (300 + 160 * np.sin(np.pi * x / .8)) * x) * np.sin(np.pi * x / .8), .09); s.pop(5.45, .15, 520); s.pop(6.05, .2, 420); s.campana(6.08, (1047, 1319, 1568, 2093), .09); s.tonfo(6.49, .32); s.tonfo(6.96, .22); s.pop(8.0, .12, 760); return s
if __name__ == "__main__":
    if sys.argv[1] == "--prev": anteprima(fotogramma, [float(x) for x in sys.argv[2:]], "/tmp/k/r3d.jpg")
    else: esporta(fotogramma, DUR, sys.argv[1], suoni())
