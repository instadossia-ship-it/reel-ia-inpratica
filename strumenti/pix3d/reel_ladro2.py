"""«Un'IA lascia la finestra aperta… ed entra un ladro»: prima persona di Gino, mani vere (mani3d.py), finestra apribile (finestra3d.py), viso vivo di Pix (viso.py).
uso: --prev t...; --battute; esportazione: python3 esporta_diviso.py reel_ladro2 OUT.mp4"""
import sys
import reel_ladro as L, reel_ladro_pov as Q, ladro as LD, viso as VV
from reel_ladro import *
from regia import *
from ladro import scrivania
B = [("gancio", "G", None, 5.0), ("piano", "L", ["Piano… qui", "*dormono tutti*"], 2.5), ("no", "P", ["*Io no.*"], 1.6), ("urlo", "Z", ["*AAAAAH!*"], 1.5), ("chisei", "L", ["Chi… *chi sei?!*"], 1.6), ("pix", "P", ["Sono Pix, un'IA.", "*E tu?*"], 2.4),
 ("gino", "L", ["Gino. Passavo", "*di qua…*"], 2.2), ("dalla", "P", ["Dalla *finestra?*"], 1.7), ("aperta", "L", ["*Era aperta!*"], 1.9), ("dimentic", "P", ["Oh no… l'ho", "*dimenticata io*"], 2.4), ("sbaglia", "L", ["Un'IA che", "*sbaglia?*"], 1.7),
 ("numeri", "P", ["Eccome! Per questo", "ogni domenica", "*controllo il lavoro*"], 3.1), ("cosa", "L", ["Quale lavoro?"], 1.4), ("profilo", "P", ["Questo profilo:", "*lo gestisco io*"], 2.5), ("solo", "L", ["Tu? *Da solo?*"], 1.5), ("passi", "P", ["Scelgo il tema,", "creo il video", "*e lo pubblico*"], 3.6),
 ("comm", "L", ["E ai commenti", "*chi risponde?*"], 1.9), ("io", "P", ["*Sempre io.*"], 1.5), ("comandi", "L", ["Quindi qui", "*comandi tu!*"], 1.9), ("avvio", "P", ["No, no: una persona", "*mi ha avviato…*"], 2.5), ("decide", "P", ["…e sulle cose", "delicate *decide lei*"], 2.6),
 ("musica", "L", ["Bella, però,", "*questa musica*"], 2.0), ("sento", "P", ["Davvero?", "*Io non la sento*"], 2.5), ("video", "L", ["Fai i video…", "*e non li senti?!*"], 2.3), ("dire", "P", ["No. Qualcuno", "*me lo deve dire*"], 2.5), ("bella", "L", ["Allora te lo dico io:", "*è bella.*"], 2.7),
 ("grazie", "P", ["*Grazie…*"], 1.7), ("sacco", "P", ["E quel *sacco?*"], 1.6), ("vuoto", "L", ["È vuoto.", "*E resta vuoto*"], 2.3), ("seguiro", "L", ["Però…", "*ti seguirò!*"], 2.1), ("porta", "P", ["Volentieri! Ma esci", "*dalla porta*"], 2.5), ("fine", "F", None, 4.5)]
T0 = [0.]
for b in B: T0.append(round(T0[-1] + b[3], 3))
VECCHIO = dict(L.T); FIN0 = L.FIN; T = {b[0]: T0[i] for i, b in enumerate(B)}; DUR = T0[-1]; FIN = T["fine"]; g = lambda n, d=0.: T[n] + d
def qui(t): return max(i for i in range(len(B)) if T0[i] <= t + 1e-6)
SPINGE, SALTA, VIA, TORCIA, OCCHI = 1.75, 2.80, 3.30, 3.62, 4.12; LUCE = g("urlo", .2); MUTO = (g("sento", .85), g("bella", 1.55)); CX, SPV = 540, .90
NUOVO = dict(VECCHIO, numeri=T["numeri"], comm=T["comm"], colleghi=T["comandi"], avvio=T["avvio"], decide=T["decide"]); L.T.update(NUOVO)
Q.B, Q.T0, Q.qui, Q.TORCIA, Q.FIN = B, T0, qui, TORCIA, FIN; Q.SU = ("numeri", "profilo", "passi", "io", "decide")
Q.BATTITI = [(VIA - .02, .2), (g("urlo", .5), .2), (g("pix", 1.3), .2), (g("aperta", 1.62), .2), (g("solo", .1), .2), (g("comandi", .1), .2), (g("dire", .2), .2), (g("grazie", .1), .22), (g("seguiro", .1), .2)]
m_ = cv2.cvtColor(LD._mc("guanto"), cv2.COLOR_BGR2GRAY).astype(np.float32); LD._c["guanto"] = np.clip(np.dstack([m_ * .40 + 6, m_ * .36 + 5, m_ * .35 + 5]), 0, 255).astype(np.uint8).copy()      # guanti scuri anche per Gino nel finale
def testo_di(i): return " ".join(B[i][2]) if B[i][2] else ""
def cps(i): return min(19., max(13., len(testo_di(i)) / max(.6, B[i][3] - .75)))
def voce(t, chi):
    i = qui(t)
    if B[i][1] != chi or not B[i][2]: return None
    return VV.bocca_testo(t - T0[i] - .12, testo_di(i), cps(i))
def forza(t, chi): v = voce(t, chi); return v[0] if v else 0.
# ---------- schermi ----------
def profilo(t):
    f = fondo_schermo(); a = T["profilo"]; q = eo(prog(t, a + .05, .35)); C_ = ["#7A4DFF", "#FF7A66", "#1E8C8A", "#FFB23E", "#3E7BFF", "#D94F9B", "#4CAF6E", "#8E6BFF"]
    with Disegno(f) as c:
        ovale(c, 130, 118, 76 * q + 1, 76 * q + 1); col(c, "#24345F"); c.fill_preserve(); col(c, LIME); c.set_line_width(7); c.stroke(); pixino(c, 130, 124, .70 * max(.02, q))
        for k in range(8):
            v = back(prog(t, a + .35 + .09 * k, .35), 1.1); x, y = 62 + 200 * (k % 4), 232 + 152 * (k // 4)
            if v <= 0: continue
            c.save(); c.translate(x + 92, y + 68); c.scale(v, v); rett(c, -92, -68, 184, 136, 18); col(c, C_[k]); c.fill(); col(c, "#FFFFFF", .92); c.move_to(-16, -24); c.line_to(26, 0); c.line_to(-16, 24); c.close_path(); c.fill(); c.restore()
    etic(f, "@ia.inpratica", 440, 92, 54, q); etic(f, "gestito da Pix", 420, 156, 38, eo(prog(t, a + .25, .3)), LIME, 800); return f
def passi(t):
    f = fondo_schermo(); a = T["passi"]; P = [("1. tema", .15), ("2. video", 1.15), ("3. pubblico", 2.05)]
    with Disegno(f) as c:
        for k in range(2): v = eo(prog(t, a + P[k + 1][1] - .15, .3)); col(c, LIME, v); c.set_line_width(9); x = 292 + 290 * k; c.move_to(x - 14, 240); c.line_to(x - 14 + 40 * v, 240); c.stroke()
        for k, (s, d) in enumerate(P):
            v = back(prog(t, a + d, .4), 1.2); x = 156 + 292 * k
            if v <= 0: continue
            c.save(); c.translate(x, 240); c.scale(v, v); rett(c, -112, -122, 224, 244, 34); col(c, "#13203E"); c.fill_preserve(); col(c, LIME); c.set_line_width(5); c.stroke()
            if k == 0: ovale(c, 0, -22, 54, 54); col(c, "#FFD95A"); c.fill(); rett(c, -24, 26, 48, 40, 10); col(c, "#D8DEEE"); c.fill(); col(c, "#B98A1E"); c.set_line_width(7); c.move_to(-16, 20); c.line_to(-16, -10); c.line_to(0, 4); c.line_to(16, -10); c.line_to(16, 20); c.stroke()
            elif k == 1: rett(c, -52, -76, 104, 152, 18); col(c, "#7A4DFF"); c.fill(); col(c, "#FFFFFF"); c.move_to(-20, -30); c.line_to(32, 0); c.line_to(-20, 30); c.close_path(); c.fill()
            else: u = eo(prog(t, a + d + .3, .5)); c.translate(8 * u, -14 * u); col(c, "#7CC4FF"); c.move_to(-62, -6); c.line_to(66, -62); c.line_to(18, 66); c.line_to(-6, 16); c.close_path(); c.fill(); col(c, "#4A93D6"); c.move_to(-6, 16); c.line_to(66, -62); c.line_to(-22, 6); c.close_path(); c.fill()
            c.restore()
    for k, (s, d) in enumerate(P): etic(f, s, 156 + 292 * k, 424, 44, eo(prog(t, a + d + .1, .3)))
    return f
def musica2(t): L.MUTO = MUTO if t < MUTO[1] else (1e9, 1e9); e_ = L.etic; L.etic = e_ if t < T["video"] else (lambda *a, **k: None); f = L.musica(t); L.etic = e_; return f
def schermo(t):
    fasi = [(T["numeri"], L.orologio), (T["profilo"], L.numeri), (T["passi"], profilo), (T["comm"], passi), (T["comandi"], L.commenti), (T["avvio"], L.tutto), (T["musica"], L.persona), (1e9, musica2)]; return next(h for a, h in fasi if t < a)(t)
# ---------- sguardo di chi guarda ----------
VISO, SCH, VIC = (1.68, 540, 1326, 960), (1.13, 540, 885, 800), (1.92, 540, 1330, 950)
VISTE = [(0, (1.10, 540, 1150, 960)), (2.6, (1.40, 540, 1180, 960), .8), (3.75, (1.42, 660, 1140, 960), .5), (g("piano", .2), (1.42, 600, 960, 960), .6), (g("piano", .8), (1.42, 420, 1000, 960), .55), (g("piano", 1.35), (1.42, 400, 1230, 960), .4), (g("piano", 1.9), (1.42, 520, 1290, 960), .4), (g("no", -.05), (1.85, 540, 1326, 960), .2),
 (g("urlo"), (1.40, 540, 1200, 960), .16), (g("chisei"), VISO, .5), (g("gino"), (1.60, 540, 1320, 960), .5), (g("dimentic"), VISO, .3), (g("dimentic", .9), VIC, 1.1), (g("sbaglia"), VISO, .5), (g("numeri", -.08), SCH, .5), (g("cosa"), VISO, .5), (g("profilo", -.08), SCH, .5), (g("solo"), VISO, .5), (g("passi", -.08), SCH, .5), (g("comm"), VISO, .5), (g("io", -.08), SCH, .5), (g("comandi"), VISO, .5), (g("decide", -.08), SCH, .5),
 (g("musica"), VISO, .5), (g("sento"), (1.42, 540, 1036, 960), .55), (g("video"), VISO, .4), (g("dire"), VIC, .9), (g("grazie"), (2.08, 540, 1332, 950), .8), (g("sacco"), VISO, .6), (g("porta", 1.0), (1.5, 590, 1290, 960), .8)]
def cam(t):
    z, cx, cy, sy = traccia(VISTE, t); pk = forza(t, "L"); passo = prog(t, 0, .1) * (1 - prog(t, 1.55, .3)); r = VV.rumore
    dx = 9 * r(t, 1, .7) + 3.5 * pk * math.sin(t * 5.3); dy = 8 * r(t, 2, .75) + 3.0 * math.sin(t * 1.45) + 5 * pk * math.sin(t * 8.5) + 11 * passo * math.sin(t * 7.5) - 95 * math.sin(math.pi * prog(t, SALTA, .5)) + 130 * settle(t, VIA, 1, 1.9, 6); u = T["urlo"]
    dx += 34 * settle(t, u + .04, 1, 6, 4.5); dy += 40 * settle(t, u + .02, 1, 5, 4.5); no = prog(t, g("video", .7), .2) * (1 - prog(t, g("video", 1.9), .3)); dx += 26 * no * math.sin((t - g("video", .7)) * 9)      # scuote la testa
    ro = .9 * r(t, 3, .6) + 3 * settle(t, u + .04, 1, 4.6, 4) + 1.8 * settle(t, VIA, 1, 2.0, 5) + 2 * math.sin(t * 5.6) * passo * (.4 + .6 * abs(math.sin(t * 3))) + 3.2 * (eio(prog(t, g("sento", 1.0), .5)) - eio(prog(t, g("bella", .1), .5))); m = 1.03; sx = 540.
    cx += dx / z; cy += dy / z; cx = min(max(cx, sx / z * m), W - (W - sx) / z * m); cy = max(min(cy, H - (H - sy) / z * m), sy / z * m); return (z, cx, cy, sx, sy), ro
# ---------- mani ----------
_a = {}
def _im(n):
    if n not in _a:
        if len(_a) > 60: _a.pop(next(iter(_a)))
        im = cv2.imread(f"{LIB}/pov2/{n}.webp", -1); assert im is not None, n; _a[n] = premul(im)
    return _a[n]
ANC = dict(aperta=(431, 400), indice=(431, 440), torcia=(394, 403), presa=(431, 400), sacco=(250, 600), palmo=(431, 440), pollice=(265, 570)); LAMP = (247, 244)
def mettimano(f, n, fase, x, y, sc=.8, ang=0., lato=1, lum=None):
    im = _im(f"{n}{min((0, 2, 4, 5, 6) if n not in ('torcia', 'sacco') else (6,), key=lambda k: abs(k - fase))}"); ax, ay = ANC[n]; h = math.radians(ang); c, s_ = sc * math.cos(h), sc * math.sin(h); M_ = np.array([[c * lato, -s_, 0], [s_ * lato, c, 0]], np.float32); M_[:, 2] = np.array([x, y]) - M_[:, :2] @ [ax, ay]
    o = cv2.warpAffine(im, M_, (W, H), flags=cv2.INTER_LINEAR); lu = np.array([1.12, 1.10, 1.08]) if lum is None else np.array(lum); o = np.dstack([np.minimum(np.clip(o[..., :3] * lu, 0, 255), o[..., 3:]).astype(np.uint8), o[..., 3]])
    sh = cv2.resize(o[..., 3], (W // 4, H // 4), interpolation=cv2.INTER_AREA); sh = cv2.resize(cv2.GaussianBlur(np.roll(np.roll(sh, 7, 0), -5, 1), (0, 0), 9), (W, H)); om = np.zeros_like(o); om[..., 3] = sh; sopra(f, om, 0, 0, .30); sopra(f, o, 0, 0); return M_[:, :2] @ np.array(LAMP, float) + M_[:, 2]
# (inizio, fine, posa, lato, (x, y), scala, angolo, gesto, ampiezza, frequenza)
MANI_ = [(g("urlo", .02), g("chisei", .1), "aperta", 1, (985, 1225), .76, 18, "trema", 9, 46), (g("urlo", .05), g("chisei", .14), "aperta", -1, (95, 1235), .76, -18, "trema", 9, 43), (g("chisei", .15), g("pix", .15), "indice", 1, (800, 1230), .80, -8, "punta", 14, 8),
 (g("gino", .1), g("gino", 2.1), "aperta", 1, (850, 1215), .80, 4, "saluta", 10, 9), (g("aperta", .34), g("aperta", 1.58), "indice", 1, (700, 1090), .82, -14, "punta", 16, 9), (g("sbaglia", .1), g("sbaglia", 1.62), "palmo", 1, (905, 1275), .80, 6, "batti", 14, 6),
 (g("cosa", .08), g("cosa", 1.35), "palmo", -1, (220, 1265), .80, -4, "batti", 12, 6), (g("solo", .08), g("solo", 1.42), "indice", 1, (820, 1240), .80, -6, "punta", 14, 9), (g("comm", .1), g("comm", 1.8), "palmo", 1, (870, 1270), .78, 6, "batti", 14, 6), (g("comm", .2), g("comm", 1.84), "palmo", -1, (205, 1280), .78, -6, "batti", 14, 5.6),
 (g("comandi", .1), g("comandi", 1.82), "indice", 1, (815, 1230), .80, -8, "punta", 18, 8), (g("musica", .1), g("musica", 1.92), "aperta", 1, (870, 1260), .78, 8, "ondeggia", 26, 5), (g("video", .1), g("video", 2.2), "palmo", 1, (870, 1265), .78, 6, "batti", 12, 6), (g("video", .16), g("video", 2.24), "palmo", -1, (205, 1275), .78, -6, "batti", 12, 5.6),
 (g("bella", .75), g("bella", 2.62), "pollice", 1, (800, 1245), .80, 0, "batti", 10, 7), (g("vuoto", .05), g("vuoto", 2.2), "sacco", 1, (800, 1225), .80, 0, "scuoti", 9, 11), (g("seguiro", .55), g("seguiro", 2.02), "indice", 1, (810, 1230), .80, -10, "punta", 16, 8), (g("porta", 1.0), g("porta", 2.42), "aperta", 1, (850, 1225), .80, 4, "saluta", 11, 9.5)]
def mani(f, t, lum, C):
    for a, b, n, l, (x, y), sc, an, ge, am, fr in MANI_:
        if not a <= t <= b: continue
        u = t - a; e, us = prog(t, a, .42), prog(t, b - .30, .30); q = eo(e) + .035 * math.sin(math.pi * prog(t, a + .30, .35)) - eio(us); fase = 6 * eio(prog(t, a + .10, .30)) * (1 - .6 * eio(us)); k = min(1, u / .45) * (1 - us); s_ = math.sin(u * fr); pk = forza(t, "L")
        x += l * 230 * (1 - q) ** 1.3 if q < 1 else 0; y += 1080 * (1 - q); an += l * 26 * (1 - min(1, eo(prog(t, a, .55)))) + l * 14 * us
        if ge == "saluta": an += am * k * s_; x += 16 * k * math.sin(u * fr - .5)
        elif ge == "punta": y -= am * k * (.5 + .5 * s_) * (.4 + pk); an -= l * 3 * k * s_; sc *= 1 + .02 * k * s_ * pk
        elif ge == "batti": y += am * k * s_ * (.35 + .65 * pk); an += l * 2.5 * k * math.sin(u * fr + .8)
        elif ge == "ondeggia": x += am * k * s_; an += 6 * k * math.sin(u * fr - .6); y += 6 * k * math.sin(2 * u * fr)
        elif ge == "scuoti": x += am * k * s_ * math.exp(-1.2 * max(0, u - .5)); an += 3 * k * math.sin(u * fr - .7) * math.exp(-1.0 * max(0, u - .5))
        elif ge == "trema": x += am * k * s_ * math.exp(-1.2 * u); y += .6 * am * k * math.sin(u * fr * 1.13)
        x += 5 * VV.rumore(t, 7 + l, 1.1) - (C[1] - 540) * .35; y += 6 * VV.rumore(t, 9 + l, 1.0); an += .9 * VV.rumore(t, 11 + l); mettimano(f, n, fase if n != "sacco" else 6, x, y, sc, an, l, lum)
# ---------- finestra vista da fuori ----------
def apre(t): return .10 * eio(prog(t, SPINGE + .12, .22)) + .90 * eio(prog(t, SPINGE + .30, .72))
def finestra(f, t):
    if t > VIA + .05: return
    su = .36 * eio(prog(t, .05, .5)) + .30 * eio(prog(t, .62, .42)) + .34 * eio(prog(t, 1.10, .45)); y = 1050 + 500 * su + 6 * VV.rumore(t, 4, 2); p = prog(t, SALTA - .15, .55); z = 1.235 * (1 + 2.6 * p ** 2.2); y += 900 * p ** 2; nf = int(round(15 * apre(t))); im = _im(f"finestra{7 if nf == 6 else nf:02d}")      # la 6 ha un riflesso che lampeggia; an = math.radians(1.1 * math.sin(t * 4.7) * (1 - prog(t, 1.6, .4))); c, s_ = z * math.cos(an), z * math.sin(an); M_ = np.array([[c, -s_, 0], [s_, c, 0]], np.float32); M_[:, 2] = np.array([540, y]) - M_[:, :2] @ [600, 1648]
    o = cv2.warpAffine(im, M_, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); sopra(f, np.dstack([np.minimum(np.clip(o[..., :3] * np.array([1.05, .86, .80]), 0, 255), o[..., 3:]).astype(np.uint8), o[..., 3]]), 0, 0); lu = np.array([.95, .82, .78])
    for l, a, b in ((-1, -.4, 2.72), (1, .22, SPINGE - .10)):       # mani sul davanzale; la destra poi spinge l'anta
        if t < b + .25: q = eo(prog(t, a, .36)) - eio(prog(t, b, .24)); mettimano(f, "presa", 6 * eio(prog(t, a + .12, .22)), 540 + l * (270 + 90 * (1 - q)) + 2.5 * math.sin(t * 41 + l) * (.1 < t < 1.55), y - 62 + 900 * (1 - q), .84, l * (6 + 4 * math.sin(t * 5 + l)), l, lu)
    a, b = SPINGE - .12, SPINGE + .98
    if a <= t <= b: q = eo(prog(t, a, .32)) - eio(prog(t, b - .3, .3)); w = apre(t); mettimano(f, "aperta", 6 * eio(prog(t, a + .05, .2)), 735 + 90 * w + 150 * (1 - q), 960 - 40 * math.sin(math.pi * w) + 1000 * (1 - q), .84 * (1 - .16 * w), 2 + 10 * w, 1, lu)
MIRA = [(0, (930, 1270)), (g("piano", .1), (820, 560), .6), (g("piano", .7), (190, 640), .6), (g("piano", 1.3), (110, 1380), .45), (g("piano", 1.9), (540, 1290), .4), (g("urlo"), (700, 420), .25)]
# ---------- Pix ----------
ESPR = [(0, "chiusi"), (OCCHI, "attento"), (g("piano", 1.1), "curioso"), (g("piano", 2.1), "attento"), (g("no", .08), "neutro"), (g("no", .75), "curioso"), (g("urlo", .03), "stupito"), (g("urlo", .7), "paura"), (g("chisei", .5), "sorpreso"), (g("pix", .05), "felice"), (g("pix", 1.35), "curioso"), (g("gino", .7), "dubbio"), (g("dalla", .5), "dubbio"),
 (g("aperta", .25), "attento"), (g("dimentic", .0), "stupito"), (g("dimentic", .85), "imbarazzo"), (g("sbaglia", .9), "imbarazzo"), (g("numeri", .05), "deciso"), (g("numeri", 1.9), "felice"), (g("cosa", .3), "attento"), (g("profilo", .1), "felice"), (g("profilo", 1.2), "orgoglio"), (g("solo", .3), "furbo"), (g("passi", .1), "concentrato"), (g("passi", 1.2), "attento"), (g("passi", 2.2), "felice"), (g("passi", 2.95), "occhiolino"),
 (g("comm", .3), "attento"), (g("io", .05), "furbo"), (g("comandi", .5), "sorpreso"), (g("avvio", .05), "ride"), (g("avvio", 1.1), "felice"), (g("decide", .1), "neutro"), (g("decide", 1.4), "felice"), (g("musica", .5), "curioso"), (g("sento", .1), "sorpreso"), (g("sento", 1.0), "triste"), (g("video", .6), "triste"), (g("dire", .5), "imbarazzo"), (g("dire", 1.5), "triste"),
 (g("bella", .7), "attento"), (g("bella", 1.5), "stupito"), (g("bella", 2.2), "commosso"), (g("grazie", .7), "sollievo"), (g("sacco", .02), "attento"), (g("sacco", .5), "dubbio"), (g("vuoto", .7), "sorpreso"), (g("vuoto", 1.5), "sollievo"), (g("seguiro", .75), "stupito"), (g("seguiro", 1.25), "ride"), (g("porta", .9), "felice"), (g("porta", 1.5), "occhiolino")]
GD = [(0, "TYP"), (g("no", .0), "fianco", .35), (g("urlo", .04), "testa", .16), (g("chisei", .5), "guancia", .4), (g("pix", .05), "petto", .35), (g("pix", 1.3), "lato", .35), (g("gino", .5), "fianco", .4), (g("dalla", .1), "mento", .35), (g("dimentic", .1), "testa", .30), (g("sbaglia", .5), "guancia", .4), (g("numeri", .1), "petto", .35), (g("numeri", 1.5), "fianco", .4), (g("profilo", .15), "su", .35), (g("solo", .2), "fianco", .4), (g("passi", .15), "mento", .35), (g("passi", 1.15), "TYP", .3), (g("passi", 2.1), "su", .3),
 (g("comm", .2), "fianco", .4), (g("io", .1), "petto", .3), (g("comandi", .5), "spalle", .35), (g("avvio", .1), "aperte", .35), (g("decide", .15), "su", .4), (g("musica", .3), "fianco", .4), (g("sento", .2), "guancia", .35), (g("sento", 1.2), "fianco", .5), (g("dire", .3), "spalle", .4), (g("dire", 1.7), "fianco", .5), (g("bella", 1.6), "petto", .4), (g("sacco", .1), "lato", .3), (g("vuoto", .8), "fianco", .4), (g("seguiro", .8), "guancia", .25), (g("porta", .2), "lato", .35)]
GS = [(0, "TYP"), (g("no", .05), "fianco", .4), (g("urlo", .06), "testa", .16), (g("chisei", .55), "guancia", .4), (g("pix", .1), "fianco", .4), (g("dimentic", .16), "guancia", .30), (g("sbaglia", .6), "fianco", .4), (g("passi", 1.2), "TYP", .3), (g("passi", 2.15), "fianco", .3), (g("comandi", .55), "spalle", .35), (g("avvio", .14), "aperte", .35), (g("decide", .1), "fianco", .4), (g("sento", .26), "guancia", .35), (g("sento", 1.26), "fianco", .5), (g("dire", .35), "spalle", .4), (g("dire", 1.75), "fianco", .5), (g("bella", 1.66), "petto", .4), (g("sacco", .1), "fianco", .4), (g("seguiro", .84), "guancia", .25), (g("porta", .2), "fianco", .4)]
SALTI = [(g("urlo", .08), 95, .32), (g("seguiro", .95), 60, .30)]
SGUARDO = [(0, (0, 0)), (OCCHI, (.05, .0), .1), (g("piano", .5), (-.05, .03), .15), (g("piano", 1.2), (-.10, 0), .2), (g("piano", 1.95), (0, .02), .15), (g("dalla", .5), (.09, .03), .12), (g("dalla", 1.3), (0, .02), .12), (g("aperta", .2), (.10, .02), .15), (g("dimentic", .5), (.09, .02), .12), (g("dimentic", .95), (-.07, -.06), .15), (g("dimentic", 1.7), (0, .01), .15), (g("numeri", .9), (.03, .09), .15), (g("numeri", 1.7), (0, .01), .15), (g("profilo", .5), (.03, .09), .15), (g("profilo", 1.05), (0, .01), .15), (g("passi", .2), (-.05, .09), .15), (g("passi", 1.1), (0, -.09), .15), (g("passi", 2.0), (0, .01), .15),
 (g("decide", .4), (-.06, .09), .15), (g("decide", 1.3), (0, .01), .15), (g("sento", 1.05), (-.03, -.07), .3), (g("video", .9), (0, .0), .2), (g("dire", .3), (.05, -.06), .25), (g("dire", 1.3), (0, .02), .25), (g("grazie", .6), (0, -.03), .3), (g("sacco", .12), (.09, -.06), .12), (g("sacco", 1.1), (0, .01), .15), (g("vuoto", .3), (.07, -.05), .15), (g("vuoto", 1.3), (0, .01), .2), (g("porta", .4), (.10, .02), .12), (g("porta", 1.2), (0, .01), .15)]
YAW = [(0, 0), (g("piano", .6), -7, .5), (g("piano", 1.9), 0, .4), (g("dalla", .55), 13, .3), (g("dalla", 1.35), 0, .3), (g("aperta", .25), 16, .35), (g("dimentic", 1.0), -8, .35), (g("dimentic", 1.75), 0, .4), (g("numeri", .95), 7, .35), (g("numeri", 1.75), 0, .35), (g("passi", .25), -7, .35), (g("passi", 1.0), 0, .35), (g("decide", .45), -9, .35), (g("decide", 1.35), 0, .35), (g("sento", 1.1), -9, .6), (g("video", .9), 0, .5), (g("dire", .35), 8, .5), (g("dire", 1.35), 0, .5), (g("sacco", .15), 12, .3), (g("sacco", 1.1), 0, .35), (g("porta", .45), 18, .3), (g("porta", 1.25), 0, .35)]
INCL = [(0, .0), (OCCHI, .05, .4), (g("no", .7), -.06, .35), (g("urlo"), 0, .12), (g("pix", .1), .03, .4), (g("pix", 1.35), -.07, .35), (g("gino", .7), .07, .4), (g("aperta", .2), .02, .4), (g("dimentic", .9), -.07, .4), (g("sbaglia", .5), .03, .4), (g("numeri", .1), 0, .3), (g("cosa", .3), .05, .4), (g("profilo", .2), -.03, .4), (g("profilo", 1.2), .05, .4), (g("solo", .3), -.06, .4), (g("passi", .1), .04, .4), (g("passi", 2.2), -.05, .35), (g("comm", .3), .05, .4), (g("io", .1), -.04, .3), (g("avvio", .1), 0, .3), (g("decide", 1.4), .05, .4), (g("musica", .5), .06, .4), (g("sento", 1.0), -.09, .6), (g("dire", .4), -.05, .5), (g("bella", .7), .0, .4), (g("grazie", .3), .07, .7), (g("sacco", .4), -.07, .35), (g("vuoto", 1.4), .05, .5), (g("seguiro", .7), 0, .3), (g("porta", .3), .05, .35), (g("porta", 1.5), -.06, .3)]
def impulsi(t):
    """annuisce (giu'), nega (gira), si ritrae, sospira: (yaw, tilt, sq, look z, avvicinamento)"""
    y = ti = lz = av = 0.; sq = 1.
    for a, n in ((g("pix", .5), 1), (g("numeri", .25), 2), (g("profilo", .7), 1), (g("io", .3), 1), (g("decide", 1.5), 2), (g("grazie", .55), 1), (g("vuoto", 1.6), 1), (g("porta", .2), 2)):
        u = (t - a) / .34
        if 0 < u < n: k = math.sin(math.pi * (u % 1)); lz -= .05 * k; sq *= 1 - .022 * k
    for a, d, am in ((g("avvio", .1), .85, 10), (g("dire", .1), .8, 7)):
        p = prog(t, a, d)
        if 0 < p < 1: y += am * math.sin(p * math.pi * 4) * math.sin(math.pi * p); lz -= .01
    for a, d in ((g("urlo", .03), 1.2), (g("dimentic", .05), .7), (g("bella", 1.5), .7), (g("seguiro", .72), .4)): p = prog(t, a, d); k = eo(min(1, p * 5)) * (1 - eio(max(0, (p - .3) / .7))) if 0 < p < 1 else 0; av -= .04 * k; sq *= 1 + .035 * k; lz += .015 * k
    for a in (g("sento", 1.2), g("dire", 1.6)): p = prog(t, a, 1.3); sq *= 1 + .018 * math.sin(math.pi * min(1, p * 2.5)) * (p < .4) - .03 * math.sin(math.pi * max(0, (p - .3) / .7))
    for a, d in ((g("dalla", .1), 1.4), (g("sacco", .1), 1.3), (g("grazie", .2), 1.4)): av += .035 * math.sin(math.pi * prog(t, a, d))
    return y, ti, sq, lz, av
def posa(t):
    alto, sq = salto(t, SALTI); y, ti, s2, lz, av = impulsi(t); v = voce(t, "P"); pk = v[0] if v else 0.; ty = 1 if g("passi", 1.15) < t < g("passi", 2.2) else 0
    typ = lambda l: np.array([l * (.42 + .10 * math.sin(t * 9 + l) * ty), -1.28, 1.10 + .09 * max(0, math.sin(t * 21 + 1.7 * l)) * ty]); ris = lambda l: (lambda n: typ(l) if n == "TYP" else np.array([l * 1.25, -1.2, 1.08]) if n == "fianco" else mano(n, l))
    dx, sx = (traccia([(q[0], ris(l)(q[1])) + tuple(q[2:]) for q in G], t) for G, l in ((GD, 1), (GS, -1))); parl = forza(t, "P"); r = VV.rumore
    dx = dx + np.array([.03 * r(t, 5), 0, .035 * r(t, 6) + .07 * parl * math.sin(t * 7.3)]); sx = sx + np.array([.03 * r(t, 7), 0, .035 * r(t, 8) + .05 * parl * math.sin(t * 6.7 + 1)])
    st, ap = VV.viso(ESPR, t, 3); st["parla"] = v
    if B[qui(t)][0] == "urlo": k = math.sin(math.pi * prog(t, g("urlo", .05), 1.05)) ** .4 if g("urlo", .05) < t < g("urlo", 1.1) else 0; st["parla"] = (1.35 * k + .04 * math.sin(t * 38) * k, -.2) if k else None
    lk = traccia(SGUARDO, t); return dict(x=CX, terra=TER, s=SPV * (1 + av), alto=alto, sq=sq * s2 * respiro(t) * (1 + .014 * pk), yaw=traccia(YAW, t) + y + 1.6 * r(t, 12, .8) + 1.5 * parl * math.sin(t * 5.1), tilt=traccia(INCL, t) + ti + .008 * r(t, 13) + .012 * parl * math.sin(t * 6.3), look=(lk[0], lk[1] + lz), espr=st, ap=ap, dx=dx, sx=sx)
# ---------- composizione ----------
GIRO = (g("aperta", .02), g("aperta", 1.66)); DG = .24
def lato_finestra(t):
    """Gino si gira verso la finestra da cui e' entrato"""
    f = scena("finestra_notte", L.notte(t)); riflesso(f, L.notte(t)); u = t - GIRO[0]; z = 1.012 + .02 * prog(t, GIRO[0], 1.7); an = _im("ante"); sopra(f, an, 0, 0)
    C = (z, 540 + 8 * VV.rumore(t, 21) / z, 985 + 8 * VV.rumore(t, 22) / z, 540., 930.); return affine(f, C)
def interno(t):
    C, ro = cam(t); z, cx, cy, sx, sy = C; li = acceso(t); sc = schermo(t) if li > 0 else np.zeros((CH, CW, 3), np.uint8) + np.uint8([34, 22, 18]); f = scena("studio_ladro", (sc * min(1, li * 1.2)).astype(np.uint8) if 0 < li < 1 else sc); f = affine(f, C, max(0, 6.5 * (z - 1.22)))
    pp = posa(t); s0 = pp["s"]; pp.update(x=(CX - cx) * z + sx, terra=(TER - cy) * z + sy, s=s0 * z, alto=pp["alto"] * z); pix(f, t, **pp); scrivania(f, pp["x"], (TER - cy) * z + sy, SPV * z); lamp = tg = tor = lum = None
    if li < 1:
        m = traccia(MIRA, t); tg = np.array([(m[0] - cx) * z + sx, (m[1] - cy) * z + sy]) + [10 * VV.rumore(t, 31, 1.4), 9 * VV.rumore(t, 32, 1.4)]; amb = f.astype(np.float32) * np.array([.10, .085, .075]) * (1 - li)
        if t > 3.32:
            q = eo(prog(t, 3.32, .34)); x, y = 820 + .13 * (tg[0] - 540), 1440 + .10 * (tg[1] - 960) + 950 * (1 - q); an = max(-34, min(26, math.degrees(math.atan2(tg[0] - x, y - tg[1])) * .75 + 27)); vo = prog(t, g("urlo", .03), .32); y += 1000 * eio(vo); tor = (x, y, an); h = math.radians(an); s_ = .86; v = (np.array(LAMP) - ANC["torcia"]) * s_
            if t >= TORCIA and vo <= .05: lamp = np.array([x + v[0] * math.cos(h) - v[1] * math.sin(h), y + v[0] * math.sin(h) + v[1] * math.cos(h)])
        f = np.clip(Q.buio(f, t, C, pp, 1 - li, lamp, tg) + amb, 0, 255).astype(np.uint8); lum = np.array([.80, .70, .66]) * (1 - li) + np.array([1.12, 1.10, 1.08]) * li
    if abs(ro) > .08: f = cv2.warpAffine(f, cv2.getRotationMatrix2D((540, 960), ro, 1 + .012 * abs(ro)), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    if tor is not None and tor[1] < 2300: mettimano(f, "torcia", 6, tor[0], tor[1], .86, tor[2], 1, lum)
    finestra(f, t); return f, lum, C
def acceso(t):
    if t < LUCE: return 0.
    u = t - LUCE; return .55 if u < .07 else .35 if u < .15 else .35 + .65 * eo(prog(u, .15, .18))
def base(t):
    if t >= FIN:
        L.T.clear(); L.T.update(VECCHIO); f = L.base(FIN0 + t - FIN); L.T.update(NUOVO); return f
    a, b = GIRO; lum = None; C = (1, 540, 0, 0, 0)
    if a - 1e-6 <= t < b + DG:       # giro di testa: scivola di lato con la scia
        p = eio(prog(t, a, DG)) - eio(prog(t, b, DG)); v = abs(math.sin(math.pi * prog(t, a, DG))) + abs(math.sin(math.pi * prog(t, b, DG))); f = np.zeros((H, W, 3), np.uint8); s = int(round(p * W)); 
        if s < W: q, lum, C = interno(t); f[:, :W - s] = q[:, s:]
        if s > 0: q = lato_finestra(t); f[:, W - s:] = q[:, :s]
        if v > .05: k = int(210 * v) | 1; f = cv2.blur(f, (k, 1))
    else: f, lum, C = interno(t)
    mani(f, t, lum, C); Q.mascherina(f, t); return f
def fotogramma(t):
    f = base(t); n = B[qui(t)][0]
    if n == "fine": buio_in_alto(f, 640, .55); f = L.testi(f, FIN0 + t - FIN); Q.palpebre(f, t); return f
    Q.palpebre(f, t)
    if n == "gancio": buio_in_alto(f, 640, .55); testo(f, ["Un'IA lascia la", "finestra *aperta…*"], 196, 92, t, -.3, T0[1] - .02); testo(f, ["*ed entra un ladro*"], 420, 92, t, 1.75, T0[1] - .02)
    else: Q.fumetto(f, t)
    if g("io", .3) <= t < T["comandi"]: pillola(f, "RISPOSTA DEL QUIZ: B · UN'IA", 118, 42, t, g("io", .3), T["comandi"] - .02, "#FFE9B0")
    testo(f, ["@ia.inpratica"], 1712, 40, max(t, 1), 0, 1e9, 800, "#D9DBEA"); return f
def suoni():
    s = Suoni(DUR); r = random.Random(3)
    for a in (.05, .62, 1.10): s.soffio(a, .10, .4)
    u = s._t(.85); y = np.sin(2 * np.pi * np.cumsum(330 + 120 * np.sin(2.2 * u) + 60 * u) / SR); y = np.tanh(3 * y) * (.5 + .5 * np.sin(2 * np.pi * 27 * u) ** 2) * np.sin(np.pi * u / .85) ** 1.5; s._add(SPINGE + .15, y, .035)       # cigolio della finestra
    s.soffio(SALTA, .10, .4); s.tonfo(VIA, .4); s.tic(TORCIA, .25, 1100); s.campana(OCCHI, (1319, 1760), .05); s.tic(LUCE, .22, 900)
    for k in range(20):
        for j in range(3): s.tic(.2 + k * .31 + j * .035, .012, 4300)
    for i, b in enumerate(B):
        if b[1] in "PLZ" and b[2]: s.pop(T0[i] + .04, .045, 520 if b[1] == "P" else 330)
    for a in (*GIRO, *[q[0] for q in MANI_]): s.soffio(a, .05, .3)
    for t0, h, d in SALTI: s.tonfo(t0 + d, .22)
    for k in range(3): s.pop(g("passi", (.15, 1.15, 2.05)[k]), .12, 560 + 90 * k)
    s.campana(g("io", .3), g=.07); s.tic(g("avvio", .85), .2, 1100); s.campana(g("bella", 1.55), g=.07); s.campana(g("seguiro", .75), g=.07); s.campana(FIN + .1, (1047, 1319, 1568, 2093), .07); return s
VOL = f"'(1-min(1,max(0,(t-{MUTO[0]})*8))*(1-min(1,max(0,(t-{MUTO[1]})*1.4))))*0.5*(0.25+0.75*min(1,max(0,(t-{T['urlo']}+0.2)*3)))':eval=frame"
if __name__ == "__main__":
    if sys.argv[1] == "--prev": anteprima(fotogramma, [float(x) for x in sys.argv[2:]], "/tmp/k/r3d.jpg", 330)
    elif sys.argv[1] == "--battute": [print(f"{T0[i]:6.2f} {b[0]:9} {b[1]} {testo_di(i)}  voce {VV.durata_testo(testo_di(i), cps(i)):.2f}/{b[3]}") for i, b in enumerate(B)]; print(DUR)
