import sys
sys.path.insert(0, "/home/claude/gen")
from pix import face, LIME, BG, TXT
from playwright.sync_api import sync_playwright
def body(expr):
    f = face(200, 215, 1, expr, TXT, LIME) if expr != "chiusi" else \
        f'<rect x="150" y="210" width="34" height="10" rx="5" fill="{TXT}"/><rect x="216" y="210" width="34" height="10" rx="5" fill="{TXT}"/>' \
        f'<path d="M184 253 Q200 263 216 253" fill="none" stroke="{LIME}" stroke-width="7" stroke-linecap="round"/>'
    return f'''<svg viewBox="45 45 310 380" width="620" height="760" xmlns="http://www.w3.org/2000/svg">
<path d="M200 50 C320 50 350 150 350 250 C350 350 290 400 200 400 C110 400 50 350 50 250 C50 150 80 50 200 50 Z" fill="{LIME}"/>
<rect x="95" y="160" width="210" height="130" rx="65" fill="{BG}"/>{f}
<path d="M120 110 Q150 80 185 78" fill="none" stroke="#F4FFC9" stroke-width="12" stroke-linecap="round"/>
<ellipse cx="150" cy="405" rx="30" ry="14" fill="#B8E02A"/><ellipse cx="250" cy="405" rx="30" ry="14" fill="#B8E02A"/></svg>'''
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg = b.new_page(viewport={"width": 620, "height": 760})
    for e in ["neutro", "felice", "sorpreso", "perplesso", "chiusi"]:
        pg.set_content(f'<html><body style="margin:0;background:transparent">{body(e)}</body></html>')
        pg.screenshot(path=f"/home/claude/pix/{e}.png", omit_background=True)
    b.close()
