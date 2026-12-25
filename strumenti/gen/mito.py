import sys, json
sys.path.insert(0, "/home/claude/gen")
from reel import W, H, BG, CARD, LINE, TXT, SOFT, MUTED, LIME, ORANGE, TITLE, SEMI, BODY, text_c
from reels23 import wrap
from PIL import Image, ImageDraw
import reel0b as P

REPO = "/home/claude/reel-ia-inpratica"

def lines_c(d, y, s, font, col, lh, maxw):
    for i, l in enumerate(wrap(d, s, font, maxw)):
        text_c(d, y + i * lh, l, font, col)
    return y + len(wrap(d, s, font, maxw)) * lh

def story(day, stmt, prev=None):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    text_c(d, 200, "MITO O VERITÀ?", TITLE(64), LIME)
    y = 300
    if prev:
        ps, ans, why = prev
        d.rounded_rectangle((90, y, W - 90, y + 390), radius=36, fill=(20, 24, 31), outline=LINE, width=2)
        text_c(d, y + 28, "LA RISPOSTA DI IERI", SEMI(34), MUTED)
        lines_c(d, y + 78, f"«{ps}»", BODY(36), SOFT, 46, W - 300)
        col = LIME if ans == "VERITÀ" else ORANGE
        text_c(d, y + 200, ans, TITLE(58), col)
        lines_c(d, y + 280, why, BODY(32), SOFT, 40, W - 300)
        y += 430
    else:
        y += 60
    d.rounded_rectangle((90, y, W - 90, y + 420), radius=48, fill=CARD, outline=LINE, width=3)
    ls = wrap(d, stmt, TITLE(66), W - 300)
    ty = y + 210 - len(ls) * 42
    for i, l in enumerate(ls): text_c(d, ty + i * 84, l, TITLE(66), TXT)
    y += 470
    bw = 360
    d.rounded_rectangle((W / 2 - bw - 20, y, W / 2 - 20, y + 120), radius=60, fill=ORANGE)
    d.rounded_rectangle((W / 2 + 20, y, W / 2 + bw + 20, y + 120), radius=60, fill=LIME)
    for cx, s in ((W / 2 - 20 - bw / 2, "MITO"), (W / 2 + 20 + bw / 2, "VERITÀ")):
        tw = d.textlength(s, font=TITLE(56)); d.text((cx - tw / 2, y + 28), s, font=TITLE(56), fill=BG)
    text_c(d, y + 160, "Rispondi a questa storia:", BODY(42), SOFT)
    text_c(d, y + 215, "domani sera la risposta!", BODY(42), SOFT)
    P.pix(im, W / 2, 1745, 260, "perplesso")
    text_c(d, 1790, "@ia.inpratica", SEMI(36), MUTED)
    im.save(f"{REPO}/storie/{day}-mito.jpg", quality=92)

M = [
 ("2026-12-15", "Un'IA può guardare una foto e descrivere cosa c'è dentro.", "VERITÀ",
  "Le IA «multimodali» leggono testo e immagini insieme."),
 ("2026-12-16", "Un chatbot ricorda per sempre tutto quello che gli hai scritto.", "MITO",
  "Tiene a mente solo una parte limitata della conversazione: il «contesto»."),
 ("2026-12-17", "Un'IA può inventare una citazione con un autore e un libro veri.", "VERITÀ",
  "Si chiama «allucinazione»: il testo suona giusto ma non è verificato."),
 ("2026-12-18", "Per un'IA, le parole «re» e «regina» sono vicine tra loro.", "VERITÀ",
  "Nella sua mappa dei significati, parole simili stanno vicine."),
 ("2026-12-19", "Le immagini fatte dall'IA sono foto copiate da internet.", "MITO",
  "Nascono da rumore casuale, ripulito passo dopo passo."),
 ("2026-12-20", "Le IA più grandi non sbagliano mai.", "MITO",
  "Anche i modelli più grandi possono sbagliare: va sempre controllato."),
]
if __name__ == "__main__":
    for i, (day, s, a, w) in enumerate(M):
        prev = (M[i - 1][1], M[i - 1][2], M[i - 1][3]) if i else None
        story(day, s, prev)
    cal = json.load(open(f"{REPO}/calendario.json"))
    ans = {m[0]: (m[2], m[3]) for m in M}
    for e in cal:
        if e["data"] in ans:
            e["storia_notte"] = f"storie/{e['data']}-mito.jpg"
            e["mito_risposta"] = ans[e["data"]][0]; e["mito_perche"] = ans[e["data"]][1]
    json.dump(cal, open(f"{REPO}/calendario.json", "w"), ensure_ascii=False, indent=1)
    from PIL import Image as I
    m = I.new("RGB", (720, 640))
    m.paste(I.open(f"{REPO}/storie/2026-12-15-mito.jpg").resize((360, 640)), (0, 0))
    m.paste(I.open(f"{REPO}/storie/2026-12-16-mito.jpg").resize((360, 640)), (360, 0))
    m.save("/home/claude/prev7.png"); print("ok")
