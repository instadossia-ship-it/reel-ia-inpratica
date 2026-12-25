import re, glob, os, sys
from playwright.sync_api import sync_playwright
SRC="/home/claude/ig/project"; OUT="/home/claude/export"
FONTS="""<style>
@font-face{font-family:'Space Grotesk';font-weight:500;src:url(fonts/space-grotesk-latin-500-normal.woff2)}
@font-face{font-family:'Space Grotesk';font-weight:700;src:url(fonts/space-grotesk-latin-700-normal.woff2)}
@font-face{font-family:Inter;font-weight:400;src:url(fonts/inter-latin-400-normal.woff2)}
@font-face{font-family:Inter;font-weight:500;src:url(fonts/inter-latin-500-normal.woff2)}
@font-face{font-family:Inter;font-weight:600;src:url(fonts/inter-latin-600-normal.woff2)}
@font-face{font-family:Inter;font-weight:700;src:url(fonts/inter-latin-700-normal.woff2)}
body{margin:0}</style>"""
names=sys.argv[1:] or ["Post1-1","Post1-2","Post1-3","Post1-4","Post2-1","Post2-2","Post3","Main"]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg=b.new_page(viewport={"width":1080,"height":1350})
    for n in names:
        s=open(f"{SRC}/{n}.dc.html").read()
        body=re.search(r"</helmet>(.*)</x-dc>",s,re.S).group(1).replace("{{accent}}","#D4FF3A")
        html=f"<!doctype html><html><head><meta charset=utf-8>{FONTS}</head><body>{body}</body></html>"
        path=f"{OUT}/{n}.html"; open(path,"w").write(html)
        pg.goto("file://"+path); pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(200)
        pg.screenshot(path=f"{OUT}/{n}.jpg",type="jpeg",quality=95,full_page=True)
    b.close()
