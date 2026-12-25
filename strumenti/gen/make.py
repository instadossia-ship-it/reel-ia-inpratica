import os
OUT = "/home/claude/ig/project"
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
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
body{{margin:0}}
a{{color:#D4FF3A}}a:hover{{color:#ECFF9E}}
</style>
</helmet>
<div style="width: 1080px; height: 1350px; box-sizing: border-box; padding: 96px 88px 72px; background: #0E1116; color: #F4F4EF; font-family: Inter, sans-serif; display: flex; flex-direction: column; justify-content: space-between; gap: 40px">
{body}
  <div style="display: flex; justify-content: space-between; align-items: center; font-size: 26px; color: #A9AFBB">
    <span>@ia.inpratica</span>
    <span>{page}</span>
  </div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"accent":{{"editor":"color","default":"#D4FF3A","options":["#D4FF3A","#7CC4FF","#FF9F6B"]}},"$preview":{{"width":1080,"height":1350}}}}'>
class Component extends DCLogic {{
  renderVals() {{
    return {{ accent: this.props.accent ?? '#D4FF3A' }};
  }}
}}
</script>
</body>
</html>
"""
H = "font-family: 'Space Grotesk', sans-serif; font-weight: 700"
def label(t): return f'<p style="margin: 0; font-size: 26px; font-weight: 600; letter-spacing: 4px; color: {{{{accent}}}}">{t}</p>'
def step(n, t, d):
    return f'''    <div style="display: flex; gap: 28px; align-items: flex-start; padding: 24px 28px; background: #1A1F28; border-radius: 28px">
      <div style="width: 76px; height: 76px; border-radius: 38px; background: {{{{accent}}}}; color: #0E1116; {H}; font-size: 40px; display: flex; align-items: center; justify-content: center; flex-shrink: 0">{n}</div>
      <div style="display: flex; flex-direction: column; gap: 8px">
        <p style="margin: 0; {H}; font-size: 44px; line-height: 1.1">{t}</p>
        <p style="margin: 0; font-size: 28px; line-height: 1.35; color: #C9CDD5">{d}</p>
      </div>
    </div>'''

files = {}
files["Post1-1"] = ("Il prompt perfetto - copertina", "1/4", f'''  <div style="display: flex; flex-direction: column; gap: 36px; margin-top: 120px">
    {label("GUIDA RAPIDA")}
    <h1 style="margin: 0; {H}; font-size: 128px; line-height: 0.98; letter-spacing: -4px">Il prompt perfetto in <span style="color: {{{{accent}}}}">4 mosse</span></h1>
    <p style="margin: 0; font-size: 40px; line-height: 1.35; color: #C9CDD5">Smetti di ricevere risposte generiche dall'IA.</p>
  </div>
  <p style="margin: 0; {H}; font-size: 40px; color: {{{{accent}}}}">Scorri →</p>''')

files["Post1-2"] = ("Il prompt perfetto - la formula", "2/4", f'''  <div style="display: flex; flex-direction: column; gap: 20px">
    {label("LA FORMULA")}
    <h2 style="margin: 0 0 4px; {H}; font-size: 64px; line-height: 1.05; letter-spacing: -2px">Ruolo + Compito + Contesto + Formato</h2>
{step(1, "Ruolo", "Di' all'IA chi deve essere: un esperto, un insegnante, un copywriter.")}
{step(2, "Compito", "Cosa deve fare, con un verbo chiaro: scrivi, riassumi, confronta.")}
{step(3, "Contesto", "Per chi è, a cosa serve, cosa sai già.")}
{step(4, "Formato", "Come vuoi la risposta: elenco, tabella, massimo 100 parole.")}
  </div>''')

files["Post1-3"] = ("Il prompt perfetto - prima e dopo", "3/4", f'''  <div style="display: flex; flex-direction: column; gap: 32px">
    {label("PRIMA E DOPO")}
    <div style="display: flex; flex-direction: column; gap: 16px; padding: 40px; border: 2px solid #2A303B; border-radius: 28px">
      <p style="margin: 0; font-size: 26px; font-weight: 600; letter-spacing: 3px; color: #A9AFBB">PRIMA ✕</p>
      <p style="margin: 0; font-size: 40px; line-height: 1.3; color: #C9CDD5">"Scrivimi una mail per il capo."</p>
    </div>
    <div style="display: flex; flex-direction: column; gap: 16px; padding: 40px; background: #1A1F28; border: 2px solid {{{{accent}}}}; border-radius: 28px">
      <p style="margin: 0; font-size: 26px; font-weight: 600; letter-spacing: 3px; color: {{{{accent}}}}">DOPO ✓</p>
      <p style="margin: 0; font-size: 34px; line-height: 1.4">"<b style="color: {{{{accent}}}}">Sei</b> un esperto di comunicazione aziendale. <b style="color: {{{{accent}}}}">Scrivi</b> una mail al mio responsabile per chiedere un giorno di ferie venerdì. <b style="color: {{{{accent}}}}">Il progetto</b> è quasi finito e lascerò tutto in ordine. <b style="color: {{{{accent}}}}">Tono</b> cordiale ma professionale, massimo 80 parole."</p>
    </div>
  </div>''')

files["Post1-4"] = ("Il prompt perfetto - salva il post", "4/4", f'''  <div style="display: flex; flex-direction: column; gap: 40px; margin-top: 140px">
    <h2 style="margin: 0; {H}; font-size: 104px; line-height: 1; letter-spacing: -3px">Salva questo post.</h2>
    <p style="margin: 0; font-size: 42px; line-height: 1.4; color: #C9CDD5">Ti servirà la prossima volta che apri l'IA.</p>
    <p style="margin: 0; font-size: 42px; line-height: 1.4; color: #C9CDD5">Provala e scrivimi nei commenti com'è andata.</p>
  </div>
  <div style="align-self: flex-start; padding: 28px 44px; border-radius: 60px; background: {{{{accent}}}}; color: #0E1116; {H}; font-size: 36px">Segui per un trucco a settimana</div>''')

files["Post2-1"] = ("5 cose noiose - copertina", "1/2", f'''  <div style="display: flex; flex-direction: column; gap: 36px; margin-top: 120px">
    {label("RISPARMIA TEMPO")}
    <h1 style="margin: 0; {H}; font-size: 120px; line-height: 1; letter-spacing: -4px"><span style="color: {{{{accent}}}}">5 cose noiose</span> che l'IA può fare al posto tuo</h1>
    <p style="margin: 0; font-size: 40px; line-height: 1.35; color: #C9CDD5">Il numero 3 ti fa risparmiare ore ogni settimana.</p>
  </div>
  <p style="margin: 0; {H}; font-size: 40px; color: {{{{accent}}}}">Scorri →</p>''')

def row(n, t, d):
    return f'''    <div style="display: flex; gap: 28px; align-items: baseline; padding-bottom: 26px; border-bottom: 2px solid #2A303B">
      <span style="{H}; font-size: 56px; color: {{{{accent}}}}; width: 48px; flex-shrink: 0">{n}</span>
      <div style="display: flex; flex-direction: column; gap: 6px">
        <p style="margin: 0; {H}; font-size: 42px; line-height: 1.15">{t}</p>
        <p style="margin: 0; font-size: 28px; line-height: 1.35; color: #C9CDD5">{d}</p>
      </div>
    </div>'''
files["Post2-2"] = ("5 cose noiose - la lista", "2/2", f'''  <div style="display: flex; flex-direction: column; gap: 26px">
{row(1, "Riassumere email lunghe", "Incolla il testo e chiedi: “i 3 punti chiave e cosa devo fare io”.")}
{row(2, "Scrivere la mail difficile", "Una richiesta, un rifiuto, un sollecito: tono giusto al primo colpo.")}
{row(3, "Trasformare appunti in ordine", "Note sparse della riunione → elenco di cose da fare con le scadenze.")}
{row(4, "Pianificare la settimana", "Dagli impegni e priorità, chiedi un piano giorno per giorno.")}
{row(5, "Spiegare testi complicati", "Bollette, istruzioni, regolamenti: “spiegamelo come a un amico”.")}
  </div>
  <p style="margin: 0; font-size: 30px; line-height: 1.4; color: #A9AFBB">Ricorda: rileggi sempre prima di inviare. Quale provi per prima? Dimmelo nei commenti.</p>''')

files["Post3"] = ("3 errori con l'IA", "", f'''  <div style="display: flex; flex-direction: column; gap: 30px">
    {label("ATTENZIONE")}
    <h1 style="margin: 0 0 10px; {H}; font-size: 96px; line-height: 1; letter-spacing: -3px">3 errori che fai con l'IA <span style="color: {{{{accent}}}}">(e come evitarli)</span></h1>
{step(1, "Chiedi troppo poco", "Una riga vaga dà una risposta vaga. Aggiungi contesto e dettagli.")}
{step(2, "Ti fidi a occhi chiusi", "L'IA può sbagliare con sicurezza. Controlla date, numeri e nomi.")}
{step(3, "Ti fermi alla prima risposta", "Rispondi: “più corto”, “più semplice”, “dammi 3 alternative”.")}
  </div>''')

for name,(title,page,body) in files.items():
    with open(os.path.join(OUT, name + ".dc.html"), "w") as f:
        f.write(HEAD.format(title=title, page=page, body=body))
print("ok")
