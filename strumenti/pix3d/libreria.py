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

if __name__ == "__main__":
    k = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
    if k == "corpo": giri("pix")
    elif k == "cappello": giri("hat")
    elif k == "matcap": matcap()
    elif k == "piatto":
        from piatti import piatto
        piatto(sys.argv[2], OUT)
