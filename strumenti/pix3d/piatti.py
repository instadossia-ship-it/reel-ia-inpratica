"""Sfondi 3D fermi 1080x1920 con uno schermo (o una finestra) frontale su cui il montaggio disegna gli schemi.
Camera orizzontale con decentramento: lo schermo resta un rettangolo dritto, coordinate in <nome>.json.
Nomi: studio_viola studio_blu finestra_notte finestra_tramonto (aggiungerne altri in STILI)."""
import json, math, random
from scene import *
F, CY, HC, DIST = 1792.0, 1112.0, 3.5, 14.0      # focale in pixel, orizzonte, altezza e distanza camera
STILI = {
 "studio_viola": dict(tipo="schermo", muro="#2A2050", pav="#352A63", tapp=("#6C4AB6", "#8D72E1"), neon="#B98CFF", fredda=(.45, .35, 1.0), schermo=(16, 30, 62)),
 "studio_blu": dict(tipo="schermo", muro="#12304A", pav="#1B3E58", tapp=("#1F7A8C", "#3FB8C4"), neon="#5AE0FF", fredda=(.25, .6, 1.0), schermo=(12, 26, 46)),
 "finestra_notte": dict(tipo="finestra", muro="#3A2850", pav="#4A3140", tapp=("#8E3B5E", "#C2567E"), neon="#FFC46B", fredda=(.4, .45, 1.0), schermo=(14, 20, 52)),
 "finestra_tramonto": dict(tipo="finestra", muro="#5A3A46", pav="#6B4438", tapp=("#C2703D", "#E39A5B"), neon="#FFD28A", fredda=(1.0, .5, .35), schermo=(120, 70, 90)),
}
def px(x, y, z): d = DIST + y; return 540 + F * x / d, CY + F * (HC - z) / d

def piatto(nome, out):
    import os
    from libreria import fast
    S = STILI[nome]; s = reset(); rnd = random.Random(nome)
    lights()
    M = lambda n, h, r=.5, **k: mat(n, srgb(h), rough=r, **k)
    bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 0, 0)); bpy.context.object.data.materials.append(M("floor", S["pav"], .32, coat=.3))
    bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 9, 0), rotation=(math.radians(90), 0, 0)); bpy.context.object.data.materials.append(M("wall", S["muro"], .85))
    box("batt", (0, 8.93, .22), (40, .12, .44), M("batt", S["pav"], .5), .04)
    win = S["tipo"] == "finestra"
    w, h, zc = (11.4, 7.0, 6.45)
    r, g, b = S["schermo"]; img = tex_image("/tmp/sch_%s.png" % nome, 64, 64, lambda im, d: d.rectangle((0, 0, 64, 64), fill=(r, g, b)))
    emissive_panel("screen", img, (0, 8.80, zc), (w, h), strength=3.0)
    fr = M("frame", "#F0E3D2" if win else "#15161C", .4 if win else .25, coat=.5)
    for sx in (-1, 1): box("f", (sx * (w / 2 + .12), 8.78, zc), (.28, .3, h + .5), fr, .08)
    for sz in (-1, 1): box("f", (0, 8.78, zc + sz * (h / 2 + .12)), (w + .5, .3, .28), fr, .08)
    neon = mat("neon", (1, 1, 1), emit=srgb(S["neon"]), estr=2.2)
    if win:
        box("davanzale", (0, 8.45, zc - h / 2 - .3), (w + 1.2, 1.0, .2), fr, .06)
        tenda = M("tenda", S["tapp"][0], .8)
        for sx in (-1, 1):
            for k in range(5): 
                bpy.ops.mesh.primitive_cylinder_add(radius=.26, depth=9.5, location=(sx * (w / 2 + .1 + k * .34), 8.35 + .12 * (k % 2), 5.9)); o = bpy.context.object; o.data.materials.append(tenda); bpy.ops.object.shade_smooth()
    else:
        for sz in (-1, 1): box("n", (0, 8.86, zc + sz * (h / 2 + .42)), (w + .9, .06, .07), neon, .02)
        for sx in (-1, 1): box("n", (sx * (w / 2 + .42), 8.86, zc), (.07, .06, h + .9), neon, .02)
    # mobile basso con libri e oggetti, ai lati (al centro sta Pix)
    legno = M("legno", "#8A5A3C", .45, coat=.3); cols = ["#E8573C", "#F2B531", "#3FA7D6", "#59CD90", "#EE6352", "#FAC05E", "#7B6CF6"]
    for sx in (-1, 1):
        box("mob", (sx * 4.9, 7.6, .75), (4.0, 1.3, 1.5), legno, .06)
        for k in (-1, 1): box("anta", (sx * 4.9 + k * .98, 6.92, .75), (1.8, .06, 1.25), M("anta", "#A06B47", .45), .05)
        x = sx * 4.9 - 1.8
        for _ in range(6):
            q = rnd.uniform(.16, .28); hh = rnd.uniform(.6, .95); box("libro", (x + q / 2, 7.6, 1.5 + hh / 2), (q * .92, .7, hh), M("b", rnd.choice(cols), .6), .02); x += q
    # pianta a sinistra
    pot, leaf = M("pot", "#E07A5F"), M("leaf", "#3BA55C", .45, sss=.1)
    bpy.ops.mesh.primitive_cone_add(radius1=.42, radius2=.6, depth=1.0, location=(-4.9, 3.2, .5), vertices=48); bpy.context.object.data.materials.append(pot); bpy.ops.object.shade_smooth()
    for k in range(13):
        a = k * 2.4; t = .35 + .5 * (k % 4) / 3
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(-4.9 + .55 * math.cos(a) * (1.2 - t), 3.2 + .5 * math.sin(a), 1.35 + 1.15 * t)); o = bpy.context.object
        o.scale = (.17, .07, .62); o.rotation_euler = (math.sin(a) * -.6, math.cos(a) * .7, a); o.data.materials.append(leaf); bpy.ops.object.shade_smooth()
    # lampada calda a destra, su un tavolino
    bpy.ops.mesh.primitive_cylinder_add(radius=.85, depth=.12, location=(4.35, 3.4, 1.3), vertices=64); bpy.context.object.data.materials.append(legno)
    bpy.ops.mesh.primitive_cylinder_add(radius=.09, depth=1.3, location=(4.35, 3.4, .65)); bpy.context.object.data.materials.append(legno)
    bpy.ops.mesh.primitive_cylinder_add(radius=.05, depth=.7, location=(4.35, 3.4, 1.7)); bpy.context.object.data.materials.append(M("ott", "#FFD23C", .3, metal=.8))
    bpy.ops.mesh.primitive_cone_add(radius1=.55, radius2=.32, depth=.65, location=(4.35, 3.4, 2.25), vertices=64); o = bpy.context.object; o.data.materials.append(mat("para", srgb("#FFE2B0"), rough=.8, emit=(1, .62, .28), estr=2.2)); bpy.ops.object.shade_smooth()
    bpy.ops.object.light_add(type='POINT', location=(4.1, 2.7, 2.4)); l = bpy.context.object; l.data.energy = 200; l.data.color = (1, .66, .35); l.data.shadow_soft_size = .4; l.visible_glossy = False
    bpy.ops.object.light_add(type='AREA', location=(0, 3, 11.5), rotation=(math.radians(15), 0, 0)); l = bpy.context.object; l.data.energy = 900; l.data.color = S["fredda"]; l.data.size = 9
    # tappeto tondo sotto Pix
    for r_, hh, c in ((3.3, .04, 0), (2.5, .06, 1)):
        bpy.ops.mesh.primitive_cylinder_add(radius=r_, depth=hh, location=(0, .5, hh / 2), vertices=128); bpy.context.object.data.materials.append(M("t%d" % c, S["tapp"][c], .95))
    c = camera((0, -DIST, HC), (0, 0, HC), lens=36 * F / 1920, focus=DIST + .5, fstop=2.8); c.data.sensor_fit = 'VERTICAL'; c.data.sensor_height = 36; c.data.shift_y = (CY - 960) / 1920
    Q = int(os.environ.get("Q", 48)); R = float(os.environ.get("RID", 1)); fast(Q); render(f"{out}/plates/{nome}.png", int(1080 * R), int(1920 * R), Q)
    x0, y0 = px(-w / 2, 8.80, zc + h / 2); x1, y1 = px(w / 2, 8.80, zc - h / 2)
    json.dump(dict(schermo=[round(v) for v in (x0, y0, x1, y1)], tipo=S["tipo"], px_unit=F / DIST, terra=round(CY + F * HC / DIST)), open(f"{out}/plates/{nome}.json", "w"))
