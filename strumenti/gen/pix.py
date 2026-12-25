import json, os
OUT="/home/claude/ig/project"
LIME="#D4FF3A"; BG="#0E1116"; CARD="#1A1F28"; LINE="#2A303B"; TXT="#F4F4EF"

def face(cx, cy, s, expr, eye, mouth=None):
    mouth = mouth or eye; e = []
    dx = 34*s
    if expr == "felice":
        for x in (cx-dx, cx+dx):
            e.append(f'<path d="M{x-16*s} {cy+6*s} Q{x} {cy-18*s} {x+16*s} {cy+6*s}" fill="none" stroke="{eye}" stroke-width="{9*s}" stroke-linecap="round"/>')
        e.append(f'<path d="M{cx-22*s} {cy+30*s} Q{cx} {cy+52*s} {cx+22*s} {cy+30*s}" fill="none" stroke="{mouth}" stroke-width="{8*s}" stroke-linecap="round"/>')
    elif expr == "sorpreso":
        for x in (cx-dx, cx+dx):
            e.append(f'<circle cx="{x}" cy="{cy}" r="{17*s}" fill="{eye}"/>')
        e.append(f'<ellipse cx="{cx}" cy="{cy+42*s}" rx="{11*s}" ry="{14*s}" fill="{mouth}"/>')
    elif expr == "perplesso":
        e.append(f'<rect x="{cx-dx-16*s}" y="{cy-5*s}" width="{32*s}" height="{10*s}" rx="{5*s}" fill="{eye}"/>')
        e.append(f'<circle cx="{cx+dx}" cy="{cy}" r="{14*s}" fill="{eye}"/>')
        e.append(f'<path d="M{cx+dx-18*s} {cy-30*s} L{cx+dx+18*s} {cy-38*s}" stroke="{eye}" stroke-width="{7*s}" stroke-linecap="round"/>')
        e.append(f'<path d="M{cx-24*s} {cy+40*s} l{12*s} {-8*s} l{12*s} {8*s} l{12*s} {-8*s} l{12*s} {8*s}" fill="none" stroke="{mouth}" stroke-width="{7*s}" stroke-linecap="round" stroke-linejoin="round"/>')
    else:  # neutro
        for x in (cx-dx, cx+dx):
            e.append(f'<rect x="{x-12*s}" y="{cy-22*s}" width="{24*s}" height="{44*s}" rx="{12*s}" fill="{eye}"/>')
        e.append(f'<path d="M{cx-16*s} {cy+38*s} Q{cx} {cy+48*s} {cx+16*s} {cy+38*s}" fill="none" stroke="{mouth}" stroke-width="{7*s}" stroke-linecap="round"/>')
    return "".join(e)

def robot(expr, size):
    # A: robottino con schermo
    return f'''<svg viewBox="0 0 400 440" width="{size}" height="{size*1.1}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
<line x1="200" y1="70" x2="200" y2="30" stroke="{LINE}" stroke-width="10" stroke-linecap="round"/><circle cx="200" cy="26" r="16" fill="{LIME}"/>
<rect x="70" y="70" width="260" height="210" rx="70" fill="#E9EBE4"/>
<rect x="100" y="100" width="200" height="150" rx="50" fill="{BG}"/>
{face(200, 165, 1, expr, LIME)}
<rect x="40" y="150" width="34" height="70" rx="17" fill="#C9CDD5"/><rect x="326" y="150" width="34" height="70" rx="17" fill="#C9CDD5"/>
<rect x="135" y="292" width="130" height="100" rx="40" fill="#E9EBE4"/>
<circle cx="200" cy="340" r="16" fill="{LIME}"/>
<rect x="145" y="396" width="40" height="30" rx="14" fill="#C9CDD5"/><rect x="215" y="396" width="40" height="30" rx="14" fill="#C9CDD5"/>
</svg>'''

def bolla(expr, size):
    # B: bolla lime con visiera
    return f'''<svg viewBox="0 0 400 440" width="{size}" height="{size*1.1}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
<ellipse cx="200" cy="420" rx="120" ry="12" fill="{LINE}"/>
<path d="M200 50 C320 50 350 150 350 250 C350 350 290 400 200 400 C110 400 50 350 50 250 C50 150 80 50 200 50 Z" fill="{LIME}"/>
<rect x="95" y="160" width="210" height="130" rx="65" fill="{BG}"/>
{face(200, 215, 1, expr, TXT, LIME)}
<path d="M120 110 Q150 80 185 78" fill="none" stroke="#F4FFC9" stroke-width="12" stroke-linecap="round"/>
<ellipse cx="150" cy="405" rx="30" ry="14" fill="#B8E02A"/><ellipse cx="250" cy="405" rx="30" ry="14" fill="#B8E02A"/>
</svg>'''

def fumetto(expr, size):
    # C: nuvoletta di chat
    return f'''<svg viewBox="0 0 400 440" width="{size}" height="{size*1.1}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
<path d="M90 60 H310 A60 60 0 0 1 370 120 V270 A60 60 0 0 1 310 330 H170 L100 400 L112 330 H90 A60 60 0 0 1 30 270 V120 A60 60 0 0 1 90 60 Z" fill="{CARD}" stroke="{LIME}" stroke-width="10" stroke-linejoin="round"/>
{face(200, 185, 1.15, expr, LIME)}
<rect x="300" y="268" width="12" height="36" rx="3" fill="{LIME}"/>
<circle cx="370" cy="70" r="12" fill="{LIME}"/><circle cx="345" cy="34" r="7" fill="{LIME}"/>
</svg>'''

VARS = [
 ("PixA", "Proposta A", "Il robottino", robot, "Un piccolo robot con uno schermo come faccia. Classico e subito riconoscibile come «assistente IA»; l'antenna lime richiama il colore del profilo."),
 ("PixB", "Proposta B", "La bolla", bolla, "Una bolla verde lime morbida con una visiera scura. È la più simpatica e «da mascotte»: tonda, semplice, si anima benissimo con salti e schiacciamenti."),
 ("PixC", "Proposta C", "Il fumetto", fumetto, "Una nuvoletta di chat con occhi e cursore che lampeggia. Richiama subito il «parlare con l'IA» ed è la più originale, ma un po' meno tenera."),
]
HEAD = open(f"{OUT}/Main.dc.html").read().split("<div style=")[0]  # head + helmet
for fn, tag, name, draw, desc in VARS:
    minis = "".join(f'<div style="display: flex; flex-direction: column; align-items: center; gap: 10px; padding: 20px 10px; background: {CARD}; border-radius: 28px; flex: 1">{draw(e, 200)}<span style="font-size: 26px; color: #C9CDD5">{e}</span></div>' for e in ("felice", "sorpreso", "perplesso"))
    body = f'''<div style="width: 1080px; height: 1350px; box-sizing: border-box; padding: 72px 88px; background: {BG}; color: {TXT}; font-family: Inter, sans-serif; display: flex; flex-direction: column; gap: 28px">
  <p style="margin: 0; font-size: 26px; font-weight: 600; letter-spacing: 4px; color: {LIME}">{tag.upper()}</p>
  <h1 style="margin: 0; font-family: 'Space Grotesk', sans-serif; font-weight: 700; font-size: 72px; line-height: 1; letter-spacing: -2px">Pix · {name}</h1>
  <div style="display: flex; justify-content: center">{draw("neutro", 420)}</div>
  <p style="margin: 0; font-size: 30px; line-height: 1.4; color: #C9CDD5">{desc}</p>
  <div style="display: flex; gap: 20px">{minis}</div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1080,"height":1350}}}}'>
class Component extends DCLogic {{
  renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''
    html = HEAD.replace("<title>Kit del profilo</title>", f"<title>Pix {tag}</title>") + body
    open(f"{OUT}/{fn}.dc.html", "w").write(html)

c = json.load(open(f"{OUT}/canvas.json"))
for i, (fn, tag, name, _, _) in enumerate(VARS):
    c["boards"][f"{fn}.dc.html"] = {"x": 1160 * (i + 1), "y": 0, "w": 1080, "h": 1350, "title": f"Pix · {tag} — {name}"}
    if f"{fn}.dc.html" not in c["order"]: c["order"].append(f"{fn}.dc.html")
c["notes"]["t0"]["text"] = "Identità del profilo e la mascotte Pix"; c["notes"]["t0"]["maxW"] = 4560
json.dump(c, open(f"{OUT}/canvas.json", "w"), ensure_ascii=False)
print("ok")
