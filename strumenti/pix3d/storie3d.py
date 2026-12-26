"""Storie ferme in 3D (JPEG 1080x1920). Funzioni: quiz, nuovo_reel, parola, curiosita, mito. Esempio d'uso in fondo a storie_2027_01.py"""
from regia import *
def _avvolgi(t, f, w):
    r, out = "", []
    for p in t.split():
        q = (r + " " + p).strip()
        if f.getlength(q.replace("*", "")) <= w or not r: r = q
        else: out.append(r); r = p
    return out + [r]
def _adatta(t, w, h, n, peso=900, minimo=30, inter=1.12):
    """corpo piu' grande che entra in w x h, poi righe di lunghezza simile (niente parole sole a capo)"""
    while n > minimo:
        r = _avvolgi(t, font(n, peso), w)
        if len(r) * n * inter <= h and max(font(n, peso).getlength(x.replace("*", "")) for x in r) <= w: break
        n -= 2
    r = _avvolgi(t, font(n, peso), w); k = w
    while k > w * .45 and len(_avvolgi(t, font(n, peso), k - 12)) == len(r): k -= 12
    return _avvolgi(t, font(n, peso), k), n
def _riga(f, righe, y, n, peso=900, col=BIANCO, x=W / 2): b = blocco(righe, n, peso, col); sopra(f, b, x - b.shape[1] / 2, y - 20); return y + int(n * 1.12) * len(righe)
def fondo(nome, scuro=.5):
    """stanza sfocata, piu' scura in alto dove stanno i testi"""
    im = sfondo(nome)[0]; f = cv2.GaussianBlur(im, (0, 0), 15); m = np.clip((np.arange(H) - 1215) / 130, 0, 1)[:, None, None]; f = f * (1 - m) * (1 - scuro) + im * m; return f.clip(0, 255).astype(np.uint8)
def carta(f, x, y, w, h, r=44, bordo="#6F78B8", a=.80, fondo_="#10142A"):
    s = np.zeros((h + 120, w + 120), np.uint8); cv2.rectangle(s, (70, 80), (w + 50, h + 60), 255, -1); s = cv2.GaussianBlur(s, (0, 0), 22); o = np.zeros(s.shape + (4,), np.uint8); o[..., 3] = s; sopra(f, o, x - 60, y - 46, .45)
    with Disegno(f) as c: rett(c, x, y, w, h, r); col(c, fondo_, a); c.fill_preserve(); col(c, bordo, .75); c.set_line_width(3); c.stroke()
def firma(f, y=1730): _riga(f, ["@ia.inpratica"], y, 38, 800, "#D9DBEA")
def _pix(f, espr, s=.8, terra=1690, x=540, **k): k.setdefault("ap", 1.); pix(f, 1.0, x=x, terra=terra, s=s, espr=espr, **k)
def salva(f, nome): p = os.path.join(REPO, "storie", nome); cv2.imwrite(p, f, [cv2.IMWRITE_JPEG_QUALITY, 92]); return nome
def quiz(data, domanda, risposte, stanza="studio_viola", posa=None):
    f = fondo(stanza); _riga(f, ["QUIZ DEL GIORNO"], 232, 46, 900, LIME); r, n = _adatta(domanda, 900, 270, 80); y = _riga(f, r, 312, n) + 34
    for l, t in zip("ABC", risposte):
        carta(f, 90, y, 900, 138, 46); rr, nn = _adatta(t, 700, 110, 46, 800); b = blocco(rr, nn, 800); 
        with Disegno(f) as c: ovale(c, 172, y + 69, 44, 44); col(c, LIME); c.fill()
        q = blocco([l], 52, 900, SCURO, ombra=False); sopra(f, q, 172 - q.shape[1] / 2, y + 69 - 20 - 52 * .68); sopra(f, b, 240 - 30, y + 69 - 20 - nn * 1.12 * len(rr) / 2 - nn * .06); y += 160
    y = _riga(f, ["Rispondi a questa storia con A, B o C"], y + 14, 40, 700, "#E4E6F4"); _riga(f, ["La risposta nel reel delle 13:10!"], y + 10, 54, 900, LIME)
    _pix(f, **(posa or dict(espr="dubbio", dx="mento", sx="fianco", tilt=.07, look=(.02, .08))), s=.72, terra=1664); firma(f); return salva(f, f"{data}-quiz.jpg")
def nuovo_reel(data, r1, r2, frase, stanza="studio_viola", posa=None):
    f = fondo(stanza); pillola(f, "NUOVO REEL", 262, 44, 9, 0); r, n = _adatta(r1, 960, 125, 100); y = _riga(f, r, 384, n); r, n = _adatta(r2, 960, 130, 112); y = _riga(f, r, y + 4, n, 900, LIME)
    r, n = _adatta(frase, 860, 130, 46, 700); y = _riga(f, r, y + 26, n, 700, "#E4E6F4"); pillola(f, "Guardalo sul profilo", y + 36, 50, 9, 0)
    _pix(f, **(posa or dict(espr="ride", dx="su", sx="aperte", tilt=-.05)), s=1.06, terra=1625); firma(f, 1720); return salva(f, f"{data}-reel.jpg")
def parola(data, termine, sotto, testo_, stanza="studio_viola", posa=None):
    f = fondo(stanza); _riga(f, ["PAROLA IA DEL GIORNO"], 250, 46, 900, LIME); r, n = _adatta(termine, 960, 150, 132); y = _riga(f, r, 330, n, 900, LIME); r, n = _adatta(sotto, 860, 110, 42, 700); y = _riga(f, r, y + 14, n, 700, "#E4E6F4")
    y = max(y + 40, 640); r, n = _adatta(testo_, 800, 380, 60, 800); h = int(n * 1.12) * len(r) + 120; carta(f, 90, y, 900, h); _riga(f, r, y + 60 - n * .1, n, 800); _riga(f, ["Salvala: ti tornerà utile!"], y + h + 34, 42, 700, "#E4E6F4")
    _pix(f, **(posa or dict(espr="orgoglio", dx="lato", sx="fianco", yaw=0)), s=.86, terra=1650); firma(f); return salva(f, f"{data}-parola.jpg")
def curiosita(data, testo_, stanza="studio_viola", posa=None):
    f = fondo(stanza); _riga(f, ["LO SAPEVI?"], 262, 62, 900, LIME); r, n = _adatta(testo_, 800, 560, 68); h = int(n * 1.12) * len(r) + 130; y = 392; carta(f, 90, y, 900, h); _riga(f, r, y + 65 - n * .1, n)
    y = _riga(f, ["Hai una domanda sull'IA?"], y + h + 44, 54, 900, LIME); _riga(f, ["Rispondi a questa storia: ti rispondo io!"], y + 8, 40, 700, "#E4E6F4")
    _pix(f, **(posa or dict(espr="stupito", dx="testa", sx="guancia")), s=.86, terra=1650); firma(f); return salva(f, f"{data}-curiosita.jpg")
def mito(data, affermazione, ieri, ieri_risposta, ieri_perche, stanza="studio_viola", posa=None):
    f = fondo(stanza); _riga(f, ["MITO O VERITÀ?"], 176, 70, 900, LIME); r1, n1 = _adatta("«" + ieri + "»", 820, 100, 36, 700); r2, n2 = _adatta(ieri_perche, 820, 90, 32, 700); h = 30 + 42 + len(r1) * int(n1 * 1.12) + 78 + len(r2) * int(n2 * 1.12) + 34; carta(f, 90, 286, 900, h, 36, a=.62)
    y = _riga(f, ["LA RISPOSTA DI IERI"], 306, 32, 800, "#B9BEDD") + 6; y = _riga(f, r1, y, n1, 700, "#F0F1FA"); y = _riga(f, [ieri_risposta], y + 4, 56, 900, LIME if ieri_risposta == "VERITÀ" else ARANCIO); _riga(f, r2, y + 2, n2, 700, "#E4E6F4")
    y = 286 + h + 30; r, n = _adatta(affermazione, 800, 300, 68); hh = 380; carta(f, 90, y, 900, hh); _riga(f, r, y + hh / 2 - int(n * 1.12) * len(r) / 2 - n * .08, n); y += hh + 30
    for x, t, h_ in ((305, "MITO", ARANCIO), (775, "VERITÀ", LIME)):
        with Disegno(f) as c: rett(c, x - 200, y, 400, 104, 52); col(c, h_); c.fill()
        b = blocco([t], 52, 900, SCURO, ombra=False); sopra(f, b, x - b.shape[1] / 2, y + 52 - 20 - 52 * .68)
    _riga(f, ["Rispondi a questa storia: domani sera la risposta!"], y + 128, 38, 700, "#E4E6F4"); _pix(f, **(posa or dict(espr="curioso", dx="mento", sx="spalle", tilt=-.06, look=(0, .06))), s=.68, terra=1690); firma(f, 1752); return salva(f, f"{data}-mito.jpg")
