import os, sys, math, subprocess
sys.path.insert(0, "/home/claude/gen")
import reel0b as P
from reel import W, H, BG, TXT, SOFT, LIME, TITLE, BODY, prog, text_c, footer, render
from PIL import Image, ImageDraw

def s_q(t):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    P.lines(d, t, [("Hai una domanda", TXT), ("sull'IA?", LIME)], 470, 120, 140)
    text_c(d, 780, "Scrivila nei commenti:", BODY(50), SOFT, prog(t, 0.7, 1.1))
    text_c(d, 850, "ti rispondo io!", BODY(50), SOFT, prog(t, 0.9, 1.3))
    hop = abs(math.sin((t - 1.1) * math.pi * 1.8)) * 45 if 1.1 < t < 2.2 else 0
    P.pix(im, W / 2, P.FEET, P.PH, "sorpreso" if t < 0.9 else "felice",
          0.04 * math.sin(t * 10) if hop else 0, hop, P.blink_at(t, [0.5, 2.6]))
    footer(d, prog(t, 0, 0.3))
    return im

if __name__ == "__main__":
    out = "/home/claude/final"; os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 1:
        s_q(1.6).resize((540, 960)).save(f"{out}/q.png"); sys.exit()
    render("q", s_q, 3.2, out)
    q = f"{out}/q.mp4"
    jobs = {
        "Reel 0 - Benvenuto con Pix": ["/home/claude/r0b/" + x + ".mp4" for x in "abcd"] + [q, "/home/claude/r0b/e.mp4"],
        "Reel 1 - Il prompt perfetto": ["/home/claude/reel/" + x + ".mp4" for x in "abcd"] + [q],
        "Reel 2 - 5 cose noiose": ["/home/claude/r2/" + l.split()[1] for l in open("/home/claude/r2/list.txt")] + [q],
        "Reel 3 - 3 errori con l IA": ["/home/claude/r3/" + l.split()[1] for l in open("/home/claude/r3/list.txt")] + [q],
    }
    for name, files in jobs.items():
        lst = f"{out}/{name}.txt"
        open(lst, "w").write("".join(f"file '{f}'\n" for f in files))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", f"{out}/{name}.mp4"], check=True)
        print(name, subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{out}/{name}.mp4"], capture_output=True, text=True).stdout.strip())
