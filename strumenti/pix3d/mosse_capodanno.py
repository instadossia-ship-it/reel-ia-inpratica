"""Coreografia della scenetta di Capodanno (pose nello spazio 3D di Pix), usata da storia_mezzanotte.py."""
import math
import bpy
from mathutils import Vector
from montaggio import c01 as clamp, prog, eo, eio
def settle(t, stop, amp, freq=2.5, damp=5): return 0 if t < stop else amp * math.exp(-damp * (t - stop)) * math.sin(2 * math.pi * freq * (t - stop))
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


def keys(t, ks):
    if t <= ks[0][0]: return Vector(ks[0][1])
    for (t0, a), (t1, b) in zip(ks, ks[1:]):
        if t < t1: return Vector(a).lerp(Vector(b), eio((t - t0) / (t1 - t0)))
    return Vector(ks[-1][1])

POP_DIR = Vector((-0.10, -0.25, 1)).normalized()
HID_DIR = Vector((0.0, 0.35, -1)).normalized()
PRES = Vector((2.02, -0.60, 2.35))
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
    string = Vector((-1.36, -0.85, 2.45))   # si copre l'orecchio
    tl = keys(t, [(4.4, down_l), (4.85, (-1.6, -0.6, 1.25)), (5.6, (-1.6, -0.6, 1.25)), (5.9, string), (6.0, string),
                  (6.25, string), (6.45, (-1.25, -0.95, 1.3)), (7.0, (-1.3, -1.0, 1.4))])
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

