import sys, json, math
sys.path.insert(0, "/home/claude/gen")
import fit
from fit import limb, POSES as _P, BG, INK, CORAL, TEAL, SOFT, CARD, HEAD, TAIL, H, label
OUT = "/home/claude/fit/project"
POSES = dict(_P); FLEX = {"flex": (0, 0, (-95, 175), (95, -175), (-10, 0), (10, 0))}; ALLP = {**POSES, **FLEX}
TENSION = [0.0]
GREEN, DGREEN, LEEKW, ORANGE = "#5DBB46", "#2F8A3A", "#F3F0DC", "#FF8A1F"

def eyes(cx, cy, s=1):
    return (f'<circle cx="{cx-11*s}" cy="{cy}" r="{5*s}" fill="{INK}"/><circle cx="{cx+11*s}" cy="{cy}" r="{5*s}" fill="{INK}"/>'
            f'<circle cx="{cx-9*s}" cy="{cy-2*s}" r="{1.6*s}" fill="#FFFFFF"/><circle cx="{cx+13*s}" cy="{cy-2*s}" r="{1.6*s}" fill="#FFFFFF"/>'
            f'<path d="M{cx-9*s} {cy+12*s} Q{cx} {cy+20*s} {cx+9*s} {cy+12*s}" fill="none" stroke="{INK}" stroke-width="{3.5*s}" stroke-linecap="round"/>'
            f'<ellipse cx="{cx-20*s}" cy="{cy+10*s}" rx="{6*s}" ry="{3.5*s}" fill="#FF7A8A" opacity="0.55"/><ellipse cx="{cx+20*s}" cy="{cy+10*s}" rx="{6*s}" ry="{3.5*s}" fill="#FF7A8A" opacity="0.55"/>')

ARM, ARM_D, ARM_L, VEIN = "#F27A12", "#B5500A", "#FFB15C", "#9C3D06"
CORAL_ = "#FF5A36"

def _pt(x, y, ang, d):
    r = math.radians(ang); return x + d * math.sin(r), y + d * math.cos(r)

def muscle_arm(x0, y0, a1, a2, ten, leg=False):
    """anatomical-ish cartoon arm: deltoid, biceps/triceps, forearm, fist, veins. angles: 0 = down."""
    L1, L2 = (50, 50) if leg else (56, 52)
    ex, ey = _pt(x0, y0, a1, L1)
    wx, wy = _pt(ex, ey, a2, L2)
    bend = abs(((a2 - a1) + 180) % 360 - 180) / 180.0          # 0 straight .. 1 folded
    k = min(1.0, 0.15 + 1.0 * bend + 0.45 * ten)                 # contraction
    sd = math.sin(math.radians(a2 - a1))                          # continuous: which side the forearm folds to
    sgn = 1 if sd >= 0 else -1
    sw = max(-1.0, min(1.0, sd * 2.2))                             # smooth signed weight, passes through 0 without jumps
    def side_pts(xa, ya, ang, length, widths, bulges):
        """returns left/right edge points along a segment; widths: list of half-widths; bulges: extra on (+) side"""
        r = math.radians(ang); dx, dy = math.sin(r), math.cos(r); nx, ny = dy, -dx
        L, R = [], []
        n = len(widths)
        for i, (hw, bu) in enumerate(zip(widths, bulges)):
            t = i / (n - 1); cx, cy = xa + dx * length * t, ya + dy * length * t
            hp = hw + max(0, bu); hm = hw + max(0, -bu)
            L.append((cx + nx * hp, cy + ny * hp)); R.append((cx - nx * hm, cy - ny * hm))
        return L, R
    # upper arm: biceps peak on fold side, triceps on the other
    bi = 9 + 13 * k; tri = 4 + 4 * k
    ub = [0, sw * bi * .55, sw * bi, sw * bi * .7, 0]
    ut = [0, -sw * tri, -sw * tri * .8, -sw * tri * .3, 0]
    uw = [15, 14, 13, 11.5, 10]
    UL, UR = side_pts(x0, y0, a1, L1, uw, [b + t for b, t in zip(ub, ut)])
    # forearm: wide near elbow (brachioradialis), tapering to the wrist
    fw = [10, 12 + 3 * k, 11, 8.5, 7.5]
    FL, FR = side_pts(ex, ey, a2, L2, fw, [0, sw * (2 + 3 * k), sw * 1.5, 0, 0])
    def smooth(pts):
        d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
        for i in range(1, len(pts) - 1):
            mx, my = (pts[i][0] + pts[i+1][0]) / 2, (pts[i][1] + pts[i+1][1]) / 2
            d += f" Q{pts[i][0]:.1f} {pts[i][1]:.1f} {mx:.1f} {my:.1f}"
        d += f" L{pts[-1][0]:.1f} {pts[-1][1]:.1f}"
        return d
    def shape(L, R):
        return smooth(L) + " L" + smooth(R[::-1])[1:] + " Z"
    out = []
    # forearm first (behind), then upper arm
    out.append(f'<path d="{shape(FL, FR)}" fill="{ARM}" stroke="{ARM_D}" stroke-width="3" stroke-linejoin="round"/>')
    out.append(f'<path d="{shape(UL, UR)}" fill="{ARM}" stroke="{ARM_D}" stroke-width="3" stroke-linejoin="round"/>')
    # deltoid: teardrop-shaped shoulder muscle wrapping the top of the upper arm (no round ball)
    if not leg:
        g = 1 + 0.12 * k
        out.append(f'<g transform="translate({x0:.1f} {y0:.1f}) rotate({-a1:.1f}) scale({g:.3f})">'
                   f'<path d="M-17 -4 C-19 -17 -6 -22 3 -21 C13 -20 20 -12 18 2 C17 13 10 27 1 34 C-7 27 -15 16 -17 -4 Z" fill="{ARM}" stroke="{ARM_D}" stroke-width="3" stroke-linejoin="round"/>'
                   f'<path d="M-9 20 Q1 27 10 18" fill="none" stroke="{ARM_D}" stroke-width="2" stroke-linecap="round" opacity="0.6"/>'
                   f'<path d="M-11 -8 Q-4 -16 6 -15" fill="none" stroke="{ARM_L}" stroke-width="3" stroke-linecap="round" opacity="0.85"/>'
                   '</g>')
    # muscle separation line on the biceps + highlight
    bL = UL if sgn > 0 else UR
    mid = [(UL[i][0] * .5 + UR[i][0] * .5, UL[i][1] * .5 + UR[i][1] * .5) for i in range(5)]
    sep = [((mid[i][0] * .55 + bL[i][0] * .45), (mid[i][1] * .55 + bL[i][1] * .45)) for i in (1, 2, 3)]
    out.append(f'<path d="M{sep[0][0]:.1f} {sep[0][1]:.1f} Q{sep[1][0]:.1f} {sep[1][1]:.1f} {sep[2][0]:.1f} {sep[2][1]:.1f}" fill="none" stroke="{ARM_D}" stroke-width="{1.5+1.5*k:.1f}" stroke-linecap="round" opacity="{(0.4+0.5*k)*abs(sw):.2f}"/>')
    hl = [((bL[i][0] * .75 + mid[i][0] * .25), (bL[i][1] * .75 + mid[i][1] * .25)) for i in (1, 2, 3)]
    out.append(f'<path d="M{hl[0][0]:.1f} {hl[0][1]:.1f} Q{hl[1][0]:.1f} {hl[1][1]:.1f} {hl[2][0]:.1f} {hl[2][1]:.1f}" fill="none" stroke="{ARM_L}" stroke-width="3" stroke-linecap="round" opacity="{0.8*abs(sw):.2f}"/>')
    # veins: forearm (branching) + one over the biceps, more visible with contraction
    va = 0.25 + 0.75 * min(1, k)
    fm = [((FL[i][0] + FR[i][0]) / 2, (FL[i][1] + FR[i][1]) / 2) for i in range(5)]
    r2 = math.radians(a2); nx, ny = math.cos(r2), -math.sin(r2)
    v = [(fm[i][0] + nx * (2.5 if i % 2 else -2.5), fm[i][1] + ny * (2.5 if i % 2 else -2.5)) for i in range(1, 5)]
    out.append(f'<path d="M{v[0][0]:.1f} {v[0][1]:.1f} Q{v[1][0]:.1f} {v[1][1]:.1f} {v[2][0]:.1f} {v[2][1]:.1f} T{v[3][0]:.1f} {v[3][1]:.1f}" fill="none" stroke="{VEIN}" stroke-width="2.2" stroke-linecap="round" opacity="{va:.2f}"/>')
    out.append(f'<path d="M{v[1][0]:.1f} {v[1][1]:.1f} l{nx*5 + math.sin(r2)*7:.1f} {ny*5 + math.cos(r2)*7:.1f}" fill="none" stroke="{VEIN}" stroke-width="1.8" stroke-linecap="round" opacity="{va:.2f}"/>')
    bv = [((mid[i][0] * .3 + bL[i][0] * .7), (mid[i][1] * .3 + bL[i][1] * .7)) for i in (2, 3, 4)]
    out.append(f'<path d="M{bv[0][0]:.1f} {bv[0][1]:.1f} Q{bv[1][0] + nx*2:.1f} {bv[1][1] + ny*2:.1f} {bv[2][0]:.1f} {bv[2][1]:.1f}" fill="none" stroke="{VEIN}" stroke-width="1.8" stroke-linecap="round" opacity="{va*0.85*abs(sw):.2f}"/>')
    if leg:  # sneaker instead of fist
        out.append(f'<path d="M{wx-14:.1f} {wy-4:.1f} h22 q10 0 10 9 v3 h-34 Z" fill="#FFFFFF" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
        out.append(f'<path d="M{wx-14:.1f} {wy+5:.1f} h32" stroke="{CORAL_}" stroke-width="3"/>')
        return "".join(out)
    # fist
    out.append(f'<circle cx="{wx:.1f}" cy="{wy:.1f}" r="11" fill="{ARM}" stroke="{ARM_D}" stroke-width="3"/>')
    fx, fy = _pt(wx, wy, a2, -3)
    out.append(f'<path d="M{wx-5:.1f} {wy-2:.1f} h10" stroke="{ARM_D}" stroke-width="2" stroke-linecap="round" opacity="0.7"/>')
    return "".join(out)

def veggie(kind):
    def f(pose):
        dy, ta, aL, aR, lL, lR = ALLP[pose]
        hx, hy = 150, 225 + dy          # hip
        if kind == "big":
            parts = [muscle_arm(hx - 14, hy - 6, lL[0], lL[1], 0.2, leg=True), muscle_arm(hx + 14, hy - 6, lR[0], lR[1], 0.2, leg=True)]
        else:
            parts = [limb(hx - 10, hy, lL[0], 54, lL[1], 52, INK, 11), limb(hx + 10, hy, lR[0], 54, lR[1], 52, INK, 11)]
        g = []  # body drawn upright from hip (0,0) upward, then rotated
        if kind == "big":
            g += [f'<path d="M-8 30 C-28 -10 -44 -80 -50 -140 C-54 -185 -30 -205 0 -205 C30 -205 54 -185 50 -140 C44 -80 28 -10 8 30 Z" fill="{ORANGE}"/>',
                  f'<path d="M-24 -112 q12 {10+6*TENSION[0]:.1f} 24 0 q12 {10+6*TENSION[0]:.1f} 24 0" fill="none" stroke="#C85A08" stroke-width="{5+3*TENSION[0]:.1f}" stroke-linecap="round"/>',
                  f'<g stroke="#C85A08" stroke-width="{5+3.5*TENSION[0]:.1f}" stroke-linecap="round"><path d="M-15 -80 h11 M4 -80 h11 M-13 -60 h11 M2 -60 h11 M-9 -40 h9 M2 -40 h9"/></g>',
                  (f'<path d="M-40 -150 l-10 -8 M40 -150 l10 -8 M-44 -135 l-12 -2 M44 -135 l12 -2" stroke="#FFD84A" stroke-width="5" stroke-linecap="round" opacity="{max(0,TENSION[0]-0.6)*2.5:.2f}"/>' ),
                  f'<path d="M0 -203 C-20 -240 -40 -250 -46 -262 M0 -203 C0 -240 4 -258 0 -275 M0 -203 C18 -236 38 -246 48 -258" fill="none" stroke="{GREEN}" stroke-width="13" stroke-linecap="round"/>',
                  f'<rect x="-52" y="-188" width="104" height="16" rx="8" fill="{TEAL}"/>',
                  eyes(0, -150, 1.1),
                  f'<path d="M-24 -166 l14 5 M24 -166 l-14 5" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>']
            sh = -120
        elif kind == "carota":
            g += [f'<path d="M-6 30 C-30 -20 -42 -110 -36 -170 C-30 -205 30 -205 36 -170 C42 -110 30 -20 6 30 Z" fill="{ORANGE}"/>',
                  '<path d="M-30 -120 h14 M18 -80 h14 M-28 -50 h12" stroke="#D9650A" stroke-width="5" stroke-linecap="round"/>',
                  f'<path d="M0 -195 C-20 -240 -40 -250 -46 -262 M0 -195 C0 -240 4 -258 0 -275 M0 -195 C18 -236 38 -246 48 -258" fill="none" stroke="{GREEN}" stroke-width="12" stroke-linecap="round"/>',
                  eyes(0, -150, 1.1)]
            sh = -105
        elif kind == "porro":
            g += [f'<rect x="-26" y="-150" width="52" height="175" rx="26" fill="{LEEKW}" stroke="#E2DCC0" stroke-width="3"/>',
                  f'<path d="M-26 -120 L-26 -165 C-26 -200 -10 -215 -2 -225 L2 -150 Z" fill="{GREEN}"/>',
                  f'<path d="M26 -120 L26 -165 C26 -205 40 -240 52 -262 C34 -230 12 -200 4 -150 Z" fill="{DGREEN}"/>',
                  f'<path d="M-24 -150 C-30 -200 -46 -235 -58 -255 C-40 -230 -20 -195 -6 -150 Z" fill="{DGREEN}"/>',
                  f'<rect x="-26" y="-150" width="52" height="38" fill="{GREEN}" opacity="0.55"/>',
                  '<path d="M-16 25 l-6 14 M0 25 v16 M16 25 l6 14" stroke="#C9C2A0" stroke-width="4" stroke-linecap="round"/>',
                  eyes(0, -75, 1.1)]
            sh = -60
        else:  # asparago
            g += [f'<rect x="-20" y="-175" width="40" height="200" rx="20" fill="{GREEN}"/>',
                  f'<path d="M-22 -168 C-26 -215 -8 -245 0 -252 C8 -245 26 -215 22 -168 Z" fill="{DGREEN}"/>',
                  f'<path d="M-20 -195 l16 10 M20 -205 l-16 10 M-20 -222 l14 8" stroke="#1F6B2B" stroke-width="5" stroke-linecap="round"/>',
                  f'<path d="M-20 -90 l12 -8 M20 -40 l-12 -8 M-20 0 l12 -8" stroke="{DGREEN}" stroke-width="5" stroke-linecap="round"/>',
                  f'<rect x="-30" y="-145" width="60" height="16" rx="8" fill="{CORAL}"/>',
                  eyes(0, -110, 1.0)]
            sh = -70
        parts.append(f'<g transform="translate({hx} {hy}) rotate({ta})">{"".join(g)}</g>')
        r = math.radians(-ta)
        sx, sy = hx - sh * math.sin(r) * -1, hy + sh * math.cos(r)
        sx = hx + (-sh) * math.sin(math.radians(ta)); sy = hy + sh * math.cos(math.radians(ta))
        w = {"carota": 34, "big": 46}.get(kind, 24)
        if kind == "big":
            for side, a in ((-1, aL), (1, aR)):
                parts.append(muscle_arm(sx + side * w, sy, a[0], a[1], TENSION[0]))
        else:
            parts += [limb(sx - w, sy, aL[0], 40, aL[1], 38, INK, 10), limb(sx + w, sy, aR[0], 40, aR[1], 38, INK, 10)]
        return parts
    return f

def svg(fn, pose, w):
    return f'<svg viewBox="0 -20 300 380" width="{w}" height="{w*1.27:.0f}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><ellipse cx="150" cy="342" rx="80" ry="9" fill="#EADFD2"/>{"".join(fn(pose))}</svg>'

VARS = [("MascD", "La mascotte scelta", "Big Carrot", veggie("big"), "La carota palestrata del profilo: spalle larghe, bicipiti, addominali scolpiti, fascetta da allenamento e sguardo determinato. Tosta fuori, tenera dentro: allegra, colorata e fa pensare subito a salute e forma fisica."),
        ("MascE", "Proposta E", "Porro", veggie("porro"), "Un porro alto e slanciato, bianco e verde, con le foglie come ciuffo. Originale e simpatico, la forma lunga e dritta è perfetta per spiegare la postura («schiena dritta come un porro»)."),
        ("MascF", "Proposta F", "Aspa, l'asparago", veggie("asparago"), "Un asparago sottile con la fascetta corallo da sportivo. È il più snello ed energico, ricorda subito leggerezza e salute, e il corpo dritto mostra bene gli esercizi.")]
for fn, tag, name, f, desc in VARS:
    minis = "".join(f'<div style="display: flex; flex-direction: column; align-items: center; gap: 8px; padding: 18px 8px; background: {CARD}; border-radius: 28px; flex: 1">{svg(f, p, 200)}<span style="font-size: 26px; color: {SOFT}">{p}</span></div>' for p in POSES)
    body = f'''<div style="width: 1080px; height: 1350px; box-sizing: border-box; padding: 72px 88px; background: {BG}; color: {INK}; font-family: Inter, sans-serif; display: flex; flex-direction: column; gap: 26px">
  {label(tag.upper())}
  <h1 style="margin: 0; {H}; font-size: 68px; line-height: 1; letter-spacing: -2px">{name}</h1>
  <div style="display: flex; justify-content: center">{svg(f, "flex" if fn == "MascD" else "in piedi", 300)}</div>
  <p style="margin: 0; font-size: 30px; line-height: 1.4; color: {SOFT}">{desc}</p>
  <div style="display: flex; gap: 18px">{minis}</div>
</div>
'''
    open(f"{OUT}/{fn}.dc.html", "w").write(HEAD.format(title=f"Mascotte {tag}") + body + TAIL)

c = json.load(open(f"{OUT}/canvas.json"))
for i, (fn, tag, name, _, _) in enumerate(VARS):
    c["boards"][f"{fn}.dc.html"] = {"x": 1160 * (i + 1), "y": 1770, "w": 1080, "h": 1350, "title": (f"Mascotte · {tag} — {name}" if fn != "MascD" else "Mascotte scelta — Big Carrot")}
    if f"{fn}.dc.html" not in c["order"]: c["order"].append(f"{fn}.dc.html")
c["notes"]["t1"] = {"x": 1160, "y": 1470, "text": "Nuove mascotte: ortaggi snelli", "kind": "title1", "maxW": 3400}
json.dump(c, open(f"{OUT}/canvas.json", "w"), ensure_ascii=False)
print("ok")
