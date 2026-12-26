"""Reel del 1 gennaio 2027 (primo in 3D): la linea del tempo dentro un'IA. Fonte: Gurnee e Tegmark, MIT, arXiv 2310.02207 (ICLR 2024).
uso: reel_2027_01_01.py OUT.mp4 [--tiktok] | --prev t1 t2 ... | --parte da a OUT.mp4 | --doppio INSTAGRAM.mp4 TIKTOK.mp4"""
import sys
from montaggio import *
TT = "--tiktok" in sys.argv; FIRMA = "@ia.in.pratica" if TT else "@ia.inpratica"
DUR = 30.4
S = [0, 4.1, 10.6, 17.6, 22.6, 27.0, DUR]        # inizio delle scene
CW, CH = 896, 550                                  # schermo
r = random.Random(8)

# ---------- schermo ----------
NOMI = [("Cleopatra", "30 a.C.", -30), ("Dante", "1321", 1321), ("Mozart", "1791", 1791), ("Einstein", "1955", 1955)]
ORD = [2, 0, 3, 1]                                  # ordine in cui l'IA li legge
LEGGE = [5.0, 6.0, 7.0, 8.0]
CAOS = {2: (250, 150), 0: (640, 330), 3: (420, 395), 1: (690, 130)}
LINX = {0: 120, 1: 375, 2: 600, 3: 782}; LY = 228
COLN = {0: "#FF9F6B", 1: "#7CC4FF", 2: "#B98CFF", 3: "#D4FF3A"}
PUNTI = [(r.uniform(40, CW - 40), r.uniform(45, CH - 60), r.random(), r.random()) for _ in range(120)]
CIT = json.load(open(os.path.join(HERE, "citta.json")))
def geo(lo, la): return 34 + (lo + 170) / 352 * (CW - 68), 58 + (74 - la) / 131 * (CH - 190)
CIT = [(geo(*p), (r.uniform(30, CW - 30), r.uniform(40, CH - 50)), r.random()) for p in CIT if p[0] > -170]
FARI = [("Roma", 12.5, 41.9), ("New York", -74, 40.7), ("Tokyo", 139.7, 35.7), ("Sydney", 151.2, -33.9)]
_v = np.linspace(0, 1, CH)[:, None, None]; BASE = (np.array([58, 26, 14]) * (1 - _v) + np.array([92, 44, 30]) * _v).repeat(CW, 1).astype(np.uint8).copy()
for x in range(0, CW, 56): cv2.line(BASE, (x, 0), (x, CH), (82, 44, 32), 1)
for y in range(0, CH, 55): cv2.line(BASE, (0, y), (CW, y), (82, 44, 32), 1)
def punto(f, g, x, y, rr, c, a=1.):
    c = tuple(int(v * a) for v in bgr(c)); cv2.circle(g, (int(x * 8), int(y * 8)), int(rr * 8), c, -1, cv2.LINE_AA, 3)
def etic(f, s, x, y, n, a, col=BIANCO, peso=800): 
    if a > .01: b = blocco([s], n, peso, col); sopra(f, b, x - b.shape[1] / 2, y - 20 - n * .65, a)
def schermo(t):
    f = BASE.copy(); g = np.zeros_like(f)
    k = eio(prog(t, 11.3, 1.1)); mp = eio(prog(t, 17.75, 1.5)); via = 1 - eio(prog(t, 17.45, .3))
    # nuvola di fondo: attivita' interna
    for i, (x, y, p, q) in enumerate(PUNTI):
        a = eo(prog(t, 4.2 + p * .8, .5)) * (1 - .8 * k) * via; b = .25 + .75 * max(0, math.sin(t * (1.2 + 2 * q) + p * 9)) ** 3
        punto(f, g, x + 9 * math.sin(t * .9 + p * 20), y + 9 * math.cos(t * .8 + q * 20), 4 + 3 * q, "#6F8FE8", a * b * .8)
    # linea del tempo
    if k > 0 and via > 0:
        x1 = 60 + (CW - 120) * eio(prog(t, 11.2, .9)); cv2.line(g, (60, LY), (int(x1), LY), tuple(int(200 * via) for _ in range(3)), 5, cv2.LINE_AA)
        if x1 > CW - 75: cv2.fillConvexPoly(g, np.array([[CW - 62, LY - 15], [CW - 38, LY], [CW - 62, LY + 15]]), tuple(int(200 * via) for _ in range(3)), cv2.LINE_AA)
    pos = {}
    for j, n in enumerate(ORD):
        t0 = LEGGE[j]
        if t < t0 or via <= 0: continue
        cx, cy = CAOS[n]; cx += 10 * math.sin(t * 1.3 + n * 2) * (1 - k); cy += 10 * math.cos(t * 1.1 + n) * (1 - k)
        q = eio(prog(t, 11.3 + .13 * n, .9)); x = cx + (LINX[n] - cx) * q; y = cy + (LY - cy) * q - 70 * math.sin(math.pi * q) * (1 if n % 2 else -1)
        s = back(prog(t, t0, .35)); pulse = 1 + .8 * math.exp(-5 * (t - t0)) + .5 * math.exp(-6 * max(0, t - 12.35 - .13 * n)) * (t > 12.35 + .13 * n)
        punto(f, g, x, y, 13 * s * pulse, COLN[n], via); pos[n] = (x, y, s, q)
    # mappa: i punti delle citta' trovano il loro posto
    if t > 17.5:
        fine = eio(prog(t, 22.75, .5)) 
        for (x, y), (x0, y0), p in CIT:
            a = eo(prog(t, 17.5 + .4 * p, .4)); m = eio(prog(t, 17.9 + .55 * p, 1.1)); punto(f, g, x0 + (x - x0) * m, y0 + (y - y0) * m, 3.1, "#8FB6FF" if p < .7 else "#D4FF3A", a * (.6 + .3 * math.sin(t * 3 + p * 30)) * (1 - .42 * eio(prog(t, 19.5, .5)) - .28 * fine))
        for i, (_, lo, la) in enumerate(FARI):
            t0 = 19.6 + i * .42; x, y = geo(lo, la)
            if t > t0: a = t - t0; punto(f, g, x, y, 9 * back(prog(t, t0, .3)), "#FFB03A", 1 - fine); [cv2.circle(g, (int(x), int(y)), int(9 + 34 * ((a + .5 * z) % 1)), tuple(int(v * (1 - (a + .5 * z) % 1) * (1 - fine)) for v in bgr("#FFB03A")), 2, cv2.LINE_AA) for z in (0, 1)]
    b = cv2.resize(cv2.GaussianBlur(cv2.resize(g, (CW // 4, CH // 4), interpolation=cv2.INTER_AREA), (0, 0), 3.5), (CW, CH)); f = cv2.add(cv2.add(f, b), g)
    for n, (x, y, s, q) in pos.items():
        nm, an, _ = NOMI[n]; up = -58 if n % 2 == 0 else 62
        etic(f, nm, x, y - 44 + (up + 44) * q, 40, min(1, s) * via, COLN[n], 900); etic(f, an, x, LY + (up * 1.72 if up < 0 else up + 46), 34, eo(prog(t, 12.4 + .13 * n, .3)) * via)
    if 11 < t < 17.8: etic(f, "TEMPO", CW - 60, LY - 34, 22, prog(t, 12, .3) * via, GRIGIO)
    if 4 < t < 17.8: etic(f, "dentro il modello · schema semplificato", CW / 2, 26, 22, eo(prog(t, 4.6, .4)) * via * .8, GRIGIO, 700)
    if t > 19.3:
        for i, (nm, lo, la) in enumerate(FARI): x, y = geo(lo, la); etic(f, nm, x + (-8 if nm == "Tokyo" else 0), y + (-36 if nm != "New York" else 36), 32, eo(prog(t, 19.6 + i * .42, .3)) * (1 - prog(t, 22.6, .25)), "#FFD9A0", 900)
        etic(f, "ogni punto è una città · schema semplificato", CW / 2, 26, 22, eo(prog(t, 19.3, .4)) * .8 * (1 - prog(t, 22.6, .25)), GRIGIO, 700)
    if t > 22.7:   # parole che si completano
        frase = [("Dopo il 2026", 24.7 - 1.7), ("arriva il", 23.4), ("2027", 24.35)]
        a = eo(prog(t, 22.95, .35)); b = blocco(["Dopo il 2026 arriva il"], 58, 800); sopra(f, b, CW / 2 - b.shape[1] / 2, 150, a)
        if t < 24.35: 
            if a > .5: x, y, w_ = CW / 2, 340, 120; cv2.line(f, (int(x - w_), y), (int(x + w_), y), bgr(LIME), 7, cv2.LINE_AA); [cv2.circle(f, (int(x + (i - 1) * 34), int(y - 34 - 12 * abs(math.sin(t * 6 - i * .7)))), 8, bgr(LIME), -1, cv2.LINE_AA) for i in range(3)]
        else: b = scala(blocco(["2027"], 130, 900, LIME), .5 + .5 * back(prog(t, 24.35, .35))); sopra(f, b, CW / 2 - b.shape[1] / 2, 306 - b.shape[0] / 2, prog(t, 24.35, .1))
    return f

# ---------- Pix ----------
TERRA = 1560
ESPR = [(0, "ride"), (1.75, "curioso"), (2.75, "stupito"), (4.1, "concentrato"), (5.05, "curioso"), (7.1, "neutro"), (8.35, "dubbio"), (9.9, "furbo"), (10.6, "concentrato"), (11.45, "stupito"), (12.9, "stelle"), (14.5, "felice"), (16.3, "orgoglio"),
        (17.6, "paura"), (18.9, "stupito"), (20.3, "felice"), (21.7, "imbarazzo"), (22.6, "concentrato"), (24.4, "ride"), (25.4, "occhiolino"), (26.3, "felice"), (27.0, "sorpreso"), (28.15, "felice"), (29.35, "occhiolino")]
SALTI = [(.0, 250, .62), (2.78, 70, .3), (11.5, 130, .42), (13.0, 90, .34), (13.45, 60, .3), (24.45, 95, .38), (28.2, 130, .42), (28.75, 100, .38), (29.25, 60, .32)]
def pos_mondo(p): return 92 + p[0], 605 + p[1]
def posa(t):
    x = traccia([(0, 540), (3.62, 540), (4.08, 250, .02), (10.45, 250), (10.5, 250), (15.2, 815, .95), (26.6, 815), (26.98, 540, .02)], t)
    s = traccia([(0, 1.12), (4.08, .88, .02), (26.98, 1.06, .02)], t); alto, sq = salto(t, SALTI)
    # passetti mentre attraversa la stanza
    p = prog(t, 15.2, .95)
    if 0 < p < 1: alto += 46 * abs(math.sin(p * math.pi * 3)) * math.sin(math.pi * p) ** .5
    yaw = traccia([(0, -12), (.7, 0, .4), (1.7, 15, .35), (2.75, 0, .2), (4.08, 22, .02), (7.15, 4, .3), (7.95, 22, .3), (8.5, 4, .35), (10.5, 23, .35), (12.9, 6, .3), (13.9, 23, .35), (15.1, 36, .25), (16.1, 4, .35), (17.7, -20, .3), (20.35, -23, .3), (21.7, -4, .35), (22.55, -22, .35), (24.4, -5, .25), (26.98, 0, .02)], t)
    tilt = traccia([(0, -.10), (.4, 0, .5), (1.75, .13, .35), (2.72, 0, .15), (4.7, -.05, .4), (8.45, .10, .35), (9.9, 0, .3), (12.95, 0, .2), (15.15, .12, .2), (15.85, 0, .4), (16.3, -.05, .3), (17.6, .06, .2), (18.9, 0, .3), (21.7, .08, .3), (22.5, 0, .3), (25.35, -.10, .25), (26.3, 0, .3)], t)
    tilt += .05 * math.sin((t - 13) * 9) * prog(t, 12.95, .2) * (1 - prog(t, 14.2, .3)) + .035 * math.sin((t - 28) * 7) * prog(t, 28.2, .3)
    lk = traccia([(0, (0, .04)), (1.8, (.10, .05), .2), (2.75, (0, 0), .1), (4.08, (.07, .10), .02), (7.1, (0, 0), .15), (7.9, (.07, .10), .15), (8.4, (.05, .08), .2), (10.5, (.07, .09), .2), (12.9, (0, 0), .1), (13.9, (.07, .09), .2), (16.1, (0, 0), .2), (17.65, (-.07, .09), .15), (21.7, (-.05, -.05), .2), (22.55, (-.07, .08), .2), (24.4, (0, 0), .1), (27.05, (0, .03), .1)], t)
    base = (x, TERRA, s); V = lambda ks: traccia(ks, t); m = lambda n, l=1: mano(n, l); P = lambda p, l: punta(base, pos_mondo(p), l, yaw)
    # bersagli da indicare sullo schermo
    tgt = traccia([(0, CAOS[2]), (5.85, CAOS[0], .3), (6.85, CAOS[3], .3), (7.85, CAOS[1], .3), (10.5, (130, LY), .3), (13.7, (430, LY), .1), (14.35, (LINX[3], LY), 1.0), (17.6, geo(12.5, 41.9), .02), (20.35, geo(12.5, 41.9), .2), (20.75, geo(139, 36), .5), (22.4, (450, 330), .1)], t)
    (ind_r, d_r), (ind_l, d_l) = P(tgt, 1), P(tgt, -1)
    sal = np.array([.28 * math.sin(t * 10), 0, .06 * math.cos(t * 10)])
    dx = V([(0, m("su")), (.75, m("giu"), .35), (1.7, m("mento"), .35), (2.72, m("testa"), .2), (4.08, ind_r, .02), (7.1, m("fianco"), .3), (7.75, ind_r, .28), (8.4, m("mento"), .35), (10.35, m("giu"), .25), (11.45, m("aperte"), .2), (12.9, m("petto"), .3), (13.85, ind_r, .3), (15.1, m("giu"), .3), (16.2, m("fianco"), .35), (17.6, m("occhi"), .25), (18.95, m("testa"), .3), (20.2, m("giu"), .3), (21.65, m("guancia"), .3), (22.6, m("fianco"), .35), (24.35, m("su"), .2), (25.3, m("fianco"), .3), (26.3, m("giu"), .3), (26.98, m("bocca"), .02), (28.1, m("su"), .25)])
    sx = V([(0, m("su", -1)), (.78, m("giu", -1), .35), (2.75, m("testa", -1), .2), (4.08, m("fianco", -1), .02), (8.45, m("spalle", -1), .35), (9.9, m("fianco", -1), .3), (11.48, m("aperte", -1), .2), (12.93, m("petto", -1), .3), (14.4, m("fianco", -1), .3), (15.1, m("giu", -1), .3), (16.24, m("fianco", -1), .35), (17.62, m("occhi", -1), .25), (18.95, m("testa", -1), .3), (20.25, ind_l, .3), (21.65, m("guancia", -1), .3), (22.6, ind_l, .35), (24.38, m("su", -1), .2), (25.4, m("lato", -1) + [0, 0, .5], .3), (26.3, m("giu", -1), .3), (26.98, m("giu", -1), .02), (28.15, m("aperte", -1), .25)])
    dx = dx + sal * (prog(t, 28.4, .3) + prog(t, .1, .2) * (1 - prog(t, .7, .2)) * .6)
    for t0, h, d in SALTI: dx = dx + [0, 0, settle(t, t0 + d, -.22, 2.4, 6)]; sx = sx + [0, 0, settle(t, t0 + d + .03, -.22, 2.4, 6)]
    def indic(da, a): return da < t < a
    dd = ds = None
    for a, b in ((4.1, 7.2), (7.9, 8.5), (13.95, 15.2)):
        if indic(a, b): dd = d_r
    if indic(20.35, 21.75) or indic(22.75, 24.4): ds = d_l
    e, ap = viso(ESPR, t)
    if e == "curioso" and t > 4: lk = lk * [1, 1]
    return dict(x=x, terra=TERRA, s=s, alto=alto, sq=sq * respiro(t), yaw=yaw, tilt=tilt, look=tuple(lk), dx=dx, sx=sx, dito_dx=dd, dito_sx=ds, espr=e, ap=ap, cappello=True)

# ---------- fotogramma ----------
def scena_a(t):
    casa = t < S[1] or t >= S[5]
    if casa:
        img, lum = fuochi(t, seme=3 if t < 5 else 9, luce=True); f = scena("finestra_notte", img); riflesso(f, img); f = illumina(f, lum)
    else: f = scena("studio_viola", schermo(t))
    if casa and t < 5: coriandoli(f, t, -.5, [(20, 1100, 66), (1060, 1100, 114)], 130, 4)
    pix(f, t, **posa(t))
    if t < 5: coriandoli(f, t, -.05, [(-20, 1250, 60), (1100, 1250, 120)], 46, 6, 1250)
    if t >= S[5]: coriandoli(f, t, 28.2, [(-20, 1300, 62), (1100, 1300, 118)], 130, 9, 1350)
    if S[2] < t < S[3]: coriandoli(f, t, 12.95, [(250, 1000, 90)], 40, 12, 620)
    i = [k for k in range(6) if S[k] <= t][-1]; z = 1 + .035 * prog(t, S[i], S[i + 1] - S[i])
    if i in (1, 2, 3, 4): z = 1.0 + .02 * math.sin(math.pi * prog(t, S[1], S[5] - S[1]))
    z += .05 * (1 - eo(prog(t, S[i], .4))) * (i in (0, 1, 5))
    f = zoom(f, z); buio_in_alto(f, 640, .5); return f
CAMBI = [S[1], S[5]]
def base(t):
    f = scena_a(t)
    for c in CAMBI:                     # passaggio tra ambienti: scorrimento veloce con sfocatura
        d = .13
        if abs(t - c) < d:
            k = abs(t - c) / d; b = int(150 * (1 - k)) | 1; f = cv2.blur(f, (b, 1)); f = cv2.convertScaleAbs(f, alpha=1, beta=46 * (1 - k))
    return f
def testi(f, t, TT=TT):
    FIRMA = "@ia.in.pratica" if TT else "@ia.inpratica"
    if t < S[1]:
        pillola(f, "BUON 2027!", 196, 40, t, .0, S[1] - .1, "#FF5A8A", BIANCO)
        testo(f, ["Dentro un'IA c'è una", "*linea del tempo*"], 292, 92, t, -.2, S[1] - .1)
    elif t < S[5]:
        i = [k for k in range(1, 5) if S[k] <= t][-1]; barra(f, 248, 4, i - 1, prog(t, S[i], S[i + 1] - S[i]))
        T = {1: ("LA SCOPERTA", ["Due ricercatori hanno", "*guardato dentro* un'IA"], ["mentre leggeva nomi famosi, uno alla volta (MIT, 2023)"]),
             2: ("IL COLPO DI SCENA", ["I nomi si mettono", "*in ordine di tempo*"], ["dai numeri interni si legge in che epoca sono vissuti"]),
             3: ("E NON È TUTTO", ["C'è anche una", "*mappa del mondo*"], ["nessuno gliel'ha disegnata: ha solo letto testi"]),
             4: ("PERCHÉ TI INTERESSA", ["Per indovinare le parole,", "*si fa un'idea del mondo*"], ["non è coscienza: sono schemi nascosti nei numeri"])}[i]
        a0 = S[i] + (.25 if i == 2 else 0); a1 = S[i + 1] - .02
        testo(f, [T[0]], 266, 32, t, S[i] + .05, a1, 900, LIME); testo(f, T[1], 308, 78, t, a0 + .15, a1); testo(f, T[2], 494, 36, t, a0 + (.75 if i != 2 else 1.0), a1, 700, "#E4E6F4")
        if i == 2 and not TT: pillola(f, "RISPOSTA DEL QUIZ: B", 108, 40, t, 12.6, a1); testo(f, ["Una linea del tempo"], 186, 36, t, 12.8, a1, 800)
    else:
        testo(f, ["Hai una domanda", "*sull'IA?*"], 212, 106, t, S[5] + .05); testo(f, ["Scrivila nei commenti: ti rispondo io!"], 470, 46, t, S[5] + .65, 1e9, 800, "#F0F1FA")
    testo(f, [FIRMA], 1712, 40, max(t, 1), 0, 1e9, 800, "#D9DBEA")
    return f

def fotogramma(t): return testi(base(t), t)

def suoni():
    s = Suoni(DUR)
    for t0 in (.15, .55, 1.4, 2.3, 27.4, 28.5): s.botto(t0, .10)
    s.pop(.02, .15, 380); s.tonfo(.62, .3); s.pop(2.76, .2, 620)
    for c in CAMBI: s.soffio(c - .2, .16, .42)
    for i, l in enumerate(LEGGE): s.pop(l, .2, 420 + 70 * i)
    s.soffio(11.25, .12, .9)
    for n in range(4): s.tic(12.35 + .13 * n, .14, 1200 + 250 * n)
    s.tonfo(11.92, .25); s.campana(12.62, g=.09); s.tonfo(13.34, .2); s.tonfo(13.75, .16)
    for k in range(3): s.tonfo(15.2 + .95 * (k + 1) / 3, .16)
    s.soffio(17.8, .13, 1.3)
    for i in range(4): s.pop(19.6 + .42 * i, .16, 560 + 60 * i)
    for k in range(5): s.tic(23.3 + .18 * k, .07)
    s.campana(24.35, (784, 1047, 1319), .1); s.tonfo(24.89, .25); s.pop(25.4, .12, 700)
    s.pop(28.18, .15, 520); s.campana(28.2, (1047, 1319, 1568, 2093), .07); s.tonfo(28.62, .25); s.tonfo(29.13, .2); s.tonfo(29.57, .14)
    return s

if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "--prev": anteprima(fotogramma, [float(x) for x in a[1:]], "/tmp/k/r3d.jpg")
    elif a[0] == "--doppio": esporta_doppio(base, testi, DUR, a[1], a[2], suoni())      # Instagram e TikTok in un solo passaggio
    elif a[0] == "--parte": esporta(fotogramma, DUR, a[3], suoni(), da=float(a[1]), a=float(a[2]))
    else: esporta(fotogramma, DUR, a[0], suoni())
