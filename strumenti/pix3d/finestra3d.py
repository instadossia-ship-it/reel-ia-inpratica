"""Finestra vista da fuori, di notte, con le ante socchiuse che si aprono verso la stanza. uso (serve bpy): python3 finestra3d.py [fasi 0-15]  (0 = socchiusa, 15 = spalancata)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from libreria import *
D = OUT + "/pov2"; os.makedirs(D, exist_ok=True); V = Vector; L, A = 2.2, 3.6; N = 15
def bump(m, sc, f):
    nt = m.node_tree; n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = sc; n.inputs["Detail"].default_value = 8; b = nt.nodes.new("ShaderNodeBump"); b.inputs["Strength"].default_value = f; b.inputs["Distance"].default_value = .05; nt.links.new(n.outputs[0], b.inputs["Height"]); nt.links.new(b.outputs[0], nt.nodes["Principled BSDF"].inputs["Normal"]); return m
for fa in ([int(x) for x in sys.argv[1:]] or range(N + 1)):
    p = f"{D}/finestra{fa:02d}.png"
    if os.path.exists(p): continue
    s = reset(); s.render.film_transparent = True; q = fa / N
    muro, leg, pie, per, ott = bump(mat("muro", srgb("#B9A7C6"), rough=.95), 7, .55), bump(mat("leg", srgb("#EFE9F2"), rough=.4, coat=.3), 3, .08), bump(mat("pie", srgb("#D8D0DE"), rough=.7), 12, .35), mat("per", srgb("#2F6A5E"), rough=.5, coat=.2), mat("ott", srgb("#C79A4A"), rough=.25, metal=1)
    ve = bpy.data.materials.new("vetro"); ve.use_nodes = True; nt = ve.node_tree; nt.nodes.clear(); o_, mx, tr, gl = nt.nodes.new("ShaderNodeOutputMaterial"), nt.nodes.new("ShaderNodeMixShader"), nt.nodes.new("ShaderNodeBsdfTransparent"), nt.nodes.new("ShaderNodeBsdfGlossy"); gl.inputs["Color"].default_value = (.55, .68, 1, 1); gl.inputs["Roughness"].default_value = .12; tr.inputs[0].default_value = (.86, .92, 1, 1); mx.inputs[0].default_value = .16; nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(gl.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], o_.inputs[0])
    for x in (-1, 1): box("m", (x * (L + 3), .35, 0), (6, .7, 16), muro, .0001); box("st", (x * (L - .09), .30, -.1), (.18, .34, 2 * A - .2), leg, .02)
    for z in (-1, 1): box("m", (0, .35, z * (A + 3)), (2 * L, .7, 6), muro, .0001)
    box("t", (0, .30, A - .09), (2 * L, .34, .18), leg, .02); box("dav", (0, -.20, -A - .10), (2 * L + .7, 1.1, .28), pie, .05); box("sog", (0, .35, -A + .06), (2 * L - .3, .3, .12), leg, .02)
    for x in (-1, 1):
        box("p", (x * (L + 1.22), -.10, .0), (2.0, .12, 2 * A), per, .04)
        for i in range(17): o = box("l", (0, 0, 0), (1.6, .10, .26), per, .03); o.rotation_euler = (.5, 0, 0); o.location = (x * (L + 1.22), -.20, -A + .5 + i * .41)
    # ante: la destra e' quella rimasta aperta, la sinistra si apre poco dopo
    for x, a0, a1, w in ((1, 24, 104, min(1, q * 1.25)), (-1, 7, 98, max(0, q * 1.25 - .25))):
        e = w * w * (3 - 2 * w); ang = math.radians(a0 + (a1 - a0) * e); R = link(bpy.data.objects.new("anta", None)); R.location = (x * (L - .20), .42, 0); la = L - .22; P = []; za, zb = -A + .14, A - .20; hz = zb - za; zm = (za + zb) / 2
        def pz(n, lo, di, m, b=.02): o = box(n, (0, 0, 0), di, m, b); o.location = lo; o.parent = R; return o
        for u in (.10, la - .10): pz("mo", (-x * u, 0, zm), (.20, .13, hz), leg)
        for z in (za + .11, zb - .11): pz("tr", (-x * la / 2, 0, z), (la, .13, .22), leg)
        for z in (za + hz / 3, za + 2 * hz / 3): pz("in", (-x * la / 2, 0, z), (la - .3, .08, .075), leg, .01)
        pz("vetro", (-x * la / 2, .01, zm), (la - .35, .012, hz - .4), ve, .0001)
        if x == 1: pz("man", (-x * (la - .10), -.09, -.3), (.07, .06, .30), ott); pz("man2", (-x * (la - .22), -.14, -.17), (.30, .05, .06), ott)
        R.rotation_euler = (0, 0, -x * ang)
    def area(loc, e, c, si, to=(0, 0, 0)): bpy.ops.object.light_add(type='AREA', location=loc); l = bpy.context.object; l.data.energy = e; l.data.color = c; l.data.size = si; l.rotation_euler = (V(to) - V(loc)).to_track_quat('-Z', 'Y').to_euler(); l.visible_camera = False
    area((-6, -9, 9), 900, (.72, .80, 1), 1.6); area((7, -8, 2), 120, (1, .75, .5), 3); w_ = bpy.data.worlds.new("w"); s.world = w_; w_.use_nodes = True; w_.node_tree.nodes["Background"].inputs[0].default_value = (.09, .11, .19, 1)
    camera((0, -14, .2), (0, 0, .2), lens=44); fast(14); render(p, 1200, 2000, 14); print(fa, flush=True)
