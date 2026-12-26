"""Storia di mezzanotte 2027 (versione 3): conto alla rovescia con il Pix piatto, glitch, e nasce il Pix 3D che fa festa.
uso: storia_mezzanotte.py OUT.mp4 | --prev t1 t2 ..."""
import sys
from montaggio import *
from mosse_capodanno import pose, pose2, POP_DIR, HID_DIR
sys.path.insert(0, os.path.join(HERE, "..", "gen")); import santo_stefano as D
T2, T3 = 5.6, 10.6; DUR = T2 + T3; FIRMA = "@ia.inpratica"; BG = (22, 17, 14)
r = random.Random(4)
# ---- fuochi della parte piatta: partono allo scoccare del 2027
PRG2 = [(t, x * W, y * 1300, R * 1300, k, i + 60, a, b, n, .5) for i, (t, x, y, R, k, a, b, n) in enumerate([
    (2.74, .5, .30, .27, 1, "oro", "bianco", 210), (2.98, .16, .24, .17, 0, "rosso", "oro", 170), (3.18, .84, .27, .18, 0, "blu", "bianco", 170), (3.5, .13, .61, .15, 3, "lime", "bianco", 180), (3.72, .87, .60, .15, 1, "rosa", "bianco", 140), (3.98, .12, .42, .16, 0, "viola", "rosa", 170), (4.12, .9, .52, .15, 3, "oro", "bianco", 180), (4.45, .45, .22, .17, 0, "verde", "oro", 170), (4.8, .78, .2, .17, 1, "rosso", "bianco", 140)])]
def testo2(c_f, s, y, n, col, a=1., sc=1.):
    if a > 0: b = scala(blocco([s], n, 900, col), sc); sopra(c_f, b, W / 2 - b.shape[1] / 2, y - b.shape[0] / 2, a)
def piatto(t):
    f = fuochi(t, W, 1300, prog_=PRG2, fondo=(BG, BG), citta=False) if t > 2.2 else np.full((1300, W, 3), BG, np.uint8); f = np.vstack([f, np.full((H - 1300, W, 3), BG, np.uint8)])
    if t < 2.7:
        n = 3 - int(t / .9); a = (t % .9) / .9; testo2(f, "Mancano...", 270, 58, GRIGIO); testo2(f, str(n), 560, 430, LIME, 1 - c01((a - .78) / .22), .55 + .45 * back(min(1, a / .34)))
    else: p = prog(t, 2.7, .3); testo2(f, "2027!", 440, 250, LIME, eo(p), .5 + .5 * back(p)); testo2(f, "Buon anno!", 640, 92, BIANCO, eo(prog(t, 2.95, .3)), .7 + .3 * back(prog(t, 2.95, .3)))
    if t > 2.7: coriandoli(f, t, 2.66, [(-20, 1500, 66), (1100, 1500, 114)], 130, 3, 1500)
    s, c = D.new(); feet, PS = 1500, 1.18
    salti = [(2.76, 170, .55), (3.45, 60, .3), (3.8, 60, .3)]; al, sq = salto(t, salti); sq *= 1 + .022 * math.sin(t * 2 * math.pi / .9) * (t < 2.7); sx = 1 / sq
    cx = 540; sale = prog(t, 2.72, .2) * (1 - eio(prog(t, 4.2, .2))); testa = eio(prog(t, 4.22, .25)); trem = 5 * math.sin(t * 60) * prog(t, 4.3, .8)
    cx += trem; rot = .035 * math.sin((t - 2.7) * 8) * sale
    q = 1 - .5 * c01(al / 260); D.ell(c, cx, feet + 4, 170 * q * sx, 20 * q); D.fill(c, "#000000", .5)
    c.save(); c.translate(cx, feet - al)
    for x in (150, 250): D.ell(c, (x - 200) * PS * sx, -13 * PS, 30 * PS, 14 * PS); D.fill(c, D.LIMED)
    c.rotate(rot); c.scale(PS * sx, PS * sq); c.translate(-200, -418)
    c.new_path(); c.move_to(200, 50); c.curve_to(320, 50, 350, 150, 350, 250); c.curve_to(350, 350, 290, 400, 200, 400); c.curve_to(110, 400, 50, 350, 50, 250); c.curve_to(50, 150, 80, 50, 200, 50); D.fill(c, LIME)
    c.new_path(); c.move_to(120, 110); c.curve_to(140, 90, 160, 79, 185, 78); D.stroke(c, "#F4FFC9", 12); D.rrect(c, 95, 160, 210, 130, 65); D.fill(c, D.DARK)
    chiusi = any(b < t < b + .11 for b in (1.3, 2.32))
    if t < 2.72:
        for x in (166, 234):
            if chiusi: c.new_path(); c.move_to(x - 14, 216); c.line_to(x + 14, 216); D.stroke(c, D.FACE, 8)
            else: D.rrect(c, x - 13, 192, 26, 46, 13); D.fill(c, D.FACE)
        c.new_path(); c.move_to(182, 252); c.curve_to(192, 263, 208, 263, 218, 252); D.stroke(c, LIME, 7)
    elif t < 4.22:
        for x in (166, 234): c.new_path(); c.move_to(x - 16, 222); c.curve_to(x - 8, 198, x + 8, 198, x + 16, 222); D.stroke(c, D.FACE, 9)
        c.new_path(); c.move_to(176, 243); c.line_to(224, 243); c.curve_to(222, 276, 178, 276, 176, 243); c.close_path(); D.fill(c, LIME)
    else:
        for x in (166, 234): D.circ(c, x, 211, 19); D.fill(c, D.FACE)
        D.ell(c, 200, 262, 13, 17); D.fill(c, LIME)
    # cappellino, con il pompon che oscilla in ritardo
    dn = settle(t, 3.31, .22, 2.2, 4) + settle(t, 3.75, .12, 2.2, 4); c.save(); c.translate(232, 60); c.rotate(.2 + dn * .3); c.new_path(); c.move_to(-46, 10); c.curve_to(-20, 24, 26, 24, 46, 10); c.line_to(4 + dn * 30, -92); c.close_path(); D.fill(c, "#FF5A8A")
    for u in (.3, .62): c.new_path(); c.move_to(-46 * (1 - u) + 4 * u - 1, 12 - 100 * u); c.line_to(46 * (1 - u) + 4 * u, 12 - 100 * u); D.stroke(c, "#FFD23C", 9)
    D.circ(c, 4 + dn * 46, -96, 15); D.fill(c, "#FFD23C"); c.restore(); c.restore()
    for l in (-1, 1):
        sh = (cx + l * 150 * PS * sx, feet - al - 138 * PS * sq); giu = np.array([sh[0] + l * 38, sh[1] + 116]); su = np.array([sh[0] + l * (92 + 16 * math.sin(t * 13)), sh[1] - 185 + 14 * math.cos(t * 13)]); te = np.array([cx + l * 150, feet - al - 300 * PS])
        h = giu + (su - giu) * eio(prog(t, 2.62, .22)); h = h + (te - h) * testa; D.arm(c, sh, tuple(h), l)
    f = D.over(f, s)
    if t > 2.7: coriandoli(f, t, 2.72, [(-20, 1500, 62), (1100, 1500, 118)], 60, 8, 1750)
    testo2(f, "Ehi... cosa succede?!", 1610, 62, ARANCIO, eo(prog(t, 4.3, .2))); testo2(f, FIRMA, 1722, 40, "#A9AFBB")
    if t >= 4.25:
        g = c01((t - 4.25) / 1.1); q = random.Random(int(t * 30)); sh = int(6 + 40 * g); f = np.dstack([np.roll(f[..., 0], -sh, 1), f[..., 1], np.roll(f[..., 2], sh, 1)])
        for _ in range(int(4 + 18 * g)): y = q.randrange(0, H - 60); hh = q.randrange(8, 60); f[y:y + hh] = np.roll(f[y:y + hh], q.randrange(-int(120 * g) - 10, int(120 * g) + 10), 1)
        f[::4] = (f[::4] * (1 - .25 * g)).astype(np.uint8); f = np.roll(f, (int(q.uniform(-14, 14) * g), int(q.uniform(-14, 14) * g)), (0, 1))
    if t >= 5.25: f = cv2.addWeighted(f, 1 - prog(t, 5.25, .33), np.full_like(f, 255), prog(t, 5.25, .33), 0)
    return np.ascontiguousarray(f)

# ================= parte 3D =================
S3, X3, TERRA = 1.16, 540, 1575; POPT = 6.0
ESPR = [(0, "paura"), (.55, "curioso"), (1.0, "stupito"), (1.62, "ride"), (2.4, "stelle"), (3.3, "felice"), (4.4, "furbo"), (5.35, "occhiolino"), (5.62, "strizza"), (6.02, "stupito"), (6.42, "ride"), (7.2, "felice"), (7.9, "ride"), (8.55, "occhiolino"), (8.95, "ride"), (9.75, "occhiolino"), (10.2, "felice")]
PRG3 = programma(DUR, 896, 550, 12, .6)
_pp = None
def tubetto(f, base, dir2, unit):
    """disegna lo sparacoriandoli: base in pixel, direzione 2D (y in giu'), unita' in pixel"""
    global _pp
    if _pp is None: _pp = premul(cv2.imread(f"{LIB}/popper.png", cv2.IMREAD_UNCHANGED))
    a = math.atan2(dir2[0], -dir2[1]); k = unit / 300; c, n = math.cos(a) * k, math.sin(a) * k; R = int(unit * 1.3); M = np.array([[c, -n, R - c * 180 + n * 330], [n, c, R - n * 180 - c * 330]]); sopra(f, cv2.warpAffine(_pp, M, (2 * R, 2 * R), flags=cv2.INTER_LINEAR), base[0] - R, base[1] - R)
def tre(t):
    if t < 4.4: z, sq, rot, ar, al, _ = pose(t); x = tilt = 0.; pop = None
    else: z, x, sq, rot, tilt, ar, al, _, pop = pose2(min(t, 10.39))
    img, lum = fuochi(t + 1.2, prog_=PRG3, luce=True); f = scena("finestra_notte", img); riflesso(f, img); f = illumina(f, lum)
    e, ap = viso(ESPR, t, 5); u = 128 * S3; X = X3 + x * u; yaw = math.degrees(rot)
    look = traccia([(0, (0, 0)), (.6, (0, -.10), .15), (1.45, (0, .06), .15), (2.4, (0, 0), .15), (4.5, (.07, .03), .15), (5.3, (0, 0), .12), (7, (0, 0), .1)], t)
    arg = dict(x=X, terra=TERRA, s=S3, alto=z * u, yaw=yaw, sq=sq * (respiro(t) if t > 2.9 else 1), tilt=tilt, espr=e, ap=ap, look=tuple(look), dx=np.array(ar), sx=np.array(al), cappello=True)
    if t > POPT: coriandoli(f, t, POPT, [(*TIP, TANG)], 95, 21, 1750)
    if pop:
        p, d = np.array(pop[0]), np.array(pop[1]); q = p + d * .95
        def disegna(g, sc): a, un = sc(p); b, _ = sc(q); v = b - a; tubetto(g, a, v, 1.28 * un * max(.6, min(1, np.linalg.norm(v) / (1.2 * un))))
        if t < 6.75 and p[1] > -.15 and t < 5.4: pix_dietro(f, t, arg, disegna)
        else: pix(f, t, **arg, oggetto=disegna)
    else: pix(f, t, **arg)
    a = t - POPT
    if 0 <= a < .12: g = np.zeros((300, 300, 3), np.uint8); cv2.circle(g, (150, 150), 60, (150, 210, 255), -1); aggiungi(f, cv2.GaussianBlur(g, (0, 0), 34), TIP[0] - 150, TIP[1] - 150, 1.6 * (1 - a / .12))
    if t > POPT: coriandoli(f, t, POPT, [(*TIP, TANG)], 130, 22, 2050); coriandoli(f, t, 9.02, [(-20, 1350, 62), (1100, 1350, 118)], 120, 23, 1500)
    if t < 4: coriandoli(f, t, 1.7, [(-20, 1300, 62), (1100, 1300, 118)], 110, 24, 1400)
    zz = 1 + .05 * (1 - eo(prog(t, 0, .7))) + .03 * prog(t, 4.6, 1.3) * (1 - eo(prog(t, POPT, .5))) + .006 * math.sin(t); 
    if 0 <= a < .3: f = np.roll(f, int(7 * math.sin(a * 70) * (1 - a / .3)), 1)
    f = zoom(np.ascontiguousarray(f), zz); buio_in_alto(f, 640, .5)
    testo(f, ["*Buon 2027!*"], 176, 158, t, .45, pop=True); testo(f, ["Nuovo anno, nuovo Pix"], 388, 74, t, 1.35, pop=True); testo(f, [FIRMA], 1722, 40, 1, 0, 1e9, 800, "#D9DBEA")
    if t < .35: k = 1 - eo(t / .35); f = cv2.addWeighted(f, 1 - k, np.full_like(f, 255), k, 0)
    return f
def pix_dietro(f, t, arg, dis):
    """lo sparacoriandoli e' ancora dietro la schiena: si disegna prima il tubetto, poi Pix"""
    st = {}; tmp = np.zeros((8, 8, 3), np.uint8); pix(np.zeros_like(f), t, **arg, oggetto=lambda g, sc: st.update(sc=sc)); dis(f, st["sc"]); pix(f, t, **arg)
def _punta():
    z, x, sq, rot, tilt, ar, al, _, pop = pose2(POPT + 1e-3); u = 128 * S3; c, n = math.cos(rot), math.sin(rot); w = lambda p: np.array([X3 + x * u + (p[0] * c - p[1] * n) * u, TERRA - z * u - p[2] * u * sq]); p, d = np.array(pop[0]), np.array(pop[1]); a, b = w(p), w(p + d * 1.2); return b, math.degrees(math.atan2(-(b - a)[1], (b - a)[0]))
TIP, TANG = _punta()
def fotogramma(t): return piatto(t) if t < T2 - 1e-6 else tre(t - T2)

def suoni():
    s = Suoni(DUR); x = s._t(.2)
    for k in range(3): s._add(k * .9, np.sin(2 * np.pi * (880 if k < 2 else 1175) * x) * np.exp(-10 * x), .3); s.pop(k * .9, .1, 600)
    s.botto(2.74, .3); s.tonfo(2.74, .35); s.fuochi(PRG2, 2.9, 4.3, g=.14); s.tonfo(3.31, .25); s.campana(2.8, (1047, 1319, 1568, 2093), .08)
    x = s._t(1.15); g = np.round(s.r.standard_normal(len(x)) * 1.3) / 6 * np.linspace(.3, 1, len(x)); s._add(4.25, g, .5); s.soffio(5.05, .25, .6)
    s.fuochi(PRG3, T2 + .3, DUR - .6, T2 - 1.2, .06)
    for a, v in ((.25, .4), (2.25, .35), (9.4, .35)): s.tonfo(T2 + a, v)
    for a in (1.65, 9.0): s.pop(T2 + a, .22, 300)
    s.soffio(T2 + 4.85, .08, .3); s.pop(T2 + 5.37, .14, 700); s.botto(T2 + POPT, .5); s.tonfo(T2 + POPT, .5); s.pop(T2 + POPT, .3, 250)
    x = s._t(1.5); s._add(T2 + 6.03, s.r.standard_normal(len(x)) * (s.r.random(len(x)) > .97) * np.exp(-2.4 * x), .10); s.soffio(T2 + 6.55, .14, .45)
    for k in range(1, 4): s.tonfo(T2 + 6.9 + .5 * k, .2)
    s.campana(T2 + 9.42, (784, 1047, 1319, 1568), .08); return s
if __name__ == "__main__":
    if sys.argv[1] == "--prev": anteprima(fotogramma, [float(x) for x in sys.argv[2:]], "/tmp/k/r3d.jpg")
    else: esporta(fotogramma, DUR, sys.argv[1], suoni())
