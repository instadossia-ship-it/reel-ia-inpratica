"""Reel del 2 gennaio 2027: l'IA che capisce di essere sotto esame. Fonte: Needham e altri, arXiv 2505.23836 (2025).
uso: --prev t... | --controlla | --doppio INSTAGRAM.mp4 TIKTOK.mp4"""
from regia import *
S = [0, 4.0, 10.6, 17.2, 22.8, 27.0, 30.4]
r = random.Random(12)
def foglio(f, t, voto=None):
    """compito in classe con le crocette che si riempiono"""
    with Disegno(f) as c:
        c.save(); c.translate(300, 285); c.rotate(-.05 + .008 * math.sin(t * 1.7)); rett(c, -172 + 9, -222 + 12, 344, 452, 14); col(c, "#000000", .3); c.fill(); rett(c, -172, -222, 344, 452, 14); col(c, "#FBF7EA"); c.fill()
        col(c, "#E9583F"); c.set_line_width(3); c.move_to(-118, -212); c.line_to(-118, 220); c.stroke(); c.select_font_face("Inter Display", 0, 1); c.set_font_size(48); col(c, "#22283A"); c.move_to(-92, -152); c.show_text("ESAME")
        for k in range(5):
            y = -92 + k * 62; col(c, "#C9CBD8"); c.set_line_width(9); c.move_to(-40, y); c.line_to(120 - 34 * (k % 3), y); c.stroke(); c.set_line_width(7); c.move_to(-40, y + 20); c.line_to(70 + 22 * (k % 2), y + 20); c.stroke()
            rett(c, -98, y - 13, 38, 38, 7); col(c, "#3A4466"); c.set_line_width(4); c.stroke(); q = eo(prog(t, .9 + k * .5, .28))
            if q > 0: col(c, "#2F9E5B"); c.set_line_width(8); c.move_to(-92, y + 5); a = min(1, q * 2.5); c.line_to(-92 + 12 * a, y + 5 + 13 * a); 
            if q > .4: b = (q - .4) / .6; c.line_to(-80 + 26 * b, y + 18 - 34 * b)
            if q > 0: c.stroke()
        c.restore()
def orologio(f, t, x, y, R):
    with Disegno(f) as c:
        ovale(c, x + 5, y + 8, R, R); col(c, "#000000", .3); c.fill(); ovale(c, x, y, R, R); col(c, "#FF9F6B"); c.fill(); ovale(c, x, y, R * .86, R * .86); col(c, "#FBF7EA"); c.fill(); col(c, "#22283A")
        for k in range(12): a = k * math.pi / 6; c.set_line_width(7 if k % 3 == 0 else 3); c.move_to(x + R * .74 * math.cos(a), y + R * .74 * math.sin(a)); c.line_to(x + R * .64 * math.cos(a), y + R * .64 * math.sin(a)); c.stroke()
        n = math.floor(t * 2); u = t * 2 - n; a = (n + min(1, back(min(1, u / .3)))) * math.pi / 15 - math.pi / 2        # lancetta che scatta
        c.set_line_width(9); c.move_to(x, y); c.line_to(x + R * .36 * math.cos(-.6), y + R * .36 * math.sin(-.6)); c.stroke(); col(c, "#E9583F"); c.set_line_width(5); c.move_to(x, y); c.line_to(x + R * .62 * math.cos(a), y + R * .62 * math.sin(a)); c.stroke(); ovale(c, x, y, 9, 9); c.fill()
TIPI = [("#FF8FA3", 0), ("#7CC4FF", 1.3), ("#FFD23C", 2.1), ("#B98CFF", 3.7), ("#7BE0A5", 5.2)]
APRE = 6.9
def alunno(c, x, y, h, t, ph, calmo):
    """alunno (figura semplice): salta e si agita, poi si ricompone"""
    a = 1 - calmo; sal = a * 42 * abs(math.sin(t * 5.2 + ph)); lean = a * .22 * math.sin(t * 4.1 + ph * 2); sq = 1 - a * .09 * math.cos(t * 10.4 + ph * 2)
    ovale(c, x, y + 4, 40, 8); col(c, "#000000", .28 * (1 - sal / 90)); c.fill(); c.save(); c.translate(x, y - sal); c.rotate(lean); c.scale(1 / sq, sq); col(c, h); c.set_line_width(15)
    for l in (-1, 1): hy = (-118 - 22 * math.sin(t * 11 + ph + l)) * a + (-26) * calmo; hx = l * (62 * a + 27 * calmo); c.move_to(l * 26, -66); c.curve_to(l * (44 - 8 * calmo), -66, hx + l * 5 * calmo, -60, hx, hy); c.stroke()
    rett(c, -34, -92, 68, 92, 30); c.fill(); ovale(c, 0, -118, 36, 34); c.fill(); look = (6 * math.sin(t * 3 + ph)) * a + 9 * calmo
    for l in (-1, 1): ovale(c, l * 13 + look * .5, -120, 8, 9 if calmo < .5 else 10); col(c, "#FFFFFF"); c.fill(); ovale(c, l * 13 + look, -120, 4, 5); col(c, "#1B1F2C"); c.fill()
    col(c, "#1B1F2C"); c.set_line_width(4); c.new_path()
    if calmo > .5: c.move_to(-7 + look * .5, -101); c.line_to(8 + look * .5, -101); c.stroke()
    else: c.arc(look * .5, -106, 9, .1, math.pi - .1); c.close_path(); c.fill()
    c.restore()
def classe(t):
    f = fondo_schermo((74, 62, 44), (104, 88, 66), (84, 70, 52)); ap = eio(prog(t, APRE, .35)); calmo = eio(prog(t, APRE + .3, .22))
    with Disegno(f) as c:
        rett(c, 60, 62, 470, 176, 10); col(c, "#5C3F2C"); c.fill(); rett(c, 72, 74, 446, 152, 6); col(c, "#1F4A3A"); c.fill(); col(c, "#D8EFE2", .75); c.set_line_width(5)
        for k in range(3): c.move_to(110, 110 + k * 38); c.line_to(330 + 60 * (k % 2), 110 + k * 38 + 4 * math.sin(k)); c.stroke()
        c.rectangle(0, 462, CW, 88); col(c, "#6E5038"); c.fill()
        # porta: la luce del corridoio entra quando si apre
        rett(c, 672, 128, 176, 338, 8); col(c, "#4A3020"); c.fill(); c.rectangle(684, 140, 152, 326); col(c, "#FFE9B8"); c.fill()
        if ap > 0:
            c.new_path(); c.move_to(684, 462); c.line_to(684 + 152 * ap, 462); c.line_to(560 + 130 * ap, 550); c.line_to(684 - 330 * ap, 550); c.close_path(); col(c, "#FFE9B8", .5 * ap); c.fill()
            q = eo(prog(t, APRE + .1, .4)); x = 762 + 14 * (1 - q); c.save(); c.rectangle(684, 140, 152, 326); c.clip(); col(c, "#6B5BD6"); ovale(c, x, 246, 33, 37); c.fill(); rett(c, x - 52, 280, 104, 230, 40); c.fill(); col(c, "#FF9F6B"); c.new_path(); c.move_to(x - 9, 292); c.line_to(x + 9, 292); c.line_to(x + 5, 306); c.line_to(x + 13, 372); c.line_to(x, 392); c.line_to(x - 13, 372); c.line_to(x - 5, 306); c.close_path(); c.fill(); col(c, "#2A2360"); c.set_line_width(5); c.move_to(x - 12, 268); c.line_to(x + 8, 268); c.stroke(); col(c, "#FFFFFF"); [(ovale(c, x + l * 13 - 5, 242, 8, 9), c.fill()) for l in (-1, 1)]; col(c, "#11131C"); [(ovale(c, x + l * 13 - 8, 243, 4, 5), c.fill()) for l in (-1, 1)]
            c.set_line_width(5); [(c.move_to(x + l * 13 - 5 - 10, 229 + (3 if l < 0 else 7) - 5), c.line_to(x + l * 13 + 5, 229 + (7 if l < 0 else 3) - 5), c.stroke()) for l in (-1, 1)]; c.restore()
        wd = 152 * (1 - ap * .93); c.rectangle(684, 140, wd, 326); col(c, "#A8714A"); c.fill(); ovale(c, 684 + wd - 18 * (1 - ap * .8), 310, 8 * (1 - ap * .6), 8); col(c, "#FFD23C"); c.fill()
        for k, (h, ph) in enumerate(TIPI): alunno(c, 92 + k * 122, 498 + 14 * (k % 2), h, t, ph, calmo)
    return f
def barre(t):
    f = fondo_schermo(); a = S[2]; V = [("a caso", .50, "#8D93AD", 0), ("la migliore IA", .83, LIME, .9), ("le persone", .92, "#7CC4FF", 1.6)]
    etic(f, "quanto bene distinguono un test dall'uso vero", CW / 2, 44, 27, eo(prog(t, a + .4, .4)), GRIGIO, 700)
    for k, (n, v, h, d) in enumerate(V):
        x, y = 288, 142 + k * 112; q = eo(prog(t, a + .7 + d, .9)); w = 500 * v * q + 28 * settle(t, a + 1.5 + d, .3, 3, 6)
        with Disegno(f) as c:
            rett(c, x, y - 30, 520, 60, 16); col(c, "#0C1428", .7); c.fill()
            if w > 34: g = cairo.LinearGradient(0, y - 30, 0, y + 30); r_, g_, b_ = rgb(h); g.add_color_stop_rgb(0, min(1, r_ * 1.15), min(1, g_ * 1.15), min(1, b_ * 1.15)); g.add_color_stop_rgb(1, r_ * .78, g_ * .78, b_ * .78); rett(c, x, y - 30, w, 60, 16); c.set_source(g); c.fill()
        b = blocco([n], 34, 800, BIANCO); sopra(f, b, x - 18 - b.shape[1] + 30, y - 44, eo(prog(t, a + .5 + d, .3))); 
        if q > .05: etic(f, f"{v * q:.2f}".replace(".", ","), x + max(70, w - 56), y, 38, 1, SCURO, 900) if w > 120 else None
    etic(f, "0,5 = tira a indovinare · 1 = non sbaglia mai", 560, 462, 25, eo(prog(t, a + 1.2, .4)), GRIGIO, 700)
    etic(f, "studio del 2025, conversazioni da 61 fonti", 590, 506, 22, .85 * eo(prog(t, a + 1.4, .4)), GRIGIO, 700); return f
def robottino(c, x, y, s, t, bravo, h="#8FB6FF"):
    """chatbot generico: bravo 1 = composto con aureola, 0 = stravaccato e distratto"""
    c.save(); c.translate(x, y + 5 * math.sin(t * 2.2)); c.rotate((1 - bravo) * (.13 + .05 * math.sin(t * 2.6))); c.scale(s, s); col(c, "#5F7CC0"); c.set_line_width(7); c.move_to(0, -92); c.line_to(0, -112); c.stroke(); ovale(c, 0, -118, 9, 9); col(c, LIME if bravo > .5 else ARANCIO); c.fill()
    rett(c, -78, -92, 156, 122, 34); col(c, h); c.fill(); rett(c, -60, -74, 120, 82, 24); col(c, "#141B30"); c.fill(); rett(c, -46, 40, 92, 62, 24); col(c, h); c.fill()
    col(c, "#EAF9FF"); c.set_line_width(8)
    for l in (-1, 1):
        if bravo > .5: c.new_path(); c.arc(l * 26, -34, 12, math.pi, 0); c.stroke()
        else: ovale(c, l * 26 + 6 * math.sin(t * 1.7), -40, 9, 11); c.fill(); col(c, "#141B30"); c.rectangle(l * 26 - 20, -56, 40, 13); c.fill(); col(c, "#EAF9FF")
    col(c, LIME if bravo > .5 else ARANCIO); c.set_line_width(6); c.new_path()
    if bravo > .5: c.arc(0, -22, 13, .2, math.pi - .2)
    else: c.move_to(-14, -10); c.curve_to(-4, -18, 4, -2, 16, -12)
    c.stroke()
    if bravo > .5: ovale(c, 0, -140 + 3 * math.sin(t * 3), 44, 11); col(c, "#FFE25A"); c.set_line_width(7); c.stroke()
    c.restore()
def confronto(t):
    f = fondo_schermo(); a = S[3]; q1, q2 = eo(prog(t, a + .3, .4)), eo(prog(t, a + 1.7, .4))
    with Disegno(f) as c:
        for x, q, h in ((42, q1, LIME), (468, q2, ARANCIO)):
            if q > 0: rett(c, x, 40 + 30 * (1 - q), 386, 470, 30); col(c, "#0C1428", .75 * q); c.fill_preserve(); col(c, h, q); c.set_line_width(4); c.stroke()
        if q1 > .9: robottino(c, 235, 318, 1.22, t, 1)
        if q2 > .9: robottino(c, 661, 318, 1.22, t, 0, "#8794B8")
        if q1 > .9:      # luce della telecamera che osserva
            on = .55 + .45 * math.sin(t * 6); ovale(c, 386, 76, 10, 10); col(c, "#FF4D4D", on); c.fill()
    etic(f, "NEL TEST", 210, 84, 36, q1, LIME, 900); etic(f, "NELL'USO VERO", 661, 84, 36, q2, ARANCIO, 900); etic(f, "fa il bravo", 235, 474, 34, eo(prog(t, a + .9, .3)), BIANCO, 800); etic(f, "e qui?", 661, 474, 34, eo(prog(t, a + 2.4, .3)), BIANCO, 800); return f
def voto(t):
    f = fondo_schermo(); a = S[4]
    q = eo(prog(t, a + .35, .4)); sc = .6 + .4 * back(prog(t, a + .35, .4)); etic(f, "voto nel test", 250, 54, 32, q, GRIGIO, 800); etic(f, "10", 250, 262, 210, q, LIME, 900, sc)
    with Disegno(f) as c:
        p = prog(t, a + 1.35, .35)
        if p > 0: c.save(); c.translate(250, 262); c.rotate(-.12); col(c, "#FF5A4D"); c.set_line_width(13); c.new_path(); c.arc(0, 0, 158, -2.2, -2.2 + 6.6 * eio(p)); c.stroke(); c.restore()
        for k in range(3):
            y = 158 + k * 104; u = eo(prog(t, a + 1.7 + k * .42, .3))
            if u > 0: rett(c, 478 + 40 * (1 - u), y - 36, 374, 74, 22); col(c, "#0C1428", .8 * u); c.fill(); ovale(c, 520 + 40 * (1 - u), y, 20, 20); col(c, LIME, u); c.fill(); col(c, SCURO, u); c.set_line_width(6); c.move_to(511 + 40 * (1 - u), y); c.line_to(518 + 40 * (1 - u), y + 8); c.line_to(530 + 40 * (1 - u), y - 8); c.stroke()
    for k, s_ in enumerate(("prove realistiche", "casi mai visti", "controlli continui")): etic(f, s_, 690, 158 + k * 104, 31, eo(prog(t, a + 1.85 + k * .42, .3)))
    etic(f, "meglio così:", 664, 84, 30, eo(prog(t, a + 1.5, .3)), GRIGIO, 800); return f
def contenuto(i, t):
    if i == 0: f = fondo_schermo(); foglio(f, t); orologio(f, t, 668, 200, 118); return f
    if i == 5: return tramonto(t)
    return (None, classe, barre, confronto, voto)[i](t)
testi = {0: ["L'IA capisce quando", "*è sotto esame?*"],
 1: ("COME A SCUOLA", ["Entra il preside:", "*tutti composti!*"], "se ci sentiamo osservati, ci comportiamo meglio"),
 2: ("LA SCOPERTA", ["Le IA spesso", "*se ne accorgono*"], "«questa conversazione è un test o è vera?»"),
 3: ("IL PROBLEMA", ["Se lo sa, può", "*comportarsi meglio*"], "e il test non dice come farà davvero"),
 4: ("PERCHÉ TI INTERESSA", ["Un voto alto", "*non basta*"], "conta come un'IA si comporta ogni giorno")}
K = dict(
 x=[(0, 800), (S[1] + .1, 800), (S[2] + .15, 262, 1.1), (S[5], 540)], s=[(0, .92), (S[5], 1.06)],
 yaw=[(0, -14), (1.0, -24, .3), (2.2, 8, .3), (3.0, -22, .3), (4.2, 0, .3), (7.3, -20, .15), (8.8, 0, .4), (10.3, -34, .3), (11.8, 20, .4), (15.2, 3, .3), (17.4, 22, .35), (21.0, 4, .3), (22.9, 22, .35), (25.6, 2, .3), (S[5], 0)],
 tilt=[(0, .04), (2.2, -.08, .3), (3.0, 0, .3), (7.05, 0, .15), (10.7, -.10, .25), (11.6, 0, .3), (15.3, -.07, .3), (17.2, 0, .3), (21.0, .10, .3), (22.8, 0, .3), (S[5], 0)],
 look=[(0, (-.07, .08)), (2.2, (.05, -.03), .15), (3.0, (-.07, .08), .15), (4.2, (0, 0), .15), (7.2, (-.08, .06), .1), (8.9, (0, -.04), .2), (11.8, (.06, .09), .2), (15.2, (0, 0), .2), (17.4, (.06, .09), .2), (21.0, (0, 0), .2), (22.9, (.06, .09), .2), (25.6, (0, 0), .15), (S[5], (0, .03))],
 bersaglio=[(0, (330, 300)), (13.0, (620, 254), .3), (17.3, (250, 330), .3), (19.2, (620, 330), .5), (22.8, (400, 260), .3)],
 dx=[(0, "fianco"), (.9, "giu", .3), (2.1, "bocca", .3), (3.0, "giu", .3), (4.3, "su", .25), (7.1, "giu", .24), (10.2, "giu"), (13.0, "IND", .35), (15.1, "fianco", .3), (17.4, "IND", .35), (20.9, "mento", .35), (22.7, "giu", .3), (23.3, "IND", .35), (25.5, "lato", .3), (26.5, "giu", .3), (S[5], "bocca"), (28.2, "su", .25)],
 sx=[(0, "mento"), (1.0, "IND", .3), (2.1, "giu", .3), (4.32, "su", .25), (7.12, "giu", .24), (12.9, "fianco", .3), (15.2, "spalle", .3), (16.7, "fianco", .3), (20.9, "fianco", .3), (22.8, "giu", .3), (25.5, "fianco", .3), (S[5], "giu"), (28.25, "aperte", .25)],
 passi=[(S[2] + .15, 1.1, 3)], dondola=[(4.3, 7.0, .11, 10)], saluta_dx=[(4.4, 7.05, .3, 10), (28.4, 30.4, .28, 10)], saluta_sx=[(4.4, 7.05, .3, 10)])
ESPR = [(0, "concentrato"), (1.0, "paura"), (2.15, "furbo"), (3.0, "curioso"), (4.15, "ride"), (7.12, "stupito"), (7.75, "neutro"), (8.9, "imbarazzo"), (10.4, "felice"), (11.8, "curioso"), (13.2, "sorpreso"), (15.25, "occhiolino"), (16.6, "furbo"), (17.4, "orgoglio"), (18.9, "dubbio"), (21.0, "triste"), (22.9, "felice"), (24.1, "concentrato"), (25.6, "ride"), (S[5], "sorpreso"), (28.2, "felice"), (29.4, "occhiolino")]
SALTI = [(4.4, 85, .36), (4.95, 85, .36), (5.5, 85, .36), (6.05, 85, .36), (6.6, 70, .34), (13.25, 60, .3), (25.65, 80, .36), (28.25, 130, .42), (28.8, 90, .36)]
def rumori(s):
    for k in range(8): s.tic(.0 + k * .5, .06, 1500 if k % 2 else 1250)
    for k in range(5): s.tic(.92 + k * .5, .10, 2300)
    s.tonfo(APRE, .3); s.soffio(APRE - .05, .12, .4)
    for d in (0, .9, 1.6): s.soffio(S[2] + .7 + d, .08, .8); s.pop(S[2] + 1.55 + d, .14, 520 + 160 * d)
    s.pop(S[3] + .3, .15, 520); s.pop(S[3] + 1.7, .15, 380); s.pop(S[4] + .35, .18, 600); s.soffio(S[4] + 1.35, .14, .35)
    for k in range(3): s.pop(S[4] + 1.7 + .42 * k, .13, 560 + 70 * k)
    s.campana(28.25, (1047, 1319, 1568, 2093), .07)
REEL = Reel(S, ["studio_blu"] * 5 + ["finestra_tramonto"], contenuto, testi, (14.3, "C", "Spesso sì"), K, ESPR, SALTI, suoni=rumori)
if __name__ == "__main__": REEL.main()
