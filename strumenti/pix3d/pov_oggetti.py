"""Oggetti per le scene in prima persona di Gino: mani guantate, torcia, sacco, finestra vista da fuori.
uso (serve bpy): LIB3D=/percorso python3 pov_oggetti.py aperta|indice|torcia|torcia_sola|presa|sacco|finestra"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from libreria import *
D = OUT + "/pov"; os.makedirs(D, exist_ok=True); k = sys.argv[1]; V = Vector
def luci(notte=False):
    def area(loc, e, c, s):
        bpy.ops.object.light_add(type='AREA', location=loc); l = bpy.context.object; l.data.energy = e; l.data.color = c; l.data.size = s; l.rotation_euler = (V((0, 0, 0)) - V(loc)).to_track_quat('-Z', 'Y').to_euler(); l.visible_camera = False
    area((-4, -5, 6), 620, (1, .90, .80), 3); area((4.5, 2.5, 4), 420, (.62, .74, 1), 2.5); area((3, -7, -1), 110, (.85, .9, 1), 5)
    w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.10, .10, .16, 1)
def capsula(a, b, r1, r2, parti):
    a, b = V(a), V(b); d = b - a
    for p, r in ((a, r1), (b, r2)): bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=p, segments=32, ring_count=16); parti.append(bpy.context.object)
    bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=r1, radius2=r2, depth=d.length, location=(a + b) / 2, rotation=d.to_track_quat('Z', 'Y').to_euler()); parti.append(bpy.context.object)
def fondi(parti, m, vox=.028):
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in parti]; bpy.context.view_layer.objects.active = parti[0]; bpy.ops.object.join(); o = bpy.context.object; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); r = o.modifiers.new("r", 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = vox; r.use_smooth_shade = True; s = o.modifiers.new("s", 'SMOOTH'); s.factor = .5; s.iterations = 14; o.data.materials.clear(); o.data.materials.append(m); return o
def manica(polso, gomito, n=15):
    """manica a righe dal polso verso chi guarda"""
    blu, pan = mat("blu", srgb("#2B3566"), rough=.8), mat("pan", srgb("#F6EBDD"), rough=.8); a, b = V(polso), V(gomito); d = b - a; q = d.to_track_quat('Z', 'Y').to_euler()
    for i in range(n):
        u, v = i / n, (i + 1) / n; r = lambda x: .335 + .16 * x; bpy.ops.mesh.primitive_cone_add(vertices=96, radius1=r(u), radius2=r(v), depth=d.length / n * 1.002, location=a + d * (u + v) / 2, rotation=q, end_fill_type='NGON'); o = bpy.context.object; o.data.materials.append((blu, pan)[i % 2]); bpy.ops.object.shade_auto_smooth()
    bpy.ops.mesh.primitive_torus_add(major_radius=.325, minor_radius=.075, location=a, rotation=q, major_segments=96); bpy.context.object.data.materials.append(blu); bpy.ops.object.shade_smooth()
def torcia(c, d, parla=None):
    tm, met, lum = mat("t", srgb("#3A4152"), rough=.35, coat=.5), mat("met", srgb("#C9CFDA"), rough=.25, metal=.9), mat("lum", (1, 1, 1), emit=(1, .93, .75), estr=2.5); d = V(d).normalized(); q = d.to_track_quat('Z', 'Y').to_euler()
    for s, l, r1, r2, m in (((-.55, .9, .15, .15, tm),) if k == "torcia_sola" else ()) + ((.30, .80, .15, .15, tm), (.80, .28, .15, .27, tm), (1.0, .14, .285, .285, met)):
        bpy.ops.mesh.primitive_cone_add(vertices=96, radius1=r1, radius2=r2, depth=l, location=V(c) + d * s, rotation=q); o = bpy.context.object; o.data.materials.append(m); b = o.modifiers.new("b", 'BEVEL'); b.width = .02; b.segments = 3; bpy.ops.object.shade_auto_smooth()
s = reset(); s.render.film_transparent = True; luci(); [setattr(l.data, "energy", l.data.energy * .12) for l in bpy.data.objects if l.type == "LIGHT" and k == "finestra"]; gl = mat("g", srgb("#E08A3C"), rough=.45, coat=.35)
def scatto(w=900, h=1100 if k == "torcia_sola" else 1700, tgt=(0, 0, -.35), loc=(0, -6.2, .9), lens=62, n=64): c = camera(loc, tgt, lens=lens * 1100 / 900); c.data.sensor_fit = "HORIZONTAL"; c.data.shift_y = -(h - 1100) / 2 / w; fast(n); s.view_settings.exposure = .1; render(f"{D}/{k}.png", w, h, n)
P = []; gomito = (1.12, -5.0, -2.75)
if k == "aperta":
    capsula((0, 0, -.35), (0, .02, .12), .30, .36, P)
    for x, h, r in ((-.30, .92, .115), (-.09, 1.06, .12), (.13, 1.0, .118), (.33, .80, .105)): capsula((x * .85, .02, .25), (x * 1.28, .10, h), r * 1.12, r, P)
    capsula((-.20, -.04, -.15), (-.66, .0, .32), .15, .12, P); fondi(P, gl); manica((.03, -.12, -.62), gomito)
elif k == "indice":
    capsula((0, 0, -.30), (0, .10, .10), .32, .36, P); capsula((-.20, .25, .20), (-.26, 1.05, .78), .14, .12, P)
    for x in (.02, .20, .36): capsula((x, .22, .28), (x, .40, -.02), .14, .13, P)
    capsula((-.24, -.02, -.10), (-.34, .45, .12), .14, .12, P); fondi(P, gl); manica((.03, -.12, -.60), gomito)
elif k in ("torcia", "presa", "sacco"):
    capsula((0, -.05, -.30), (0, .05, .05), .32, .36, P)
    for x in (-.27, -.09, .10, .28): capsula((x, .18, .24), (x, .46, .02), .135, .125, P)
    capsula((-.26, -.06, -.12), (-.10 if k != "presa" else -.44, .34, -.06), .14, .125, P); fondi(P, gl); manica((.03, -.18, -.58), gomito)
    if k == "torcia": torcia((-.02, .30, .16), (-.18, .95, .62))
    if k == "sacco":
        ju, co = mat("ju", srgb("#C79A62"), rough=.9), mat("co", srgb("#7A5230"), rough=.8); J = []; capsula((0, .42, .25), (0, .44, .55), .17, .27, J); fondi(J, ju, .035); J = []; capsula((0, .40, -.1), (0, .55, -1.25), .22, .95, J); o = fondi(J, ju, .05); bpy.ops.mesh.primitive_torus_add(major_radius=.24, minor_radius=.05, location=(0, .42, .24)); bpy.context.object.data.materials.append(co)
elif k == "torcia_sola": torcia((0, 0, 0), (-.5, .3, .8))
if k != "finestra": scatto()
else:       # muro esterno con il vano della finestra, davanzale, persiane
    muro = mat("muro", srgb("#C7B7D6"), rough=.9); nt = muro.node_tree; no = nt.nodes.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value = 9; bu = nt.nodes.new("ShaderNodeBump"); bu.inputs["Strength"].default_value = .25; nt.links.new(no.outputs[0], bu.inputs["Height"]); nt.links.new(bu.outputs[0], nt.nodes["Principled BSDF"].inputs["Normal"])
    leg, pie, per = mat("leg", srgb("#F3EEF6"), rough=.45, coat=.3), mat("pie", srgb("#E9E2EE"), rough=.6), mat("per", srgb("#3E7F72"), rough=.55, coat=.2); L, A = 2.2, 3.6
    for x in (-1, 1): box("m", (x * (L + 3), .3, 0), (6, .6, 16), muro, .0001); box("st", (x * (L - .11), .04, -.1), (.22, .30, 2 * A - .2), leg, .03)
    for z in (-1, 1): box("m", (0, .3, z * (A + 3)), (2 * L, .6, 6), muro, .0001); 
    box("t", (0, .05, A - .11), (2 * L, .30, .22), leg, .03); box("dav", (0, -.22, -A - .10), (2 * L + .7, 1.0, .28), pie, .05)
    for x in (-1, 1):
        box("p", (x * (L + 1.22), -.10, .0), (2.0, .12, 2 * A), per, .04)
        for i in range(17): o = box("l", (0, 0, 0), (1.6, .10, .26), per, .03); o.rotation_euler = (.5, 0, 0); o.location = (x * (L + 1.22), -.20, -A + .5 + i * .41)
    bpy.ops.object.light_add(type='AREA', location=(-6, -9, 9)); l = bpy.context.object; l.data.energy = 520; l.data.color = (.72, .80, 1); l.data.size = 2; l.rotation_euler = V((6, 9, -9)).to_track_quat('-Z', 'Y').to_euler()
    camera((0, -14, .2), (0, 0, .2), lens=44); fast(48); render(f"{D}/finestra.png", 1500, 2500, 48)
