"""Santo Stefano: storia animata (Pix finisce il panettone) e decorazione del reel del 26/12 (sciarpa, neve, lucine, pacchetti).
uso: santo_stefano.py storia OUT.mp4 | santo_stefano.py reel SRC DST | ... --prev t1 t2 ..."""
import sys, math, random, subprocess, os, wave
import numpy as np, cv2, cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont
W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.join(HERE, "..", "..")
c01 = lambda x: max(0., min(1., x))
prog = lambda t, a, d: c01((t - a) / d)
eo = lambda p: 1 - (1 - p) ** 3
eio = lambda p: 4 * p ** 3 if p < .5 else 1 - (-2 * p + 2) ** 3 / 2
def settle(t, t0, amp, f=2.5, d=5): return 0 if t < t0 else amp * math.exp(-d * (t - t0)) * math.sin(2 * math.pi * f * (t - t0))
def rgb(h): return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
LIME, LIMED, DARK, FACE = "#D4FF3A", "#B8E02A", "#0E1116", "#F4F4EF"
RED, REDD, CREAM, GOLD = "#D6282E", "#A81820", "#FAFAF6", "#FFCD3C"
BULBS = ["#FF4646", "#FFD23C", "#5AC8FF", "#D4FF3A", "#FF8CDC"]
INTER = "/usr/share/fonts/opentype/inter/"
def font(n, s): return ImageFont.truetype(INTER + n + ".otf", s)

def fill(c, h, a=1): c.set_source_rgba(*rgb(h), a); c.fill()
def stroke(c, h, w, a=1): c.set_source_rgba(*rgb(h), a); c.set_line_width(w); c.set_line_cap(1); c.set_line_join(1); c.stroke()
def circ(c, x, y, r): c.new_path(); c.arc(x, y, r, 0, 2 * math.pi)
def ell(c, x, y, rx, ry): c.new_path(); c.save(); c.translate(x, y); c.scale(max(rx, .01), max(ry, .01)); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
def rrect(c, x, y, w, h, r):
    c.new_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()

# ---- sciarpa, nelle coordinate del disegno di Pix (corpo x 50-350, y 50-400) ----
def scarf(c, t, sway=0.0):
    # coda che pende e ondeggia in ritardo
    a = 0.10 * math.sin(t * 2.6) + 0.05 * math.sin(t * 4.1 + 1) + sway
    c.save(); c.translate(118, 322); c.rotate(0.16 + a)
    c.new_path(); c.move_to(-22, -8); c.curve_to(-26, 30, -30 - a * 40, 60, -28 - a * 60, 92); c.line_to(22 - a * 60, 92); c.curve_to(22, 60, 24, 30, 22, -8); c.close_path()
    fill(c, REDD)
    for yy in (34, 60):
        c.move_to(-26 - a * yy * .6, yy); c.line_to(22 - a * yy * .5, yy); c.set_line_cap(0); c.set_source_rgb(*rgb(CREAM)); c.set_line_width(9); c.set_line_cap(0); c.stroke()
    for k in range(6):
        x = -25 - a * 60 + k * 9.2; c.move_to(x, 92); c.line_to(x - a * 14, 106); stroke(c, CREAM, 4)
    c.restore()
    # fascia attorno al corpo, segue la curva
    c.new_path(); c.move_to(51, 296); c.curve_to(110, 330, 290, 330, 349, 296)
    c.curve_to(351, 315, 345, 328, 338, 338); c.curve_to(280, 368, 120, 368, 62, 338); c.curve_to(54, 326, 50, 312, 51, 296); c.close_path()
    fill(c, RED)
    c.save(); c.new_path(); c.move_to(51, 296); c.curve_to(110, 330, 290, 330, 349, 296)
    c.curve_to(351, 315, 345, 328, 338, 338); c.curve_to(280, 368, 120, 368, 62, 338); c.curve_to(54, 326, 50, 312, 51, 296); c.clip()
    for u in range(9):
        x = 62 + u * 35; c.move_to(x, 285); c.line_to(x + 12, 372); c.set_source_rgba(*rgb(CREAM), .95); c.set_line_width(8); c.stroke()
    c.restore()
    c.save(); c.translate(118, 330); c.rotate(-0.12); rrect(c, -27, -22, 54, 42, 14); fill(c, REDD); c.restore()

def garland(c, t, y0=40, amp=28):
    f = lambda x: y0 + amp * math.sin(x / W * math.pi * 3)
    c.new_path(); c.move_to(-20, f(-20))
    for x in range(0, W + 41, 20): c.line_to(x, f(x))
    stroke(c, "#3C5A3C", 5)
    for k, x in enumerate(range(30, W, 90)):
        y = f(x) + 16; b = .5 + .5 * math.sin(t * 3.2 + k * 2.1); b = .35 + .65 * b
        for r, a in ((34, .08), (24, .13)): circ(c, x, y, r); fill(c, BULBS[k % 5], a * b)
        ell(c, x, y, 11, 16); c.set_source_rgb(*[v * b + .05 for v in rgb(BULBS[k % 5])]); c.fill()

rnd = random.Random(26)
FL = [(rnd.uniform(0, W), rnd.uniform(0, H + 60), rnd.uniform(2.5, 6.5), rnd.uniform(55, 130), rnd.uniform(0, 6.28)) for _ in range(70)]
def snow(c, t, a=.45):
    for x0, y0, r, sp, ph in FL:
        circ(c, x0 + 18 * math.sin(t * 1.3 + ph), (y0 + sp * t) % (H + 60) - 30, r); fill(c, "#F5F8FF", a)

def gift(c, x, base, w, h, col, col2, rot=0):
    c.save(); c.translate(x, base); c.rotate(rot)
    rrect(c, -w / 2, -h, w, h, 8); fill(c, col); c.rectangle(-w * .09, -h, w * .18, h); fill(c, col2)
    rrect(c, -w / 2 - 6, -h - 4, w + 12, h * .24, 6); fill(c, col); c.rectangle(-w * .09, -h - 4, w * .18, h * .24); fill(c, col2)
    for s in (-1, 1): ell(c, s * w * .15, -h - 16, w * .16, 13); stroke(c, col2, 8)
    c.restore()

def surf(arr): return cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H, arr, W * 4) if isinstance(arr, memoryview) else None
def new():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); return s, cairo.Context(s)
def to_bgr(s): return np.frombuffer(s.get_data(), np.uint8).reshape(H, W, 4)[..., :3]
def over(frame, s):  # frame BGR
    a = np.frombuffer(s.get_data(), np.uint8).reshape(H, W, 4)
    ia = cv2.merge([255 - a[..., 3]] * 3)
    return cv2.add(cv2.multiply(frame, ia, scale=1 / 255), a[..., :3].copy())

_tc = {}
def text(frame, y, s, f, col, a=1., dy=0, scale=1.):
    if a <= 0: return frame
    key = (s, f.path, f.size, col)
    if key not in _tc:
        l, tp, r, b = f.getbbox(s); im = Image.new("L", (r - l + 8, f.size + f.size // 2)); ImageDraw.Draw(im).text((4 - l, 0), s, font=f, fill=255); _tc[key] = np.array(im)
    m = _tc[key]
    if scale != 1: m = cv2.resize(m, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA if scale < 1 else cv2.INTER_LINEAR)
    h, w = m.shape; x = (W - w) // 2; y = int(y + dy - (scale - 1) * f.size / 2)
    al = (m.astype(np.float32) * a / 255)[..., None]; col = np.array([int(col[i:i + 2], 16) for i in (5, 3, 1)], np.float32)
    x0, x1 = max(0, x), min(W, x + w); roi = frame[y:y + h, x0:x1]; al = al[:, x0 - x:x1 - x]
    frame[y:y + h, x0:x1] = (roi * (1 - al) + col * al).astype(np.uint8); return frame

# ================= STORIA =================
DUR = 8.6
FEET, PS = 1500, 1.36          # suolo e scala di Pix
GRAB = [1.25, 2.35, 3.45]
SL = [(792, 1118), (735, 1196), (850, 1196)]   # fette sul piatto (centro)
BURP = 5.0
def fat(t):
    k = 0
    for g in GRAB: k += 0.055 * eo(prog(t, g + .78, .3)) + settle(t, g + .9, .025, 3, 6)
    return k
def body(t):
    """cx, lift, sx, sy, rot"""
    cx = 340; lift = 0; f = fat(t)
    br = .012 * math.sin(t * 2.4)
    sx, sy, rot = 1 + f + br, 1 + f * .12 - br, 0.
    for g in GRAB:
        rot += .06 * (eio(prog(t, g, .3)) - eio(prog(t, g + .34, .3)))
        sy += -.03 * math.sin(math.pi * prog(t, g + .62, .14)) - .03 * math.sin(math.pi * prog(t, g + .8, .14))
    rot += .05 * math.sin((t - 4.45) * 7) * prog(t, 4.4, .2) * (1 - prog(t, 4.75, .25))
    if t > 4.6:   # trattiene, poi "burp"
        k = eio(prog(t, 4.65, .33)) * (1 - eio(prog(t, BURP, .07))); sy *= 1 - .09 * k; sx *= 1 + .07 * k
        if t >= BURP: e = math.exp(-5 * (t - BURP)) * math.sin(2 * math.pi * 2.6 * (t - BURP)); sy *= 1 + .13 * e; sx *= 1 - .1 * e
    if t > 6.0:
        k = eio(prog(t, 6.0, .4)); p = (t - 6.0) * 1.7
        rot += .05 * math.sin(2 * math.pi * p / 2) * k; lift = 26 * abs(math.sin(math.pi * p)) * k * (1 - eio(prog(t, 8.1, .35)))
    return cx, lift, sx, sy, rot
def to_world(p, b):
    cx, lift, sx, sy, rot = b; x, y = (p[0] - 200) * PS * sx, (p[1] - 418) * PS * sy
    return cx + x * math.cos(rot) - y * math.sin(rot), FEET - lift + x * math.sin(rot) + y * math.cos(rot)
MOUTH = (200, 262)
def slice_state(k, t):
    """posizione, scala, rotazione, morsi (0-2), visibile"""
    g = GRAB[k]; p0 = SL[k]
    if t < g + .3: return p0, 1, 0, 0, True
    m = to_world(MOUTH, body(t)); q = eio(prog(t, g + .3, .36)); mm = (m[0] + 34, m[1] + 6)
    x = p0[0] + (mm[0] - p0[0]) * q; y = p0[1] + (mm[1] - p0[1]) * q - 130 * math.sin(math.pi * q)
    b = 0 if t < g + .69 else 1 if t < g + .86 else 2
    return (x, y), 1 - .12 * q, -.35 * q, b, b < 2
def draw_slice(c, x, y, s, rot, bite):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    def shape():
        c.new_path(); c.move_to(-40, 36); c.line_to(-36, -14); c.curve_to(-46, -46, 46, -46, 36, -14); c.line_to(40, 36); c.close_path()
    shape(); fill(c, "#8A4B22"); c.save(); c.translate(0, 3); c.scale(.86, .82); shape(); c.restore(); fill(c, "#F6CF7A")
    for px, py, col in ((-16, 8, "#5B2C5E"), (10, -8, "#E07A2B"), (18, 16, "#5B2C5E"), (-6, -16, "#4E9A4A"), (-2, 22, "#E07A2B")): circ(c, px, py, 5.5); fill(c, col)
    c.restore()
def slice_layer(c, st):
    (x, y), s, r, b, vis = st
    if not vis: return
    if b == 0: draw_slice(c, x, y, s, r, 0); return
    c.push_group(); draw_slice(c, x, y, s, r, 0); c.set_operator(cairo.OPERATOR_CLEAR)
    for dx, dy in ((-40, -26), (-34, 4), (-28, 32), (-14, -34)): circ(c, x + dx, y + dy, 24); c.fill()
    c.set_operator(cairo.OPERATOR_OVER); c.pop_group_to_source(); c.paint()
def hands(t):
    b = body(t); sr = to_world((342, 280), b); sl = to_world((58, 280), b)
    hang_r = (sr[0] + 42, sr[1] + 118 + 4 * math.sin(t * 2.4)); hang_l = (sl[0] - 42, sl[1] + 118 + 4 * math.sin(t * 2.4 + .3))
    R, L = hang_r, hang_l
    mix = lambda a, c, k: (a[0] + (c[0] - a[0]) * k, a[1] + (c[1] - a[1]) * k)
    for k, g in enumerate(GRAB):
        if g - .02 <= t < g + 1.15:
            gp = (SL[k][0] - 30, SL[k][1] + 14)
            if t < g + .3: q = eio(prog(t, g, .3)); R = mix(hang_r, gp, q); R = (R[0], R[1] - 60 * math.sin(math.pi * q))
            elif t < g + .88: st = slice_state(k, t); R = (st[0][0] - 30 + 60 * eio(prog(t, g + .3, .36)), st[0][1] + 14 + 10 * prog(t, g + .3, .36))
            else:
                st = slice_state(k, g + .879); R = mix((st[0][0] + 30, st[0][1] + 24), hang_r, eio(prog(t, g + .88, .27)))
    # "burp": mano davanti alla bocca; poi si accarezza la pancia e saluta
    m = to_world((248, 272), b); k = eio(prog(t, 5.12, .22)) * (1 - eio(prog(t, 5.85, .3))); R = mix(R, m, k)
    k = eio(prog(t, 5.95, .35)); up = (sr[0] + 95 + 34 * math.sin((t - 6) * 9.5), sr[1] - 190); R = mix(R, up, k)
    bel = to_world((150 + 26 * math.cos((t - 5.6) * 6.5), 352 + 14 * math.sin((t - 5.6) * 6.5)), b); L = mix(L, bel, eio(prog(t, 5.6, .35)))
    return sl, sr, L, R
def arm(c, s, h, side):
    mx, my = (s[0] + h[0]) / 2, (s[1] + h[1]) / 2; d = math.hypot(h[0] - s[0], h[1] - s[1]); bend = max(12, 95 - d * .32)
    c.new_path(); c.move_to(*s); q = (mx + side * bend, my + bend * .55); c.curve_to(s[0] + (q[0] - s[0]) * .67, s[1] + (q[1] - s[1]) * .67, h[0] + (q[0] - h[0]) * .67, h[1] + (q[1] - h[1]) * .67, *h)
    stroke(c, LIMED, 27); circ(c, *h, 23); fill(c, LIME)
def face(c, t):
    e = "fame"
    for g in GRAB:
        if g + .66 <= t < g + 1.05: e = "mastica"
    if 4.5 <= t < BURP: e = "pieno"
    if BURP <= t < 5.3: e = "burp"
    if 5.3 <= t < 5.85: e = "imbarazzo"
    if t >= 5.85: e = "felice"
    blink = any(a <= t < a + .12 for a in (.75, 2.2, 3.4)); 
    lx = ly = 0; k = 1 - eio(prog(t, 4.35, .2)); lx, ly = 13 * k * eio(prog(t, .25, .2)), 4 * k * eio(prog(t, .25, .2))
    for g in GRAB: q = eio(prog(t, g + .32, .3)) - eio(prog(t, g + .95, .2)); lx -= 11 * q; ly += 5 * q
    if e == "imbarazzo": lx, ly = -12, 5
    def arcs(y=221, flip=1, w=9, h=24):
        for x in (166, 234): c.new_path(); c.move_to(x - 16, y); c.curve_to(x - 8, y - h * flip, x + 8, y - h * flip, x + 16, y); stroke(c, FACE, w)
    if e in ("fame", "imbarazzo"):
        for x in (166, 234):
            if blink: c.new_path(); c.move_to(x - 13, 217); c.line_to(x + 13, 217); stroke(c, FACE, 8)
            else: rrect(c, x - 13 + lx, 192 + ly, 26, 46, 13); fill(c, FACE)
        if e == "fame": c.new_path(); c.move_to(180 + lx * .4, 254); c.curve_to(190, 270, 212, 270, 220 + lx * .4, 254); stroke(c, LIME, 7)
        else:
            c.new_path(); c.move_to(188, 262); c.curve_to(195, 254, 205, 268, 212, 260); stroke(c, LIME, 6)
    elif e == "mastica": arcs(); o = abs(math.sin((t * 1000 % 100000) / 1000 * 17)); ell(c, 200, 258, 15, 5 + 7 * o); fill(c, LIME)
    elif e == "pieno":
        for x, s in ((166, 1), (234, -1)): c.new_path(); c.move_to(x - s * 14, 202); c.line_to(x + s * 11, 215); c.line_to(x - s * 14, 228); stroke(c, FACE, 8)
        c.new_path(); c.move_to(184, 260); c.line_to(192, 255); c.line_to(200, 261); c.line_to(208, 255); c.line_to(216, 260); stroke(c, LIME, 6)
    elif e == "burp":
        for x in (166, 234): circ(c, x, 211, 17); fill(c, FACE)
        ell(c, 200, 260, 15, 17); fill(c, LIME)
    else: arcs(); c.new_path(); c.move_to(177, 246); c.curve_to(188, 268, 212, 268, 223, 246); stroke(c, LIME, 8)
    a = eio(prog(t, 5.25, .2)) * (1 - .55 * eio(prog(t, 6.2, .5)))
    if a > 0:
        for x in (128, 272): ell(c, x, 243, 15, 9); fill(c, "#FF7A8A", .75 * a)
def static_bg():
    s, c = new(); c.set_source_rgb(*rgb(DARK)); c.paint()
    g = cairo.RadialGradient(560, 1080, 60, 560, 1080, 900); g.add_color_stop_rgba(0, 1, .72, .35, .24); g.add_color_stop_rgba(.5, .8, .4, .3, .09); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.paint()
    # finestra con la notte
    rrect(c, 395, 700, 300, 330, 22); fill(c, "#2A303B"); rrect(c, 411, 716, 268, 298, 12); fill(c, "#16223A")
    circ(c, 610, 780, 26); fill(c, "#F4EFC8"); ell(c, 480, 1030, 130, 60); c.save(); rrect(c, 411, 716, 268, 298, 12); c.clip(); ell(c, 480, 1025, 170, 70); fill(c, "#C9D6EA"); ell(c, 660, 1040, 130, 70); fill(c, "#AEBFD8"); c.restore()
    c.rectangle(540, 716, 10, 298); fill(c, "#2A303B"); c.rectangle(411, 858, 268, 10); fill(c, "#2A303B")
    # pavimento e tappeto
    c.rectangle(0, 1440, W, H - 1440); fill(c, "#191D26"); ell(c, 540, 1545, 470, 78); fill(c, "#5A1F2A"); ell(c, 540, 1545, 425, 62); fill(c, "#7A2A36")
    # albero
    for y0, hw, col in ((1100, 150, "#1E7846"), (980, 120, "#165C36"), (880, 88, "#1E7846")):
        c.new_path(); c.move_to(80, y0 - 60); c.line_to(80 - hw, y0 + 190); c.line_to(80 + hw, y0 + 190); c.close_path(); fill(c, col)
    c.rectangle(62, 1290, 36, 160); fill(c, "#6E4628")
    # tavolo e piatto
    ell(c, 795, 1500, 215, 26); fill(c, "#000000", .3)
    for x in (640, 930): rrect(c, x, 1280, 24, 215, 8); fill(c, "#6B4226")
    rrect(c, 600, 1255, 390, 38, 14); fill(c, "#8A5A3C"); rrect(c, 600, 1255, 390, 12, 6); fill(c, "#A87048")
    ell(c, 792, 1245, 150, 17); fill(c, "#DfE4EC"); ell(c, 792, 1240, 128, 10); fill(c, "#B9C2CF")
    gift(c, 1010, 1520, 120, 96, "#2E7FB8", GOLD); return s
BGS = None
CR = [(k, random.Random(k * 7 + j).uniform(-190, 190), random.Random(k * 5 + j).uniform(-330, -120), random.Random(k + j * 3).uniform(4, 8)) for k in range(6) for j in range(7)]
def star(c, x, y, r):
    c.new_path()
    for i in range(10): a = -math.pi / 2 + i * math.pi / 5; q = r if i % 2 == 0 else r * .45; c.line_to(x + q * math.cos(a), y + q * math.sin(a))
    c.close_path(); fill(c, GOLD)
def story(t):
    global BGS
    if BGS is None: BGS = static_bg()
    s, c = new(); c.set_source_surface(BGS); c.paint()
    r2 = random.Random(5)
    c.save(); rrect(c, 411, 716, 268, 298, 12); c.clip()
    for _ in range(26): x, y, sp, ph = r2.uniform(411, 679), r2.uniform(0, 298), r2.uniform(28, 60), r2.uniform(0, 6); circ(c, x + 6 * math.sin(t * 1.4 + ph), 716 + (y + sp * t) % 298, r2.uniform(2, 4)); fill(c, "#FFFFFF", .85)
    c.restore(); c.rectangle(540, 716, 10, 298); fill(c, "#2A303B"); c.rectangle(411, 858, 268, 10); fill(c, "#2A303B")
    for k in range(16):
        v = (k + .5) / 16; x = 80 + (.8 * math.sin(k * 2.4)) * (20 + 105 * v); y = 860 + 400 * v; b = .35 + .65 * (.5 + .5 * math.sin(t * 3 + k * 1.7)); circ(c, x, y, 15); fill(c, BULBS[k % 5], .2 * b); circ(c, x, y, 8); fill(c, BULBS[k % 5], b)
    star(c, 80, 815, 34); garland(c, t, 60, 26)
    b = body(t); cx, lift, sx, sy, rot = b
    ell(c, cx, FEET + 4, 190 * sx * (1 - lift / 200), 24 * (1 - lift / 200)); fill(c, "#000000", .38)
    for k in (1, 2, 0):
        if t < GRAB[k] + .3: slice_layer(c, slice_state(k, t))
    sl, sr, L, R = hands(t)
    # Pix
    c.save(); c.translate(cx, FEET - lift)
    for x in (150, 250): ell(c, (x - 200) * PS * sx, -13 * PS, 30 * PS, 14 * PS); fill(c, LIMED)
    c.rotate(rot); c.scale(PS * sx, PS * sy); c.translate(-200, -418)
    c.new_path(); c.move_to(200, 50); c.curve_to(320, 50, 350, 150, 350, 250); c.curve_to(350, 350, 290, 400, 200, 400); c.curve_to(110, 400, 50, 350, 50, 250); c.curve_to(50, 150, 80, 50, 200, 50); fill(c, LIME)
    c.new_path(); c.move_to(120, 110); c.curve_to(140, 90, 160, 79, 185, 78); stroke(c, "#F4FFC9", 12)
    rrect(c, 95, 160, 210, 130, 65); fill(c, DARK); face(c, t); scarf(c, t, -rot * 1.5 + settle(t, BURP, .3, 2.2, 3)); c.restore()
    arm(c, sl, L, -1)
    for k in range(3):
        if t >= GRAB[k] + .3: slice_layer(c, slice_state(k, t))
    arm(c, sr, R, 1)
    # briciole
    for k, vx, vy, r in CR:
        t0 = GRAB[k // 2] + (.69 if k % 2 == 0 else .86); a = t - t0
        if 0 <= a < .75:
            m = to_world(MOUTH, body(t0)); y = m[1] + vy * a + 950 * a * a; circ(c, m[0] + 20 + vx * a, y, r); fill(c, "#F6CF7A", 1 - prog(a, .5, .25))
    # onda del "burp"
    a = t - BURP
    if 0 <= a < .5:
        m = to_world(MOUTH, b)
        for j in range(3): c.new_path(); c.arc(m[0] + 40, m[1], 40 + 260 * eo(a / .5) - j * 34 if 40 + 260 * eo(a / .5) - j * 34 > 5 else 5, -.5, .5); stroke(c, CREAM, 7, .7 * (1 - a / .5))
    k = eo(prog(t, 5.25, .2)) * (1 - eio(prog(t, 5.9, .2)))
    f0 = to_bgr(s).copy()
    if k > .01:
        c.save(); c.translate(600, 1010); c.scale(k, k); c.new_path(); rrect(c, -10, -62, 190, 100, 40); fill(c, CREAM); c.move_to(18, 30); c.line_to(-14, 68); c.line_to(62, 36); c.close_path(); fill(c, CREAM)
        c.select_font_face("Inter Display", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(54); e = c.text_extents("Ops!"); c.move_to(85 - e[2] / 2 - e[0], 7); c.set_source_rgb(*rgb(DARK)); c.show_text("Ops!"); c.restore(); f0 = to_bgr(s).copy()
    o = 1 - prog(t, 4.9, .25)
    T, Bd, Sm = font("InterDisplay-Bold", 88), font("Inter-Medium", 48), font("Inter-SemiBold", 40)
    if t < 5.3:
        f0 = text(f0, 330, "A Santo Stefano", T, FACE, eo(prog(t, .1, .35)) * o, 24 * (1 - eo(prog(t, .1, .35))))
        f0 = text(f0, 434, "gli avanzi non avanzano", font("InterDisplay-Bold", 80), LIME, eo(prog(t, .35, .35)) * o, 24 * (1 - eo(prog(t, .35, .35))))
    if t > 5.6:
        p = prog(t, 5.7, .35); sc = 1 + .12 * math.sin(math.pi * p) - .3 * (1 - eo(p))
        f0 = text(f0, 290, "Buon", font("InterDisplay-Bold", 120), FACE, eo(p), 0, sc); f0 = text(f0, 420, "Santo Stefano!", font("InterDisplay-Bold", 134), LIME, eo(p), 0, sc)
        f0 = text(f0, 598, "da Pix, pieno come un uovo", Bd, "#C9CDD5", eo(prog(t, 6.15, .35)))
    return text(f0, 1700, "@ia.inpratica", Sm, "#A9AFBB")

# ================= AUDIO =================
SR = 44100
def sfx(dur):
    a = np.zeros(int(SR * dur)); r = np.random.default_rng(3)
    def add(t0, x, g): i = int(t0 * SR); n = min(len(x), len(a) - i); a[i:i + n] += g * x[:n]
    tt = lambda d: np.arange(int(SR * d)) / SR
    for g in GRAB:
        x = tt(.16); add(g + .28, np.sin(2 * np.pi * (420 + 900 * x) * x) * np.exp(-26 * x), .22)
        for o in (.69, .86):
            x = tt(.13); n = r.standard_normal(len(x)); n = np.convolve(n, np.ones(7) / 7, 'same'); add(g + o, n * np.exp(-34 * x) * (1 + np.sin(2 * np.pi * 45 * x)), .5)
    x = tt(.34); f = 125 - 90 * x; add(BURP, np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * .5 * np.sin(np.pi * np.minimum(1, x / .34)) * (1 + .4 * np.sin(2 * np.pi * 27 * x)) * .6, .22)
    for k, fr in enumerate((1047, 1319, 1568, 2093)): x = tt(.9); add(5.7 + .08 * k, np.sin(2 * np.pi * fr * x) * np.exp(-5 * x) + .3 * np.sin(2 * np.pi * fr * 2.76 * x) * np.exp(-9 * x), .1)
    a = np.convolve(a, np.ones(3) / 3, 'same')
    with wave.open("/tmp/ss_sfx.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(a, -1, 1) * 32000).astype(np.int16).tobytes())
def enc(cmd): return subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + cmd, stdin=subprocess.PIPE)

# ================= REEL =================
LB = np.array([0x3A, 0xFF, 0xD4], np.int16)
def find(frame, y0):
    lo = np.clip(LB - 26, 0, 255).astype(np.uint8); hi = np.clip(LB + 26, 0, 255).astype(np.uint8)
    m = cv2.inRange(frame[y0:1620], lo, hi); n, lab, st, _ = cv2.connectedComponentsWithStats(m); best = None
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if a > 9000 and w > 150 and (h > .85 * w or y + y0 < 3) and (best is None or a > best[-1]) and a / (w * h) > .3: best = (x, y + y0, w, h, i, a)
    if best is None: return None
    x, y, w, h, i, _ = best; mm = (lab == i).astype(np.uint8); cs, _ = cv2.findContours(mm, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); ct = max(cs, key=cv2.contourArea)
    M = cv2.moments(ct); ang = 0.
    d = M["mu02"] - M["mu20"]; 
    if abs(h / w - 1) > .05 and d > 0: ang = -.5 * math.atan2(2 * M["mu11"], d)
    return x, y, w, h, ang if abs(ang) < .3 else 0
def deco_track(src):
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE); out = []; i = 0
    while True:
        raw = p.stdout.read(W * H * 3)
        if len(raw) < W * H * 3: break
        out.append(find(np.frombuffer(raw, np.uint8).reshape(H, W, 3), 0 if i < 60 else 900)); i += 1
    return out
def deco(frame, t, q, prevv):
    s, c = new(); snow(c, t, .42)
    if 1.2 < t: 
        k = eo(prog(t, 1.2, .5)); y = 1492 + 260 * (1 - k)
        gift(c, 150, y, 130, 104, RED, GOLD); gift(c, 245, y + 14, 86, 70, "#2E7FB8", CREAM); gift(c, 925, y, 124, 118, "#1E7846", GOLD); gift(c, 836, y + 14, 80, 62, "#8E4FC0", CREAM)
    garland(c, t)
    if q:
        x, y, w, h, ang = q; bot = y + h
        c.save(); c.translate(x + w / 2, bot); c.rotate(ang * .0); hh = h if y > 2 else w * 350 / 300
        c.scale(w / 300, hh / 350); c.translate(-200, -400); scarf(c, t, prevv); c.restore()
    return over(frame, s)

if __name__ == "__main__":
    mode = sys.argv[1]
    if "--prev" in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index("--prev") + 1:]]
        cv2.imwrite("/tmp/k/prev.png", np.hstack([cv2.resize(story(t), (360, 640), interpolation=cv2.INTER_AREA) for t in ts])); sys.exit()
    if mode == "storia":
        sfx(DUR); p = enc(["-ss", "2", "-t", str(DUR), "-i", REPO + "/musica/pix-lofi.mp3", "-i", "/tmp/ss_sfx.wav", "-filter_complex",
             f"[1:a]volume=0.5,afade=t=in:d=0.4,afade=t=out:st={DUR-1}:d=1[m];[m][2:a]amix=inputs=2:normalize=0,alimiter=limit=0.89[a]", "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-t", str(DUR), "-movflags", "+faststart", sys.argv[2]])
        for i in range(int(DUR * FPS)): p.stdin.write(story(i / FPS).tobytes())
        p.stdin.close(); assert p.wait() == 0
    else:
        src, dst = sys.argv[2:4]; tr = deco_track(src); print("fotogrammi", len(tr), "senza Pix:", [i for i, q in enumerate(tr) if q is None])
        d = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
        p = enc(["-i", src, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", dst])
        sw = 0.; v = 0.
        for i, q in enumerate(tr):
            f = np.frombuffer(d.stdout.read(W * H * 3), np.uint8).reshape(H, W, 3)
            a = tr[i - 1] if i else None
            dy = (q[1] + q[3] - a[1] - a[3]) if q and a else 0
            v += (-sw * 90 - v * 9 + max(-40, min(40, dy)) * .9) / FPS; sw += v / FPS   # la coda reagisce ai salti
            p.stdin.write(deco(f, i / FPS, q, max(-.5, min(.5, sw * 2.2))).tobytes())
        p.stdin.close(); assert p.wait() == 0
