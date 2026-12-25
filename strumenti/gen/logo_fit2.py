import sys, math
sys.path.insert(0, "/home/claude/gen")
import veg
from playwright.sync_api import sync_playwright

f = veg.veggie("big")
carrot = "".join(f("flex")).replace('fill="#139C8C"', 'fill="#FFD84A"')

# 1000x1000 logo canvas
rays = []
for i in range(24):
    a0, a1 = math.radians(i * 15), math.radians(i * 15 + 7.5)
    rays.append('<path d="M500 470 L%.0f %.0f L%.0f %.0f Z" fill="#17B3A1"/>' % (500 + 900 * math.cos(a0), 470 + 900 * math.sin(a0), 500 + 900 * math.cos(a1), 470 + 900 * math.sin(a1)))
spark = ''.join('<path d="M%d %d l%d %d" stroke="#FFD84A" stroke-width="16" stroke-linecap="round"/>' % t for t in
                [(170, 250, -45, -35), (150, 330, -60, 0), (175, 410, -45, 30), (830, 250, 45, -35), (850, 330, 60, 0), (825, 410, 45, 30)])
svg = f'''<svg viewBox="0 0 1000 1000" width="1000" height="1000" xmlns="http://www.w3.org/2000/svg">
<defs><style>@font-face{{font-family:R;src:url(rubik900.woff2)}}</style></defs>
<rect width="1000" height="1000" fill="#139C8C"/>{"".join(rays)}
<circle cx="500" cy="470" r="300" fill="#FFF6EC" opacity="0.18"/>
{spark}
<g transform="translate(500 520) scale(2.15) translate(-150 -150)">{carrot}</g>
<g transform="rotate(-5 500 790)">
  <rect x="215" y="725" width="570" height="128" rx="30" fill="#FF5A36" stroke="#1B1B1F" stroke-width="12"/>
  <text x="500" y="818" text-anchor="middle" font-family="R" font-size="84" fill="#FFFFFF" stroke="#1B1B1F" stroke-width="5" paint-order="stroke" letter-spacing="2">MUOVITI IN 5</text>
</g>
</svg>'''

html = "<html><body style='margin:0'>" + svg + "</body></html>"
open("/home/claude/fit/logo2.html", "w").write(html)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={"width": 1000, "height": 1000})
    pg.goto("file:///home/claude/fit/logo2.html"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
    pg.screenshot(path="/home/claude/fit/Logo Big Carrot.jpg", type="jpeg", quality=95)
    b.close()
from PIL import Image, ImageDraw
im = Image.open("/home/claude/fit/Logo Big Carrot.jpg").resize((500, 500))
m = Image.new("L", (500, 500), 0); ImageDraw.Draw(m).ellipse((0, 0, 499, 499), fill=255)
out = Image.new("RGB", (500, 500), "white"); out.paste(im, (0, 0), m); out.save("/home/claude/fit/logo2_round.png")
print("ok")
