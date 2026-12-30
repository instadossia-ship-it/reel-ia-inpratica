"""Pezzi 3D per la Befana (serve bpy). uso: LIB3D=/percorso python3 befana3d.py mano POSA [fasi] | calza | caramella | carbone | bastoncino | festone | befana [passo] | volo [da a]
Poi convertire in .webp in libreria/befana. Mani: mani3d.py (modello MIT, Copyright (c) 2019 Amazon)."""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mani3d as MN
from mani3d import *
D = OUT + "/befana"; os.makedirs(D, exist_ok=True)
N2 = lambda m: m.node_tree.nodes; ACC = np.array
def lana(nome, h, sc=15, f=.5, h2=None):
    """maglia ai ferri: costine e punti in rilievo, un poco di pelo"""
    m = mat(nome, srgb(h), rough=.95); nt = m.node_tree; b = nt.nodes["Principled BSDF"]; b.inputs["Sheen Weight"].default_value = .35; at = nt.nodes.new("ShaderNodeAttribute"); at.attribute_name = "riposo"; ad = nt.nodes.new("ShaderNodeMath"); bu = nt.nodes.new("ShaderNodeBump"); bu.inputs["Strength"].default_value = f; bu.inputs["Distance"].default_value = .03
    for i, (ax, s) in enumerate((("X", sc), ("Y" if nome != "mano" else "Z", sc * .8))): w = nt.nodes.new("ShaderNodeTexWave"); w.bands_direction = ax; w.inputs["Scale"].default_value = s / 3; w.inputs["Distortion"].default_value = 1.2; w.inputs["Detail Scale"].default_value = 2; nt.links.new(at.outputs["Vector"], w.inputs["Vector"]); nt.links.new(w.outputs["Fac"], ad.inputs[i])
    nt.links.new(ad.outputs[0], bu.inputs["Height"]); nt.links.new(bu.outputs[0], b.inputs["Normal"]); no = nt.nodes.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value = 4; nt.links.new(at.outputs["Vector"], no.inputs["Vector"]); mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; c = srgb(h); mx.inputs[6].default_value = (*[v * .72 for v in c], 1); mx.inputs[7].default_value = (*[min(1, v * 1.2) for v in c], 1); nt.links.new(no.outputs[0], mx.inputs[0]); nt.links.new(mx.outputs[2], b.inputs["Base Color"]); return m
MN.pelle = lambda: lana("mano", "#8E2A40", 40, .55)
_g = MN.griglia
def _griglia(nome, P, uv, mats, idx, chiusa=True):
    if nome != "manica": return _g(nome, P, uv, mats, idx, chiusa)
    o = _g(nome, P, uv, [lana("polsino", "#D49A3A", 14, .7), lana("scialle", "#5B3A66", 9, .4), lana("toppa", "#3F7D6B", 22, .5), mat("filo", srgb("#F0D9A0"), rough=.8)], lambda i: 0 if i < 34 else 1); n, k = P.shape[:2]
    for f, q in enumerate(o.data.polygons):       # una toppa cucita sulla manica
        i, j = f // k, f % k; di, dj = (i - 96) / 26, ((j - 105 + k / 2) % k - k / 2) / 15; r = max(abs(di), abs(dj))
        if r < 1: q.material_index = 3 if .80 < r < .88 and (i // 3 + j // 2) % 2 else 2
    return o
MN.griglia = _griglia
def liscio(o, m, bv=0):
    o.data.materials.append(m)
    if bv: b = o.modifiers.new("b", 'BEVEL'); b.width = bv; b.segments = 3
    bpy.ops.object.shade_auto_smooth(); return o
def palla(l, s, m): bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=l, segments=48, ring_count=24); o = bpy.context.object; o.scale = s; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def cono(a, b, r1, r2, m, bv=0, v=64): a, b = V(a), V(b); d = b - a; bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r1, radius2=r2, depth=d.length, location=(a + b) / 2, rotation=d.to_track_quat('Z', 'Y').to_euler()); return liscio(bpy.context.object, m, bv)
def anello(l, R, r, m, rot=(0, 0, 0)): bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, location=l, rotation=rot, major_segments=72, minor_segments=20); return liscio(bpy.context.object, m)
def legno(h="#8A5A34", n="legno"):
    m = mat(n, srgb(h), rough=.6, coat=.1); nt = m.node_tree; tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (6, 6, .6); no = nt.nodes.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value = 3; no.inputs["Detail"].default_value = 8; bu = nt.nodes.new("ShaderNodeBump"); bu.inputs["Strength"].default_value = .5; bu.inputs["Distance"].default_value = .03; cr = nt.nodes.new("ShaderNodeValToRGB"); c = srgb(h); cr.color_ramp.elements[0].position = .35; cr.color_ramp.elements[0].color = (*[v * .4 for v in c], 1); cr.color_ramp.elements[1].position = .7; cr.color_ramp.elements[1].color = (*[min(1, v * 1.3) for v in c], 1)
    nt.links.new(tc.outputs["Object"], mp.inputs[0]); nt.links.new(mp.outputs[0], no.inputs["Vector"]); nt.links.new(no.outputs[0], cr.inputs[0]); nt.links.new(cr.outputs[0], nt.nodes["Principled BSDF"].inputs["Base Color"]); nt.links.new(no.outputs[0], bu.inputs["Height"]); nt.links.new(bu.outputs[0], nt.nodes["Principled BSDF"].inputs["Normal"]); return m
def caramella(c, r, h, ang=0., seme=0):
    """caramella incartata: palla lucida e due ventagli di carta"""
    m = mat("car", srgb(h), rough=.18, coat=1.); d = V((math.cos(ang), 0, math.sin(ang))); palla(c, (r, r * .85, r), m); n = 48
    for l in (-1, 1):
        P = np.zeros((14, n, 3)); 
        for i in range(14):
            u = i / 13; R = r * (.20 + .75 * u); q = V(c) + d * l * r * (.85 + .85 * u); up = V((-d.z, 0, d.x))
            for j in range(n): a = 2 * math.pi * j / n; w = R * (1 + .16 * math.sin(9 * a + seme) * u); P[i, j] = q + up * (w * math.cos(a)) + V((0, 1, 0)) * (w * .45 * math.sin(a)) + d * l * r * .10 * math.sin(9 * a) * u
        _g("carta", P, P.copy(), [m], lambda i: 0)
def carbone(c, r, seme=1):
    """pezzo di carbone dolce: roccia nera sfaccettata con cristalli di zucchero"""
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5, radius=r, location=c); o = bpy.context.object; rn = random.Random(seme); T = [V((rn.gauss(0, 1), rn.gauss(0, 1), rn.gauss(0, 1))).normalized() for _ in range(22)]; L = [r * rn.uniform(.70, .95) for _ in T]
    for v in o.data.vertices:
        p = v.co.copy()
        for t, l in zip(T, L):
            e = p.dot(t) - l
            if e > 0: p -= t * e
        p *= 1 + .05 * noise.noise(p / r * 3.2 + V((seme, 0, 0))) + .025 * noise.noise(p / r * 11); v.co = p
    m = mat("carb", srgb("#1B1A20"), rough=.42, coat=.3); nt = m.node_tree; vo = nt.nodes.new("ShaderNodeTexVoronoi"); vo.inputs["Scale"].default_value = 10 / r; tc = nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(tc.outputs["Object"], vo.inputs["Vector"]); bu = nt.nodes.new("ShaderNodeBump"); bu.inputs["Strength"].default_value = .8; bu.inputs["Distance"].default_value = .06 * r; nt.links.new(vo.outputs["Distance"], bu.inputs["Height"]); nt.links.new(bu.outputs[0], nt.nodes["Principled BSDF"].inputs["Normal"]); cr = nt.nodes.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].position = .10; cr.color_ramp.elements[0].color = (.75, .78, .9, 1); cr.color_ramp.elements[1].position = .17; cr.color_ramp.elements[1].color = (*srgb("#211F27"), 1); nt.links.new(vo.outputs["Distance"], cr.inputs[0]); nt.links.new(cr.outputs[0], nt.nodes["Principled BSDF"].inputs["Base Color"]); o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def bastone(c, h=1.5, r=.075, incl=.12):
    """bastoncino di zucchero a strisce"""
    ro, bi = mat("ro", srgb("#E0233F"), rough=.2, coat=1), mat("bi", srgb("#FFF8F0"), rough=.2, coat=1); n, k = 260, 36; P = np.zeros((n, k, 3)); R = .24; Lr = h; T_ = Lr + math.pi * R * 1.05; cx = V(c)
    for i in range(n):
        s = T_ * i / (n - 1)
        if s < Lr: q = V((0, 0, s)); t = V((0, 0, 1))
        else: a = (s - Lr) / R; q = V((-R + R * math.cos(a), 0, Lr + R * math.sin(a))); t = V((-math.sin(a), 0, math.cos(a)))
        e = V((t.z, 0, -t.x)); rr = r * math.sqrt(max(0, 1 - max(0, (abs(2 * i / (n - 1) - 1) - .97) / .03) ** 2))
        for j in range(k): a = 2 * math.pi * j / k; w = q + e * rr * math.cos(a) + V((0, 1, 0)) * rr * math.sin(a); P[i, j] = cx + V((w.x + incl * w.z, w.y, w.z))
    o = _g("b", P, P.copy(), [bi, ro], lambda i: 0)
    for f, q in enumerate(o.data.polygons): i, j = f // k, f % k; q.material_index = int(((i / n * T_) * 5.2 + j / k) % 1 < .45)
def calza(c, sc=1., col=("#C8283C", "#F4E6D0", "#3F7D6B"), piena=True, carbon=True, seme=1, laccio=True):
    """calza della Befana: c = centro dell'orlo; piede verso sinistra; piena di dolci"""
    c = V(c); n, k = 220, 96; S = [(0, 0), (0, -.55), (.02, -1.1), (.02, -1.55), (-.22, -1.86), (-.62, -1.98), (-1.02, -1.96)]; S = np.array(S, float)
    for _ in range(4): S = np.vstack([S[0], *[v for i in range(len(S) - 1) for v in (S[i] * .75 + S[i + 1] * .25, S[i] * .25 + S[i + 1] * .75)], S[-1]])
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(S, axis=0), axis=1))]; P = np.zeros((n, k, 3)); U = P.copy(); q = lambda s: np.array([np.interp(s, L, S[:, 0]), np.interp(s, L, S[:, 1])]); T_ = L[-1]
    for i in range(n):
        s = T_ * i / (n - 1); p = q(s); t = q(min(T_, s + .02)) - q(max(0, s - .02)); t /= np.linalg.norm(t); e = np.array([-t[1], t[0]]); r = np.interp(s, [0, .5, 1.1, 1.5, 1.85, 2.3, 2.75, T_], [.44, .41, .35, .36, .40, .34, .31, .30]) * math.sqrt(max(0, 1 - max(0, (s - T_ + .30) / .30) ** 2))
        if s < .34: r *= 1.16 + .03 * math.sin(s * 40)
        for j in range(k):
            a = 2 * math.pi * j / k; w = V((math.cos(a), math.sin(a), s)); f = 1 + .05 * noise.noise(w * 1.4 + V((seme, 0, 0))) * (s > .34) + (.022 * math.cos(a * 26) if s < .34 else 0); x = p + e * r * f * math.cos(a); P[i, j] = (x[0], r * f * .80 * math.sin(a), x[1]); U[i, j] = (a * .42, s, 0)
    M_ = [lana("a", col[0], 26, .6), lana("b", col[1], 26, .6), lana("t", col[2], 26, .6)]; o = _g("calza", P * sc + np.array(c), U, M_, lambda i: 1 if i / n * T_ < .34 else 2 if i / n * T_ > T_ - .55 else int((i / n * T_ - .34) / .27) % 2)
    s_ = o.modifiers.new("s", 'SOLIDIFY'); s_.thickness = .03 * sc
    if laccio: anello(c + V((.34, 0, .16)) * sc, .15 * sc, .032 * sc, mat("la", srgb(col[2]), rough=.9), (math.pi / 2, 0, 0))
    if piena:
        C_ = ["#FFB23E", "#7A4DFF", "#2FB6A8", "#F2559A", "#FFE05A"]; rn = random.Random(seme)
        for i, (x, y, z, r) in enumerate(((-.24, -.12, .06, .17), (.12, -.18, .05, .16), (-.04, .10, .16, .18), (.26, .08, .10, .14))): caramella(c + V((x, y, z)) * sc, r * sc, C_[(i + seme) % 5], rn.uniform(-.6, .9), i)
        bastone(c + V((-.14, .16, -.5)) * sc, 1.05 * sc, .055 * sc, -.10)
        if carbon: carbone(c + V((.10, -.14, .24)) * sc, .17 * sc, 4)
def lanterna(c, sc=1.):
    """lanterna di ferro con vetri e fiamma; c = punto dell'anello in mano"""
    c = V(c); fe, vt, fi = mat("fe", srgb("#5A4632"), rough=.38, metal=.9), None, mat("fi", (1, .6, .2), emit=(1, .55, .16), estr=9); ce = mat("ce", srgb("#F3E3C0"), rough=.5, sss=.3); ve = bpy.data.materials.new("ve"); ve.use_nodes = True; nt = ve.node_tree; nt.nodes.clear(); o_, mx, tr, gl = [nt.nodes.new("ShaderNode" + x) for x in ("OutputMaterial", "MixShader", "BsdfTransparent", "BsdfGlossy")]; tr.inputs[0].default_value = (1, .90, .72, 1); gl.inputs["Roughness"].default_value = .06; mx.inputs[0].default_value = .10; nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(gl.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], o_.inputs[0])
    z = lambda u: c + V((0, 0, -u * sc)); anello(z(.22), .25 * sc, .030 * sc, fe, (math.pi / 2, 0, .3)); cono(z(.62), z(.44), .30 * sc, .07 * sc, fe, .01, 6); cono(z(.68), z(.62), .40 * sc, .34 * sc, fe, .012, 6); cono(z(1.50), z(1.42), .40 * sc, .36 * sc, fe, .012, 6); cono(z(1.58), z(1.50), .30 * sc, .40 * sc, fe, .012, 6)
    for i in range(6): a = math.pi / 3 * i + math.pi / 6 * 0; d = V((math.sin(a), math.cos(a), 0)) * .33 * sc; cono(z(1.44) + d, z(.66) + d, .022 * sc, .022 * sc, fe, 0, 16)
    cono(z(1.43), z(.67), .29 * sc, .29 * sc, ve, 0, 6); cono(z(1.42), z(1.14), .11 * sc, .11 * sc, ce, .02); palla(z(1.02), (.055 * sc, .055 * sc, .13 * sc), fi); bpy.ops.object.light_add(type='POINT', location=z(1.0)); l = bpy.context.object; l.data.energy = 26 * sc; l.data.color = (1, .55, .22); l.data.shadow_soft_size = .08
POSE.update(lanterna=POSE["sacco"], calza=POSE["sacco"], dolce=POSE["sacco"], scopa=dict(POSE["torcia"], m=(16, 0, 100)))
def mano_(k, fasi):
    tieni = k in ("lanterna", "calza", "scopa", "dolce")
    for fa in fasi:
        nome = f"{D}/{k}{fa}.png"
        if os.path.exists(nome): continue
        s = reset(); s.render.film_transparent = True; R = carica(); luci(); p = mistura(POSE[k], POSE[k], 1) if tieni else mistura(RIL if not POSE[k].get("av") else dict(RIL, m=POSE[k]["m"]), POSE[k], fa / FASI); O, F, M, T, FI = posa(R, p); O = O + [0, 0, -.62]; me = bpy.data.meshes.new("mano"); me.from_pydata([tuple(v) for v in O], [], F); a = me.attributes.new("riposo", 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set("vector", R[0].reshape(-1).astype(np.float32)); me.materials.append(MN.pelle()); [setattr(f, "use_smooth", True) for f in me.polygons]; link(bpy.data.objects.new("mano", me))
        G = (1.7, -4.7, -2.7) if p.get("av") else (1.12, -5.0, -2.95); braccio(M, G, (0, 0, -.62)); asse = M @ np.array([1., 0, 0]); J = R[4]; c = M @ ((J["index-finger-phalanx-proximal"][0] + J["pinky-finger-phalanx-proximal"][0]) / 2 + np.array([0, .30, .10])) + [0, 0, -.62]; h, w, sh, sx = {'scopa': (2300, 900, 0, 0), 'calza': (1700, 1250, 300, -175)}.get(k, (1700, 900, 300, 0))
        if k == "scopa":
            d = V(asse if asse[1] > 0 else -asse).normalized(); le = legno(); cc = V(c); prev = cc - d * 5.6; n = 34
            for i in range(n): u = (i + 1) / n; q = cc + d * (-5.6 + 15.6 * u) + V((.07 * math.sin(u * 9), 0, .07 * math.sin(u * 7 + 1))); cono(prev, q, .165 - .035 * u, .165 - .035 * u, le); palla(q, (.163 - .035 * u,) * 3, le); prev = q
            na = mat("na", srgb("#D4323F"), rough=.5, coat=.3); q = cc + d * 6.0; [anello(q + d * .1 * i, .155, .05, na, d.to_track_quat('Z', 'Y').to_euler()) for i in range(-1, 2)]; palla(q + V((-.2, -.05, .22)), (.24, .08, .15), na); palla(q + V((.2, -.05, .22)), (.24, .08, .15), na); palla(q + V((0, -.08, .20)), (.09, .09, .09), na); cono(q + V((.02, -.1, .15)), q + V((-.25, -.1, -.62)), .04, .10, na); cono(q + V((.02, -.1, .15)), q + V((.24, -.1, -.55)), .04, .10, na)
        elif k == "lanterna": lanterna(V(c) + V((0, 0, .16)), 1.15)
        elif k == "calza": calza(V(c) + V((-.36, -.05, -.42)), .95)
        elif k == "dolce": caramella(V(c) + V((-.12, -.12, .52)), .30, "#F2559A", .5, 1)
        cm = camera((0, -6.2, .9), (0, 0, -.35), lens=62 * 1100 / w); cm.data.sensor_fit = "HORIZONTAL"; cm.data.shift_y = -sh / w; cm.data.shift_x = sx / w; fast(16); s.view_settings.exposure = .1; render(nome, w, h, 16); print(k, fa, flush=True)
def sprite(nome, w, h, scala, n=48):
    s = bpy.context.scene; s.render.film_transparent = True; luci(); c = camera((0, -12, .4), (0, 0, 0)); c.data.type = 'ORTHO'; c.data.ortho_scale = scala; fast(n); render(f"{D}/{nome}.png", w, h, n)
def befana(root_loc=(0, 0, 0), sc=1., vis=True, t=0.):
    """la Befana a cavallo della scopa, vola verso sinistra (-x)"""
    pri = set(bpy.data.objects); go, sc_, fz, pe, gr, sca, le, sag, ju, to = lana("go", "#5B3A66", 9), lana("sc", "#8E2A40", 12), lana("fz", "#2F8F80", 12), mat("pe", srgb("#E8AE8C"), rough=.5, sss=.12), mat("gr", srgb("#D9D6DE"), rough=.8), mat("sca", srgb("#4A2F22"), rough=.5), legno(), lana("sag", "#C99A4B", 30, 1.), lana("ju", "#A9814F", 14), lana("to", "#D49A3A", 12)
    cono((-3.1, 0, .12), (2.0, 0, -.1), .085, .085, le); cono((1.7, 0, -.08), (3.6, 0, -.25), .14, .55, sag)
    for i in range(60): a = i * 2.4; r = .5 * math.sqrt(i / 60); cono((1.8, .1 * math.cos(a), -.08 + .1 * math.sin(a)), (3.7 + .25 * math.sin(i * 7), 1.1 * r * math.cos(a), -.25 + 1.2 * r * math.sin(a)), .035, .015, sag, 0, 8)
    [anello((1.85 + .12 * i, 0, -.09), .17 + .02 * i, .04, sc_, (0, math.pi / 2, 0)) for i in range(3)]
    b = palla((.35, 0, .95), (.78, .62, .95), go); b.rotation_euler = (0, -.28, 0); palla((.75, 0, .25), (1.0, .66, .55), go); palla((-.05, 0, 1.45), (.62, .60, .52), sc_)                 # gonna, busto, scialle
    cono((-.05, 0, 1.45), (.95, 0, 1.0), .55, .05, sc_); palla((-.32, 0, 2.18), (.50, .48, .52), pe); fz1 = palla((-.20, 0, 2.30), (.57, .55, .55), fz); palla((-.40, 0, 2.20), (.46, .50, .44), pe); cono((-.72, 0, 2.16), (-1.10, 0, 1.96), .13, .06, pe); palla((-1.10, 0, 1.96), (.075, .07, .075), pe); palla((-.62, 0, 1.80), (.18, .15, .13), pe)
    palla((-.16, 0, 1.72), (.20, .20, .15), fz); cono((-.2, 0, 1.74), (.22, 0, 1.40), .06, .17, fz); nero = mat("ne", srgb("#1A1220"), rough=.3)
    for y in (-1, 1): palla((-.79, y * .20, 2.28), (.05, .055, .07), nero); palla((-.60, y * .30, 2.50), (.17, .16, .13), gr); palla((-.46, y * .43, 2.36), (.12, .08, .20), gr); palla((-.13, y * .48, 1.47), (.25, .20, .25), go); palla((-.75, y * .42, .95), (.165, .165, .165), go); palla((-.1, y * .34, -.55), (.165, .165, .165), go); cono((-.15, y * .5, 1.45), (-.75, y * .42, .95), .20, .17, go); cono((-.75, y * .42, .95), (-1.35, y * .10, .28), .16, .13, go); palla((-1.38, y * .06, .16), (.17, .15, .16), sc_); cono((.45, y * .3, .15), (-.1, y * .34, -.55), .22, .16, go); cono((-.1, y * .34, -.55), (.25, y * .34, -1.15), .13, .11, to); palla((.10, y * .34, -1.26), (.30, .15, .13), sca)
    curve_obj("bocca", [(-.79 + .02 * abs(i - 4), -.16 + .04 * i, 1.93 + .012 * abs(i - 4) ** 1.2) for i in range(9)], .018, nero); palla((1.05, 0, 1.45), (.62, .60, .72), ju); palla((.72, 0, 2.08), (.22, .20, .18), ju); anello((.78, 0, 1.96), .20, .05, sca, (0, .4, 0)); caramella(V((.95, -.45, 2.05)), .13, "#F2559A", .4)
    R = link(bpy.data.objects.new("Bef", None))
    for o in set(bpy.data.objects) - pri - {R}:
        if o.parent is None: o.parent = R
        o.visible_camera = vis
    R.location = root_loc; R.scale = (sc,) * 3; return R
DUR_V, N_V = 3.4, 102
def volo_cam(u):
    """u 0-1: dall'alto sopra i tetti fino davanti alla finestra di Pix; posizione e punto guardato"""
    e = 1 - (1 - u) ** 2.1; e = e * (.985 + .015 * e); a, b, c, d = [np.array(p, float) for p in ((46, -300, 118), (62, -170, 84), (-26, -66, 10), (0, -14, .2))]; p = a * (1 - e) ** 3 + b * 3 * (1 - e) ** 2 * e + c * 3 * (1 - e) * e * e + d * e ** 3; g = np.array([-6, -60, 0]) * (1 - e) ** 1.6 + np.array([0, 0, .2]) * (1 - (1 - e) ** 1.6); return p, g
_AC = {}
def _agg(m, vs, fs): v, f = _AC.setdefault(m.name, ([], [])); n = len(v); v += vs; f += [tuple(i + n for i in q) for q in fs]
def scatola(name, loc, sc, m, bevel=0.):
    """accumula in una sola forma per materiale: con migliaia di pezzi resta veloce"""
    vs = [(loc[0] + x * sc[0], loc[1] + y * sc[1], loc[2] + z * sc[2]) for x in (-.5, .5) for y in (-.5, .5) for z in (-.5, .5)]; fs = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    if m.name != "neve" or sc[0] < 2.5 and False: _agg(m, vs, fs); return
    me = bpy.data.meshes.new("s"); me.from_pydata(vs, [], fs); me.materials.append(m); o = link(bpy.data.objects.new("s%d" % len(bpy.data.objects), me)); q = o.modifiers.new("b", 'BEVEL'); q.width = bevel; q.segments = 2
def abete(x, y, z, r, h, m): n = 14; _agg(m, [(x + r * math.cos(6.2832 * i / n), y + r * math.sin(6.2832 * i / n), z) for i in range(n)] + [(x, y, z + h)], [(i, (i + 1) % n, n) for i in range(n)])
_sm = {}
def paese():
    s = reset(); _AC.clear(); r = random.Random(12); neve = mat("neve", srgb("#DCE6FA"), rough=.8); MU = [mat("mu%d" % i, srgb(h), rough=.9) for i, h in enumerate(("#8C6E8E", "#A6806A", "#6E7FA6", "#9A6A72", "#B79A7A"))]; te, leg, per, com, om, tr, bu_ = mat("te", srgb("#7A3B3A"), rough=.8), mat("leg", srgb("#EFE9F2"), rough=.4, coat=.3), mat("per", srgb("#2F6A5E"), rough=.5), mat("com", srgb("#7D5148"), rough=.9), mat("om", srgb("#1B1626"), rough=.9), mat("tr", srgb("#3C2A20"), rough=.9), mat("vu", srgb("#151B33"), rough=.15, coat=1)
    LU = [mat("lu%d" % i, (1, .7, .3), emit=srgb(h), estr=e) for i, (h, e) in enumerate((("#FFC06A", 5), ("#FFD58A", 7), ("#FF9E5A", 4)))]; bpy.ops.mesh.primitive_plane_add(size=1400, location=(0, 200, -9.6)); g = bpy.context.object; g.data.materials.append(neve)
    def prisma(x, y, z, w, d, h, m):
        vs = [(a + x, b + y, c + z) for a, b, c in [(-w, -d, 0), (w, -d, 0), (w, d, 0), (-w, d, 0), (0, -d, h), (0, d, h)]]; fs = [(0, 1, 4), (2, 3, 5), (1, 2, 5, 4), (3, 0, 4, 5), (0, 3, 2, 1)]
        if m.name != "neve": _agg(m, vs, fs); return
        me = bpy.data.meshes.new("t"); me.from_pydata(vs, [], fs); me.materials.append(m); o = link(bpy.data.objects.new("t%d" % len(bpy.data.objects), me)); b = o.modifiers.new("b", 'BEVEL'); b.width = .5; b.segments = 3
    def casa(x, y, w, d, h, girata):
        scatola("c", (x, y, -9.6 + h / 2), (w, d, h), r.choice(MU), .15); a, b = (w, d); hh = w * .36; prisma(x, y, -9.6 + h - .1, w / 2 + 1.0, d / 2 + 1.0, hh, te); prisma(x, y, -9.6 + h + .75, w / 2 + .9, d / 2 + .9, hh, neve); cx, cy = x + w * .22, y + r.uniform(-.25, .25) * d; scatola("co", (cx, cy, -9.6 + h + hh * .75), (1.9, 1.9, 6), com, .1); scatola("cn", (cx, cy, -9.6 + h + hh * .75 + 3.2), (2.3, 2.3, .6), neve, .25)
        for fx in np.arange(-w / 2 + 2.6, w / 2 - 1.8, 4.4):
            for fz in np.arange(3.6, h - 2.2, 6.0): m = r.choice(LU) if r.random() < .30 else bu_; scatola("f", (x + fx, y - d / 2 - .02, -9.6 + fz), (2.0, .25, 3.0), m, .02); scatola("fc", (x + fx, y - d / 2 - .06, -9.6 + fz - 1.65), (2.7, .6, .28), neve, .08)
        for fy in np.arange(-d / 2 + 3, d / 2 - 2, 5.5):
            for l in (-1, 1): scatola("f", (x + l * (w / 2 + .02), y + fy, -9.6 + min(h - 3, 4.5)), (.25, 2.0, 3.0), r.choice(LU) if r.random() < .3 else bu_, .02)
    for iy in range(-13, 13):
        for ix in range(-8, 9):
            x, y = ix * 27 + r.uniform(-4, 4) + (iy % 2) * 9, iy * 26 + r.uniform(-4, 4)
            if abs(x) < 26 and -75 < y < 30: continue
            if r.random() < .12: [abete(x + dx, y + dy, -9.6, 3.2, 9 + dz, per) or abete(x + dx, y + dy, -9.6 + 5.4, 1.9, 4.2 + dz, neve) for dx, dy, dz in ((0, 0, 3), (5, 3, 1), (-4, 5, 2))]; continue
            casa(x, y, r.uniform(13, 18), r.uniform(13, 19), r.uniform(12, 19), 0)
    for i in range(16): palla((-420 + 56 * i + r.uniform(-20, 20), 420 + r.uniform(-30, 90), -30), (90, 80, r.uniform(55, 105)), mat('col%d' % i, srgb('#8D9CCB'), rough=.95))
    # casa di Pix: stessa finestra di finestra3d.py
    muro = mat("muro", srgb("#B9A7C6"), rough=.95); nm = muro.node_tree; nn = nm.nodes.new("ShaderNodeTexNoise"); nn.inputs["Scale"].default_value = 5; nn.inputs["Detail"].default_value = 8; tb = nm.nodes.new("ShaderNodeNewGeometry"); bm_ = nm.nodes.new("ShaderNodeBump"); bm_.inputs["Strength"].default_value = .5; bm_.inputs["Distance"].default_value = .06; nm.links.new(tb.outputs["Position"], nn.inputs["Vector"]); nm.links.new(nn.outputs[0], bm_.inputs["Height"]); nm.links.new(bm_.outputs[0], nm.nodes["Principled BSDF"].inputs["Normal"]); pie = mat("pie", srgb("#D8D0DE"), rough=.7); L_, A = 2.2, 3.6
    for x in (-1, 1): scatola("m", (x * (L_ + 3), .35, 0), (6, .7, 19.2), muro, .0001); scatola("st", (x * (L_ - .09), .30, -.1), (.18, .34, 2 * A - .2), leg, .02); scatola("la", (x * 8.0, 9, 0), (.4, 17, 19.2), muro, .0001); scatola("p", (x * (L_ + 1.22), -.10, .0), (2.0, .12, 2 * A), per, .04); [scatola("l", (x * (L_ + 1.22), -.20, -A + .5 + i * .41), (1.6, .10, .26), per, .03) for i in range(17)]
    for z in (-1, 1): scatola("m", (0, .35, z * (A + 3)), (2 * L_, .7, 6), muro, .0001)
    scatola("fo", (0, 12, 0), (16, .3, 19), om, .001); scatola("dav", (0, -.20, -A - .10), (2 * L_ + .7, 1.1, .28), pie, .05); scatola("nev", (0, -.30, -A + .10), (2 * L_ + .6, .8, .16), neve, .08); prisma(0, 8.6, 9.5, 9.6, 10, 6.5, te); prisma(0, 8.6, 10.2, 9.5, 9.9, 6.5, neve); scatola("co", (4.4, 7, 15.5), (2, 2, 6), com, .1); scatola("cn", (4.4, 7, 18.7), (2.4, 2.4, .6), neve, .25)
    for x, a in ((1, 24), (-1, 7)):
        R = link(bpy.data.objects.new("anta", None)); R.location = (x * (L_ - .20), .42, 0); la = L_ - .22; za, zb = -A + .14, A - .20; hz = zb - za; zm = (za + zb) / 2
        for lo, di in [((-x * u, 0, zm), (.20, .13, hz)) for u in (.10, la - .10)] + [((-x * la / 2, 0, z), (la, .13, .22)) for z in (za + .11, zb - .11)] + [((-x * la / 2, 0, z), (la - .3, .08, .075)) for z in (za + hz / 3, za + 2 * hz / 3)]: o = box("a", (0, 0, 0), di, leg, .02); o.location = lo; o.parent = R
        R.rotation_euler = (0, 0, -x * math.radians(a))
    for n, (v, f) in _AC.items():
        me = bpy.data.meshes.new("tutto"); me.from_pydata(v, [], f); me.materials.append(bpy.data.materials[n]); me.update(); link(bpy.data.objects.new("tutto_" + n, me))
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); V_, F_, n = [], [], 0
    for o in [o for o in bpy.data.objects if o.name[0] in "st" and o.name[1:].isdigit()]:
        e = o.evaluated_get(dg).data; V_ += [tuple(v.co) for v in e.vertices]; F_ += [tuple(i + n for i in p.vertices) for p in e.polygons]; n = len(V_); o.hide_render = True; o.hide_viewport = True
    me = bpy.data.meshes.new("neve_t"); me.from_pydata(V_, [], F_); me.materials.append(neve); link(bpy.data.objects.new("neve_tutta", me))
    w = bpy.data.worlds.new("w"); s.world = w; w.use_nodes = True; nt = w.node_tree; bg = nt.nodes["Background"]; tc = nt.nodes.new("ShaderNodeTexCoord"); se = nt.nodes.new("ShaderNodeSeparateXYZ"); cr = nt.nodes.new("ShaderNodeValToRGB"); nt.links.new(tc.outputs["Generated"], se.inputs[0]); nt.links.new(se.outputs[2], cr.inputs[0]); nt.links.new(cr.outputs[0], bg.inputs[0]); cr.color_ramp.elements[0].position = 0; cr.color_ramp.elements[0].color = (*srgb("#4A4C92"), 1); cr.color_ramp.elements[1].position = .45; cr.color_ramp.elements[1].color = (*srgb("#0E1238"), 1); bg.inputs[1].default_value = .55; vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 70; nt.links.new(tc.outputs['Generated'], vo.inputs['Vector']); c2 = nt.nodes.new('ShaderNodeValToRGB'); c2.color_ramp.elements[0].position = .05; c2.color_ramp.elements[0].color = (2.5, 2.4, 2.1, 1); c2.color_ramp.elements[1].position = .11; c2.color_ramp.elements[1].color = (0, 0, 0, 1); nt.links.new(vo.outputs['Distance'], c2.inputs[0]); ag = nt.nodes.new('ShaderNodeMix'); ag.data_type = 'RGBA'; ag.blend_type = 'ADD'; ag.inputs[0].default_value = 1; nt.links.new(cr.outputs[0], ag.inputs[6]); nt.links.new(c2.outputs[0], ag.inputs[7]); nt.links.new(ag.outputs[2], bg.inputs[0])
    bpy.ops.object.light_add(type='SUN', rotation=(math.radians(56), 0, math.radians(-26))); l = bpy.context.object; l.data.energy = 1.5; l.data.color = (.66, .78, 1); l.data.angle = .006; return s
if __name__ == "__main__":
    k = sys.argv[1]; A_ = sys.argv[2:]
    if k == "mano": mano_(A_[0], [int(x) for x in A_[1:]] or [6])
    elif k == "calza": reset(); calza((.25, 0, .85), 1.0); sprite("calza", 700, 1000, 3.6)
    elif k == "caramella": reset(); caramella((0, 0, 0), .5, "#F2559A", .35); sprite("caramella", 420, 420, 2.2)
    elif k == "carbone": reset(); carbone((0, 0, 0), .8, 4); sprite("carbone", 420, 420, 2.0)
    elif k == "bastoncino": reset(); bastone((.1, 0, -.9), 1.5, .11, .1); sprite("bastoncino", 420, 700, 2.8)
    elif k == "festone":        # filo con calze e lucine, 1080 px = 10.8 unita'
        reset(); fi = mat("filo", srgb("#3F7D6B"), rough=.8); f = lambda x: .9 - .55 * (1 - ((x % 5.6) / 2.8 - 1) ** 2); pts = [(x, 0, f(x + 5.6)) for x in np.linspace(-5.6, 5.6, 200)]; curve_obj("f", pts, .035, fi); CO = [("#C8283C", "#F4E6D0", "#3F7D6B"), ("#5B3A9E", "#F4E6D0", "#D49A3A"), ("#2F8F80", "#F4E6D0", "#C8283C"), ("#D49A3A", "#F4E6D0", "#5B3A9E")]
        for i, x in enumerate((-4.45, -2.0, 2.0, 4.45)): calza((x - .16, 0, f(x + 5.6) - .22), .48, CO[i], True, i % 2 == 0, i + 1)
        lu = ["#FFD95A", "#FF7A66", "#8FE0FF", "#D4FF3A"]
        for i, x in enumerate(np.linspace(-5.2, 5.2, 19)): palla((x, -.05, f(x + 5.6) - .10), (.075, .075, .10), mat("l", srgb(lu[i % 4]), emit=srgb(lu[i % 4]), estr=1.1))
        sprite("festone", 1080, 300, 10.8)
    elif k == "befana": reset(); befana((0, 0, -.6)); sprite("befana", 900, 640, 8.0)
    elif k == "volo":
        t0 = __import__('time').time(); s = paese(); print('paese', round(__import__('time').time() - t0, 1), len(bpy.data.objects), flush=True); fast(8); s.cycles.max_bounces = 2; s.render.use_persistent_data = True; s.view_settings.exposure = .1; os.makedirs(D + "/volo", exist_ok=True); passo = [int(x) for x in A_] or list(range(N_V + 1)); c = camera((0, -14, .2), (0, 0, .2), lens=44)
        for i in passo:
            nome = f"{D}/volo/{i:03d}.png"
            if os.path.exists(nome) and not A_: continue
            u = i / N_V; p, g = volo_cam(u); d = V(g - p); p2, g2 = volo_cam(min(1, u + .02)); gi = math.atan2(*(g2 - p2)[:2]) - math.atan2(*(g - p)[:2]); c.location = p; q = d.to_track_quat('-Z', 'Y').to_matrix().to_4x4(); c.matrix_world = Matrix.Translation(V(p)) @ q @ Matrix.Rotation(max(-.30, min(.30, -gi * 6)) * (1 - u) ** .5, 4, 'Z'); t0 = __import__('time').time(); render(nome, *(int(v) for v in os.environ.get('MIS', '720 1280 8').split())); print(round(__import__('time').time() - t0, 1), end=' '); print(i, flush=True)
