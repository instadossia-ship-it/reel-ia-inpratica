"""Il viso di Pix: ogni espressione e' un insieme di misure (palpebre, sopracciglia, bocca, guance) che sfumano una nell'altra.
Le sopracciglia partono per prime, poi gli occhi, poi la bocca; dopo il picco l'espressione si rilassa un poco; battiti di ciglia veloci a chiudere e lenti ad aprire; piccoli scatti dello sguardo.
viso(tappe, t) -> (stato, 1.) da passare a pix(espr=..., ap=...). Per parlare: stato["parla"] = bocca_testo(secondi dall'inizio, battuta)."""
import math, random
import numpy as np
EY, MO, SC = "#EAF9FF", "#D4FF3A", "#0A0D14"; X, Z = .34, 2.03
# occhio: rx, rz, dz, U palpebra alta (0-1), Us pendenza (+ = esterno basso), L palpebra bassa, Lb quanto e' curva, C chiuso (0-1), Cc curva da chiuso (+ = arco in su)
O = lambda rx=.115, rz=.19, dz=0., U=0., Us=0., L=0., Lb=0., C=0., Cc=0.: [rx, rz, dz, U, Us, L, Lb, C, Cc]
# sopracciglio: altezza, inclinazione (+ = interno su), arco, spessore.  bocca: larghezza, sorriso, apertura, dx, dz, storta, onda
S_ = lambda h=.30, a=0., c=.03, w=0.: [h, a, c, w]; M_ = lambda w=.13, c=.03, o=0., dx=0., dz=0., st=0., on=0.: [w, c, o, dx, dz, st, on]
def E(sx, dx=None, bs=None, bd=None, m=None, g=0., tr=0., lu=0.): return np.array(sx + (dx or sx) + (bs or S_()) + (bd or bs or S_()) + (m or M_()) + [g, tr, lu], float)
AL = O(.155, .18, -.02, 0, 0, .36, .84)       # occhi che sorridono
VISI = dict(
 neutro=E(O(), m=M_(.13, .035)), felice=E(AL, bs=S_(.33, .0, .05, .035), m=M_(.21, .10, .02), g=.25), ride=E(O(.16, .175, -.01, 0, 0, .42, .86), bs=S_(.37, 0, .06, .04), m=M_(.24, .055, .25), g=.6),
 sorpreso=E(O(.15, .20, .02), bs=S_(.37, .02, .06, .05), m=M_(.085, 0, .19), lu=.8), stupito=E(O(.178, .222, .03), bs=S_(.385, .03, .05, .055), m=M_(.125, 0, .27, 0, -.03), lu=1.),
 curioso=E(O(.118, .165, 0, .12), O(.13, .205, .01), S_(.24, -.02, .02, .045), S_(.38, .02, .07, .058), M_(.11, .035, 0, .04, 0, .03)),
 dubbio=E(O(.125, .165, -.01, .42, 0, .10), O(.122, .19, 0, .06), S_(.19, -.05, .0, .055), S_(.38, .05, .05, .058), M_(.13, -.015, 0, .03, 0, .05)),
 occhiolino=E(O(.125, .20, .01), O(.155, .18, -.02, 0, 0, .3, .5, 1, .10), S_(.36, 0, .06, .04), S_(.27, 0, .05, .04), M_(.18, .085, .03, .03, 0, .05), g=.3),
 furbo=E(O(.15, .175, -.02, .34, -.30, .12, .2), bs=S_(.235, -.09, .01, .06), m=M_(.16, .045, 0, .04, 0, .07)),
 paura=E(O(.138, .185, .02), bs=S_(.36, .10, .0, .052), m=M_(.17, -.02, .07, 0, 0, 0, .022), tr=1., lu=.6), orgoglio=E(O(.15, .17, .01, C=1, Cc=-.085), bs=S_(.35, .02, .05, .045), m=M_(.21, .09, .0, .01), g=.4),
 imbarazzo=E(O(.108, .15, -.01, .10, .12), bs=S_(.30, .085, .0, .05), m=M_(.14, .012, 0, .02, 0, .02, .010), g=1.), concentrato=E(O(.12, .17, -.03, .36, -.12, .16), bs=S_(.20, -.07, .0, .062), m=M_(.09, -.005, 0, .02)),
 strizza=E(O(.15, .15, -.01, C=1, Cc=.05), bs=S_(.20, -.09, .0, .062), m=M_(.16, -.01, .05, 0, 0, 0, .02), tr=.4), triste=E(O(.112, .165, -.03, .20, .26), bs=S_(.27, .10, .0, .055), m=M_(.14, -.065)),
 chiusi=E(O(.14, .16, -.02, C=1, Cc=-.05), m=M_(.11, .03)), commosso=E(O(.138, .205, .0, 0, 0, .20, .15), bs=S_(.35, .095, .02, .05), m=M_(.13, .045, .0, 0, 0, 0, .006), g=.6, lu=1.),
 sollievo=E(O(.15, .16, -.02, C=1, Cc=-.04), bs=S_(.33, .06, .03, .045), m=M_(.17, .07, .05), g=.3), deciso=E(O(.128, .18, -.01, .20, -.14, .08), bs=S_(.225, -.055, .01, .058), m=M_(.16, .04)),
 attento=E(O(.128, .20, .01), bs=S_(.34, .02, .05, .045), m=M_(.11, .025)))
_nN = 36
def _dolce(x): x = min(1., max(0., x)); return x * x * (3 - 2 * x)
def _molla(x, s=1.1): x = min(1., max(0., x)); return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2
def rumore(t, seme, f=1.): return .5 * math.sin(t * 1.7 * f + seme * 2.1) + .3 * math.sin(t * 2.9 * f + seme * 4.7) + .2 * math.sin(t * 4.3 * f + seme)
IDX_S, IDX_B = slice(18, 26), slice(26, 33)
def viso(tappe, t, seme=1):
    tappe = sorted(tappe, key=lambda q: q[0]); i = max([k for k, q in enumerate(tappe) if q[0] <= t] or [0]); nome = tappe[i][1]
    if any(n not in VISI for _, n in tappe): return _vecchio(tappe, t, seme)
    a, v = tappe[i][0], VISI[nome].copy()
    if i and t < a + .5:
        p = VISI[tappe[i - 1][1]]; u = t - a; qo = _dolce((u - .02) / .20); w = p + (v - p) * qo
        w[IDX_S] = p[IDX_S] + (v[IDX_S] - p[IDX_S]) * _molla(u / .24, 1.3); w[IDX_B] = p[IDX_B] + (v[IDX_B] - p[IDX_B]) * _molla((u - .05) / .28, .9); v = w
    ril = .13 * _dolce((t - a - .5) / 1.3)       # dopo il picco si rilassa
    if nome not in ("chiusi", "orgoglio", "strizza", "occhiolino", "sollievo", "ride"): v = v + (VISI["neutro"] - v) * ril * np.r_[np.full(18, .5), np.full(8, 1.), np.full(7, .8), 0, 0, 0]
    v[18] += .010 * rumore(t, 1); v[22] += .010 * rumore(t, 2); v[31] += .006 * rumore(t, 3)
    r = random.Random(seme); b, ap = .9 + r.random(), 1.       # battiti: 0,06 s a chiudere, 0,13 s ad aprire; ogni tanto doppi
    tempi = []
    while b < t + 1: tempi.append(b); tempi += [b + .27] * (r.random() < .16); b += r.uniform(1.8, 4.6)
    tempi += [q[0] - .03 for k, q in enumerate(tappe) if k and (k * 7 + seme) % 5 < 2]
    for b in tempi:
        u = t - b
        if -.06 < u < .15: ap = min(ap, -u / .06 if u < 0 else u / .15)
    r = random.Random(seme + 50); s, m = 0., (0., 0.)          # scatti minuscoli dello sguardo
    while s < t: m0 = m; m = (r.uniform(-.018, .018), r.uniform(-.010, .010)); s0 = s; s += r.uniform(.7, 2.1)
    q = _dolce((t - s0) / .05) if t > 0 else 1; m0 = m0 if t > 0 else m
    return dict(v=v, batti=max(0., ap), scatto=(m0[0] + (m[0] - m0[0]) * q, m0[1] + (m[1] - m0[1]) * q), parla=None), 1.
def _vecchio(espr, t, seme):
    from montaggio import viso_nome
    return viso_nome(espr, t, seme)
_VI = dict(a=(.95, .2), e=(.66, .35), i=(.40, .55), o=(.80, -.55), u=(.45, -.8), m=(0, 0), b=(0, 0), p=(0, 0), f=(.14, .1), v=(.14, .1), l=(.38, .2), r=(.34, .1), s=(.20, .4), z=(.20, .4), t=(.28, .2), d=(.30, .2), n=(.26, .1), c=(.34, 0), g=(.36, 0), q=(.35, -.4), h=(.3, 0))
_VI.update(à=_VI["a"], è=_VI["e"], é=_VI["e"], ì=_VI["i"], ò=_VI["o"], ù=_VI["u"])
def bocca_testo(u, testo, cps=15.5):
    """apertura e larghezza della bocca seguendo le lettere della battuta; u = secondi dall'inizio. None quando tace"""
    s = [c for c in testo.lower() if c not in "*'’"]; T = 0.; tem = []
    for c in s: d = (1 / cps) * (3.2 if c in ".!?…" else 2.2 if c in ",:" else .8 if c == " " else 1); tem.append((T + d / 2, _VI.get(c, (.02, 0)))); T += d
    if u < -.05 or u > T + .10 or not tem: return None
    w = np.array([math.exp(-((u - a) / .042) ** 2) for a, _ in tem]); w0 = w.sum() + 1e-3; o = sum(k * q[0] for k, (_, q) in zip(w, tem)) / w0; l = sum(k * q[1] for k, (_, q) in zip(w, tem)) / w0
    q = min(1, (u + .05) / .08, (T + .10 - u) / .12); return max(0., o * q), l * q
def durata_testo(testo, cps=15.5): return sum((1 / cps) * (3.2 if c in ".!?…" else 2.2 if c in ",:" else .8 if c == " " else 1) for c in testo.lower() if c not in "*'’")
def forme(st, t, lx, lz):
    """le forme da disegnare, nello stesso formato di faccia_forme"""
    if isinstance(st, str): st = dict(v=VISI[st], batti=1., scatto=(0, 0), parla=None)
    v = st["v"]; F = []; lx += st["scatto"][0]; lz += st["scatto"][1]; tr = v[34] * .010 * math.sin(t * 47); g = v[33]
    if g > .04: F += [("b", [(s * .66, 1.76)], .17, min(1., g)) for s in (-1, 1)]
    x = np.linspace(-1, 1, _nN); chiudi = 1 - st["batti"]
    for k, l in ((0, -1), (1, 1)):
        rx, rz, dz, U, Us, Lo, Lb, C, Cc = v[9 * k:9 * k + 9]; e = np.maximum(0, 1 - np.abs(x) ** 2.7) ** (1 / 2.7); pro = 1 - .22 * max(0, -l * lx / .12) * 1.; rx_ = rx * max(.8, pro); cz = Z + dz + lz
        su = np.minimum(cz + rz * e, cz + rz * (1 - 2 * U) - rz * Us * x * l * 1.2); giu = np.maximum(cz - rz * e, cz + rz * (-1 + 2 * Lo + Lb * (1 - x * x)))
        c = max(C, chiudi); ch = cz - rz * .16 * (1 - C) + (Cc if C > .3 else -.035) * (1 - x * x) * 1.6 - (Cc if C > .3 else 0) * .8; su, giu = su + (ch - su) * c, giu + (ch - giu) * c; sp = .034 + .010 * C; mid = (su + giu) / 2; su = np.maximum(su, mid + sp * (1 - .55 * np.abs(x) ** 6)); giu = np.minimum(giu, mid - sp * (1 - .55 * np.abs(x) ** 6))
        xs = l * X + lx + tr + rx_ * x * (1 + .10 * c); F.append(("f", list(zip(xs, su)) + list(zip(xs[::-1], giu[::-1])), 0, EY))
        if v[35] > .2 and c < .4:          # riflesso scuro dentro l'occhio spalancato o lucido
            r = .036 * v[35]; F.append(("f", [(l * X + lx + tr + .045 + r * math.cos(a), cz + rz * .42 + r * 1.25 * math.sin(a)) for a in np.linspace(0, 6.2832, 16)], 0, SC))
        h, a, cu, w = v[18 + 4 * k:22 + 4 * k]
        if w > .012: s = np.linspace(-1, 1, 14); F.append(("l", [(l * X + lx * .8 + tr + .155 * q, Z + lz * .8 + h - l * a * q * 1. + cu * (1 - q * q) - .018 * c * (1 - C)) for q in s], min(w, .062), EY))
    w, c, o, dx, dz, sto, on = v[26:33]; mx = lx * .45 + dx + tr; mz = 1.70 + dz
    if st.get("parla"):
        a, l = st["parla"]; o = o * .35 + .185 * a; w = max(.07, w * (1 - .25 * a) + (.045 * l if l > 0 else .075 * l)); c *= 1 - .45 * a
    x = np.linspace(-1, 1, 24); base = mz - c * (1 - x * x) * 1.25 + c * .55 + sto * x * .8 + on * np.sin(x * 6.5 + t * (24 if v[34] > .3 else 0))
    if o > .03:
        e = np.maximum(0, 1 - np.abs(x) ** 2.3) ** (1 / 2.0); to = max(0., 1 - c / .10) * .38; P = list(zip(mx + w * x, base + o * to * e)) + list(zip(mx + w * x[::-1], (base - o * (1 - to) * e)[::-1])); F.append(("f", P, 0, MO)); F.append(("l", P + P[:1], .045 * min(1, (.09 - min(.09, o)) / .06) + .018, MO))
    else: F.append(("l", list(zip(mx + w * x, base)), .066, MO))
    return F
