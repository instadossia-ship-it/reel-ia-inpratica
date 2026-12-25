import sys, math, subprocess, os, random
sys.path.insert(0, "/home/claude/gen")
from reel import W, H, BG, CARD, LINE, TXT, SOFT, MUTED, LIME, ORANGE, TITLE, SEMI, BODY, text_c, prog, clamp
from PIL import Image, ImageDraw
import reel0b as P
from backstage import arm, body_geom, BLUE

FPS, DUR = 30, 15.0
HANDLE = "@ia.in.pratica"
CX, FEET, PH = W / 2, 1460, 420

def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3

def scene_text(d, t):
    def block(t0, t1, lines):
        a = min(prog(t, t0, t0 + 0.4), 1 - prog(t, t1 - 0.35, t1))
        if a <= 0: return
        for y, s, f, c in lines: text_c(d, y, s, f, c, a=a)
    block(2.3, 5.6, [(430, "Ciao TikTok!", TITLE(130), LIME), (600, "Sono Pix.", TITLE(84), TXT)])
    block(5.6, 9.0, [(420, "Da oggi sono", TITLE(92), TXT), (530, "sbarcato qui!", TITLE(92), LIME),
                     (680, "Spiego l'intelligenza artificiale", BODY(46), SOFT)])
    block(9.0, 12.2, [(400, "Ogni giorno", TITLE(88), TXT), (505, "alle 13:10", TITLE(88), LIME),
                      (650, "un concetto avanzato di IA", BODY(48), SOFT), (715, "spiegato in parole semplici", BODY(48), SOFT)])
    a = prog(t, 12.2, 12.6)
    if a > 0:
        text_c(d, 400, "Seguimi e scrivi", TITLE(84), TXT, a=a)
        text_c(d, 500, "le tue domande", TITLE(84), TXT, a=a)
        text_c(d, 600, "nei commenti!", TITLE(84), LIME, a=a)
        text_c(d, 760, HANDLE, TITLE(70), LIME, a=prog(t, 12.8, 13.2))

def parachute(d, x, ytop, a):
    if a <= 0: return
    c = tuple(int(BG[i] + (ORANGE[i] - BG[i]) * a) for i in range(3))
    w = 360
    d.pieslice((x - w / 2, ytop - 170, x + w / 2, ytop + 170), 180, 360, fill=c)
    for k in range(-2, 3):
        d.line((x + k * w / 5, ytop, x + k * 75, ytop + 220), fill=c, width=4)

def frame(t):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    # landing: descend 0-2.0 with parachute, bounce, chute flies off
    if t < 2.0:
        p = ease_out(t / 2.0); lift = (1 - p) * 1300; sway = math.sin(t * 3) * 0.06 * (1 - p)
    else:
        lift = abs(math.sin((t - 2.0) * 9)) * 50 * clamp(1 - (t - 2.0) / 0.6); sway = 0
    if t >= 12.4: lift = abs(math.sin((t - 12.4) * 6.5)) * 60
    expr = "sorpreso" if t < 2.2 else ("felice" if t < 9 or t > 12.2 else "neutro")
    w, h, top = body_geom(CX, FEET, PH, lift)
    chute_y = top - 200 if t < 2.0 else top - 200 - (t - 2.0) ** 2 * 900
    parachute(d, CX + (0 if t < 2 else (t - 2) * 300), chute_y, 1.0 if t < 2.0 else clamp(1 - (t - 2.0) / 0.9))
    scene_text(d, t)
    P.pix(im, CX, FEET, PH, expr, sway, lift, P.blink_at(t, [4.2, 7.4, 10.6]))
    sy = top + h * 0.56; xl, xr = CX - w * 0.42, CX + w * 0.42
    if t < 2.0:
        arm(d, xl, sy, CX - 150, top + 20); arm(d, xr, sy, CX + 150, top + 20)   # holding the strings
    elif t < 5.6 or t >= 12.2:
        wv = math.sin(t * 12) * 50
        arm(d, xl, sy, xl - 60, sy + 120); arm(d, xr, sy, xr + 110 + wv * 0.3, sy - 190 + wv)  # waving
    else:
        arm(d, xl, sy, xl - 50, sy + 130); arm(d, xr, sy, xr + 50, sy + 130)
    # landing dust
    if 2.0 <= t < 2.8:
        k = (t - 2.0) / 0.8
        for s in (-1, 1):
            for j in range(3):
                x = CX + s * (150 + k * 220 + j * 40); y = FEET + 10 - j * 18
                r = (1 - k) * (22 - j * 5)
                c = tuple(int(BG[i] + (MUTED[i] - BG[i]) * (1 - k)) for i in range(3))
                if r > 0: d.ellipse((x - r, y - r, x + r, y + r), fill=c)
    # confetti at the end
    if t >= 12.4:
        rnd = random.Random(5)
        for k in range(36):
            x0 = rnd.uniform(60, W - 60); sp = rnd.uniform(300, 600); c = [LIME, ORANGE, BLUE, TXT][k % 4]
            y = 880 + (t - 12.4) * sp - 300 * rnd.random(); x = x0 + 30 * math.sin(t * 4 + k)
            if 880 < y < 1560: d.rectangle((x, y, x + 14, y + 24), fill=c)
    text_c(d, 1600, HANDLE, SEMI(40), MUTED)
    return im

if __name__ == "__main__":
    if "--prev" in sys.argv:
        m = Image.new("RGB", (360 * 6, 640))
        for i, t in enumerate([1.0, 3.5, 7.0, 10.5, 13.5, 14.5]): m.paste(frame(t).resize((360, 640)), (i * 360, 0))
        m.save("/home/claude/prev13.png"); sys.exit()
    out = "/home/claude/reel-ia-inpratica/video_tiktok/00-ciao-tiktok.mp4"; os.makedirs(os.path.dirname(out), exist_ok=True)
    tmp = "/home/claude/tt/hello.tmp.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-i", "/home/claude/reel-ia-inpratica/musica/pix-lofi.mp3",
           "-af", f"atrim=0:{DUR},afade=t=out:st={DUR-1.5}:d=1.5,loudnorm=I=-16:TP=-1.5", "-ar", "44100",
           "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
           "-shortest", "-movflags", "+faststart", tmp]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): pr.stdin.write(frame(i / FPS).tobytes())
    pr.stdin.close(); assert pr.wait() == 0
    os.replace(tmp, out); print("ok")
