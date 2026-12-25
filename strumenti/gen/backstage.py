import sys, math, random
sys.path.insert(0, "/home/claude/gen")
from reel import W, H, BG, CARD, LINE, TXT, SOFT, MUTED, LIME, ORANGE, TITLE, SEMI, BODY, text_c, prog, clamp
from PIL import Image, ImageDraw
import reel0b as P

DARKL = (184, 224, 42)   # darker lime for arms
BLUE = (124, 196, 255)

def body_geom(cx, feet, height, lift=0.0):
    h = height; w = height * P.SW / P.SH
    top = feet - lift - h
    return w, h, top

def arm(d, x0, y0, x1, y1, wdt=26):
    d.line((x0, y0, x1, y1), fill=DARKL, width=wdt)
    r = wdt / 2
    for x, y in ((x0, y0),): d.ellipse((x - r, y - r, x + r, y + r), fill=DARKL)
    d.ellipse((x1 - r - 6, y1 - r - 6, x1 + r + 6, y1 + r + 6), fill=LIME)  # little hand

def header(d, l1, l2):
    text_c(d, 260, "DIETRO LE QUINTE", SEMI(46), LIME)
    text_c(d, 345, l1, TITLE(80), TXT)
    text_c(d, 440, l2, TITLE(80), TXT)

def caption(d, s, col=SOFT, a=1.0):
    text_c(d, 1560, s, TITLE(58), col, a=a)

# ---------------- 1. Pix al computer ----------------
CODE = [(60, LIME), (140, SOFT), (100, BLUE), (180, SOFT), (80, LIME), (150, SOFT), (120, BLUE), (170, SOFT)]

def s_computer(t):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    header(d, "Pix al lavoro sul", "reel di domani")
    err = 3.0 <= t < 4.6; ok = t >= 5.2
    shake = (math.sin(t * 60) * 10) if 3.0 <= t < 3.5 else 0
    # monitor (right)
    mx0, my0, mx1, my1 = 560 + shake, 700, 1000 + shake, 1060
    d.rounded_rectangle((mx0 - 14, my0 - 14, mx1 + 14, my1 + 14), radius=26, fill=LINE)
    scr = (60, 22, 18) if err else ((30, 44, 14) if ok else CARD)
    d.rounded_rectangle((mx0, my0, mx1, my1), radius=16, fill=scr)
    d.rectangle((770, 1074, 790, 1170), fill=LINE); d.rounded_rectangle((700, 1160, 860, 1180), radius=8, fill=LINE)
    if err:
        text_c(d, 790, "ERRORE!", TITLE(78), ORANGE, dy=shake) if False else d.text((mx0 + (mx1 - mx0) / 2 - d.textlength("ERRORE!", font=TITLE(78)) / 2, 800), "ERRORE!", font=TITLE(78), fill=ORANGE)
        d.text((mx0 + 220 - d.textlength("riga 42", font=BODY(40)) / 2, 910), "riga 42", font=BODY(40), fill=ORANGE)
    elif ok:
        tw = d.textlength("FUNZIONA!", font=TITLE(64)); d.text((780 - tw / 2, 840), "FUNZIONA!", font=TITLE(64), fill=LIME)
    else:
        tt = t if t < 3.0 else t - 4.6 + 3.0
        n = clamp(tt / 2.8) * len(CODE)
        for i, (wl, c) in enumerate(CODE):
            if i < int(n): L = wl
            elif i == int(n): L = wl * (n - int(n))
            else: break
            y = my0 + 30 + i * 40
            ind = 30 if i % 3 else 0
            d.rounded_rectangle((mx0 + 30 + ind, y, mx0 + 30 + ind + L * 1.6, y + 18), radius=9, fill=c)
        if int(t * 3) % 2 == 0:
            i = min(int(n), len(CODE) - 1); y = my0 + 30 + i * 40
            d.rectangle((mx0 + 40 + CODE[i][0] * 1.6 + 30, y - 4, mx0 + 52 + CODE[i][0] * 1.6 + 30, y + 22), fill=TXT)
    # Pix (left), sitting behind desk
    cx, feet, ph = 330, 1330, 430
    if ok: lift = abs(math.sin((t - 5.2) * 7)) * 70 * clamp(1 - (t - 6.6) / 0.8)
    elif err: lift = 0
    else: lift = abs(math.sin(t * 9)) * 6
    expr = "felice" if ok else ("sorpreso" if 3.0 <= t < 3.6 else ("perplesso" if err else "neutro"))
    sx = (math.sin(t * 45) * 6) if 3.6 <= t < 4.6 else 0
    P.pix(im, cx + sx, feet, ph, expr, 0.0, lift, P.blink_at(t, [1.2, 2.5]) and not err)
    w, h, top = body_geom(cx + sx, feet, ph, lift)
    sy = top + h * 0.56
    # coffee mug with steam (on desk, right of keyboard)
    d.rounded_rectangle((870, 1230, 950, 1320), radius=14, fill=ORANGE)
    d.ellipse((935, 1250, 985, 1295), outline=ORANGE, width=12)
    for k in range(3):
        ph2 = (t * 0.8 + k / 3) % 1
        x = 890 + k * 22 + 8 * math.sin(t * 4 + k); y = 1215 - ph2 * 120
        a = math.sin(ph2 * math.pi)
        c = tuple(int(BG[i] + (MUTED[i] - BG[i]) * a) for i in range(3))
        d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=c)
    # desk
    d.rounded_rectangle((60, 1320, W - 60, 1360), radius=14, fill=LINE)
    d.rectangle((110, 1360, 140, 1480), fill=LINE); d.rectangle((W - 140, 1360, W - 110, 1480), fill=LINE)
    # keyboard
    d.rounded_rectangle((170, 1288, 600, 1322), radius=10, fill=CARD, outline=MUTED, width=3)
    for k in range(9): d.rectangle((190 + k * 45, 1297, 222 + k * 45, 1312), fill=LINE)
    # arms
    xl, xr = cx + sx - w * 0.42, cx + sx + w * 0.42
    if ok:
        wave = math.sin(t * 14) * 30
        arm(d, xl, sy, xl - 90, sy - 200 + wave); arm(d, xr, sy, xr + 90, sy - 200 - wave)
    elif err:
        arm(d, xl, sy, xl - 40, top + h * 0.12); arm(d, xr, sy, xr + 40, top + h * 0.12)  # hands on head
    else:
        fast = 1.6 if t > 4.6 else 1.0
        ul = abs(math.sin(t * 22 * fast)) * 26; ur = abs(math.cos(t * 22 * fast)) * 26
        arm(d, xl, sy, 230, 1290 - ul); arm(d, xr, sy, 450, 1290 - ur)
    # confetti
    if ok:
        rnd = random.Random(3)
        for k in range(40):
            x0 = rnd.uniform(80, W - 80); sp = rnd.uniform(380, 700); c = [LIME, ORANGE, BLUE, TXT][k % 4]
            y = 560 + (t - 5.2) * sp - 200 * rnd.random(); x = x0 + 30 * math.sin(t * 5 + k)
            if 560 < y < 1500 and not (540 < x < 1020 and 680 < y < 1080): d.rectangle((x, y, x + 16, y + 26), fill=c)
    cap = "Ops..." if err else ("Fatto! Domani alle 13:10" if ok else "Scrivo il codice del reel...")
    caption(d, cap, ORANGE if err else (LIME if ok else SOFT))
    text_c(d, 1760, "@ia.inpratica", SEMI(40), MUTED)
    return im

# ---------------- 2. Pix DJ ----------------
BPM = 78

def record(d, cx, cy, r, ang, scratch=False):
    d.ellipse((cx - r - 16, cy - r * 0.42 - 16, cx + r + 16, cy + r * 0.42 + 16), fill=LINE)
    d.ellipse((cx - r, cy - r * 0.42, cx + r, cy + r * 0.42), fill=(20, 22, 28))
    for k in (0.75, 0.5):
        d.ellipse((cx - r * k, cy - r * k * 0.42, cx + r * k, cy + r * k * 0.42), outline=(40, 44, 54), width=3)
    d.ellipse((cx - r * 0.25, cy - r * 0.105, cx + r * 0.25, cy + r * 0.105), fill=ORANGE if scratch else LIME)
    x = cx + math.cos(ang) * r * 0.9; y = cy + math.sin(ang) * r * 0.9 * 0.42
    d.line((cx, cy, x, y), fill=TXT, width=5)

def s_dj(t):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    header(d, "Pix in consolle:", "prova la musica")
    beat = t * BPM / 60; bph = beat % 1
    pulse = max(0.0, 1 - bph * 3)
    drop = t >= 3.6
    # light beams
    if drop:
        for k in range(5):
            ang = -math.pi / 2 + math.sin(t * 1.5 + k * 1.3) * 0.7
            x0, y0 = 140 + k * 200, 560
            x1 = x0 + math.cos(ang + math.pi) * -0 + math.sin(t * 2 + k) * 260
            c = [LIME, BLUE, ORANGE][k % 3]
            cc = tuple(int(BG[i] + (c[i] - BG[i]) * 0.22) for i in range(3))
            d.polygon([(x0, y0), (x1 - 90, 1250), (x1 + 90, 1250)], fill=cc)
        for k in range(5):
            d.ellipse((140 + k * 200 - 22, 538, 140 + k * 200 + 22, 582), fill=[LIME, BLUE, ORANGE][k % 3])
    # notes floating
    for k in range(6):
        ph = (t * 0.5 + k / 6) % 1
        x = (150 if k % 2 else 930) + 40 * math.sin(t * 2 + k); y = 1180 - ph * 520
        a = math.sin(ph * math.pi)
        c = tuple(int(BG[i] + (LIME[i] - BG[i]) * a) for i in range(3)); s = 26
        d.ellipse((x - s, y - s * 0.75, x + s, y + s * 0.75), fill=c); d.rectangle((x + s - 7, y - s * 3, x + s, y), fill=c)
    # Pix nodding behind deck
    cx, feet, ph = W / 2, 1290, 440
    nod = pulse * 18
    lift = (abs(math.sin((t - 3.6) * math.pi * BPM / 60)) * 40) if drop else 0
    expr = "felice" if drop else ("chiusi" if (beat % 4) < 2 else "neutro")
    P.pix(im, cx, feet + nod * 0.3, ph, expr, 0.04 * pulse, lift)
    w, h, top = body_geom(cx, feet + nod * 0.3, ph, lift)
    # headphones
    hy = top + h * 0.16
    d.arc((cx - w * 0.52, top - h * 0.12, cx + w * 0.52, top + h * 0.62), 195, 345, fill=LINE, width=22)
    for sgn in (-1, 1):
        ex = cx + sgn * w * 0.5
        d.rounded_rectangle((ex - 30, hy + 40, ex + 30, hy + 150), radius=24, fill=ORANGE)
    # deck
    d.rounded_rectangle((90, 1240, W - 90, 1420), radius=24, fill=CARD, outline=LINE, width=4)
    spin = t * 4
    scratching = (1.2 < t < 3.4) and int(t * 6) % 2 == 0
    record(d, 300, 1300, 150, spin if not (1.2 < t < 3.4) else math.sin(t * 18) * 0.9, scratching)
    record(d, 780, 1300, 150, spin * 1.1)
    for k in range(4):
        v = 0.5 + 0.5 * math.sin(t * 3 + k)
        d.rounded_rectangle((500 + k * 22, 1270, 512 + k * 22, 1390), radius=6, fill=LINE)
        d.rounded_rectangle((494 + k * 22, 1370 - v * 100, 518 + k * 22, 1386 - v * 100), radius=6, fill=LIME)
    # arms
    sy = top + h * 0.56
    xl, xr = cx - w * 0.42, cx + w * 0.42
    if 1.2 < t < 3.4:
        sc = math.sin(t * 18) * 40
        arm(d, xl, sy, 300 + sc, 1275)               # scratching
        arm(d, xr, sy, 640, 1300 - pulse * 30)       # mixer
    elif drop:
        wave = math.sin(t * 10) * 40
        arm(d, xl, sy, xl - 120, sy - 220 + wave)    # hands up
        arm(d, xr, sy, xr + 120, sy - 220 - wave)
    else:
        arm(d, xl, sy, 330, 1285); arm(d, xr, sy, 760, 1285 - pulse * 20)
    cap = "Alzate il volume!" if drop else ("Un po' di scratch..." if t > 1.2 else "Lofi fatta in casa")
    caption(d, cap, LIME if drop else SOFT)
    text_c(d, 1760, "@ia.inpratica", SEMI(40), MUTED)
    return im
