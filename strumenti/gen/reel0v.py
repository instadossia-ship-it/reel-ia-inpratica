import os, sys, math
sys.path.insert(0, "/home/claude/gen")
from reel import W, H, FPS, BG, CARD, LINE, TXT, SOFT, LIME, MUTED, TITLE, SEMI, BODY, prog, clamp, mix, text_c, footer, render, M
from reels23 import pill
from PIL import Image, ImageDraw, ImageFilter

SPR = {e: Image.open(f"/home/claude/pix/{e}.png").convert("RGBA") for e in ["neutro", "felice", "sorpreso", "perplesso", "chiusi", "parla1", "parla2", "parla3"]}
SW, SH = 620, 760
LEVEL = [0.0]
# soft shadow sprite
_sh = Image.new("L", (400, 80), 0); ImageDraw.Draw(_sh).ellipse((20, 15, 380, 65), fill=150)
SHADOW = _sh.filter(ImageFilter.GaussianBlur(8))

def pix(im, cx, feet, height, expr="neutro", sq=0.0, lift=0.0, blink=False):
    """draw Pix with feet at y=feet. sq>0 squash, sq<0 stretch. lift = px above ground."""
    if LEVEL[0] > 0.06: expr = "parla3" if LEVEL[0] > 0.30 else ("parla2" if LEVEL[0] > 0.15 else "parla1")
    elif blink: expr = "chiusi"
    h = height * (1 - sq); w = height * SW / SH * (1 + sq * 0.8)
    s = 1 - clamp(lift / 400) * 0.5
    shw, shh = int(w * 0.75 * s), max(2, int(height * 0.08 * s))
    sh = Image.new("RGBA", (shw, shh), (0, 0, 0, 255)); sh.putalpha(SHADOW.resize((shw, shh)).point(lambda v: int(v * 0.8)))
    im.paste(sh, (int(cx - shw / 2), int(feet - shh / 2)), sh)
    spr = SPR[expr].resize((max(1, int(w)), max(1, int(h))), Image.BILINEAR)
    im.paste(spr, (int(cx - w / 2), int(feet - lift - h)), spr)

def blink_at(t, times): return any(0 <= t - b < 0.12 for b in times)
def bob(t, amp=10, sp=2.2): return (math.sin(t * sp * math.pi) * 0.5 + 0.5) * amp

FEET, PH = 1470, 440

def drop(t, t0, dur=0.55, top=900):
    """falling then squash-bounce. returns (lift, squash)."""
    if t < t0: return top + 600, 0
    u = (t - t0) / dur
    if u < 1: return top * (1 - u * u), -0.08 * u
    v = t - t0 - dur
    sq = 0.22 * math.exp(-v * 7) * math.cos(v * 22)
    hop = max(0, math.sin(v * 9) * 60 * math.exp(-v * 5)) if v < 0.7 else 0
    return hop, sq

def lines(d, t, items, y0, size, lh, t0=0.0, a_out=1.0):
    for i, (s, c) in enumerate(items):
        p = prog(t, t0 + i * 0.18, t0 + 0.6 + i * 0.18)
        text_c(d, y0 + i * lh, s, TITLE(size), c, p * a_out, dy=(1 - p) * 50)

def s_a(t):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    out = 1 - prog(t, 3.55, 3.95)
    lift, sq = drop(t, 0.1)
    expr = "sorpreso" if t < 0.7 else "felice"
    lines(d, t, [("Ciao, sono", TXT), ("Pix!", LIME)], 470, 140, 160, t0=0.9, a_out=out)
    text_c(d, 830, "La mascotte di IA in Pratica", BODY(46), SOFT, prog(t, 1.6, 2.0) * out)
    if out > 0: pix(im, W / 2, FEET, PH, expr, sq, lift, blink_at(t, [2.6]))
    footer(d, prog(t, 0, 0.4) * out)
    return im

def s_b(t):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    out = 1 - prog(t, 4.3, 4.7)
    lines(d, t, [("Qui l'IA diventa", TXT), ("semplice.", LIME)], 470, 120, 140, a_out=out)
    text_c(d, 790, "Niente paroloni, solo cose utili.", BODY(46), SOFT, prog(t, 0.9, 1.3) * out)
    pix(im, W / 2, FEET, PH, "felice" if t > 1.0 else "neutro", 0.03 * math.sin(t * 6), bob(t), blink_at(t, [0.6, 2.2]))
    footer(d)
    return im

PILLS = ["Prompt che funzionano", "Tool per risparmiare tempo", "Trucchi per lavoro e vita"]
def s_c(t):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    out = 1 - prog(t, 4.2, 4.6)
    text_c(d, 430, "COSA TROVI QUI", SEMI(40), LIME, prog(t, 0, 0.4) * out)
    for i, s in enumerate(PILLS):
        p = prog(t, 0.4 + i * 0.45, 0.8 + i * 0.45) * out
        if p <= 0: continue
        y = 530 + i * 170 + (1 - p) * 30
        d.rounded_rectangle((M, y, W - M, y + 140), radius=36, fill=mix(CARD, p), outline=mix(LINE, p), width=3)
        d.ellipse((M + 45, y + 50, M + 85, y + 90), fill=mix(LIME, p))
        d.text((M + 120, y + 43), s, font=SEMI(46), fill=mix(TXT, p))
    # Pix small, nods at each pill
    nod = sum(max(0, math.sin((t - (0.4 + i * 0.45)) * 8)) * 0.08 for i in range(3) if 0 < t - (0.4 + i * 0.45) < 0.4)
    pix(im, W / 2, FEET, 300, "felice", nod, bob(t, 8), blink_at(t, [2.9]))
    footer(d)
    return im

def s_d(t):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    out = 1 - prog(t, 3.5, 3.9)
    lines(d, t, [("Un nuovo reel", TXT), ("ogni giorno.", LIME)], 470, 130, 150, a_out=out)
    text_c(d, 800, "Pochi secondi, un trucco alla volta.", BODY(46), SOFT, prog(t, 0.9, 1.3) * out)
    # excited jump at 0.8
    v = t - 0.8
    lift = max(0, math.sin(v * math.pi / 0.6) * 100) if 0 <= v <= 0.6 else 0
    sq = 0.18 * math.exp(-(v - 0.6) * 7) * math.cos((v - 0.6) * 22) if v > 0.6 else (0.12 if -0.15 < v < 0 else 0)
    pix(im, W / 2, FEET, PH, "sorpreso" if v < 0.9 else "felice", sq, lift, blink_at(t, [2.3]))
    footer(d)
    return im

def s_e(t):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    lines(d, t, [("Non perderti", TXT), ("il prossimo.", LIME)], 470, 130, 150)
    pill(d, 800, "Segui @ia.inpratica", TITLE(56), LIME, BG, prog(t, 0.8, 1.2), h=130)
    hop = abs(math.sin(t * math.pi * 1.6)) * 50 if 1.2 < t < 2.45 else 0
    pix(im, W / 2, FEET, PH, "felice", 0.04 * math.sin(t * 10) if hop else 0, hop, blink_at(t, [0.5, 2.8]))
    footer(d, prog(t, 0, 0.4))
    return im


import numpy as np, wave
R = [("a", s_a, 3.95, 1.0), ("b", s_b, 4.7, 0.3), ("c", s_c, 4.6, 0.3), ("d", s_d, 3.9, 0.3), ("e", s_e, 3.2, 0.3)]
def env(path):
    w = wave.open(path); sr = w.getframerate(); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    n = int(len(a) / sr * FPS) + 1
    return [float(np.sqrt(np.mean(a[int(i*sr/FPS):int((i+1)*sr/FPS)]**2) + 1e-9)) * 3 for i in range(n)], len(a) / sr, sr, a
def wrap(fn, e, off):
    def g(t):
        k = int((t - off) * FPS)
        LEVEL[0] = e[k] if 0 <= k < len(e) else 0.0
        return fn(t)
    return g
if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    total = sum(r[2] for r in R); sr = 44100
    track = np.zeros(int(total * sr) + sr, np.float32); start = 0.0; jobs = []
    for i, (n, fn, dur, off) in enumerate(R):
        e, ln, sr, a = env(f"/home/claude/voice/line{i}.wav")
        s0 = int((start + off) * sr); track[s0:s0 + len(a)] += a
        jobs.append((n, wrap(fn, e, off), dur)); start += dur
    import scipy.io.wavfile as wf
    wf.write(f"{out}/voice.wav", sr, (np.clip(track[:int(total*sr)], -1, 1) * 32767).astype(np.int16))
    if len(sys.argv) > 2:
        m = Image.new("RGB", (4 * 360, 640))
        for i, (n, g, t) in enumerate([(jobs[0][0], jobs[0][1], 1.6), (jobs[1][0], jobs[1][1], 1.5), (jobs[2][0], jobs[2][1], 1.0), (jobs[4][0], jobs[4][1], 0.8)]):
            m.paste(g(t).resize((360, 640)), (i * 360, 0))
        m.save(f"{out}/sheet.png"); sys.exit()
    for n, g, dur in jobs: render(n, g, dur, out)
    open(f"{out}/list.txt", "w").write("".join(f"file {n}.mp4\n" for n, _, _ in jobs))
