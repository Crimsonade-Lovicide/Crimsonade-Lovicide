"""L9 (s18, s21): an empty high courtroom: marble columns, red drapery, a long raised bench with nine high-backed chairs,
the lectern in the well, counsel tables either side. Illustration, not a model of the Supreme Court's courtroom.
Label: Supreme Court of the United States · April 10, 1967 · illustration."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *

DUR = 12


def build():
    setup('L9', DUR, samples=16, world=(0.0015, 0.0015, 0.002), glare=0.6)
    stage((0.05, 0.045, 0.04))
    marble = clay('marble', (0.62, 0.6, 0.56), 0.35); drape = clay('drape', (0.28, 0.03, 0.03), 0.95)
    mahog = wood('mahogany', (0.18, 0.07, 0.04), 0.4); leather = mat_principled('leather', (0.05, 0.028, 0.02), rough=0.45)
    box('back_wall', (16, 0.2, 9), (0, 4.0, 4.5), marble)
    for i in range(7):                                   # drapery folds between the columns
        box(f'drape{i}', (1.6, 0.12, 6.5), ((i - 3) * 1.9, 3.8, 3.6), drape)
    for i in range(8):
        cyl(f'column{i}', 0.32, 8.0, ((i - 3.5) * 1.9, 3.4, 4.0), marble, verts=24)
    box('dais', (13, 2.2, 0.5), (0, 1.9, 0.25), mahog)
    bench = box('bench', (12.6, 0.6, 1.2), (0, 0.85, 1.1), mahog); bevel(bench, 0.02)
    for i in range(9):
        x = (i - 4) * 1.3
        s = box(f'seat{i}', (0.6, 0.6, 0.12), (x, 1.65, 0.98), leather); bevel(s, 0.04)
        b = box(f'back{i}', (0.66, 0.14, 1.9), (x, 1.95, 1.95), leather); bevel(b, 0.05)
    lect = box('lectern', (0.7, 0.5, 1.15), (0, -3.2, 0.575), mahog); bevel(lect, 0.015)
    top = box('lectern_top', (0.75, 0.55, 0.04), (0, -3.2, 1.17), mahog); top.rotation_euler = (math.radians(-12), 0, 0)
    for x in (-3.2, 3.2):
        box(f'counsel{x}', (2.6, 1.0, 0.04), (x, -4.4, 0.76), mahog)
        for sx in (-1.2, 1.2): box(f'cleg{x}{sx}', (0.07, 0.07, 0.74), (x + sx, -4.4, 0.37), mahog)
        for cx in (-0.7, 0.0, 0.7): chair(f'cchair{x}{cx}', (x + cx, -5.1, 0), 0, mahog)
    for i in range(9):
        spot(f'key{i}', ((i - 4) * 1.3, -2.0, 6.5), ((i - 4) * 1.3, 1.9, 1.8), 120, angle=24, blend=0.5)
    spot('lectern_key', (0.0, -6.0, 6.0), (0, -3.2, 1.0), 380, angle=20, blend=0.6)
    light('AREA', (0, -8, 8), 700, (0.85, 0.85, 0.9), size=10, rot=look_rot((0, -8, 8), (0, 1, 2)))
    end = round(DUR * FPS)
    start, stop = (0.0, -11.0, 0.9), (0.0, -6.6, 1.6)
    cam, tgt = camera(start, (0, 1.2, 1.9), lens=28)
    key(cam, 'location', 1, Vector(start)); key(cam, 'location', end, Vector(stop))
    zoom(cam, ((1, 28), (end, 35)))
    focus(cam, focus_empty('focus', ((1, (0, 0.85, 1.8)),)), fstop=2.8)
    vignette(0.4)
    export_tracks('L9', {'lectern': (0, -3.2, 1.2), 'bench': (0, 0.85, 1.8)})


if __name__ == '__main__':
    run('L9', build)
