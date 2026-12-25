import sys, math, random, subprocess, os
sys.path.insert(0, "/home/claude/gen")
import numpy as np
from reel import W, H, BG, TXT, SOFT, MUTED, LIME, TITLE, SEMI, BODY, text_c, prog, clamp
from PIL import Image, ImageDraw
import reel0b as P
from backstage import arm, body_geom
from natale import HAT, blend

FPS, DUR = 30, 8.0
OUT = "/home/claude/reel-ia-inpratica/storie/2026-12-25-buon-natale.mp4"
GREEN, GREEN2, TRUNK = (30, 120, 70), (22, 92, 54), (110, 70, 40)
RED, GOLD, WHITE = (214, 40, 46), (255, 205, 60), (250, 250, 246)
BULBS = [(255, 70, 70), (255, 210, 60), (90, 200, 255), (212, 255, 58), (255, 140, 220)]
rnd = random.Random(4)
FLAKES = [(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(3, 7), rnd.uniform(50, 120), rnd.uniform(0, 6.3)) for _ in range(80)]
LIGHTS = [(rnd.uniform(-1, 1), rnd.uniform(0.12, 0.95), k) for k in range(26)]
TX, TTOP, TBASE = 700, 800, 1420   # tree

def star(d, cx, cy, r, col):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=col)

def tree(d, t, lit):
    for k in range(3):
        y0 = TTOP + k * 170; y1 = y0 + 300; hw = 150 + k * 70
        d.polygon([(TX, y0), (TX - hw, y1), (TX + hw, y1)], fill=GREEN if k % 2 == 0 else GREEN2)
    d.rectangle((TX - 30, TBASE - 80, TX + 30, TBASE), fill=TRUNK)
    for u, v, k in LIGHTS:
        y = TTOP + 40 + v * (TBASE - 120 - TTOP - 40); half = 30 + (y - TTOP) * 0.40
        x = TX + u * half * 0.85
        on = lit and (int(t * 3) + k) % 3 != 0
        c = BULBS[k % 5] if on else tuple(int(c * 0.35) for c in BULBS[k % 5])
        r = 11 if on else 9
        d.ellipse((x - r, y - r, x + r, y + r), fill=c)

def gifts(d):
    for x, w, h, c in [(470, 120, 100, RED), (880, 140, 120, (90, 200, 255)), (1000, 90, 80, GOLD)]:
        d.rectangle((x - w / 2, TBASE - h, x + w / 2, TBASE), fill=c)
        d.rectangle((x - 9, TBASE - h, x + 9, TBASE), fill=WHITE)
        d.rectangle((x - w / 2, TBASE - h * 0.55 - 8, x + w / 2, TBASE - h * 0.55 + 8), fill=WHITE)

def frame(t):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    # snow on ground
    d.ellipse((-200, TBASE - 30, W + 200, TBASE + 260), fill=(34, 40, 52))
    lit = t >= 3.6
    tree(d, t, lit); gifts(d)
    # Pix carries the star then jumps to put it on top
    cx, feet, ph = 300, TBASE + 20, 360
    if t < 2.0:
        cx = 200 + t * 60; lift = abs(math.sin(t * 7)) * 22
    elif t < 3.5:
        k = (t - 2.0) / 1.5; cx = 320 + k * 60; lift = math.sin(k * math.pi) * 260
    else:
        k = clamp((t - 3.5) / 0.6); cx = 490 - k * 170; lift = abs(math.sin((t - 3.5) * 7)) * 50 * clamp(1 - (t - 4.6))
        if t > 5.2: lift = abs(math.sin((t - 5.2) * 5)) * 40
    expr = "felice" if t >= 3.6 or t < 1.2 else "sorpreso"
    P.pix(im, cx, feet, ph, expr, 0, lift, P.blink_at(t, [0.9, 6.2]))
    w, h, top = body_geom(cx, feet, ph, lift)
    sy = top + h * 0.56; xl, xr = cx - w * 0.42, cx + w * 0.42
    # star position
    if t < 3.45:
        hx, hy = xr + 70, sy - 140
        if t < 2.7:
            sx, sy_ = hx, hy
            arm(d, xl, sy, xl - 40, sy + 120); arm(d, xr, sy, hx - 10, hy + 20)
        else:  # thrown star flies to the top of the tree
            k = clamp((t - 2.7) / 0.75)
            sx = hx + (TX - hx) * k; sy_ = hy + (TTOP - 10 - hy) * k - math.sin(k * math.pi) * 260
            arm(d, xl, sy, xl - 60, sy + 110); arm(d, xr, sy, xr + 120, sy - 170)
        scol = GOLD
    else:
        sx, sy_ = TX, TTOP - 10; scol = (255, 230, 110)
        wv = math.sin(t * 11) * 40
        arm(d, xl, sy, xl - 100, sy - 190 + wv); arm(d, xr, sy, xr + 100, sy - 190 - wv)
    if lit:
        g = 1 + 0.15 * math.sin(t * 6); r = 95 * g
        glow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
        for k in range(5, 0, -1):
            gd.ellipse((sx - r * k / 2.2, sy_ - r * k / 2.2, sx + r * k / 2.2, sy_ + r * k / 2.2), fill=(255, 220, 90, int(16 * (6 - k))))
        im.paste(glow, (0, 0), glow); d = ImageDraw.Draw(im)
    star(d, sx, sy_, 62 if lit else 48, scol)
    # hat on Pix
    a = np.array(im); hw = int(w * 0.86)
    import cv2
    hat = cv2.resize(HAT, (hw, int(hw * 0.70)), interpolation=cv2.INTER_AREA)
    blend(a, hat, int(cx - hw / 2 + w * 0.03), int(top + h * 0.07 - hat.shape[0] * 0.62))
    im = Image.fromarray(a); d = ImageDraw.Draw(im)
    # snow
    for x0, y0, r, sp, ph_ in FLAKES:
        y = (y0 + sp * t) % H; x = x0 + 16 * math.sin(t * 1.2 + ph_)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(200, 206, 216))
    # text
    if t < 3.6:
        text_c(d, 300, "Pix ha un ultimo", TITLE(76), TXT, a=prog(t, 0.2, 0.6))
        text_c(d, 395, "lavoro da fare...", TITLE(76), TXT, a=prog(t, 0.2, 0.6))
    else:
        a2 = prog(t, 3.6, 4.0)
        text_c(d, 250, "Buon Natale!", TITLE(132), LIME, a=a2)
        text_c(d, 420, "da Pix e da @ia.inpratica", BODY(48), SOFT, a=prog(t, 4.0, 4.4))
        text_c(d, 500, "Grazie di essere qui 🎄".replace(" 🎄", ""), SEMI(46), TXT, a=prog(t, 4.4, 4.8))
    text_c(d, 1760, "@ia.inpratica", SEMI(40), MUTED)
    return im

if __name__ == "__main__":
    if "--prev" in sys.argv:
        m = Image.new("RGB", (360 * 5, 640))
        for i, t in enumerate([1.5, 2.6, 3.0, 3.3, 5.0]): m.paste(frame(t).resize((360, 640)), (i * 360, 0))
        m.save("/home/claude/xmas/story_prev.png"); sys.exit()
    tmp = "/home/claude/xmas/story.tmp.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-ss", "2", "-t", str(DUR), "-i", "/home/claude/reel-ia-inpratica/musica/pix-lofi.mp3",
           "-af", f"afade=t=in:d=0.4,afade=t=out:st={DUR-1}:d=1", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", tmp]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): pr.stdin.write(frame(i / FPS).tobytes())
    pr.stdin.close(); assert pr.wait() == 0
    os.replace(tmp, OUT); print("ok")
