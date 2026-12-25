"""Parte 3D della storia di mezzanotte: Pix appena trasformato atterra, si guarda, salta di gioia e saluta.
Rende i fotogrammi PNG 540x960 in /home/claude/pix3d/cap3d/ (riprende da dove era arrivato)."""
import sys, math, os, time
sys.path.insert(0, "/home/claude/pix3d")
from scene import *
from PIL import Image, ImageDraw, ImageFont

FPS, DUR = 30, 10.4
OUT = "/home/claude/pix3d/cap3d"; os.makedirs(OUT, exist_ok=True)
clamp = lambda x: max(0.0, min(1.0, x))
prog = lambda t, a, d: clamp((t - a) / d)
eo = lambda p: 1 - (1 - p) ** 3
eio = lambda p: 4 * p ** 3 if p < .5 else 1 - (-2 * p + 2) ** 3 / 2
def settle(t, stop, amp, freq=2.5, damp=5):
    return 0 if t < stop else amp * math.exp(-damp * (t - stop)) * math.sin(2 * math.pi * freq * (t - stop))

# ---------- fireworks texture for the wall screen ----------
import random
FW = [(random.Random(k).uniform(150, 1050), random.Random(k + 99).uniform(150, 450), 0.35 + k * 0.55,
       [(255, 90, 90), (255, 210, 60), (90, 200, 255), (212, 255, 58), (255, 140, 220)][k % 5]) for k in range(20)]
def fireworks(t, path):
    im = Image.new("RGB", (1200, 800), (8, 12, 34)); d = ImageDraw.Draw(im)
    rnd = random.Random(7)
    for _ in range(90):
        x, y = rnd.uniform(0, 1200), rnd.uniform(0, 560); d.point((x, y), fill=(200, 210, 255))
    d.polygon([(0, 800), (0, 600)] + [(x, 600 - (x * 37 % 160)) for x in range(0, 1201, 60)] + [(1200, 800)], fill=(14, 18, 40))
    for x, y, t0, col in FW:
        a = t - t0
        if 0 <= a < 1.6:
            r = 220 * eo(min(1, a / 0.9)); fade = max(0, 1 - a / 1.6)
            c = tuple(int(v * fade + 8 * (1 - fade)) for v in col)
            for k in range(28):
                ang = k * 2 * math.pi / 28
                x1, y1 = x + r * math.cos(ang), y + r * math.sin(ang) + 40 * a * a
                d.line([(x + 0.7 * r * math.cos(ang), y + 0.7 * r * math.sin(ang) + 40 * a * a), (x1, y1)], fill=c, width=6)
                d.ellipse((x1 - 6, y1 - 6, x1 + 6, y1 + 6), fill=c)
    f = ImageFont.truetype("/home/claude/fonts/Nunito.ttf", 200); f.set_variation_by_axes([900])
    s = "2027"; w = d.textlength(s, font=f); d.text(((1200 - w) / 2, 520), s, font=f, fill=(255, 230, 120))
    im.save(path)

reset(); lights()
def panel(im, d): pass
environment(lambda im, d: d.rectangle((0, 0, 1200, 800), fill=(8, 12, 34)))
scr = bpy.data.objects["screen"]
tex_node = [n for n in scr.data.materials[0].node_tree.nodes if n.type == "TEX_IMAGE"][0]
fireworks(0, "/tmp/fw.png"); fw_img = bpy.data.images.load("/tmp/fw.png"); tex_node.image = fw_img
scr.data.materials[0].node_tree.nodes["Emission"].inputs["Strength"].default_value = 2.6

# ---------- Pix with animatable parts ----------
root = build_pix((0, 0, 0), "felice", arm_r=(1.75, -0.35, 0.95), arm_l=(-1.75, -0.35, 0.95))
arms = [o for o in bpy.data.objects if o.name.startswith("arm")]
hands = [o for o in bpy.data.objects if o.type == 'MESH' and o.parent == root and o.name.startswith("Sphere") and o.location.z > 0.5]
# sort: right side first
arms.sort(key=lambda o: -o.data.splines[0].points[0].co.x)
hands.sort(key=lambda o: -o.location.x)
eyes_happy = [o for o in bpy.data.objects if o.name.startswith(("eye", "mouth"))]
eye_m = bpy.data.materials["eye"]; mouth_m = bpy.data.materials["mouth"]
# surprised + closed sets
fy = -1.36
sur = []
for ex in (-0.34, 0.34):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.13, location=(ex, fy, 2.05)); e = bpy.context.object
    e.scale = (1, 0.3, 1.15); e.data.materials.append(eye_m); e.parent = root; sur.append(e)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.09, location=(0, fy, 1.7)); m_ = bpy.context.object
m_.scale = (1, 0.3, 1.3); m_.data.materials.append(mouth_m); m_.parent = root; sur.append(m_)
closed = [curve_obj("cl", [(ex - 0.16 + 0.32 * i / 5, fy - 0.02, 2.0) for i in range(6)], 0.04, eye_m) for ex in (-0.34, 0.34)]
for c in closed: c.parent = root
party = mat("party", srgb("#FF5A8A"), rough=0.4, coat=0.5)
bpy.ops.mesh.primitive_cone_add(radius1=0.42, radius2=0.0, depth=1.0, location=(0.35, -0.15, 3.85), rotation=(0, math.radians(18), 0))
hat = bpy.context.object; hat.data.materials.append(party); hat.parent = root
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.13, location=(0.52, -0.15, 4.33)); pom = bpy.context.object
pom.data.materials.append(mat("pom", srgb("#FFD23C"), rough=0.5)); pom.parent = root

def set_arm(i, side, hand):
    sh = Vector((side * 1.38, -0.05, 1.55)); hd = Vector(hand)
    mid = (sh + hd) / 2 + Vector((side * 0.25, -0.15, -0.1))
    pts = bez(np.array(sh), np.array(mid), np.array(mid), np.array(hd), 14)
    for p, c in zip(arms[i].data.splines[0].points, pts): p.co = (*c, 1)
    hands[i].location = hand

def show(group, on):
    for o in group: o.hide_render = not on

cam = camera((0.3, -11.5, 3.6), (0, 1.5, 2.9), lens=36, focus=11.2, fstop=2.2)
cam0 = Vector(cam.location)
s = bpy.context.scene; c = s.cycles
c.max_bounces = 4; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.caustics_reflective = False; c.caustics_refractive = False
c.use_adaptive_sampling = True; c.adaptive_threshold = 0.05; c.seed = 3
s.render.use_persistent_data = True

def pose(t):
    """Restituisce (z, squash, rot, arm_r, arm_l, expr)."""
    z, sq, rot = 0.0, 1.0, 0.0
    # landing from the transformation (falls 0-0.25)
    if t < 0.25: z = 1.2 * (1 - (t / 0.25) ** 2)
    if 0.25 <= t < 0.6: sq = 1 - 0.16 * math.exp(-9 * (t - 0.25)) * math.cos(14 * (t - 0.25))
    # looks at own hands, turning a bit
    rot = math.radians(14) * eio(prog(t, 0.6, 0.4)) - math.radians(14) * eio(prog(t, 1.2, 0.3))
    # crouch (anticipation) 1.45-1.65, jump 1.65-2.25, land with squash
    if 1.45 <= t < 1.65: sq = 1 - 0.12 * math.sin(math.pi * prog(t, 1.45, 0.2) / 2)
    if 1.65 <= t < 2.25: k = prog(t, 1.65, 0.6); z = 1.3 * 4 * k * (1 - k); sq = 1 + 0.08 * (1 - abs(2 * k - 1))
    if t >= 2.25: sq = 1 - 0.14 * math.exp(-8 * (t - 2.25)) * math.cos(13 * (t - 2.25))
    if t >= 2.9: z = 0.25 * abs(math.sin((t - 2.9) * 5.2)) * clamp((t - 2.9) / 0.3)  # happy little bounces
    # arms
    down_r, down_l = Vector((1.75, -0.35, 0.95)), Vector((-1.75, -0.35, 0.95))
    look_r, look_l = Vector((0.85, -1.4, 1.75)), Vector((-0.85, -1.4, 1.75))
    up_r, up_l = Vector((1.95, -0.3, 3.35)), Vector((-1.95, -0.3, 3.35))
    k1 = eio(prog(t, 0.55, 0.35)) - eio(prog(t, 1.25, 0.25))
    ar = down_r.lerp(look_r, k1); al = down_l.lerp(look_l, k1)
    k2 = eio(prog(t, 1.6, 0.18))
    ar = ar.lerp(up_r, k2); al = al.lerp(up_l, k2)
    if t > 2.25:  # follow-through on landing
        ar.z += settle(t, 2.25, -0.35, 2.2, 4); al.z += settle(t, 2.25, -0.35, 2.2, 4)
    if t > 2.7:  # right arm waves, left lowers
        kk = eio(prog(t, 2.7, 0.3)); al = al.lerp(down_l, kk)
        ar = ar + Vector((0.35 * math.sin((t - 2.7) * 9) * kk, 0, 0))
    if t < 0.6: expr = "sorpreso"
    elif t < 1.35: expr = "sorpreso" if t < 0.95 else "felice"
    else: expr = "felice"
    if 3.55 < t < 3.65: expr = "chiusi"
    return z, sq, rot, tuple(ar), tuple(al), expr


# ================= scenetta di festa (4.4 s -> 10.4 s) =================
he_eyes = sorted([o for o in eyes_happy if o.name.startswith("eye")], key=lambda o: o.data.splines[0].points[0].co.x)
he_mouth = [o for o in eyes_happy if o.name.startswith("mouth")]
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.13, location=(0, fy, 1.68)); laugh = bpy.context.object
laugh.scale = (1.75, 0.3, 1.05); laugh.data.materials.append(mouth_m); laugh.parent = root
squeeze = [curve_obj("sq", [(ex - sg * 0.15, fy - 0.02, 2.1), (ex + sg * 0.12, fy - 0.02, 1.99), (ex - sg * 0.15, fy - 0.02, 1.88)], 0.045, eye_m) for ex, sg in ((-0.34, 1), (0.34, -1))]
smouth = curve_obj("sm", [(-0.12 + 0.24 * i / 6, fy - 0.02, 1.7 + 0.025 * (-1) ** i) for i in range(7)], 0.03, mouth_m)
for o in squeeze + [smouth]: o.parent = root
# party popper: origin at the bottom, along +z
gold = mat("gold", srgb("#FFC83C"), rough=0.3, metal=0.7)
pinkb = mat("pinkb", srgb("#FF5A8A"), rough=0.4, coat=0.5)
bpy.ops.mesh.primitive_cone_add(radius1=0.08, radius2=0.24, depth=0.9, location=(0, 0, 0.45)); pc = bpy.context.object
pc.data.materials.append(gold)
bpy.ops.mesh.primitive_torus_add(major_radius=0.17, minor_radius=0.035, location=(0, 0, 0.55)); band = bpy.context.object
band.scale = (1, 1, 1); band.data.materials.append(pinkb)
bpy.ops.mesh.primitive_torus_add(major_radius=0.235, minor_radius=0.03, location=(0, 0, 0.9)); rim = bpy.context.object
rim.data.materials.append(pinkb)
bpy.ops.object.empty_add(location=(0, 0, 0)); popper = bpy.context.object
for o in (pc, band, rim): o.parent = popper
popper.parent = root
pop_parts = [pc, band, rim]
# confetti (world space)
CCOL = ["#FF5A8A", "#FFD23C", "#5AC8FF", "#D4FF3A", "#B98CFF", "#FF8A3C"]
cmats = [mat("conf%d" % k, srgb(c), rough=0.5, emit=srgb(c), estr=0.6) for k, c in enumerate(CCOL)]
conf = []
rc = random.Random(11)
for k in range(230):
    bpy.ops.mesh.primitive_plane_add(size=0.13); p = bpy.context.object
    p.scale = (1, rc.uniform(0.45, 0.8), 1); p.data.materials.append(cmats[k % 6]); p.hide_render = True
    conf.append((p, rc.uniform(5.5, 11.0), rc.uniform(0, 2 * math.pi), rc.uniform(0, 0.42), [rc.uniform(-12, 12) for _ in range(3)], rc.uniform(0, 6.28)))

def keys(t, ks):
    if t <= ks[0][0]: return Vector(ks[0][1])
    for (t0, a), (t1, b) in zip(ks, ks[1:]):
        if t < t1: return Vector(a).lerp(Vector(b), eio((t - t0) / (t1 - t0)))
    return Vector(ks[-1][1])

POP_DIR = Vector((-0.35, -0.45, 1)).normalized()
HID_DIR = Vector((0.0, 0.35, -1)).normalized()
PRES = Vector((1.25, -1.15, 2.55))
def pop_dir(t):
    return HID_DIR.lerp(POP_DIR, eio(prog(t, 5.15, 0.4))).normalized()
def recoil(t, t0, k=14):
    return 0.0 if t < t0 else (t - t0) * k * math.exp(1 - (t - t0) * k)  # peak 1 at 1/k

def pose2(t):
    down_r, down_l = Vector((1.75, -0.35, 0.95)), Vector((-1.75, -0.35, 0.95))
    up_r = Vector((1.95, -0.3, 3.35))
    fade = 1 - eio(prog(t, 4.4, 0.45))
    z = 0.25 * abs(math.sin((t - 2.9) * 5.2)) * fade
    sq, rot, tilt = 1.0, 0.0, 0.0
    wave = up_r + Vector((0.35 * math.sin((t - 2.7) * 9) * fade, 0, 0))
    tr = keys(t, [(4.4, down_r), (4.75, (1.6, 0.3, 1.2)), (5.05, (0.95, 1.15, 1.45)), (5.15, (0.95, 1.15, 1.45)),
                  (5.55, PRES), (6.35, PRES), (6.55, (1.6, -0.6, 2.0)), (6.75, (2.15, -0.7, 3.45)), (7.0, (2.0, -0.5, 3.3))])
    ar = wave.lerp(tr, eio(prog(t, 4.4, 0.4)))
    ar += Vector((0.12, 0.3, -0.3)) * recoil(t, 6.0)
    d = pop_dir(t)
    string = PRES - POP_DIR * 0.25 - POP_DIR * 0.2
    tl = keys(t, [(4.4, down_l), (4.85, (-1.6, -0.6, 1.25)), (5.6, (-1.6, -0.6, 1.25)), (5.9, string), (6.0, string),
                  (6.08, string + Vector((0, 0.1, -0.6))), (6.45, (-1.25, -0.95, 1.3)), (7.0, (-1.3, -1.0, 1.4))])
    al = tl
    rot = math.radians(-12) * eio(prog(t, 4.6, 0.4)) * (1 - eio(prog(t, 5.3, 0.3)))
    if 5.6 <= t < 6.0: sq = 1 - 0.07 * eio(prog(t, 5.6, 0.3))
    if t >= 6.0:
        sq = 1 - 0.07 * (1 - eio(prog(t, 6.0, 0.06))) + 0.1 * math.exp(-7 * (t - 6.0)) * math.sin(15 * (t - 6.0))
        rot = math.radians(6) * recoil(t, 6.0, 9)
        z = 0.22 * recoil(t, 6.0, 8)
    # laughing shake 6.35-6.9
    if 6.35 <= t < 6.9: tilt = math.radians(5) * math.sin((t - 6.35) * 28) * (1 - prog(t, 6.35, 0.55))
    # ---- dance 6.9-8.9
    if t >= 6.85:
        ph = (t - 6.9) / 0.5; amp = eio(prog(t, 6.85, 0.35)) * (1 - eio(prog(t, 8.65, 0.3)))
        si = math.sin(math.pi * ph)
        x = 0.45 * si * amp
        tilt = math.radians(11) * si * amp
        rot = math.radians(9) * math.sin(math.pi * ph + 0.6) * amp
        z = 0.18 * abs(si) * amp
        sq = 1 - 0.07 * (1 - abs(si)) ** 6 * amp
        sg = (math.tanh(3 * si) + 1) / 2
        dr = Vector((1.3, -1.0, 1.4)).lerp(Vector((2.0, -0.5, 3.4)), sg)
        dl = Vector((-1.3, -1.0, 1.4)).lerp(Vector((-2.0, -0.5, 3.4)), 1 - sg)
        k = eio(prog(t, 6.85, 0.35))
        ar = ar.lerp(dr, k); al = al.lerp(dl, k)
    else: x = 0.0
    # ---- final ta-daa 8.9-10.4
    if t >= 8.85:
        k = eio(prog(t, 8.85, 0.35))
        ar = ar.lerp(Vector((2.15, -0.6, 2.75)), k); al = al.lerp(Vector((-2.15, -0.6, 2.75)), k)
        if 8.85 <= t < 9.0: sq = 1 - 0.1 * math.sin(math.pi / 2 * prog(t, 8.85, 0.15))
        if 9.0 <= t < 9.4: kk = prog(t, 9.0, 0.4); z = 0.6 * 4 * kk * (1 - kk); sq = 1 + 0.06 * (1 - abs(2 * kk - 1))
        if t >= 9.4:
            z = 0.0; sq = 1 - 0.13 * math.exp(-8 * (t - 9.4)) * math.cos(13 * (t - 9.4)) + 0.012 * math.sin((t - 9.4) * 4)
            ar.z += settle(t, 9.4, -0.3, 2.2, 4); al.z += settle(t, 9.4, -0.3, 2.2, 4)
        tilt += math.radians(7) * (eio(prog(t, 9.7, 0.2)) - eio(prog(t, 10.1, 0.2)))
    # expressions
    if t < 5.35: expr = "felice"
    elif t < 5.6: expr = "occhiolino"
    elif t < 6.0: expr = "strizza"
    elif t < 6.32: expr = "sorpreso"
    elif t < 6.95: expr = "ride"
    elif 7.45 <= t < 7.95: expr = "ride"
    elif 8.2 <= t < 8.55: expr = "occhiolino"
    elif 8.9 <= t < 9.6: expr = "ride"
    elif 9.75 <= t < 10.1: expr = "occhiolino"
    else: expr = "felice"
    if 4.95 < t < 5.05 or 7.2 < t < 7.28: expr = "chiusi"
    # popper
    pop = None
    if 5.05 <= t < 6.75:
        pop = (ar - d * 0.25, d)
    elif 6.75 <= t < 7.7:
        dt = t - 6.75; d0 = POP_DIR.lerp(Vector((0.6, -0.2, 1)).normalized(), 0.5).normalized()
        rel = Vector((2.15, -0.7, 3.45)) - d0 * 0.25
        pos = rel + Vector((5.5, -1.0, 4.5)) * dt + Vector((0, 0, -6)) * dt * dt
        ang = dt * 14; dd = Vector((math.sin(ang), 0, math.cos(ang)))
        pop = (pos, dd)
    return z, x, sq, rot, tilt, tuple(ar), tuple(al), expr, pop

def apply_face(expr):
    show(he_eyes, expr in ("felice", "ride")); show(he_mouth, expr in ("felice", "occhiolino"))
    show(sur, expr == "sorpreso"); show(closed, expr == "chiusi"); show([laugh], expr == "ride")
    show(squeeze + [smouth], expr == "strizza")
    if expr == "occhiolino": he_eyes[1].hide_render = False; closed[0].hide_render = False

# where the popper mouth is at the bang (world space)
_r = pose2(6.0)
root.location = (_r[1], 0, _r[0]); root.rotation_euler = (0, _r[4], _r[3]); root.scale = (1 / math.sqrt(_r[2]), 1 / math.sqrt(_r[2]), _r[2])
popper.location = _r[8][0]; popper.rotation_mode = 'QUATERNION'; popper.rotation_quaternion = _r[8][1].to_track_quat('Z', 'Y')
bpy.context.view_layer.update()
TIP = popper.matrix_world @ Vector((0, 0, 0.95)); TIP_DIR = (popper.matrix_world.to_3x3() @ Vector((0, 0, 1))).normalized()
print("TIP", TIP, TIP_DIR)

n = int(DUR * FPS)
if len(sys.argv) > 1 and sys.argv[1] == 'test':
    FR = [int(a) for a in sys.argv[2:]]; OUT = '/home/claude/pix3d/test3d'; os.makedirs(OUT, exist_ok=True)
else:
    FR = range(int(sys.argv[1]) if len(sys.argv) > 1 else 0, int(sys.argv[2]) if len(sys.argv) > 2 else n)
for i in FR:
    t = i / FPS
    out = f"{OUT}/{i:04d}.png"
    if os.path.exists(out): continue
    if t < 4.4:
        z, sq, rot, ar, al, expr = pose(t); x = 0.0; tilt = 0.0; pop = None
    else:
        z, x, sq, rot, tilt, ar, al, expr, pop = pose2(t)
    root.location = (x, 0, z); root.rotation_euler = (0, tilt, rot)
    root.scale = (1 / math.sqrt(sq), 1 / math.sqrt(sq), sq)
    set_arm(0, 1, ar); set_arm(1, -1, al)
    apply_face(expr)
    show(pop_parts, pop is not None)
    if pop is not None:
        popper.location = pop[0]; popper.rotation_mode = 'QUATERNION'; popper.rotation_quaternion = pop[1].to_track_quat('Z', 'Y')
    hat.rotation_euler = (0, math.radians(18) + settle(t, 2.25, 0.25, 2.0, 4) + settle(t, 0.25, 0.3, 2.0, 4)
                          + settle(t, 6.0, 0.3, 2.2, 4) + settle(t, 9.4, 0.25, 2.0, 4) - 0.6 * tilt, 0)
    push = 0.05 * eio(prog(t, 0, 4.4)) + 0.045 * eio(prog(t, 4.4, 6.0))
    cam.location = cam0 + (Vector((0, 1.5, 2.9)) - cam0) * push
    # confetti burst from the popper mouth at 6.0
    if t >= 6.0:
        dt = t - 6.0; kd = 2.2; g = 7.5
        for p, sp, az, spread, spin, fl in conf:
            v0 = (TIP_DIR + Vector((math.cos(az), 0.4 * math.sin(az), math.sin(az))) * spread * 1.6).normalized() * sp; v0.y = abs(v0.y) * 0.3 + 2.0
            e = (1 - math.exp(-kd * dt)) / kd; vt = -g / kd
            pos = TIP + v0 * e + Vector((0, 0, vt * (dt - e)))
            pos.x += 0.12 * math.sin(dt * 5 + fl); 
            if pos.z < 0.03: pos.z = 0.03; p.rotation_euler = (0, 0, fl)
            else: p.rotation_euler = (spin[0] * dt + fl, spin[1] * dt, spin[2] * dt)
            p.location = pos; p.hide_render = False
    else:
        for c_ in conf: c_[0].hide_render = True
    fireworks(t + 1.0, "/tmp/fw.png"); fw_img.reload()
    t0 = time.time(); render(out, 540, 960, 12); print("frame", i, round(time.time() - t0, 1), flush=True)
