import os, sys
sys.path.insert(0, "/home/claude/gen")
from reels23 import *

def big_lines(lines, cols, sub, t, y0=560, size=130, lh=150, a_out=1.0):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for i, s in enumerate(lines):
        p = prog(t, 0.1 + i * 0.18, 0.7 + i * 0.18)
        text_c(d, y0 + i * lh, s, TITLE(size), cols[i], p * a_out, dy=(1 - p) * 60)
    if sub:
        text_c(d, y0 + len(lines) * lh + 50, sub, BODY(46), SOFT, prog(t, 1.0, 1.5) * a_out)
    return im, d

def s_a(t):
    out = 1 - prog(t, 2.5, 2.9)
    im, d = big_lines(["Benvenuto su", "IA in Pratica"], [TXT, LIME], None, t, y0=650, a_out=out)
    text_c(d, 520, "CIAO!", SEMI(40), LIME, prog(t, 0, 0.4) * out)
    footer(d, prog(t, 0, 0.4) * out); return im

def s_b(t):
    out = 1 - prog(t, 2.7, 3.1)
    im, d = big_lines(["Qui l'IA", "diventa", "semplice."], [TXT, TXT, LIME], "Niente paroloni, solo cose utili.", t, y0=560, size=140, a_out=out)
    footer(d); return im

PILLS = ["Prompt che funzionano", "Tool per risparmiare tempo", "Trucchi pratici per lavoro e vita"]
def s_c(t):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    out = 1 - prog(t, 3.6, 4.0)
    text_c(d, 520, "COSA TROVI QUI", SEMI(40), LIME, prog(t, 0, 0.4) * out)
    for i, s in enumerate(PILLS):
        p = prog(t, 0.4 + i * 0.45, 0.8 + i * 0.45) * out
        if p <= 0: continue
        y = 660 + i * 190 + (1 - p) * 30
        d.rounded_rectangle((M, y, W - M, y + 150), radius=36, fill=mix(CARD, p), outline=mix(LINE, p), width=3)
        d.ellipse((M + 45, y + 55, M + 85, y + 95), fill=mix(LIME, p))
        d.text((M + 120, y + 48), s, font=SEMI(46), fill=mix(TXT, p))
    footer(d); return im

def s_d(t):
    out = 1 - prog(t, 2.7, 3.1)
    im, d = big_lines(["Un nuovo reel", "ogni giorno."], [TXT, LIME], "Pochi secondi, un trucco alla volta.", t, y0=650, size=130, a_out=out)
    footer(d); return im

def s_e(t):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    p = prog(t, 0, 0.5)
    text_c(d, 600, "Non perderti", TITLE(130), TXT, p, dy=(1 - p) * 50)
    p2 = prog(t, 0.2, 0.7)
    text_c(d, 750, "il prossimo.", TITLE(130), LIME, p2, dy=(1 - p2) * 50)
    pill(d, 1060, "Segui @ia.inpratica", TITLE(56), LIME, BG, prog(t, 0.8, 1.2), h=130)
    footer(d, prog(t, 0, 0.4)); return im

R0 = [("a", s_a, 3.0), ("b", s_b, 3.2), ("c", s_c, 4.1), ("d", s_d, 3.2), ("e", s_e, 3.0)]

if __name__ == "__main__":
    mode, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
    if mode == "stills":
        for n, fn, t in [("a", s_a, 1.6), ("b", s_b, 2.0), ("c", s_c, 2.5), ("d", s_d, 2.0), ("e", s_e, 2.0)]:
            fn(t).resize((360, 640)).save(f"{out}/s_{n}.png")
        from PIL import Image as I
        m = I.new("RGB", (1800, 640))
        for i, n in enumerate("abcde"): m.paste(I.open(f"{out}/s_{n}.png"), (i * 360, 0))
        m.save(f"{out}/sheet.png")
    else:
        for n, fn, dur in R0: render(n, fn, dur, out)
        open(f"{out}/list.txt", "w").write("".join(f"file {n}.mp4\n" for n, _, _ in R0))
