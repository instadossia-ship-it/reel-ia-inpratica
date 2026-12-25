import math, json, os
OUT = "/home/claude/fit/project"
BG, INK, CORAL, TEAL, SOFT, CARD = "#FFF6EC", "#1B1B1F", "#FF5A36", "#139C8C", "#5A5650", "#FFFFFF"

def limb(x, y, a1, l1, a2, l2, col, w):
    """two-segment limb from (x,y): angles in degrees (0 = down)."""
    r = math.radians
    x1, y1 = x + l1 * math.sin(r(a1)), y + l1 * math.cos(r(a1))
    x2, y2 = x1 + l2 * math.sin(r(a2)), y1 + l2 * math.cos(r(a2))
    return f'<polyline points="{x:.0f},{y:.0f} {x1:.0f},{y1:.0f} {x2:.0f},{y2:.0f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'

# poses: (hip_y_offset, torso_angle, armL(a1,a2), armR, legL, legR)
POSES = {
 "in piedi":  (0,   0, (-22, -8), (22, 8), (-8, 0), (8, 0)),
 "squat":     (70, -28, (-80, -85), (-80, -85), (-75, 15), (-75, 15)),
 "stretching":(0,  -18, (165, 175), (-30, -15), (-10, 0), (10, 0)),
}
def face(cx, cy, s=1, ink=INK):
    return (f'<circle cx="{cx-12*s}" cy="{cy-2*s}" r="{5*s}" fill="{ink}"/><circle cx="{cx+12*s}" cy="{cy-2*s}" r="{5*s}" fill="{ink}"/>'
            f'<path d="M{cx-11*s} {cy+12*s} Q{cx} {cy+22*s} {cx+11*s} {cy+12*s}" fill="none" stroke="{ink}" stroke-width="{4*s}" stroke-linecap="round"/>')

def fito(pose):   # A: figura snodata, testa tonda corallo, arti teal
    dy, ta, aL, aR, lL, lR = POSES[pose]
    hip = (150, 205 + dy); r = math.radians(ta)
    sh = (hip[0] + 85 * math.sin(r), hip[1] - 85 * math.cos(r))
    head = (sh[0] + 50 * math.sin(r), sh[1] - 50 * math.cos(r))
    p = [limb(*hip, lL[0], 62, lL[1], 62, TEAL, 20), limb(*hip, lR[0], 62, lR[1], 62, TEAL, 20),
         f'<line x1="{hip[0]:.0f}" y1="{hip[1]:.0f}" x2="{sh[0]:.0f}" y2="{sh[1]:.0f}" stroke="{INK}" stroke-width="34" stroke-linecap="round"/>',
         limb(*sh, aL[0], 50, aL[1], 48, TEAL, 16), limb(*sh, aR[0], 50, aR[1], 48, TEAL, 16),
         f'<circle cx="{head[0]:.0f}" cy="{head[1]:.0f}" r="36" fill="{CORAL}"/>', face(head[0], head[1], 1, "#FFFFFF"),
         f'<path d="M{head[0]-36:.0f} {head[1]-12:.0f} Q{head[0]:.0f} {head[1]-26:.0f} {head[0]+36:.0f} {head[1]-12:.0f}" fill="none" stroke="#FFFFFF" stroke-width="7"/>']
    return p

def bolla(pose):  # B: fagiolo corallo con fascia, braccine e gambette
    dy, ta, aL, aR, lL, lR = POSES[pose]
    cx, cy = 150, 150 + dy * 0.8
    p = [limb(cx - 26, cy + 70, lL[0], 42, lL[1], 40, INK, 14), limb(cx + 26, cy + 70, lR[0], 42, lR[1], 40, INK, 14),
         f'<g transform="rotate({ta*0.5:.0f} {cx} {cy+60})"><ellipse cx="{cx}" cy="{cy}" rx="70" ry="88" fill="{CORAL}"/>',
         f'<rect x="{cx-70}" y="{cy-52}" width="140" height="18" fill="{TEAL}"/>', face(cx, cy - 2, 1.2, INK), '</g>',
         limb(cx - 62, cy + 10, aL[0], 36, aL[1], 34, INK, 13), limb(cx + 62, cy + 10, aR[0], 36, aR[1], 34, INK, 13)]
    return p

def linea(pose):  # C: omino minimal a linee, fascia corallo
    dy, ta, aL, aR, lL, lR = POSES[pose]
    hip = (150, 205 + dy); r = math.radians(ta)
    sh = (hip[0] + 90 * math.sin(r), hip[1] - 90 * math.cos(r))
    head = (sh[0] + 42 * math.sin(r), sh[1] - 42 * math.cos(r))
    return [limb(*hip, lL[0], 64, lL[1], 64, INK, 9), limb(*hip, lR[0], 64, lR[1], 64, INK, 9),
            f'<line x1="{hip[0]:.0f}" y1="{hip[1]:.0f}" x2="{sh[0]:.0f}" y2="{sh[1]:.0f}" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>',
            limb(*sh, aL[0], 52, aL[1], 50, INK, 9), limb(*sh, aR[0], 52, aR[1], 50, INK, 9),
            f'<circle cx="{head[0]:.0f}" cy="{head[1]:.0f}" r="30" fill="{BG}" stroke="{INK}" stroke-width="9"/>',
            f'<line x1="{head[0]-30:.0f}" y1="{head[1]-10:.0f}" x2="{head[0]+30:.0f}" y2="{head[1]-10:.0f}" stroke="{CORAL}" stroke-width="10"/>',
            f'<line x1="{head[0]+28:.0f}" y1="{head[1]-10:.0f}" x2="{head[0]+46:.0f}" y2="{head[1]+8:.0f}" stroke="{CORAL}" stroke-width="8" stroke-linecap="round"/>']

def svg(fn, pose, w):
    return f'<svg viewBox="0 0 300 360" width="{w}" height="{w*1.2:.0f}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><ellipse cx="150" cy="338" rx="90" ry="10" fill="#EADFD2"/>{"".join(fn(pose))}</svg>'

HEAD = """<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Rubik:wght@700;800&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
body{{margin:0}}
a{{color:#FF5A36}}a:hover{{color:#C93A1A}}
</style>
</helmet>
"""
TAIL = """</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":1080,"height":1350}}'>
class Component extends DCLogic {
  renderVals() { return {}; }
}
</script>
</body>
</html>
"""
H = "font-family: 'Rubik', sans-serif; font-weight: 800"
def label(t): return f'<p style="margin: 0; font-size: 26px; font-weight: 600; letter-spacing: 3px; color: {CORAL}">{t}</p>'

main = f'''<div style="width: 1080px; height: 1350px; box-sizing: border-box; padding: 80px 88px; background: {BG}; color: {INK}; font-family: Inter, sans-serif; display: flex; flex-direction: column; gap: 40px">
  <div style="display: flex; align-items: center; gap: 36px">
    <div style="width: 180px; height: 180px; border-radius: 90px; background: {CORAL}; display: flex; align-items: center; justify-content: center; flex-shrink: 0">
      <span style="{H}; font-size: 92px; color: #FFFFFF; letter-spacing: -3px">5'</span>
    </div>
    <div style="display: flex; flex-direction: column; gap: 10px">
      <h1 style="margin: 0; {H}; font-size: 76px; line-height: 1; letter-spacing: -2px">Muoviti in 5</h1>
      <p style="margin: 0; font-size: 34px; color: {SOFT}">@muoviti.in5</p>
    </div>
  </div>
  <div style="display: flex; flex-direction: column; gap: 16px">
    {label("BIO")}
    <p style="margin: 0; font-size: 36px; line-height: 1.4; white-space: pre-line">Postura, mobilità e forma fisica in 5 minuti al giorno.
Esercizi semplici, senza attrezzi, spiegati bene.
Nuova routine ogni giorno ↓</p>
  </div>
  <div style="display: flex; flex-direction: column; gap: 16px">
    {label("ALTRI NOMI POSSIBILI")}
    <p style="margin: 0; font-size: 32px; line-height: 1.5; color: {SOFT}">Schiena Dritta (@schienadritta.it) · Mobilità Facile (@mobilitafacile) · 5 Minuti Fit (@5minutifit.it)</p>
  </div>
  <div style="display: flex; flex-direction: column; gap: 20px">
    {label("COLORI")}
    <div style="display: flex; gap: 22px">
      {"".join(f'<div style="display: flex; flex-direction: column; gap: 10px"><div style="width: 150px; height: 104px; border-radius: 20px; background: {c}; border: 2px solid #EADFD2"></div><span style="font-size: 22px; color: {SOFT}">{c}</span></div>' for c in (BG, CORAL, TEAL, INK))}
    </div>
  </div>
  <div style="display: flex; flex-direction: column; gap: 14px">
    {label("CARATTERI")}
    <p style="margin: 0; {H}; font-size: 52px">Rubik per i titoli</p>
    <p style="margin: 0; font-size: 32px; color: {SOFT}">Inter per i testi e le istruzioni</p>
  </div>
</div>
'''
open(f"{OUT}/Main.dc.html", "w").write(HEAD.format(title="Muoviti in 5 - identità") + main + TAIL)

VARS = [("MascA", "Proposta A", "Fito, l'omino snodato", fito, "Una figura con le articolazioni ben visibili: testa corallo con fascia, busto scuro, braccia e gambe teal. È la più chiara per mostrare gli esercizi, perché si vede bene come si muove ogni parte del corpo."),
        ("MascB", "Proposta B", "Fagiolo, la mascotte tenera", bolla, "Un fagiolo corallo con fascia sportiva, braccine e gambette. È la più simpatica e riconoscibile, ma mostra meno bene i movimenti precisi: perfetta per gancio e finale, meno per spiegare l'esercizio."),
        ("MascC", "Proposta C", "Linea, l'omino minimal", linea, "Un omino a linee con fascia corallo, stile «disegno su lavagna». Pulitissimo e chiaro per gli esercizi, molto elegante, ma meno personalità di una mascotte vera.")]
for fn, tag, name, f, desc in VARS:
    minis = "".join(f'<div style="display: flex; flex-direction: column; align-items: center; gap: 8px; padding: 18px 8px; background: {CARD}; border-radius: 28px; flex: 1">{svg(f, p, 220)}<span style="font-size: 26px; color: {SOFT}">{p}</span></div>' for p in POSES)
    body = f'''<div style="width: 1080px; height: 1350px; box-sizing: border-box; padding: 72px 88px; background: {BG}; color: {INK}; font-family: Inter, sans-serif; display: flex; flex-direction: column; gap: 26px">
  {label(tag.upper())}
  <h1 style="margin: 0; {H}; font-size: 68px; line-height: 1; letter-spacing: -2px">{name}</h1>
  <div style="display: flex; justify-content: center">{svg(f, "in piedi", 340)}</div>
  <p style="margin: 0; font-size: 30px; line-height: 1.4; color: {SOFT}">{desc}</p>
  <div style="display: flex; gap: 18px">{minis}</div>
</div>
'''
    open(f"{OUT}/{fn}.dc.html", "w").write(HEAD.format(title=f"Mascotte {tag}") + body + TAIL)

# reel ideas board
ideas = [("REEL 1 · POSTURA", "3 esercizi per la schiena da fare alla scrivania", "Gancio: «Stai leggendo questo con la schiena curva?» → apertura del petto, rotazioni delle spalle, retrazione del mento → «Fallo ogni 2 ore»."),
         ("REEL 2 · MOBILITÀ", "Routine da 5 minuti appena sveglio", "Gancio: «5 minuti che cambiano la giornata» → 5 movimenti da 1 minuto, con timer a schermo e la mascotte che li esegue."),
         ("REEL 3 · ERRORI", "L'errore che fai nello squat", "Gancio: «Le tue ginocchia fanno così?» → versione sbagliata (in arancione) contro quella giusta (in verde), con frecce su ginocchia e schiena.")]
cards = "".join(f'<div style="display: flex; flex-direction: column; gap: 10px; padding: 32px; background: {CARD}; border-radius: 28px">{label(a)}<p style="margin: 0; {H}; font-size: 44px; line-height: 1.1">{b}</p><p style="margin: 0; font-size: 28px; line-height: 1.45; color: {SOFT}">{c}</p></div>' for a, b, c in ideas)
body = f'''<div style="width: 1080px; height: 1350px; box-sizing: border-box; padding: 72px 88px; background: {BG}; color: {INK}; font-family: Inter, sans-serif; display: flex; flex-direction: column; gap: 26px">
  {label("PRIME IDEE")}
  <h1 style="margin: 0; {H}; font-size: 68px; line-height: 1; letter-spacing: -2px">3 reel di prova</h1>
  {cards}
  <p style="margin: 0; font-size: 24px; line-height: 1.4; color: {SOFT}">In bio e nei reel: «In caso di dolori o problemi di salute, chiedi a un medico o a un fisioterapista.»</p>
</div>
'''
open(f"{OUT}/Idee.dc.html", "w").write(HEAD.format(title="Muoviti in 5 - prime idee") + body + TAIL)

names = ["Main", "MascA", "MascB", "MascC", "Idee"]
titles = {"Main": "Identità del profilo", "MascA": "Mascotte · Proposta A", "MascB": "Mascotte · Proposta B", "MascC": "Mascotte · Proposta C", "Idee": "Prime idee di reel"}
canvas = {"v": 3, "createdOnFiles": {"v": 1, "at": "2026-12-15T20:00:00Z"}, "title": "Muoviti in 5 - nuovo profilo fitness", "launch": {"view": "canvas"}, "pages": [],
          "boards": {f"{n}.dc.html": {"x": 1160 * i, "y": 0, "w": 1080, "h": 1350, "title": titles[n]} for i, n in enumerate(names)},
          "order": [f"{n}.dc.html" for n in names],
          "notes": {"t0": {"x": 0, "y": -300, "text": "Muoviti in 5 — progetto del nuovo profilo", "kind": "title1", "maxW": 5720}}, "designSystems": []}
json.dump(canvas, open(f"{OUT}/canvas.json", "w"), ensure_ascii=False)
print("ok")
