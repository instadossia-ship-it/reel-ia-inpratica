import os, sys, subprocess
sys.path.insert(0, "/home/claude/gen")
from reel import *  # W,H,FPS, colours, fonts, helpers, render

def wrap(d, s, font, maxw):
    lines, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if cur and d.textlength(t, font=font) > maxw: lines.append(cur); cur = w
        else: cur = t
    if cur: lines.append(cur)
    return lines

def para_c(d, y, s, font, col, lh, a=1.0, dy=0, maxw=W - 2 * M):
    ls = wrap(d, s, font, maxw)
    for i, l in enumerate(ls): text_c(d, y + i * lh, l, font, col, a, dy)
    return y + len(ls) * lh

def pill(d, y, s, font, bg, fg, p, padx=50, h=120):
    if p <= 0: return
    w = d.textlength(s, font=font) + 2 * padx; y = y + (1 - p) * 30
    d.rounded_rectangle(((W - w) / 2, y, (W + w) / 2, y + h), radius=h / 2, fill=mix(bg, p))
    if p > 0.5: text_c(d, y + (h - font.size * 1.2) / 2 + 4, s, font, fg)

def progress(d, i, n, a=1.0):
    seg, g = 120, 16; tot = n * seg + (n - 1) * g; x0 = (W - tot) / 2
    for k in range(n):
        c = LIME if k <= i else LINE
        d.rounded_rectangle((x0 + k * (seg + g), 380, x0 + k * (seg + g) + seg, 392), radius=6, fill=mix(c, a))

def hook(lines, sub, cols):
    def fn(t):
        im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
        out = 1 - prog(t, 2.55, 2.95)
        text_c(d, 470, "IA IN PRATICA", SEMI(36), LIME, prog(t, 0, 0.4) * out)
        for i, s in enumerate(lines):
            p = prog(t, 0.15 + i * 0.18, 0.75 + i * 0.18)
            text_c(d, 600 + i * 165, s, TITLE(140), cols[i], p * out, dy=(1 - p) * 60)
        text_c(d, 600 + len(lines) * 165 + 40, sub, BODY(44), SOFT, prog(t, 1.2, 1.7) * out)
        footer(d, prog(t, 0, 0.4) * out)
        return im
    return fn

def outro(q, sub, cta):
    def fn(t):
        im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
        p = prog(t, 0, 0.5)
        y = para_c(d, 560, q, TITLE(120), TXT, 135, p, dy=(1 - p) * 50, maxw=W - 160)
        para_c(d, y + 40, sub, BODY(50), SOFT, 70, prog(t, 0.5, 0.9))
        pill(d, 1300, cta, TITLE(50), LIME, BG, prog(t, 0.9, 1.3))
        footer(d, prog(t, 0, 0.4))
        return im
    return fn

# ---------------- Reel 2
ITEMS = [
    ("Riassumere email lunghe", "Riassumi questa email in 3 punti e dimmi cosa devo fare io."),
    ("Scrivere la mail difficile", "Aiutami a dire di no a questa richiesta, con tono gentile ma deciso."),
    ("Mettere in ordine gli appunti", "Trasforma questi appunti in una lista di cose da fare con le scadenze."),
    ("Pianificare la settimana", "Ecco i miei impegni: organizzami la settimana giorno per giorno."),
    ("Spiegare testi complicati", "Spiegami questa bolletta come a un amico, senza paroloni."),
]
def item_scene(i):
    title, prompt = ITEMS[i]
    toks = [(w, TXT) for w in prompt.split()]
    def fn(t):
        im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
        progress(d, i, 5)
        p = prog(t, 0, 0.35)
        text_c(d, 470, str(i + 1), TITLE(220), LIME, p, dy=(1 - p) * 40)
        p2 = prog(t, 0.15, 0.5)
        y = para_c(d, 740, title, TITLE(84), TXT, 96, p2, dy=(1 - p2) * 30)
        pa = prog(t, 0.5, 0.8)
        text_c(d, y + 50, "Prova a scrivere:", SEMI(36), MUTED, pa)
        by = y + 120
        if pa > 0:
            d.rounded_rectangle((M, by, W - M, by + 300), radius=36, fill=mix(CARD, pa), outline=mix(LINE, pa), width=3)
        f = BODY(46); laid = layout(toks, f, W - 2 * M - 110)
        n = count(toks); typed = int(n * clamp((t - 0.7) / 1.6))
        if pa > 0.9: draw_typed(d, laid, f, M + 55, by + 50, 64, typed, (int(t * 2.5) % 2 == 0) or t < 2.3)
        footer(d)
        return im
    return fn

R2 = [("a", hook(["5 cose noiose", "che l'IA fa", "al posto tuo"], "(la numero 3 ti salva ore)", [LIME, TXT, TXT]), 3.0)] + \
     [(f"i{k}", item_scene(k), 3.2) for k in range(5)] + \
     [("z", outro("Quale provi per prima?", "Scrivilo nei commenti", "Segui @ia.inpratica"), 2.8)]

# ---------------- Reel 3
ERR = [
    ("Chiedi troppo poco", "“Scrivi un post.”", "“Scrivi un post Instagram per una pizzeria, tono simpatico, max 50 parole.”"),
    ("Ti fidi a occhi chiusi", "Copi date e numeri senza controllare.", "Verifica sempre i dati importanti: l'IA può sbagliare con sicurezza."),
    ("Ti fermi alla prima risposta", "“Ok, va bene così.”", "“Più corto.” “Più semplice.” “Dammi 3 alternative.”"),
]
def err_scene(i):
    title, bad, good = ERR[i]
    def fn(t):
        im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
        progress(d, i, 3)
        p = prog(t, 0, 0.35)
        text_c(d, 470, f"ERRORE {i + 1}", SEMI(44), ORANGE, p)
        y = para_c(d, 550, title, TITLE(96), TXT, 108, p, dy=(1 - p) * 40)
        y += 50
        pb = prog(t, 0.6, 0.95)
        if pb > 0:
            d.rounded_rectangle((M, y, W - M, y + 230), radius=32, outline=mix(LINE, pb), width=3)
            d.text((M + 45, y + 35), "NON COSÌ", font=SEMI(32), fill=mix(ORANGE, pb))
            ls = wrap(d, bad, BODY(42), W - 2 * M - 90)
            for k, l in enumerate(ls[:2]): d.text((M + 45, y + 90 + k * 56), l, font=BODY(42), fill=mix(SOFT, pb))
        y2 = y + 260
        pg_ = prog(t, 1.7, 2.1)
        if pg_ > 0:
            d.rounded_rectangle((M, y2, W - M, y2 + 300), radius=32, fill=mix(CARD, pg_), outline=mix(LIME, pg_), width=3)
            d.text((M + 45, y2 + 35), "FAI COSÌ", font=SEMI(32), fill=mix(LIME, pg_))
            ls = wrap(d, good, BODY(42), W - 2 * M - 90)
            for k, l in enumerate(ls[:3]): d.text((M + 45, y2 + 90 + k * 56), l, font=BODY(42), fill=mix(TXT, pg_))
        footer(d)
        return im
    return fn

R3 = [("a", hook(["Stai usando", "l'IA nel modo", "sbagliato?"], "(3 errori che fanno quasi tutti)", [TXT, TXT, LIME]), 3.0)] + \
     [(f"e{k}", err_scene(k), 4.2) for k in range(3)] + \
     [("z", outro("Quale fai più spesso?", "1, 2 o 3? Dimmelo nei commenti", "Segui per non sbagliare più"), 2.8)]

if __name__ == "__main__":
    which, mode, out = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(out, exist_ok=True)
    scenes = R2 if which == "2" else R3
    if mode == "stills":
        picks = [(n, fn, dur - 0.3) for n, fn, dur in scenes if n in ("a", "i2", "e0", "z")]
        for n, fn, t in picks:
            if n == "a": t = 1.6
            fn(t).save(os.path.join(out, f"still_{n}.png"))
    else:
        for n, fn, dur in scenes: render(n, fn, dur, out)
        with open(os.path.join(out, "list.txt"), "w") as f:
            for n, _, _ in scenes: f.write(f"file {n}.mp4\n")
