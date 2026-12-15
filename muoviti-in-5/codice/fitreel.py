import sys, math, subprocess, os
sys.path.insert(0, "/home/claude/gen")
import veg
from playwright.sync_api import sync_playwright

W, H, FPS = 1080, 1920, 30
BG, INK, CORAL, TEAL, SOFT, YEL = "#FFF6EC", "#1B1B1F", "#FF5A36", "#139C8C", "#5A5650", "#FFD84A"
carrot_fn = veg.veggie("big")

def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def prog(t, a, b): return ease((t - a) / (b - a))
def lerp(a, b, k):
    if isinstance(a, tuple): return tuple(lerp(x, y, k) for x, y in zip(a, b))
    return a + (b - a) * k
def wave(t, period):  # 0..1..0 smooth
    return 0.5 - 0.5 * math.cos(2 * math.pi * t / period)

P = {
 "stand": (0, 0, (-22, -8), (22, 8), (-8, 0), (8, 0)),
 "flex":  (0, 0, (-95, -185), (95, 185), (-10, 0), (10, 0)),
 "cross": (0, 0, (-35, 60), (35, -60), (-8, 0), (8, 0)),
 "open":  (0, 0, (-100, -100), (100, 100), (-8, 0), (8, 0)),
 "sideL": (0, 16, (-195, -182), (30, 15), (-10, 0), (10, 0)),
 "sideR": (0, -16, (-30, -15), (195, 182), (-10, 0), (10, 0)),
 "up":    (0, 0, (-188, -180), (188, 180), (-8, 0), (8, 0)),
 "jack":  (0, 0, (-140, -155), (140, 155), (-24, -14), (24, 14)),
 "guardL":(0, 0, (-30, 165), (100, 95), (-12, -4), (12, 4)),
 "guardR":(0, 0, (-100, -95), (30, -165), (-12, -4), (12, 4)),
 "single":(0, 0, (-40, 55), (95, 180), (-10, 0), (10, 0)),
}
def carrot(pose, cx, feet, scale, lift=0, squash=0, tension=0.0):
    veg.TENSION[0] = tension
    veg.ALLP["_x"] = pose
    inner = "".join(carrot_fn("_x"))
    sx, sy = scale * (1 + squash * 0.6), scale * (1 - squash)
    # model coords: feet at y≈342 (shadow), centre x 150
    return (f'<ellipse cx="{cx}" cy="{feet}" rx="{95*scale*(1-min(lift,300)/600):.0f}" ry="{11*scale:.0f}" fill="#EADFD2"/>'
            f'<g transform="translate({cx} {feet - lift:.0f}) scale({sx:.3f} {sy:.3f}) translate(-150 -342)">{inner}</g>')

def text(x, y, s, size, col, a=1.0, dy=0, font="R", weight=None, anchor="middle"):
    if a <= 0.01: return ""
    fam = "R" if font == "R" else "I"
    w = f' font-weight="{weight}"' if weight else ""
    return f'<text x="{x}" y="{y + dy:.0f}" text-anchor="{anchor}" font-family="{fam}" font-size="{size}"{w} fill="{col}" opacity="{a:.3f}">{s}</text>'

def pill(cx, y, s, size, bg, fg, a=1.0, padx=44, h=None):
    if a <= 0.01: return ""
    h = h or int(size * 1.9); w = len(s) * size * 0.62 + 2 * padx
    return (f'<g opacity="{a:.3f}"><rect x="{cx - w/2:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h}" rx="{h/2:.0f}" fill="{bg}"/>'
            + text(cx, y + h * 0.66, s, size, fg, 1, font="R") + '</g>')

def frame(body):
    return f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg"><rect width="{W}" height="{H}" fill="{BG}"/>{body}' \
           + text(W/2, 1600, "@muoviti.in5", 38, SOFT, 1, font="I") + '</svg>'

def drop(t, t0=0.1, dur=0.5, top=900):
    if t < t0: return top + 500, 0
    u = (t - t0) / dur
    if u < 1: return top * (1 - u * u), -0.06 * u
    v = t - t0 - dur
    return max(0, math.sin(v * 9) * 50 * math.exp(-v * 5)) if v < 0.7 else 0, 0.2 * math.exp(-v * 7) * math.cos(v * 22)

def progress(i, n):
    seg, g = 150, 18; x0 = (W - (n * seg + (n - 1) * g)) / 2
    return "".join(f'<rect x="{x0 + k*(seg+g):.0f}" y="360" width="{seg}" height="14" rx="7" fill="{CORAL if k <= i else "#EADFD2"}"/>' for k in range(n))

def sparks(a):
    if a <= 0.01: return ""
    pts = [(300, 1050, -50, -35), (280, 1130, -65, 0), (300, 1210, -50, 35), (780, 1050, 50, -35), (800, 1130, 65, 0), (780, 1210, 50, 35)]
    return f'<g opacity="{a:.2f}">' + "".join(f'<path d="M{x} {y} l{dx} {dy}" stroke="{YEL}" stroke-width="16" stroke-linecap="round"/>' for x, y, dx, dy in pts) + '</g>'

FEET, SC = 1500, 1.45

# ---------------- WELCOME (16 s)
def welcome(t):
    b = []
    if t < 4.2:
        out = 1 - prog(t, 3.8, 4.2)
        lift, sq = drop(t)
        wave_a = 175 + 28 * math.sin(t * 9)
        hello = (0, 0, (-22, -8), (140, wave_a), (-8, 0), (8, 0))
        pose = P["stand"] if t < 1.0 else lerp(P["stand"], hello, prog(t, 1.0, 1.3))
        b.append(text(W/2, 560, "Ciao!", 120, CORAL, prog(t, 0.6, 1.0) * out, (1 - prog(t, .6, 1)) * 40))
        b.append(text(W/2, 700, "Sono Big Carrot", 110, INK, prog(t, 0.8, 1.2) * out, (1 - prog(t, .8, 1.2)) * 40))
        b.append(carrot(pose, W/2, FEET, SC, lift, sq, 0.3))
    elif t < 7.8:
        u = t - 4.2; out = 1 - prog(u, 3.2, 3.6)
        b.append(text(W/2, 560, "Qui ti alleni", 104, INK, prog(u, 0, .4) * out, (1 - prog(u, 0, .4)) * 40))
        b.append(text(W/2, 690, "in 5 minuti", 118, CORAL, prog(u, .2, .6) * out, (1 - prog(u, .2, .6)) * 40))
        b.append(text(W/2, 790, "al giorno.", 80, INK, prog(u, .4, .8) * out))
        k = wave(u, 0.8)   # jumping jacks
        b.append(carrot(lerp(P["stand"], P["jack"], k), W/2, FEET, SC, 40 * math.sin(math.pi * k), 0, 0.5 + 0.3 * k))
    elif t < 12.2:
        u = t - 7.8; out = 1 - prog(u, 4.0, 4.4)
        b.append(text(W/2, 470, "COSA TROVI QUI", 44, TEAL, prog(u, 0, .3) * out, weight=None))
        for i, (s, c) in enumerate([("Postura", CORAL), ("Mobilità", TEAL), ("Forma fisica", CORAL), ("Senza attrezzi", TEAL)]):
            a = prog(u, .3 + i * .45, .6 + i * .45) * out
            b.append(pill(W/2, 540 + i * 135, s, 56, c, "#FFFFFF", a))
        jab = "guardL" if (u % 0.9) < 0.45 else "guardR"   # shadow boxing
        k = min(1, (u % 0.45) / 0.15)
        b.append(carrot(lerp(P["stand"] if u < 0.3 else P["guardL" if jab == "guardR" else "guardR"], P[jab], k), W/2, FEET, 0.95, 0, 0, 0.8))
    else:
        u = t - 12.2
        b.append(text(W/2, 560, "Una nuova routine", 96, INK, prog(u, 0, .4), (1 - prog(u, 0, .4)) * 40))
        b.append(text(W/2, 680, "ogni giorno.", 110, CORAL, prog(u, .2, .6), (1 - prog(u, .2, .6)) * 40))
        b.append(pill(W/2, 760, "Segui @muoviti.in5", 54, TEAL, "#FFFFFF", prog(u, .7, 1.0)))
        hop = abs(math.sin(u * math.pi * 1.6)) * 45 if 1.0 < u < 3.2 else 0
        b.append(sparks(prog(u, 1, 1.3) * (0.6 + 0.4 * math.sin(t * 12))))
        pose = lerp(P["stand"], P["single"], prog(u, 0.3, 0.8))
        b.append(carrot(pose, W/2, FEET, SC, hop, 0.04 * math.sin(u * 10) if hop else 0, prog(u, .3, .8) * (0.8 + 0.2 * math.sin(u * 9))))
    return frame("".join(b))

# ---------------- EXERCISE REEL (26 s)
EX = [("1 · APERTURA DEL PETTO", "Apri le braccia e porta", "indietro le scapole", "10 volte"),
      ("2 · ALLUNGAMENTO LATERALE", "Braccio in alto, piegati", "piano di lato", "5 per lato"),
      ("3 · ALLUNGATI IN ALTO", "Braccia su, schiena lunga,", "respira a fondo", "20 secondi")]
def exercise_scene(i, u, dur):
    b = [progress(i, 3)]
    out = 1 - prog(u, dur - .3, dur)
    lab, l1, l2, chip = EX[i]
    b.append(text(W/2, 470, lab, 50, CORAL, prog(u, 0, .3) * out))
    b.append(text(W/2, 580, l1, 66, INK, prog(u, .2, .5) * out, font="R"))
    b.append(text(W/2, 660, l2, 66, INK, prog(u, .3, .6) * out, font="R"))
    b.append(pill(W/2, 710, chip, 50, TEAL, "#FFFFFF", prog(u, .6, .9) * out))
    if i == 0:
        k = wave(u, 2.0); ten = k
        pose = lerp(P["cross"], P["open"], k)
    elif i == 1:
        side = "sideL" if (u % 3.0) < 1.5 else "sideR"
        k = wave(u % 1.5, 1.5); ten = k * 0.8
        pose = lerp(P["stand"], P[side], k)
    else:
        k = prog(u, .5, 1.5); ten = k * (0.7 + 0.2 * math.sin(u * 2.2))
        pose = lerp(P["stand"], P["up"], k)
        pose = (pose[0], pose[1], pose[2], pose[3], pose[4], pose[5])
    breathe = 6 * math.sin(u * 2.2) if i == 2 and u > 1.5 else 0
    b.append(carrot(pose, W/2, FEET, 1.4, breathe, 0, ten))
    return b

def exercise(t):
    b = []
    if t < 3.6:
        out = 1 - prog(t, 3.3, 3.6)
        lift, sq = drop(t)
        b.append(text(W/2, 560, "Stai seduto", 112, INK, prog(t, .6, 1.0) * out, (1 - prog(t, .6, 1)) * 40))
        b.append(text(W/2, 690, "da ore?", 130, CORAL, prog(t, .8, 1.2) * out, (1 - prog(t, .8, 1.2)) * 40))
        b.append(text(W/2, 790, "3 esercizi per la schiena · 1 minuto", 46, SOFT, prog(t, 1.4, 1.8) * out, font="I"))
        b.append(carrot(P["stand"], W/2, FEET, SC, lift, sq))
    elif t < 21.6:
        u = t - 3.6; i = int(u // 6); b += exercise_scene(i, u - 6 * i, 6.0)
    else:
        u = t - 21.6
        b.append(text(W/2, 540, "Fallo ogni", 104, INK, prog(u, 0, .4), (1 - prog(u, 0, .4)) * 40))
        b.append(text(W/2, 670, "2 ore!", 130, CORAL, prog(u, .2, .6), (1 - prog(u, .2, .6)) * 40))
        b.append(text(W/2, 760, "Salvalo per non dimenticarlo", 48, SOFT, prog(u, .5, .9), font="I"))
        b.append(pill(W/2, 810, "Segui @muoviti.in5", 54, TEAL, "#FFFFFF", prog(u, .8, 1.1)))
        b.append(text(W/2, 1700, "Se senti dolore, fermati e chiedi a un professionista.", 30, SOFT, prog(u, .5, .9), font="I"))
        hop = abs(math.sin(u * math.pi * 1.6)) * 40 if 1.0 < u < 3.6 else 0
        b.append(sparks(prog(u, 1, 1.3) * (0.6 + 0.4 * math.sin(t * 12))))
        b.append(carrot(P["flex"], W/2, FEET, SC, hop, 0, 0.8 + 0.2 * math.sin(u * 9)))
    return frame("".join(b))

PAGE = """<html><head><style>
@font-face{font-family:R;src:url(rubik900.woff2)}
@font-face{font-family:I;font-weight:500;src:url(inter-latin-500-normal.woff2)}
body{margin:0}</style></head><body><div id=c></div>
<svg width=0 height=0><text font-family=R>a</text><text font-family=I>a</text></svg></body></html>"""

def render(fn, dur, out, stills=None):
    open("/home/claude/fitreel/page.html", "w").write(PAGE)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = b.new_page(viewport={"width": W, "height": H})
        pg.goto("file:///home/claude/fitreel/page.html"); pg.evaluate("document.fonts.load('100px R')"); pg.evaluate("document.fonts.load('100px I')"); pg.wait_for_timeout(300)
        if stills:
            from PIL import Image
            ims = []
            for t in stills:
                pg.evaluate("s=>document.getElementById('c').innerHTML=s", fn(t))
                pg.screenshot(path="/tmp/st.png"); ims.append(Image.open("/tmp/st.png").resize((270, 480)))
            m = Image.new("RGB", (270 * len(ims), 480)); [m.paste(im, (k * 270, 0)) for k, im in enumerate(ims)]; m.save(out); b.close(); return
        tmp = out + ".tmp.mp4"
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                               "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
        for i in range(int(dur * FPS)):
            pg.evaluate("s=>document.getElementById('c').innerHTML=s", fn(i / FPS))
            ff.stdin.write(pg.screenshot(type="jpeg", quality=92))
        ff.stdin.close(); ff.wait(); b.close(); os.replace(tmp, out)

if __name__ == "__main__":
    if sys.argv[1] == "stills":
        render(welcome, 0, "/home/claude/fitreel/st_welcome.png", [1.0, 2.5, 6.0, 10.0, 14.0])
        render(exercise, 0, "/home/claude/fitreel/st_ex.png", [2.0, 5.5, 12.0, 19.5, 23.5])
    else:
        render(welcome, 16.0, "/home/claude/fitreel/welcome_v.mp4")
        render(exercise, 25.6, "/home/claude/fitreel/exercise_v.mp4")
