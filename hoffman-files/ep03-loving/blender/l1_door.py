"""L1 (s01-s02): a bedroom in a frame house, night. Flashlight light leaks under the closed door and moves; the door
opens; the beam crosses the room and settles on a framed certificate on the wall. Empty room, no figures; the
certificate text is not legible (its real wording is not in hand). Label: reconstruction."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *

DUR = 21
W, D, H = 3.6, 3.4, 2.5          # room width (x), depth (y), height
DX, DW, DH = -0.55, 0.85, 2.0    # door centre x, width, height (back wall, y = +D/2)
CERT = (-W / 2 + 0.035, 0.35, 1.55)


def build():
    setup('L1', DUR, samples=16, world=(0.0012, 0.0014, 0.0025), glare=0.7)
    wall = clay('wall', (0.42, 0.40, 0.34), 0.9)
    trim = clay('trim', (0.55, 0.53, 0.48), 0.7)
    box('floor', (W + 4, D + 4, 0.02), (0, 1.0, -0.01), wood('floorboards', (0.17, 0.11, 0.06), 0.6))
    box('ceiling', (W, D, 0.02), (0, 0, H + 0.01), clay('ceil', (0.4, 0.4, 0.38), 0.9))
    box('wall_left', (0.06, D, H), (-W / 2, 0, H / 2), wall)
    box('wall_right', (0.06, D, H), (W / 2, 0, H / 2), wall)
    box('wall_front', (W, 0.06, H), (0, -D / 2, H / 2), wall)
    # back wall with the door opening, a hallway behind it
    yb = D / 2; l0, l1 = DX - DW / 2, DX + DW / 2
    box('wall_back_l', (l0 + W / 2, 0.1, H), ((-W / 2 + l0) / 2, yb, H / 2), wall)
    box('wall_back_r', (W / 2 - l1, 0.1, H), ((l1 + W / 2) / 2, yb, H / 2), wall)
    box('wall_back_top', (DW, 0.1, H - DH), (DX, yb, (H + DH) / 2), wall)
    for sx in (l0 - 0.04, l1 + 0.04): box('casing', (0.08, 0.02, DH + 0.08), (sx, yb - 0.06, DH / 2), trim)
    box('casing_top', (DW + 0.16, 0.02, 0.08), (DX, yb - 0.06, DH + 0.04), trim)
    hall = clay('hall', (0.3, 0.29, 0.25), 0.9)
    box('hall_back', (4, 0.06, H), (DX, yb + 1.3, H / 2), hall)
    box('hall_l', (0.06, 1.3, H), (DX - 1.6, yb + 0.65, H / 2), hall)
    box('hall_r', (0.06, 1.3, H), (DX + 1.6, yb + 0.65, H / 2), hall)
    box('hall_ceil', (3.3, 1.3, 0.02), (DX, yb + 0.65, H), hall)
    # the door: a slab on a hinge pivot at its right edge (it swings clear of the shot); a 25 mm gap underneath lets the light through
    door_mat = wood('door', (0.24, 0.16, 0.09), 0.55)
    hinge = empty('hinge', (l1, yb - 0.03, 0))
    door = box('door', (DW - 0.01, 0.045, DH - 0.03), (DX, yb - 0.03, 0.025 + (DH - 0.03) / 2), door_mat)
    for zz in (0.55, 1.45): box('panel', (DW - 0.25, 0.01, 0.6), (DX, yb - 0.057, zz), door_mat)
    knob = sphere('knob', 0.028, (l0 + 0.08, yb - 0.08, 0.95), steel('brass', (0.55, 0.42, 0.2), 0.3))
    for o in (door, knob): parent_keep(o, hinge)
    for o in bpy.data.objects:
        if o.name.startswith('panel'): parent_keep(o, hinge)
    # furniture: a dresser under the certificate, a chair by the door; the window on the right wall lets in moonlight
    box('dresser', (0.45, 1.0, 0.85), (-W / 2 + 0.26, CERT[1], 0.425), wood('dresser', (0.2, 0.12, 0.06), 0.5))
    chair('chair', (0.55, 1.15, 0), math.radians(200), wood('chairwood', (0.22, 0.14, 0.07), 0.55))
    box('window', (0.02, 0.9, 1.1), (W / 2 - 0.035, -0.4, 1.45), mat_emit('moonglass', MOON, 0.08))
    box('curtain_a', (0.03, 0.25, 1.4), (W / 2 - 0.08, -0.95, 1.4), clay('curtain', (0.32, 0.3, 0.27), 0.95))
    box('curtain_b', (0.03, 0.25, 1.4), (W / 2 - 0.08, 0.15, 1.4), clay('curtain2', (0.32, 0.3, 0.27), 0.95))
    light('AREA', (W / 2 - 0.15, -0.4, 1.5), 70, MOON, size=0.9, rot=(0, math.radians(-90), 0))
    light('AREA', (0, 0, H - 0.05), 6, MOON, size=2.5)                     # faint bounce so the room reads
    # the framed certificate: dark frame, cream paper, a seal, rows of illegible marks
    fx, fy, fz = CERT
    box('frame', (0.03, 0.46, 0.36), (fx, fy, fz), wood('frame', (0.09, 0.05, 0.03), 0.4))
    box('paper', (0.01, 0.40, 0.30), (fx + 0.018, fy, fz), clay('paper', PAPER, 0.8))
    ink = clay('ink', (0.12, 0.11, 0.1), 0.6)
    marks = scribble('cert_marks', -0.13, 0.08, 0.0, 0.26, 8, ink, line_gap=0.022, height=0.004, seed=7)
    bpy.ops.object.select_all(action='DESELECT'); marks.select_set(True); bpy.context.view_layer.objects.active = marks
    bpy.ops.object.origin_set(type='ORIGIN_GEOMETRY', center='BOUNDS')      # so it sits centred on the paper
    marks.rotation_euler = (math.radians(90), 0, math.radians(90)); marks.location = (fx + 0.024, fy - 0.01, fz + 0.035)
    cyl('seal', 0.03, 0.004, (fx + 0.024, fy + 0.13, fz - 0.1), clay('seal', (0.5, 0.42, 0.2), 0.5), rot=(0, math.radians(90), 0))
    # the flashlight: a spot in the hallway, aimed at the gap, wandering; then it comes to the doorway and finds the wall
    end = round(DUR * FPS)
    fl = spot('flashlight', (DX + 0.2, yb + 0.7, 0.9), (DX, yb, 0.0), 420, angle=26, blend=0.55, color=FLASH, size=0.02)
    tgt = empty('flash_target', (DX, yb, 0.0))
    fl.constraints.clear(); c = fl.constraints.new('TRACK_TO'); c.target = tgt; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
    for f, loc, aim in ((1, (DX + 0.25, yb + 0.75, 0.9), (DX - 0.2, yb, 0.0)),
                        (60, (DX - 0.1, yb + 0.7, 0.9), (DX + 0.25, yb, 0.0)),
                        (120, (DX + 0.15, yb + 0.6, 0.85), (DX - 0.1, yb, 0.0)),
                        (185, (DX + 0.05, yb + 0.55, 0.9), (DX, yb, 0.0)),
                        (245, (DX + 0.1, yb + 0.1, 1.3), (-W / 2, yb - 0.2, 1.0)),
                        (300, (DX + 0.15, yb - 0.25, 1.35), (-W / 2, 0.95, 1.35)),
                        (345, (DX + 0.15, yb - 0.3, 1.35), (fx, fy, fz)),
                        (end, (DX + 0.12, yb - 0.32, 1.35), (fx, fy + 0.01, fz))):
        key(fl, 'location', f, Vector(loc)); key(tgt, 'location', f, Vector(aim))
    key(hinge, 'rotation_euler', 1, Vector((0, 0, 0))); key(hinge, 'rotation_euler', 200, Vector((0, 0, 0)))
    key(hinge, 'rotation_euler', 232, Vector((0, 0, math.radians(95))))
    # camera: low in the far corner, creeping toward the door; it flinches when the door bangs open, turns with the
    # flashlight, and pushes in on the certificate while the lens tightens and the focus racks from door to frame
    cam, ctgt = camera((1.45, -1.45, 0.8), (DX, yb, 0.9), lens=24)
    for f, loc, aim in ((1, (1.45, -1.45, 0.8), (DX, yb, 0.85)), (198, (1.12, -1.08, 0.92), (DX, yb, 0.95)),
                        (208, (1.24, -1.22, 0.96), (DX, yb, 1.05)), (232, (1.2, -1.16, 0.98), (DX, yb, 1.0)),
                        (330, (0.55, -0.55, 1.4), (fx, fy, fz)), (end, (0.3, -0.2, 1.45), (fx, fy, fz))):
        key(cam, 'location', f, Vector(loc)); key(ctgt, 'location', f, Vector(aim))
    zoom(cam, ((1, 24), (300, 24), (end, 34)))
    focus(cam, focus_empty('focus', ((1, (DX, yb, 1.0)), (240, (DX, yb, 1.0)), (330, (fx, fy, fz)))), fstop=2.0)
    handheld(cam, 0.006, 28, 1); handheld(ctgt, 0.03, 34, 2)
    vignette(0.3)
    bpy.context.scene.view_settings.exposure = 0.6
    export_tracks('L1', {'door': (DX, yb, 1.0), 'certificate': CERT})


if __name__ == '__main__':
    run('L1', build)
