"""L7 (s13): a kitchen table in the evening: an addressed envelope with a stamp, a folded letter beside it, a pen.
The address and the letter are rows of marks that read as handwriting and hold no letters: the wording of the real
letter is not shown. Label: 1151 Neal Street NE, Washington · 1963 · reconstruction, illustrative."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *

DUR = 12


def build():
    setup('L7', DUR, samples=16, world=(0.0, 0.0, 0.0), glare=0.6)
    stage((0.03, 0.028, 0.026))
    top = box('tabletop', (1.4, 0.9, 0.04), (0, 0, 0.74), clay('oilcloth', (0.42, 0.38, 0.3), 0.6))
    for sx in (-0.64, 0.64):
        for sy in (-0.39, 0.39): box('leg', (0.05, 0.05, 0.72), (sx, sy, 0.36), wood('leg', (0.25, 0.16, 0.08), 0.6))
    paper = clay('paper', PAPER, 0.85); ink = clay('ink', (0.05, 0.06, 0.12), 0.5)   # blue-black ink
    z = 0.762
    # envelope: address marks in three lines and a stamp top right, built square and parented, then the lot rotated
    ex, ey = -0.12, -0.02
    env = box('envelope', (0.24, 0.105, 0.002), (ex, ey, z), clay('envelope', (0.83, 0.8, 0.72), 0.85))
    addr = scribble('address', ex - 0.045, ey + 0.012, z + 0.0013, 0.12, 3, ink, line_gap=0.014, height=0.0016, seed=3)
    stamp = box('stamp', (0.022, 0.026, 0.0008), (ex + 0.098, ey + 0.033, z + 0.0013), clay('stamp', (0.55, 0.12, 0.1), 0.7))
    for o in (addr, stamp): parent_keep(o, env)
    env.rotation_euler = (0, 0, math.radians(-6))
    # the letter: one sheet, unfolded flat, two crease lines, ten lines of marks
    lx, ly = 0.2, 0.05
    sheet = box('letter', (0.2, 0.26, 0.0015), (lx, ly, z), paper)
    lines = scribble('letter_lines', lx - 0.085, ly + 0.11, z + 0.0012, 0.17, 16, ink, line_gap=0.013, height=0.0014, seed=11)
    crease = clay('crease', (0.7, 0.69, 0.66), 0.85)
    c1 = box('crease1', (0.2, 0.0015, 0.0003), (lx, ly + 0.043, z + 0.0009), crease)
    c2 = box('crease2', (0.2, 0.0015, 0.0003), (lx, ly - 0.043, z + 0.0009), crease)
    for o in (lines, c1, c2): parent_keep(o, sheet)
    sheet.rotation_euler = (0, 0, math.radians(8))
    cyl('pen', 0.0045, 0.14, (0.04, -0.2, z + 0.005), clay('pen', (0.04, 0.04, 0.04), 0.3), rot=(0, math.radians(90), math.radians(25)))
    cyl('cup', 0.04, 0.09, (-0.45, 0.25, z + 0.045), clay('cup', (0.7, 0.7, 0.66), 0.5))
    # a hanging kitchen lamp and a cool window from the left
    sphere('bulb', 0.04, (0.05, 0.05, 1.75), mat_emit('bulb', LAMP, 20))
    light('POINT', (0.05, 0.05, 1.7), 140, LAMP, size=0.15)
    light('AREA', (-2.0, 0.6, 1.6), 60, MOON, size=1.2, rot=look_rot((-2.0, 0.6, 1.6), (0, 0, 0.75)))
    end = round(DUR * FPS)
    start, stop = (0.35, -0.95, 1.35), (0.18, -0.55, 1.12)
    cam, tgt = camera(start, (0.02, 0.02, z), lens=40)
    key(cam, 'location', 1, Vector(start)); key(cam, 'location', end, Vector(stop))
    key(tgt, 'location', 1, Vector((-0.06, 0.0, z))); key(tgt, 'location', end, Vector((0.14, 0.04, z)))
    zoom(cam, ((1, 40), (end, 50)))
    focus(cam, focus_empty('focus', ((1, (-0.12, -0.02, z)), (110, (-0.12, -0.02, z)), (190, (0.2, 0.05, z)))), fstop=1.6)
    handheld(cam, 0.002, 40, 5)
    vignette(0.45)
    export_tracks('L7', {'envelope': (-0.12, -0.02, z), 'letter': (0.2, 0.05, z)})


if __name__ == '__main__':
    run('L7', build)
