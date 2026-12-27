"""Storie 2D del 28-31/12/2026: immagini (quiz, nuovo reel, parola, lo sapevi, mito) e video
(dietro le quinte 29/12: Pix sommerso dagli articoli; 31/12: la lista dei temi 2027 che si srotola;
festa 31/12: Pix stappa lo spumante). uso: storie_fine_anno.py img|dietro29|dietro31|festa31|prev NOME t.. OUTDIR"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(__file__))
from base2d import *

def save_jpg(f, path): Image.fromarray(f[..., ::-1]).save(path, quality=92)
def P_(cx, feet, h, expr, t=0., **k): return Pose(cx, feet, h / 385, expr=expr, **k)

# ======================= IMMAGINI =======================
def quiz(q, opts, path):
    s, c = new(); bg(c, (540, 1500))
    f0 = TB(72); qh = para_h(q, f0, 920, 84); y = 350 + qh + 36; ys = []
    for k in range(3):
        rrect(c, 90, y, 900, 140, 40); fillp(c, BOX); stroke(c, BORD, 3); circ(c, 170, y + 70, 38); fill(c, LIME); ys.append(y); y += 160
    pix(c, P_(540, 1700, 300, "perplesso")); f = to_bgr(s)
    para(f, 260, "QUIZ DEL GIORNO", SB(46), LIME); para(f, 350, q, f0, TXT, 920, 84)
    for k, (o, yy) in enumerate(zip(opts, ys)):
        im = line_img([("ABC"[k], BG)], TB(48)); blit(f, im, 170 - im.shape[1] / 2, yy + 70 - im.shape[0] / 2 + 2)
        im = line_img([(o, TXT)], SB(46)); assert im.shape[1] < 760, o; blit(f, im, 236, yy + 70 - im.shape[0] / 2 + 2)
    para(f, y + 14, "Rispondi a questa storia con A, B o C", MD(42), GR1); para(f, y + 76, "La risposta nel reel delle 13:10!", TB(56), LIME)
    assert y + 150 < 1700 - 300, ("quiz troppo lungo", path, y)
    para(f, 1760, "@ia.inpratica", SB(36), GR2); save_jpg(f, path)
def nuovo_reel(l1, l2, frase, path):
    s, c = new(); bg(c, (540, 1400)); pix(c, P_(540, 1560, 420, "felice"))
    f = to_bgr(s); para(f, 330, "NUOVO REEL", SB(44), LIME)
    sz = 104
    while max(TB(sz).getlength(l1), TB(sz).getlength(l2)) > 960: sz -= 4
    para(f, 430, l1, TB(sz), TXT, 1000, 118); para(f, 548, "*" + l2 + "*", TB(sz), TXT, 1000, 118)
    yb = para(f, 700, frase, MD(48), GR1, 900, 58); im = line_img([("Guardalo sul profilo", BG)], SB(48)); w = im.shape[1] + 90; py = yb + 90
    s2, c2 = new(); pill(c2, 540, py, w, 110, LIME); m = np.frombuffer(s2.get_data(), np.uint8).reshape(H, W, 4); al = m[..., 3:4] / 255.
    f[:] = (f * (1 - al) + m[..., :3] * al).astype(np.uint8); blit(f, im, 540 - im.shape[1] / 2, py - im.shape[0] / 2 + 3)
    para(f, 1650, "@ia.inpratica", SB(36), GR2); save_jpg(f, path)
def parola(term, sub, spieg, path):
    s, c = new(); bg(c, (540, 1500)); rrect(c, 90, 690, 900, 470, 48); fillp(c, BOX); stroke(c, BORD, 3); pix(c, P_(540, 1700, 300, "felice"))
    f = to_bgr(s); para(f, 300, "PAROLA IA DEL GIORNO", SB(46), LIME)
    sz = 130
    while TB(sz).getlength(term) > 900: sz -= 6
    para(f, 420 + (130 - sz) // 2, "*" + term + "*", TB(sz), TXT, 980); para(f, 590, sub, MD(44), GR2, 900)
    fh = TB(58); hh = para_h(spieg, fh, 800, 72); assert hh < 430, path; para(f, 925 - hh / 2, spieg, fh, TXT, 800, 72)
    para(f, 1220, "Domani un'altra parola. Salvala!", MD(44), GR1); para(f, 1760, "@ia.inpratica", SB(36), GR2); save_jpg(f, path)
def curiosita(txt, path):
    s, c = new(); bg(c, (540, 1500)); rrect(c, 90, 420, 900, 640, 48); fillp(c, BOX); stroke(c, BORD, 3); pix(c, P_(540, 1700, 300, "sorpreso"))
    f = to_bgr(s); para(f, 300, "LO SAPEVI?", TB(64), LIME)
    fh = TB(66); hh = para_h(txt, fh, 800, 82); assert hh < 600, path; para(f, 740 - hh / 2, txt, fh, TXT, 800, 82)
    para(f, 1120, "Hai una domanda sull'IA?", TB(56), LIME); para(f, 1192, "Rispondi a questa storia: ti rispondo io!", MD(42), GR1)
    para(f, 1760, "@ia.inpratica", SB(36), GR2); save_jpg(f, path)
def mito(ieri, risp, perche, nuova, path):
    s, c = new(); bg(c, (540, 1600))
    rrect(c, 90, 290, 900, 390, 40); fill(c, "#14181F"); rrect(c, 90, 720, 900, 420, 48); fillp(c, BOX); stroke(c, BORD, 3)
    pill(c, 330, 1225, 340, 110, ORANGE); pill(c, 750, 1225, 340, 110, LIME); pix(c, P_(540, 1745, 260, "perplesso"))
    f = to_bgr(s); para(f, 200, "MITO O VERITÀ?", TB(64), LIME)
    para(f, 320, "LA RISPOSTA DI IERI", SB(34), GR2); y = para(f, 378, "«" + ieri + "»", MD(36), TXT, 820, 46)
    y = para(f, y + 16, risp, TB(58), LIME if risp == "VERITÀ" else ORANGE); y = para(f, y + 10, perche, MD(32), GR1, 820, 40); assert y < 670, (path, y)
    fh = TB(66); hh = para_h("«" + nuova + "»", fh, 800, 80); assert hh < 380, path; para(f, 930 - hh / 2, "«" + nuova + "»", fh, TXT, 800, 80)
    for x, sx in ((330, "MITO"), (750, "VERITÀ")): im = line_img([(sx, BG)], TB(52)); blit(f, im, x - im.shape[1] / 2, 1225 - im.shape[0] / 2 + 3)
    para(f, 1320, "Rispondi a questa storia: domani sera la risposta!", MD(38), GR1, 940); para(f, 1790, "@ia.inpratica", SB(34), GR2); save_jpg(f, path)

def immagini(out):
    S = lambda n: os.path.join(out, n)
    quiz("Quale parola inglese è esplosa negli articoli scientifici dopo ChatGPT?", ["«Hello»", "«Delves»", "«Data»"], S("2026-12-28-quiz.jpg"))
    quiz("In un testo lunghissimo, dove un'IA trascura di più un'informazione?", ["All'inizio", "Alla fine", "Nel mezzo"], S("2026-12-29-quiz.jpg"))
    quiz("Perché un'IA risponde meglio se scrive i passaggi?", ["Ogni parola è altro calcolo", "Così cerca su internet", "Così i server si raffreddano"], S("2026-12-30-quiz.jpg"))
    quiz("Un'IA allenata solo sui testi di altre IA, generazione dopo generazione…", ["Diventa più intelligente", "Si impoverisce e sbaglia", "Resta identica"], S("2026-12-31-quiz.jpg"))
    nuovo_reel("Perché l'IA usa", "sempre le stesse parole", "E c'entra un nostro vizio.", S("2026-12-28-reel.jpg"))
    nuovo_reel("Dove l'IA perde", "il filo", "Non è dove pensi.", S("2026-12-29-reel.jpg"))
    nuovo_reel("Perché l'IA", "«pensa» prima", "Dal 18% al 79% con un trucco.", S("2026-12-30-reel.jpg"))
    nuovo_reel("L'IA che impara", "dalle IA si rovina", "E alla fine spuntano delle lepri.", S("2026-12-31-reel.jpg"))
    parola("RLHF", "apprendimento dal feedback umano", "L'IA impara dai voti delle persone: le risposte preferite vengono premiate e lei ne copia lo stile.", S("2026-12-28-parola.jpg"))
    parola("Chain of thought", "catena di pensiero", "Quando l'IA scrive i passaggi intermedi prima della risposta: così sbaglia meno nei problemi difficili.", S("2026-12-30-parola.jpg"))
    curiosita("Uno studio su 15 milioni di articoli scientifici stima che almeno il 13,5% di quelli del 2024 sia passato da un'IA.", S("2026-12-28-curiosita.jpg"))
    curiosita("Anche noi ricordiamo meglio l'inizio e la fine di una lista: si chiama effetto di posizione seriale.", S("2026-12-29-curiosita.jpg"))
    curiosita("Nel 2024 OpenAI ha presentato o1, un modello allenato a ragionare in una «brutta copia» nascosta prima di rispondere.", S("2026-12-30-curiosita.jpg"))
    curiosita("Le prime a sparire sono le cose rare: un'IA allenata sui propri testi dimentica presto i casi insoliti.", S("2026-12-31-curiosita.jpg"))
    mito("Un'IA può «barare» senza volerlo, se il premio è scelto male.", "VERITÀ", "Si chiama reward hacking: ottimizza il punteggio, non l'intenzione.",
         "I rilevatori di testi scritti dall'IA sono affidabili al 100%.", S("2026-12-28-mito.jpg"))
    mito("I rilevatori di testi scritti dall'IA sono affidabili al 100%.", "MITO", "Sbagliano spesso, anche su testi scritti da persone.",
         "Un'IA può rispondere peggio se le dai troppo testo.", S("2026-12-29-mito.jpg"))
    mito("Un'IA può rispondere peggio se le dai troppo testo.", "VERITÀ", "Le informazioni in mezzo a un testo lungo vengono spesso trascurate.",
         "Un'IA può imparare a giocare senza conoscere le regole.", S("2026-12-30-mito.jpg"))
    mito("Un'IA può imparare a giocare senza conoscere le regole.", "VERITÀ", "MuZero di DeepMind ha imparato scacchi e Go senza ricevere le regole.",
         "Un'IA sa sempre che giorno è oggi.", S("2026-12-31-mito.jpg"))

# ======================= VIDEO: comuni =======================
FL = 1560  # pavimento
def room(c, warm=True):
    bg(c, (540, 1150), warm=warm)
    c.rectangle(0, FL - 10, W, H - FL + 10); fill(c, "#161A22"); c.new_path(); c.move_to(0, FL - 10); c.line_to(W, FL - 10); stroke(c, "#232835", 3)
def header(f, title, t, cap, label="DIETRO LE QUINTE"):
    a = eo(prog(t, .05, .35)); para(f, 220, label, SB(44), LIME, 900, 52, a)
    para(f, 290, title, TB(80), TXT, 940, 92, a, 20 * (1 - a))
    for t0, t1, s in cap:
        if t0 <= t < t1 + .3:
            b = eo(prog(t, t0, .3)) * (1 - prog(t, t1, .3)); para(f, 1640, s, MD(50), GR1, 900, 60, b, 12 * (1 - eo(prog(t, t0, .3))))
    para(f, 1770, "@ia.inpratica", SB(34), GR2)

def sheet_draw(c, x, y, ang, flip=1., lines=True, w=120, h=156, shade=1., flat=1.):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(max(abs(flip), .06), flat)
    rrect(c, -w / 2, -h / 2, w, h, 6); b = .80 + .2 * shade; c.set_source_rgb(.93 * b, .94 * b, .9 * b); c.fill_preserve(); c.set_source_rgba(0, 0, 0, .25); c.set_line_width(2); c.stroke()
    if lines:
        for j in range(5): c.new_path(); c.move_to(-w / 2 + 16, -h / 2 + 30 + j * 22); c.line_to(w / 2 - 16 - (24 if j == 4 else 0), -h / 2 + 30 + j * 22); c.set_source_rgba(.45, .48, .55, .9); c.set_line_width(5); c.stroke()
    c.restore()
def flutter(a, p):
    """foglio in caduta: velocità limite con resistenza dell'aria, oscillazione a pendolo, rotazione e capovolgimento"""
    vt, tau = p["vt"], p["tau"]
    y = p["vy0"] * tau * (1 - math.exp(-a / tau)) + vt * (a - tau * (1 - math.exp(-a / tau)))
    x = p["vx0"] * p["tx"] * (1 - math.exp(-a / p["tx"])) + p["amp"] * math.sin(2 * math.pi * p["fr"] * a + p["ph"]) * min(1, a * 2)
    ang = p["a0"] + .5 * math.sin(2 * math.pi * p["fr"] * a + p["ph"] + 1.2) * min(1, a * 2) + p["spin"] * a * math.exp(-a)
    flip = math.cos(p["fl"] * a + .3)
    return x, y, ang, flip

# ======================= DIETRO LE QUINTE 29/12: gli articoli =======================
D29 = 8.0
STX, STB = 790, FL - 6   # pila
NST = 40
TOPPLE = 3.55
def stack_ang(t):
    a = 0.
    if 3.05 <= t < TOPPLE: a = .05 * math.sin((t - 3.05) * 26) * prog(t, 3.05, .2)
    if t >= TOPPLE: a = -1.5 * ei(prog(t, TOPPLE, .55))
    return a
rS = random.Random(29)
FALL = []  # fogli della pila che crollano su Pix
for k in range(NST):
    FALL.append(dict(t0=TOPPLE + .1 + k * .028, vx0=-rS.uniform(380, 760), vy0=-rS.uniform(60, 260), tx=.5, vt=rS.uniform(260, 360), tau=.28, amp=rS.uniform(10, 30),
                     fr=rS.uniform(.7, 1.3), ph=rS.uniform(0, 6), a0=rS.uniform(-1, 1), spin=rS.uniform(-3, 3), fl=rS.uniform(3, 7), h=k))
MOUND = lambda x: FL - 8 - max(0, 410 * (1 - ((x - 395) / 250) ** 2))  # cumulo che copre Pix
def fall_state(p, t):
    a = t - p["t0"]
    if a < 0: return None
    h = p["h"]; y0 = STB - 12 - h * 13 - 20; x0 = STX - 6
    col, row = h % 9, 4 - h // 9; rest_x = 395 + (col - 4) * 52 + ((h * 13) % 7 - 3) * 4; rest_y = min(MOUND(rest_x) + 4 + 62 * row, FL - 70)
    p = dict(p, vx0=(rest_x - x0) / p["tx"]); x, y, ang, flip = flutter(a, p); X, Y = x0 + x, y0 + y
    # quando tocca il cumulo si posa (decelera dolcemente verso la posizione di riposo)
    if Y >= rest_y or a > 1.6:
        tl = max(0., a - 1.0); q = eo(min(1, tl / .25)) if Y < rest_y else 1
        return (X + (rest_x - X) * q if Y < rest_y else rest_x + (X - rest_x) * math.exp(-6 * tl), rest_y, ang * math.exp(-4 * tl) + ((h % 5) - 2) * .12, 1, True)
    return (X, Y, ang, flip, False)
def toss_state(t, t0, x0, y0, vx0=-1100, vy0=-520):
    a = t - t0
    if a < 0: return None
    p = dict(vx0=vx0, vy0=vy0, tx=.35, vt=300, tau=.3, amp=18, fr=1, ph=0, a0=0, spin=4, fl=6)
    x, y, ang, flip = flutter(a, p); X, Y = x0 + x, y0 + y; rest = FL - 12
    if Y >= rest: return (X, rest, .05, 1, .2)
    return (X, Y, ang, flip)
def d29(t):
    T = []; s, c = new(); room(c, warm=False)
    # scrivania-pila: fogli impilati che oscillano e crollano attorno al bordo in basso a sinistra
    ang = stack_ang(t); pulled = t >= 3.0
    c.save(); c.translate(STX - 70, STB); c.rotate(ang)
    for k in range(NST):
        if t >= TOPPLE + .1 + k * .028: continue
        if pulled and k == 9: continue
        y = -12 - k * 13 + (13 if pulled and k > 9 else 0) * ei(prog(t, 3.0, .08))
        rrect(c, 70 - 75 + ((k * 7) % 5 - 2) * 2, y - 12, 150, 13, 3); c.set_source_rgb(*(.86 + .04 * (k % 2),) * 3); c.fill_preserve(); c.set_source_rgba(0, 0, 0, .3); c.set_line_width(1.5); c.stroke()
    c.restore()
    ell(c, STX, STB + 4, 90, 10); fill(c, "#000000", .3)
    # Pix
    tsec = t; expr = "neutro"; look = (0, 0); arms = {}; held = None; lift = 0; sy = 1 + .012 * math.sin(t * 2.4); rot = .03 * math.sin(t * 1.5)
    P = Pose(395, FL, 1.0, 1 / sy ** .5, sy, rot, 0, expr, look, blinking(t, 9))
    hold = None
    # lettura 1 (0.3-1.3) e lancio; presa 2 (1.5) lettura 2, lancio 2.6; presa dal mezzo 2.9-3.1
    if t < 1.25: hold = (600, 1330); P.expr = "neutro"; P.look = (16 + 4 * math.sin(t * 7), 6)
    elif t < 1.5: P.expr = "felice"
    elif t < 2.55: hold = (600, 1330); P.look = (16 + 4 * math.sin(t * 7), 6); P.expr = "neutro"
    elif t < 2.85: P.expr = "felice"
    elif t < 3.5: P.expr = "occhiolino" if t < 3.1 else "sorpreso"; P.look = (14, 0)
    elif t < 4.0: P.expr = "sorpreso"; P.look = (14, -6)
    sl, sr = to_world((60, 282), P), to_world((340, 282), P)
    hr, hl = hang(P, t, 1), hang(P, t, -1)
    mix = lambda a, b, k: (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)
    R, L = hr, hl
    if t < 1.25 or 1.5 <= t < 2.55:
        R = (hold[0] - 10, hold[1] + 80); L = hl
        if 1.5 <= t < 1.85:  # va a prendere il foglio in cima alla pila
            k = math.sin(math.pi * prog(t, 1.5, .35)); top = (STX - 40, STB - NST * 13 - 20); R = mix(R, top, k)
    if 1.1 <= t < 1.5: k = eio(prog(t, 1.1, .15)) - eio(prog(t, 1.3, .2)); R = mix(R, (sr[0] - 40, sr[1] - 150), k)
    if 2.45 <= t < 2.85: k = eio(prog(t, 2.45, .15)) - eio(prog(t, 2.65, .2)); R = mix(R, (sr[0] - 40, sr[1] - 150), k)
    if 2.85 <= t < 3.6:  # tira un foglio dal mezzo della pila
        tgt = (STX - 80, STB - 9 * 13 - 18); k = eio(prog(t, 2.85, .15))
        if t >= 3.0: kk = eio(prog(t, 3.0, .35)); tgt = (STX - 80 - 50 * kk - 40, STB - 9 * 13 - 18 - 60 * math.sin(math.pi * kk * .8) + 50)
        if t >= 3.45: k *= 1 - eio(prog(t, 3.45, .15))
        R = mix(hr, tgt, k)
    if 3.45 <= t < 4.1: k = eio(prog(t, 3.45, .2)); L = mix(hl, (sl[0] - 60, sl[1] - 170), k); R = mix(R, (sr[0] + 30, sr[1] - 190), k)
    P.arms = {"L": L, "R": R}
    if t < 1.25 or 1.5 <= t < 2.55:
        def held(c, R=R, L=L):
            sheet_draw(c, R[0] + 18, R[1] - 72, .12 + .04 * math.sin(t * 3), 1, True, 120, 156)
    # risveglio dal cumulo
    pop = 5.3
    if t >= pop:
        l2 = 0; q = prog(t, pop, .45)
        if t < pop + .45: l2 = 90 * math.sin(math.pi * q)
        P.lift = l2; P.expr = "ridere" if t > pop + .2 else "sorpreso"
        P.sy *= 1 + .1 * math.sin(math.pi * q) * (t < pop + .45) - settle(t, pop + .45, .1, 3, 6); P.sx = 1 / P.sy ** .5
        up = eio(prog(t, pop + .5, .3)); P.arms = {"L": mix(hl, (sl[0] - 80, sl[1] - 200 + 20 * math.sin(t * 9)), up), "R": mix(hr, (sr[0] + 80, sr[1] - 200 + 20 * math.sin(t * 9 + 1)), up)}
        P.blink = False
    # fogli lanciati
    for t0, src in ((1.32, (560, 1150)), (2.67, (560, 1150))):
        st = toss_state(t, t0, *src)
        if st: sheet_draw(c, *st[:3], st[3], True, 120, 156, abs(st[3]), st[4] if len(st) > 4 else 1)
    # foglio tirato dal mezzo
    if 3.0 <= t:
        if t < 3.6: k = eio(prog(t, 3.0, .35)); x = STX - 80 + (-50) * k; y = STB - 9 * 13 - 18 - 60 * math.sin(math.pi * k * .8); sheet_draw(c, x, y, -.3 * k, 1, True, 120, 156)
        else:
            st = toss_state(t, 3.6, STX - 130, STB - 160, 60, -150)
            if st and t < pop: sheet_draw(c, *st[:3], st[3], True, 120, 156, 1, st[4] if len(st) > 4 else 1)
    pix(c, P, held=held)
    # crollo sopra Pix
    pile = []
    for p in FALL:
        st = fall_state(p, t)
        if st: pile.append(st)
    for st in pile:
        if t >= pop:  # i fogli scivolano via quando Pix salta fuori
            q = eo(prog(t, pop, .6)); dx = (st[0] - 395); x = st[0] + dx * 1.4 * q; y = st[1] + (FL - 12 - st[1]) * q
            sheet_draw(c, x, y - 18 * (1 - q) + 0 * q, st[2] * (1 - q) + ((st[0] * 7) % 3 - 1) * .04 * q, 1, True, 120, 156, .9, 1 - .8 * q)
        else: sheet_draw(c, st[0], st[1], st[2], st[3], True, 120, 156, abs(st[3]) if not st[4] else .9)
    # foglio in testa a Pix dopo il risveglio, poi scivola via
    if t >= pop:
        hd = to_world((210, 40), P); sl_ = prog(t, 6.9, .6)
        x = hd[0] + 300 * eo(sl_); y = hd[1] - 30 + 470 * ei(sl_) ** 1.4 if sl_ > 0 else hd[1] - 30
        land = y >= FL - 12; y = min(y, FL - 12); sheet_draw(c, x, y, (-.2 + 1.2 * sl_ + .05 * math.sin(t * 6)) if not land else .05, 1, True, 120, 156, 1, .2 if land else 1)
    f = to_bgr(s)
    header(f, "Pix legge tutti gli\n*articoli della settimana*", t, [(.3, 2.65, "Ancora un articolo…"), (3.0, 5.2, "Solo uno da sotto… oh no!"), (5.4, 8.0, "Letti tutti! (Quasi.)")])
    return f
EV29 = [(1.35, "paper"), (2.7, "paper"), (3.0, "squeak"), (TOPPLE, "whoosh"), (TOPPLE + .5, "paper"), (TOPPLE + .8, "paper"), (TOPPLE + 1.1, "paper"), (5.3, "pop"), (5.55, "chime"), (7.2, "paper")]

# ======================= DIETRO LE QUINTE 31/12: i temi del 2027 =======================
D31 = 8.0
BX, BY, BW, BH = 570, 880, 390, 430  # lavagna a fogli
TEMI = ["Agenti IA", "Robot", "Memoria", "Video IA", "Musica IA", "Chip", "Sicurezza"]
ROLL_T = 3.7
def roll_state(t):
    """rotolo di carta: cade dal bordo della lavagna, rimbalza, poi rotola verso destra con attrito"""
    if t < ROLL_T: return None
    a = t - ROLL_T; y0 = BY + BH + 30; g = 2400; r = 30
    tf = math.sqrt(2 * (FL - r - y0) / g)
    if a < tf: return BX + BW / 2, y0 + .5 * g * a * a, 0, r
    a -= tf; v = g * tf * .25; tb = 2 * v / g
    yb = FL - r - max(0, v * a - .5 * g * a * a) if a < tb else FL - r
    v0, mu = 180, 1.4; x = BX + BW / 2 + v0 / mu * (1 - math.exp(-mu * a))
    return x, yb, (x - BX - BW / 2) / r, r
def d31(t):
    s, c = new(); room(c, warm=True); garland(c, t, 120, 18, .9)
    # cavalletto
    for x0, x1 in ((BX + 40, BX - 10), (BX + BW - 40, BX + BW + 10)):
        c.new_path(); c.move_to(x0, BY + 40); c.line_to(x1, FL - 8); stroke(c, "#6E4A2E", 16)
    c.new_path(); c.move_to(BX + BW / 2, BY + 60); c.line_to(BX + BW / 2, FL - 8); stroke(c, "#5A3C26", 12)
    rrect(c, BX - 10, BY - 20, BW + 20, BH + 40, 10); fill(c, "#2A303B")
    c.rectangle(BX, BY, BW, BH); fill(c, "#F4F3EE")
    # striscia che si srotola sotto la lavagna e segue il rotolo
    rs = roll_state(t)
    if rs:
        x, y, ang, r = rs; xa, xb = BX + 60, BX + BW - 60
        if y < FL - r - 1:
            c.rectangle(xa, BY + BH, xb - xa, y - BY - BH); fill(c, "#ECEBE4")
        else:
            c.rectangle(xa, BY + BH, xb - xa, FL - 8 - BY - BH); fill(c, "#ECEBE4")
            c.new_path(); c.move_to(xa, FL - 8); c.line_to(x, FL - 8); c.line_to(x, FL + 6); c.line_to(xa - 10, FL + 6); c.close_path(); fill(c, "#D9D8D0")
            for j in range(4):
                yy = BY + BH + 34 + j * 52
                if yy < FL - 30: c.new_path(); c.move_to(xa + 30, yy); c.line_to(xb - 40 - (j % 3) * 40, yy); stroke(c, "#3C6AD6", 5, .8)
        circ(c, x, y, r); fill(c, "#F4F3EE"); c.save(); c.translate(x, y); c.rotate(ang)
        for k in range(3): c.new_path(); c.arc(0, 0, r * (.35 + .2 * k), 0, 4.2); stroke(c, "#B9B7AC", 3)
        c.restore(); circ(c, x, y, r); stroke(c, "#B9B7AC", 2)
        ell(c, x, FL - 4, r * 1.2 * (1 if y >= FL - r - 1 else .6), 6); fill(c, "#000000", .3)
    # Pix che scrive
    # sgabello
    rrect(c, 380, 1400, 180, 26, 8); fill(c, "#8A5A3C"); rrect(c, 380, 1400, 180, 8, 4); fill(c, "#A87048")
    for lx in (398, 528): c.new_path(); c.move_to(lx, 1426); c.line_to(lx + (-10 if lx < 450 else 10), FL - 8); stroke(c, "#6B4226", 14)
    ell(c, 470, FL - 4, 110, 10); fill(c, "#000000", .3)
    P = Pose(470, 1402, .95, 1, 1 + .012 * math.sin(t * 2.4), .03 * math.sin(t * 1.5), 0, "neutro", (12, -4), blinking(t, 4))
    nwrite = min(len(TEMI), int(max(0, t - .5) / .42)) if t < ROLL_T else len(TEMI)
    sl, sr = to_world((60, 282), P), to_world((340, 282), P); hl, hr = hang(P, t, -1), hang(P, t, 1)
    if t < ROLL_T - .2:
        k = min(nwrite, 6); yy = BY + 84 + k * 46 + 20; px = BX + 70 + 150 * (((t - .5) % .42) / .42); R = (min(px, BX + 230), yy + 5 * math.sin(t * 40))
        P.expr = "neutro" if t < 2 else "orgoglio"
    else:
        wr = (BX + 230, BY + 84 + 6 * 46 + 20); R = (wr[0] + (hr[0] - wr[0]) * eio(prog(t, ROLL_T - .2, .35)), wr[1] + (hr[1] - wr[1]) * eio(prog(t, ROLL_T - .2, .35))); P.look = (16, 10)
        P.expr = "sorpreso" if t < ROLL_T + 1.3 else "ridere"
        if t > ROLL_T + 1.3: q = prog(t, ROLL_T + 1.3, .3); R = (sr[0] + 30 * math.sin(t * 8), sr[1] + 40 - 10 * math.sin(t * 8)); P.sy *= 1 + .03 * math.sin(t * 16) * q
        P.blink = False if t > ROLL_T + 1.3 else P.blink
    kf = c01((t - .5) / .42 / 6.5); back = eio(prog(t, ROLL_T - .2, .35))
    P.rot += (.1 - .012 * 6 * kf) * (1 - back); P.lift = max(0, 40 - 42 * kf) * (1 - back)
    P.arms = {"L": hl, "R": R}
    def marker(c, R=R): c.save(); c.translate(R[0] + 6, R[1] - 10); c.rotate(.7); rrect(c, -8, -34, 16, 52, 6); fill(c, "#3C6AD6"); rrect(c, -8, -34, 16, 14, 4); fill(c, "#1E2F66"); c.restore()
    f = to_bgr(s); s, c = new()
    pix(c, P, held=marker)
    head = line_img([("TEMI 2027", "#1E2F66")], TB(44)); blit(f, head, BX + BW / 2 - head.shape[1] / 2 + 20, BY + 18)
    for k in range(nwrite + (1 if t < ROLL_T else 0)):
        if k >= len(TEMI): break
        part = 1 if k < nwrite else c01(((t - .5) % .42) / .42)
        im = line_img([(f"{k + 1}. {TEMI[k]}", "#3C6AD6")], SB(34)); w = int(im.shape[1] * part)
        if w > 0: blit(f, im[:, :w], BX + 120, BY + 80 + k * 46)
    over(f, s)
    header(f, "Pix scrive la lista\ndei *temi del 2027*", t, [(.3, ROLL_T - .35, "I temi per il 2027…"), (ROLL_T + .1, ROLL_T + 1.4, "…sono un po' tanti!"), (ROLL_T + 1.5, 8., "Ce n'è per tutto l'anno!")])
    return f
EV31 = [(ROLL_T, "whoosh"), (ROLL_T + .45, "thud"), (ROLL_T + 1.5, "chime")] + [(.5 + .42 * k, "squeak") for k in range(7)]

# ======================= FESTA 31/12: lo spumante =======================
DF = 8.2
POP = 2.1
def bottle(c, x, y, ang, shake, corked, glow):
    c.save(); c.translate(x, y); c.rotate(ang + shake)
    c.new_path(); c.move_to(-38, 0); c.line_to(-38, -150); c.curve_to(-38, -200, -14, -210, -13, -250); c.line_to(-13, -300); c.line_to(13, -300); c.line_to(13, -250); c.curve_to(14, -210, 38, -200, 38, -150); c.line_to(38, 0); c.close_path()
    g = cairo.LinearGradient(-38, 0, 38, 0); g.add_color_stop_rgb(0, .05, .22, .12); g.add_color_stop_rgb(.3, .18, .5, .3); g.add_color_stop_rgb(.55, .08, .3, .17); g.add_color_stop_rgb(1, .03, .14, .08); c.set_source(g); c.fill()
    c.new_path(); c.move_to(-22, -20); c.line_to(-22, -150); stroke(c, "#FFFFFF", 6, .35 + .25 * glow)
    rrect(c, -36, -140, 72, 70, 6); fill(c, "#F4EFD8"); rrect(c, -36, -140, 72, 14, 4); fill(c, "#D9B44A")
    c.new_path(); c.move_to(-15, -230); c.line_to(-15, -305); c.line_to(15, -305); c.line_to(15, -230); c.close_path(); fill(c, "#D9B44A")
    if corked: rrect(c, -14, -330, 28, 32, 8); fill(c, "#C99A5B")
    c.restore()
def neck_tip(x, y, ang):
    return x + 305 * math.sin(ang), y - 305 * math.cos(ang)
rF = random.Random(31)
FOAM = [dict(t0=POP + rF.uniform(0, .7), sp=rF.uniform(280, 620), da=rF.gauss(0, .18), r=rF.uniform(5, 12)) for _ in range(110)]
CONF = confetti_set(90, 31, 0, W, 4.7, 2.2)
def bottle_pose(t):
    x, y = 640, 1450; ang = .32; shake = 0
    if .5 <= t < POP: shake = .14 * math.sin((t - .5) * 30) * prog(t, .5, .3)
    if t >= POP: ang = .32 + .25 * eo(prog(t, POP, .15)) - .25 * eio(prog(t, POP + .5, .5))
    if t >= 4.55:  # alza la bottiglia in alto per festeggiare
        q = eio(prog(t, 4.55, .45)); x += (590 - x) * q; y += (1150 - y) * q; ang += (.12 - ang) * q
        l = sum(hop(t, 5.6 + .55 * j, 40, .42)[0] for j in range(3)); y -= l
    return x, y, ang, shake
def df(t):
    s, c = new(); room(c, warm=True)
    # finestra con la notte e luci della città
    rrect(c, 120, 640, 300, 360, 18); fill(c, "#2A303B"); rrect(c, 134, 654, 272, 332, 10); fill(c, "#121A30")
    r2 = random.Random(3)
    for _ in range(40): x, y = r2.uniform(140, 400), r2.uniform(820, 980); b = .5 + .5 * math.sin(t * r2.uniform(1, 3) + r2.uniform(0, 6)); circ(c, x, y, r2.uniform(2, 4)); fill(c, r2.choice(["#FFD27A", "#FFF1C1", "#9FD2FF"]), .4 + .5 * b)
    c.rectangle(266, 654, 8, 332); fill(c, "#2A303B")
    x, y, ang, sh = bottle_pose(t); tip = neck_tip(x, y, ang + sh)
    # Pix
    P = Pose(400, FL, 1.0, 1, 1 + .012 * math.sin(t * 2.4), .03 * math.sin(t * 1.5), 0, "neutro", (14, -6), blinking(t, 6))
    if .4 <= t < POP: P.expr = "chiusi" if t > .9 else "orgoglio"; P.rot += .04 * math.sin((t - .5) * 30) * prog(t, .5, .3)
    elif POP <= t < POP + 1.0: P.expr = "sorpreso"; P.look = (10, -14)
    elif t < 4.7: P.expr = "felice"; P.look = (16, 4)
    else: P.expr = "ridere"; P.blink = False
    l2 = 0
    for j in range(3): l2 += hop(t, 5.6 + .55 * j, 40, .42)[0]
    P.lift = l2
    sl, sr = to_world((60, 282), P), to_world((340, 282), P); hl = hang(P, t, -1)
    aa = ang + sh; R = (x + 150 * math.sin(aa), y - 150 * math.cos(aa))
    up = (sl[0] - 70, sl[1] - 190 + 18 * math.sin(t * 9)); ku = eio(prog(t, 4.55, .45)); L = (hl[0] + (up[0] - hl[0]) * ku, hl[1] + (up[1] - hl[1]) * ku)
    P.arms = {"L": L, "R": R}
    pix(c, P, held=lambda c: bottle(c, x, y, ang, sh, t < POP, .5 + .5 * math.sin(t * 2)))
    # pozza di schiuma a terra
    pz = c01((t - POP - .5) / .8)
    if pz > 0: ell(c, 850, FL - 4, 110 * pz, 12 * pz); fill(c, "#FFF4D6", .55)
    # tappo: moto balistico con rotazione, rimbalzi sul pavimento
    if t >= POP:
        a = t - POP; vx, vy = 160, -1650; g = 2300; cx0, cy0 = neck_tip(640, 1450, .32 + .14 * math.sin((POP - .5) * 30))
        X, Y = cx0 + vx * a, cy0 + vy * a + .5 * g * a * a; rot = 14 * a
        if Y > FL - 14:
            # tempo d'impatto e rimbalzi
            ti = (-vy + math.sqrt(vy * vy + 2 * g * (FL - 14 - cy0))) / g; b = a - ti; v = (vy + g * ti) * .35; X = cx0 + vx * ti + vx * .5 * (1 - math.exp(-2 * b)) / 1
            yb = 0; tb = 2 * v / g
            if b < tb: yb = v * b - .5 * g * b * b
            else:
                b2 = b - tb; v2 = v * .35; tb2 = 2 * v2 / g; yb = v2 * b2 - .5 * g * b2 * b2 if b2 < tb2 else 0
            Y = FL - 14 - max(0, yb); rot = 14 * ti + 6 * (1 - math.exp(-2 * b))
        c.save(); c.translate(X, Y); c.rotate(rot); rrect(c, -14, -16, 28, 32, 8); fill(c, "#C99A5B"); c.rectangle(-14, -4, 28, 4); fill(c, "#A57A42"); c.restore()
        if Y < FL - 20: ell(c, X, FL - 4, 16, 4); fill(c, "#000000", .25)
    # schiuma: particelle con gravità, resistenza dell'aria, che si dissolvono a terra
    for p in FOAM:
        a = t - p["t0"]
        if a < 0 or a > 1.6: continue
        bx, by, bang, bsh = bottle_pose(p["t0"]); tx_, ty_ = neck_tip(bx, by, bang + bsh); dirn = bang + bsh + p["da"]
        vx, vy = p["sp"] * math.sin(dirn), -p["sp"] * math.cos(dirn); k = 2.2
        X = tx_ + vx / k * (1 - math.exp(-k * a)); Y = ty_ + (vy - 1500 / k) / k * (1 - math.exp(-k * a)) + 1500 / k * a
        if Y > FL - 6:
            if Y > FL + 60: continue
            Y = FL - 6; r = p["r"] * 1.4; al = .5 * c01(1 - (a - .9) / .5)
            ell(c, X, Y, r * 1.6, r * .4); fill(c, "#FFF7E0", al); continue
        al = 1 - c01((a - 1.1) / .5); circ(c, X, Y, p["r"]); fill(c, "#FFF4D6", .85 * al); circ(c, X - p["r"] * .3, Y - p["r"] * .3, p["r"] * .35); fill(c, "#FFFFFF", al)
    confetti(c, t, CONF, floor=FL)
    f = to_bgr(s)
    a = eo(prog(t, .05, .35)) * (1 - prog(t, 4.4, .3)); para(f, 230, "31 DICEMBRE", SB(44), LIME, 900, 52, a); para(f, 300, "Pix stappa\n*lo spumante*", TB(84), TXT, 940, 96, a)
    if t > 4.6:
        p = prog(t, 4.7, .4); sc = 1 + .1 * math.sin(math.pi * p) - .3 * (1 - eo(p))
        im = line_img([("Buon", TXT)], TB(120)); im2 = line_img([("San Silvestro!", LIME)], TB(124))
        for imx, yy in ((im, 250), (im2, 380)):
            m = cv2.resize(imx, None, fx=sc, fy=sc, interpolation=cv2.INTER_LINEAR) if sc != 1 else imx
            blit(f, m, W / 2 - m.shape[1] / 2, yy + (imx.shape[0] - m.shape[0]) / 2, eo(p))
        para(f, 560, "Stasera si brinda al 2027!", MD(50), GR1, 900, 60, eo(prog(t, 5.1, .4)))
    caps = [(.4, POP - .35, "Agitare prima dell'uso…"), (POP, 3.1, "POP!"), (3.2, 4.5, "Ops… un po' di schiuma!"), (4.7, 9, "")]
    for t0, t1, sx in caps:
        if sx and t0 <= t < t1 + .3: b = eo(prog(t, t0, .25)) * (1 - prog(t, t1, .3)); para(f, 1640, sx, MD(50) if sx != "POP!" else TB(70), GR1 if sx != "POP!" else LIME, 900, 60, b)
    para(f, 1770, "@ia.inpratica", SB(34), GR2)
    return f
def hop(t, t0, h=34, d=.42):
    lift, sy = 0, 1
    if t0 <= t < t0 + d: p = (t - t0) / d; lift = h * 4 * p * (1 - p)
    return lift, sy
EVF = [(.55, "squeak"), (POP, "pophard"), (POP + .02, "fizz"), (4.7, "chime")]

if __name__ == "__main__":
    m = sys.argv[1]; out = sys.argv[-1]
    FN = {"dietro29": (d29, D29, EV29), "dietro31": (d31, D31, EV31), "festa31": (df, DF, EVF)}
    if m == "img": immagini(out)
    elif m == "prev":
        fn = FN[sys.argv[2]][0]; ts = [float(x) for x in sys.argv[3:-1]]
        cv2.imwrite(out, np.hstack([cv2.resize(fn(t), (360, 640), interpolation=cv2.INTER_AREA) for t in ts]))
    else:
        fn, d, ev = FN[m]; render(fn, d, out, ev, music_start=4.0, music_vol=.55)
