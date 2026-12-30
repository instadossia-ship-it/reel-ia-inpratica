"""Gino, il ladro pasticcione (personaggio originale): cuffia col pompon, mascherina, maglia a righe, sacco in spalla e torcia.
Libreria: LIB3D=/percorso python3 ladro.py corpo|pompon|scrivania|matcap (serve bpy), poi convertire in libreria/ladro. Nel montaggio: from ladro import ladro, scrivania."""
import sys, os, math, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
CT = [(.0, 1.62), (.42, 1.66), (.70, 1.82), (.86, 2.10), (.91, 2.42), (.89, 2.70), (.80, 2.95), (.62, 3.18), (.35, 3.32), (.0, 3.36)]     # testa
BU = [(.0, .42), (.60, .44), (.82, .58), (.92, .85), (.92, 1.10), (.85, 1.38), (.72, 1.58), (.50, 1.74), (.0, 1.80)]                       # busto
PROF = [(.60, .40), (.92, .85), (.92, 1.10), (.85, 1.38), (.74, 1.60)] + CT[2:-1]
PERNO = (.10, 3.62)         # attacco del pompon
if __name__ == "__main__":
    from libreria import *
    def dens(p, n=60):
        z = np.linspace(0, 1, len(p)); q = np.linspace(0, 1, n); from numpy import interp; a = np.array(p)
        for _ in range(3): a = np.vstack([a[0], *[v for i in range(len(a) - 1) for v in (a[i] * .75 + a[i + 1] * .25, a[i] * .25 + a[i + 1] * .75)], a[-1]])
        return [tuple(v) for v in a]
    def palla(loc, sc, m, nome="p"):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=loc, segments=48, ring_count=24); o = bpy.context.object; o.scale = sc; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
    def lana(m, scala=26, forza=.25):
        nt = m.node_tree; n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = scala; b = nt.nodes.new("ShaderNodeBump"); b.inputs["Strength"].default_value = forza; nt.links.new(n.outputs[0], b.inputs["Height"]); nt.links.new(b.outputs[0], nt.nodes["Principled BSDF"].inputs["Normal"]); return m
    COL = dict(blu="#2B3566", panna="#F6EBDD", guanto="#E08A3C", torcia="#3A4152")
    def corpo(root):
        pelle = mat("pelle", srgb("#F2B48C"), rough=.45, sss=.12); blu = lana(mat("blu", srgb(COL["blu"]), rough=.8)); pan = lana(mat("pan", srgb(COL["panna"]), rough=.8)); cuf = lana(mat("cuf", srgb("#1E8C8A"), rough=.85), 20, .35); cuf2 = lana(mat("cuf2", srgb("#17716F"), rough=.85), 20, .35); masc = mat("masc", srgb("#1A1626"), rough=.5); jeans = lana(mat("jeans", srgb("#3B3F4E"), rough=.8)); sc = mat("sc", srgb("#6B4028"), rough=.4, coat=.4); juta = lana(mat("juta", srgb("#C79A62"), rough=.9), 30, .4); corda = mat("corda", srgb("#7A5230"), rough=.8); toppa = mat("toppa", srgb("#E0574A"), rough=.8)
        P = []; b = revolve("busto", dens(BU), depth=.86); P.append(b); b.data.materials.append(blu); b.data.materials.append(pan)
        for p in b.data.polygons: z = p.center.z; p.material_index = int((z - .52) / .185) % 2 if z > .52 else 0
        t = revolve("testa", dens(CT), depth=.92); t.data.materials.append(pelle); P.append(t)
        # mascherina: guscio della testa tagliato da una scatola smussata
        v = revolve("masch", [(r * 1.022, z) for r, z in dens(CT)], depth=.92); bpy.ops.mesh.primitive_cube_add(size=1, location=(0, -.4, 2.49)); bx = bpy.context.object; bx.scale = (2.6, 2.6, .44); bpy.ops.object.transform_apply(location=False, scale=True); bo = v.modifiers.new("i", 'BOOLEAN'); bo.operation = 'INTERSECT'; bo.object = bx; bo.solver = 'EXACT'; bx.hide_render = True; bx.hide_viewport = True; v.data.materials.append(masc); P += [v, bx]
        # cuffia con risvolto e punta
        c = revolve("cuffia", dens([(.90, 2.90), (.90, 3.02), (.80, 3.30), (.52, 3.52), (.22, 3.64), (.0, 3.68)]), depth=.95); c.data.materials.append(cuf); P.append(c)
        bpy.ops.mesh.primitive_torus_add(major_radius=.86, minor_radius=.115, location=(0, 0, 3.02), major_segments=96, minor_segments=24); r = bpy.context.object; r.scale = (1, .95, 1.15); r.data.materials.append(cuf2); bpy.ops.object.shade_smooth(); P.append(r)
        P.append(palla((0, -.92, 2.20), (.17, .15, .14), mat("naso", srgb("#E88F72"), rough=.4, sss=.15)))
        for l in (-1, 1): P.append(palla((l * .90, .02, 2.28), (.10, .13, .17), pelle)); P.append(palla((l * .42, -.18, .14), (.33, .46, .16), sc)); P.append(palla((l * .40, -.02, .36), (.30, .32, .26), jeans))
        P.append(revolve("cal", dens([(.0, .32), (.55, .33), (.84, .52), (.90, .70), (.86, .74), (.0, .74)]), depth=.88)); P[-1].data.materials.append(jeans)
        # sacco sulla schiena, dietro la spalla destra
        s = palla((.62, .95, 1.35), (.80, .62, .86), juta); P.append(s); P.append(palla((.95, .62, 2.12), (.20, .18, .26), juta)); P.append(palla((1.02, .52, 2.42), (.27, .2, .14), juta))
        bpy.ops.mesh.primitive_torus_add(major_radius=.17, minor_radius=.045, location=(.98, .58, 2.27), rotation=(.3, .25, 0)); o = bpy.context.object; o.data.materials.append(corda); bpy.ops.object.shade_smooth(); P.append(o)
        for o in P:
            if o.parent is None: o.parent = root
    def pompon(root):
        m = lana(mat("pom", srgb("#FFB23E"), rough=.95), 14, .8); g = lana(mat("cuf", srgb("#1E8C8A"), rough=.85), 20, .35)
        cu = curve_obj("gambo", [tuple(q) for q in bez(*map(np.array, ((.0, 0, 3.56), (.05, 0, 3.80), (.22, 0, 3.90), (.36, 0, 3.80))))], .10, g); cu.parent = root; import random; r = random.Random(1); palla((.42, 0, 3.74), (.21, .21, .21), m).parent = root
        for k in range(70): a, b = r.uniform(0, 6.283), math.acos(r.uniform(-1, 1)); q = palla((.42 + .19 * math.sin(b) * math.cos(a), .19 * math.sin(b) * math.sin(a), 3.74 + .19 * math.cos(b)), (.055, .055, .055), m); q.parent = root
    k = sys.argv[1]; D = OUT + "/ladro"; os.makedirs(D, exist_ok=True)
    def scena_():
        s = reset(); lights(); stanza_invisibile(); s.render.film_transparent = True; return link(bpy.data.objects.new("R", None))
    if k in ("corpo", "pompon"):
        root = scena_(); (corpo if k == "corpo" else pompon)(root); camera(CAM, TGT, lens=LENS); fast(40)
        for y in ([int(v) for v in sys.argv[2:]] or sorted(range(-60, 61, 3), key=lambda v: (v % 15 != 0, abs(v)))):
            p = f"{D}/{k}{y:+03d}.png"
            if os.path.exists(p): continue
            root.rotation_euler = (0, 0, math.radians(y)); render(p, SW, SH, 20); print(y, flush=True)
    elif k == "matcap":
        for n, h in COL.items():
            scena_(); palla((0, 0, 2.25), (1, 1, 1), mat("m", srgb(h), rough=.75 if n in ("blu", "panna") else .4, coat=0 if n in ("blu", "panna") else .4)); c = camera((0, -11.5, 2.25), (0, 0, 2.25)); c.data.type = 'ORTHO'; c.data.ortho_scale = 2.0; fast(96); render(f"{D}/matcap_{n}.png", 256, 256, 96)
    elif k == "scrivania":
        s = reset(); lights(); stanza_invisibile(); s.render.film_transparent = True; w = mat("w", srgb("#B97A4E"), rough=.4, coat=.3); w2 = mat("w2", srgb("#8A5537"), rough=.5); al = mat("al", srgb("#C9CDD8"), rough=.28, metal=.7); lg = mat("lg", (1, 1, 1), emit=srgb("#D4FF3A"), estr=3)
        box("top", (0, -1.75, .92), (3.3, 1.15, .11), w, .04); box("pan", (0, -1.35, .62), (2.8, .06, .5), w2, .02)
        for x in (-1.42, 1.42): box("g", (x, -1.95, .43), (.16, .16, .88), w2, .04)
        l = box("lap", (0, -2.05, 1.24), (1.45, .06, .60), al, .03); bpy.ops.object.origin_set(type="ORIGIN_GEOMETRY"); l.rotation_euler = (math.radians(10), 0, 0); box("lb", (0, -1.7, 1.0), (1.55, .8, .05), al, .02)
        bpy.ops.mesh.primitive_cylinder_add(radius=.10, depth=.02, location=(0, -2.085, 1.24), rotation=(math.radians(100), 0, 0), vertices=64); bpy.context.object.data.materials.append(lg)
        camera(CAM, TGT, lens=LENS); fast(80); render(f"{D}/scrivania.png", SW, SH, 80)

else:
    from montaggio import *
    import montaggio as _M
    from montaggio import _proj, _bez, _tubo, _u, UNIT, PIEDI, NB
    _z = np.array([p[1] for p in PROF]); _rr = np.array([p[0] for p in PROF]); _c = {}
    def _file(n):
        p = f"{LIB}/ladro/{n}"; p += ".webp" if os.path.exists(p + ".webp") else ".png"; im = cv2.imread(p, -1); assert im is not None, p; return im
    def _spr(k, a):
        if (k, a) not in _c: _c[k, a] = premul(_file(f"{k}{a:+03d}"))
        return _c[k, a]
    def _gira(k, yaw):
        yaw = max(-60, min(60, yaw)); a = int(math.floor(yaw / 3) * 3); q = (yaw - a) / 3
        return _spr(k, a) if q < .04 or a >= 60 else _spr(k, a + 3) if q > .96 else cv2.addWeighted(_spr(k, a), 1 - q, _spr(k, a + 3), q, 0)
    def _prof():
        if "D" not in _c: yy, xx = np.mgrid[0:1040, 0:900]; x = (xx - 450) / UNIT; z = 2.25 - (yy - 520) / UNIT / _u[2]; r = np.interp(z, _z, _rr, left=0, right=0); q = r * r - x * x; _c["D"] = np.where(q > 0, -.9 * np.sqrt(np.maximum(q, 0)), 1.2).astype(np.float32)
        return _c["D"]
    def _mc(n):
        if n not in _c:
            m = _file("matcap_" + n); yy, xx = np.mgrid[0:256, 0:256]; r = np.hypot(xx - 127.5, yy - 127.5) + 1e-6; k = np.minimum(1, 121 / r)
            _c[n] = cv2.GaussianBlur(cv2.remap(m[..., :3].copy(), (127.5 + (xx - 127.5) * k).astype(np.float32), (127.5 + (yy - 127.5) * k).astype(np.float32), 1), (0, 0), 2).copy()
        return _c[n]
    # mani nello spazio di Gino, lato destro (il sinistro e' speculare)
    MANO = dict(giu=(1.25, -.40, .80), su=(1.65, -.4, 2.95), avanti=(1.15, -1.45, 1.45), petto=(.50, -1.35, 1.20), aperte=(1.80, -.6, 1.80), lato=(1.95, -.4, 1.50), guancia=(1.02, -.95, 2.00), bocca=(.42, -1.35, 1.80), testa=(1.10, -.55, 3.05), sacco=(1.12, -.12, 1.95), torcia=(1.10, -1.15, 1.35), saluto=(1.75, -.5, 2.45), mento=(.45, -1.30, 1.62), sussurro=(.60, -1.35, 2.0))
    def mano_l(n, lato): return np.array(MANO[n], float) * [lato, 1, 1] if isinstance(n, str) else np.array(n, float)
    def _faccia(e, t, lx, lz, ap, parla):
        F = []; X, Z = .30, 2.50; SC, BR = "#1A1220", "#4A2A1C"
        lin = lambda p, w, c=SC: F.append(("l", p, w, c)); ov = lambda x, z, rx, rz, c, n=30: F.append(("f", [(x + rx * math.cos(6.2832 * i / n), z + rz * math.sin(6.2832 * i / n)) for i in range(n)], 0, c))
        P = dict(furtivo=(.55, .9, 1, .95), neutra=(.90, 1, 0, 1), sospetto=(.62, 1, 1, 1), shock=(1.1, .55, 2, 1.12), urlo=(1.1, .5, 3, 1.14), dolce=(-1, 1, 4, 1), perplesso=(.88, .9, 5, 1), triste=(.85, 1.15, 6, 1), furbo=(.60, 1, 7, 1), ride=(-1, 1, 2, 1))[e]; o, pu, br, k = P
        for l in (-1, 1):
            x = l * X
            if o == -1: lin([(x - .15 + .30 * i / 14, Z - .05 + .14 * math.sin(math.pi * i / 14)) for i in range(15)], .075, "#FFFFFF")
            elif o * ap < .12: lin([(x - .15 + .30 * i / 14, Z - .02 - .05 * math.sin(math.pi * i / 14)) for i in range(15)], .06, "#E9E4F2")
            else:
                a = min(o, 1.1) * ap; rx, rz = .185 * k, .195 * k; n = 40; cima = Z - rz + 2 * rz * min(1, a)
                F.append(("f", [(x + rx * math.cos(6.2832 * i / n), min(cima, Z + rz * math.sin(6.2832 * i / n))) for i in range(n)], 0, "#FFFFFF"))
                px, pz, r1 = x + lx, Z + lz, .095 * pu; F.append(("f", [(px + r1 * math.cos(6.2832 * i / n), min(cima - .01, pz + r1 * 1.1 * math.sin(6.2832 * i / n))) for i in range(n)], 0, SC))
                if pz + r1 * .5 < cima - .04: ov(px + .032, pz + .04, .028, .032, "#FFFFFF", 14)
            by = 2.80; i_, e_ = x - l * .15, x + l * .17       # interno, esterno
            q = {0: (0, 0), 1: (-.05, .02), 2: (.05, .04), 3: (-.07, .05), 4: (.02, .0), 5: (.05 if l > 0 else .0, .0), 6: (.05, -.05), 7: (-.05, .05)}[br]; d_ = .05 if br == 1 and l > 0 else 0
            lin([(i_, by + q[0] + d_), ((i_ + e_) / 2, by + .03 + sum(q) / 2 + d_), (e_, by + q[1] + d_)], .085, BR)
        mx, mz = lx * .5, 1.92
        def bocca(w, h):
            n = 26; F.append(("f", [(mx + w * math.cos(6.2832 * i / n), mz + h * math.sin(6.2832 * i / n) * (1 if math.sin(6.2832 * i / n) < 0 else .5)) for i in range(n)], 0, "#54121C"))
            if h > .06: F.append(("f", [(mx + w * .58 * math.cos(6.2832 * i / n), mz - h * .62 + h * .28 * math.sin(6.2832 * i / n)) for i in range(n)], 0, "#F07C7C"))
        if parla > .05 and e != "urlo": bocca(.12 + .05 * parla, .03 + .10 * parla)
        elif e == "urlo": bocca(.21, .15 + .012 * math.sin(t * 40))
        elif e == "ride": bocca(.20, .12)
        elif e == "shock": bocca(.08, .09)
        elif e == "dolce": lin([(mx - .19 + .38 * i / 12, mz + .04 - .10 * math.sin(math.pi * i / 12)) for i in range(13)], .05, "#54121C")
        elif e in ("sospetto", "furbo"): lin([(mx - .13, mz - .01), (mx + .02, mz - .025), (mx + .14, mz + .045)], .05, "#54121C")
        elif e in ("perplesso", "triste"): lin([(mx - .13 + .26 * i / 12, mz - .03 + .055 * math.sin(math.pi * i / 12)) for i in range(13)], .05, "#54121C")
        else: lin([(mx - .11, mz), (mx + .11, mz)], .05, "#54121C")
        return F
    def ladro(f, t, x, terra=1560, s=.88, alto=0., yaw=0., sq=1., tilt=0., espr="neutra", ap=1., look=(0, 0), dx="sacco", sx="giu", dito_sx=None, torcia=None, pom=0., parla=0.):
        """come pix(). pom = oscillazione del pompon in gradi; torcia = direzione 2D (la tiene nella sinistra). Restituisce il punto della lampada (pixel) o None"""
        k = s * 128 / UNIT; kx, ky = k / math.sqrt(sq), k * sq; c, n = math.cos(tilt), math.sin(tilt); A = np.array([[c * kx, -n * ky], [n * kx, c * ky]]); b0 = np.array([x, terra - alto]) - A @ PIEDI
        o_ = _c.setdefault("om", cv2.GaussianBlur(cv2.ellipse(np.zeros((160, 640), np.uint8), (320, 80), (185, 32), 0, 0, 360, 255, -1), (0, 0), 16)); h_ = c01(1 - alto / (330 * s)); os_ = scala(o_, s * (.72 + .28 * h_)); sh = np.zeros(os_.shape + (4,), np.uint8); sh[..., 3] = os_; sopra(f, sh, x - os_.shape[1] / 2, terra - 8 * s - os_.shape[0] / 2, .25 + .4 * h_)
        R = 620 * s; ox, oy = int(x - R), int(terra - alto - 800 * s); wR, hR = int(2 * R), int(960 * s); off = b0 - [ox, oy]; M = np.hstack([A, off[:, None]]); ry = math.radians(yaw); Rz = np.array([[math.cos(ry), -math.sin(ry), 0], [math.sin(ry), math.cos(ry), 0], [0, 0, 1]])
        def scr(p): q, z = _proj(np.asarray(p, float) @ Rz.T); return q @ A.T + off, z * k
        fl = cv2.INTER_AREA if k < .5 else cv2.INTER_LINEAR; corpo = cv2.warpAffine(_gira("corpo", yaw), M, (wR, hR), flags=fl)
        pv = _proj(np.array([[PERNO[0], 0, PERNO[1]]]) @ Rz.T)[0][0]; g = math.radians(pom); G = np.array([[math.cos(g), -math.sin(g)], [math.sin(g), math.cos(g)]]); pm = cv2.warpAffine(_gira("pompon", yaw), np.hstack([A @ G, (A @ (pv - G @ pv) + off)[:, None]]), (wR, hR), flags=fl)
        Dp = cv2.warpAffine(_prof(), M, (wR, hR), flags=cv2.INTER_LINEAR, borderValue=1.2); pp = lambda v: v.ctypes.data_as(ctypes.c_void_p); lamp = [None]
        def braccio(lato, h, dito, tor):
            hd = mano_l(h, lato); shd = np.array([lato * .74, -.02, 1.42]); L = np.linalg.norm(hd - shd); g_ = max(0, .9 - .45 * L); dav = _M.dolce((-hd[1] - .45) / .5) * _M.dolce((1.3 - abs(hd[0])) / .5)
            mid = (shd + hd) / 2 + np.array([lato * (.20 + .4 * g_ + .5 * dav), -.10 - .6 * dav, -.12 - .3 * g_]); P = _bez([shd, shd * .35 + mid * .65, hd * .35 + mid * .65, hd], NB); q, z = scr(P); im = np.zeros((hR, wR, 4), np.uint8); r3 = np.linspace(.165, .125, NB); yy = (P @ Rz.T)[:, 1]
            def call(a, m, D=Dp): a = np.ascontiguousarray(a, np.float32); mc = _mc(m); _tubo(pp(im), wR, hR, pp(a), len(a), pp(mc), pp(D))
            T = np.column_stack([q, r3 * z, yy, r3]); call(T, "blu")
            for j in range(3): a0 = 12 + 17 * j; call(np.column_stack([T[a0:a0 + 9, :2], T[a0:a0 + 9, 2] * 1.0, T[a0:a0 + 9, 3] - .02, T[a0:a0 + 9, 4]]), "panna")
            e = q[-1]; zz = z[-1]; lib = np.full_like(Dp, 1.2)
            if tor is not None:
                d = np.array(tor, float); d /= np.linalg.norm(d) + 1e-6; ass = [(-.22, .085), (.30, .085), (.36, .13), (.50, .16)]; call([[*(e + d * a_ * zz), r_ * zz, yy[-1] - .1, r_] for a_, r_ in ass], "torcia", lib); lamp[0] = e + d * .62 * zz + [ox, oy]
            if dito is not None: d = np.array(dito, float); d /= np.linalg.norm(d) + 1e-6; call([[*(e + d * .08 * zz), .085 * zz, yy[-1], .085], [*(e + d * .40 * zz), .068 * zz, yy[-1], .068]], "guanto")
            call([[*e, .18 * zz, yy[-1] - .12, .18], [*(e + [.01, 0]), .18 * zz, yy[-1] - .12, .18]], "guanto"); return im
        B = [braccio(1, dx, None, None), braccio(-1, sx, dito_sx, torcia)]
        sopra(f, corpo, ox, oy); sopra(f, pm, ox, oy)
        def sup(pts): p = np.array(pts, float); r = np.interp(p[:, 1], _z, _rr) * 1.04; a = p[:, 0] / r; return scr(np.column_stack([r * np.sin(a), -.92 * r * np.cos(a), p[:, 1]]))[0]
        q0 = scr([[0, -.9, 2.4]])[0][0]; fw = int(310 * s); fx, fy = int(q0[0] - fw / 2), int(q0[1] - fw / 2); S, cr = tela(fw, fw); cr.translate(-fx, -fy); cr.set_line_cap(1); cr.set_line_join(1); u = 128 * s
        for tp, pts, w_, co in _faccia(espr, t, look[0], look[1], ap, parla):
            Q = sup(pts); cr.new_path(); [cr.line_to(*p) for p in Q]; cr.set_source_rgb(*rgb(co))
            if tp == "f": cr.close_path(); cr.fill()
            else: cr.set_line_width(w_ * u); cr.stroke()
        sopra(f, arr(S), ox + fx, oy + fy)
        for im in B:
            m = cv2.GaussianBlur(cv2.resize(im[..., 3], None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), (0, 0), 2.4 * s); m = cv2.resize(m, (wR, hR)); m = cv2.min(np.roll(m, int(11 * s), 0), corpo[..., 3]); o = np.zeros((hR, wR, 4), np.uint8); o[..., 3] = m; sopra(f, o, ox, oy, .35); sopra(f, im, ox, oy)
        return lamp[0]
    def scrivania(f, x, terra, s):
        """scrivania con portatile visto da dietro; va disegnata DOPO Pix, nello stesso punto"""
        if "sc" not in _c: _c["sc"] = premul(_file("scrivania"))
        k = s * 128 / UNIT; o = np.array([x, terra]) - k * PIEDI; w, h = int(900 * k) + 2, int(1040 * k) + 2; ox, oy = int(o[0]), int(o[1]); M = np.array([[k, 0, o[0] - ox], [0, k, o[1] - oy]]); sopra(f, cv2.warpAffine(_c["sc"], M, (w, h), flags=cv2.INTER_AREA if k < .5 else cv2.INTER_LINEAR), ox, oy)
