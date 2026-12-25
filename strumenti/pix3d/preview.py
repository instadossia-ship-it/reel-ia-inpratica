import sys, math, time
sys.path.insert(0, "/home/claude/pix3d")
from scene import *

def panel(im, d):
    from PIL import ImageFont
    d.rectangle((0, 0, 1200, 800), fill=(10, 30, 60))
    for i in range(0, 1200, 60): d.line([(i, 0), (i, 800)], fill=(20, 50, 90), width=2)
    for j in range(0, 800, 60): d.line([(0, j), (1200, j)], fill=(20, 50, 90), width=2)
    f = ImageFont.truetype("/home/claude/fonts/Nunito.ttf", 64); f.set_variation_by_axes([900])
    xs = [200, 600, 1000]; labels = ["Gioca", "Vince?", "Migliora"]; cols = [(212, 255, 58), (90, 200, 255), (255, 170, 80)]
    for x, l, c in zip(xs, labels, cols):
        d.ellipse((x - 120, 260, x + 120, 500), outline=c, width=14)
        w = d.textlength(l, font=f); d.text((x - w / 2, 340), l, font=f, fill=(255, 255, 255))
    for a, b in ((320, 480), (720, 880)): d.line([(a, 380), (b, 380)], fill=(255, 255, 255), width=10); d.polygon([(b, 380), (b - 30, 362), (b - 30, 398)], fill=(255, 255, 255))
    d.arc((200, 420, 1000, 760), 20, 160, fill=(212, 255, 58), width=10)

shot = sys.argv[1] if len(sys.argv) > 1 else "hero"
reset(); lights(); environment(panel)
if shot == "hero":
    build_pix((-0.9, 0, 0), "curioso", arm_r=(1.95, -0.2, 3.0), arm_l=(-1.6, -0.5, 0.9), tilt=math.radians(22), look=(0.14, 0.08), point_r=(3.4, 8.9, 5.4))
    camera((0.2, -12.5, 4.0), (0.6, 2.0, 3.4), lens=34, focus=12.3, fstop=2.0)
else:
    build_pix((0, 0, 0), "sorpreso", arm_r=(1.25, -1.15, 2.35), arm_l=(-1.25, -1.15, 2.35))
    camera((0.8, -9.0, 2.6), (0, 0, 2.1), lens=50, focus=8.2, fstop=1.8)
t = time.time(); render(f"/home/claude/pix3d/{shot}.png", samples=int(sys.argv[2]) if len(sys.argv) > 2 else 40); print("render", time.time() - t)
