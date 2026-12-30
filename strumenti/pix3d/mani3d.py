"""Mani umane guantate per la prima persona. Modello: generic-hand di @webxr-input-profiles/assets (licenza MIT, Copyright (c) 2019 Amazon).
uso (serve bpy): LIB3D=/percorso MANO=/percorso/right.glb python3 mani3d.py POSA [fasi...]   (fase 0 = rilassata, 6 = posa completa)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from libreria import *
from mathutils import Matrix, noise
import numpy as np
D = OUT + "/pov2"; os.makedirs(D, exist_ok=True); V = Vector; FASI = 6
DITA = ["index-finger", "middle-finger", "ring-finger", "pinky-finger"]; FAL = ["phalanx-proximal", "phalanx-intermediate", "phalanx-distal"]
BASE = np.array([[0, -1, 0], [-1, 0, 0], [0, 0, -1]], float); SC = 10.6       # dita in su, dorso verso chi guarda, pollice a sinistra
def rot(ax, g): a = np.array(ax, float); a /= np.linalg.norm(a); return np.array(Matrix.Rotation(math.radians(g), 3, V(a)))
RIL = dict(d=[(-4, 14, 22, 12), (0, 18, 26, 14), (3, 22, 28, 15), (7, 24, 28, 16)], p=(8, 6, 14, 14), m=(0, 0, 0))
# d: (apertura, nocca, seconda, terza) per ogni dito; p: pollice (apertura, verso il palmo, falange, punta); m: rotazione della mano (rx, ry, rz)
POSE = dict(
 aperta=dict(d=[(-9, 2, 8, 5), (-2, 0, 7, 5), (6, 3, 9, 6), (15, 7, 12, 7)], p=(26, -6, 4, 2), m=(-8, 4, 6)),
 indice=dict(d=[(-2, 10, 9, 5), (0, 78, 92, 48), (2, 82, 94, 48), (4, 84, 92, 46)], p=(-2, 34, 34, 30), m=(-38, 6, 12)),
 presa=dict(d=[(-5, 52, 46, 22), (-1, 54, 48, 22), (3, 55, 48, 22), (8, 54, 46, 22)], p=(16, 26, 18, 12), m=(-6, 0, 4)),
 torcia=dict(d=[(0, 62, 74, 36), (0, 66, 76, 38), (0, 69, 77, 38), (0, 72, 76, 38)], p=(0, 40, 30, 28), m=(14, 0, 108)),
 sacco=dict(d=[(0, 70, 84, 44), (0, 73, 86, 44), (0, 76, 86, 44), (0, 78, 84, 44)], p=(-4, 42, 36, 30), m=(-6, 0, 38), av=1),
 palmo=dict(d=[(-7, 12, 16, 9), (-1, 16, 20, 11), (5, 20, 23, 12), (12, 23, 25, 13)], p=(30, -4, 8, 6), m=(-52, 0, 172)),
 pollice=dict(d=[(0, 74, 92, 50), (0, 77, 94, 50), (0, 80, 94, 50), (0, 82, 92, 48)], p=(38, -14, -8, -10), m=(6, 6, 42), av=1))
def mistura(a, b, q): return dict(d=[tuple(x + (y - x) * q for x, y in zip(u, v)) for u, v in zip(a["d"], b["d"])], p=tuple(x + (y - x) * q for x, y in zip(a["p"], b["p"])), m=tuple(x + (y - x) * (.6 + .4 * q) for x, y in zip(a["m"], b["m"])), av=b.get("av"))
_r = {}
def carica():
    """mesh a riposo suddivisa, pesi e posizioni delle ossa nel nostro spazio (polso nell'origine)"""
    bpy.ops.import_scene.gltf(filepath=os.environ.get("MANO", "/home/claude/mani/pacco/package/dist/profiles/generic-hand/right.glb")); arm = [o for o in bpy.data.objects if o.type == 'ARMATURE'][0]; me = [o for o in bpy.data.objects if o.name.startswith("r_hand")][0]
    J = {b.name: (np.array((arm.matrix_world @ b.matrix).translation), np.array((arm.matrix_world @ b.matrix).to_3x3())) for b in arm.pose.bones}; W0 = J["wrist"][0]
    for m in list(me.modifiers): me.modifiers.remove(m)
    bpy.context.view_layer.objects.active = me; bpy.ops.object.select_all(action='DESELECT'); me.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=1e-5); bpy.ops.mesh.tris_convert_to_quads(face_threshold=1., shape_threshold=1.); bpy.ops.object.mode_set(mode='OBJECT')
    s = me.modifiers.new("s", 'SUBSURF'); s.levels = 3; bpy.ops.object.modifier_apply(modifier="s"); n = len(me.data.vertices); co = np.array([me.matrix_world @ v.co for v in me.data.vertices]); names = [g.name for g in me.vertex_groups]; Wt = np.zeros((n, len(names)))
    for v in me.data.vertices:
        for g in v.groups: Wt[v.index, g.group] = g.weight
    Wt /= Wt.sum(1, keepdims=True) + 1e-9; P = (co - W0) @ BASE.T * SC; JJ = {k: ((a - W0) @ BASE.T * SC, BASE @ R) for k, (a, R) in J.items()}; F = [tuple(p.vertices) for p in me.data.polygons]; no = np.array([(me.matrix_world.to_3x3() @ v.normal) for v in me.data.vertices]) @ BASE.T
    for o in list(bpy.data.objects):
        if o.type in ('ARMATURE', 'MESH'): bpy.data.objects.remove(o)
    return P, F, Wt, names, JJ, no
def posa(R, p):
    P, F, Wt, names, J, no = R; T = {k: (np.eye(3), np.zeros(3)) for k in J}
    # cuciture sul dorso e pieghe sulle nocche, scolpite a riposo
    Q = P + no * .030; FILO = np.zeros(len(P)); lat = lambda k: J[k][0]
    for a, b in ((0, 1), (1, 2), (2, 3)):
        A = (lat(DITA[a] + "-phalanx-proximal") + lat(DITA[b] + "-phalanx-proximal")) / 2; B = A * .32; d = B - A; L = np.linalg.norm(d); d /= L; u = (P - A) @ d; w = np.linalg.norm((P - A - u[:, None] * d)[:, [0]], axis=1); k = np.exp(-(w / .011) ** 2) * (u > .04) * (u < L) * (no[:, 1] < -.25) * np.clip(np.minimum(u - .04, L - u) / .08, 0, 1); Q += no * (k * .016)[:, None]; FILO = np.maximum(FILO, k * (np.sin(u * 120) > -.25))
    for f in DITA + ["thumb"]:
        for g in (FAL[1:] if f != "thumb" else ["phalanx-distal"]):
            c, Rb = J[f"{f}-{g}"]; ax = -Rb[:, 2]; u = (P - c) @ ax; near = np.exp(-(u / .085) ** 2) * (np.linalg.norm(P - c, axis=1) < .24) * np.clip(-no[:, 1] + .35, 0, 1); Q += no * (near * .0050 * np.sin(u * 62 + 3 * P[:, 0]))[:, None]
    def comp(Ta, c, r): R0, t0 = Ta; return R0 @ r, R0 @ (c - r @ c) + t0        # ruota attorno a c nello spazio a riposo, poi applica il genitore
    for f, (sp, *fl) in zip(DITA, p["d"]):
        cur = (np.eye(3), np.zeros(3))
        for i, (g, a) in enumerate(zip(FAL, fl)):
            c, Rb = J[f"{f}-{g}"]; lx = Rb[:, 0] * np.sign(Rb[0, 0]); r = rot(lx, -a)
            if i == 0: r = r @ rot((0, -1, 0), -sp)
            cur = comp(cur, c, r); T[f"{f}-{g}"] = cur
        T[f"{f}-tip"] = cur
    ab, pa, f1, f2 = p["p"]; c, Rb = J["thumb-metacarpal"]; cur = comp((np.eye(3), np.zeros(3)), c, rot((0, 0, 1), -pa) @ rot((0, -1, 0), ab)); T["thumb-metacarpal"] = cur
    for g, a in (("phalanx-proximal", f1), ("phalanx-distal", f2)): c, Rb = J["thumb-" + g]; lx = Rb[:, 0] * np.sign(Rb[0, 0]); cur = comp(cur, c, rot(lx, -a)); T["thumb-" + g] = cur
    T["thumb-tip"] = cur; O = np.zeros_like(P)
    for j, n in enumerate(names):
        if n in T: R0, t0 = T[n]; O += Wt[:, j:j + 1] * (Q @ R0.T + t0)
        else: O += Wt[:, j:j + 1] * Q
    M = rot((1, 0, 0), p["m"][0]) @ rot((0, 1, 0), p["m"][1]) @ rot((0, 0, 1), p["m"][2]) @ np.array([[0, -1, 0], [0, 0, 1], [-1, 0, 0]], float) if p.get("av") else rot((1, 0, 0), p["m"][0]) @ rot((0, 1, 0), p["m"][1]) @ rot((0, 0, 1), p["m"][2]); return O @ M.T, F, M, T, FILO
def pelle():
    m = mat("pelle", srgb("#33353D"), rough=.50, coat=.12); nt = m.node_tree; b = nt.nodes["Principled BSDF"]; tc = nt.nodes.new("ShaderNodeAttribute"); tc.attribute_name = "riposo"
    vo = nt.nodes.new("ShaderNodeTexVoronoi"); vo.inputs["Scale"].default_value = 34; no = nt.nodes.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value = 5.5; no.inputs["Detail"].default_value = 7
    for x in (vo, no): nt.links.new(tc.outputs["Vector"], x.inputs["Vector"])
    b1 = nt.nodes.new("ShaderNodeBump"); b1.inputs["Strength"].default_value = .16; b1.inputs["Distance"].default_value = .02; b2 = nt.nodes.new("ShaderNodeBump"); b2.inputs["Strength"].default_value = .30; b2.inputs["Distance"].default_value = .06
    nt.links.new(vo.outputs["Distance"], b1.inputs["Height"]); nt.links.new(no.outputs[0], b2.inputs["Height"]); nt.links.new(b1.outputs[0], b2.inputs["Normal"]); nt.links.new(b2.outputs[0], b.inputs["Normal"])
    cr = nt.nodes.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].position = .32; cr.color_ramp.elements[0].color = (*srgb("#1C1D23")[:3], 1); cr.color_ramp.elements[1].position = .70; cr.color_ramp.elements[1].color = (*srgb("#474A55")[:3], 1); nt.links.new(no.outputs[0], cr.inputs[0]); at = nt.nodes.new("ShaderNodeAttribute"); at.attribute_name = "filo"; mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.inputs[7].default_value = (*srgb("#D9B77A")[:3], 1); nt.links.new(at.outputs["Fac"], mx.inputs[0]); nt.links.new(cr.outputs[0], mx.inputs[6]); nt.links.new(mx.outputs[2], b.inputs["Base Color"]); return m
def tessuto(nome, h):
    m = mat(nome, srgb(h), rough=.92); nt = m.node_tree; uv = nt.nodes.new("ShaderNodeAttribute"); uv.attribute_name = "riposo"; w = nt.nodes.new("ShaderNodeTexWave"); w.inputs["Scale"].default_value = 16; w.inputs["Distortion"].default_value = .8; w2 = nt.nodes.new("ShaderNodeTexWave"); w2.bands_direction = 'Y'; w2.inputs["Scale"].default_value = 13; ad = nt.nodes.new("ShaderNodeMath"); bu = nt.nodes.new("ShaderNodeBump"); bu.inputs["Strength"].default_value = .35; bu.inputs["Distance"].default_value = .02
    for x in (w, w2): nt.links.new(uv.outputs["Vector"], x.inputs["Vector"])
    nt.links.new(w.outputs["Fac"], ad.inputs[0]); nt.links.new(w2.outputs["Fac"], ad.inputs[1]); nt.links.new(ad.outputs[0], bu.inputs["Height"]); nt.links.new(bu.outputs[0], nt.nodes["Principled BSDF"].inputs["Normal"]); return m
def griglia(nome, P, uv, mats, idx, chiusa=True):
    """P[i][j]: superficie; idx(i) = materiale"""
    n, k = P.shape[:2]; F = [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j) for i in range(n - 1) for j in range(k if chiusa else k - 1)]; me = bpy.data.meshes.new(nome); me.from_pydata([tuple(q) for q in P.reshape(-1, 3)], [], F); a = me.attributes.new("riposo", 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set("vector", uv.reshape(-1).astype(np.float32)); [me.materials.append(x) for x in mats]
    for f, q in enumerate(me.polygons): q.material_index = idx(f // (k if chiusa else k - 1)); q.use_smooth = True
    return link(bpy.data.objects.new(nome, me))
def braccio(M, gomito, polso=(0, 0, 0)):
    """bordo del guanto e manica in maglia, con pieghe, dal polso al gomito"""
    G, A = V(gomito), V(polso); d = (G - A).normalized(); hz = V(M @ np.array([0, 0, -1.])); d0 = (hz * .6 + d * .4).normalized(); L = (G - A).length; n, k = 420, 160; P = np.zeros((n, k, 3)); U = np.zeros((n, k, 3)); up = V(M @ np.array([1., 0, 0]))
    B0, B1, B2, B3 = A - d0 * .02, A + d0 * .7, A + d * L * .5, G
    for i in range(n):
        u = i / (n - 1); q = B0 * (1 - u) ** 3 + B1 * 3 * (1 - u) ** 2 * u + B2 * 3 * (1 - u) * u * u + B3 * u ** 3; tg = ((B1 - B0) * 3 * (1 - u) ** 2 + (B2 - B1) * 6 * (1 - u) * u + (B3 - B2) * 3 * u * u).normalized(); ex = (up - tg * up.dot(tg)).normalized(); ey = tg.cross(ex); s = u * L
        pol = max(0, 1 - s / .42); r = .335 + .10 * min(1, s / .55) + .055 * s
        for j in range(k):
            a = 2 * math.pi * j / k; z = V((math.cos(a) * 1.3, math.sin(a) * 1.3, s * 1.55)); f = noise.noise(z * 1.1) * .055 + noise.noise(z * 2.3 + V((5, 1, 2))) * .030; f += .040 * math.sin(s * 11 + 2.6 * noise.noise(z * .9) + 1.4 * math.sin(a)) * math.exp(-((s - .85) / .55) ** 2) * (.6 + .4 * math.cos(a - 1)); f = f * min(1, max(0, (s - .36) / .2)) + (.011 * math.cos(a * 34) if s < .42 else 0) - (.05 * math.exp(-((s - .43) / .05) ** 2))
            rr = r + f; P[i, j] = q + ex * (rr * 1.10 * math.cos(a)) + ey * (rr * .92 * math.sin(a)); U[i, j] = (a * 1.1, s * 1.6, 0)
    griglia("manica", P, U, [tessuto("blu", "#26305E"), tessuto("panna", "#E9DFD2")], lambda i: 0 if i / n * L < .43 else int((i / n * L - .43) / .30) % 2)
def luci():
    def area(loc, e, c, s):
        bpy.ops.object.light_add(type='AREA', location=loc); l = bpy.context.object; l.data.energy = e; l.data.color = c; l.data.size = s; l.rotation_euler = (V((0, 0, 0)) - V(loc)).to_track_quat('-Z', 'Y').to_euler(); l.visible_camera = False
    area((-4, -4.5, 6), 640, (1, .90, .80), 2.2); area((4.5, 2.5, 4), 520, (.66, .76, 1), 2.2); area((3, -7, -1), 90, (.85, .9, 1), 5); w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.10, .10, .15, 1)
def torcia(c, d, coda=.62):
    tm, met, lum, go = mat("t", srgb("#23262E"), rough=.35, metal=.6, coat=.4), mat("met", srgb("#AEB4C0"), rough=.22, metal=.95), mat("lum", (1, 1, 1), emit=(1, .93, .75), estr=2.5), mat("go", srgb("#15171C"), rough=.75); d = V(d).normalized(); q = d.to_track_quat('Z', 'Y').to_euler()
    pz = [(-coda, .10, .165, .165, go), (-coda + .1, .06, .175, .175, met), (0, 2 * coda - .3, .155, .155, tm), (.52, .10, .175, .175, met), (.62, .14, .16, .16, tm), (.80, .28, .16, .27, tm), (.97, .10, .285, .285, met)] + [(-.42 + .085 * i, .05, .164, .164, go) for i in range(11)]
    for s, l, r1, r2, m in pz: bpy.ops.mesh.primitive_cone_add(vertices=96, radius1=r1, radius2=r2, depth=l, location=V(c) + d * s, rotation=q); o = bpy.context.object; o.data.materials.append(m); b = o.modifiers.new("b", 'BEVEL'); b.width = .015; b.segments = 3; bpy.ops.object.shade_auto_smooth()
def sacco(c):
    """sacco di juta vuoto: collo stretto nel pugno, telo che ricade con le pieghe"""
    n, k = 200, 240; P = np.zeros((n, k, 3)); U = P.copy(); ju = tessuto("juta", "#A9814F")
    for i in range(n):
        u = i / (n - 1); z = .62 - 2.75 * u; ap = max(0, u - .22) / .78; r = (.10 + .30 * max(0, .16 - u) / .16) if u < .16 else .10 + .56 * (1 - (1 - min(1, ap * 1.25)) ** 2) ** .7; chiu = math.sqrt(max(0, 1 - max(0, (u - .90) / .10) ** 2))
        for j in range(k):
            a = 2 * math.pi * j / k; w = V((math.cos(a), math.sin(a), z * .8)); pl = math.cos(9 * a + 1.6 * noise.noise(w * 1.2 + V((0, 0, z)))) * .15 * math.exp(-ap * 1.6) + noise.noise(w * 1.7) * .22 * min(1, ap * 2); rr = r * (1 + pl) * chiu; P[i, j] = (c[0] + rr * math.cos(a), c[1] + rr * .55 * math.sin(a), c[2] + z + .04 * noise.noise(w * 3)); U[i, j] = (a * 1.6, z * 2.2, 0)
    griglia("sacco", P, U, [ju], lambda i: 0); co = mat("co", srgb("#6B4526"), rough=.85); [bpy.ops.mesh.primitive_torus_add(major_radius=.135, minor_radius=.03, location=(c[0], c[1], c[2] - .42 - .055 * i), rotation=(.06 * i, 0, 0)) or bpy.context.object.data.materials.append(co) for i in range(3)]
if __name__ == "__main__":
    k = sys.argv[1]; fasi = [int(x) for x in sys.argv[2:]] or [6, 0, 2, 4, 5]
    for fa in fasi:
        nome = f"{D}/{k}{fa}.png"
        if os.path.exists(nome): continue
        s = reset(); s.render.film_transparent = True; R = carica(); luci(); q = fa / FASI; p = mistura(RIL if not POSE[k].get("av") else dict(RIL, m=POSE[k]["m"]), POSE[k], q)
        if k in ("torcia", "sacco"): p = mistura(POSE[k], POSE[k], 1)
        O, F, M, T, FI = posa(R, p); O = O + [0, 0, -.62]; me = bpy.data.meshes.new("mano"); me.from_pydata([tuple(v) for v in O], [], F); a = me.attributes.new("riposo", 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set("vector", R[0].reshape(-1).astype(np.float32)); a = me.attributes.new("filo", "FLOAT", "POINT"); a.data.foreach_set("value", FI.astype(np.float32)); me.materials.append(pelle()); [setattr(f, "use_smooth", True) for f in me.polygons]; link(bpy.data.objects.new("mano", me))
        G = (1.7, -4.7, -2.7) if k in ("sacco", "pollice") else (1.12, -5.0, -2.95); braccio(M, G, (0, 0, -.62)); asse = M @ np.array([1., 0, 0]); J = R[4]; c = M @ ((J["index-finger-phalanx-proximal"][0] + J["pinky-finger-phalanx-proximal"][0]) / 2 + np.array([0, .30, .10])) + [0, 0, -.62]
        if k == "torcia": torcia(c, asse if asse[1] > 0 else -asse)
        if k == "sacco": sacco(c)
        cam = camera((0, -6.2, .9), (0, 0, -.35), lens=62 * 1100 / 900); cam.data.sensor_fit = "HORIZONTAL"; cam.data.shift_y = -(1700 - 1100) / 2 / 900; fast(16); s.view_settings.exposure = .1; render(nome, 900, 1700, 16); print(k, fa, flush=True)
