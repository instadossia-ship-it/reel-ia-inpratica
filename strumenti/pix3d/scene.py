"""Pix in 3D da film d'animazione: modello, ambiente, luci. Anteprime statiche."""
import bpy, bmesh, math, sys, json
from mathutils import Vector
import numpy as np

def bez(p0, p1, p2, p3, n=24):
    t = np.linspace(0, 1, n)[:, None]
    return (1-t)**3*p0 + 3*(1-t)**2*t*p1 + 3*(1-t)*t**2*p2 + t**3*p3

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'
    s.cycles.use_denoising = True
    s.view_settings.view_transform = 'Standard'; s.view_settings.look = 'None'; s.view_settings.exposure = 0.15
    return s

def mat(name, color, rough=0.4, coat=0.0, sss=0.0, emit=None, estr=0.0, metal=0.0, alpha=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    b.inputs["Coat Weight"].default_value = coat
    b.inputs["Subsurface Weight"].default_value = sss
    if sss: b.inputs["Subsurface Radius"].default_value = (0.3, 0.5, 0.2)
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1); b.inputs["Emission Strength"].default_value = estr
    return m

def srgb(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)

def link(o):
    bpy.context.collection.objects.link(o); return o

def revolve(name, prof, segs=72, depth=0.88):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    rings = []
    for r, z in prof:
        ring = []
        for k in range(segs):
            a = 2 * math.pi * k / segs
            ring.append(bm.verts.new((r * math.sin(a), -r * math.cos(a) * depth, z)))
        rings.append(ring)
    for i in range(len(rings) - 1):
        for k in range(segs):
            a, b = rings[i][k], rings[i][(k + 1) % segs]
            c, d = rings[i + 1][(k + 1) % segs], rings[i + 1][k]
            if a.co.xy.length < 1e-4 and b.co.xy.length < 1e-4: continue
            try: bm.faces.new((a, b, c, d))
            except ValueError: pass
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bm.to_mesh(me); bm.free()
    o = link(bpy.data.objects.new(name, me))
    for p in me.polygons: p.use_smooth = True
    o.modifiers.new("sub", 'SUBSURF').levels = 2
    o.modifiers["sub"].render_levels = 2
    return o

PIX_PROFILE = None
def pix_profile():
    segs = [((200,50),(320,50),(350,150),(350,250)), ((350,250),(350,350),(290,400),(200,400))]
    pts = np.vstack([bez(*map(np.array, s)) for s in segs])
    return [((x - 200) / 100.0, (425 - y) / 100.0) for x, y in pts]

def curve_obj(name, pts, bevel, material):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'
    sp = cu.splines.new('POLY'); sp.points.add(len(pts) - 1)
    for p, c in zip(sp.points, pts): p.co = (*c, 1)
    cu.bevel_depth = bevel; cu.bevel_resolution = 6; cu.use_fill_caps = True
    o = link(bpy.data.objects.new(name, cu)); o.data.materials.append(material); return o

def build_pix(root_loc=(0, 0, 0), expr="felice", arm_r=None, arm_l=None, tilt=0.0, look=(0.0, 0.0), point_r=None):
    """Restituisce l'oggetto vuoto radice. arm_*: punto della mano in coordinate locali."""
    root = link(bpy.data.objects.new("PixRoot", None))
    lime = mat("lime", srgb("#C4F43A"), rough=0.32, coat=0.6, sss=0.08)
    lime_d = mat("lime_d", srgb("#9CC424"), rough=0.4, coat=0.3)
    glass = mat("visor", (0.004, 0.005, 0.008), rough=0.06, coat=1.0)
    eye = mat("eye", (1, 1, 1), emit=(0.85, 0.97, 1.0), estr=6)
    mouthm = mat("mouth", srgb("#D4FF3A"), emit=srgb("#D4FF3A"), estr=5)
    prof = pix_profile()
    body = revolve("PixBody", prof); body.data.materials.append(lime); body.parent = root
    # visor = body ∩ rounded box, slightly larger
    vis = revolve("PixVisor", [(r * 1.018, z) for r, z in prof]); vis.parent = root
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, -2.0, 2.02)); box = bpy.context.object
    box.scale = (2.12, 3.0, 1.28); bpy.ops.object.transform_apply(scale=True)
    bv = box.modifiers.new("bev", 'BEVEL'); bv.width = 0.6; bv.segments = 12; bv.affect = 'EDGES'
    bpy.context.view_layer.objects.active = box; bpy.ops.object.modifier_apply(modifier="bev")
    bo = vis.modifiers.new("int", 'BOOLEAN'); bo.operation = 'INTERSECT'; bo.object = box; bo.solver = 'EXACT'
    box.hide_render = True; box.hide_viewport = True; box.parent = root
    vis.data.materials.append(glass)
    # face (emissive), sitting just in front of the visor
    fy = -1.36
    def arc(cx, cz, w, h, up=True, n=16):
        return [(cx - w / 2 + w * i / (n - 1), fy - 0.02 * math.sin(math.pi * i / (n - 1)), cz + (1 if up else -1) * h * math.sin(math.pi * i / (n - 1))) for i in range(n)]
    lx, lz = look
    if expr == "curioso":
        for ex in (-0.34, 0.34):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=0.12, location=(ex + lx, fy, 2.02 + lz)); e = bpy.context.object
            e.scale = (0.9, 0.3, 1.25); e.data.materials.append(eye); e.parent = root
        curve_obj("mouth", arc(0.05, 1.72, 0.26, 0.06, up=False), 0.032, mouthm).parent = root
    if expr == "felice":
        for ex in (-0.34, 0.34): curve_obj("eye", arc(ex, 1.98, 0.32, 0.20), 0.045, eye).parent = root
        curve_obj("mouth", arc(0, 1.72, 0.42, 0.14, up=False), 0.035, mouthm).parent = root
    elif expr == "sorpreso":
        for ex in (-0.34, 0.34):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=0.13, location=(ex, fy, 2.05)); e = bpy.context.object
            e.scale = (1, 0.3, 1.15); e.data.materials.append(eye); e.parent = root
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.09, location=(0, fy, 1.7)); m_ = bpy.context.object
        m_.scale = (1, 0.3, 1.3); m_.data.materials.append(mouthm); m_.parent = root
    # feet
    for fx in (-0.5, 0.5):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(fx, -0.15, 0.13)); f = bpy.context.object
        f.scale = (0.34, 0.42, 0.16); f.data.materials.append(lime_d); bpy.ops.object.shade_smooth(); f.parent = root
    # arms: bent tube shoulder -> elbow -> hand
    def arm(side, hand):
        sh = Vector((side * 1.38, -0.05, 1.55)); hd = Vector(hand)
        mid = (sh + hd) / 2 + Vector((side * 0.25, -0.15, -0.1))
        pts = [tuple(bez(np.array(sh), np.array(mid), np.array(mid), np.array(hd), 14)[i]) for i in range(14)]
        curve_obj("arm", pts, 0.11, lime).parent = root
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.17, location=hand); h = bpy.context.object
        h.data.materials.append(lime); bpy.ops.object.shade_smooth(); h.parent = root
    arm(1, arm_r or (1.75, -0.35, 0.95)); arm(-1, arm_l or (-1.75, -0.35, 0.95))
    if point_r:  # little pointing finger from the right hand towards a target
        hd = Vector(arm_r); dv = (Vector(point_r) - hd).normalized()
        curve_obj("finger", [tuple(hd), tuple(hd + dv * 0.32)], 0.06, lime).parent = root
    root.rotation_euler = (0, 0, tilt); root.location = root_loc
    return root

def tex_image(path, w, h, draw_fn):
    from PIL import Image, ImageDraw
    im = Image.new("RGB", (w, h), (0, 0, 0)); draw_fn(im, ImageDraw.Draw(im)); im.save(path)
    return bpy.data.images.load(path)

def emissive_panel(name, img, loc, size, rot=(math.radians(90), 0, 0), strength=3.0):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc, rotation=rot); p = bpy.context.object
    p.scale = (size[0], size[1], 1); p.name = name
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes): nt.nodes.remove(n)
    out = nt.nodes.new("ShaderNodeOutputMaterial"); em = nt.nodes.new("ShaderNodeEmission")
    tx = nt.nodes.new("ShaderNodeTexImage"); tx.image = img
    nt.links.new(tx.outputs["Color"], em.inputs["Color"]); em.inputs["Strength"].default_value = strength
    nt.links.new(em.outputs["Emission"], out.inputs["Surface"])
    p.data.materials.append(m); return p

def box(name, loc, scale, material, bevel=0.03):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.name = name
    o.scale = scale; bpy.ops.object.transform_apply(scale=True)
    b = o.modifiers.new("b", 'BEVEL'); b.width = bevel; b.segments = 3
    o.data.materials.append(material); return o

def environment(panel_draw):
    floor_m = mat("floor", srgb("#2B3550"), rough=0.55)
    wall_m = mat("wall", srgb("#1D2440"), rough=0.8)
    wood = mat("wood", srgb("#8A5A3C"), rough=0.5)
    bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, 0)); bpy.context.object.data.materials.append(floor_m)
    bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 9, 0), rotation=(math.radians(90), 0, 0)); bpy.context.object.data.materials.append(wall_m)
    # big holographic screen on the wall
    img = tex_image("/tmp/panel.png", 1200, 800, panel_draw)
    emissive_panel("screen", img, (3.4, 8.9, 5.4), (6.0, 4.0), strength=2.2)
    box("frame", (3.4, 8.95, 5.4), (6.3, 0.1, 4.3), mat("frame", (0.02, 0.02, 0.03), rough=0.3))
    # shelves with books
    shelf = mat("shelf", srgb("#3A2E2A"), rough=0.6)
    cols = ["#E8573C", "#F2B531", "#3FA7D6", "#59CD90", "#EE6352", "#FAC05E", "#7B6CF6"]
    import random; rnd = random.Random(2)
    for k, z in enumerate((2.0, 3.6)):
        box("shelf", (-5.2, 8.4, z), (3.2, 0.9, 0.12), shelf)
        x = -6.6
        while x < -3.8:
            w = rnd.uniform(0.18, 0.32); h = rnd.uniform(0.7, 1.1)
            box("book", (x + w / 2, 8.4, z + 0.06 + h / 2), (w * 0.92, 0.7, h), mat("b", srgb(rnd.choice(cols)), rough=0.6), 0.02)
            x += w
    # desk + monitor + mug on the right
    box("desk", (5.0, 3.5, 1.5), (3.6, 1.8, 0.14), wood)
    for dx in (-1.6, 1.6): box("leg", (5.0 + dx, 3.5, 0.75), (0.12, 1.5, 1.5), wood)
    mon = tex_image("/tmp/mon.png", 600, 380, lambda im, d: (d.rectangle((0, 0, 600, 380), fill=(20, 40, 60)), [d.rectangle((40, 60 + i * 50, 40 + w, 84 + i * 50), fill=c) for i, (w, c) in enumerate([(380, (212, 255, 58)), (250, (90, 200, 255)), (460, (255, 255, 255)), (300, (255, 150, 90))])]))
    emissive_panel("mon", mon, (5.0, 3.9, 2.55), (1.7, 1.08), rot=(math.radians(80), 0, math.radians(-12)), strength=2.0)
    box("monback", (5.03, 3.97, 2.55), (1.8, 0.06, 1.15), mat("mb", (0.03, 0.03, 0.04)))
    # plant on the left
    pot = mat("pot", srgb("#E07A5F"), rough=0.5); leaf = mat("leaf", srgb("#3BA55C"), rough=0.5, sss=0.1)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.55, depth=1.0, location=(-4.3, 2.8, 0.5)); bpy.context.object.data.materials.append(pot)
    for k in range(9):
        a = k * 2.4; bpy.ops.mesh.primitive_uv_sphere_add(radius=0.5, location=(-4.3 + 0.5 * math.cos(a), 2.8 + 0.5 * math.sin(a), 1.4 + 0.25 * (k % 3)))
        o = bpy.context.object; o.scale = (0.6, 0.6, 1.2); o.data.materials.append(leaf); bpy.ops.object.shade_smooth()
    # round rug and a warm desk lamp glow
    bpy.ops.mesh.primitive_cylinder_add(radius=3.2, depth=0.04, location=(0, 0.6, 0.02)); bpy.context.object.data.materials.append(mat("rug", srgb("#6C4AB6"), rough=0.9))
    bpy.ops.mesh.primitive_cylinder_add(radius=2.4, depth=0.05, location=(0, 0.6, 0.02)); bpy.context.object.data.materials.append(mat("rug2", srgb("#8D72E1"), rough=0.9))
    bpy.ops.object.light_add(type='POINT', location=(6.2, 3.2, 2.6)); l = bpy.context.object; l.data.energy = 250; l.data.color = (1.0, 0.7, 0.4); l.data.shadow_soft_size = 0.4
    bpy.ops.object.light_add(type='AREA', location=(-2, 6, 9), rotation=(math.radians(-30), 0, 0)); l = bpy.context.object; l.data.energy = 900; l.data.color = (0.45, 0.35, 1.0); l.data.size = 8
    # floating glowing particles
    dot = mat("dot", (1, 1, 1), emit=srgb("#D4FF3A"), estr=8)
    for k in range(18):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.04 + 0.03 * (k % 3), location=(rnd.uniform(-5, 6), rnd.uniform(1, 8), rnd.uniform(1.5, 8)))
        bpy.context.object.data.materials.append(dot)

def lights():
    def area(loc, rot, energy, color, size):
        bpy.ops.object.light_add(type='AREA', location=loc, rotation=rot); l = bpy.context.object
        l.data.energy = energy; l.data.color = color; l.data.size = size; return l
    area((-5, -6, 7), (math.radians(55), 0, math.radians(-40)), 1800, (1.0, 0.86, 0.7), 4)     # key, warm
    area((5, 4, 6), (math.radians(-60), 0, math.radians(140)), 1400, (0.55, 0.75, 1.0), 2.5)   # rim, cool
    area((3, -8, 3), (math.radians(80), 0, math.radians(20)), 300, (0.8, 0.9, 1.0), 6)        # fill
    w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True
    w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.02, 0.025, 0.05, 1)
    w.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.6

def camera(loc, target, lens=40, focus=None, fstop=2.2):
    bpy.ops.object.camera_add(location=loc); c = bpy.context.object
    d = Vector(target) - Vector(loc); c.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    c.data.lens = lens
    if focus is not None:
        c.data.dof.use_dof = True; c.data.dof.focus_distance = focus; c.data.dof.aperture_fstop = fstop
    bpy.context.scene.camera = c; return c

def render(path, w=720, h=1280, samples=48):
    s = bpy.context.scene; s.render.resolution_x = w; s.render.resolution_y = h
    s.cycles.samples = samples; s.render.filepath = path; s.render.image_settings.file_format = 'PNG'
    bpy.ops.render.render(write_still=True)
