"""Storia di mezzanotte 2027: Pix (stile attuale) conta alla rovescia, festeggia, glitch, flash, Pix 3D.
Uso: python3 capodanno_storia.py [--prev] """
import sys, math, os, random, subprocess, wave
sys.path.insert(0, "/home/claude/gen")
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
from reel import W, H, BG, TXT, SOFT, MUTED, LIME, ORANGE, TITLE, SEMI, BODY, text_c, prog, clamp
import reel0b as P
from backstage import arm, body_geom, BLUE

FPS = 30; T2D = 5.6; T3D = 10.4; DUR = T2D + T3D
CAP = "/home/claude/pix3d/cap3d"
OUT = "/home/claude/reel-ia-inpratica/storie/2027-01-01-mezzanotte.mp4"
def nun(s, w=900):
    f = ImageFont.truetype("/home/claude/fonts/Nunito.ttf", s); f.set_variation_by_axes([w]); return f
eo = lambda p: 1 - (1 - p) ** 3
def settle(t, stop, amp, freq=2.5, damp=5):
    return 0 if t < stop else amp * math.exp(-damp * (t - stop)) * math.sin(2 * math.pi * freq * (t - stop))
COLS = [(255, 90, 90), (255, 210, 60), (90, 200, 255), (212, 255, 58), (255, 140, 220)]
rnd = random.Random(11)
CONF = [(rnd.uniform(0, W), rnd.uniform(-400, 0), rnd.uniform(300, 650), rnd.uniform(0, 6.28), COLS[k % 5]) for k in range(70)]
BURSTS = [(260, 520, 2.75, COLS[0]), (820, 430, 2.95, COLS[1]), (540, 330, 3.25, COLS[2]), (180, 300, 3.55, COLS[3]), (900, 650, 3.8, COLS[4])]

def confetti(d, t, t0, y_max=H):
    if t < t0: return
    a = t - t0
    for x0, y0, sp, ph, c in CONF:
        y = y0 + a * sp; x = x0 + 40 * math.sin(a * 3 + ph)
        if -30 < y < y_max:
            w = 10 + 8 * abs(math.sin(a * 6 + ph)); d.rectangle((x, y, x + w, y + 22), fill=c)

def burst(d, x, y, t, t0, col):
    a = t - t0
    if not (0 <= a < 1.5): return
    r = 230 * eo(min(1, a / 0.8)); fade = max(0.0, 1 - a / 1.5)
    c = tuple(int(BG[i] + (col[i] - BG[i]) * fade) for i in range(3))
    for k in range(24):
        ang = k * math.pi / 12
        x1, y1 = x + r * math.cos(ang), y + r * math.sin(ang) + 50 * a * a
        x0, y0 = x + 0.65 * r * math.cos(ang), y + 0.65 * r * math.sin(ang) + 50 * a * a
        d.line([(x0, y0), (x1, y1)], fill=c, width=7); d.ellipse((x1 - 7, y1 - 7, x1 + 7, y1 + 7), fill=c)

def party_hat(d, cx, top, w, tilt):
    # cone on the head, slightly tilted; tilt in radians
    bx, by = cx + w * 0.10, top + w * 0.08
    tip = (bx + math.sin(tilt) * w * 0.75, by - math.cos(tilt) * w * 0.75)
    l = (bx - w * 0.22 * math.cos(tilt), by - w * 0.22 * math.sin(tilt)); r = (bx + w * 0.22 * math.cos(tilt), by + w * 0.22 * math.sin(tilt))
    d.polygon([l, r, tip], fill=(255, 90, 138))
    for k in (0.33, 0.66):
        p1 = (l[0] + (tip[0] - l[0]) * k, l[1] + (tip[1] - l[1]) * k); p2 = (r[0] + (tip[0] - r[0]) * k, r[1] + (tip[1] - r[1]) * k)
        d.line([p1, p2], fill=(255, 210, 60), width=8)
    d.ellipse((tip[0] - 16, tip[1] - 16, tip[0] + 16, tip[1] + 16), fill=(255, 210, 60))

def frame2d(t):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for x, y, t0, c in BURSTS: burst(d, x, y, t, t0, c)
    cx, feet, ph = W / 2, 1470, 400
    # countdown
    if t < 2.7:
        n = 3 - int(t / 0.9); a = (t % 0.9) / 0.9
        sc = 0.6 + 0.4 * eo(min(1, a / 0.35)); alpha = 1 - max(0, (a - 0.75) / 0.25)
        f = nun(int(420 * sc)); s = str(n); w = d.textlength(s, font=f)
        text_c(d, 230, "Mancano...", SEMI(54), SOFT)
        d.text(((W - w) / 2, 560 - 210 * sc), s, font=f, fill=tuple(int(BG[i] + (LIME[i] - BG[i]) * alpha) for i in range(3)))
        lift = 0; expr = "neutro"
        sq = 0.04 * math.sin(t * 2 * math.pi / 0.9)  # breathing with the beat
    else:
        k = clamp((t - 2.7) / 0.35)
        f = nun(int(230 * (0.7 + 0.3 * eo(k))))
        s = "2027!"; w = d.textlength(s, font=f)
        d.text(((W - w) / 2, 330), s, font=f, fill=LIME)
        text_c(d, 610, "Buon anno!", TITLE(84), TXT, a=prog(t, 3.0, 3.3))
        expr = "felice"; sq = 0
        lift = 0
        if 2.7 <= t < 3.3: kk = (t - 2.7) / 0.6; lift = 150 * 4 * kk * (1 - kk)
        elif t >= 3.3: lift = abs(math.sin((t - 3.3) * 6)) * 35
    # glitch phase: Pix surprised
    if t >= 4.25: expr = "sorpreso"
    blink = P.blink_at(t, [1.3, 3.9])
    P.pix(im, cx, feet, ph, expr, 0, lift, blink)
    w_, h_, top = body_geom(cx, feet, ph, lift)
    sy = top + h_ * 0.56; xl, xr = cx - w_ * 0.42, cx + w_ * 0.42
    if 2.7 <= t < 4.25:
        wv = math.sin(t * 12) * 35
        arm(d, xl, sy, xl - 110, sy - 200 + wv); arm(d, xr, sy, xr + 110, sy - 200 - wv)
    elif t >= 4.25:
        arm(d, xl, sy, xl - 40, top + h_ * 0.15); arm(d, xr, sy, xr + 40, top + h_ * 0.15)  # hands to the head
    else:
        arm(d, xl, sy, xl - 50, sy + 125); arm(d, xr, sy, xr + 50, sy + 125)
    party_hat(d, cx, top, w_, math.radians(12) + settle(t, 3.3, 0.35, 2, 4))
    confetti(d, t, 2.7)
    if t >= 4.25: text_c(d, 1580, "Ehi... cosa succede?!", TITLE(60), ORANGE, a=prog(t, 4.3, 4.5))
    text_c(d, 1720, "@ia.inpratica", SEMI(40), MUTED)
    a = np.array(im)
    # glitch 4.25 -> 5.4, growing
    if t >= 4.25:
        g = clamp((t - 4.25) / 1.1); r = random.Random(int(t * 30))
        sh = int(6 + 40 * g)
        a = np.dstack([np.roll(a[..., 0], sh, 1), a[..., 1], np.roll(a[..., 2], -sh, 1)])
        for _ in range(int(4 + 18 * g)):
            y = r.randrange(0, H - 60); hh = r.randrange(8, 60); dx = r.randrange(-int(120 * g) - 10, int(120 * g) + 10)
            a[y:y + hh] = np.roll(a[y:y + hh], dx, 1)
        a[::4] = (a[::4] * (1 - 0.25 * g)).astype(np.uint8)
        ox = int(r.uniform(-14, 14) * g); oy = int(r.uniform(-14, 14) * g)
        a = np.roll(np.roll(a, ox, 1), oy, 0)
    if t >= 5.25:
        wf = clamp((t - 5.25) / 0.35)
        a = (a * (1 - wf) + 255 * wf).astype(np.uint8)
    return a

def frame3d(i, t):
    p = f"{CAP}/{min(i, int(T3D * FPS) - 1):04d}.png"
    src = cv2.imread(p, cv2.IMREAD_COLOR)[..., ::-1]
    a = cv2.resize(src, (W, H), interpolation=cv2.INTER_LANCZOS4)
    a = cv2.addWeighted(a, 1.25, cv2.GaussianBlur(a, (0, 0), 2), -0.25, 0)  # light sharpen after upscale
    im = Image.fromarray(a); d = ImageDraw.Draw(im, "RGBA")
    def title(y, s, size, col, al):
        if al <= 0: return
        f = nun(size); w = d.textlength(s, font=f)
        d.text(((W - w) / 2 + 6, y + 9), s, font=f, fill=(0, 0, 0, int(150 * al)))
        d.text(((W - w) / 2, y), s, font=f, fill=col + (int(255 * al),))
    title(120, "Buon 2027!", 150, (212, 255, 58), prog(t, 0.45, 0.8))
    title(295, "Nuovo anno, nuovo Pix", 70, (255, 255, 255), prog(t, 1.4, 1.75))
    confetti(d, t, 1.7)
    d.text((W / 2 - d.textlength("@ia.inpratica", font=SEMI(40)) / 2, 1720), "@ia.inpratica", font=SEMI(40), fill=(220, 225, 235, 200))
    a = np.array(im.convert("RGB"))
    if t < 0.35:
        wf = 1 - clamp(t / 0.35); a = (a * (1 - wf) + 255 * wf).astype(np.uint8)
    return a

def frame(i):
    t = i / FPS
    return frame2d(t) if t < T2D else frame3d(i - int(T2D * FPS), t - T2D)

# ---------- audio ----------
SR = 44100
def tone(f, d, vol=0.3, decay=8):
    t = np.arange(int(SR * d)) / SR; return vol * np.sin(2 * np.pi * f * t) * np.exp(-decay * t)
def noise(d, vol, decay, lp=0.0, seed=0):
    r = np.random.default_rng(seed); n = r.normal(0, 1, int(SR * d))
    if lp: n = np.convolve(n, np.ones(int(lp)) / lp, "same")
    return vol * n * np.exp(-decay * np.arange(len(n)) / SR)
def place(buf, snd, t):
    i = int(t * SR); j = min(len(buf), i + len(snd)); buf[i:j] += snd[:j - i]
def audio(path):
    n = int(DUR * SR)
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", "/home/claude/reel-ia-inpratica/musica/pix-lofi.mp3", "-t", str(DUR),
                          "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout
    mus = np.frombuffer(raw, np.int16).astype(np.float32) / 32768; mus = np.pad(mus, (0, max(0, n - len(mus))))[:n]
    tt = np.arange(n) / SR
    duck = np.ones(n); duck[(tt > 4.25) & (tt < T2D)] = 0.15; duck[(tt > T2D + 5.8) & (tt < T2D + 6.0)] = 0.35; duck = np.convolve(duck, np.ones(2000) / 2000, "same")
    mix = mus * 0.55 * duck
    for k in range(3): place(mix, tone(880 if k < 2 else 1175, 0.18, 0.35, 10), k * 0.9)
    place(mix, noise(0.5, 0.5, 9, 6, 1) + tone(70, 0.5, 0.7, 7), 2.7)                     # big pop
    for x, y, t0, c in BURSTS: place(mix, noise(0.35, 0.25, 14, 0, int(t0 * 10)), t0)    # crackles
    g = noise(1.15, 0.22, 0, 0, 5); g = np.round(g * 6) / 6 * np.linspace(0.3, 1, len(g)); place(mix, g, 4.25)  # glitch
    sw = np.arange(int(SR * 0.6)) / SR; place(mix, 0.25 * np.sin(2 * np.pi * (300 + 1800 * sw / 0.6) * sw) * np.sin(np.pi * sw / 0.6), 5.05)  # whoosh
    place(mix, tone(110, 0.3, 0.6, 12), T2D + 0.25)   # 3D landing
    sb = np.arange(int(SR * 0.35)) / SR; place(mix, 0.3 * np.sin(2 * np.pi * (220 + 500 * sb) * sb) * np.exp(-5 * sb), T2D + 1.65)  # boing
    place(mix, tone(100, 0.3, 0.6, 12), T2D + 2.25)
    place(mix, noise(0.25, 0.08, 18, 4, 21), T2D + 4.95)                                    # popper pulled out
    sb = np.arange(int(SR * 0.4)) / SR; place(mix, 0.18 * np.sin(2 * np.pi * (500 + 700 * sb) * sb) * np.exp(-4 * sb), T2D + 5.35)  # cheeky blip (wink)
    place(mix, noise(0.6, 0.75, 10, 3, 31) + tone(60, 0.6, 0.8, 8), T2D + 6.0)            # POP!
    place(mix, noise(1.4, 0.12, 2.2, 0, 32), T2D + 6.02)                                     # confetti shimmer
    sw = np.arange(int(SR * 0.5)) / SR; place(mix, 0.2 * np.sin(2 * np.pi * (400 + 1400 * sw / 0.5) * sw) * np.sin(np.pi * sw / 0.5), T2D + 6.55)  # toss whoosh
    for k in range(1, 4): place(mix, tone(95, 0.18, 0.35, 16), T2D + 6.9 + 0.5 * k)       # dance steps
    sb = np.arange(int(SR * 0.35)) / SR; place(mix, 0.3 * np.sin(2 * np.pi * (220 + 500 * sb) * sb) * np.exp(-5 * sb), T2D + 9.0)  # final hop
    place(mix, tone(100, 0.3, 0.6, 12), T2D + 9.4)
    mix = np.clip(mix / max(1.0, np.abs(mix).max() / 0.89), -1, 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())

if __name__ == "__main__":
    if "--prev" in sys.argv:
        ts = [float(x) for x in sys.argv[2:]]
        m = Image.new("RGB", (360 * len(ts), 640))
        for k, t in enumerate(ts): m.paste(Image.fromarray(frame(int(t * FPS))).resize((360, 640)), (k * 360, 0))
        m.save("/home/claude/pix3d/cap_prev.jpg"); sys.exit()
    audio("/tmp/cap.wav")
    tmp = "/home/claude/pix3d/cap.tmp.mp4"
    enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-i", "/tmp/cap.wav", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p",
                            "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): enc.stdin.write(np.ascontiguousarray(frame(i)).tobytes())
    enc.stdin.close(); assert enc.wait() == 0
    os.replace(tmp, OUT); print("ok", OUT)
