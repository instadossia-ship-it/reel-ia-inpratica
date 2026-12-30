"""Motore di montaggio di Pix 3D: usa la libreria pre-renderizzata (strumenti/pix3d/libreria/) e disegna ogni fotogramma in ~0,1 s.
Tutto dipende solo dal tempo t. Vedi LEGGIMI.md e reel_2027_01_01.py come esempio."""
import os, math, json, random, subprocess, ctypes, wave
import numpy as np, cv2, cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont
W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
LIB = os.environ.get("LIB3D", os.path.join(HERE, "libreria"))
LIME, BIANCO, GRIGIO, SCURO, ARANCIO, AZZURRO = "#D4FF3A", "#FFFFFF", "#D5D8E6", "#0E1116", "#FF9F6B", "#7CC4FF"

# ---------- tempo ----------
c01 = lambda x: max(0., min(1., x))
prog = lambda t, a, d: c01((t - a) / d)
eo = lambda p: 1 - (1 - p) ** 3
eio = lambda p: 4 * p ** 3 if p < .5 else 1 - (-2 * p + 2) ** 3 / 2
def back(p, s=1.7): return 1 + (s + 1) * (p - 1) ** 3 + s * (p - 1) ** 2
def settle(t, t0, amp, f=2.5, d=5): return 0 if t < t0 else amp * math.exp(-d * (t - t0)) * math.sin(2 * math.pi * f * (t - t0))
def traccia(ks, t):
    """ks = [(t, valore, durata_arrivo)]: a partire da t va verso il valore in 'durata' con accelerazione e frenata.
    I movimenti si sommano, quindi non ci sono mai salti anche se si accavallano."""
    v = np.array(ks[0][1], float)
    for i in range(1, len(ks)):
        k = ks[i]; d = k[2] if len(k) > 2 else .4
        v = v + (np.array(k[1], float) - np.array(ks[i - 1][1], float)) * eio(prog(t, k[0], d))
    return v if v.ndim else float(v)

def rgb(h): return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
def bgr(h): return tuple(int(h[i:i + 2], 16) for i in (5, 3, 1))

# ---------- compositing (BGRA premoltiplicato, uint8) ----------
def sopra(f, s, x, y, a=1.):
    h, w = s.shape[:2]; x, y = int(round(x)), int(round(y)); x0, y0, x1, y1 = max(0, x), max(0, y), min(f.shape[1], x + w), min(f.shape[0], y + h)
    if x1 <= x0 or y1 <= y0 or a <= 0: return
    s = s[y0 - y:y1 - y, x0 - x:x1 - x]
    if a < 1: s = cv2.convertScaleAbs(s, alpha=a)
    r = f[y0:y1, x0:x1]; ia = cv2.cvtColor(255 - s[..., 3], cv2.COLOR_GRAY2BGR); r[:] = cv2.add(cv2.multiply(r, ia, scale=1 / 255), s[..., :3])
def aggiungi(f, s, x, y, a=1.):
    h, w = s.shape[:2]; x, y = int(round(x)), int(round(y)); x0, y0, x1, y1 = max(0, x), max(0, y), min(f.shape[1], x + w), min(f.shape[0], y + h)
    if x1 <= x0 or y1 <= y0: return
    r = f[y0:y1, x0:x1]; r[:] = cv2.add(r, cv2.convertScaleAbs(s[y0 - y:y1 - y, x0 - x:x1 - x], alpha=a))
def tela(w, h):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(w), int(h)); return s, cairo.Context(s)
def arr(s): s.flush(); return np.frombuffer(s.get_data(), np.uint8).reshape(s.get_height(), s.get_width(), 4)
def premul(im): im = im.copy(); im[..., :3] = cv2.multiply(im[..., :3], cv2.cvtColor(im[..., 3], cv2.COLOR_GRAY2BGR), scale=1 / 255); return im

# ---------- testo: *parola* = lime ----------
FONT = os.path.join(HERE, "..", "fonts", "Nunito.ttf"); _f = {}; _t = {}
def font(n, peso=900):
    if (n, peso) not in _f: _f[n, peso] = ImageFont.truetype(FONT, n); _f[n, peso].set_variation_by_axes([peso])
    return _f[n, peso]
def blocco(righe, n, peso=900, col=BIANCO, col2=LIME, inter=1.12, ombra=True):
    """Restituisce un'immagine premoltiplicata con le righe centrate."""
    k = (tuple(righe), n, peso, col, col2, ombra)
    if k in _t: return _t[k]
    f = font(n, peso); parti = []
    for r in righe:
        seg = []; lime = False
        for i, p in enumerate(r.split("*")):
            if p: seg.append((p, col2 if i % 2 else col))
        parti.append(seg)
    lar = [sum(f.getlength(p) for p, _ in s) for s in parti]; w = int(max(lar)) + 60; lh = int(n * inter); h = lh * len(righe) + 60
    assert w <= W - 40, f"testo troppo largo ({w}px): {righe}"
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for j, s in enumerate(parti):
        x = (w - lar[j]) / 2
        for p, c in s: d.text((x, 20 + j * lh), p, font=f, fill=tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) + (255,)); x += f.getlength(p)
    a = np.array(im)[..., [2, 1, 0, 3]]
    out = premul(a)
    if ombra:
        m = cv2.GaussianBlur(np.roll(a[..., 3], 5, 0), (0, 0), 7); m = cv2.convertScaleAbs(m, alpha=.75); sh = np.dstack([np.zeros_like(m)] * 3 + [m]); sopra4(sh, out); out = sh
    _t[k] = out; return out
def sopra4(dst, s): ia = cv2.merge([255 - s[..., 3]] * 4); dst[:] = cv2.add(cv2.multiply(dst, ia, scale=1 / 255), s)
def scala(im, s): return im if abs(s - 1) < .004 else cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR)
def testo(f, righe, y, n, t, t0, t1=1e9, peso=900, col=BIANCO, pop=False, x=W / 2, **k):
    """y = cima del blocco. Entra a t0 salendo, esce a t1."""
    a = eo(prog(t, t0, .3)) * (1 - eio(prog(t, t1 - .2, .2)))
    if a <= 0: return
    b = blocco(righe, n, peso, col, **k); s = (.7 + .3 * back(prog(t, t0, .38))) if pop else 1; b2 = scala(b, s)
    sopra(f, b2, x - b2.shape[1] / 2, y - 20 + (0 if pop else 26 * (1 - eo(prog(t, t0, .4)))) + (b.shape[0] - b2.shape[0]) / 2, a)
def pillola(f, txt, y, n, t, t0, t1=1e9, fondo=LIME, col=SCURO):
    a = prog(t, t0, .12) * (1 - eio(prog(t, t1 - .2, .2)))
    if a <= 0: return
    k = ("pill", txt, n, fondo)
    if k not in _t:
        w = int(font(n).getlength(txt)) + n * 2 - 10; h = int(n * 1.75); s, c = tela(w, h); c.arc(h / 2, h / 2, h / 2, math.pi / 2, 1.5 * math.pi); c.arc(w - h / 2, h / 2, h / 2, -math.pi / 2, math.pi / 2); c.set_source_rgb(*rgb(fondo)); c.fill()
        im = arr(s).copy(); tx = blocco([txt], n, 900, col, ombra=False); hh = (h - int(n * 1.36)) // 2; sopra4_at(im, tx, (w - tx.shape[1]) // 2, hh - 20); _t[k] = im
    b = scala(_t[k], .6 + .4 * back(prog(t, t0, .35))); sopra(f, b, W / 2 - b.shape[1] / 2, y + (_t[k].shape[0] - b.shape[0]) / 2, a)
def sopra4_at(d, s, x, y):
    H_, W_ = d.shape[:2]; h, w = s.shape[:2]; x0, y0, x1, y1 = max(0, x), max(0, y), min(W_, x + w), min(H_, y + h); r = d[y0:y1, x0:x1].copy(); sopra4(r, s[y0 - y:y1 - y, x0 - x:x1 - x]); d[y0:y1, x0:x1] = r
def barra(f, y, n, i, p, w=420):
    """barra di avanzamento a segmenti: n segmenti, i = scena corrente, p = avanzamento 0-1"""
    g = 14; sw = (w - g * (n - 1)) / n; x0 = (W - w) / 2
    for k in range(n):
        x = int(x0 + k * (sw + g)); cv2.line(f, (x, y), (int(x + sw), y), (110, 84, 86), 9, cv2.LINE_AA); q = 1 if k < i else p if k == i else 0
        if q > .01: cv2.line(f, (x, y), (int(x + sw * q), y), bgr(LIME), 9, cv2.LINE_AA)

# ---------- Pix ----------
_so = os.path.join("/tmp", "tubo_pix3d_%d.so" % os.getpid())
subprocess.check_call(["gcc", "-O3", "-march=native", "-ffast-math", "-shared", "-fPIC", os.path.join(HERE, "tubo.c"), "-o", _so, "-lm"])
_tubo = ctypes.CDLL(_so).tubo
CAM = np.array([0, -11.5, 3.0]); _d = np.array([0, 0, 2.25]) - CAM; _d /= np.linalg.norm(_d); _r = np.array([1., 0, 0]); _u = np.cross(_r, _d); FPX = 80 / 36 * 1040
def _proj(p):
    q = np.asarray(p, float) - CAM; z = q @ _d; return np.stack([450 + FPX * (q @ _r) / z, 520 - FPX * (q @ _u) / z], -1), FPX / z
UNIT = FPX / 11.52; PIEDI = _proj([0, 0, 0])[0]
def _bez(p, n=24): t = np.linspace(0, 1, n)[:, None]; p = [np.array(q, float) for q in p]; return (1 - t) ** 3 * p[0] + 3 * (1 - t) ** 2 * t * p[1] + 3 * (1 - t) * t ** 2 * p[2] + t ** 3 * p[3]
_pr = np.vstack([_bez([(200, 50), (320, 50), (350, 150), (350, 250)]), _bez([(350, 250), (350, 350), (290, 400), (200, 400)])]); _pr = np.stack([(425 - _pr[:, 1]) / 100, (_pr[:, 0] - 200) / 100], 1)[::-1]
def raggio(z): return np.interp(z, _pr[:, 0], _pr[:, 1])

def lime(c):
    """correzione colore: il giallo della luce calda torna verso il lime #C4F43A"""
    r = cv2.min(c[..., 2], c[..., 1]); d = cv2.subtract(r, c[..., 0]); o = c.copy(); o[..., 2] = cv2.subtract(c[..., 2], cv2.convertScaleAbs(d, alpha=.19)); return o
_prof = None
def profondita():
    """profondita' (y) della superficie del corpo per ogni pixel dello sprite; 1.2 fuori dal corpo"""
    global _prof
    if _prof is None:
        yy, xx = np.mgrid[0:1040, 0:900]; x = (xx - 450) / UNIT; z = 2.25 - (yy - 520) / UNIT / _u[2]; r = np.interp(z, _pr[:, 0], _pr[:, 1], left=0, right=0); q = r * r - x * x
        _prof = np.where(q > 0, -.88 * np.sqrt(np.maximum(q, 0)), 1.2).astype(np.float32)
    return _prof
_spr = {}
def sprite(kind, ang):
    if (kind, ang) not in _spr:
        im = cv2.imread(f"{LIB}/{kind}/{ang:+03d}.webp", cv2.IMREAD_UNCHANGED)
        if im is None: im = cv2.imread(f"{LIB}/{kind}/{ang:+03d}.png", cv2.IMREAD_UNCHANGED)
        assert im is not None, (kind, ang)
        if kind == "pix": im[..., :3] = lime(im[..., :3])
        _spr[kind, ang] = premul(im)
    return _spr[kind, ang]
def girato(kind, yaw):
    yaw = max(-60, min(60, yaw)); a = int(math.floor(yaw / 3) * 3); k = (yaw - a) / 3
    if k < .04 or a >= 60: return sprite(kind, a)
    if k > .96: return sprite(kind, a + 3)
    return cv2.addWeighted(sprite(kind, a), 1 - k, sprite(kind, a + 3), k, 0)
_mc = None
def matcap():
    global _mc
    if _mc is None:
        m = cv2.imread(f"{LIB}/matcap.png", cv2.IMREAD_UNCHANGED); a = m[..., 3:] / 255.; ok = (m[..., 3] > 250).astype(np.uint8)
        yy, xx = np.mgrid[0:256, 0:256]; r = np.hypot(xx - 127.5, yy - 127.5) + 1e-6; k = np.minimum(1, 121 / r)
        _mc = cv2.remap(m[..., :3].copy(), (127.5 + (xx - 127.5) * k).astype(np.float32), (127.5 + (yy - 127.5) * k).astype(np.float32), cv2.INTER_LINEAR); _mc = lime(cv2.GaussianBlur(_mc, (0, 0), 2.2)).copy()
    return _mc

# mani: punti nello spazio di Pix (destra dello schermo = +x, davanti = -y, alto = +z). Valori per il lato destro; il sinistro e' speculare
MANI = dict(giu=(1.72, -.35, .95), su=(1.95, -.3, 3.35), aperte=(2.35, -.6, 2.35), fianco=(1.45, -.75, 1.05), mento=(.62, -1.42, 1.28), bocca=(.36, -1.55, 1.62),
            testa=(1.15, -.55, 3.45), petto=(.55, -1.45, 1.0), spalle=(2.05, -.75, 1.75), avanti=(1.0, -1.7, 1.55), lato=(2.5, -.3, 1.75), guancia=(1.02, -1.15, 1.75), occhi=(.55, -1.42, 2.15))
NB = 64; dolce = lambda x: c01(x) ** 2 * (3 - 2 * c01(x))
def mano(n, lato): p = np.array(MANI[n] if isinstance(n, str) else n, float); return p * [lato, 1, 1] if isinstance(n, str) else p
def punta(da, verso, lato, yaw=0., lung=1.75):
    """mano che indica un punto dello schermo, qualunque sia la rotazione del corpo. da = (x, y dei piedi, scala); verso = pixel.
    Restituisce (mano, direzione del dito)"""
    x, y, s = da; q = math.radians(yaw); c, n = math.cos(q), math.sin(q); sp = np.array([lato * 1.38 * c + .05 * n, lato * 1.38 * n - .05 * c, 1.55])
    sx, sy = x + sp[0] * 128 * s, y - 1.55 * 128 * s; d = np.array([verso[0] - sx, verso[1] - sy]); a = math.atan2(-d[1], d[0])
    w = sp + [lung * math.cos(a), -.42, lung * math.sin(a)]; w[1] = min(w[1], -.35) if abs(w[0]) < 1.5 else w[1]
    return np.array([c * w[0] + n * w[1], -n * w[0] + c * w[1], w[2]]), d

def faccia_forme(e, t, lx, lz, ap):
    import viso as _v
    if isinstance(e, dict): return _v.forme(e, t, lx, lz)
    if e in _v.VISI: return _v.forme(dict(v=_v.VISI[e], batti=ap, scatto=(0, 0), parla=None), t, lx, lz)
    return faccia_nome(e, t, lx, lz, ap)
def faccia_nome(e, t, lx, lz, ap):
    """forme della faccia: (tipo, punti (x,z), spessore, colore). ap = apertura occhi 0-1"""
    F = []; EY, MO = "#EAF9FF", LIME; X = .34; Z = 2.03
    lin = lambda pts, w=.095, c=EY: F.append(("l", pts, w, c)); pie = lambda pts, c: F.append(("f", pts, 0, c))
    def ov(x, z, rx, rz, c=EY, n=28): pie([(x + rx * math.cos(6.2832 * i / n), z + rz * math.sin(6.2832 * i / n)) for i in range(n)], c)
    def arco(x, z, w, h, s=.09, c=EY, n=14): lin([(x - w / 2 + w * i / n, z + h * math.sin(math.pi * i / n)) for i in range(n + 1)], s, c)
    def pill(x, rx=.115, rz=.19, z=Z):
        rz *= ap
        if rz < .05: lin([(x - .13 + lx, z + lz), (x + .13 + lx, z + lz)], .075); return
        n = 32; pie([(x + lx + rx * np.sign(math.cos(6.2832 * i / n)) * abs(math.cos(6.2832 * i / n)) ** .72, z + lz + rz * np.sign(math.sin(6.2832 * i / n)) * abs(math.sin(6.2832 * i / n)) ** .72) for i in range(n)], EY)
    def lucciola(x): 
        if ap > .6: ov(x + lx + .04, Z + lz + .075, .034, .045, "#0A0D14")
    ch = lambda: [arco(x, 1.98, .31, .19 * max(.25, ap)) for x in (-X, X)]
    guance = lambda a=1.: [F.append(("b", [(s * .66, 1.76)], .17, a)) for s in (-1, 1)]
    if e == "neutro": pill(-X); pill(X); arco(lx * .5, 1.70, .26, -.06, .065, MO)
    elif e == "felice": ch(); arco(0, 1.74, .42, -.15, .075, MO)
    elif e == "ride":
        ch(); o = .13 + .035 * math.sin(t * 21); pie([(-.24, 1.76), (.24, 1.76)] + [(.24 * math.cos(math.pi * i / 14), 1.76 - (o + .08) * math.sin(math.pi * i / 14)) for i in range(15)], MO); guance(.5)
    elif e == "sorpreso":
        for x in (-X, X): ov(x + lx, Z + .02 + lz, .155, .185 * max(.2, ap)); lucciola(x)
        ov(lx * .4, 1.66, .085, .115, MO)
    elif e == "stupito":
        k = 1 + .04 * math.sin(t * 16)
        for x in (-X, X): ov(x + lx, Z + .03 + lz, .185 * k, .215 * max(.2, ap) * k); lucciola(x)
        ov(lx * .4, 1.62, .13, .14, MO)
    elif e == "curioso": 
        for x, r in ((-X, .15), (X, .19)): pill(x, .12, r)
        arco(X + lx, 2.33 + lz, .28, .05, .06); arco(.05 + lx * .5, 1.69, .20, -.05, .065, MO)
    elif e == "dubbio":
        pill(X, .12, .17); lin([(-X - .15 + lx, Z + lz + .02), (-X + .15 + lx, Z + lz - .02)], .085); lin([(X - .16 + lx, 2.31 + lz), (X + .16 + lx, 2.40 + lz)], .06)
        lin([(-.15 + .3 * i / 12 + lx * .4, 1.68 + .028 * math.sin(i * 1.55)) for i in range(13)], .06, MO)
    elif e == "occhiolino": pill(-X, .12, .2); arco(X, 1.99, .31, .13, .095); arco(.05, 1.74, .36, -.14, .075, MO)
    elif e == "furbo":
        for s in (-1, 1):       # occhi tagliati da una palpebra obliqua
            lid = lambda u: .075 + .055 * u * s
            pie([(s * X + lx + .165 * math.cos(6.2832 * i / 48), Z - .03 + lz + min(.165 * math.sin(6.2832 * i / 48), lid(math.cos(6.2832 * i / 48)))) for i in range(48)], EY)
        lin([(-.17 + .38 * i / 14, 1.70 - .055 * math.sin(math.pi * min(1, i / 11)) + .05 * max(0, (i - 7) / 7) ** 2) for i in range(15)], .07, MO)
    elif e == "paura":
        tr = .012 * math.sin(t * 47)
        for x in (-X, X): ov(x + tr, Z + .03, .14, .17); ov(x + tr + lx * .5, Z + .02, .045, .055, "#0A0D14")
        for s in (-1, 1): lin([(s * (X + .17), 2.29), (s * (X - .13), 2.40)], .055)
        lin([(-.2 + .4 * i / 16 + tr, 1.66 + .035 * math.sin(i * 1.9 + t * 30)) for i in range(17)], .06, MO)
    elif e == "orgoglio":
        for x in (-X, X): arco(x, 2.05, .30, -.10 * max(.3, ap), .09)
        arco(.02, 1.76, .46, -.13, .08, MO); guance(.35)
    elif e == "imbarazzo": 
        for x in (-X, X): pill(x, .10, .14)
        for s in (-1, 1): lin([(s * (X + .13), 2.26), (s * (X - .12), 2.33)], .05)
        lin([(-.14, 1.70), (-.05, 1.675), (.05, 1.705), (.14, 1.68)], .06, MO); guance(1.)
    elif e == "concentrato":
        for s in (-1, 1): pill(s * X, .115, .12, Z - .04); lin([(s * (X + .17), 2.27), (s * (X - .14), 2.18)], .07)
        lin([(-.1 + lx * .4, 1.69), (.1 + lx * .4, 1.69)], .065, MO)
    elif e == "strizza":
        for s in (-1, 1): lin([(s * (X + .14), 2.13), (s * (X - .12), 2.02), (s * (X + .14), 1.91)], .09)
        lin([(-.14 + .28 * i / 8, 1.68 + .03 * (-1) ** i) for i in range(9)], .06, MO)
    elif e == "triste":
        for x in (-X, X): pill(x, .11, .16, Z - .03)
        for s in (-1, 1): lin([(s * (X + .16), 2.22), (s * (X - .12), 2.32)], .06)
        arco(0, 1.62, .3, .09, .065, MO)
    elif e == "stelle":
        for x in (-X, X):
            r = .22 * (1 + .08 * math.sin(t * 11)); a0 = .15 * math.sin(t * 5); pie([(x + (r if i % 2 == 0 else r * .47) * math.sin(a0 + i * math.pi / 5), Z + (r if i % 2 == 0 else r * .47) * math.cos(a0 + i * math.pi / 5)) for i in range(10)], "#FFE25A")
        pie([(-.2, 1.77), (.2, 1.77)] + [(.2 * math.cos(math.pi * i / 14), 1.77 - .17 * math.sin(math.pi * i / 14)) for i in range(15)], MO)
    elif e == "chiusi": [lin([(x - .15, 2.0), (x + .15, 2.0)], .08) for x in (-X, X)]; arco(0, 1.70, .22, -.05, .065, MO)
    else: raise ValueError(e)
    return F
ESPRESSIONI = "neutro felice ride sorpreso stupito curioso dubbio occhiolino furbo paura orgoglio imbarazzo concentrato strizza triste stelle chiusi".split()

def viso(espr, t, seme=1):
    """viso vivo di Pix (vedi viso.py): restituisce (stato, apertura) da passare a pix(espr=, ap=)"""
    import viso as _v
    if any(n == "stelle" for _, n in espr):       # gli occhi a stella non si possono sfumare: si entra ed esce con un battito
        k = max([i for i, e in enumerate(sorted(espr, key=lambda q: q[0])) if e[0] <= t] or [0]); E_ = sorted(espr, key=lambda q: q[0])
        if E_[k][1] == "stelle" or (k + 1 < len(E_) and E_[k + 1][1] == "stelle" and E_[k + 1][0] - t < .1): return viso_nome(espr, t, seme)
        return _v.viso([(a, "stupito" if n == "stelle" else n) for a, n in espr], t, seme)
    return _v.viso(espr, t, seme)
def viso_nome(espr, t, seme=1):
    """espr = [(t, nome)]; restituisce (nome, apertura): i cambi passano da un battito di ciglia, piu' battiti spontanei"""
    cur = [e for e in espr if e[0] <= t][-1][1] if espr[0][0] <= t else espr[0][1]; ap = 1.
    for a, _ in espr[1:]: ap = min(ap, abs(t - a) / .08 if abs(t - a) < .08 else 1)
    r = random.Random(seme); b = 1.1
    while b < 60:
        if all(abs(b - a) > .35 for a, _ in espr): ap = min(ap, abs(t - b) / .075 if abs(t - b) < .075 else 1)
        b += r.uniform(1.7, 3.6)
    return cur, max(.08, ap)

_omb = None
def pix(f, t, x, terra, s=1., alto=0., yaw=0., sq=1., tilt=0., espr="felice", ap=1., look=(0, 0), dx="giu", sx="giu", dito_dx=None, dito_sx=None, cappello=False, oggetto=None):
    """disegna Pix. x, terra: piedi in pixel; alto: altezza da terra in pixel; s: scala (1 = alto 480 px); sq: schiaccia/allunga; tilt in radianti;
    dx/sx: mano (nome in MANI o punto 3D); dito_*: direzione 2D (dx, dy in pixel, y in giu') del dito che indica"""
    global _omb
    k = s * 128 / UNIT; kx, ky = k / math.sqrt(sq), k * sq; c, n = math.cos(tilt), math.sin(tilt)
    A = np.array([[c * kx, -n * ky], [n * kx, c * ky]]); b0 = np.array([x, terra - alto]) - A @ PIEDI
    # ombra a terra
    if _omb is None: _omb = cv2.GaussianBlur(cv2.ellipse(np.zeros((160, 640), np.uint8), (320, 80), (215, 34), 0, 0, 360, 255, -1), (0, 0), 17)
    h_ = c01(1 - alto / (330 * s)); os_ = scala(_omb, s * (.72 + .28 * h_) / math.sqrt(sq)); sh = np.zeros(os_.shape + (4,), np.uint8); sh[..., 3] = os_; sopra(f, sh, x - os_.shape[1] / 2, terra - 8 * s - os_.shape[0] / 2, .25 + .4 * h_)
    R = 620 * s; ox, oy = int(x - R), int(terra - alto - 800 * s); wR, hR = int(2 * R), int(960 * s); off = b0 - [ox, oy]; M = np.hstack([A, off[:, None]])
    ry = math.radians(yaw); Rz = np.array([[math.cos(ry), -math.sin(ry), 0], [math.sin(ry), math.cos(ry), 0], [0, 0, 1]])
    def scr(p): q, z = _proj(np.asarray(p, float) @ Rz.T); return q @ A.T + off, z * k
    Dp = cv2.warpAffine(profondita(), M, (wR, hR), flags=cv2.INTER_LINEAR, borderValue=1.2)
    def braccio(lato, hd, dito):
        shd = np.array([lato * 1.25, -.02, 1.55]); hd = mano(hd, lato); L = np.linalg.norm(hd - shd); g = max(.0, .95 - .45 * L)
        dav = dolce((-hd[1] - .45) / .5)      # quanto la mano e' davanti al corpo
        # il gomito esce di lato e in basso; se la mano e' davanti al corpo il braccio gira intorno, non lo attraversa
        mid = (shd + hd) / 2 + np.array([lato * (.24 + .4 * g + .62 * dav * dolce((1.5 - abs(hd[0])) / .5)), -.12 - .75 * dav * dolce((1.5 - abs(hd[0])) / .5) - 1.15 * dav * dolce(.5 - hd[0] * lato), -.12 - .3 * g]); P = _bez([shd, shd * .35 + mid * .65, hd * .35 + mid * .65, hd], NB)
        q, z = scr(P); im = np.zeros((hR, wR, 4), np.uint8); r3 = np.linspace(.115, .125, NB); yy = (P @ Rz.T)[:, 1]
        mc = matcap(); pp = lambda v: v.ctypes.data_as(ctypes.c_void_p)
        def call(a): a = np.ascontiguousarray(a, np.float32); _tubo(pp(im), wR, hR, pp(a), len(a), pp(mc), pp(Dp))
        call(np.column_stack([q, r3 * z, yy, r3])); e = q[-1]; zz = z[-1]
        if dito is not None:
            d = np.array(dito, float); d /= np.linalg.norm(d) + 1e-6; call([[*(e + d * .08 * zz), .085 * zz, yy[-1], .085], [*(e + d * .42 * zz), .07 * zz, yy[-1], .07]])
        call([[*e, .185 * zz, yy[-1], .185], [*(e + [.01, 0]), .185 * zz, yy[-1], .185]])
        return im
    B = [braccio(1, dx, dito_dx), braccio(-1, sx, dito_sx)]
    corpo = cv2.warpAffine(girato("pix", yaw), M, (wR, hR), flags=cv2.INTER_AREA if k < .5 else cv2.INTER_LINEAR); sopra(f, corpo, ox, oy)
    # faccia sulla visiera curva
    def sup(pts):
        p = np.array(pts, float); r = raggio(p[:, 1]) * 1.03; a = p[:, 0] / (r * .95); return scr(np.column_stack([r * np.sin(a), -.88 * r * np.cos(a), p[:, 1]]))[0]
    q0 = scr([[0, -1.2, 2.0]])[0][0]; fw = int(330 * s); fx, fy = int(q0[0] - fw / 2), int(q0[1] - fw / 2); S, cr = tela(fw, fw); cr.translate(-fx, -fy); cr.set_line_cap(1); cr.set_line_join(1); u = 128 * s
    gu = np.zeros((fw, fw, 4), np.uint8)
    for tp, pts, w_, col in faccia_forme(espr, t, look[0], look[1], ap):
        if tp == "b":
            g0 = sup(pts)[0]; g = cairo.RadialGradient(*g0, 0, *g0, w_ * u * 1.25); g.add_color_stop_rgba(0, 1, .42, .52, .75 * col); g.add_color_stop_rgba(.6, 1, .42, .52, .4 * col); g.add_color_stop_rgba(1, 1, .42, .52, 0); cr.set_source(g); cr.arc(*g0, w_ * u * 1.3, 0, 7); cr.fill(); continue
        P = sup(pts); cr.new_path(); [cr.line_to(*p) for p in P]; cr.set_source_rgb(*rgb(col))
        if tp == "f": cr.close_path(); cr.fill()
        else: cr.set_line_width(w_ * u); cr.stroke()
    F_ = arr(S); q = cv2.resize(F_[..., :3], None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA); q = cv2.resize(cv2.GaussianBlur(q, (0, 0), max(.6, 3.2 * s)), (fw, fw)); aggiungi(f, q, ox + fx, oy + fy, .5); sopra(f, F_, ox + fx, oy + fy)
    if cappello: sopra(f, cv2.warpAffine(girato("hat", yaw), M, (wR, hR), flags=cv2.INTER_LINEAR), ox, oy)
    if oggetto: oggetto(f, lambda p: (lambda q: (q[0][0] + [ox, oy], q[1][0]))(scr([p])))      # cosa tenuta in mano: sopra il corpo, sotto le braccia
    for im in B:
        if 1:
            m = cv2.GaussianBlur(cv2.resize(im[..., 3], None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), (0, 0), 2.6 * s); m = cv2.resize(m, (wR, hR)); m = cv2.min(np.roll(m, int(12 * s), 0), corpo[..., 3]); o = np.zeros((hR, wR, 4), np.uint8); o[..., 3] = m; sopra(f, o, ox, oy, .38); sopra(f, im, ox, oy)

def salto(t, salti):
    """salti = [(t0, altezza_px, durata_aria)]: anticipazione 0,16 s, parabola, atterraggio smorzato. Restituisce (alto, sq)"""
    z, sq = 0., 1.
    for t0, h, d in salti:
        p = prog(t, t0 - .16, .16)
        if t < t0: sq *= 1 - .11 * math.sin(p * math.pi / 2)
        elif t < t0 + d: k = (t - t0) / d; z += 4 * h * k * (1 - k); sq *= 1 - .11 * (1 - eo(prog(t, t0, .07))) + .07 * abs(1 - 2 * k) * prog(t, t0, .07)
        else: u = t - t0 - d; sq *= 1 + .07 * math.exp(-40 * u) - .15 * math.exp(-8 * u) * math.sin(min(1, u / .05) * math.pi / 2) * math.cos(14 * max(0, u - .05))
    return z, sq
def respiro(t): return 1 + .010 * math.sin(t * 2.5)

# ---------- scena: sfondo + schermo ----------
_pl = {}
def sfondo(n):
    if n not in _pl:
        p = f"{LIB}/plates/{n}"; im = cv2.imread(p + ".webp"); im = cv2.imread(p + ".png") if im is None else im; im = cv2.resize(im, (W, H), interpolation=cv2.INTER_LANCZOS4) if im.shape[:2] != (H, W) else im; _pl[n] = (im, json.load(open(p + ".json")))
    return _pl[n]
def scena(nome, contenuto):
    """contenuto: immagine BGR 896x550 da mettere sullo schermo/finestra"""
    im, j = sfondo(nome); f = im.copy(); x0, y0, x1, y1 = j["schermo"]; c = cv2.resize(contenuto, (x1 - x0, y1 - y0)); 
    f[y0:y1, x0:x1] = c; q = cv2.resize(c, None, fx=.125, fy=.125, interpolation=cv2.INTER_AREA); q = cv2.copyMakeBorder(q, 16, 16, 16, 16, cv2.BORDER_CONSTANT); q = cv2.GaussianBlur(q, (0, 0), 7); q = cv2.resize(q, (q.shape[1] * 8, q.shape[0] * 8)); aggiungi(f, q, x0 - 128, y0 - 128, .16)
    return f
def zoom(f, z, cx=540, cy=1150):
    return f if abs(z - 1) < .0008 else cv2.warpAffine(f, np.array([[z, 0, cx * (1 - z)], [0, z, cy * (1 - z)]], np.float32), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def buio_in_alto(f, h=620, a=.45):
    k = ("buio", h, a)
    if k not in _t: g = np.clip(1 - np.arange(h) / h, 0, 1) ** .7 * a; _t[k] = np.repeat(np.repeat((255 * (1 - g)).astype(np.uint8)[:, None, None], W, 1), 3, 2)
    f[:h] = cv2.multiply(f[:h], _t[k], scale=1 / 255)

# ---------- coriandoli / fuochi ----------
COL = ["#FF5A8A", "#FFD23C", "#5AC8FF", "#D4FF3A", "#B98CFF", "#FF8A3C"]
def coriandoli(f, t, t0, origini, n=90, seme=5, forza=1000):
    a = t - t0
    if a < 0 or a > 4.2: return
    r = random.Random(seme)
    for _ in range(n):
        o = r.choice(origini); an = math.radians(r.uniform(o[2] - 32, o[2] + 32)); v = forza * r.uniform(.55, 1.15); sz = r.uniform(9, 17); w1, w2, ph, c = r.uniform(4, 11), r.uniform(2, 6), r.uniform(0, 6), r.choice(COL)
        dr = (1 - math.exp(-2.6 * a)) / 2.6; x = o[0] + v * math.cos(an) * dr + 22 * math.sin(a * w2 + ph); y = o[1] - v * math.sin(an) * dr + 175 * a * a * .55 + 60 * a
        if not -30 < y < H + 30: continue
        q = abs(math.cos(a * w1 + ph)) * .85 + .15; box = cv2.boxPoints(((x, y), (sz, sz * .62 * q), math.degrees(a * w2 + ph))); cv2.fillConvexPoly(f, np.round(box * 16).astype(np.int32), tuple(int(v_ * (.7 + .3 * q)) for v_ in bgr(c)), cv2.LINE_AA, 4)
_fso = "/tmp/fuochi_pix3d_%d.so" % os.getpid(); subprocess.check_call(["gcc", "-O3", "-march=native", "-ffast-math", "-shared", "-fPIC", os.path.join(HERE, "fuochi.c"), "-o", _fso, "-lm"]); _F = ctypes.CDLL(_fso)
_FP = ctypes.POINTER(ctypes.c_float); _cf = ctypes.c_float
# colori come i sali metallici veri (lineari, BGR): stronzio, bario, rame, sodio, titanio, magenta
FC = dict(rosso=(.10, .10, 1.), verde=(.28, 1., .30), blu=(1., .42, .16), oro=(.16, .60, 1.), bianco=(.95, .95, 1.), viola=(1., .28, .72), rosa=(.62, .32, 1.), lime=(.12, 1., .72))
def programma(dur, w, h, seme=3, ritmo=.62, primo=-1.6):
    """lista di scoppi: (t_scoppio, x, y, raggio, tipo, seme, c1, c2, n, salita)"""
    r = random.Random(seme); L = []; t = primo; k = 0; lato = 0
    coppie = [("oro", "bianco"), ("rosso", "oro"), ("blu", "bianco"), ("viola", "rosa"), ("verde", "oro"), ("rosa", "bianco"), ("lime", "bianco"), ("oro", "rosso")]; r.shuffle(coppie)
    while t < dur:
        lato = (lato + r.choice((1, 2))) % 3; x = w * (.2 + .3 * lato + r.uniform(-.07, .07)); tipo = (0, 1, 0, 3, 2, 1)[k % 6]; c1, c2 = coppie[k % 8] if tipo != 2 else ("oro", "bianco")
        R = r.uniform(.24, .36) * h * (1.15 if tipo in (1, 2) else 1); L.append((t, x, h * r.uniform(.24, .44), R, tipo, k + seme * 10, c1, c2, {0: 170, 1: 130, 2: 110, 3: 190}[tipo], r.uniform(.75, .95))); t += ritmo * r.uniform(.6, 1.45); k += 1
    return L
def _notte(w, h, seme, fondo):
    k = ("ciel", w, h, seme, fondo)
    if k not in _t:
        g = np.linspace(0, 1, h)[:, None, None] ** 1.5; sky = (np.array(fondo[0]) * (1 - g) + np.array(fondo[1]) * g).repeat(w, 1).astype(np.float32); r = random.Random(seme); n = np.random.default_rng(seme)
        st = np.zeros((h, w), np.float32)
        for _ in range(150): st[r.randrange(int(h * .62)), r.randrange(w)] = r.uniform(.2, 1) ** 3 * 520
        sky += cv2.GaussianBlur(st, (0, 0), .75)[..., None]
        for piano, (hmin, hmax, col, luci, sf) in enumerate(((60, 150, (40, 24, 26), .32, 1.6), (35, 105, (22, 13, 14), .42, .9))):   # due file di palazzi, le lontane piu' sfocate
            L = np.zeros((h, w, 3), np.float32); A = np.zeros((h, w), np.float32); x = -20
            while x < w:
                b = r.randint(34, 84); hh = r.randint(hmin, hmax) * h // 550; y0 = h - hh; A[y0:, max(0, x):x + b] = 1; L[y0:, max(0, x):x + b] = np.array(col) * r.uniform(.85, 1.2)
                if r.random() < .3: A[max(0, y0 - 24):y0, max(0, x + b // 2 - 1):x + b // 2 + 2] = 1; L[max(0, y0 - 24):y0, max(0, x + b // 2 - 1):x + b // 2 + 2] = col
                for yy in range(y0 + 8, h - 4, 11):
                    for xx in range(x + 6, x + b - 6, 9):
                        if r.random() < luci * .6 and 0 <= xx < w - 4: L[yy:yy + 5, xx:xx + 4] = np.array((95, 165, 225) if r.random() < .85 else (215, 200, 170)) * r.uniform(.35, 1)
                x += b + r.randint(-8, 5)
            A = cv2.GaussianBlur(A, (0, 0), sf)[..., None]; L = cv2.GaussianBlur(L, (0, 0), sf); sky = sky * (1 - A) + L * A if piano else sky * (1 - A) + L
            _t[k + ("sil", piano)] = A
        _t[k] = sky
    return _t[k], 1 - np.maximum(_t[k + ("sil", 0)], _t[k + ("sil", 1)])
def fuochi(t, w=896, h=550, seme=3, prog_=None, fondo=((30, 9, 6), (78, 34, 40)), luce=False, citta=True):
    """notte con fuochi realistici. Con luce=True restituisce anche il colore medio della luce (per illuminare la stanza)"""
    if citta: sky, cielo = _notte(w, h, seme, fondo)
    else: sky, cielo = np.full((h, w, 3), fondo[0], np.float32), np.ones((h, w, 1), np.float32)
    k = ("prg", seme, w, h)
    if prog_ is None: prog_ = _t.setdefault(k, programma(70, w, h, seme))
    g = np.zeros((h, w, 3), np.float32); p = g.ctypes.data_as(_FP); fumo = np.zeros((h // 4, w // 4, 3), np.float32); lum = np.zeros(3, np.float32)
    for t0, x, y, R, tipo, s, c1, c2, n, sal in prog_:
        a = t - t0
        if a < -sal or a > 4: continue
        if a < .5: _F.razzo(p, w, h, _cf(a + sal), _cf(sal), _cf(x + (w / 2 - x) * .16), _cf(h * .93), _cf(x), _cf(y), s)
        if a >= 0:
            C1, C2 = (np.array(FC[c], np.float32) for c in (c1, c2)); _F.scoppio(p, w, h, _cf(a), _cf(x), _cf(y), _cf(R), tipo, s, C1.ctypes.data_as(_FP), C2.ctypes.data_as(_FP), n)
            e = math.exp(-1.9 * a) * min(1, a / .04 + .3) * (R / 170); lum += C1 * e + .5 * math.exp(-14 * a)
            # fumo illuminato dallo scoppio, che il vento porta via
            q = min(1, a * 2.5) * math.exp(-.75 * a); m = np.zeros((h // 4, w // 4), np.float32); rr = random.Random(s)
            for _ in range(7): cv2.circle(m, (int((x + rr.uniform(-.5, .5) * R + 16 * a) / 4), int((y + rr.uniform(-.4, .5) * R + 8 * a) / 4)), int(R * rr.uniform(.14, .3) * (1 + .35 * a) / 4) + 1, 1., -1)
            fumo += cv2.GaussianBlur(m, (0, 0), R * .075)[..., None] * (C1 * 15 * math.exp(-1.6 * a) + np.array([5., 4.5, 4.5])) * q
    b1 = cv2.GaussianBlur(cv2.resize(g, (w // 4, h // 4), interpolation=cv2.INTER_AREA), (0, 0), 3); b2 = cv2.GaussianBlur(b1, (0, 0), 14)
    al = cv2.resize(b1 * 120 + b2 * 260 + fumo * 1.5, (w, h), interpolation=cv2.INTER_LINEAR)
    f = sky * (1 + .5 * (1 - cielo) * min(1, float(lum.max()) * .6)) + al * (.22 + .78 * cielo) + g * 270 * (.05 + .95 * cielo)
    x_ = f / 255; mx = x_.max(2, keepdims=True); x_ = np.where(mx > .75, x_ + np.clip(mx - 1, 0, 2.2) * .28, x_)        # il cuore delle scintille tende al bianco
    f = (255 * np.where(x_ < .72, x_, .72 + .28 * (1 - np.exp(-(x_ - .72) / .28)))).clip(0, 255).astype(np.uint8)
    return (f, np.minimum(lum, 1.6)) if luce else f
def illumina(f, lum, y0=560):
    """la luce dei fuochi colora la stanza e si riflette sul pavimento"""
    if lum.max() < .02: return f
    k = ("lum", y0)
    if k not in _t:
        yy, xx = np.mgrid[0:H // 8, 0:W // 8].astype(np.float32); d = np.hypot((xx - W / 16) / (W / 8), (yy - 118) / (W / 8)); m = np.exp(-(d / .75) ** 2); _t[k] = m
    a = _t[k][..., None] * lum * .16 + 1; return cv2.multiply(f, cv2.resize(a.astype(np.float32), (W, H)), dtype=cv2.CV_8U)
def riflesso(f, img, y=1392, alt=300, forza=.34):
    """specchia la finestra sul pavimento lucido, sfocata e sempre piu' debole"""
    k = ("rifl", y, alt)
    if k not in _t: g = (1 - np.arange(alt) / alt) ** 1.6; _t[k] = np.repeat((g[:, None, None] * 255).astype(np.uint8), 3, 2).repeat(W, 1)
    q = cv2.resize(img[::-1], (W // 8, alt // 8), interpolation=cv2.INTER_AREA); q = cv2.GaussianBlur(q, (0, 0), sigmaX=2.2, sigmaY=5); q = cv2.resize(q, (W, alt)); q = cv2.subtract(q, (52, 30, 34, 0)); q = cv2.multiply(q, _t[k], scale=forza / 255); f[y:y + alt] = cv2.add(f[y:y + alt], q)

# ---------- suono ----------
SR = 44100
class Suoni:
    def __init__(s, dur): s.a = np.zeros(int(SR * dur) + SR); s.r = np.random.default_rng(1)
    def _add(s, t, x, g):
        i = int(t * SR)
        if i < 0: x = x[-i:]; i = 0
        s.a[i:i + len(x)] += g * x[:len(s.a) - i]
    def _t(s, d): return np.arange(int(SR * d)) / SR
    def pop(s, t, g=.2, f=480): x = s._t(.14); s._add(t, np.sin(2 * np.pi * (f + 1500 * x) * x) * np.exp(-30 * x) * np.minimum(1, x * 400), g)
    def tonfo(s, t, g=.35): x = s._t(.22); s._add(t, np.sin(2 * np.pi * np.cumsum(60 + 95 * np.exp(-28 * x)) / SR) * np.exp(-17 * x), g)
    def soffio(s, t, g=.14, d=.35):
        x = s._t(d); n = s.r.standard_normal(len(x)); k = 9; n = np.convolve(n, np.ones(k) / k, 'same') - np.convolve(n, np.ones(80) / 80, 'same'); s._add(t, n * np.sin(np.pi * x / d) ** 2, g * 1.8)
    def campana(s, t, note=(1047, 1319, 1568), g=.09, passo=.07):
        for i, f in enumerate(note): x = s._t(.9); s._add(t + i * passo, (np.sin(2 * np.pi * f * x) + .3 * np.sin(2 * np.pi * f * 2.76 * x) * np.exp(-6 * x)) * np.exp(-5 * x), g)
    def tic(s, t, g=.1, f=1900): x = s._t(.05); s._add(t, np.sin(2 * np.pi * f * x) * np.exp(-90 * x), g)
    def botto(s, t, g=.12): x = s._t(.7); n = np.convolve(s.r.standard_normal(len(x)), np.ones(40) / 40, 'same'); s._add(t, n * np.exp(-7 * x) * 3, g)
    def fuochi(s, prg, da, a, spost=0., g=.10):
        """un botto ovattato e uno sfrigolio per ogni scoppio del programma"""
        for t0, _, _, R, tipo, k, *_r in prg:
            if da <= t0 + spost <= a:
                s.botto(t0 + spost + .04, g * (.7 + .3 * (k % 3) / 2)); x = s._t(.9); n = s.r.standard_normal(len(x)) * (s.r.random(len(x)) > .985); s._add(t0 + spost + .45, n * np.exp(-3 * x), g * (.9 if tipo == 3 else .35))
    def salva(s, p):
        with wave.open(p, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(s.a, -1, 1) * 32000).astype(np.int16).tobytes())

def esporta(fotogramma, dur, out, suoni=None, musica=True, inizio_musica=0, vol=.55, da=0, a=None):
    n0, n1 = int(da * FPS), int(round((a or dur) * FPS)); wav = f"/tmp/sfx_{os.getpid()}.wav"; (suoni or Suoni(dur)).salva(wav); os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-stream_loop", "-1", "-ss", str(da + inizio_musica), "-i", f"{REPO}/musica/pix-lofi.mp3", "-ss", str(da), "-i", wav,
           "-filter_complex", f"[1:a]volume={vol if musica else 0},afade=t=in:d=0.15,afade=t=out:st={max(0, (n1-n0)/FPS-1.2)}:d=1.2[m];[m][2:a]amix=inputs=2:normalize=0,alimiter=limit=0.89[a]", "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-t", f"{(n1-n0)/FPS}", "-movflags", "+faststart", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(n0, n1): p.stdin.write(fotogramma(i / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0
def anteprima(fotogramma, tempi, out, w=360): 
    im = [cv2.resize(fotogramma(t), (w, w * 16 // 9), interpolation=cv2.INTER_AREA) for t in tempi]; n = min(6, len(im)); im += [np.zeros_like(im[0])] * (-len(im) % n); cv2.imwrite(out, np.vstack([np.hstack(im[i:i + n]) for i in range(0, len(im), n)]))
