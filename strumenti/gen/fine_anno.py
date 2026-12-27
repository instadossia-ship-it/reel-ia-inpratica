"""Reel 2D del 28-31/12/2026 (ultimi in 2D). uso: fine_anno.py reel 28|29|30|31 OUT.mp4 | fine_anno.py prev 28 t1 t2 ..."""
import sys, math, random
sys.path.insert(0, __import__("os").path.dirname(__file__))
from base2d import *

HOOK, OUT_D = 3.6, 3.2
SMALL, BIG, FEET = .71, 1.05, 1470

def scene_len(sc):
    n = len((sc["title"] + " " + sc.get("sub", "")).replace("*", "").split())
    return max(5.0, min(5.9, n / 3.3 + 1.3))

# ======================= diagrammi =======================
def bubble(c, x, y, w, h, a, tail=1):
    c.save(); c.translate(x, y); c.scale(a, a)
    rrect(c, -w / 2, -h / 2, w, h, 34); fillp(c, BOX); stroke(c, BORD, 3)
    c.new_path(); c.move_to(tail * w * .18, h / 2 - 2); c.line_to(tail * w * .30, h / 2 + 30); c.line_to(tail * w * .05, h / 2 - 2); c.close_path(); fillp(c, BOX); c.restore()
def d_bubbles(c, tl, top, T):
    data = [("È *praticamente* fatto", 330, top + 60, 1), ("*Praticamente* ho finito", 750, top + 175, -1), ("Era *praticamente* ovvio", 360, top + 290, 1)]
    for k, (s, x, y, tail) in enumerate(data):
        p = prog(tl, .35 + .8 * k, .45)
        if p <= 0: continue
        a = eback(p); bubble(c, x, y, 470, 92, a, tail); T.append((x, y - 26, s, MD(38), TXT, min(1, p * 2)))
def d_bars28(c, tl, top, T):
    base = top + 330; x0, n, bw, gap = 120, 15, 40, 16
    c.new_path(); c.move_to(100, base); c.line_to(980, base); stroke(c, BORD, 3)
    r = random.Random(3)
    for k in range(n):
        p = prog(tl, .3 + .06 * k, .4)
        if p <= 0: continue
        if k < n - 1: h = (9 + r.uniform(0, 4) + (k > 12) * 4) * eo(p); col = "#59606E"
        else:
            p = prog(tl, 1.4, .9); h = 280 * eback(p, 1.2) if p > 0 else 0; col = LIME
        x = x0 + k * (bw + gap) + (26 if k == n - 1 else 0)
        rrect(c, x, base - h, bw + (14 if k == n - 1 else 0), h + 1, 6); fill(c, col)
    T.append((150, base + 14, "2010", SB(30), GR2, prog(tl, .4, .3))); T.append((x0 + 14 * (bw + gap) + 53, base + 14, "2024", SB(30), LIME, prog(tl, 1.4, .3)))
    p = prog(tl, 2.2, .35)
    if p > 0: T.append((x0 + 14 * (bw + gap) - 110, base - 300, "×28", TB(84), LIME, eo(p)))
    T.append((440, base - 120, "«delves» ogni anno", MD(32), GR2, prog(tl, 2.6, .4)))
def flow(c, tl, top, T, items, t0=.3, step=.9, w=270, hgt=200):
    xs = [W / 2 + (i - (len(items) - 1) / 2) * (w + 45) for i in range(len(items))]; y = top + 40
    for i, (s, col) in enumerate(items):
        p = prog(tl, t0 + step * i, .45)
        if p <= 0: continue
        a = eback(p); c.save(); c.translate(xs[i], y + hgt / 2); c.scale(a, a); box(c, -w / 2, -hgt / 2, w, hgt, 30, BOX, col); c.restore()
        T.append((xs[i], y + hgt / 2 - para_h(s, MD(32), w - 40, 40) / 2, s, MD(32), TXT, min(1, p * 2), w - 40))
        if i > 0:
            q = eio(prog(tl, t0 + step * i - .3, .3)); xa, xb = xs[i - 1] + w / 2 + 6, xs[i] - w / 2 - 6
            if q > 0:
                c.new_path(); c.move_to(xa, y + hgt / 2); c.line_to(xa + (xb - xa) * q, y + hgt / 2); stroke(c, LIME, 6)
                if q > .95: c.new_path(); c.move_to(xb - 14, y + hgt / 2 - 12); c.line_to(xb, y + hgt / 2); c.line_to(xb - 14, y + hgt / 2 + 12); stroke(c, LIME, 6)
def d_flow28(c, tl, top, T): flow(c, tl, top, T, [("Legge miliardi di testi", BORD), ("Le persone votano le risposte", BLUE), ("Vince lo stile «curato»", LIME)])
def chip_fall(tl, t0, y_end, h0=520, g=2600, e=.32):
    """caduta con gravità e rimbalzi smorzati: restituisce offset verticale (0 = a terra)"""
    a = tl - t0
    if a < 0: return None
    tf = math.sqrt(2 * h0 / g)
    if a < tf: return -(h0 - .5 * g * a * a)
    a -= tf; v = g * tf * e
    for _ in range(4):
        tb = 2 * v / g
        if a < tb: return -(v * a - .5 * g * a * a)
        a -= tb; v *= e
    return 0.
def d_drop28(c, tl, top, T):
    floor = top + 300; c.new_path(); c.move_to(130, floor); c.line_to(950, floor); stroke(c, BORD, 3)
    words = [("delves", 230, 0), ("showcasing", 520, 1), ("underscores", 830, 2), ("intricate", 300, 3), ("notably", 560, 4), ("comprehensive", 820, 5)]
    for w, x, k in words:
        lvl = 0 if k < 3 else 1; yb = floor - 4 - lvl * 74
        o = chip_fall(tl, .3 + .32 * k, yb, h0=yb - 34 - top - 40)
        if o is None: continue
        f = SB(32); tw = f.getlength(w) + 50; rot = settle(tl, .3 + .32 * k + .4, .12, 2, 4) * (1 if k % 2 else -1)
        c.save(); c.translate(x, yb - 34 + o); c.rotate(rot); rrect(c, -tw / 2, -34, tw, 68, 34); fillp(c, BOX); stroke(c, LIME if k == 0 else BORD, 3); c.restore()
        T.append((x, yb - 34 + o - 22, w, f, LIME if k == 0 else TXT, 1.))
# ---- 29 ----
def d_list29(c, tl, top, T):
    items = ["Pane", "Latte", "Uova", "Riso", "Mele", "Sale", "Olio", "Tè", "Miele"]
    for k, s in enumerate(items):
        p = prog(tl, .3 + .22 * k, .35)
        if p <= 0: continue
        col, rr = k % 3, k // 3; x = 240 + col * 300; y = top + 40 + rr * 105
        q = prog(tl, 2.6, .6); edge = k in (0, 8)
        fcol = BOX; bcol = LIME if edge and q > 0 else BORD; ta = 1 - (.7 * q if not edge else 0)
        a = eback(p); c.save(); c.translate(x, y + 40); c.scale(a, a); rrect(c, -125, -40, 250, 80, 40); fillp(c, fcol, 1); stroke(c, bcol, 3 + 2 * edge * q); c.restore()
        T.append((x, y + 18, s, SB(38), LIME if edge and q > .5 else TXT, min(1, p * 2) * ta))
def d_curve29(c, tl, top, T):
    x0, x1, y0, y1 = 160, 940, top + 40, top + 280
    c.new_path(); c.move_to(x0, y0 - 10); c.line_to(x0, y1); c.line_to(x1, y1); stroke(c, BORD, 3)
    f = lambda u: y0 + 20 + (y1 - y0 - 70) * (1 - (2 * u - 1) ** 2) * .95
    q = eio(prog(tl, .4, 1.6)); c.new_path(); N = 60
    for i in range(int(N * q) + 1):
        u = i / N; c.line_to(x0 + 30 + u * (x1 - x0 - 60), f(u))
    stroke(c, LIME, 8)
    if q > 0: u = q; circ(c, x0 + 30 + u * (x1 - x0 - 60), f(u), 13); fill(c, TXT)
    p = prog(tl, 2.2, .4)
    for u, s in ((0, "inizio"), (.5, "metà"), (1, "fine")): T.append((x0 + 30 + u * (x1 - x0 - 60), y1 + 12, s, SB(32), ORANGE if u == .5 else GR1, prog(tl, .3, .3) * (1 - c01(p * 4) if u == .5 else 1)))
    if p > 0: circ(c, x0 + 30 + .5 * (x1 - x0 - 60), f(.5), 22 * eback(p)); stroke(c, ORANGE, 5); T.append((W / 2, y1 + 12, "metà: qui la perde", SB(32), ORANGE, eo(p)))
def hbar(c, T, y, frac, col, label, val, p, x0=150, wmax=780):
    rrect(c, x0, y, wmax, 64, 20); fill(c, BOX)
    if p > 0: rrect(c, x0, y, max(40, wmax * frac * eback(p, 1.1)), 64, 20); fill(c, col)
    T.append((W / 2, y - 50, label, MD(34), GR1, min(1, p * 3)));
    if val: T.append((x0 + wmax * frac - 70, y + 10, val, TB(38), BG, prog(p, .6, .4) if p < 1 else 1))
def d_bars29(c, tl, top, T):
    hbar(c, T, top + 80, .56, BLUE, "Senza nessun documento", "56%", prog(tl, .4, .8))
    hbar(c, T, top + 240, .525, ORANGE, "Con il dato in mezzo a 20-30 documenti", "", prog(tl, 1.6, .8))
    p = prog(tl, 2.6, .4)
    if p > 0: T.append((150 + 780 * .525 + 120, top + 248, "meno!", TB(42), ORANGE, eo(p)))
def page(c, x, y, w, h, hl_y, hl_a):
    rrect(c, x, y, w, h, 18); fillp(c, BOX); stroke(c, BORD, 3)
    for k in range(9):
        yy = y + 34 + k * (h - 60) / 8; c.new_path(); c.move_to(x + 30, yy); c.line_to(x + w - 30 - (60 if k % 3 == 2 else 0), yy); stroke(c, "#3A4150", 8)
    if hl_a > 0: rrect(c, x + 18, hl_y, w - 36, 44, 10); fill(c, LIME, hl_a)
def d_doc29(c, tl, top, T):
    q = eio(prog(tl, 1.0, .9)); a = prog(tl, .3, .3)
    page(c, 190, top + 20, 300, 320, top + 160 + (top + 40 - top - 160) * q, a)
    q2 = eio(prog(tl, 2.0, .9)); page(c, 590, top + 20, 300, 320, top + 160 + (top + 280 - top - 160) * q2, prog(tl, 1.6, .3))
    T.append((340, top + 350, "all'inizio", SB(32), LIME, prog(tl, 1.6, .3))); T.append((740, top + 350, "o alla fine", SB(32), LIME, prog(tl, 2.6, .3)))
# ---- 30 ----
def d_mult30(c, tl, top, T):
    p = prog(tl, .3, .4); box(c, 110, top + 20, 380, 330, 34, BOX, BORD, p)
    T.append((300, top + 50, "A mente", SB(34), GR1, p)); T.append((300, top + 140, "47 × 38", TB(56), TXT, p))
    qa = prog(tl, .9, .3)
    if qa > 0: T.append((300, top + 230, "= ???", TB(56), ORANGE, qa))
    p2 = prog(tl, 1.4, .4); box(c, 590, top + 20, 380, 330, 34, BOX, LIME, p2)
    T.append((780, top + 50, "Su un foglio", SB(34), GR1, p2))
    rows = [("47", TXT), ("× 38", TXT), ("376", GR1), ("1410", GR1), ("1786", LIME)]
    for k, (s, col) in enumerate(rows):
        q = prog(tl, 1.7 + .38 * k, .3)
        if q <= 0: continue
        y = top + 92 + k * 46 + (12 if k >= 2 else 0) + (12 if k >= 4 else 0)
        im = line_img([(s, col)], TB(40)); T.append(("R", 860, y, s, TB(40), col, q))
        if k in (1, 3): c.new_path(); c.move_to(700, y + 54); c.line_to(870, y + 54); stroke(c, GR2, 3, q)
def gear(c, x, y, r, ang, col, a=1):
    c.save(); c.translate(x, y); c.rotate(ang); c.new_path()
    for i in range(16):
        aa = i / 16 * 2 * math.pi; rr = r if i % 2 == 0 else r * .78
        c.line_to(rr * math.cos(aa - .14), rr * math.sin(aa - .14)); c.line_to(rr * math.cos(aa + .14), rr * math.sin(aa + .14))
    c.close_path(); fill(c, col, a); circ(c, 0, 0, r * .32); fill(c, BG, a); c.restore()
def d_gears30(c, tl, top, T):
    words = ["Allora", "47×8", "fa 376", "poi…", "1786"]
    for k, w in enumerate(words):
        t0 = .3 + .5 * k; p = prog(tl, t0, .35)
        if p <= 0: continue
        x = 160 + k * 190; a = eback(p)
        f = SB(32); tw = f.getlength(w) + 40; c.save(); c.translate(x, top + 70); c.scale(a, a); rrect(c, -tw / 2, -34, tw, 68, 34); fillp(c, BOX); stroke(c, LIME if k == 4 else BORD, 3); c.restore()
        T.append((x, top + 48, w, f, LIME if k == 4 else TXT, min(1, 2 * p)))
        spin = 2.4 * max(0, tl - t0) ; gear(c, x, top + 200, 44 * a, spin * (1 if k % 2 else -1), LIME if k == 4 else "#59606E")
    T.append((W / 2, top + 290, "ogni parola = un giro di calcolo in più", MD(34), GR1, prog(tl, 2.7, .4)))
def vbar(c, T, x, base, hmax, frac, col, val, lab, p):
    h = hmax * frac * (eback(p, 1.1) if p > 0 else 0)
    if p > 0: rrect(c, x - 70, base - h, 140, h, 16); fill(c, col)
    T.append((x, base - h - 66, val, TB(52), col, prog(p, .5, .4) if p < 1 else 1)); T.append((x, base + 14, lab, MD(30), GR1, min(1, 3 * p), 340))
def d_bars30(c, tl, top, T):
    base = top + 300; c.new_path(); c.move_to(150, base); c.line_to(930, base); stroke(c, BORD, 3)
    vbar(c, T, 340, base, 250, .177, "#7A8291", "18%", "Risposta diretta", prog(tl, .4, .7))
    vbar(c, T, 740, base, 250, .787, LIME, "79%", "«Pensiamo passo passo»", prog(tl, 1.4, .9))
def d_scratch30(c, tl, top, T):
    p = prog(tl, .3, .4); box(c, 170, top + 10, 740, 200, 30, BOX, BORD, p)
    T.append((W / 2, top + 26, "brutta copia", SB(30), GR2, p))
    for k in range(3):
        q = prog(tl, .6 + .5 * k, .5)
        if q <= 0: continue
        y = top + 92 + k * 38; x0 = 220; L = (560 - 90 * (k == 2)) * q; c.new_path(); c.move_to(x0, y)
        for i in range(int(L / 6)): xx = x0 + i * 6; c.line_to(xx, y + 7 * math.sin(xx * .18 + k) * math.sin(xx * .043))
        stroke(c, "#7A8291", 4)
    d = prog(tl, 2.2, .4)
    if d > 0:
        c.new_path(); c.move_to(W / 2, top + 220); c.line_to(W / 2, top + 220 + 40 * eo(d)); stroke(c, LIME, 6)
        c.new_path(); c.move_to(W / 2 - 12, top + 250); c.line_to(W / 2, top + 264); c.line_to(W / 2 + 12, top + 250); stroke(c, LIME, 6, eo(d))
    q = prog(tl, 2.6, .4)
    if q > 0: a = eback(q); c.save(); c.translate(W / 2, top + 320); c.scale(a, a); pill(c, 0, 0, 380, 76, LIME); c.restore(); T.append((W / 2, top + 298, "Risposta", SB(38), BG, min(1, 2 * q)))
# ---- 31 ----
def sheet(c, x, y, k, a):
    r = random.Random(k * 11); rrect(c, x - 90, y, 180, 230, 12); fill(c, "#ECEDE6", a * (1 - .12 * k))
    jit = 2 + 7 * k; c.new_path()
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5; q = 46 if i % 2 == 0 else 20
        c.line_to(x + q * math.cos(ang) + r.uniform(-jit, jit), y + 80 + q * math.sin(ang) + r.uniform(-jit, jit))
    c.close_path(); dark = [.12 + .16 * k] * 3; c.set_source_rgba(*dark, a); c.fill()
    for j in range(3):
        c.new_path(); c.move_to(x - 60, y + 150 + j * 22); c.line_to(x + 60 - (30 if j == 2 else 0) + r.uniform(-jit, jit), y + 150 + j * 22 + r.uniform(-jit / 2, jit / 2)); c.set_source_rgba(*[.25 + .15 * k] * 3, a); c.set_line_width(6); c.stroke()
    for _ in range(12 * k * k): circ(c, x + r.uniform(-85, 85), y + r.uniform(5, 225), r.uniform(1, 3)); c.set_source_rgba(.3, .3, .3, .5 * a); c.fill()
def d_copies31(c, tl, top, T):
    for k in range(4):
        p = prog(tl, .3 + .7 * k, .45)
        if p <= 0: continue
        x = 195 + k * 230; y = top + 30 + 40 * (1 - eo(p)); sheet(c, x, y, k, eo(p))
        T.append((x, top + 280, ["originale", "1ª copia", "2ª copia", "3ª copia"][k], SB(30), GR1 if k < 3 else ORANGE, eo(p)))
def d_chain31(c, tl, top, T):
    for k in range(9):
        p = prog(tl, .3 + .28 * k, .3)
        if p <= 0: continue
        x = 136 + k * 101; a = eback(p); col = BLUE if k == 0 else (LIME if k < 5 else ORANGE)
        c.save(); c.translate(x, top + 110); c.scale(a, a); rrect(c, -42, -42, 84, 84, 20); fillp(c, BOX); stroke(c, col, 4); c.restore()
        T.append((x, top + 90, f"G{k + 1}", SB(30), col, min(1, 2 * p)))
        if k > 0:
            c.new_path(); c.move_to(x - 59, top + 110); c.line_to(x - 46, top + 110); stroke(c, GR2, 4, p)
    T.append((136, top + 175, "testi umani", MD(28), BLUE, prog(tl, .6, .3), 200))
    T.append((W / 2 + 60, top + 175, "poi ognuna impara dai testi della precedente", MD(30), GR1, prog(tl, 1.6, .4), 700))
def d_dist31(c, tl, top, T):
    p1 = prog(tl, .3, .4); p2 = prog(tl, 2.4, .4)
    box(c, 110, top, 400, 96, 26, BOX, BLUE, p1); T.append((310, top + 12, "G1: campanili\ninglesi", MD(30), TXT, p1, 360))
    box(c, 570, top, 400, 96, 26, BOX, ORANGE, p2); T.append((770, top + 12, "G9: lepri dalla\ncoda nera", MD(30), TXT, p2, 360))
    base = top + 320; c.new_path(); c.move_to(150, base); c.line_to(930, base); stroke(c, BORD, 3)
    q = eio(prog(tl, .8, 2.2)); sig = 170 - 120 * q; amp = 120 + 90 * q * .6
    col = tuple(a + (b - a) * q for a, b in zip(rgb(BLUE), rgb(ORANGE)))
    c.new_path(); c.move_to(150, base)
    for i in range(0, 781, 6): x = 150 + i; u = (x - W / 2) / sig; c.line_to(x, base - amp * math.exp(-.5 * u * u) * (1 + .0 * q))
    c.line_to(930, base); c.close_path(); c.set_source_rgba(*col, .35); c.fill_preserve(); c.set_source_rgba(*col, 1); c.set_line_width(6); c.stroke()
    a = (1 - q) * prog(tl, .6, .3)
    T.append((230, base - 60, "idee rare", SB(28), GR1, a)); T.append((850, base - 60, "idee rare", SB(28), GR1, a))
def d_web31(c, tl, top, T):
    for k in range(18):
        col, rr = k % 6, k // 6; x = 205 + col * 134; y = top + 10 + rr * 92; p = prog(tl, .2 + .05 * k, .3)
        if p <= 0: continue
        human = k in (3, 13); turn = prog(tl, 1.0 + .07 * ((k * 7) % 18), .35) if not human else 0
        rrect(c, x - 36, y, 72, 80, 10); fill(c, "#ECEDE6" if turn < .5 else "#3A4150", eo(p))
        for j in range(3): c.new_path(); c.move_to(x - 24, y + 26 + j * 20); c.line_to(x + 24 - 14 * (j == 2), y + 26 + j * 20); stroke(c, "#9096A0" if turn < .5 else "#59606E", 5, eo(p))
        if human:
            g = prog(tl, 2.4, .4);
            if g > 0: rrect(c, x - 42, y - 6, 84, 92, 14); stroke(c, LIME, 5, g)


# ======================= reel =======================
REELS = {
 "28": dict(hook="Perché l'IA usa\nsempre le stesse\n*parole*?", scenes=[
   dict(label="L'ANALOGIA", title="Hai presente l'amico che dice sempre *«praticamente»*?", sub="Anche l'IA ha i suoi intercalari.", diag=d_bubbles, expr="felice"),
   dict(label="LA SCOPERTA", title="Nel 2024 *«delves»* compariva 28 volte più del previsto", sub="Studio su oltre 15 milioni di articoli scientifici.", diag=d_bars28, expr="sorpreso",
        quiz=("RISPOSTA DEL QUIZ: B", "«Delves», esplosa dopo ChatGPT")),
   dict(label="PERCHÉ SUCCEDE", title="Le persone premiano le risposte *curate*", sub="E l'IA impara a parlare tutta così.", diag=d_flow28, expr="neutro"),
   dict(label="PERCHÉ TI INTERESSA", title="Ecco perché i testi IA hanno lo *stesso sapore*", sub="Ma una parola da sola non prova nulla.", diag=d_drop28, expr="occhiolino")]),
 "29": dict(hook="Dai all'IA un testo\nlunghissimo:\nquale parte *ignora*?", scenes=[
   dict(label="L'ANALOGIA", title="Leggi una lista ad alta voce: ricordi l'*inizio* e la *fine*", sub="Il centro sparisce.", diag=d_list29, expr="neutro"),
   dict(label="LO STUDIO", title="Anche l'IA si perde *nel mezzo*", sub="Stanford, 2023: meglio se il dato è all'inizio o alla fine.", diag=d_curve29, expr="perplesso",
        quiz=("RISPOSTA DEL QUIZ: C", "Nel mezzo del testo")),
   dict(label="LA SORPRESA", title="Col dato nel mezzo: *peggio che senza testo!*", sub="Era GPT-3.5, in un test con documenti.", diag=d_bars29, expr="sorpreso"),
   dict(label="PERCHÉ TI INTERESSA", title="Le cose importanti mettile *all'inizio o alla fine*", sub="Vale anche per i documenti lunghi che le dai.", diag=d_doc29, expr="felice")]),
 "30": dict(hook="Perché l'IA ora\n*«pensa»* prima\ndi rispondere?", scenes=[
   dict(label="L'ANALOGIA", title="Fai *47 × 38* a mente.\nPoi su un foglio.", sub="Sul foglio sbagli molto meno.", diag=d_mult30, expr="perplesso"),
   dict(label="IL SEGRETO", title="Per ogni parola che scrive l'IA fa *altro calcolo*", sub="I passaggi scritti diventano appunti da rileggere.", diag=d_gears30, expr="felice",
        quiz=("RISPOSTA DEL QUIZ: A", "Ogni parola scritta è altro calcolo")),
   dict(label="LA PROVA", title="2022: con *«pensiamo passo passo»* da 18% a 79%", sub="Problemi di aritmetica, su un modello di OpenAI.", diag=d_bars30, expr="sorpreso"),
   dict(label="OGGI", title="I modelli che ragionano sono *allenati a farlo*", sub="Quel «Sto pensando…» è la loro brutta copia.", diag=d_scratch30, expr="occhiolino")]),
 "31": dict(hook="Un'IA che impara\nsolo da altre IA\n*si rovina*.", deco=True, scenes=[
   dict(label="3 · L'ANALOGIA", title="Fai la *fotocopia della fotocopia*…", sub="Ogni copia perde un pezzo.", diag=d_copies31, expr="neutro"),
   dict(label="2 · L'ESPERIMENTO", title="Nature, 2024: ogni IA impara dalla *precedente*", sub="Per 9 generazioni di fila.", diag=d_chain31, expr="perplesso"),
   dict(label="1 · IL RISULTATO", title="Un testo sui campanili finì a parlare di *lepri*", sub="Spariscono le idee rare, poi arrivano gli errori.", diag=d_dist31, expr="sorpreso",
        quiz=("RISPOSTA DEL QUIZ: B", "Si impoverisce e sbaglia sempre di più")),
   dict(label="0 · PERCHÉ TI INTERESSA", title="Il web si riempie di testi IA:\n*i nostri valgono oro*", sub="Le IA hanno bisogno di dati umani freschi.", diag=d_web31, expr="orgoglio")]),
}

def timeline(R):
    ts = [HOOK]
    for sc in R["scenes"]: ts.append(ts[-1] + scene_len(sc))
    return ts  # inizio di ogni scena + inizio finale
def reel_dur(R): return timeline(R)[-1] + OUT_D

def hop(t, t0, h=34, d=.42):
    """salto con anticipazione: ritorna lift, sy"""
    lift, sy = 0, 1
    if t0 - .14 <= t < t0: sy -= .07 * math.sin(math.pi * (t - t0 + .14) / .28)
    if t0 <= t < t0 + d: p = (t - t0) / d; lift = h * 4 * p * (1 - p); sy += .05 * (1 - p)
    if t >= t0 + d: sy -= settle(t, t0 + d, .09, 3, 7) if t < t0 + d + 1 else 0
    return lift, sy

def pix_pose(R, t):
    ts = timeline(R); end = ts[-1]; dur = end + OUT_D
    br = .012 * math.sin(t * 2.4); rot = .035 * math.sin(t * 1.6); lift = 0; sy = 1 + br
    blink = blinking(t, 3)
    if t < HOOK:
        t0, ti = 0., .44; expr = "sorpreso" if t < 2.4 else "neutro"
        if t < ti:
            p = c01((t - t0) / (ti - t0)); lift = 1500 * (1 - p * p); sy = 1 + .12 * p
        else: sy += -settle(t, ti, .2, 2.6, 6)
        sc = BIG
    elif t < end:
        i = max(k for k in range(len(ts) - 1) if ts[k] <= t); expr = R["scenes"][i]["expr"]
        q = eio(prog(t, HOOK, .45)); sc = BIG + (SMALL - BIG) * q
        l2, s2 = hop(t, ts[i] + .05, 30); lift += l2; sy *= s2
        if expr == "sorpreso" and t > ts[i] + 2.5: expr = "felice"
    else:
        q = eio(prog(t, end, .45)); sc = SMALL + (BIG - SMALL) * q
        expr = "sorpreso" if t < end + .8 else "felice"
        for j in range(3):
            l2, s2 = hop(t, end + .95 + .62 * j, 46, .44); lift += l2; sy *= s2
        if t > end + .8: blink = False
    if expr in ("felice", "orgoglio", "occhiolino"): blink = False
    sx = 1 / math.sqrt(sy) if sy < 1 else 1 / sy ** .5
    hat = None
    if R.get("deco"):
        hat = (-rot * 1.2 + settle(t, .44, .25, 2.2, 3.5) - (lift > 1) * .05, .5 * math.sin(t * 3.1) + settle(t, .44, .8, 2, 3))
    return Pose(540, FEET, sc, sx, sy, rot, lift, expr, (0, -5) if HOOK <= t < end else (0, 0), blink, None, hat)

def draw_reel(R, t):
    ts = timeline(R); end = ts[-1]; dur = end + OUT_D; T = []
    s, c = new(); bg(c, (540, 1250), warm=bool(R.get("deco")))
    if R.get("deco"):
        garland(c, t, 44, 22)
    # diagramma della scena
    stxt = []
    if HOOK <= t < end:
        i = max(k for k in range(len(ts) - 1) if ts[k] <= t); sc = R["scenes"][i]; tl = t - ts[i]; L = ts[i + 1] - ts[i]
        a_in = eo(prog(tl, .1, .35)); a_out = 1 - eio(prog(tl, L - .28, .28)); A = a_in * a_out
        ty = 470; th = para_h(sc["title"], TB(66), 900, 80); sy0 = ty + th + 16; shh = para_h(sc["sub"], MD(40), 880, 52)
        top = max(sy0 + shh + 40, 790)
        if top > 815 and int(t * 30) % 30 == 0: print("ATTENZIONE diagramma basso", R["hook"][:12], i, top)
        c.push_group(); sc["diag"](c, tl, top, T); c.pop_group_to_source(); c.paint_with_alpha(a_out)
        stxt = (i, sc, tl, A, a_out, ty, sy0)
    if R.get("deco"):
        global CONF
        if t < HOOK + .5: confetti(c, t, CONF_A, alpha=1 - prog(t, HOOK - .1, .55))
        if t > end - .2: confetti(c, t, CONF_B)
        if HOOK <= t < end: confetti(c, t, CONF_C, mask=lambda x, y: x < 85 or x > 995, alpha=.9)
    P = pix_pose(R, t); pix(c, P)
    if CHECK:
        ptop = P.feet - P.lift - 385 * P.sc * P.sy - (70 * P.sc if P.hat else 0); px0, px1 = P.cx - 152 * P.sc * P.sx, P.cx + 152 * P.sc * P.sx
        for it in T:
            if it[0] == "R": continue
            x, y, st, fo = it[:4]; mw = it[6] if len(it) > 6 else 900; hh = para_h(st, fo, mw, int(fo.size * 1.22))
            ww = max(fo.getlength(l.replace("*", "")) for l in st.split("\n")); ww = min(ww, mw)
            if it[5] > .05 and y + hh > ptop and x + ww / 2 > px0 and x - ww / 2 < px1: CHECK.append((round(t, 2), st[:20]))
    f = to_bgr(s)
    for it in T:
        a_out = stxt[4] if stxt else 1
        if it[0] == "R":
            _, xr, y, st, fo, col, al = it; im = line_img([(st, col)], fo); blit(f, im, xr - im.shape[1], y, al * a_out)
        else:
            x, y, st, fo, col, al = it[:6]; mw = it[6] if len(it) > 6 else 900; para(f, y, st, fo, col, mw, int(fo.size * 1.22), al * a_out, 0, x)
    if t < HOOK:
        a = eo(prog(t, .36, .3)) * (1 - eio(prog(t, HOOK - .3, .3))); para(f, 430, R["hook"], TB(hook_size(R["hook"])), TXT, 1000, int(hook_size(R["hook"]) * 1.14), a, 26 * (1 - eo(prog(t, .36, .3))))
    elif t < end:
        i, sc, tl, A, a_out, ty, sy0 = stxt
        # barra a segmenti / conto alla rovescia
        n = len(R["scenes"])
        if R.get("deco"):
            for k in range(n):
                x = W / 2 + (k - (n - 1) / 2) * 92; cur = k == i
                im = line_img([(str(3 - k), LIME if cur else ("#59606E" if k > i else GR2))], TB(54 if cur else 42)); blit(f, im, x - im.shape[1] / 2, 330 - (6 if cur else 0), 1)
        else:
            s2, c2 = new();
        if not R.get("deco"):
            ov = np.zeros((40, 600, 3), np.uint8)
            for k in range(n):
                x0 = int(W / 2 - (n * 110 + (n - 1) * 14) / 2 + k * 124); fillw = 110 if k < i else int(110 * eio(c01(tl / .5))) if k == i else 0
                cv2.rectangle(f, (x0, 368), (x0 + 110, 378), (0x3B, 0x30, 0x2A), -1)
                if fillw: cv2.rectangle(f, (x0, 368), (x0 + fillw, 378), (0x3A, 0xFF, 0xD4), -1)
        para(f, 404, sc["label"], SB(38), LIME, 900, 46, A)
        para(f, ty, sc["title"], TB(66), TXT, 900, 80, A, 24 * (1 - a_in_(tl)))
        para(f, sy0, sc["sub"], MD(40), GR1, 880, 52, A * eo(prog(tl, .45, .35)), 18 * (1 - eo(prog(tl, .45, .35))))
        if sc.get("quiz"):
            qa = A * eo(prog(tl, .9, .35))
            if qa > 0:
                q1, q2 = sc["quiz"]; im = line_img([(q1, BG)], SB(36)); w = im.shape[1] + 60
                s3 = f.copy(); cv2.rectangle  # pillola disegnata con cairo sotto
                pl = pill_img(w, 66); blit(f, pl, W / 2 - w / 2, 184, qa); blit(f, im, W / 2 - im.shape[1] / 2, 184 + 33 - im.shape[0] / 2 + 2, qa)
                para(f, 262, q2, MD(36), TXT, 900, 44, qa)
    else:
        te = t - end; a = eo(prog(te, .05, .35))
        para(f, 470, "Hai una domanda", TB(108), TXT, 980, 120, a, 24 * (1 - a))
        para(f, 590, "*sull'IA?*", TB(124), TXT, 980, 130, eo(prog(te, .2, .35)), 24 * (1 - eo(prog(te, .2, .35))))
        b = eo(prog(te, .45, .35)); para(f, 780, "Scrivila nei commenti:\nti rispondo io!", MD(54), GR1, 900, 66, b)
    para(f, 1575, "@ia.inpratica", SB(34), GR2, 900, 40, 1)
    return f
def hook_size(h):
    sz = 112
    while max(TB(sz).getlength(l.replace("*", "")) for l in h.split("\n")) > 960: sz -= 2
    return sz
def a_in_(tl): return eo(prog(tl, .1, .35))
_pc = {}
def pill_img(w, h):
    k = (w, h)
    if k not in _pc:
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ImageDraw.Draw(im).rounded_rectangle((0, 0, w - 1, h - 1), h // 2, fill=LIME); _pc[k] = np.array(im)
    return _pc[k]
CHECK = []
CONF_A = confetti_set(70, 1, 0, W, .2, 1.6)
CONF_B = []
CONF_C = confetti_set(14, 3, 0, 80, 3.6, 22) + confetti_set(14, 4, 1000, W, 3.6, 22)

def events(R):
    ts = timeline(R); ev = [(.44, "thud"), (.0, "whoosh")]
    for k in ts[:-1]: ev.append((k + .1, "pop"))
    ev.append((ts[-1] + .05, "chime"))
    for j in range(3): ev.append((ts[-1] + .95 + .62 * j + .44, "bounce"))
    return ev

if __name__ == "__main__":
    mode, day = sys.argv[1], sys.argv[2]; R = REELS[day]
    if R.get("deco"):
        e = timeline(R)[-1]; CONF_B[:] = confetti_set(60, 2, 0, W, e - .2, 1.2)
    if mode == "check":
        CHECK.append(None); d = reel_dur(R); k = 0
        while k / 30 < d: draw_reel(R, k / 30); k += 5
        print(day, "durata", round(d, 2), "conflitti:", sorted(set((x[1] for x in CHECK[1:]))), [x[0] for x in CHECK[1:]][:6]); sys.exit()
    if mode == "prev":
        ts = [float(x) for x in sys.argv[3:]]
        cv2.imwrite("/tmp/claude-0/sp/prev.png", np.hstack([cv2.resize(draw_reel(R, t), (360, 640), interpolation=cv2.INTER_AREA) for t in ts]))
        print("durata", reel_dur(R), "scene", [round(x, 2) for x in timeline(R)])
    else:
        print("durata", reel_dur(R), "scene", [round(x, 2) for x in timeline(R)])
        render(lambda t: draw_reel(R, t), reel_dur(R), sys.argv[3], events(R))
