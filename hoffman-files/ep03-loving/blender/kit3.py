"""Ep. 3 additions to the shared look: hinged doors, framed paper, a gable roof, clapboard, brick, bars, scribble
'writing' that is never legible. No people and no figures in any Ep. 3 scene."""
import os, sys
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_HERE, '..', '..', 'ep02-miranda', 'blender'))   # ep. 2 kit -> ep. 1 kit -> common.py
from kit2 import *  # noqa: F401,F403

FLASH = (1.0, 0.95, 0.86)         # 1950s incandescent flashlight
MOON = (0.55, 0.65, 1.0)
DUSK = (0.010, 0.012, 0.026)


def empty(name, loc):
    o = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(o); o.location = loc
    return o


def parent_keep(child, parent):
    child.parent = parent; child.matrix_parent_inverse = parent.matrix_world.inverted()


def mesh_obj(name, verts, faces, mat=None):
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    if mat: o.data.materials.append(mat)
    return o


def gable(name, w, d, rise, loc, mat, overhang=0.25):
    """Gable roof: ridge along x. w = house width (x), d = depth (y); loc = centre of the eave line."""
    x, y, z = loc; hw, hd = w / 2 + overhang, d / 2 + overhang
    v = [(x - hw, y - hd, z), (x + hw, y - hd, z), (x + hw, y + hd, z), (x - hw, y + hd, z),
         (x - hw, y, z + rise), (x + hw, y, z + rise)]
    f = [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5)]
    o = mesh_obj(name, v, f, mat)
    sol = o.modifiers.new('thick', 'SOLIDIFY'); sol.thickness = 0.08
    return o


def gable_ends(name, w, d, rise, loc, mat):
    """The two triangular wall pieces under a gable roof (ridge along x, so the triangles face +-x)."""
    x, y, z = loc; hw, hd = w / 2, d / 2
    v = [(x - hw, y - hd, z), (x - hw, y + hd, z), (x - hw, y, z + rise), (x + hw, y - hd, z), (x + hw, y + hd, z), (x + hw, y, z + rise)]
    return mesh_obj(name, v, [(0, 1, 2), (3, 5, 4)], mat)


def clapboard(name, w, h, loc, axis, mat, gap=0.2):
    """Horizontal siding battens on a wall face. axis 'x': wall runs along x (faces y); 'y': runs along y."""
    x, y, z = loc
    for i in range(int(h / gap)):
        zz = z + gap * (i + 0.5)
        if axis == 'x': box(f'{name}{i}', (w, 0.02, 0.025), (x, y, zz), mat)
        else: box(f'{name}{i}', (0.02, w, 0.025), (x, y, zz), mat)


def scribble(name, x0, y0, z, width, lines, mat, line_gap=0.012, height=0.0025, seed=1, axis='xy', rot=0.0):
    """Rows of short dark dashes laid on paper: reads as handwriting from a distance, holds no letters at any distance."""
    import random
    r = random.Random(seed); out = []
    for li in range(lines):
        x = x0; end = x0 + width * r.uniform(0.6, 1.0)
        while x < end:
            ln = r.uniform(0.006, 0.022)
            out.append(box(f'{name}_{li}_{len(out)}', (ln, height, 0.0006), (x + ln / 2, y0 - li * line_gap + r.uniform(-0.001, 0.001), z), mat))
            x += ln + r.uniform(0.004, 0.009)
    if not out: return None
    bpy.ops.object.select_all(action='DESELECT')
    for o in out: o.select_set(True)
    bpy.context.view_layer.objects.active = out[0]; bpy.ops.object.join()
    o = out[0]; o.name = name
    return o


def bars(name, x0, x1, y, z0, z1, mat, step=0.12, r=0.012):
    """A row of vertical round bars between two rails."""
    n = int((x1 - x0) / step) + 1
    for i in range(n):
        cyl(f'{name}{i}', r, z1 - z0, (x0 + i * step, y, (z0 + z1) / 2), mat, verts=12)
    for zz in (z0 + 0.05, (z0 + z1) / 2, z1 - 0.05):
        box(f'{name}_rail{zz:.2f}', (x1 - x0 + 0.06, 0.05, 0.05), ((x0 + x1) / 2, y, zz), mat)


def tree(name, loc, h, crown, mat_trunk, mat_leaf=None, seed=0):
    """Clay tree: trunk, and a lumpy crown of spheres if mat_leaf is given (summer) or bare branches (winter)."""
    import random
    r = random.Random(seed); x, y, z = loc
    cyl(f'{name}_trunk', 0.12 * h / 6, h * 0.6, (x, y, z + h * 0.3), mat_trunk, verts=12)
    if mat_leaf:
        for i in range(14):
            sphere(f'{name}_leaf{i}', crown * r.uniform(0.3, 0.55),
                   (x + r.uniform(-1, 1) * crown * 0.75, y + r.uniform(-1, 1) * crown * 0.75, z + h * 0.55 + r.uniform(0, 1) * crown * 0.9), mat_leaf)
    else:
        for i in range(6):
            a = r.uniform(0, 2 * math.pi); zz = z + h * r.uniform(0.35, 0.6)
            capsule(f'{name}_br{i}', (x, y, zz), (x + math.cos(a) * crown, y + math.sin(a) * crown, zz + h * 0.35), 0.035 * h / 6, mat_trunk)


# ---- camera drama: shallow focus, handheld drift, zoom, a failing bulb, a vignette -------------------------------
def focus(cam, target, fstop=2.8):
    """Shallow depth of field on `target` (an object or empty; animate the empty to rack focus)."""
    cam.data.dof.use_dof = True; cam.data.dof.focus_object = target; cam.data.dof.aperture_fstop = fstop
    return target


def focus_empty(name, frames_locs):
    """An empty that moves between focus points: [(frame, (x, y, z)), ...]. Use with focus() to rack focus."""
    e = empty(name, frames_locs[0][1])
    for f, loc in frames_locs: key(e, 'location', f, Vector(loc))
    return e


def handheld(obj, amp=0.01, scale=30.0, seed=0):
    """Slow random drift on top of whatever path obj already has: on the camera it breathes, on the aim point it
    sways. amp in metres; scale in frames (bigger = slower)."""
    if not (obj.animation_data and obj.animation_data.action):
        obj.keyframe_insert(data_path='location', frame=1)
    for fc in obj.animation_data.action.fcurves:
        if fc.data_path == 'location':
            m = fc.modifiers.new('NOISE'); m.strength = amp * 2; m.scale = scale; m.phase = seed * 31 + fc.array_index * 17


def zoom(cam, frames_lenses):
    """Animate focal length: [(frame, mm), ...]. A slow zoom while the camera moves in tightens the frame."""
    for f, mm in frames_lenses:
        cam.data.lens = mm; cam.data.keyframe_insert(data_path='lens', frame=f)


def flicker(light_obj, mat, base_light, base_mat, frames_levels):
    """A failing bulb: [(frame, level 0..1), ...], held between keys (no smooth fades)."""
    em = next(n for n in mat.node_tree.nodes if n.type == 'EMISSION')
    for f, lv in frames_levels:
        light_obj.data.energy = base_light * lv; light_obj.data.keyframe_insert(data_path='energy', frame=f)
        em.inputs['Strength'].default_value = base_mat * lv; em.inputs['Strength'].keyframe_insert('default_value', frame=f)
    for ad in (light_obj.data.animation_data, mat.node_tree.animation_data):
        for fc in ad.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'


def vignette(strength=0.35):
    """Darken the frame edges in the compositor, after glare if there is one."""
    s = bpy.context.scene; s.use_nodes = True; nt = s.node_tree
    co = next((n for n in nt.nodes if n.type == 'COMPOSITE'), None)
    if co is None:
        for n in list(nt.nodes): nt.nodes.remove(n)
        rl = nt.nodes.new('CompositorNodeRLayers'); co = nt.nodes.new('CompositorNodeComposite')
        nt.links.new(rl.outputs['Image'], co.inputs['Image'])
    src = co.inputs['Image'].links[0].from_socket
    el = nt.nodes.new('CompositorNodeEllipseMask'); el.width, el.height = 1.05, 1.0
    el.inputs['Mask'].default_value = 0.0; el.inputs['Value'].default_value = 1.0
    bl = nt.nodes.new('CompositorNodeBlur'); bl.filter_type = 'FAST_GAUSS'
    bl.size_x = bl.size_y = int(0.18 * s.render.resolution_x)
    mx = nt.nodes.new('CompositorNodeMixRGB'); mx.blend_type = 'MULTIPLY'; mx.inputs['Fac'].default_value = strength
    nt.links.new(el.outputs['Mask'], bl.inputs['Image'])
    nt.links.new(src, mx.inputs[1]); nt.links.new(bl.outputs['Image'], mx.inputs[2])
    nt.links.new(mx.outputs['Image'], co.inputs['Image'])
