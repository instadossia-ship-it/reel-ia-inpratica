import sys, re
sys.path.insert(0, "/home/claude/gen")
import veg
from playwright.sync_api import sync_playwright

f = veg.veggie("big")
inner = "".join(f("flex"))
logo_svg = '<svg viewBox="25 -50 250 250" xmlns="http://www.w3.org/2000/svg"><rect x="-100" y="-100" width="500" height="500" fill="#FFE3D2"/>' + inner + '</svg>'

def sized(w):
    return logo_svg.replace('<svg ', '<svg width="%d" height="%d" aria-hidden="true" ' % (w, w), 1)

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={"width": 1080, "height": 1080})
    pg.set_content("<html><body style='margin:0'>" + sized(1080) + "</body></html>")
    pg.screenshot(path="/home/claude/fit/Logo Big Carrot.jpg", type="jpeg", quality=95)
    pg.set_viewport_size({"width": 540, "height": 540})
    pg.set_content("<html><body style='margin:0'><div style='width:540px;height:540px;border-radius:270px;overflow:hidden'>" + sized(540) + "</div></body></html>")
    pg.screenshot(path="/home/claude/fit/logo_round.png")
    b.close()

p = "/home/claude/fit/project/Main.dc.html"
s = open(p).read()
new = '<div style="width: 180px; height: 180px; border-radius: 90px; overflow: hidden; flex-shrink: 0">' + sized(180) + '</div>\n'
s2 = re.sub(r'<div style="width: 180px; height: 180px; border-radius: 90px; background: #FF5A36;.*?</span>\n    </div>\n', lambda m: new, s, count=1, flags=re.S)
s2 = s2.replace("Nuova routine ogni giorno ↓", "Con Big Carrot, una nuova routine ogni giorno ↓")
open(p, "w").write(s2)
print(s2 != s, "Big Carrot" in s2)
