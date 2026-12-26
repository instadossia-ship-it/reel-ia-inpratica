"""Pre-rendering della libreria 3D di Pix (si fa UNA volta; ogni settimana il montaggio usa questi file).
uso: python3 libreria.py corpo|cappello|matcap|piatto <nome> [cartella]
- corpo: Pix senza braccia e senza faccia, girato da -60 a +60 gradi (passo 3), sfondo trasparente
- cappello: solo il cappellino da festa, stesse angolazioni
- matcap: sfera lime usata per ombreggiare braccia e mani nel montaggio
- piatto <nome>: sfondo fermo 1080x1920"""
import sys, os, math, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scene import *
OUT = os.environ.get("LIB3D", "/home/claude/lib3d")
CAM, TGT, LENS, SW, SH = (0, -11.5, 3.0), (0, 0, 2.25), 80, 900, 1040

def fast(n):
    s = bpy.context.scene; c = s.cycles
    c.max_bounces = 4; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.caustics_reflective = False; c.caustics_refractive = False
    c.use_adaptive_sampling = True; c.adaptive_threshold = 0.06; c.seed = 3; s.render.use_persistent_data = True
    s.cycles.samples = n
    s.view_settings.exposure = -0.05   # lime meno giallo
    for l in bpy.data.objects:         # niente riquadro grigio riflesso sulla visiera
        if l.type == 'LIGHT' and abs(l.data.energy - 300) < 1: l.visible_glossy = False

def pix_nudo():
    root = build_pix((0, 0, 0), "nessuna")
    for o in list(bpy.data.objects):
        if o.name.startswith("arm") or (o.name.startswith("Sphere") and o.parent == root and o.location.z > 0.5):
            bpy.data.objects.remove(o, do_unlink=True)
    return root

def stanza_invisibile():
    before = set(bpy.data.objects)
    environment(lambda im, d: d.rectangle((0, 0, 1200, 800), fill=(20, 50, 90)))
    for o in set(bpy.data.objects) - before:
        if o.type == 'MESH': o.visible_camera = False

def giri(kind):
    s = reset(); lights(); stanza_invisibile(); root = pix_nudo(); s.render.film_transparent = True
    if kind == "hat":
        for o in bpy.data.objects:
            if o.parent == root: o.is_holdout = True
        party = mat("party", srgb("#FF5A8A"), rough=0.4, coat=0.5); gold = mat("gold", srgb("#FFD23C"), rough=0.5)
        hat = link(bpy.data.objects.new("Hat", None))
        bpy.ops.mesh.primitive_cone_add(vertices=64, radius1=0.46, radius2=0.02, depth=1.05, location=(0, 0, 0.5)); c = bpy.context.object
        c.data.materials.append(party); bpy.ops.object.shade_smooth(); c.parent = hat
        for z, r in ((0.02, 0.45), (0.36, 0.30), (0.66, 0.17)):
            bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=0.045, location=(0, 0, z), major_segments=64); b = bpy.context.object
            b.data.materials.append(gold); bpy.ops.object.shade_smooth(); b.parent = hat
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.15, location=(0, 0, 1.06)); p = bpy.context.object
        p.data.materials.append(gold); bpy.ops.object.shade_smooth(); p.parent = hat
        hat.location = (0.30, -0.12, 3.60); hat.rotation_euler = (0, math.radians(14), 0); hat.parent = root
    camera(CAM, TGT, lens=LENS); fast(40)
    for y in sorted(range(-60, 61, 3), key=lambda v: (v % 15 != 0, abs(v))):
        p = f"{OUT}/{'pix' if kind == 'pix' else 'hat'}/{y:+03d}.png"
        if os.path.exists(p): continue
        root.rotation_euler = (0, 0, math.radians(y)); t = time.time()
        render(p, SW, SH, 20); print(y, round(time.time() - t, 1), flush=True)

def matcap():
    s = reset(); lights(); stanza_invisibile(); s.render.film_transparent = True
    lime = mat("lime", srgb("#C4F43A"), rough=0.32, coat=0.6, sss=0.08)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=1, location=(0, 0, 2.25)); o = bpy.context.object
    o.data.materials.append(lime); bpy.ops.object.shade_smooth()
    c = camera((0, -11.5, 2.25), (0, 0, 2.25)); c.data.type = 'ORTHO'; c.data.ortho_scale = 2.0; fast(96)
    render(f"{OUT}/matcap.png", 256, 256, 96)

def sparacoriandoli():
    """sprite del party popper, dritto: base in basso al centro, 1 unita' = 300 px"""
    s = reset(); lights(); stanza_invisibile(); s.render.film_transparent = True
    gold = mat("gold", srgb("#FFC83C"), rough=.3, metal=.6); pink = mat("pink", srgb("#FF5A8A"), rough=.35, coat=.5)
    bpy.ops.mesh.primitive_cone_add(vertices=96, radius1=.08, radius2=.24, depth=.9, location=(0, 0, .45)); bpy.context.object.data.materials.append(gold); bpy.ops.object.shade_auto_smooth()
    for z, r, t in ((.28, .135, .032), (.55, .18, .035), (.9, .24, .034)):
        bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=t, location=(0, 0, z), major_segments=96); bpy.context.object.data.materials.append(pink); bpy.ops.object.shade_smooth()
    c = camera((0, -11.5, .5), (0, 0, .5)); c.data.type = 'ORTHO'; c.data.ortho_scale = 1.2; fast(64); render(f"{OUT}/popper.png", 360, 360, 64)

def bilanciere():
    """sprite del bilanciere: centro al centro dell'immagine 1240x300, 1 unita' = 200 px"""
    s = reset(); lights(); stanza_invisibile(); s.render.film_transparent = True
    acc = mat("acc", srgb("#C9CFDA"), rough=.28, metal=.9); ros = mat("ros", srgb("#FF5A6E"), rough=.4, coat=.5); blu = mat("blu", srgb("#4C8DFF"), rough=.4, coat=.5)
    def cil(x, r, h, m):
        bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=(x, 0, 0), rotation=(0, math.radians(90), 0), vertices=96); o = bpy.context.object; o.data.materials.append(m)
        b = o.modifiers.new("b", 'BEVEL'); b.width = min(.06, h * .3); b.segments = 4; bpy.ops.object.shade_auto_smooth()
    cil(0, .065, 5.7, acc)
    for l in (-1, 1): cil(l * 2.12, .60, .26, ros); cil(l * 2.42, .46, .22, blu); cil(l * 2.62, .13, .12, acc)
    for o in bpy.data.objects:
        if o.type == 'MESH' and o.visible_camera: o.location.z += 2.25
    c = camera((0, -11.5, 2.75), (0, 0, 2.25)); c.data.type = 'ORTHO'; c.data.ortho_scale = 6.2; fast(64); render(f"{OUT}/bilanciere.png", 1240, 300, 64)

if __name__ == "__main__":
    k = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
    if k == "corpo": giri("pix")
    elif k == "cappello": giri("hat")
    elif k == "matcap": matcap()
    elif k == "popper": sparacoriandoli()
    elif k == "bilanciere": bilanciere()
    elif k == "piatto":
        from piatti import piatto
        piatto(sys.argv[2], OUT)
