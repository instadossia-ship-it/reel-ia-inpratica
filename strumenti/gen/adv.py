import os, sys, math, random, subprocess
sys.path.insert(0, "/home/claude/gen")
import reel0b as P
from reel import W, H, FPS, BG, CARD, LINE, TXT, SOFT, MUTED, LIME, ORANGE, TITLE, SEMI, BODY, prog, clamp, mix, text_c, footer, render, M
from reels23 import wrap
from PIL import Image, ImageDraw
BLUE = (124, 196, 255)

def progress(d, i, n):
    seg = min(120, (W - 2 * M - (n - 1) * 14) / n); g = 14; tot = n * seg + (n - 1) * g; x0 = (W - tot) / 2
    for k in range(n):
        d.rounded_rectangle((x0 + k * (seg + g), 380, x0 + k * (seg + g) + seg, 392), radius=6, fill=LIME if k <= i else LINE)

def para(d, y, s, font, col, lh, a, dy=0, maxw=W - 2 * M):
    for i, l in enumerate(wrap(d, s, font, maxw)):
        text_c(d, y + i * lh, l, font, col, a, dy); y_end = y + (i + 1) * lh
    return y_end

# ---------- scene factories
def hook(lines, cols, sub):
    def fn(t):
        im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
        lift, sq = P.drop(t, 0.1)
        y = 450
        for i, s in enumerate(lines):
            p = prog(t, 0.8 + i * 0.18, 1.4 + i * 0.18)
            text_c(d, y, s, TITLE(112), cols[i], p, dy=(1 - p) * 50); y += 128
        para(d, y + 30, sub, BODY(46), SOFT, 62, prog(t, 1.6, 2.0))
        P.pix(im, W / 2, P.FEET, 380, "sorpreso" if t < 2.4 else "perplesso", sq, lift, P.blink_at(t, [3.0]))
        footer(d, prog(t, 0, 0.4))
        return im
    return fn

def scene(step, n, label, title, body, visual=None, expr="neutro", lab_col=LIME, pix_h=None, blinks=(1.8,)):
    if pix_h is None: pix_h = 270 if visual else 400
    def fn(t):
        im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
        progress(d, step, n)
        text_c(d, 430, label, SEMI(36), lab_col, prog(t, 0, 0.3))
        p = prog(t, 0.1, 0.5)
        y = para(d, 495, title, TITLE(76), TXT, 88, p, dy=(1 - p) * 30)
        if body: y = para(d, y + 22, body, BODY(44), SOFT, 60, prog(t, 0.5, 0.9))
        if visual: visual(im, d, t, y + 45)
        if pix_h: P.pix(im, W / 2, P.FEET, pix_h, expr, 0.02 * math.sin(t * 5), P.bob(t, 8), P.blink_at(t, blinks))
        footer(d)
        return im
    return fn

# ---------- visuals
def chips(items, t0=0.9, gap=0.35, font_size=64, note=None):
    def v(im, d, t, y):
        f = TITLE(font_size); padx, h = 30, font_size + 44
        ws = [d.textlength(s, font=f) + 2 * padx for s, _ in items]; tot = sum(ws) + 16 * (len(ws) - 1)
        x = (W - tot) / 2
        for (s, c), w in zip(items, ws):
            k = items.index((s, c)); p = prog(t, t0 + k * gap, t0 + k * gap + 0.3)
            if p > 0:
                yy = y + (1 - p) * 25
                d.rounded_rectangle((x, yy, x + w, yy + h), radius=22, fill=mix(c, p))
                if p > 0.6: d.text((x + padx, yy + 16), s, font=f, fill=BG)
            x += w + 16
        if note: text_c(d, y + h + 22, note, BODY(30), MUTED, prog(t, t0 + 1.0, t0 + 1.4))
    return v

def bars(items, t0=0.9):
    def v(im, d, t, y):
        f = SEMI(42); bw = W - 2 * M - 300
        for k, (s, pct, c) in enumerate(items):
            p = prog(t, t0 + k * 0.3, t0 + 0.6 + k * 0.3)
            yy = y + k * 86
            d.text((M, yy + 8), s, font=f, fill=mix(TXT, max(p, 0.001)))
            d.rounded_rectangle((M + 230, yy, M + 230 + bw, yy + 60), radius=14, fill=CARD)
            if p > 0: d.rounded_rectangle((M + 230, yy, M + 230 + max(30, bw * pct / 100 * p), yy + 60), radius=14, fill=c)
            d.text((W - M - 60, yy + 8), f"{int(pct * p)}%", font=f, fill=mix(SOFT, max(p, 0.001)))
        d.text((M, y + len(items) * 86 + 6), "valori di esempio", font=BODY(28), fill=MUTED)
    return v

def steps(items, t0=0.8, gap=0.6, fs=42):
    def v(im, d, t, y):
        f = SEMI(fs)
        for k, s in enumerate(items):
            p = prog(t, t0 + k * gap, t0 + k * gap + 0.35)
            if p <= 0: continue
            yy = y + k * 104 + (1 - p) * 20
            d.rounded_rectangle((M, yy, W - M, yy + 88), radius=24, fill=mix(CARD, p), outline=mix(LINE, p), width=2)
            d.ellipse((M + 22, yy + 19, M + 72, yy + 69), fill=mix(LIME, p))
            n = str(k + 1); nw = d.textlength(n, font=SEMI(32))
            d.text((M + 47 - nw / 2, yy + 25), n, font=SEMI(32), fill=BG)
            d.text((M + 98, yy + 20), s, font=f, fill=mix(TXT, p))
    return v

def scatter(groups, t0=0.8):
    """groups: list of (colour, [(label, x, y)]) coordinates in 0..1"""
    def v(im, d, t, y):
        x0, x1, y1 = M + 20, W - M - 20, min(y + 470, 1190)
        d.rounded_rectangle((M, y, W - M, y1), radius=28, outline=LINE, width=2)
        f = SEMI(36)
        for g, (c, pts) in enumerate(groups):
            p = prog(t, t0 + g * 0.45, t0 + 0.4 + g * 0.45)
            if p <= 0: continue
            for s, px, py in pts:
                cx = x0 + 40 + px * (x1 - x0 - 200); cy = y + 40 + py * (y1 - y - 100)
                r = 13 * p
                d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=c)
                d.text((cx + 22, cy - 22), s, font=f, fill=mix(TXT, p))
    return v

random.seed(7)
NOISE = [[random.random() for _ in range(36)] for _ in range(24)]
def diffusion(t0=0.6, t1=3.6):
    """grid of cells: pure noise slowly resolving into a simple landscape"""
    def target(cx, cy):
        if (cx - 25) ** 2 + (cy - 7) ** 2 < 14: return (255, 216, 74)           # sole
        if cy > 15 + 3 * math.sin(cx / 4): return (40, 110, 70)                   # colline
        return (60, 120, 200) if cy < 12 else (120, 170, 225)                     # cielo
    def v(im, d, t, y):
        a = prog(t, t0, t1); cs = 25; gx = (W - 36 * cs) / 2
        for r in range(24):
            for c in range(36):
                n = NOISE[r][c]; nc = (int(255 * n), int(255 * ((n * 7) % 1)), int(255 * ((n * 13) % 1)))
                tc = target(c, r)
                col = tuple(int(nc[i] * (1 - a) + tc[i] * a) for i in range(3))
                d.rectangle((gx + c * cs, y + r * cs, gx + c * cs + cs - 1, y + r * cs + cs - 1), fill=col)
        lab = "rumore" if a < 0.35 else ("si intravede qualcosa…" if a < 0.8 else "immagine!")
        text_c(d, y + 24 * cs + 18, lab, SEMI(36), MUTED)
    return v

# ---------- reels
def build(hookfn, scenes):
    out = [("h", hookfn, 3.6)]
    for k, (fn, dur) in enumerate(scenes): out.append((f"s{k}", fn, dur))
    return out

N = 5
REELS = {}
REELS["token"] = build(
    hook(["Perché l'IA sbaglia", "a contare", "le lettere?"], [TXT, TXT, LIME], "Prova: «Quante R ci sono in ferroviere?»"),
    [(scene(0, N, "IL SEGRETO", "L'IA non legge lettere.", "Spezza il testo in pezzi chiamati token.", chips([("fer", LIME), ("rov", BLUE), ("iere", ORANGE)], note="divisione di esempio"), "sorpreso"), 5.0),
     (scene(1, N, "COME UN PUZZLE", "Ogni pezzo è un tassello unico.", "Il modello vede «rov», non «r-o-v». Le singole lettere restano nascoste dentro.", chips([("ogni", LIME), (" pezzo", BLUE), (" è", ORANGE), (" un", LIME), (" token", BLUE)], font_size=52), "neutro"), 5.5),
     (scene(2, N, "IL PROBLEMA", "Per contare le R deve indovinare.", "Deve ricordare quali lettere ci sono in ogni token: facile sbagliare.", None, "perplesso", ORANGE), 4.6),
     (scene(3, N, "PERCHÉ TI INTERESSA", "Il trucco:", None, steps(["Chiedi di scriverla lettera per lettera", "Poi chiedi di contare le R"], fs=38), "felice"), 5.0)])

REELS["prossima"] = build(
    hook(["ChatGPT sa", "cosa sta", "dicendo?"], [TXT, TXT, LIME], "La risposta è più strana di quanto pensi."),
    [(scene(0, N, "COME FUNZIONA", "Prevede la parola successiva.", "«Il gatto dorme sul…»", bars([("divano", 46, LIME), ("letto", 31, BLUE), ("tetto", 14, ORANGE)]), "sorpreso"), 5.6),
     (scene(1, N, "E POI?", "La aggiunge e ricomincia.", "Parola dopo parola, migliaia di volte, finché la risposta è completa.", chips([("Il", SOFT), ("gatto", SOFT), ("dorme", SOFT), ("sul", SOFT), ("divano", LIME)], font_size=48), "neutro"), 5.4),
     (scene(2, N, "L'ANALOGIA", "Come il completamento automatico del telefono…", "…ma allenato su una quantità enorme di testi.", None, "felice"), 4.8),
     (scene(3, N, "PERCHÉ TI INTERESSA", "Più contesto gli dai, migliore è la previsione.", "Chi, cosa, per chi, in che formato: ogni dettaglio guida la parola successiva.", None, "felice"), 5.2)])

REELS["allucinazioni"] = build(
    hook(["Perché l'IA", "inventa cose", "con sicurezza?"], [TXT, LIME, TXT], "Si chiamano «allucinazioni»."),
    [(scene(0, N, "IL MOTIVO", "Cerca una risposta plausibile.", "Non controlla se è vera: genera quella che «suona giusta».", None, "perplesso", ORANGE), 4.8),
     (scene(1, N, "L'ANALOGIA", "Lo studente che non ha studiato.", "All'interrogazione parla sicuro, mescolando cose vere e inventate.", None, "perplesso", ORANGE), 4.8),
     (scene(2, N, "QUANDO SUCCEDE", "Soprattutto con dati rari.", None, steps(["Nomi poco famosi", "Citazioni e fonti precise", "Numeri, date, statistiche"]), "sorpreso"), 5.2),
     (scene(3, N, "PERCHÉ TI INTERESSA", "Controlla sempre i fatti importanti.", "Chiedi le fonti e usa un'IA con ricerca web per cose recenti.", None, "felice"), 5.0)])

REELS["embedding"] = build(
    hook(["Come fa l'IA", "a capire", "i significati?"], [TXT, TXT, LIME], "Che «cane» e «gatto» sono parenti stretti?"),
    [(scene(0, N, "IL TRUCCO", "Ogni parola diventa una lista di numeri.", "Sono coordinate: un indirizzo su una mappa gigante.", None, "sorpreso"), 4.8),
     (scene(1, N, "LA MAPPA DEI SIGNIFICATI", "Parole simili stanno vicine.", None,
             scatter([(LIME, [("cane", .08, .10), ("gatto", .30, .22), ("criceto", .12, .42)]),
                      (BLUE, [("pizza", .62, .05), ("pasta", .80, .25)]),
                      (ORANGE, [("auto", .58, .70), ("moto", .80, .86)])]), "felice", pix_h=240), 5.6),
     (scene(2, N, "UN ESEMPIO FAMOSO", "re − uomo + donna ≈ regina", "Con i numeri si può persino «fare i calcoli» con i significati.", None, "sorpreso"), 4.8),
     (scene(3, N, "PERCHÉ TI INTERESSA", "È così che funzionano ricerca e consigli.", "Trova «scarpe da corsa» anche se scrivi «sneakers per il running».", None, "felice"), 5.0)])

REELS["diffusione"] = build(
    hook(["Come nasce", "un'immagine", "dal nulla?"], [TXT, TXT, LIME], "Il segreto dei generatori di immagini."),
    [(scene(0, N, "ALLENAMENTO", "Sporcano le foto di rumore.", "Passo dopo passo, finché resta solo «neve» casuale.", None, "sorpreso"), 4.6),
     (scene(1, N, "IL MODELLO IMPARA", "A togliere il rumore.", "Un passo alla volta, prova a indovinare cosa c'era sotto.", None, "neutro"), 4.4),
     (scene(2, N, "PER CREARE", "Parte dal rumore puro…", "…e lo ripulisce seguendo il tuo testo.", diffusion(), "felice", pix_h=0), 5.6),
     (scene(3, N, "PERCHÉ TI INTERESSA", "Ogni parola del prompt guida la pulizia.", "Stile, luce, inquadratura: più li descrivi, più l'immagine è tua.", None, "felice"), 5.0)])

REELS["rag"] = build(
    hook(["Come fa un chatbot", "a conoscere", "i tuoi documenti?"], [TXT, TXT, LIME], "Non li ha imparati a memoria."),
    [(scene(0, N, "SI CHIAMA RAG", "Prima cerca, poi risponde.", None, steps(["Cerca i pezzi di documento giusti", "Li legge insieme alla domanda", "Risponde basandosi su quelli"], fs=38), "sorpreso"), 6.0),
     (scene(1, N, "L'ANALOGIA", "Un esame a libro aperto.", "Invece di ricordare tutto, va a consultare la pagina giusta.", None, "felice"), 4.6),
     (scene(2, N, "IL LIMITE", "Se trova la pagina sbagliata, sbaglia.", "La risposta è buona quanto i documenti che recupera.", None, "perplesso", ORANGE), 4.8),
     (scene(3, N, "PERCHÉ TI INTERESSA", "Risposte aggiornate e con le fonti.", "È la tecnica dietro i chatbot aziendali e le IA che citano i link.", None, "felice"), 5.0)])

if __name__ == "__main__":
    import askq
    mode = sys.argv[1]; names = sys.argv[2:] or list(REELS)
    if mode == "stills":
        for nm in names:
            sc = REELS[nm]; m = Image.new("RGB", (len(sc) * 270, 480))
            for i, (n, fn, dur) in enumerate(sc): m.paste(fn(dur * 0.85).resize((270, 480)), (i * 270, 0))
            m.save(f"/home/claude/adv_{nm}.png")
    else:
        for nm in names:
            out = f"/home/claude/adv/{nm}"; os.makedirs(out, exist_ok=True)
            for n, fn, dur in REELS[nm]: render(n, fn, dur, out)
            lst = "".join(f"file '{out}/{n}.mp4'\n" for n, _, _ in REELS[nm]) + "file '/home/claude/final/q.mp4'\n"
            open(f"{out}/list.txt", "w").write(lst)
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{out}/list.txt", "-c", "copy", f"{out}/final.mp4"], check=True)
            print(nm, "ok")
