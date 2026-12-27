"""Base 2D riutilizzabile di Pix (cairo + PIL): disegno di Pix con espressioni e braccine,
testi con parole evidenziate (*parola* = lime), riquadri, pillole, coriandoli con fisica, audio.
Usata da fine_anno.py (reel e storie del 28-31/12/2026)."""
import math, random, subprocess, os, wave
import numpy as np, cv2, cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
BG, BOX, BORD, TXT, GR1, GR2 = "#0E1116", "#1A1F28", "#2A303B", "#F4F4EF", "#C9CDD5", "#A9AFBB"
LIME, LIMED, ORANGE, BLUE, FACE = "#D4FF3A", "#B8E02A", "#FF9F6B", "#7CC4FF", "#F4F4EF"
INTER = "/usr/share/fonts/opentype/inter/"
_fc = {}
def font(n, s):
    k = (n, s)
    if k not in _fc: _fc[k] = ImageFont.truetype(INTER + n + ".otf", s)
    return _fc[k]
TB = lambda s: font("InterDisplay-Bold", s)
SB = lambda s: font("Inter-SemiBold", s)
MD = lambda s: font("Inter-Medium", s)

c01 = lambda x: max(0., min(1., x))
prog = lambda t, a, d: c01((t - a) / d)
eo = lambda p: 1 - (1 - p) ** 3
ei = lambda p: p ** 3
eio = lambda p: 4 * p ** 3 if p < .5 else 1 - (-2 * p + 2) ** 3 / 2
def eback(p, s=1.6): p -= 1; return 1 + (s + 1) * p ** 3 + s * p ** 2
def settle(t, t0, amp, f=2.5, d=5): return 0 if t < t0 else amp * math.exp(-d * (t - t0)) * math.sin(2 * math.pi * f * (t - t0))
def rgb(h): return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))

# ---------------- cairo ----------------
def new():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); return s, cairo.Context(s)
def to_bgr(s): return np.frombuffer(s.get_data(), np.uint8).reshape(H, W, 4)[..., :3].copy()
def fill(c, h, a=1): c.set_source_rgba(*rgb(h), a); c.fill()
def fillp(c, h, a=1): c.set_source_rgba(*rgb(h), a); c.fill_preserve()
def stroke(c, h, w, a=1): c.set_source_rgba(*rgb(h), a); c.set_line_width(w); c.set_line_cap(1); c.set_line_join(1); c.stroke()
def circ(c, x, y, r): c.new_path(); c.arc(x, y, max(r, .01), 0, 2 * math.pi)
def ell(c, x, y, rx, ry): c.new_path(); c.save(); c.translate(x, y); c.scale(max(rx, .01), max(ry, .01)); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
def rrect(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2); c.new_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()
def quad(c, x0, y0, qx, qy, x1, y1):
    c.move_to(x0, y0); c.curve_to(x0 + 2 / 3 * (qx - x0), y0 + 2 / 3 * (qy - y0), x1 + 2 / 3 * (qx - x1), y1 + 2 / 3 * (qy - y1), x1, y1)
def box(c, x, y, w, h, r=40, col=BOX, bord=BORD, a=1, bw=3):
    rrect(c, x, y, w, h, r); fillp(c, col, a); stroke(c, bord, bw, a)
def bg(c, glow=(540, 1300), warm=False):
    c.set_source_rgb(*rgb(BG)); c.paint()
    g = cairo.RadialGradient(glow[0], glow[1], 40, glow[0], glow[1], 760)
    col = (1, .75, .4) if warm else (.83, 1, .23)
    g.add_color_stop_rgba(0, *col, .085 if not warm else .16); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.paint()

# ---------------- Pix ----------------
def blinking(t, seed=1):
    r = random.Random(seed); tk = .9
    while tk < t + .5:
        if tk <= t < tk + .13: return True
        tk += r.uniform(2.0, 3.0)
    return False
def face(c, expr, blink=False, look=(0, 0)):
    lx, ly = look
    if blink and expr in ("neutro", "sorpreso", "perplesso", "preoccupato"):
        for x in (166, 234): c.new_path(); c.move_to(x - 15 + lx, 216 + ly); c.line_to(x + 15 + lx, 216 + ly); stroke(c, FACE, 9)
        expr = expr + "_b"
    if expr == "neutro":
        for x in (166, 234): rrect(c, x - 12 + lx, 193 + ly, 24, 44, 12); fill(c, FACE)
    if expr.startswith("neutro") or expr.startswith("preoccupato"):
        if expr.startswith("neutro"): c.new_path(); quad(c, 184, 253, 200, 263, 216, 253); stroke(c, LIME, 7)
    if expr == "preoccupato":
        for x in (166, 234): rrect(c, x - 11 + lx, 197 + ly, 22, 38, 11); fill(c, FACE)
    if expr.startswith("preoccupato"):
        for x, s in ((166, -1), (234, 1)): c.new_path(); c.move_to(x - 16, 182 + (6 if s < 0 else -2)); c.line_to(x + 16, 182 + (-2 if s < 0 else 6)); stroke(c, FACE, 6)
        c.new_path(); quad(c, 186, 262, 200, 250, 214, 262); stroke(c, LIME, 7)
    if expr in ("felice", "ridere", "orgoglio"):
        for x in (166, 234): c.new_path(); quad(c, x - 16, 221, x, 197, x + 16, 221); stroke(c, FACE, 9)
        if expr == "felice": c.new_path(); quad(c, 178, 245, 200, 267, 222, 245); stroke(c, LIME, 8)
        elif expr == "orgoglio": c.new_path(); quad(c, 182, 248, 200, 262, 218, 248); stroke(c, LIME, 8)
        else:
            c.new_path(); c.move_to(176, 244); c.curve_to(182, 276, 218, 276, 224, 244); c.close_path(); fill(c, LIME)
    if expr.startswith("sorpreso"):
        if expr == "sorpreso":
            for x in (166, 234): circ(c, x + lx, 215 + ly, 17); fill(c, FACE)
        ell(c, 200, 257, 11, 14); fill(c, LIME)
    if expr.startswith("perplesso"):
        if expr == "perplesso":
            rrect(c, 150 + lx, 210 + ly, 32, 10, 5); fill(c, FACE); circ(c, 234 + lx, 215 + ly, 14); fill(c, FACE)
        c.new_path(); c.move_to(218, 188); c.line_to(252, 179); stroke(c, FACE, 6)
        c.new_path(); c.move_to(184, 258); c.line_to(192, 252); c.line_to(200, 259); c.line_to(208, 252); c.line_to(216, 258); stroke(c, LIME, 6)
    if expr == "chiusi":
        for x in (166, 234): rrect(c, x - 17, 210, 34, 10, 5); fill(c, FACE)
        c.new_path(); quad(c, 184, 253, 200, 263, 216, 253); stroke(c, LIME, 7)
    if expr == "occhiolino":
        rrect(c, 154, 193, 24, 44, 12); fill(c, FACE); c.new_path(); quad(c, 218, 221, 234, 199, 250, 221); stroke(c, FACE, 9)
        c.new_path(); quad(c, 178, 245, 200, 267, 222, 245); stroke(c, LIME, 8)

def hat_draw(c, sway, pom):
    """cappellino da festa nelle coordinate del corpo (punta che segue in ritardo)"""
    c.save(); c.translate(214, 62); c.rotate(.22 + sway); c.scale(.62, .62)
    c.new_path(); c.move_to(-58, 8); c.line_to(0, -150); c.line_to(58, 8); c.close_path()
    g = cairo.LinearGradient(-58, 0, 58, 0); g.add_color_stop_rgb(0, .95, .3, .55); g.add_color_stop_rgb(.45, 1, .45, .68); g.add_color_stop_rgb(1, .75, .18, .42); c.set_source(g); c.fill_preserve()
    c.save(); c.clip()
    for k in range(5):
        y = 4 - k * 34; c.new_path(); c.move_to(-70, y); c.line_to(70, y - 22); c.line_to(70, y - 34); c.line_to(-70, y - 12); c.close_path(); fill(c, "#FFD23C", .95)
    c.restore()
    ell(c, 0, 8, 60, 11); fill(c, "#FFD23C")
    c.save(); c.translate(0, -150); c.rotate(pom)
    for k in range(9):
        a = k / 9 * 2 * math.pi; c.new_path(); c.move_to(0, 0); c.line_to(22 * math.cos(a), 22 * math.sin(a) - 6); stroke(c, "#FFFFFF", 7)
    circ(c, 0, -6, 15); fill(c, "#FFF6D8"); c.restore(); c.restore()

class Pose:
    def __init__(s, cx=540, feet=1470, sc=.71, sx=1., sy=1., rot=0., lift=0., expr="neutro", look=(0, 0), blink=False, arms=None, hat=None, alpha=1.):
        s.cx, s.feet, s.sc, s.sx, s.sy, s.rot, s.lift, s.expr, s.look, s.blink, s.arms, s.hat, s.alpha = cx, feet, sc, sx, sy, rot, lift, expr, look, blink, arms, hat, alpha
def to_world(p, P):
    x, y = (p[0] - 200) * P.sc * P.sx, (p[1] - 418) * P.sc * P.sy
    cr, sr = math.cos(P.rot), math.sin(P.rot)
    return P.cx + x * cr - y * sr, P.feet - P.lift + x * sr + y * cr
def arm(c, s, h, side, sc):
    mx, my = (s[0] + h[0]) / 2, (s[1] + h[1]) / 2; d = math.hypot(h[0] - s[0], h[1] - s[1]); bend = max(10 * sc, (95 - d / sc * .32) * sc)
    q = (mx + side * bend, my + bend * .55); c.new_path(); c.move_to(*s)
    c.curve_to(s[0] + (q[0] - s[0]) * .67, s[1] + (q[1] - s[1]) * .67, h[0] + (q[0] - h[0]) * .67, h[1] + (q[1] - h[1]) * .67, *h)
    stroke(c, LIMED, 27 * sc); circ(c, *h, 23 * sc); fill(c, LIME)
def pix(c, P, shadow=True, held=None):
    """held: funzione(c) che disegna un oggetto tenuto tra corpo e braccio destro"""
    if P.alpha < 1: c.push_group()
    if shadow:
        k = max(.25, 1 - P.lift / 380); ell(c, P.cx, P.feet + 4, 160 * P.sc * P.sx * k, 22 * P.sc * k); fill(c, "#000000", .42 * k)
    for x in (150, 250):
        fx = P.cx + (x - 200) * P.sc * P.sx; ell(c, fx + math.sin(P.rot) * 8, P.feet - 13 * P.sc - P.lift * .92, 30 * P.sc, 14 * P.sc); fill(c, LIMED)
    sl = to_world((60, 282), P); sr = to_world((340, 282), P)
    if P.arms and "L" in P.arms and P.arms.get("Lback"): arm(c, sl, P.arms["L"], -1, P.sc)
    c.save(); c.translate(P.cx, P.feet - P.lift); c.rotate(P.rot); c.scale(P.sc * P.sx, P.sc * P.sy); c.translate(-200, -418)
    c.new_path(); c.move_to(200, 50); c.curve_to(320, 50, 350, 150, 350, 250); c.curve_to(350, 350, 290, 400, 200, 400); c.curve_to(110, 400, 50, 350, 50, 250); c.curve_to(50, 150, 80, 50, 200, 50); c.close_path()
    g = cairo.RadialGradient(150, 120, 20, 200, 230, 240); g.add_color_stop_rgb(0, .89, 1, .47); g.add_color_stop_rgb(.55, *rgb(LIME)); g.add_color_stop_rgb(1, .74, .9, .17); c.set_source(g); c.fill()
    c.new_path(); quad(c, 120, 110, 150, 80, 185, 78); stroke(c, "#F4FFC9", 12)
    rrect(c, 95, 160, 210, 130, 65); fill(c, BG)
    c.new_path(); quad(c, 122, 178, 140, 168, 168, 166); stroke(c, "#FFFFFF", 5, .10)
    face(c, P.expr, P.blink, P.look)
    if P.hat is not None: hat_draw(c, *P.hat)
    c.restore()
    if P.arms:
        if "L" in P.arms and not P.arms.get("Lback"): arm(c, sl, P.arms["L"], -1, P.sc)
        if held: held(c)
        if "R" in P.arms: arm(c, sr, P.arms["R"], 1, P.sc)
    elif held: held(c)
    if P.alpha < 1: c.pop_group_to_source(); c.paint_with_alpha(P.alpha)
def hang(P, t, side):
    s = to_world((60, 282) if side < 0 else (340, 282), P)
    return (s[0] + side * 40 * P.sc, s[1] + 118 * P.sc + 4 * math.sin(t * 2.4 + (side > 0)))

# ---------------- testi (PIL) ----------------
_tc = {}
def tokens(s, col):
    out = []; on = False
    for part in s.split("*"):
        if part: out.append((part, LIME if on else col))
        on = not on
    return out
def line_img(segs, f):
    key = (tuple(segs), f.path, f.size)
    if key in _tc: return _tc[key]
    w = int(sum(f.getlength(t) for t, _ in segs)) + 10; asc, desc = f.getmetrics()
    im = Image.new("RGBA", (w, asc + desc + 6), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 4
    for t, col in segs: d.text((x, 2), t, font=f, fill=col); x += f.getlength(t)
    a = np.array(im); _tc[key] = a; return a
def blit(frame, a, x, y, alpha=1.):
    if alpha <= 0.002: return
    h, w = a.shape[:2]; x, y = int(round(x)), int(round(y))
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    sub = a[y0 - y:y1 - y, x0 - x:x1 - x].astype(np.float32); al = sub[..., 3:4] / 255 * alpha
    roi = frame[y0:y1, x0:x1].astype(np.float32); frame[y0:y1, x0:x1] = (roi * (1 - al) + sub[..., [2, 1, 0]] * al).astype(np.uint8)
def wrap(s, f, maxw, col):
    words = []; glue = False   # pezzi di colore diverso senza spazio restano nella stessa parola
    for t, cl in tokens(s, col):
        parts = t.split(" ")
        for i, w in enumerate(parts):
            if i > 0: words.append((" ", cl)); glue = False
            if w:
                if glue and words and words[-1][0] != " ": words[-1] = words[-1] + ((w, cl),) if isinstance(words[-1][0], tuple) else ((words[-1][0], words[-1][1]), (w, cl))
                else: words.append((w, cl))
                glue = True
            else: glue = False if i < len(parts) - 1 else glue
    W2 = []
    for w in words:  # normalizza: ogni parola = tupla di pezzi
        if w[0] == " ": W2.append(("SP", w[1]))
        elif isinstance(w[0], tuple): W2.append(("MW", w))
        else: W2.append(("MW", ((w[0], w[1]),)))
    words = []
    for k, w in W2:
        if k == "SP": words.append((" ", w))
        else: words.append(w)
    lines, cur, cw = [], [], 0
    for w in words:
        if w[0] == " ":
            cur.append((" ", w[1])); cw += f.getlength(" "); continue
        lw = sum(f.getlength(p) for p, _ in w)
        if cw + lw > maxw and any(x[0] != " " for x in cur):
            while cur and cur[-1][0] == " ": cur.pop()
            lines.append(cur); cur, cw = [], 0
        cur += list(w); cw += lw
    while cur and cur[-1][0] == " ": cur.pop()
    if cur: lines.append(cur)
    out = []
    for L in lines:  # unisci i pezzi dello stesso colore
        m = []
        for w, cl in L:
            if m and m[-1][1] == cl: m[-1] = (m[-1][0] + w, cl)
            else: m.append((w, cl))
        out.append(m)
    return out
def para(frame, y, s, f, col=TXT, maxw=900, lh=None, a=1., dy=0, cx=W / 2, lines=None):
    """testo centrato con *parole* lime; '\n' forza a capo. Ritorna y finale (bordo inferiore)."""
    lh = lh or int(f.size * 1.2); yy = y
    L = []
    for chunk in s.split("\n"): L += wrap(chunk, f, maxw, col)
    for segs in L:
        im = line_img(segs, f); blit(frame, im, cx - im.shape[1] / 2, yy + dy, a); yy += lh
    return yy
def para_h(s, f, maxw=900, lh=None):
    lh = lh or int(f.size * 1.2); return sum(len(wrap(ch, f, maxw, TXT)) for ch in s.split("\n")) * lh
def pill(c, cx, cy, w, h, col, a=1.):
    rrect(c, cx - w / 2, cy - h / 2, w, h, h / 2); fill(c, col, a)

# ---------------- coriandoli con fisica ----------------
CONF_COL = ["#D4FF3A", "#FF6FA8", "#FFD23C", "#7CC4FF", "#FF9F6B", "#FFFFFF"]
def confetti_set(n, seed, x0=0, x1=W, t0=0., spread=3.):
    r = random.Random(seed)
    return [dict(x=r.uniform(x0, x1), t0=t0 + r.uniform(0, spread), vt=r.uniform(150, 260), tau=r.uniform(.25, .5), amp=r.uniform(18, 46), fr=r.uniform(.6, 1.4),
                 ph=r.uniform(0, 6.3), spin=r.uniform(4, 11) * r.choice((-1, 1)), rot=r.uniform(0, 6.3), w=r.uniform(14, 24), h=r.uniform(7, 11), col=r.choice(CONF_COL), y0=r.uniform(-120, -20)) for _ in range(n)]
def confetti(c, t, S, floor=H + 50, mask=None, alpha=1.):
    """caduta con resistenza dell'aria (velocità limite), ondeggiamento laterale, rotazione e capovolgimento 3D
    (larghezza = |cos|, luminosità che cambia con l'angolo = riflesso)."""
    for p in S:
        a = t - p["t0"]
        if a < 0: continue
        y = p["y0"] + p["vt"] * (a - p["tau"] * (1 - math.exp(-a / p["tau"])))
        if y > floor: continue
        x = p["x"] + p["amp"] * math.sin(p["fr"] * 2 * math.pi * a + p["ph"])
        if mask and not mask(x, y): continue
        flip = math.cos(p["spin"] * a + p["ph"]); ang = p["rot"] + .6 * math.sin(p["fr"] * 2 * math.pi * a + p["ph"])
        br = .55 + .45 * abs(flip); col = tuple(min(1, v * br + (.25 if abs(flip) > .93 else 0)) for v in rgb(p["col"]))
        c.save(); c.translate(x, y); c.rotate(ang); c.scale(max(abs(flip), .08), 1)
        rrect(c, -p["w"] / 2, -p["h"] / 2, p["w"], p["h"], 2); c.set_source_rgba(*col, alpha); c.fill(); c.restore()

def garland(c, t, y0=46, amp=24, a=1.):
    BULBS = ["#FF4646", "#FFD23C", "#5AC8FF", "#D4FF3A", "#FF8CDC"]
    f = lambda x: y0 + amp * math.sin(x / W * math.pi * 3)
    c.new_path(); c.move_to(-20, f(-20))
    for x in range(0, W + 41, 20): c.line_to(x, f(x))
    stroke(c, "#3A4150", 4, a)
    for k, x in enumerate(range(30, W, 90)):
        y = f(x) + 15; b = .35 + .65 * (.5 + .5 * math.sin(t * 3.2 + k * 2.1))
        for r, al in ((34, .07), (22, .12)): circ(c, x, y, r); fill(c, BULBS[k % 5], al * b * a)
        rrect(c, x - 5, y - 20, 10, 8, 2); fill(c, "#59606E", a)
        ell(c, x, y, 10, 14); c.set_source_rgba(*[v * b + .05 for v in rgb(BULBS[k % 5])], a); c.fill()
        ell(c, x - 3, y - 5, 3, 5); fill(c, "#FFFFFF", .5 * b * a)

# ---------------- audio ----------------
SR = 44100
def tt(d): return np.arange(int(SR * d)) / SR
def sfx_track(dur, events, path):
    a = np.zeros(int(SR * dur) + SR); r = np.random.default_rng(7)
    def add(t0, x, g):
        i = int(t0 * SR); n = max(0, min(len(x), len(a) - i)); a[i:i + n] += g * x[:n]
    for t0, kind in events:
        if kind == "pop": x = tt(.12); add(t0, np.sin(2 * np.pi * (380 + 700 * x) * x) * np.exp(-30 * x), .16)
        elif kind == "tick": x = tt(.05); add(t0, np.sin(2 * np.pi * 1500 * x) * np.exp(-80 * x), .1)
        elif kind == "thud": x = tt(.25); add(t0, np.sin(2 * np.pi * (95 - 50 * x) * x) * np.exp(-14 * x), .45)
        elif kind == "whoosh":
            x = tt(.35); n = r.standard_normal(len(x)); n = np.convolve(n, np.ones(25) / 25, 'same'); add(t0, n * np.sin(np.pi * x / .35) * 2.2, .2)
        elif kind == "chime":
            for k, fr in enumerate((1047, 1319, 1568)): x = tt(.8); add(t0 + .07 * k, np.sin(2 * np.pi * fr * x) * np.exp(-5 * x), .07)
        elif kind == "paper":
            x = tt(.18); n = r.standard_normal(len(x)); n = n - np.convolve(n, np.ones(9) / 9, 'same'); add(t0, n * np.exp(-18 * x) * .8, .18)
        elif kind == "pophard":  # tappo
            x = tt(.09); add(t0, (np.sin(2 * np.pi * 220 * x) + .6 * r.standard_normal(len(x))) * np.exp(-45 * x), .6)
        elif kind == "fizz":
            x = tt(1.4); n = r.standard_normal(len(x)); n = n - np.convolve(n, np.ones(5) / 5, 'same'); add(t0, n * np.exp(-1.8 * x) * (.6 + .4 * np.sin(2 * np.pi * 9 * x)), .12)
        elif kind == "bounce": x = tt(.08); add(t0, np.sin(2 * np.pi * 600 * x) * np.exp(-60 * x), .2)
        elif kind == "squeak":
            x = tt(.2); add(t0, np.sin(2 * np.pi * (900 + 500 * np.sin(np.pi * x / .2)) * x) * np.exp(-8 * x), .06)
    a = a[:int(SR * dur)]
    with wave.open(path, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(a, -1, 1) * 32000).astype(np.int16).tobytes())

def render(fn, dur, out, events=(), music_start=0., music_vol=1.0, tmp="/tmp/claude-0/sp"):
    os.makedirs(tmp, exist_ok=True); n = int(round(dur * FPS)); dur = n / FPS
    sfx = os.path.join(tmp, os.path.basename(out) + ".sfx.wav"); sfx_track(dur, list(events), sfx)
    cmd = ["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-ss", str(music_start), "-i", os.path.join(REPO, "musica/pix-lofi.mp3"), "-i", sfx, "-filter_complex",
           f"[1:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,volume={music_vol},afade=t=in:d=0.3,afade=t=out:st={dur - 1.5:.3f}:d=1.5[m];[m][2:a]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1.5[a]",
           "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", "30",
           "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-t", f"{dur:.3f}", "-movflags", "+faststart", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(fn(i / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0, out
    os.remove(sfx)

def sheets(video, outpat, cols=10, rows=6, w=144):
    """fogli numerati di TUTTI i fotogrammi"""
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-vf",
                    f"drawtext=fontfile={INTER}Inter-Bold.otf:text='%{{n}}':x=6:y=6:fontsize=44:fontcolor=white:box=1:boxcolor=black,scale={w}:-1,tile={cols}x{rows}",
                    "-fps_mode", "vfr", "-q:v", "4", outpat], check=True)

def over(frame, s):
    """compone una superficie cairo trasparente sopra un fotogramma BGR"""
    a = np.frombuffer(s.get_data(), np.uint8).reshape(H, W, 4)
    al = a[..., 3:4].astype(np.float32) / 255
    frame[:] = (frame * (1 - al) + a[..., :3]).clip(0, 255).astype(np.uint8); return frame
