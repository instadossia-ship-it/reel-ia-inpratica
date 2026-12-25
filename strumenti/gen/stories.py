import sys, os, json
sys.path.insert(0, "/home/claude/gen")
from reel import W, H, BG, CARD, LINE, TXT, SOFT, MUTED, LIME, TITLE, SEMI, BODY, text_c
from reels23 import wrap
from PIL import Image, ImageDraw
import reel0b as P

OUT = "/home/claude/reel-ia-inpratica/storie"
os.makedirs(OUT, exist_ok=True)

def para(d, y, s, font, col, lh, maxw=W - 180):
    for i, l in enumerate(wrap(d, s, font, maxw)):
        text_c(d, y + i * lh, l, font, col); last = y + (i + 1) * lh
    return last

def story_reel(day, title_lines, sub):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    text_c(d, 330, "NUOVO REEL", SEMI(44), LIME)
    y = 430
    for i, l in enumerate(title_lines):
        text_c(d, y, l, TITLE(104), LIME if i == len(title_lines) - 1 else TXT); y += 122
    y = para(d, y + 40, sub, BODY(48), SOFT, 66)
    w = 640; d.rounded_rectangle(((W - w) / 2, y + 60, (W + w) / 2, y + 190), radius=65, fill=LIME)
    text_c(d, y + 92, "Guardalo sul profilo", TITLE(54), BG)
    P.pix(im, W / 2, 1560, 420, "felice")
    text_c(d, 1650, "@ia.inpratica", SEMI(40), MUTED)
    im.save(f"{OUT}/{day}-reel.jpg", quality=92)

def story_fact(day, fact):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    text_c(d, 330, "LO SAPEVI?", SEMI(48), LIME)
    d.rounded_rectangle((90, 420, W - 90, 1060), radius=48, fill=CARD, outline=LINE, width=3)
    para(d, 500, fact, TITLE(66), TXT, 84, maxw=W - 300)
    text_c(d, 1110, "Hai una domanda sull'IA?", TITLE(56), LIME)
    text_c(d, 1185, "Rispondi a questa storia: ti rispondo io!", BODY(42), SOFT)
    P.pix(im, W / 2, 1600, 330, "sorpreso")
    text_c(d, 1680, "@ia.inpratica", SEMI(40), MUTED)
    im.save(f"{OUT}/{day}-curiosita.jpg", quality=92)

DAYS = {
 "2026-12-16": (["ChatGPT sa cosa", "sta dicendo?"], "Ti spiego come nasce ogni sua risposta, una parola alla volta.",
                "ChatGPT scrive una risposta un pezzo alla volta: ogni pezzo viene scelto guardando tutti quelli venuti prima."),
 "2026-12-17": (["Perché l'IA", "inventa cose?"], "Le «allucinazioni» spiegate in 25 secondi.",
                "Un'IA può inventare citazioni, libri e link che sembrano veri. Prima di fidarti, controlla sempre la fonte."),
 "2026-12-18": (["Come l'IA capisce", "i significati"], "Le parole diventano punti su una mappa gigante.",
                "Per un'IA ogni parola è una lunga lista di numeri: centinaia o anche migliaia, come le coordinate di un punto."),
 "2026-12-19": (["Come nasce", "un'immagine?"], "Dal rumore puro a un disegno, passo dopo passo.",
                "I generatori di immagini partono da rumore casuale: per questo lo stesso prompt può dare immagini sempre diverse."),
 "2026-12-20": (["Come un chatbot", "legge i documenti"], "Si chiama RAG: un esame a libro aperto.",
                "Molti chatbot aziendali non imparano i documenti a memoria: li cercano e li leggono nel momento in cui fai la domanda."),
}
if __name__ == "__main__":
    for day, (tl, sub, fact) in DAYS.items():
        story_reel(day, tl, sub); story_fact(day, fact)
    # add to calendar
    cal = json.load(open("/home/claude/reel-ia-inpratica/calendario.json"))
    for e in cal:
        if e["data"] in DAYS:
            e["storia_pomeriggio"] = f"storie/{e['data']}-reel.jpg"
            e["storia_sera"] = f"storie/{e['data']}-curiosita.jpg"
    json.dump(cal, open("/home/claude/reel-ia-inpratica/calendario.json", "w"), ensure_ascii=False, indent=1)
    a = Image.open(f"{OUT}/2026-12-17-reel.jpg").resize((360, 640)); b = Image.open(f"{OUT}/2026-12-17-curiosita.jpg").resize((360, 640))
    m = Image.new("RGB", (720, 640)); m.paste(a, (0, 0)); m.paste(b, (360, 0)); m.save("/home/claude/story_prev.png")
    print("ok")
