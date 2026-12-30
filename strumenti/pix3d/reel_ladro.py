"""Reel speciale «Un ladro entra in casa… ma dentro c'e' un'IA»: Gino il ladro incontra Pix e scopre chi gestisce il profilo. Solo fatti veri sul profilo.
uso: --prev t... | --controlla | --battute | --esporta OUT.mp4"""
import sys
from regia import *
from ladro import ladro, scrivania, MANO
import montaggio as M
PX, LX, SP, SL, TER = 300, 800, .90, .88, 1560
# (nome, chi, righe, durata, inquadratura, stanza F=finestra S=schermo, viso Pix, viso Gino)
B = [("gancio", "G", None, 3.7, "largo", "F", "chiusi", "furtivo"),
 ("shh", "L", ["Shhh… qui", "*dormono tutti*"], 2.6, "largo", "F", "neutro", "furbo"),
 ("sera", "P", ["*Buonasera!*"], 1.6, "pix", "F", "felice", "shock"),
 ("urlo", "Z", ["*AAAAAH!*"], 1.5, "largo", "F", "paura", "urlo"),
 ("chisei", "L", ["E tu", "*chi sei?!*"], 1.6, "ladro", "F", "sorpreso", "shock"),
 ("pix", "P", ["Piacere, Pix.", "*Sono un'IA*"], 2.2, "pix", "S", "felice", "perplesso"),
 ("gino", "L", ["Piacere, Gino.", "*Ehm… idraulico*"], 2.5, "ladro", "F", "dubbio", "perplesso"),
 ("mezza", "P", ["All'una e mezza", "*di notte?*"], 2.0, "largo", "F", "dubbio", "neutra"),
 ("ladro", "L", ["…E va bene.", "*Ladro.*"], 1.9, "ladro2", "F", "furbo", "triste"),
 ("soldi", "L", ["Dove tieni", "*i soldi?*"], 1.7, "largo", "F", "curioso", "sospetto"),
 ("solo", "P", ["Soldi? Ho solo", "*dei reel*"], 2.1, "pix", "S", "imbarazzo", "perplesso"),
 ("sveglio", "L", ["E che ci fai", "*sveglio?*"], 1.7, "ladro", "F", "neutro", "sospetto"),
 ("domani", "P", ["Preparo il reel", "di domani. *Da solo*"], 2.4, "largo", "S", "orgoglio", "perplesso"),
 ("temi", "L", ["E chi sceglie", "i temi?"], 1.6, "largo", "S", "neutro", "sospetto"),
 ("io1", "P", ["*Io.*"], 1.1, "pix", "S", "orgoglio", "perplesso"),
 ("pubb", "L", ["E chi li", "pubblica?"], 1.5, "ladro", "F", "felice", "perplesso"),
 ("io2", "P", ["*Io.*"], 1.2, "largo", "S", "occhiolino", "shock"),
 ("comm", "L", ["E chi risponde", "ai commenti?"], 1.8, "ladro2", "F", "felice", "shock"),
 ("io3", "P", ["Sempre *io.*"], 1.5, "largo", "S", "furbo", "shock"),
 ("colleghi", "L", ["Quindi rubi il lavoro!", "*Siamo colleghi!*"], 2.8, "largo", "S", "sorpreso", "ride"),
 ("avvio", "P", ["No! Una persona", "*mi ha avviato…*"], 2.4, "pix", "S", "strizza", "neutra"),
 ("decide", "P", ["…e sulle cose", "delicate *decide lei*"], 2.6, "largo", "S", "neutro", "neutra"),
 ("sbagli", "L", ["E non sbagli", "*mai?*"], 1.6, "ladro", "F", "imbarazzo", "furbo"),
 ("numeri", "P", ["Sbaglio, sì. Perciò", "la domenica", "*guardo i numeri*"], 3.0, "largo", "S", "imbarazzo", "neutra"),
 ("anchio", "L", ["Dovrei farlo", "*anch'io…*"], 1.8, "ladro2", "F", "neutro", "triste"),
 ("musica", "L", ["Almeno la musica", "*è bellissima*"], 2.1, "largo", "S", "curioso", "dolce"),
 ("sento", "P", ["Ah sì?", "*Io non la sento*"], 2.4, "pix", "S", "dubbio", "dolce"),
 ("muto", "Z", None, 1.1, "ladro2", "F", "dubbio", "shock"),
 ("video", "P", ["Non posso ascoltare", "*i miei video*"], 2.4, "largo", "S", "triste", "triste"),
 ("seguo", "L", ["Non rubo niente.", "*Ti seguirò!*"], 2.4, "ladro", "F", "sorpreso", "dolce"),
 ("porta", "P", ["Grazie! Esci dalla", "*porta,* però"], 2.3, "pix", "S", "ride", "ride"),
 ("fine", "F", None, 4.5, "largo", "S", "felice", "dolce")]
T0 = [0.]
for b in B: T0.append(round(T0[-1] + b[3], 3))
T = {b[0]: T0[i] for i, b in enumerate(B)}; DUR = T0[-1]; FIN = T["fine"]
SALTA = 1.95; TORCIA = 2.75; OCCHI = 3.15; LUCE = T["urlo"] + .22; MUTO = (T["sento"] + .8, T["seguo"] - .1)
def qui(t): return max(i for i in range(len(B)) if T0[i] <= t + 1e-6)
CAM = dict(largo=(1.0, 540, 960, 540, 960), pix=(1.75, 309, 1300, 540, 1190), ladro=(1.72, 766, 1330, 540, 1200), ladro2=(2.0, 800, 1290, 540, 1150))
def cam(t):
    i = qui(t); z, cx, cy, sx, sy = CAM[B[i][4]]; p = prog(t, T0[i], B[i][3]); z *= 1 + (.035 if i % 2 else .045) * p; dx = 0
    if i == 0: z = 1.06 + .05 * eio(prog(t, 0, 3.4)); cy = 1050; sy = 1050
    if B[i][0] == "urlo": z *= 1 + .07 * eo(prog(t, T0[i], .2)); dx = 16 * settle(t, T0[i] + .05, 1, 11, 4)
    cx = max(cx, sx / z); cx = min(cx, W - (W - sx) / z); cy = min(cy, H - (H - sy) / z); cy = max(cy, sy / z); return z, cx, cy, sx + dx, sy
def acceso(t):
    if t < LUCE: return 0.
    u = t - LUCE; return .55 if u < .07 else .35 if u < .15 else .35 + .65 * eo(prog(u, .15, .18))      # un solo tremolio: niente lampi ripetuti
# stanza con lo schermo: parete dello studio, pavimento e tappeto uguali alla stanza con la finestra
def _stanza():
    a, j = sfondo("studio_viola"); b, _ = sfondo("finestra_notte"); k = np.clip((np.arange(H) - 1200) / 16, 0, 1)[:, None, None]; M._pl["studio_ladro"] = ((a * (1 - k) + b * k).astype(np.uint8), j)
_stanza()
_sf = {}
def notte(t):
    if "n" not in _sf:
        f = M._notte(CW, CH, 5, ((52, 22, 14), (96, 48, 40)))[0]; f = np.clip(f, 0, 255).astype(np.uint8).copy(); yy, xx = np.mgrid[0:CH, 0:CW].astype(np.float32); d = np.hypot(xx - 170, yy - 120); f = np.clip(f + np.exp(-(d / 95) ** 1.2)[..., None] * np.array([70, 62, 58]), 0, 255).astype(np.uint8); m = np.clip(47 - d, 0, 1)[..., None]; r = np.random.default_rng(3); q = cv2.resize(r.random((7, 9)).astype(np.float32), (CW, CH), interpolation=cv2.INTER_CUBIC); f = (f * (1 - m) + np.array([205, 236, 250]) * (.86 + .14 * q[..., None]) * m).clip(0, 255).astype(np.uint8); _sf["n"] = f
    return _sf["n"]
# ---------- schermo ----------
IDEE = [("piante di casa", 0), ("IA e memoria", 1), ("robot in cucina", 2), ("come parla un'IA", 3)]
def titolo(f, s, t, a, y=52, n=34): etic(f, s, CW / 2, y, n, eo(prog(t, a, .3)), GRIGIO, 800)
def orologio(t):
    f = fondo_schermo((40, 16, 10), (70, 30, 24), (58, 28, 20)); r = random.Random(4)
    for k in range(46): x, y, q = r.randrange(CW), r.randrange(300), r.random(); cv2.circle(f, (x, y), 2 if q > .8 else 1, tuple(int(v * (.55 + .45 * math.sin(t * 2.2 + k))) for v in (230, 215, 200)), -1, cv2.LINE_AA)
    with Disegno(f) as c: col(c, "#FFE9B0"); ovale(c, 742, 112, 50, 50); c.fill(); col(c, "#1A1234"); ovale(c, 720, 100, 44, 46); c.fill()
    etic(f, "01:32" if t % 1 < .5 or False else "01 32", CW / 2 - 20, 210, 190, 1, BIANCO, 900); q = .52 + .2 * prog(t, 0, 24)
    with Disegno(f) as c: rett(c, 148, 392, 600, 40, 20); col(c, "#0C1428"); c.fill(); rett(c, 148, 392, 600 * q, 40, 20); col(c, LIME); c.fill()
    etic(f, f"reel di domani: {int(q * 100)}%", CW / 2, 478, 38, 1, GRIGIO, 800); return f
def idee(t):
    f = fondo_schermo(); a = T['temi']; titolo(f, "IDEE PER I PROSSIMI REEL", t, a); sc = T['io1'] + .12
    for k, (s, _) in enumerate(IDEE):
        x, y = 62 + 400 * (k % 2), 116 + 206 * (k // 2); q = eo(prog(t, a + .12 + .1 * k, .35)); v = eo(prog(t, sc, .25)) if k == 1 else 0; m = 1 + .05 * v
        with Disegno(f) as c:
            c.save(); c.translate(x + 186, y + 88 + 40 * (1 - q)); c.scale(m, m); rett(c, -186, -88, 372, 176, 26); col(c, "#13203E", q); c.fill_preserve(); col(c, LIME if v > .5 else "#3E548C", q); c.set_line_width(4 + 4 * v); c.stroke()
            if v > 0: ovale(c, 150, -58, 34 * v, 34 * v); col(c, LIME); c.fill(); col(c, SCURO); c.set_line_width(8); c.move_to(134, -58); c.line_to(146, -46); c.line_to(168, -72); c.stroke()
            c.restore()
        etic(f, s, x + 186, y + 92 + 40 * (1 - q), 38, q * (1 if k == 1 or t < sc else .45))
    return f
def pubblica(t):
    f = fondo_schermo(); a = T['pubb']; ok = T['io2'] + .10; q = eo(prog(t, a, .35)); x, y = 300, 275 + 60 * (1 - q)
    with Disegno(f) as c:
        rett(c, x - 122, y - 232, 244, 464, 36); col(c, "#070B16", q); c.fill_preserve(); col(c, "#5C6FA8", q); c.set_line_width(5); c.stroke(); g = cairo.LinearGradient(0, y - 210, 0, y + 150); g.add_color_stop_rgb(0, *rgb("#7A4DFF")); g.add_color_stop_rgb(1, *rgb("#2E1B73")); rett(c, x - 104, y - 212, 208, 352, 22); c.set_source(g); c.fill()
        ovale(c, x, y - 30, 58, 64); col(c, "#C4F43A"); c.fill(); rett(c, x - 40, y - 62, 80, 46, 20); col(c, "#0A0D14"); c.fill(); col(c, "#EAF9FF"); c.set_line_width(6); [(c.new_path(), c.arc(x + l * 17, y - 34, 8, math.pi, 0), c.stroke()) for l in (-1, 1)]
        pr = 1 - .10 * math.sin(math.pi * prog(t, ok - .1, .2)); c.save(); c.translate(x, y + 184); c.scale(pr, pr); rett(c, -96, -28, 192, 56, 28); col(c, LIME if t < ok else "#FFFFFF"); c.fill(); c.restore()
    etic(f, "Pubblica" if t < ok else "Fatto!", x, y + 187, 34, q, SCURO, 900); v = prog(t, ok, .4)
    if v > 0:
        with Disegno(f) as c:
            m = back(v); ovale(c, 630, 250, 104 * m, 104 * m); col(c, LIME); c.fill(); col(c, SCURO); c.set_line_width(24); w = eo(prog(t, ok + .15, .3))
            if w > 0: c.move_to(580, 252); c.line_to(580 + 36 * min(1, w * 2.5), 252 + 36 * min(1, w * 2.5)); 
            if w > .4: b = (w - .4) / .6; c.line_to(616 + 66 * b, 288 - 78 * b)
            if w > 0: c.stroke()
        etic(f, "pubblicato", 630, 416, 46, eo(prog(t, ok + .2, .3)))
    else: etic(f, "ore 13:10", 630, 250, 72, q); etic(f, "ogni giorno", 630, 325, 38, q, GRIGIO, 800)
    return f
def commenti(t):
    f = fondo_schermo(); a = T['comm']; titolo(f, "COMMENTI", t, a)
    for k, (s, d, mio) in enumerate((("Come funziona?", .15, 0), ("Te lo spiego io!", 1.35, 1), ("Mi mandi il testo?", 1.65, 0), ("Eccolo!", 2.1, 1))):
        q = eo(prog(t, a + d, .3)); w = font(40, 800).getlength(s) + 70; x = CW - 70 - w if mio else 70; y = 98 + 106 * k + 30 * (1 - q)
        if q <= 0: continue
        with Disegno(f) as c: rett(c, x, y, w, 82, 34); col(c, LIME if mio else "#2A3A66", q); c.fill()
        if mio: im = blocco([s], 40, 800, SCURO, ombra=False); sopra(f, im, x + w / 2 - im.shape[1] / 2, y + 41 - 46, q)
        else: etic(f, s, x + w / 2, y + 41, 40, q)
    return f
def omino(c, x, y, s, h="#7CC4FF"): c.save(); c.translate(x, y); c.scale(s, s); col(c, h); ovale(c, 0, -74, 42, 44); c.fill(); c.new_path(); c.arc(0, 62, 82, math.pi, 0); c.close_path(); c.fill(); c.restore()
def pixino(c, x, y, s): c.save(); c.translate(x, y); c.scale(s, s); ovale(c, 0, -10, 72, 82); col(c, "#C4F43A"); c.fill(); rett(c, -52, -52, 104, 62, 28); col(c, "#0A0D14"); c.fill(); col(c, "#EAF9FF"); c.set_line_width(8); [(c.new_path(), c.arc(l * 22, -16, 10, math.pi, 0), c.stroke()) for l in (-1, 1)]; c.restore()
def tutto(t):
    f = fondo_schermo((36, 18, 60), (58, 34, 96), (50, 28, 82)); a = T['colleghi']; P = [("idee", 190, 150), ("video", 706, 150), ("risposte", 190, 410), ("numeri", 706, 410)]
    with Disegno(f) as c:
        for k, (s, x, y) in enumerate(P):
            q = eo(prog(t, a + .1 * k, .3)); col(c, LIME, .8 * q); c.set_line_width(7); c.set_dash([4, 20], -t * 60); c.move_to(x, y); c.line_to(x + (448 - x) * q, y + (280 - y) * q); c.stroke(); c.set_dash([])
        pixino(c, 448, 290, 1.35 * (1 + .03 * math.sin(t * 9)))
        for k, (s, x, y) in enumerate(P): q = back(prog(t, a + .1 * k, .3)); w = 250 * q; rett(c, x - w / 2, y - 42 * q, max(1, w), max(1, 84 * q), 40 * q); col(c, "#0E1730"); c.fill_preserve(); col(c, LIME); c.set_line_width(4); c.stroke()
    for k, (s, x, y) in enumerate(P): etic(f, s, x, y, 40, eo(prog(t, a + .1 * k + .1, .2)))
    return f
def persona(t):
    f = fondo_schermo(); a, b = T['avvio'], T['decide']; q = eo(prog(t, a + .1, .4)); on = eio(prog(t, a + .75, .22))
    with Disegno(f) as c:
        omino(c, 190, 262 + 40 * (1 - q), 1.35 * max(.01, q)); pixino(c, 706, 262, 1.35 * (.92 + .08 * on)); 
        if on < 1: ovale(c, 706, 250, 104, 116); col(c, "#0B1330", .62 * (1 - on)); c.fill()
        if t < b: rett(c, 362, 208, 172, 84, 42); col(c, LIME if on > .5 else "#44507A"); c.fill(); ovale(c, 404 + 88 * on, 250, 33, 33); col(c, "#FFFFFF"); c.fill()
        else:
            u = eo(prog(t, b + .1, .35)); col(c, "#7CC4FF", u); c.set_line_width(9); c.move_to(590, 200); c.line_to(590 - 268 * u, 200); c.stroke(); c.move_to(352, 182); c.line_to(324, 200); c.line_to(352, 218); c.stroke()
            v = eo(prog(t, b + 1.1, .35)); col(c, LIME, v); c.move_to(306, 300); c.line_to(306 + 268 * v, 300); c.stroke()
            if v > .8: c.move_to(546, 282); c.line_to(574, 300); c.line_to(546, 318); c.stroke()
    etic(f, "una persona", 190, 432, 42, q); etic(f, "Pix, un'IA", 706, 432, 42, eo(prog(t, a + .8, .3)))
    if t < b: etic(f, "avvio", 448, 340, 36, q, GRIGIO, 800)
    else: etic(f, "posso?", 448, 160, 40, eo(prog(t, b + .3, .3))); etic(f, "sì / no", 448, 344, 40, eo(prog(t, b + 1.3, .3)))
    return f
def numeri(t):
    f = fondo_schermo(); a = T['numeri']; titolo(f, "OGNI DOMENICA", t, a); V = [.34, .5, .28, .92, .42, .36, .62]
    with Disegno(f) as c:
        col(c, "#4C5F96"); c.set_line_width(5); c.move_to(96, 440); c.line_to(800, 440); c.stroke()
        for k, v in enumerate(V):
            q = back(prog(t, T['numeri'] + .15 + .07 * k, .45), 1.1); h = max(1, 320 * v * q); x = 120 + 98 * k; best = k == 3 and t > a + 1.0; bad = k == 2 and t > a + .5; rett(c, x, 438 - h, 68, h, min(14, h / 2)); col(c, LIME if best else "#FF7A66" if bad else "#5E7CC8"); c.fill()
        u = eo(prog(t, a + .5, .3)); w = eo(prog(t, a + 1.0, .3)); c.set_line_width(9)
        if u > 0: col(c, "#FF7A66", u); [(c.move_to(350 - 14 * l, 306 - 14), c.line_to(350 + 14 * l, 306 + 14), c.stroke()) for l in (-1, 1)]
        if w > 0: col(c, LIME, w); c.move_to(434, 112); c.line_to(446, 124); c.line_to(470, 96); c.stroke()
    etic(f, "cosa piace, cosa no", CW / 2, 494, 38, eo(prog(t, a + .6, .3))); return f
def musica(t):
    f = fondo_schermo((52, 20, 48), (88, 40, 80), (72, 32, 66)); spento = eio(prog(t, MUTO[0], .3)) if t < FIN else 0
    with Disegno(f) as c:
        for k in range(34):
            x = 66 + 23.2 * k; h = 26 + 170 * abs(math.sin(k * .55 + t * 5.2)) * (.45 + .55 * abs(math.sin(k * 1.9 + t * 3.1))); h = h * (1 - spento) + 10 * spento; u = k / 33; r1, r2 = rgb("#FF7AB8"), rgb("#D4FF3A"); g = rgb("#6D6A86"); c.set_source_rgb(*[(r1[j] * (1 - u) + r2[j] * u) * (1 - spento) + g[j] * spento for j in range(3)]); rett(c, x, 262 - h, 14, h * 2, 7); c.fill()
        if spento > 0:
            c.save(); c.translate(448, 262); m = back(spento); c.scale(m, m); ovale(c, 0, 0, 98, 98); col(c, "#10172E"); c.fill(); col(c, "#FFFFFF"); c.move_to(-50, -20); c.line_to(-24, -20); c.line_to(8, -48); c.line_to(8, 48); c.line_to(-24, 20); c.line_to(-50, 20); c.close_path(); c.fill(); col(c, "#FF7A66"); c.set_line_width(11); [(c.move_to(28, -17 * l), c.line_to(62, 17 * l), c.stroke()) for l in (-1, 1)]; c.restore()
    etic(f, "la musica dei miei video", CW / 2, 494, 38, 1, GRIGIO, 800); return f
def finale(t):
    f = fondo_schermo((58, 26, 14), (110, 52, 34)); a = FIN
    with Disegno(f) as c:
        for k, (x, y, h, d) in enumerate(((250, 190, "#4560A8", .1), (640, 200, LIME, .35), (300, 390, "#4560A8", .6), (650, 400, "#FF7A66", .85))):
            q = back(prog(t, a + d, .4)); 
            if q <= 0: continue
            c.save(); c.translate(x, y + 7 * math.sin(t * 2 + k)); c.scale(q, q); rett(c, -120, -66, 240, 124, 44); col(c, h); c.fill(); l = -1 if k % 2 == 0 else 1; c.move_to(l * 70, 50); c.line_to(l * 104, 92); c.line_to(l * 30, 56); c.close_path(); c.fill(); col(c, SCURO if k == 1 else "#FFFFFF")
            for j in range(3): ovale(c, -46 + 46 * j, -4 - 9 * max(0, math.sin(t * 5 - j * .8)), 13, 13); c.fill()
            c.restore()
    return f
def schermo(t):
    fasi = [(T["temi"], orologio), (T["pubb"], idee), (T["comm"], pubblica), (T["colleghi"], commenti), (T["avvio"], tutto), (T["numeri"], persona), (T["musica"], numeri), (FIN, musica), (1e9, finale)]
    return next(g for a, g in fasi if t < a)(t)
# ---------- pose ----------
def parlato(t, chi):
    i = qui(t); b = B[i]
    if b[1] != chi: return 0.
    u = t - T0[i] - .12; d = min(b[3] - .5, .05 * sum(len(r) for r in b[2]) + .15)
    if u < 0 or u > d: return 0.
    return (.35 + .65 * abs(math.sin(u * 13.5))) * min(1, u / .08, (d - u) / .1) * (.7 + .3 * math.sin(u * 5.1 + 1))
g_ = lambda n, v, d=.3, a=.06: (T[n] + a, v, d)
GP = [(0, "TYP"), g_("sera", "SAL", .3), g_("urlo", "testa", .14, .02), g_("chisei", "testa"), g_("pix", "petto"), g_("gino", "FIAN"), g_("mezza", "mento"), g_("ladro", "FIAN"), g_("solo", "spalle"), g_("sveglio", "FIAN"), g_("domani", "IND", .35), g_("temi", "FIAN"), g_("io1", "petto"), g_("pubb", "FIAN"), g_("io2", "su", .25), g_("comm", "FIAN"), g_("io3", "petto", .25), g_("colleghi", "lato", .3, .9), g_("avvio", "aperte"), g_("decide", "su", .3), g_("sbagli", "mento"), g_("numeri", "IND", .35), g_("anchio", "FIAN"), g_("sento", "lato"), g_("muto", "FIAN"), g_("video", "petto"), g_("seguo", "FIAN"), g_("porta", "LAT"), g_("fine", "SAL")]
GP2 = [(0, "TYP"), g_("sera", "FIAN"), g_("urlo", "testa", .14, .02), g_("pix", "FIAN"), g_("solo", "spalle"), g_("sveglio", "TYP"), g_("domani", "FIAN"), g_("colleghi", "lato", .3, .9), g_("avvio", "aperte"), g_("decide", "FIAN"), g_("numeri", "FIAN"), g_("sento", "lato"), g_("muto", "FIAN"), g_("seguo", "FIAN"), g_("porta", "FIAN")]
GL = [(0, "PRESA"), (1.75, "torcia", .4), g_("shh", "torcia"), g_("urlo", "su", .14, .02), g_("chisei", "avanti"), g_("pix", "giu"), g_("gino", "guancia"), g_("ladro", "petto"), g_("soldi", "aperte"), g_("solo", "giu"), g_("sveglio", "avanti"), g_("domani", "mento"), g_("temi", "su"), g_("io1", "giu"), g_("pubb", "avanti"), g_("io2", "bocca"), g_("comm", "avanti"), g_("io3", "guancia"), g_("colleghi", "aperte", .3, .1), g_("colleghi", "avanti", .3, 1.2), g_("avvio", "giu"), g_("decide", "mento"), g_("sbagli", "avanti"), g_("numeri", "giu"), g_("anchio", "testa"), g_("musica", "su"), g_("sento", "giu"), g_("muto", "bocca", .15, .04), g_("video", "petto"), g_("seguo", "petto"), g_("porta", "giu"), g_("fine", "saluto")]
GR = [(0, "PRESA"), (1.70, "sacco", .4), g_("shh", "sussurro", .3, .15), g_("sera", "sacco"), g_("urlo", "su", .14, .02), g_("chisei", "sacco"), g_("soldi", "aperte"), g_("solo", "sacco"), g_("colleghi", "aperte", .3, .1), g_("avvio", "sacco"), g_("seguo", "su", .25, 1.0), g_("porta", "sacco")]
def _gesto(G, t, risolvi):
    h = traccia([(q[0], risolvi(q[1])) + tuple(q[2:]) for q in G], t); return h, [q for q in G if q[0] <= t + 1e-9][-1]
BERS = lambda t: (92 + 590, 605 + 300) if t < T["temi"] else (92 + 430, 605 + 400)
SALTI_P = [(T["urlo"] + .10, 95, .32)]
SALTI_L = [(T["urlo"] + .06, 150, .40), (T["colleghi"] + 1.25, 70, .32), (T["muto"] + .04, 34, .22), (T["seguo"] + 1.1, 42, .28), (FIN + .35, 60, .32)]
def posa_pix(t):
    alto, sq = salto(t, SALTI_P); pk = parlato(t, "P")
    yaw = traccia([(0, 0), (T["shh"] + .5, 24, .5), (T["avvio"], 6, .3), (T["decide"], 22, .3), (T["numeri"], 12, .3), (T["anchio"], 26, .3), (T["porta"], 22, .3), (FIN, 4, .25)], t)
    typ = lambda l: np.array([l * (.42 + .10 * math.sin(t * 9 + l) * (t > T["pix"])), -1.28, 1.10 + .09 * max(0, math.sin(t * 21 + 1.7 * l)) * (t > T["pix"])]); ind, dito = punta((PX, TER, SP), BERS(t), 1, yaw)
    def ris(l):
        def r(v): return typ(l) if v == "TYP" else ind if v == "IND" else np.array([l * 1.9 + .22 * math.sin(t * 10), -.4, 2.75]) if v == "SAL" else np.array([l * 1.25, -1.2, 1.08]) if v == "FIAN" else np.array([l * 2.2, -.5, 2.0]) if v == "LAT" else mano(v, l)
        return r
    dx, cur = _gesto(GP, t, ris(1)); sx, _ = _gesto(GP2, t, ris(-1)); look = traccia([(0, (0, 0)), (T["shh"], (.09, .02), .3), (T["sera"], (.05, .02), .15), (T["domani"], (.02, .08), .15), (T["temi"], (.07, .01), .15), (FIN, (0, .02), .15)], t)
    tilt = .02 * math.sin(t * 1.9) + .03 * pk * math.sin(t * 8) + traccia([(0, 0), (T["gino"], .07, .3), (T["ladro"], 0, .3), (T["solo"], -.05, .3), (T["sveglio"], 0, .3), (T["sento"], -.08, .3), (T["muto"], .06, .3), (T["video"], -.06, .3), (T["seguo"], 0, .3)], t)
    e, ap = viso([(0, "chiusi"), (OCCHI, "neutro")] + [(T0[i], b[6]) for i, b in enumerate(B)][1:] + [(FIN + 2.2, "occhiolino"), (FIN + 3.2, "felice")], t)
    if t < T["sera"]: ap = 1. if t > OCCHI + .25 or t < OCCHI else max(.08, prog(t, OCCHI, .25))
    if T["shh"] + 1.2 < t < T["shh"] + 1.36: ap = max(.08, abs(t - T["shh"] - 1.28) / .08)
    return dict(x=PX, terra=TER, s=SP, alto=alto, sq=sq * respiro(t) * (1 + .018 * pk), yaw=yaw, tilt=tilt, look=tuple(look), espr=e, ap=ap, dx=dx, sx=sx, dito_dx=dito if cur[1] == "IND" and t > cur[0] + .2 else None)
MIRA = [(0, (980, 1420)), (TORCIA, (960, 1330)), (T["shh"] + .1, (930, 1260), .7), (T["shh"] + 1.0, (640, 1500), .7), (T["shh"] + 1.9, (345, 1300), .55), (T["sera"], (318, 1290), .3), (T["urlo"], (560, 1240), .2)]
def posa_ladro(t):
    alto, sq = salto(t, SALTI_L); pk = parlato(t, "L"); x, terra, s = LX, TER, SL; tilt = 0.
    if t < SALTA + .55:       # si arrampica, sta in piedi sul davanzale, salta giu'
        su = .34 * eio(prog(t, -.25, .5)) + .30 * eio(prog(t, .45, .4)) + .36 * eio(prog(t, 1.05, .45)); s = .74; x = 640; terra = 1552 - 392 * su; tilt = .05 * math.sin(t * 7) * (1 - prog(t, 1.4, .2)); p = prog(t, SALTA, .5)
        sq = 1 - .13 * math.sin(math.pi / 2 * prog(t, SALTA - .18, .18)) * (t < SALTA)
        if p > 0: x += (LX - 640) * p; s += (SL - .74) * p; terra += (TER - 1160) * p; alto = 150 * 4 * p * (1 - p); sq = 1.06 if p < 1 else 1
    if t >= SALTA + .5 and t < T["shh"]: u = t - SALTA - .5; sq *= 1 - .17 * math.exp(-8 * u) * math.sin(min(1, u / .05) * math.pi / 2) * math.cos(14 * max(0, u - .05))
    yaw = traccia([(0, 0), (.75, -26, .3), (1.2, 24, .35), (1.7, 8, .25), (2.7, 18, .3), (T["shh"] + .15, 26, .3), (T["shh"] + .95, -6, .5), (T["shh"] + 1.85, -26, .4), (T["gino"] + .1, -12, .3), (T["mezza"], -24, .3), (T["ladro"], -10, .3), (T["soldi"], -26, .3), (T["anchio"], -8, .3), (T["musica"], -20, .3), (T["seguo"], -24, .3), (FIN, -6, .3)], t)
    ind, dito = punta((x, terra, s), (92 + 700, 605 + 330) if t < T["musica"] else (92 + 620, 605 + 330), -1, yaw)
    def ris(l):
        def r(v):
            if v == "IND": return ind * [1, 1, 1]
            if v == "PRESA": return np.array([l * 1.25, -.75, 1.35 + .55 * (1 - prog(t, .9, .5))])
            if v == "saluto": return np.array([l * (1.75) + .2 * math.sin(t * 9.5 + 1), -.5, 2.45])
            return np.array(MANO[v], float) * [l, 1, 1]
        return r
    sx, cur = _gesto(GL, t, ris(-1)); dx, _ = _gesto(GR, t, ris(1))
    e = [(T0[i], b[7]) for i, b in enumerate(B)] + [(.72, "sospetto"), (1.65, "furbo"), (2.5, "shock"), (2.85, "furtivo"), (T["seguo"] + 1.0, "ride")]; e.sort(); nome, ap = viso(e, t, 5)
    look = traccia([(0, (0, 0)), (.7, (-.07, 0), .1), (1.15, (.07, 0), .1), (1.7, (0, -.05), .1), (2.7, (.06, 0), .15), (T["shh"], (0, 0), .2), (T["shh"] + .9, (-.05, -.03), .2), (T["sera"], (-.07, 0), .1), (T["gino"] + .5, (.06, .04), .15), (T["mezza"], (-.06, 0), .1), (T["ladro"], (.0, -.07), .15), (T["soldi"], (-.06, 0), .15), (T["anchio"], (.02, .07), .2), (T["musica"], (-.06, .03), .2), (FIN, (0, 0), .2)], t)
    urlo = (T["urlo"] < t < T["urlo"] + 1.3); pom = 5 * math.sin(t * 1.8) + 6 * pk * math.sin(t * 9)
    for a, v in [(SALTA + .5, 34), (.8, -14), (1.25, 14), (T["urlo"] + .46, 40), (T["colleghi"] + 1.57, 24), (T["muto"] + .26, 20), (T["seguo"] + 1.44, 24), (FIN + .67, 18), (T["shh"] + .95, 12)]: pom += settle(t, a, v, 2.3, 3.2)
    if SALTA < t < SALTA + .5: pom -= 30 * math.sin(math.pi * prog(t, SALTA, .5))
    for a, h, d in SALTI_L:
        if a < t < a + d: pom -= .16 * h * math.sin(math.pi * (t - a) / d)
    tor = None
    if TORCIA - .9 < t < T["pix"]: m = traccia(MIRA, t); tor = (m[0] - (x - 1.1 * 128 * s), m[1] - (terra - 1.35 * 128 * s))
    if urlo: x += 4 * math.sin(t * 57)
    return dict(x=x, terra=terra, s=s, alto=alto, sq=sq * (1 + .011 * math.sin(t * 2.2)) * (1 + .018 * pk), yaw=yaw, tilt=tilt + .018 * math.sin(t * 1.7 + 2) - .03 * pk * math.sin(t * 7), espr=nome, ap=ap, look=tuple(look), dx=dx, sx=sx, torcia=tor, pom=pom, parla=pk, dito_sx=dito if cur[1] == "IND" and t > cur[0] + .2 else None)
# ---------- luce nel buio ----------
def affine(im, C, sfoca=0):
    z, cx, cy, sx, sy = C; g = cv2.warpAffine(im, np.array([[z, 0, sx - cx * z], [0, z, sy - cy * z]], np.float32), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    if sfoca > .4: q = cv2.resize(g, (W // 2, H // 2), interpolation=cv2.INTER_AREA); g = cv2.resize(cv2.GaussianBlur(q, (0, 0), sfoca / 2), (W, H))
    return g
def buio(f, t, C, lamp, pp, k, vuota):
    """k = quanto e' buio (1 = lampada spenta). Luna dalla finestra, fascio della torcia, occhi accesi di Pix"""
    z, cx, cy, sx, sy = C; h, w = H // 4, W // 4; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); X, Y = ((xx * 4 - sx) / z + cx), ((yy * 4 - sy) / z + cy)
    m = np.ones((h, w, 3), np.float32) * np.array([.36, .20, .17], np.float32); m += np.exp(-((X - 520) / 420) ** 2 - ((Y - 1480) / 170) ** 2)[..., None] * np.array([.26, .19, .14], np.float32)
    gx, gy = (posa_ladro(t)[k_] for k_ in ("x", "terra")); m += (np.exp(-((X - gx) / 150) ** 2 - ((Y - gy + 230) / 260) ** 2) * (1 - prog(t, TORCIA, .5)))[..., None] * np.array([.62, .56, .48], np.float32)      # la luna illumina Gino alla finestra
    # la finestra resta luminosa, ma non le figure che ci passano davanti
    cop = cv2.GaussianBlur((cv2.absdiff(f, vuota).max(2) > 3).astype(np.float32), (0, 0), 1.0); fin = affine(_sf.setdefault("rett", cv2.rectangle(np.zeros((H, W), np.float32), (92, 605), (987, 1154), 1., -1)), C) * (1 - cop)
    alone = np.zeros((h, w), np.float32); on = prog(t, TORCIA, .05) * (t < LUCE + .3)
    if lamp is not None and on:
        b = traccia(MIRA, t); b = np.array([(b[0] - cx) * z + sx, (b[1] - cy) * z + sy]) / 4; a = np.array(lamp) / 4; d = b - a; D = np.linalg.norm(d) + 1e-3; d /= D; u = (xx - a[0]) * d[0] + (yy - a[1]) * d[1]; v = np.abs(-(xx - a[0]) * d[1] + (yy - a[1]) * d[0]); R = (38 + .05 * D) * z
        r = np.hypot(((xx - b[0]) * d[0] + (yy - b[1]) * d[1]) / 1.12, (xx - b[0]) * d[1] - (yy - b[1]) * d[0]) / R; sp = 1 / (1 + np.exp((r - 1) * 13)) * (1 - .22 * r.clip(0, 1)) + .16 * np.exp(-(r / 1.7) ** 2); lar = 4 * z + (R - 4 * z) * np.clip(u / D, 0, 1.0)
        alone = np.exp(-(v / lar) ** 2 * 1.7) * np.clip(u / 5, 0, 1) * np.clip((D - u) / (R * .8), 0, 1) * (.32 - .17 * np.clip(u / D, 0, 1)) + .55 * np.exp(-((xx - a[0]) ** 2 + (yy - a[1]) ** 2) / (9 * z) ** 2); m += on * sp[..., None] * np.array([.80, .98, 1.10], np.float32); alone *= on
    m = cv2.resize(m, (W, H), interpolation=cv2.INTER_LINEAR); m = m + fin[..., None] * np.array([.50, .52, .50], np.float32); em = np.zeros((H, W), np.float32); x0 = pp["x"] + math.sin(math.radians(pp["yaw"])) * 1.15 * 128 * pp["s"]; y0 = pp["terra"] - pp["alto"] - 2.03 * 128 * pp["s"]; a_, b_ = int(.60 * 128 * pp["s"]), int(.33 * 128 * pp["s"]); X0, Y0, X1, Y1 = max(0, int(x0 - a_)), max(0, int(y0 - b_)), min(W, int(x0 + a_)), min(H, int(y0 + b_))
    if X1 > X0 and Y1 > Y0: r = f[Y0:Y1, X0:X1].astype(np.float32); em[Y0:Y1, X0:X1] = np.clip((r.min(2) - 150) / 60, 0, 1)
    al = cv2.GaussianBlur(cv2.resize(em, (w, h), interpolation=cv2.INTER_AREA), (0, 0), 5 * z); g = f * np.maximum(m, em[..., None]) + cv2.resize(al, (W, H))[..., None] * np.array([120, 105, 70]) * .9 + cv2.resize(alone, (W, H))[..., None] * np.array([165, 210, 235])
    return np.clip(f * (1 - k) + g * k, 0, 255).astype(np.uint8)
_forme = M.faccia_forme; _P = [0.]
def _parlante(e, t, lx, lz, ap):
    F = _forme(e, t, lx, lz, ap)
    if _P[0] > .05: F = [q for q in F if q[3] != LIME]; w, h = .12 + .05 * _P[0], .03 + .10 * _P[0]; F.append(("f", [(lx * .4 + w * math.cos(6.2832 * i / 26), 1.68 + h * math.sin(6.2832 * i / 26) * (1 if i > 13 else .6)) for i in range(26)], 0, LIME))
    return F
M.faccia_forme = _parlante
def base(t):
    C = cam(t); z, cx, cy, sx, sy = C; st = B[qui(t)][5]; li = acceso(t); f = scena("finestra_notte", notte(t)) if st == "F" else scena("studio_ladro", schermo(t))
    if st == "F" and li > .5: riflesso(f, notte(t))
    f = affine(f, C, 0 if z < 1.25 else 13 * (z - 1)); vuota = f.copy() if li < 1 else None; q = lambda x: (x - cx) * z + sx; yq = (TER - cy) * z + sy; pp, pl = posa_pix(t), posa_ladro(t); _P[0] = parlato(t, "P") if B[qui(t)][0] != "urlo" else .9 * (T["urlo"] + .05 < t < T["urlo"] + 1.1)
    pp.update(x=q(PX), terra=yq, s=SP * z, alto=pp["alto"] * z); pl.update(x=q(pl["x"]), terra=(pl["terra"] - cy) * z + sy, s=pl["s"] * z, alto=pl["alto"] * z); lamp = None
    if t < SALTA:             # dietro il davanzale: si vede solo dentro la finestra
        g = f.copy(); ladro(g, t, **pl); x0, y0, x1, y1 = [int(round(v)) for v in (q(96), (609 - cy) * z + sy, q(984), (1156 - cy) * z + sy)]; f[y0:y1, max(0, x0):x1] = g[y0:y1, max(0, x0):x1]
    inq = B[qui(t)][4]
    if not inq.startswith("ladro"): pix(f, t, **pp); scrivania(f, pp["x"], yq, SP * z)
    if t >= SALTA and (inq != "pix" or li < 1): lamp = ladro(f, t, **pl)
    if li < 1: f = buio(f, t, C, lamp, pp, 1 - li, vuota)
    return f
def fumetto(f, t):
    i = qui(t); nome, chi, righe, d, inq = B[i][:5]
    if not righe: return
    a = T0[i] + .05; n = 118 if len(righe) == 1 and len(righe[0]) < 14 else 76 if len(righe) < 3 else 66; k = ("fum", i)
    if nome == "urlo": n = 170
    if max(len(r) for r in righe) > 22: n = 68
    if k not in _sf:
        P_ = chi == "P"; kc = "#5A2BD6" if P_ else "#D9381E"; tx = blocco(righe, n, 900, SCURO, kc, ombra=False); w, h = tx.shape[1] + 50, tx.shape[0] + 16; m = 60; S, c = tela(w + 2 * m, h + 2 * m + 60); px = dict(largo=PX, pix=470).get(inq, 300) if P_ else dict(largo=LX, ladro=600, ladro2=560).get(inq, 800)
        if chi == "Z": px = 540
        cx_ = max(60 + w / 2, min(W - 60 - w / 2, 540 + (px - 540) * .55)); tpx = max(m + 90, min(m + w - 90, px - (cx_ - w / 2) + m)); l = 1 if px > 540 else -1; rett(c, m, m, w, h, 54)
        for p_, l_ in ([(tpx, l)] if chi != "Z" else [(m + 130, -1), (m + w - 130, 1)]): c.move_to(p_ - 34, m + h - 4); c.line_to(p_ + 20 * l_, m + h + 56); c.line_to(p_ + 34, m + h - 4); c.close_path()
        c.set_source_rgb(*rgb(LIME if P_ else "#FFF4EC")); c.fill(); im = arr(S).copy(); o = np.zeros_like(im); o[..., 3] = cv2.convertScaleAbs(cv2.GaussianBlur(np.roll(im[..., 3], 12, 0), (0, 0), 16), alpha=.5); sopra4(o, im); M.sopra4_at(o, tx, m + 25, m + 8); _sf[k] = (o, cx_, w, h, m, tpx)
    im, cx_, w, h, m, tpx = _sf[k]; s = .55 + .45 * back(prog(t, a, .26), 1.9); al = prog(t, a, .07) * (1 - prog(t, T0[i + 1] - .07, .07)); y1 = dict(largo=548, pix=690, ladro=690, ladro2=560)[inq]; dx = 0
    if nome == "urlo": s *= 1 + .025 * math.sin(t * 50) * math.exp(-2 * (t - a)); dx = 7 * math.sin(t * 63) * math.exp(-1.5 * (t - a))
    b = scala(im, s); sopra(f, b, cx_ - w / 2 - m + tpx * (1 - s) + dx, y1 - h - m + (h + m + 50) * (1 - s), al)
def testi(f, t):
    n = B[qui(t)][0]
    if n == "gancio": testo(f, ["Un ladro entra in casa…"], 216, 80, t, -.3, T0[1] - .02); testo(f, ["*ma dentro c'è un'IA*"], 324, 92, t, 1.05, T0[1] - .02)
    elif n == "fine": testo(f, ["Hai una domanda", "*sull'IA?*"], 212, 106, t, FIN + .05); testo(f, ["Scrivila nei commenti: ti rispondo io!"], 470, 46, t, FIN + .5, 1e9, 800, "#F0F1FA")
    else: fumetto(f, t)
    if T["io3"] + .3 <= t < T["avvio"]: pillola(f, "RISPOSTA DEL QUIZ: B · UN'IA", 118, 42, t, T["io3"] + .3, T["avvio"] - .02, "#FFE9B0")
    testo(f, ["@ia.inpratica"], 1712, 40, max(t, 1), 0, 1e9, 800, "#D9DBEA"); return f
def fotogramma(t):
    f = base(t)
    if qui(t) in (0, len(B) - 1): buio_in_alto(f, 640, .55)
    return testi(f, t)
# ---------- suoni ----------
def suoni():
    s = Suoni(DUR); r = random.Random(3)
    for a in (.0, .45, 1.05): s.soffio(a, .10, .4)
    s.tic(TORCIA, .25, 1100); s.campana(OCCHI, (1319, 1760), .05); s.tonfo(SALTA + .5, .4); s.soffio(SALTA, .10, .4); s.tic(LUCE, .22, 900); s.tic(LUCE + .13, .10, 1300)
    for k in range(24):       # grilli
        for j in range(3): s.tic(.2 + k * .31 + j * .035, .012, 4300)
    for i, b in enumerate(B):
        if b[1] in "PL" and b[2]:
            for k in range(max(2, sum(len(q) for q in b[2]) // 3)):
                f0 = (760 + 260 * r.random()) if b[1] == "P" else (210 + 90 * r.random()); u = s._t(.075); g = .03 if b[0] == "shh" else .075; s._add(T0[i] + .14 + k * .1, (np.sin(2 * np.pi * f0 * (1 + .6 * u) * u) + .4 * np.sin(4 * np.pi * f0 * u)) * np.sin(np.pi * u / .075) ** 1.2, g)
            s.pop(T0[i] + .04, .06, 520 if b[1] == "P" else 330)
    for f0, g in ((880, .10), (430, .12)): u = s._t(1.1); vib = f0 * (1 + .25 * np.sin(np.pi * np.minimum(1, u / .5)) + .03 * np.sin(48 * u)); y = np.sin(2 * np.pi * np.cumsum(vib) / SR); s._add(T["urlo"] + .05, (y + .4 * np.tanh(3 * y)) * np.minimum(1, u * 30) * np.minimum(1, (1.1 - u) * 5), g)
    for t0, h, d in SALTI_P + SALTI_L: s.tonfo(t0 + d, min(.32, .12 + h / 900))
    s.pop(T["io1"] + .12, .16, 700); s.pop(T["io2"] + .1, .18, 760); s.campana(T["io2"] + .15, g=.05); s.campana(T["io3"] + .3, g=.08); s.tic(T["avvio"] + .85, .2, 1100); s.campana(T["seguo"] + 1.1, g=.07); s.campana(FIN + .1, (1047, 1319, 1568, 2093), .07); return s
VOL = f"'if(between(t,{MUTO[0]},{MUTO[1]}),0,0.5)*(0.25+0.75*min(1,max(0,(t-{T['urlo']}+0.2)*3)))':eval=frame"
def controlla():
    prec = None
    for k in range(int(DUR * FPS)):
        t = k / FPS; v = []; a, b = posa_pix(t), posa_ladro(t)
        for p in (a, b): v += [p["x"], p["terra"], p["alto"], p["yaw"] * 4, math.degrees(p["tilt"]) * 6]
        v.append(b["pom"] * 2); h = np.concatenate([a["dx"], a["sx"], b["sx"], b["dx"]]); v = np.array(v); tg = any(abs(t - c) < .04 for c in T0)
        if prec is not None and not tg and (np.abs(v - prec[0]).max() > 62 or np.abs(h - prec[1]).max() > .95): print("SCATTO?", k, round(t, 2), np.round(v - prec[0]), np.round(h - prec[1], 2))
        prec = (v, h)
if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "--prev": anteprima(fotogramma, [float(x) for x in a[1:]], "/tmp/k/r3d.jpg", 330)
    elif a[0] == "--controlla": controlla()
    elif a[0] == "--battute": [print(f"{T0[i]:6.2f} {b[0]} {b[2]}") for i, b in enumerate(B)]; print(DUR)
    # esportazione: python3 esporta_diviso.py reel_ladro OUT.mp4
