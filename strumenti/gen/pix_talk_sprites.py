import sys; sys.path.insert(0, "/home/claude/gen")
import pix_sprites as ps  # reuses body() ; importing runs it again harmlessly
from pix import LIME, BG, TXT
from playwright.sync_api import sync_playwright
def talk(ry):
    eyes = "".join(f'<path d="M{x-16} 221 Q{x} 197 {x+16} 221" fill="none" stroke="{TXT}" stroke-width="9" stroke-linecap="round"/>' for x in (166, 234))
    return f'''<svg viewBox="45 45 310 380" width="620" height="760" xmlns="http://www.w3.org/2000/svg">
<path d="M200 50 C320 50 350 150 350 250 C350 350 290 400 200 400 C110 400 50 350 50 250 C50 150 80 50 200 50 Z" fill="{LIME}"/>
<rect x="95" y="160" width="210" height="130" rx="65" fill="{BG}"/>{eyes}
<ellipse cx="200" cy="255" rx="{14 + ry*0.3}" ry="{ry}" fill="{LIME}"/>
<path d="M120 110 Q150 80 185 78" fill="none" stroke="#F4FFC9" stroke-width="12" stroke-linecap="round"/>
<ellipse cx="150" cy="405" rx="30" ry="14" fill="#B8E02A"/><ellipse cx="250" cy="405" rx="30" ry="14" fill="#B8E02A"/></svg>'''
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg = b.new_page(viewport={"width": 620, "height": 760})
    for name, ry in [("parla1", 5), ("parla2", 11), ("parla3", 17)]:
        pg.set_content(f'<html><body style="margin:0;background:transparent">{talk(ry)}</body></html>')
        pg.screenshot(path=f"/home/claude/pix/{name}.png", omit_background=True)
    b.close()
