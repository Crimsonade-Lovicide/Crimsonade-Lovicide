"""L5 (s09, s14): a county courthouse in winter daylight: two-storey brick, an arcade of four arches across the front,
white trim, a cupola, bare trees. Generic: not a model of the Caroline County courthouse at Bowling Green.
Label: Caroline County Circuit Court · January 6, 1959 · illustration."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *

DUR = 9


def build():
    setup('L5', DUR, samples=14, world=(0.05, 0.055, 0.065), glare=0)
    box('lawn', (120, 120, 0.02), (0, 0, -0.01), clay('lawn', (0.17, 0.16, 0.12), 0.95))   # dormant winter grass
    box('walk', (2.2, 14, 0.04), (0, -9, 0.01), clay('walk', (0.42, 0.41, 0.38), 0.9))
    brick = clay('brick', (0.36, 0.15, 0.09), 0.9); white = clay('white', (0.72, 0.71, 0.67), 0.7)
    w, d, h = 12, 9, 7.2
    box('body', (w, d, h), (0, 0, h / 2), brick)
    gable_ends('pediment', d, w, 2.0, (0, 0, h), brick).rotation_euler = (0, 0, math.radians(90))
    roof = gable('roof', d, w, 2.0, (0, 0, h), clay('slate', (0.16, 0.16, 0.17), 0.7), overhang=0.4)
    roof.rotation_euler = (0, 0, math.radians(90))
    box('cornice', (w + 0.5, d + 0.5, 0.3), (0, 0, h + 0.05), white)
    # arcade: four piers and three openings across the front, a dark loggia behind
    yy = -d / 2 - 1.8
    box('loggia_floor', (w, 1.9, 0.35), (0, -d / 2 - 0.95, 0.17), clay('stone', (0.45, 0.44, 0.41), 0.85))
    arcade = box('arcade', (w, 0.6, 5.4), (0, yy + 0.2, 2.7), brick)
    for i, ax in enumerate((-3.6, 0, 3.6)):          # three round-headed openings cut through the arcade wall
        cut_box = box(f'cut_box{i}', (2.4, 1.0, 3.2), (ax, yy + 0.2, 1.6))
        cut_arc = cyl(f'cut_arc{i}', 1.2, 1.0, (ax, yy + 0.2, 3.2), None, rot=(math.radians(90), 0, 0), verts=48)
        for c in (cut_box, cut_arc):
            m = arcade.modifiers.new(f'cut{c.name}', 'BOOLEAN'); m.operation = 'DIFFERENCE'; m.object = c
            c.hide_render = True; c.hide_viewport = True
    box('loggia_shadow', (w - 0.4, 0.1, 3.6), (0, -d / 2 - 0.05, 1.8), clay('shadow', (0.05, 0.04, 0.035), 0.9))
    for wx in (-4.5, -1.5, 1.5, 4.5):
        box(f'win{wx}', (1.0, 0.05, 1.7), (wx, -d / 2 - 0.03, 5.6), mat_principled('glass', (0.06, 0.07, 0.08), rough=0.2))
        box(f'sash{wx}', (1.15, 0.07, 0.1), (wx, -d / 2 - 0.05, 4.7), white)
    # cupola on the ridge
    box('cupola_base', (1.8, 1.8, 1.4), (0, 0, h + 2.4), white)
    cyl('cupola_drum', 0.7, 1.2, (0, 0, h + 3.7), white, verts=8)
    bpy.ops.mesh.primitive_cone_add(radius1=0.85, depth=1.4, vertices=8, location=(0, 0, h + 5.0))
    bpy.context.object.data.materials.append(clay('dome', (0.15, 0.15, 0.16), 0.6))
    trunk = clay('trunk', (0.14, 0.12, 0.1), 0.9)
    for i, (tx, ty, th) in enumerate(((-10, -7, 9), (10.5, -6, 8), (-14, 6, 10), (15, 5, 11))):
        tree(f'tree{i}', (tx, ty, 0), th, 2.5, trunk, None, seed=10 + i)
    light('SUN', (0, 0, 20), 2.2, (0.86, 0.9, 1.0), rot=(math.radians(55), 0, math.radians(-30)))   # low January sun, overcast
    light('AREA', (0, -30, 15), 1800, (0.8, 0.85, 0.95), size=40, rot=look_rot((0, -30, 15), (0, 0, 3)))
    end = round(DUR * FPS)
    start, stop = (-3.8, -31, 0.55), (-1.6, -21.5, 0.45)
    cam, tgt = camera(start, (0, 0, 4.2), lens=30)
    key(cam, 'location', 1, Vector(start)); key(cam, 'location', end, Vector(stop))
    key(tgt, 'location', 1, Vector((0, 0, 4.0))); key(tgt, 'location', end, Vector((0, 0, 5.6)))
    zoom(cam, ((1, 30), (end, 26)))
    vignette(0.4)
    export_tracks('L5', {'courthouse': (0, -d / 2, 5)})


if __name__ == '__main__':
    run('L5', build)
