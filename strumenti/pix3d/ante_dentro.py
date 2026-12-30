"""Ante della finestra aperte verso la stanza, da sovrapporre allo sfondo finestra_notte (1080x1920, 100 px = 1 unita'). Serve bpy."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from libreria import *
V = Vector; s = reset(); s.render.film_transparent = True; leg, ott = mat("leg", srgb("#EFE9F2"), rough=.4, coat=.3), mat("ott", srgb("#C79A4A"), rough=.25, metal=1); cx, cz, hw, hh = 0, .80, 4.48, 2.75
for x, ang in ((1, 118), (-1, 104)):
    R = link(bpy.data.objects.new("R", None)); R.location = (x * hw, 0, cz); la = hw - .1
    def pz(lo, di, m=leg): o = box("a", (0, 0, 0), di, m, .03); o.location = lo; o.parent = R
    for u in (.12, la - .12): pz((-x * u, 0, 0), (.24, .14, 2 * hh))
    for z in (-hh + .12, hh - .12, 0): pz((-x * la / 2, 0, z), (la, .12, .24 if z else .10))
    pz((-x * la / 2, 0, 0), (.10, .10, 2 * hh)); pz((-x * (la - .12), .12, -.1), (.08, .1, .5), ott); R.rotation_euler = (0, 0, x * math.radians(ang))
def area(loc, e, c, si): bpy.ops.object.light_add(type='AREA', location=loc); l = bpy.context.object; l.data.energy = e; l.data.color = c; l.data.size = si; l.rotation_euler = (V((0, 0, 0)) - V(loc)).to_track_quat('-Z', 'Y').to_euler(); l.visible_camera = False
area((-6, -14, 8), 2300, (1, .88, .80), 4); area((0, 8, 4), 900, (.6, .7, 1), 4); w = bpy.data.worlds.new("w"); s.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.16, .14, .22, 1)
c = camera((0, -24, 0), (0, 0, 0)); c.data.sensor_fit = "HORIZONTAL"; c.data.angle_x = 2 * math.atan(5.4 / 24); fast(48); render(OUT + "/pov2/ante.png", 1080, 1920, 48)
