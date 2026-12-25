import sys, os, json, math, subprocess
sys.path.insert(0, "/home/claude/gen")
from reel import W, H, BG, CARD, LINE, TXT, SOFT, MUTED, LIME, TITLE, SEMI, BODY, text_c, prog, clamp
from reels23 import wrap
from PIL import Image, ImageDraw
import reel0b as P

REPO = "/home/claude/reel-ia-inpratica"
OUT = f"{REPO}/storie"

def para(d, y, s, font, col, lh, maxw=W - 180):
    last = y
    for i, l in enumerate(wrap(d, s, font, maxw)):
        text_c(d, y + i * lh, l, font, col); last = y + (i + 1) * lh
    return last

def story_quiz(day, q, opts, ans):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    text_c(d, 260, "QUIZ DEL GIORNO", SEMI(46), LIME)
    y = para(d, 350, q, TITLE(78), TXT, 96, maxw=W - 200)
    y += 50
    for k, o in zip("ABC", opts):
        d.rounded_rectangle((110, y, W - 110, y + 150), radius=40, fill=CARD, outline=LINE, width=3)
        d.ellipse((140, y + 35, 220, y + 115), fill=LIME)
        tw = d.textlength(k, font=TITLE(48)); d.text((180 - tw / 2, y + 45), k, font=TITLE(48), fill=BG)
        lines = wrap(d, o, BODY(42), W - 400)
        ty = y + 75 - len(lines) * 26
        for i, l in enumerate(lines): d.text((250, ty + i * 52), l, font=BODY(42), fill=TXT)
        y += 175
    text_c(d, y + 30, "Rispondi a questa storia con A, B o C", BODY(42), SOFT)
    text_c(d, y + 95, "La risposta nel reel delle 13:10!", TITLE(56), LIME)
    P.pix(im, W / 2, 1700, 300, "perplesso")
    text_c(d, 1760, "@ia.inpratica", SEMI(40), MUTED)
    im.save(f"{OUT}/{day}-quiz.jpg", quality=92)

def story_word(day, word, sub, expl):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    text_c(d, 300, "PAROLA IA DEL GIORNO", SEMI(46), LIME)
    text_c(d, 420, word, TITLE(130), LIME)
    text_c(d, 590, sub, BODY(44), MUTED)
    d.rounded_rectangle((90, 690, W - 90, 1160), radius=48, fill=CARD, outline=LINE, width=3)
    para(d, 770, expl, TITLE(58), TXT, 76, maxw=W - 300)
    text_c(d, 1215, "Domani un'altra parola. Salvala!", BODY(44), SOFT)
    P.pix(im, W / 2, 1700, 330, "felice")
    text_c(d, 1760, "@ia.inpratica", SEMI(40), MUTED)
    im.save(f"{OUT}/{day}-parola.jpg", quality=92)

# --- Pix dietro le quinte: short animated videos ---
FPS, DUR = 30, 7.5

def bq_montaggio(t):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    text_c(d, 300, "DIETRO LE QUINTE", SEMI(46), LIME)
    text_c(d, 390, "Pix sta montando", TITLE(84), TXT)
    text_c(d, 490, "il reel di domani...", TITLE(84), TXT)
    # film strip scrolling
    off = (t * 220) % 260
    d.rectangle((0, 660, W, 900), fill=CARD)
    for i in range(-1, 6):
        x = i * 260 - off
        d.rounded_rectangle((x + 20, 690, x + 240, 870), radius=18, fill=LINE)
        for j in range(4):
            d.rectangle((x + 30 + j * 55, 668, x + 60 + j * 55, 682), fill=BG)
            d.rectangle((x + 30 + j * 55, 878, x + 60 + j * 55, 892), fill=BG)
    # progress bar
    p = clamp(t / 5.2)
    d.rounded_rectangle((140, 1010, W - 140, 1070), radius=30, fill=CARD, outline=LINE, width=3)
    if p > 0.02: d.rounded_rectangle((146, 1016, 146 + (W - 292) * p, 1064), radius=24, fill=LIME)
    if p < 1: text_c(d, 1100, f"{int(p * 100)}%", SEMI(50), SOFT)
    else: text_c(d, 1100, "Fatto! Domani alle 13:10", TITLE(62), LIME, a=prog(t, 5.2, 5.6))
    done = t > 5.2
    hop = abs(math.sin((t - 5.2) * 9)) * 40 * clamp(1 - (t - 5.6) / 1.2) if done else 0
    P.pix(im, W / 2, 1640, 360, "felice" if done else "neutro",
          0.03 * math.sin(t * 7) if not done else 0, P.bob(t, 6) + hop, P.blink_at(t, [1.4, 3.6]))
    text_c(d, 1720, "@ia.inpratica", SEMI(40), MUTED)
    return im

def note(d, x, y, s, a):
    c = tuple(int(BG[i] + (LIME[i] - BG[i]) * a) for i in range(3))
    d.ellipse((x - s, y - s * 0.75, x + s, y + s * 0.75), fill=c)
    d.rectangle((x + s - 8, y - s * 3.2, x + s, y), fill=c)
    d.polygon([(x + s, y - s * 3.2), (x + s + s * 1.2, y - s * 2.4), (x + s, y - s * 2.2)], fill=c)

def bq_musica(t):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    text_c(d, 300, "DIETRO LE QUINTE", SEMI(46), LIME)
    text_c(d, 390, "Pix compone", TITLE(84), TXT)
    text_c(d, 490, "la musica dei reel", TITLE(84), TXT)
    for k in range(7):
        ph = (t * 0.45 + k / 7) % 1
        x = (190 + (k * 53) % 150 if k % 2 else 760 + (k * 71) % 150) + 25 * math.sin(t * 2 + k)
        y = 1340 - ph * 560
        note(d, x, y, 34 + (k % 3) * 8, clamp(math.sin(ph * math.pi) * 1.3))
    # equalizer bars
    for i in range(14):
        h = 40 + 110 * abs(math.sin(t * (2.1 + i * 0.37) + i))
        x = 160 + i * 56
        d.rounded_rectangle((x, 1480 - h, x + 36, 1480), radius=10, fill=LIME if i % 2 == 0 else SOFT)
    text_c(d, 1520, "Lofi originale, fatta in casa da Pix", BODY(42), SOFT)
    beat = abs(math.sin(t * math.pi * 78 / 60))
    P.pix(im, W / 2, 1220, 330, "chiusi" if (t % 3) < 1.6 else "felice", 0.05 * beat, beat * 14)
    text_c(d, 1720, "@ia.inpratica", SEMI(40), MUTED)
    return im

def render_video(name, fn, audio=None):
    out = f"{OUT}/{name}.mp4"; tmp = f"/home/claude/{name}.tmp.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-"]
    if audio: cmd += ["-ss", "3", "-t", str(DUR), "-i", audio, "-af", f"afade=t=in:d=0.4,afade=t=out:st={DUR-0.8}:d=0.8", "-c:a", "aac", "-b:a", "160k"]
    cmd += ["-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-shortest", tmp]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): pr.stdin.write(fn(i / FPS).tobytes())
    pr.stdin.close(); assert pr.wait() == 0
    os.replace(tmp, out)

QUIZ = {
 "2026-12-16": ("Come sceglie ChatGPT la parola successiva?", ["La cerca su Google", "Calcola quale è la più probabile", "La copia da un testo salvato"], "B"),
 "2026-12-17": ("Perché l'IA a volte inventa citazioni e libri?", ["Scrive ciò che suona giusto, senza verificarlo", "Vuole ingannarti", "Ha preso un virus"], "A"),
 "2026-12-18": ("Per un'IA, cos'è la parola «gatto»?", ["Una foto di un gatto", "Una lunga lista di numeri", "La definizione del dizionario"], "B"),
 "2026-12-19": ("Da cosa parte un generatore di immagini?", ["Da una foto vera", "Da un disegno a matita", "Da rumore casuale"], "C"),
 "2026-12-20": ("Come fa un chatbot aziendale a conoscere i tuoi documenti?", ["Li cerca e li legge quando fai la domanda", "Li ha imparati tutti a memoria", "Non li conosce: tira a indovinare"], "A"),
}
WORDS = {
 "2026-12-16": ("Temperatura", "quanto rischia l'IA", "È una manopola: bassa, l'IA sceglie sempre le parole più probabili. Alta, osa parole meno ovvie e diventa più creativa."),
 "2026-12-18": ("Contesto", "la memoria a breve termine", "È quanta conversazione l'IA riesce a tenere a mente in una volta. Oltre quel limite, l'inizio viene dimenticato."),
 "2026-12-20": ("Fine-tuning", "la specializzazione", "Si prende un'IA già pronta e la si allena ancora su esempi specifici: come un corso di specializzazione dopo la laurea."),
}
from backstage import s_computer, s_dj
BACK = {"2026-12-17": ("dietro-computer", s_computer, None),
        "2026-12-19": ("dietro-dj", s_dj, f"{REPO}/musica/pix-lofi.mp3")}

if __name__ == "__main__":
    cal = json.load(open(f"{REPO}/calendario.json"))
    for day, (q, o, a) in QUIZ.items(): story_quiz(day, q, o, a)
    for day, w in WORDS.items(): story_word(day, *w)
    if "--video" in sys.argv:
        for day, (n, fn, au) in BACK.items(): render_video(f"{day}-{n}", fn, au)
    for e in cal:
        dd = e["data"]
        if dd in QUIZ:
            e["storia_mattina"] = f"storie/{dd}-quiz.jpg"
            e["risposta_quiz"] = QUIZ[dd][2]
        if dd in WORDS: e["storia_merenda"] = f"storie/{dd}-parola.jpg"
        if dd in BACK: e["storia_merenda"] = f"storie/{dd}-{BACK[dd][0]}.mp4"
    json.dump(cal, open(f"{REPO}/calendario.json", "w"), ensure_ascii=False, indent=1)
    print("ok")
