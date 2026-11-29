"""L5B (s09, s14): inside a small county courtroom, empty: the judge's raised bench and high-backed chair, the clerk's
desk, a rail, two counsel tables, winter light through tall windows. Generic, not the real room. Label: illustration."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *

DUR = 8
W, D, H = 9.0, 11.0, 5.0


def build():
    setup('L5B', DUR, samples=16, world=(0.0, 0.0, 0.0), glare=0.6)
    plaster = clay('plaster', (0.6, 0.58, 0.52), 0.9); oak = wood('oak', (0.28, 0.17, 0.08), 0.5)
    box('floor', (W, D, 0.02), (0, 0, -0.01), wood('floor', (0.2, 0.13, 0.07), 0.55))
    box('ceil', (W, D, 0.02), (0, 0, H), plaster)
    for nm, sz, loc in (('wall_back', (W, 0.15, H), (0, D / 2, H / 2)), ('wall_front', (W, 0.15, H), (0, -D / 2, H / 2)),
                        ('wall_l', (0.15, D, H), (-W / 2, 0, H / 2))):
        box(nm, sz, loc, plaster)
    # right wall with three tall windows (left as gaps, daylight comes through)
    for i, (y0, y1) in enumerate(((-D / 2, -3.6), (-2.4, -0.6), (0.6, 2.4), (3.6, D / 2))):
        box(f'wall_r{i}', (0.15, y1 - y0, H), (W / 2, (y0 + y1) / 2, H / 2), plaster)
    for yc in (-3.0, 0.0, 3.0):
        box(f'wall_r_low{yc}', (0.15, 1.2, 1.0), (W / 2, yc, 0.5), plaster)
        box(f'wall_r_high{yc}', (0.15, 1.2, 1.0), (W / 2, yc, H - 0.5), plaster)
        light('AREA', (W / 2 + 0.5, yc, 2.5), 380, (0.85, 0.9, 1.0), size=1.4, rot=(0, math.radians(90), 0))   # faces -x, into the room
        box(f'mullion_v{yc}', (0.06, 0.05, 3.0), (W / 2, yc, 2.5), oak)            # window frame: one upright, two bars
        for zb in (1.9, 3.1): box(f'mullion_h{yc}{zb}', (0.06, 1.2, 0.05), (W / 2, yc, zb), oak)
    box('winter_sky', (0.05, 60, 24), (W / 2 + 3.0, 0, H / 2), mat_emit('winter_sky', (0.78, 0.82, 0.9), 2.2))   # what the windows look out on
    box('wainscot', (W, 0.05, 1.1), (0, D / 2 - 0.1, 0.55), oak)
    # the bench: a raised panelled desk, the judge's chair behind it, empty
    box('bench_dais', (4.2, 1.8, 0.5), (0, D / 2 - 1.3, 0.25), oak)
    b = box('bench', (4.0, 0.6, 1.3), (0, D / 2 - 1.95, 1.15), oak); bevel(b, 0.02)
    leather = mat_principled('leather', (0.07, 0.03, 0.02), rough=0.45)
    box('chair_seat', (0.65, 0.6, 0.12), (0, D / 2 - 0.9, 1.05), leather)
    box('chair_back', (0.7, 0.14, 1.4), (0, D / 2 - 0.6, 1.75), leather)
    box('clerk_desk', (2.2, 0.7, 1.0), (-2.6, D / 2 - 2.4, 0.5), oak)
    box('witness_box', (1.2, 1.2, 1.0), (2.8, D / 2 - 2.4, 0.5), oak)
    box('flag_base', (0.35, 0.35, 0.1), (-3.6, D / 2 - 0.6, 0.05), oak)
    cyl('flag_pole', 0.025, 2.6, (-3.6, D / 2 - 0.6, 1.35), steel('pole', (0.55, 0.45, 0.25), 0.4))
    # well and rail
    for i, x in enumerate((-2.2, 2.2)):
        box(f'counsel{i}', (2.0, 0.9, 0.04), (x, -0.2, 0.76), oak)
        for sx in (-0.9, 0.9): box(f'cleg{i}{sx}', (0.06, 0.06, 0.74), (x + sx, -0.2, 0.37), oak)
    box('rail_top', (W - 0.3, 0.1, 0.06), (0, -1.8, 0.95), oak)
    for k in range(-20, 21): box(f'baluster{k}', (0.04, 0.04, 0.9), (k * 0.21, -1.8, 0.45), oak)
    light('AREA', (0, 0, H - 0.1), 320, LAMP, size=4)
    end = round(DUR * FPS)
    cam, tgt = camera((-0.6, -D / 2 + 0.9, 1.05), (0.0, D / 2 - 0.8, 1.6), lens=28)
    key(cam, 'location', 1, Vector((-0.6, -D / 2 + 0.9, 1.05))); key(cam, 'location', end, Vector((-0.15, -2.3, 1.1)))
    zoom(cam, ((1, 28), (end, 40)))
    focus(cam, focus_empty('focus', ((1, (0, D / 2 - 0.6, 1.7)),)), fstop=2.0)
    vignette(0.4)
    export_tracks('L5B', {'bench': (0, D / 2 - 1.95, 1.8)})


if __name__ == '__main__':
    run('L5B', build)
