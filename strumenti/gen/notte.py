import sys, math, random, json, os, subprocess
sys.path.insert(0, "/home/claude/gen")
from reel import W, H, BG, CARD, LINE, TXT, SOFT, MUTED, LIME, TITLE, SEMI, BODY, text_c, prog, clamp
from reels23 import wrap
from PIL import Image, ImageDraw
import reel0b as P

REPO = "/home/claude/reel-ia-inpratica"
NIGHT = (9, 11, 20)
FPS, DUR = 30, 6.5
rnd = random.Random(7)
STARS = [(rnd.uniform(40, W - 40), rnd.uniform(120, 1700), rnd.uniform(2, 5), rnd.uniform(0, 6.28)) for _ in range(70)]

def frame(t, teaser):
    im = Image.new("RGB", (W, H), NIGHT); d = ImageDraw.Draw(im)
    for x, y, r, ph in STARS:
        a = 0.35 + 0.65 * (0.5 + 0.5 * math.sin(t * 2.5 + ph))
        c = tuple(int(NIGHT[i] + (TXT[i] - NIGHT[i]) * a) for i in range(3))
        d.ellipse((x - r, y - r, x + r, y + r), fill=c)
    # moon
    mx, my = 860, 300 + 8 * math.sin(t * 1.2)
    d.ellipse((mx - 80, my - 80, mx + 80, my + 80), fill=(244, 240, 200))
    d.ellipse((mx - 45, my - 95, mx + 115, my + 65), fill=NIGHT)
    text_c(d, 420, "BUONANOTTE DA PIX", SEMI(46), LIME)
    text_c(d, 500, "Domani alle 13:10:", BODY(46), SOFT)
    y = 580
    for i, l in enumerate(wrap(d, teaser, TITLE(84), W - 200)):
        if t > 0.3 + i * 0.25: text_c(d, y, l, TITLE(84), TXT, a=prog(t, 0.3 + i * 0.25, 0.9 + i * 0.25)); y += 100
    # Pix falls asleep: yawn (sorpreso) -> eyes closed, slow breathing
    expr = "neutro" if t < 1.2 else ("sorpreso" if t < 1.9 else "chiusi")
    breath = 0.03 * math.sin(t * 2.4) if t > 1.9 else 0
    P.pix(im, W / 2, 1480, 380, expr, breath, 0, P.blink_at(t, [0.6]))
    # Zzz
    if t > 2.2:
        for k in range(3):
            ph = ((t - 2.2) * 0.55 + k / 3) % 1
            a = math.sin(ph * math.pi)
            c = tuple(int(NIGHT[i] + (LIME[i] - NIGHT[i]) * a) for i in range(3))
            x = 680 + ph * 160 + 20 * math.sin(t * 3 + k); yy = 1150 - ph * 260
            d.text((x, yy), "z", font=TITLE(int(44 + ph * 40)), fill=c)
    if t > 2.5: text_c(d, 1580, "Sogni d'oro, anche ai robot", BODY(44), SOFT, a=prog(t, 2.5, 3.2))
    text_c(d, 1760, "@ia.inpratica", SEMI(40), MUTED)
    return im

def render(day, teaser):
    out = f"{REPO}/storie/{day}-buonanotte.mp4"; tmp = f"/home/claude/{day}-bn.tmp.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", tmp]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): pr.stdin.write(frame(i / FPS, teaser).tobytes())
    pr.stdin.close(); assert pr.wait() == 0
    os.replace(tmp, out)

TEASERS = {
 "2026-12-15": "ChatGPT sa davvero cosa sta dicendo?",
 "2026-12-16": "Perché l'IA a volte inventa le cose?",
 "2026-12-17": "Come fa l'IA a capire i significati?",
 "2026-12-18": "Come nasce un'immagine dal nulla?",
 "2026-12-19": "Come fa un chatbot a leggere i tuoi documenti?",
 "2026-12-20": "Inizia una nuova settimana di reel!",
}
if __name__ == "__main__":
    if "--prev" in sys.argv:
        m = Image.new("RGB", (1080, 640))
        for i, t in enumerate([0.5, 1.6, 4.0]): m.paste(frame(t, TEASERS["2026-12-16"]).resize((360, 640)), (i * 360, 0))
        m.save("/home/claude/prev6.png"); sys.exit()
    for d_, tz in TEASERS.items(): render(d_, tz)
    cal = json.load(open(f"{REPO}/calendario.json"))
    for e in cal:
        if e["data"] in TEASERS: e["storia_notte"] = f"storie/{e['data']}-buonanotte.mp4"
    json.dump(cal, open(f"{REPO}/calendario.json", "w"), ensure_ascii=False, indent=1)
    print("ok")
