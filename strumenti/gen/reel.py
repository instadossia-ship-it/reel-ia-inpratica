import subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
BG = (14, 17, 22); CARD = (26, 31, 40); LINE = (42, 48, 59)
TXT = (244, 244, 239); MUTED = (169, 175, 187); SOFT = (201, 205, 213)
LIME = (212, 255, 58); ORANGE = (255, 159, 107)
FD = "/usr/share/fonts/opentype/inter/"
def F(name, size): return ImageFont.truetype(FD + name, size)
TITLE = lambda s: F("InterDisplay-Bold.otf", s)
SEMI = lambda s: F("Inter-SemiBold.otf", s)
BODY = lambda s: F("Inter-Medium.otf", s)

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return 1 - (1 - x) ** 3
def prog(t, a, b): return ease((t - a) / (b - a))
def mix(c, a):  # fade colour toward background
    return tuple(int(BG[i] + (c[i] - BG[i]) * a) for i in range(3))

M = 90  # side margin

def text_c(d, y, s, font, col, a=1.0, dy=0):
    w = d.textlength(s, font=font)
    d.text(((W - w) / 2, y + dy), s, font=font, fill=mix(col, a))

def footer(d, a=1.0):
    text_c(d, 1580, "@ia.inpratica", SEMI(40), MUTED, a)

def layout(tokens, font, maxw):
    """tokens: list of (word, colour). returns list of (x, line, word, colour)."""
    out, x, line = [], 0, 0
    sp = font.getlength(" ")
    for w, c in tokens:
        wl = font.getlength(w)
        if x > 0 and x + wl > maxw:
            x, line = 0, line + 1
        out.append((x, line, w, c)); x += wl + sp
    return out

def draw_typed(d, laid, font, x0, y0, lh, nchars, cursor):
    shown = 0; last = (x0, y0)
    for x, line, w, c in laid:
        if shown >= nchars: break
        part = w[: max(0, nchars - shown)]
        d.text((x0 + x, y0 + line * lh), part, font=font, fill=c)
        last = (x0 + x + font.getlength(part), y0 + line * lh)
        shown += len(w) + 1
    if cursor:
        d.rectangle([last[0] + 4, last[1] + 6, last[0] + 10, last[1] + lh - 14], fill=LIME)
    return last

def count(tokens): return sum(len(w) + 1 for w, _ in tokens) - 1

# ---------- scene A: hook 0-3.0
def scene_a(t):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    out = 1 - prog(t, 2.55, 2.95)
    text_c(d, 470, "IA IN PRATICA", SEMI(36), LIME, prog(t, 0.0, 0.4) * out)
    lines = ["Perché l'IA", "ti risponde", "male?"]
    for i, s in enumerate(lines):
        p = prog(t, 0.15 + i * 0.18, 0.75 + i * 0.18)
        col = LIME if i == 2 else TXT
        text_c(d, 600 + i * 165, s, TITLE(150), col, p * out, dy=(1 - p) * 60)
    p = prog(t, 1.2, 1.7)
    text_c(d, 1150, "(spoiler: è colpa del prompt)", BODY(44), SOFT, p * out)
    footer(d, prog(t, 0, 0.4) * out)
    return im

# ---------- chat box shared
BOX = (M, 640, W - M, 1260)
def box(d, a, border=LINE):
    d.rounded_rectangle(BOX, radius=40, fill=mix(CARD, a), outline=mix(border, a), width=3)

BAD = [(w, TXT) for w in "Scrivimi una mail per il capo.".split()]
def scene_b(t):  # 3.0-7.0, t local
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    a = prog(t, 0, 0.35)
    text_c(d, 470, "PRIMA", SEMI(44), ORANGE, a)
    box(d, a)
    f = BODY(58); laid = layout(BAD, f, BOX[2] - BOX[0] - 120)
    n = count(BAD)
    typed = int(n * clamp((t - 0.3) / 1.4))
    if t > 3.2: typed = int(n * (1 - clamp((t - 3.2) / 0.6)))
    blink = (int(t * 2.5) % 2 == 0) or 0.3 < t < 1.7
    draw_typed(d, laid, f, BOX[0] + 60, BOX[1] + 60, 80, typed, blink and a > 0.9)
    p = prog(t, 1.9, 2.3) * (1 - prog(t, 3.1, 3.4))
    if p > 0:
        bw, by = 760, 1320 + (1 - p) * 30
        d.rounded_rectangle(((W - bw) / 2, by, (W + bw) / 2, by + 110), radius=55, fill=mix(ORANGE, p))
        text_c(d, by + 26, "Troppo vago = risposta generica", SEMI(44), BG, 1.0) if p > 0.99 else \
            text_c(d, by + 26, "Troppo vago = risposta generica", SEMI(44), mix(BG, 1.0), 1.0)
    footer(d)
    return im

GOOD_S = "Sei un esperto di comunicazione aziendale. Scrivi una mail al mio responsabile per chiedere un giorno di ferie venerdì. Il progetto è quasi finito. Tono cordiale, massimo 80 parole."
KEY = {"Sei", "Scrivi", "Il", "progetto", "Tono"}
GOOD = [(w, LIME if w.strip(".,") in KEY else TXT) for w in GOOD_S.split()]
TAGS = ["1 Ruolo", "2 Compito", "3 Contesto", "4 Formato"]
def scene_c(t):  # 7.0-12.5 local 0-5.5
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    text_c(d, 470, "DOPO", SEMI(44), LIME, prog(t, 0, 0.3))
    box(d, 1.0, border=mix(LIME, prog(t, 0, 0.4)))
    f = BODY(50); laid = layout(GOOD, f, BOX[2] - BOX[0] - 120)
    n = count(GOOD)
    typed = int(n * clamp((t - 0.2) / 2.8))
    blink = (int(t * 2.5) % 2 == 0) or t < 3.0
    draw_typed(d, laid, f, BOX[0] + 60, BOX[1] + 55, 70, typed, blink)
    # tags 2x2
    tw, th, g = 420, 110, 30
    for i, s in enumerate(TAGS):
        p = prog(t, 3.2 + i * 0.35, 3.6 + i * 0.35)
        if p <= 0: continue
        cx = M + (i % 2) * (tw + g) + (W - 2 * M - 2 * tw - g) / 2
        cy = 1320 + (i // 2) * (th + g) + (1 - p) * 25
        d.rounded_rectangle((cx, cy, cx + tw, cy + th), radius=55, fill=mix(LIME, p))
        fw = SEMI(46); w = d.textlength(s, font=fw)
        d.text((cx + (tw - w) / 2, cy + 28), s, font=fw, fill=mix(BG, 1) if p > 0.5 else mix(LIME, p))
    return im

def scene_d(t):  # 12.5-15.5
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    rows = [("Ruolo +", TXT), ("Compito +", TXT), ("Contesto +", TXT), ("Formato", LIME)]
    for i, (s, c) in enumerate(rows):
        p = prog(t, i * 0.12, 0.45 + i * 0.12)
        text_c(d, 470 + i * 140, s, TITLE(120), c, p, dy=(1 - p) * 50)
    p = prog(t, 0.8, 1.2)
    text_c(d, 1100, "= risposte che funzionano", BODY(52), SOFT, p)
    p = prog(t, 1.3, 1.7)
    if p > 0:
        bw, by = 700, 1260 + (1 - p) * 30
        d.rounded_rectangle(((W - bw) / 2, by, (W + bw) / 2, by + 120), radius=60, fill=mix(LIME, p))
        if p > 0.5: text_c(d, by + 30, "Salvalo e provalo", TITLE(54), BG)
    footer(d, prog(t, 0, 0.4))
    return im

SCENES = [("a", scene_a, 3.0), ("b", scene_b, 4.0), ("c", scene_c, 5.5), ("d", scene_d, 3.0)]

def render(name, fn, dur, outdir):
    tmp = os.path.join(outdir, f"{name}.tmp.mp4"); final = os.path.join(outdir, f"{name}.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
        "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
        "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(int(round(dur * FPS))):
        p.stdin.write(fn(i / FPS).tobytes())
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, final)

if __name__ == "__main__":
    out = sys.argv[1]
    if sys.argv[2] == "stills":
        for name, fn, t in [("a", scene_a, 1.5), ("b", scene_b, 2.6), ("c", scene_c, 4.9), ("d", scene_d, 2.5)]:
            fn(t).save(os.path.join(out, f"still_{name}.png"))
    else:
        for name, fn, dur in SCENES: render(name, fn, dur, out)
