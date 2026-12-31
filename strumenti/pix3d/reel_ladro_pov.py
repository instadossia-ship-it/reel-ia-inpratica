"""Versione in PRIMA PERSONA di reel_ladro.py: chi guarda e' Gino. Stessi tempi, battute, schermi e suoni; cambiano sguardo, mani e luci. Gino si vede solo nel finale.
uso: --prev t...; esportazione: python3 esporta_diviso.py reel_ladro_pov OUT.mp4"""
import sys
import reel_ladro as L
from reel_ladro import *
from reel_ladro import _P
CX = 540; SPV = .90; VIA = SALTA + .50
# ---------- sguardo ----------
VISO, SCH = (1.68, 540, 1326, 960), (1.13, 540, 885, 800)          # zoom, punto guardato (x, y), altezza sullo schermo
VISTE = [(0, (1.10, 540, 1150, 960)), (1.75, (1.42, 540, 1190, 960), .75), (3.0, (1.42, 660, 1140, 960), .5), (T["shh"] + .25, (1.42, 600, 960, 960), .6), (T["shh"] + .85, (1.42, 420, 1000, 960), .55), (T["shh"] + 1.4, (1.42, 400, 1230, 960), .4), (T["shh"] + 1.9, (1.42, 530, 1290, 960), .35), (T["sera"] - .05, (1.85, 540, 1326, 960), .16),
 (T["urlo"], (1.40, 540, 1200, 960), .16), (T["chisei"], VISO, .4), (T["mezza"], (1.75, 540, 1326, 960), .6), (T["soldi"], VISO, .4), (T["domani"], SCH, .5), (T["temi"], VISO, .45), (T["io1"] - .1, SCH, .4), (T["pubb"], VISO, .4), (T["io2"] - .1, SCH, .4), (T["comm"], VISO, .4), (T["io3"] - .1, SCH, .4), (T["colleghi"], VISO, .45), (T["decide"] - .1, SCH, .45), (T["sbagli"], VISO, .45), (T["numeri"] - .1, SCH, .45), (T["anchio"], VISO, .45), (T["sento"], (1.42, 540, 1036, 960), .45), (T["muto"], (2.15, 540, 1326, 960), .22), (T["video"], VISO, .5), (T["porta"] + .9, (1.5, 590, 1290, 960), .7)]
def cam(t):
    v = traccia(VISTE, t); z, cx, cy, sy = v; pk = parlato(t, "L"); passo = prog(t, 0, .1) * (1 - prog(t, 1.6, .3))
    dx = 7 * math.sin(t * 1.13) + 4 * math.sin(t * 2.31 + 1) + 5 * pk * math.sin(t * 5.3); dy = 6 * math.sin(t * 1.57 + 2) + 3 * math.sin(t * 2.9) + 7 * pk * math.sin(t * 9) + 10 * passo * math.sin(t * 8)
    dy -= 95 * math.sin(math.pi * prog(t, SALTA, .5)) ; dy += 120 * settle(t, VIA, 1, 2.0, 6)                                   # salto giu' dal davanzale e atterraggio
    u = T["urlo"]; dx += 34 * settle(t, u + .04, 1, 7, 4.5); dy += 40 * settle(t, u + .02, 1, 5.5, 4.5); dy += 26 * settle(t, T["colleghi"] + 1.57, 1, 2.4, 6)
    ro = .5 * math.sin(t * .9 + .5) + .35 * math.sin(t * 2.1) + 3.2 * settle(t, u + .04, 1, 5, 4) + 1.6 * settle(t, VIA, 1, 2.2, 5) + 2.2 * math.sin(t * 6.3) * passo * (.4 + .6 * abs(math.sin(t * 3))) + (4 * eio(prog(t, T["muto"], .25)) - 4 * eio(prog(t, T["video"], .3)))
    cx += dx / z; cy += dy / z; sx = 540.; m = 1.03; cx = min(max(cx, sx / z * m), W - (W - sx) / z * m); cy = max(min(cy, H - (H - sy) / z * m), sy / z * m); return (z, cx, cy, sx, sy), ro
# ---------- mani ----------
_a = {}
def _im(n):
    if n not in _a: _a[n] = premul(cv2.imread(f"{LIB}/pov/{n}.webp", -1))
    return _a[n]
ANC = dict(aperta=(443, 370), indice=(430, 440), torcia=(450, 434), presa=(450, 434), sacco=(450, 434), torcia_sola=(430, 420)); PUNTA = dict(torcia=(405, 205))
def mettimano(f, n, x, y, sc=.75, ang=0., lato=1, lum=None, a=1.):
    im = _im(n); ax, ay = ANC[n]; g = math.radians(ang); c, s_ = sc * math.cos(g), sc * math.sin(g); M_ = np.array([[c * lato, -s_, 0], [s_ * lato, c, 0]], np.float32); M_[:, 2] = np.array([x, y]) - M_[:, :2] @ [ax, ay]
    o = cv2.warpAffine(im, M_, (W, H), flags=cv2.INTER_AREA if sc < .6 else cv2.INTER_LINEAR)
    if lum is not None: o = np.dstack([np.clip(o[..., :3] * lum, 0, 255).astype(np.uint8), o[..., 3]])
    sopra(f, o, 0, 0, a); return lambda p: M_[:, :2] @ np.array(p, float) + M_[:, 2]
# (inizio, fine, mano, lato, (x, y), scala, angolo, oscillazione (dx, dy, dang, freq))
g = lambda n, d=0.: T[n] + d
MANI_ = [(g("urlo", .02), g("chisei", .1), "aperta", 1, (850, 1180), .80, 14, (14, 10, 3, 52)), (g("urlo", .02), g("chisei", .1), "aperta", -1, (230, 1180), .80, -14, (14, 10, 3, 49)),
 (g("chisei", .15), g("pix", .1), "indice", 1, (800, 1225), .74, -10, (6, 10, 2, 9)), (g("gino", .12), g("gino", 2.35), "aperta", 1, (840, 1225), .74, 6, (22, 4, 9, 8)),
 (g("ladro", .15), g("ladro", 1.85), "aperta", 1, (880, 1315), .72, 16, (5, 8, 2, 3)), (g("ladro", .2), g("ladro", 1.85), "aperta", -1, (200, 1325), .72, -16, (5, 8, 2, 3.2)),
 (g("soldi", .1), g("solo", .55), "sacco", 1, (820, 1295), .80, -4, (8, 12, 4, 6)), (g("sveglio", .12), g("sveglio", 1.65), "indice", 1, (820, 1265), .74, -8, (6, 10, 2, 8)),
 (g("temi", .12), g("temi", 1.45), "indice", 1, (830, 1225), .74, 0, (6, 14, 3, 8)), (g("pubb", .1), g("pubb", 1.4), "aperta", -1, (230, 1285), .72, -12, (6, 12, 4, 8)), (g("comm", .1), g("comm", 1.65), "aperta", 1, (870, 1315), .72, 12, (6, 12, 4, 8)), (g("comm", .16), g("comm", 1.65), "aperta", -1, (210, 1325), .72, -12, (6, 12, 4, 7.6)),
 (g("colleghi", .9), g("colleghi", 2.75), "aperta", 1, (800, 1262), .70, -14, (5, 14, 2, 9)), (g("sbagli", .1), g("sbagli", 1.55), "indice", 1, (820, 1245), .74, -6, (20, 4, 7, 9)),
 (g("anchio", .15), g("anchio", 1.7), "presa", -1, (190, 1225), .74, -10, (4, 12, 3, 7)), (g("musica", .1), g("musica", 2.05), "aperta", 1, (860, 1295), .72, 10, (24, 6, 8, 6)), (g("musica", .16), g("musica", 2.05), "aperta", -1, (220, 1295), .72, -10, (24, 6, 8, 6)),
 (g("seguo", .05), g("seguo", 1.0), "sacco", 1, (800, 1225), .80, 0, (5, 8, 3, 5)), (g("seguo", 1.12), g("seguo", 2.38), "aperta", 1, (850, 1225), .76, 8, (4, 8, 2, 5)), (g("porta", .9), g("porta", 2.28), "aperta", 1, (840, 1265), .74, 6, (26, 5, 10, 9))]
def mani(f, t, lum):
    for a, b, n, l, (x, y), sc, an, (ox, oy, oa, fr) in MANI_:
        if not a <= t <= b: continue
        q = back(prog(t, a, .30), 1.2) - eio(prog(t, b - .22, .22)); u = t - a; am = min(1, u / .3); x += l * 90 * (1 - q) + ox * am * math.sin(u * fr); y += 1050 * (1 - q) + oy * am * math.sin(u * fr * 1.07 + 1)
        if n == "indice" or n == "aperta": y -= 16 * parlato(t, "L")
        mettimano(f, n, x, y, sc, an + 10 * l * (1 - q) + oa * am * math.sin(u * fr + .4), l, lum)
MIRA_ = [(0, (930, 1270)), (T["shh"] + .15, (820, 560), .6), (T["shh"] + .75, (190, 640), .6), (T["shh"] + 1.3, (110, 1380), .45), (T["shh"] + 1.85, (540, 1300), .4), (T["urlo"], (700, 420), .25)]
# ---------- buio ----------
def buio(f, t, C, pp, k, lamp, tg):
    z, cx, cy, sx, sy = C; h, w = H // 4, W // 4; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); X, Y = ((xx * 4 - sx) / z + cx), ((yy * 4 - sy) / z + cy); m = np.ones((h, w, 3), np.float32) * np.array([.34, .19, .16], np.float32); m += np.exp(-((X - 560) / 330) ** 2 - ((Y - 1500) / 150) ** 2)[..., None] * np.array([.34, .26, .20], np.float32); al = np.zeros((h, w), np.float32)
    if lamp is not None:
        b, a = np.array(tg) / 4, np.array(lamp) / 4; d = b - a; D = np.linalg.norm(d) + 1e-3; d /= D; u = (xx - a[0]) * d[0] + (yy - a[1]) * d[1]; v = np.abs(-(xx - a[0]) * d[1] + (yy - a[1]) * d[0]); R = 50 * z; r = np.hypot(xx - b[0], yy - b[1]) / R; on = prog(t, TORCIA, .05); r = r * (1 + .03 * np.sin(np.arctan2(yy - b[1], xx - b[0]) * 3)); sp = 1 / (1 + np.exp((r - 1) * 12)) * (1 - .2 * r.clip(0, 1)) + .18 * np.exp(-(r / 1.8) ** 2); lar = 11 + (R - 11) * np.clip(u / D, 0, 1)
        m += on * sp[..., None] * np.array([.80, .98, 1.10], np.float32); al = on * (np.exp(-(v / lar) ** 2 * 1.8) * np.clip(u / 6, 0, 1) * np.clip((D - u) / (R * .9), 0, 1) * (.24 - .15 * np.clip(u / D, 0, 1)) + .5 * np.exp(-((xx - a[0]) ** 2 + (yy - a[1]) ** 2) / 15 ** 2))
    m = cv2.resize(m, (W, H)); em = np.zeros((H, W), np.float32); x0, y0, a_, b_ = pp["x"], pp["terra"] - pp["alto"] - 2.03 * 128 * pp["s"], int(.62 * 128 * pp["s"]), int(.33 * 128 * pp["s"]); X0, Y0, X1, Y1 = max(0, int(x0 - a_)), max(0, int(y0 - b_)), min(W, int(x0 + a_)), min(H, int(y0 + b_))
    if X1 > X0 and Y1 > Y0: em[Y0:Y1, X0:X1] = np.clip((f[Y0:Y1, X0:X1].astype(np.float32).min(2) - 150) / 60, 0, 1)
    gl = cv2.GaussianBlur(cv2.resize(em, (w, h), interpolation=cv2.INTER_AREA), (0, 0), 5 * z); q = f * np.maximum(m, em[..., None]) + cv2.resize(gl, (W, H))[..., None] * np.array([110, 95, 62]) + cv2.resize(al, (W, H))[..., None] * np.array([165, 210, 235]); return np.clip(f * (1 - k) + q * k, 0, 255).astype(np.uint8)
# ---------- maschera e palpebre ----------
def _masch():
    yy, xx = np.mgrid[0:H:4, 0:W:4].astype(np.float32); v = np.minimum(((xx - 330) / 520) ** 2 + ((yy - 930) / 1075) ** 2, ((xx - 750) / 520) ** 2 + ((yy - 930) / 1075) ** 2); return cv2.resize(cv2.GaussianBlur(np.clip((v - .98) / .10, 0, 1), (0, 0), 5), (W, H))
MASCH = _masch()
BATTITI = [(VIA, .22), (T["urlo"] + .5, .20), (T["urlo"] + .78, .20), (T["pix"] + 1.1, .2), (T["mezza"] + .1, .2), (T["domani"] + .15, .2), (T["comm"] + .1, .2), (T["avvio"] + .1, .2), (T["anchio"] + .1, .2), (T["video"] + .1, .2), (T["seguo"] + 1.0, .2)]
def palpebre(f, t):
    e = 0.
    for a, d in BATTITI: e = max(e, math.sin(math.pi * prog(t, a, d)) ** .8)
    e = max(e, eio(prog(t, FIN - .14, .14)) * (t < FIN), (1 - eo(prog(t, FIN, .22))) * (t >= FIN))
    if e > .02:
        y = (H / 2 + 130) * e; xs = np.linspace(-60, W + 60, 40); k = ((xs - 540) / 600) ** 2; su = np.stack([xs, y - 150 + 150 * k], 1); giu = np.stack([xs, H - y + 150 - 150 * k], 1); m = np.zeros((H // 2, W // 2), np.uint8)
        for p, b in ((su, -200), (giu, H + 200)): cv2.fillPoly(m, [np.int32(np.vstack([p, [[W + 60, b], [-60, b]]]) / 2)], 255)
        m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 9), (W, H)).astype(np.float32)[..., None] / 255; f[:] = (f * (1 - m) + np.array([16, 10, 14]) * m).astype(np.uint8)
def mascherina(f, t):
    a = MASCH * (1 if t < 3 else 1 - .25 * prog(t, 3, 2)); f[:] = (f * (1 - a[..., None]) + np.array([22, 14, 18]) * a[..., None]).astype(np.uint8)
def posa(t):
    L.PX, L.YK = CX, .1; p = L.posa_pix(t); L.PX, L.YK = 300, 1.; p.update(s=SPV, yaw=p["yaw"] + 3 * math.sin(t * .8), look=(p["look"][0] * .15, p["look"][1]), dito_dx=p["dito_dx"]); return p
def finestra(f, t):
    """la finestra vista da fuori, con le mani sul davanzale; poi ci passa attraverso"""
    if t > VIA: return
    su = .36 * eio(prog(t, .12, .5)) + .30 * eio(prog(t, .72, .4)) + .34 * eio(prog(t, 1.2, .45)); y = 1020 + 560 * su + 6 * math.sin(t * 9); p = prog(t, SALTA - .12, .5); z = .98 * (1 + 2.4 * p ** 2.2); y += 900 * p ** 2; im = _im("finestra"); ang = math.radians(1.2 * math.sin(t * 5.1)); c, s_ = z * math.cos(ang), z * math.sin(ang); M_ = np.array([[c, -s_, 0], [s_, c, 0]], np.float32); M_[:, 2] = np.array([540, y]) - M_[:, :2] @ [750, 2060]
    o = cv2.warpAffine(im, M_, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); lu = np.array([1.0, .80, .74]); sopra(f, np.dstack([np.clip(o[..., :3] * lu, 0, 255).astype(np.uint8), o[..., 3]]), 0, 0)
    for l, a, b in ((-1, -.15, 1.92), (1, .18, 1.85)):
        q = back(prog(t, a, .3), 1.1) - eio(prog(t, b, .25)); tr = 3 * math.sin(t * 40 + l) * (.12 < t < 1.6); mettimano(f, "presa", 540 + l * (285 + 60 * (1 - q)) + tr, y - 35 + 900 * (1 - q), .74, l * (9 + 5 * math.sin(t * 5 + l)), l, np.array([.80, .66, .62]))
def base(t):
    if t >= FIN: return L.base(t)
    C, ro = cam(t); z, cx, cy, sx, sy = C; li = acceso(t); sc = schermo(t) if li > 0 else np.zeros((CH, CW, 3), np.uint8) + np.uint8([34, 22, 18]); f = scena("studio_ladro", (sc * min(1, li * 1.2)).astype(np.uint8) if 0 < li < 1 else sc); sf = max(0, 5.5 * (z - 1.25)); f = affine(f, C, sf)
    pp = posa(t); _P[0] = parlato(t, "P") if B[qui(t)][0] != "urlo" else .9 * (T["urlo"] + .05 < t < T["urlo"] + 1.1); pp.update(x=(CX - cx) * z + sx, terra=(TER - cy) * z + sy, s=SPV * z, alto=pp["alto"] * z); pix(f, t, **pp); scrivania(f, pp["x"], (TER - cy) * z + sy, SPV * z); lamp = tg = tor = None; lum = None
    if li < 1:
        m = traccia(MIRA_, t); tg = np.array([(m[0] - cx) * z + sx, (m[1] - cy) * z + sy]); tg += [9 * math.sin(t * 2.7), 8 * math.sin(t * 3.4)]
        if t > 2.45:
            q = back(prog(t, 2.45, .3), 1.1); vo = prog(t, T["urlo"] + .03, .5); x, y = 790 + .13 * (tg[0] - 540), 1500 + .10 * (tg[1] - 960) + 900 * (1 - q); an = math.degrees(math.atan2(tg[0] - x, y - tg[1])) * .8 + 8
            tor = (x, y, an, vo)
            if t >= TORCIA: g_ = math.radians(an); s_ = .80; v = (np.array(PUNTA["torcia"]) - ANC["torcia"]) * s_; lamp = np.array([x + v[0] * math.cos(g_) - v[1] * math.sin(g_), y + v[0] * math.sin(g_) + v[1] * math.cos(g_)]) if vo <= 0 else None
        f = buio(f, t, C, pp, 1 - li, lamp, tg); lum = np.array([.62, .50, .47]) * (1 - li) + li
    if abs(ro) > .08: f = cv2.warpAffine(f, cv2.getRotationMatrix2D((540, 960), ro, 1 + .012 * abs(ro)), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    if tor is not None or T["urlo"] <= t < T["urlo"] + .9:
        u = t - T["urlo"] - .03
        if u < 0 and tor: mettimano(f, "torcia", tor[0], tor[1], .80, tor[2], 1, lum)
        elif 0 <= u < .85: mettimano(f, "torcia_sola", 790 - 260 * u, 1330 - 1750 * u + 2900 * u * u, .72 * (1 - .25 * u), 20 - 620 * u, 1, lum)      # la torcia gli vola via
    finestra(f, t); mani(f, t, lum); mascherina(f, t); return f
_sf2 = {}; SU = ("domani", "io1", "io2", "io3", "decide", "numeri")
def fumetto(f, t):
    i = qui(t); nome, chi, righe, d = B[i][:4]
    if not righe: return
    a = T0[i] + .05
    for P_ in ([True, False] if chi == "Z" else [chi == "P"]):
        n = 118 if len(righe) == 1 and len(righe[0]) < 14 else 76 if len(righe) < 3 else 66
        if nome == "urlo": n = 150 if len(righe[0]) < 12 else 126
        if max(len(r) for r in righe) > 22: n = 68
        k = (i, P_)
        if k not in _sf2:
            tx = blocco(righe, n, 900, SCURO, "#5A2BD6" if P_ else "#D9381E", ombra=False); w, h = tx.shape[1] + 50, tx.shape[0] + 16; m = 60; S, c = tela(w + 2 * m, h + 2 * m + 60); tp = m + w / 2 + (0 if P_ else 60); rett(c, m, m, w, h, 54); y_ = m + h; c.move_to(tp - 34, y_ - 4); c.line_to(tp + 14, y_ + 56); c.line_to(tp + 34, y_ - 4); c.close_path(); c.set_source_rgb(*rgb(LIME if P_ else "#FFF4EC")); c.fill(); im = arr(S).copy(); o = np.zeros_like(im); o[..., 3] = cv2.convertScaleAbs(cv2.GaussianBlur(np.roll(im[..., 3], 12, 0), (0, 0), 16), alpha=.5); sopra4(o, im); M.sopra4_at(o, tx, m + 25, m + 8); _sf2[k] = (o, w, h, m, tp)
        im, w, h, m, tp = _sf2[k]; s = .55 + .45 * back(prog(t, a, .26), 1.9); al = prog(t, a, .07) * (1 - prog(t, T0[i + 1] - .07, .07)); dx = 0
        if nome == "urlo": s *= 1 + .025 * math.sin(t * 50) * math.exp(-2 * (t - a)); dx = 7 * math.sin(t * 63) * math.exp(-1.5 * (t - a))
        y1 = (470 if nome in SU else 560) if P_ else 1612; b = scala(im, s); sopra(f, b, 540 - w / 2 - m + tp * (1 - s) + dx, y1 - h - m + (h + m + 50) * (1 - s), al)
def fotogramma(t):
    f = base(t); n = B[qui(t)][0]
    if n == "fine": f = L.testi(buio_in_alto(f, 640, .55) or f, t); palpebre(f, t); return f
    palpebre(f, t)
    if n == "gancio": buio_in_alto(f, 640, .55); testo(f, ["Un ladro entra in casa…"], 216, 80, t, -.3, T0[1] - .02); testo(f, ["*ma dentro c'è un'IA*"], 324, 92, t, 1.05, T0[1] - .02)
    else: fumetto(f, t)
    if T["io3"] + .3 <= t < T["avvio"]: pillola(f, "RISPOSTA DEL QUIZ: B · UN'IA", 118, 42, t, T["io3"] + .3, T["avvio"] - .02, "#FFE9B0")
    testo(f, ["@ia.inpratica"], 1712, 40, max(t, 1), 0, 1e9, 800, "#D9DBEA"); return f
suoni, VOL = L.suoni, L.VOL
if __name__ == "__main__" and sys.argv[1] == "--prev": anteprima(fotogramma, [float(x) for x in sys.argv[2:]], "/tmp/k/r3d.jpg", 330)
