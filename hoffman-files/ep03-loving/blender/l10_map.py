"""L10 (s24): the lower 48 (plus Alaska and Hawaii insets) as raised clay tiles. The sixteen states that still banned
interracial marriage on June 12, 1967 (388 U.S. 1, n. 5) glow amber. They go dark together, because the ruling ended
them together; Alabama alone keeps a faint glow, for the text left in its constitution, and goes out last (Nov. 7, 2000).
Label: States with laws banning interracial marriage, June 12, 1967 (388 U.S. 1, n. 5). The '2000' tag is added in the edit."""
import json, os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *

DUR = 13
BANNED = ['Alabama', 'Arkansas', 'Delaware', 'Florida', 'Georgia', 'Kentucky', 'Louisiana', 'Mississippi', 'Missouri',
          'North Carolina', 'Oklahoma', 'South Carolina', 'Tennessee', 'Texas', 'Virginia', 'West Virginia']
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'states-albers-10m.json')
SCALE = 50.0                      # projected pixels (975 x 610) per Blender unit
OFF, DIM, DARK, AL_OFF = 120, 150, 255, 280   # frames: start fading, fully dark, Alabama starts going, Alabama out


def topo_states():
    """{state name: [polygon, ...]}, polygon = [ring, ...], ring = [(x, y), ...] in Blender units, y up."""
    t = json.load(open(DATA))
    sx, sy = t['transform']['scale'] if 'transform' in t else (1, 1)
    tx, ty = t['transform']['translate'] if 'transform' in t else (0, 0)
    arcs = []
    for a in t['arcs']:
        x = y = 0; pts = []
        for dx, dy in a:
            x += dx; y += dy
            px, py = x * sx + tx, y * sy + ty
            pts.append(((px - 487.5) / SCALE, -(py - 305) / SCALE))
        arcs.append(pts)
    def ring(idx):
        out = []
        for i in idx:
            seg = arcs[i] if i >= 0 else arcs[~i][::-1]
            out.extend(seg[1:] if out else seg)
        return out
    states = {}
    for g in t['objects']['states']['geometries']:
        polys = [g['arcs']] if g['type'] == 'Polygon' else g['arcs']
        states[g['properties']['name']] = [[ring(r) for r in p] for p in polys]
    return states


def tile(name, polys, mat, height=0.08):
    """One raised tile per state: each outer ring becomes an n-gon face, given thickness and a soft bevelled edge
    on the top edge. (The data has no holes; rings with fewer than three distinct points are dropped.)"""
    from shapely.geometry import Polygon        # pip install shapely: insets each state so the borders show as gaps
    rings = []
    for p in polys:
        if len(set(p[0])) < 3: continue
        g = Polygon(p[0]).buffer(-0.011, join_style=2)
        for part in (getattr(g, 'geoms', None) or [g]):
            if not part.is_empty and part.area > 1e-5: rings.append(list(part.exterior.coords))
    verts, faces = [], []
    for r in rings:
        r = r[:-1] if r[0] == r[-1] else r
        if len(r) < 3: continue
        area = sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(r, r[1:] + r[:1]))
        if area < 0: r = r[::-1]
        faces.append(tuple(range(len(verts), len(verts) + len(r)))); verts += [(x, y, height) for x, y in r]
    o = mesh_obj(name, verts, faces, mat)
    sol = o.modifiers.new('thick', 'SOLIDIFY'); sol.thickness = height; sol.offset = -1
    bev = o.modifiers.new('edge', 'BEVEL'); bev.width = 0.012; bev.segments = 2; bev.limit_method = 'ANGLE'
    return o


def glow_mat(name, strength_keys):
    """Amber while lit: the base colour and the glow fade together back to the plain clay of the other states."""
    m = mat_principled(name, (0.3, 0.3, 0.29), rough=0.7, emit=AMBER, emit_strength=strength_keys[0][1])
    b = m.node_tree.nodes['Principled BSDF']; s, c = b.inputs['Emission Strength'], b.inputs['Base Color']
    for f, v in strength_keys:
        t = min(1.0, v / 1.2)
        s.default_value = v; s.keyframe_insert('default_value', frame=f)
        c.default_value = (0.3 + (0.6 - 0.3) * t, 0.3 + (0.2 - 0.3) * t, 0.29 + (0.03 - 0.29) * t, 1); c.keyframe_insert('default_value', frame=f)
    return m


def build():
    setup('L10', DUR, samples=12, world=(0.0, 0.0, 0.0), glare=0.6)
    stage((0.015, 0.015, 0.017))
    plain = clay('state', (0.3, 0.3, 0.29), 0.7)
    lit = glow_mat('banned', [(1, 1.2), (OFF, 1.2), (DIM, 0.0)])
    al = glow_mat('alabama', [(1, 1.2), (OFF, 1.2), (DIM, 0.35), (DARK, 0.35), (AL_OFF, 0.0)])
    for name, polys in topo_states().items():
        tile(f'st_{name}', polys, al if name == 'Alabama' else lit if name in BANNED else plain)
    light('AREA', (-6, -8, 14), 900, (1.0, 0.96, 0.9), size=12, rot=look_rot((-6, -8, 14), (0, 0, 0)))
    light('AREA', (8, 10, 8), 250, MOON, size=10, rot=look_rot((8, 10, 8), (0, 0, 0)))
    end = round(DUR * FPS)
    al_c = (3.71, -3.09, 0.1)
    cam, tgt = camera((1.2, -10.5, 17.5), (1.2, -0.9, 0), lens=42)
    key(cam, 'location', 1, Vector((1.2, -10.5, 17.5))); key(tgt, 'location', 1, Vector((1.2, -0.9, 0)))
    key(cam, 'location', DIM, Vector((1.4, -10.2, 16.0))); key(tgt, 'location', DIM, Vector((1.3, -1.1, 0)))
    key(cam, 'location', end, Vector((2.8, -8.8, 9.5))); key(tgt, 'location', end, Vector(al_c))
    focus(cam, tgt, fstop=3.5)
    vignette(0.45)
    export_tracks('L10', {'alabama': al_c})


if __name__ == '__main__':
    run('L10', build)
