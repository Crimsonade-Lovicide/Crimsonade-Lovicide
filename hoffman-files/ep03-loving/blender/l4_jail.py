"""L4 (s08): a county jail corridor at night: concrete, two barred cells, one bare bulb. Empty. Generic: not a model
of the Caroline County jail. Label: Caroline County jail, Bowling Green · July 1958 · illustration."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *

DUR = 9
L, CW, H = 9.0, 1.6, 2.6       # corridor length (y), corridor width, height


def build():
    setup('L4', DUR, samples=16, world=(0.0, 0.0, 0.0), glare=0.75)
    conc = clay('concrete', (0.34, 0.34, 0.32), 0.95); paint = clay('paint', (0.42, 0.44, 0.38), 0.85)
    box('floor', (6, L, 0.02), (0, L / 2, -0.01), clay('floor', (0.2, 0.2, 0.19), 0.7))
    box('ceil', (6, L, 0.02), (0, L / 2, H), conc)
    box('wall_l', (0.15, L, H), (-CW / 2 - 0.075, L / 2, H / 2), paint)
    box('end_wall', (6, 0.15, H), (0, L, H / 2), paint)
    iron = steel('iron', (0.12, 0.12, 0.12), 0.5)
    for i, cy0 in enumerate((1.2, 4.0)):            # two cells on the right, each 2.4 m long, bars along the corridor
        x = CW / 2
        for j in range(int(2.4 / 0.12) + 1):
            cyl(f'c{i}bar{j}', 0.012, H - 0.05, (x, cy0 + j * 0.12, (H - 0.05) / 2), iron, verts=10)
        for zz in (0.08, 1.2, H - 0.12): box(f'c{i}rail{zz}', (0.05, 2.45, 0.05), (x, cy0 + 1.2, zz), iron)
        box(f'c{i}_back', (0.15, 2.4, H), (x + 2.2, cy0 + 1.2, H / 2), conc)
        box(f'c{i}_div', (2.2, 0.15, H), (x + 1.1, cy0 + 2.5, H / 2), conc)
        box(f'c{i}_bunk', (0.8, 1.9, 0.08), (x + 1.65, cy0 + 1.2, 0.45), iron)
        box(f'c{i}_mattress', (0.75, 1.85, 0.1), (x + 1.65, cy0 + 1.2, 0.54), clay(f'mat{i}', (0.3, 0.29, 0.25), 0.95))
    box('cell_front_wall', (0.15, 2.4, H), (CW / 2 + 0.075, 7.8, H / 2), paint)
    cyl('cord', 0.006, 0.4, (0, 3.3, H - 0.2), iron)
    bulb_mat = mat_emit('bulb', LAMP, 40)
    sphere('bulb', 0.045, (0, 3.3, H - 0.44), bulb_mat)
    bulb = light('POINT', (0, 3.3, H - 0.5), 70, LAMP, size=0.05)
    flicker(bulb, bulb_mat, 70, 40, ((1, 1), (58, 0.25), (60, 1), (63, 0.1), (66, 0.9), (140, 0.3), (142, 1)))
    light('AREA', (0, 8.6, H - 0.2), 15, MOON, size=1.0, rot=(0, 0, 0))        # dim spill at the far end
    end = round(DUR * FPS)
    cam, tgt = camera((-0.35, -0.4, 1.3), (0.3, 6.0, 1.2), lens=26)
    key(cam, 'location', 1, Vector((-0.35, -0.4, 1.3))); key(cam, 'location', end, Vector((-0.3, 1.3, 1.35)))
    key(tgt, 'location', 1, Vector((0.3, 6.0, 1.2))); key(tgt, 'location', end, Vector((0.45, 6.5, 1.15)))   # drifts toward the cells
    zoom(cam, ((1, 26), (end, 30)))
    focus(cam, focus_empty('focus', ((1, (CW / 2, 2.4, 1.3)), (end, (CW / 2, 3.4, 1.2)))), fstop=2.2)
    handheld(cam, 0.008, 24, 3); handheld(tgt, 0.05, 30, 4)
    vignette(0.5)
    export_tracks('L4', {'cell': (CW / 2, 2.4, 1.3)})


if __name__ == '__main__':
    run('L4', build)
