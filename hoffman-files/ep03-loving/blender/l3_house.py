"""L3 (s07): a two-storey frame house at a rural crossroads, summer dusk, lights on downstairs, upstairs dark.
Generic: not a model of the Jeter house (no photograph of it is used). Label: Central Point · reconstruction, illustrative.
build(newer=True) is the closing image (s25): a smaller one-storey house alone at dusk, porch light on (L3B)."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *

DUR = 12


def ground_and_roads(sky):
    box('field', (120, 120, 0.02), (0, 0, -0.01), clay('field', (0.09, 0.1, 0.06), 0.95))
    dirt = clay('road', (0.2, 0.17, 0.13), 0.95)
    box('road_ns', (4.0, 120, 0.03), (-7, 0, 0.0), dirt)
    box('road_ew', (120, 4.0, 0.03), (0, -9, 0.0), dirt)
    n = 60                                                # sky: bright at the horizon, darker upward; fine steps so no banding shows
    for i in range(n):
        k = 1.0 - 0.765 * i / (n - 1)
        box(f'sky{i}', (200, 0.2, 0.75), (0, 60 + i * 0.002, 2 + i * 0.7), mat_emit(f'sky{i}', tuple(c * k for c in sky), 1.0))
    box('sky_top', (200, 0.2, 40), (0, 60.2, 63.3), mat_emit('sky_top', tuple(c * 0.235 for c in sky), 1.0))


def two_storey(x, y):
    white = clay('siding', (0.62, 0.6, 0.55), 0.85); batten = clay('batten', (0.5, 0.48, 0.44), 0.85)
    w, d, h = 7.0, 5.5, 5.4
    box('house', (w, d, h), (x, y, h / 2), white)
    clapboard('clap_front', w + 0.02, h, (x, y - d / 2 - 0.012, 0), 'x', batten)
    gable_ends('gable_ends', w, d, 2.0, (x, y, h), white)
    gable('roof', w, d, 2.0, (x, y, h), clay('roof', (0.12, 0.12, 0.13), 0.7), overhang=0.35)
    box('chimney', (0.6, 0.6, 2.4), (x + 2.2, y + 0.8, h + 1.4), clay('brick', (0.3, 0.13, 0.08), 0.9))
    warm = mat_emit('lit', (1.0, 0.62, 0.3), 2.2); dark = mat_principled('darkglass', (0.03, 0.035, 0.045), rough=0.15)
    yy = y - d / 2 - 0.035
    for wx in (-2.3, -0.8, 0.8, 2.3):
        box(f'win_dn{wx}', (0.85, 0.04, 1.3), (x + wx, yy, 1.45), warm)
        box(f'win_up{wx}', (0.85, 0.04, 1.2), (x + wx, yy, 4.0), dark)
        for zz in (1.45, 4.0): box(f'frame{wx}{zz}', (1.0, 0.06, 0.08), (x + wx, yy - 0.01, zz - 0.68), batten)
    light('POINT', (x, y - 1.2, 1.5), 260, (1.0, 0.62, 0.3), size=1.5)          # the lamp-lit downstairs rooms
    # porch across the front: floor, posts, roof
    box('porch_floor', (w, 2.2, 0.3), (x, y - d / 2 - 1.1, 0.15), clay('porchfloor', (0.3, 0.28, 0.25), 0.8))
    for px in (-3.3, -1.1, 1.1, 3.3): box(f'post{px}', (0.15, 0.15, 2.6), (x + px, y - d / 2 - 2.05, 1.6), white)
    box('porch_roof', (w + 0.3, 2.5, 0.12), (x, y - d / 2 - 1.1, 2.95), clay('porchroof', (0.13, 0.13, 0.14), 0.7))
    box('door', (1.0, 0.05, 2.1), (x, yy, 1.35), wood('door', (0.2, 0.12, 0.07), 0.6))


def one_storey(x, y):
    siding = clay('siding2', (0.58, 0.57, 0.53), 0.85); batten = clay('batten2', (0.47, 0.46, 0.42), 0.85)
    w, d, h = 8.0, 6.0, 2.9
    box('house2', (w, d, h), (x, y, h / 2 + 0.4), siding)
    box('found', (w + 0.1, d + 0.1, 0.4), (x, y, 0.2), clay('block', (0.3, 0.3, 0.3), 0.9))
    clapboard('clap2', w + 0.02, h, (x, y - d / 2 - 0.012, 0.4), 'x', batten)
    gable_ends('gable_ends2', w, d, 1.5, (x, y, h + 0.4), siding)
    gable('roof2', w, d, 1.5, (x, y, h + 0.4), clay('roof2', (0.11, 0.11, 0.12), 0.7), overhang=0.4)
    warm = mat_emit('lit2', (1.0, 0.62, 0.3), 1.6)
    yy = y - d / 2 - 0.035
    for wx in (-2.6, 2.0): box(f'win2_{wx}', (1.3, 0.04, 1.1), (x + wx, yy, 1.9), warm)
    box('door2', (0.95, 0.05, 2.05), (x - 0.6, yy, 1.45), wood('door2', (0.2, 0.12, 0.07), 0.6))
    box('stoop', (2.0, 1.2, 0.4), (x - 0.6, yy - 0.6, 0.2), clay('stoop', (0.32, 0.32, 0.32), 0.9))
    sphere('porch_bulb', 0.07, (x - 0.6, yy - 0.08, 2.75), mat_emit('bulb', LAMP, 25))
    light('POINT', (x - 0.6, yy - 0.25, 2.7), 60, LAMP, size=0.1)
    light('POINT', (x, y - 1.0, 1.7), 150, (1.0, 0.62, 0.3), size=1.5)


def build(newer=False):
    name = 'L3B' if newer else 'L3'
    sky = (0.10, 0.12, 0.2) if newer else (0.22, 0.2, 0.26)
    setup(name, DUR, samples=14, world=(0.004, 0.005, 0.01), glare=0.7)
    ground_and_roads(sky)
    trunk = clay('trunk', (0.12, 0.09, 0.07), 0.9); leaf = clay('leaf', (0.05, 0.08, 0.04), 0.95)
    (one_storey if newer else two_storey)(0, 0)
    for i, (tx, ty, th) in enumerate(((-9.5, 5, 9), (8.5, 3, 7.5), (12, 14, 10), (-14, 18, 11))):
        tree(f'tree{i}', (tx, ty, 0), th, 2.6, trunk, leaf, seed=i)
    light('AREA', (-40, 30, 6), 900 if not newer else 300, (1.0, 0.55, 0.35), size=30, rot=look_rot((-40, 30, 6), (0, 0, 2)))  # last light in the west
    light('AREA', (10, -20, 30), 120, MOON, size=30, rot=look_rot((10, -20, 30), (0, 0, 0)))
    light('AREA', (-4, -26, 6), 260, (0.7, 0.72, 0.85), size=20, rot=look_rot((-4, -26, 6), (0, 0, 2.5)))   # dusk skylight on the front
    end = round(DUR * FPS)
    far, near = (-7.2, -25.5, 1.25), (-4.9, -15.5, 1.45)
    start, stop = (near, far) if newer else (far, near)           # in toward the first house; away from the last
    cam, tgt = camera(start, (0.5, 0, 2.6 if not newer else 1.8), lens=30)
    key(cam, 'location', 1, Vector(start)); key(cam, 'location', end, Vector(stop))
    zoom(cam, ((1, 34), (end, 30)) if newer else ((1, 30), (end, 36)))
    focus(cam, tgt, fstop=4.0)
    vignette(0.4)
    export_tracks(name, {'house': (0, 0, 3.0)})


if __name__ == '__main__':
    run('L3', build)
