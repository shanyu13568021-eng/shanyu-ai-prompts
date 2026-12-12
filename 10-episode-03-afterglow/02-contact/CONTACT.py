"""OPC Shanyu / 02   Contact study for Blender 5.1
Scripting > Open > Run Script. Scrub 12, 48, 84. Press F12 for a still.
Each run adds one scene. No file is saved and no render starts here.
"""

LINK_CONTACT = True   # False freezes the strings. Inspect the overlap at 48.
SQUASH = 0.28         # Try 0.14. Fraction of the ball's width lost along X.
BED_DEPTH = 0.42      # Peak displacement in units of one ball radius.
FIBERS = False        # True adds short strands of geometry for a close-up.
SAMPLES = 16          # Cycles samples per pixel.
PERCENT = 50          # 50 gives 1280 x 720. 100 gives 2560 x 1440.

import bpy
import random
from math import cos, sin, pi, tau, exp, sqrt
from mathutils import Vector

if not (0 <= SQUASH <= 0.35 and 0 <= BED_DEPTH <= 0.45):
    raise ValueError("Use SQUASH from 0 to 0.35 and BED_DEPTH from 0 to 0.45.")
if not (1 <= SAMPLES <= 512 and 1 <= PERCENT <= 100):
    raise ValueError("Use SAMPLES from 1 to 512 and PERCENT from 1 to 100.")

CORD = 0.019           # Radius of a string.
HALF_WINDOW = 16      # The ball touches at 32 and leaves at 64.


def pose(frame):
    """One slow-motion timing curve, sampled once per frame."""
    offset = abs(frame - 48)
    pulse = cos(pi / 2 * offset / HALF_WINDOW) if offset < HALF_WINDOW else 0.0
    travel = max(0, offset - HALF_WINDOW) * 0.052
    radius_x = 1 - SQUASH * pulse
    depth = BED_DEPTH * pulse
    # The outer edge of the central string sits two cord radii above X = 0.
    center_x = radius_x + 2 * CORD - depth + travel
    bed = pulse if LINK_CONTACT else 0.0
    return center_x, radius_x, bed


if bpy.context.mode != 'OBJECT':
    raise RuntimeError("Switch to Object Mode before running the contact study.")
if type(LINK_CONTACT) is not bool or type(FIBERS) is not bool:
    raise ValueError("Use True or False for LINK_CONTACT and FIBERS.")
if type(SAMPLES) is not int or type(PERCENT) is not int:
    raise ValueError("Use whole numbers for SAMPLES and PERCENT.")

label = "Linked" if LINK_CONTACT else "Frozen strings"
scene = bpy.data.scenes.new("Contact / " + label)
scene.render.engine = 'CYCLES'
scene.cycles.device = 'CPU'
scene.cycles.samples = SAMPLES
scene.cycles.max_bounces = 3
scene.cycles.use_denoising = True
scene.cycles.use_animated_seed = False
scene.render.threads_mode = 'FIXED'
scene.render.threads = 5
scene.frame_start, scene.frame_end = 1, 96
scene.render.fps = 24
scene.render.resolution_x, scene.render.resolution_y = 2560, 1440
scene.render.resolution_percentage = PERCENT
scene.render.image_settings.file_format = 'PNG'
scene.render.image_settings.color_mode = 'RGB'
scene.render.use_overwrite = False
scene.render.filepath = '//contact_' + ('linked' if LINK_CONTACT else 'frozen') + '/frame_'
scene.view_settings.view_transform = 'AgX'
scene.view_settings.look = 'AgX - Medium High Contrast'
scene.world = bpy.data.worlds.new('Ink')
scene.world.node_tree.nodes.get('Background').inputs['Color'].default_value = (0.005, 0.011, 0.023, 1)
for marker, frame in [('In', 12), ('Touch', 32), ('Peak', 48), ('Release', 64), ('Out', 84)]:
    scene.timeline_markers.new(marker, frame=frame)


def add(name, data, location=(0, 0, 0)):
    obj = bpy.data.objects.new(name, data)
    scene.collection.objects.link(obj)
    obj.location = location
    return obj


def surface(name, rgb, roughness, metal=0):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*rgb, 1)

    shader = mat.node_tree.nodes.get('Principled BSDF')
    shader.inputs['Base Color'].default_value = mat.diffuse_color
    shader.inputs['Roughness'].default_value = roughness
    shader.inputs['Metallic'].default_value = metal
    return mat


def mesh(name, verts, faces, *materials):
    data = bpy.data.meshes.new(name)
    data.from_pydata(verts, [], faces)
    data.update()
    for mat in materials:
        data.materials.append(mat)
    data.polygons.foreach_set('use_smooth', [True] * len(faces))
    return add(name, data)


felt = surface('Lime felt', (0.36, 0.58, 0.005), 0.84)
rubber = surface('Ivory seam', (0.93, 0.86, 0.65), 0.62)
nylon = surface('Cool nylon', (0.32, 0.55, 0.75), 0.37, 0.18)
rim = surface('Graphite', (0.037, 0.059, 0.097), 0.26, 0.72)
trim = surface('Copper edge', (0.94, 0.35, 0.069), 0.27, 0.56)

# Fine relief stays attached to the surface as the ball turns.
nodes, links = felt.node_tree.nodes, felt.node_tree.links
noise = nodes.new('ShaderNodeTexNoise')
noise.inputs['Scale'].default_value = 173
noise.inputs['Detail'].default_value = 2
bump = nodes.new('ShaderNodeBump')
bump.inputs['Strength'].default_value = 0.54
bump.inputs['Distance'].default_value = 0.012
shader = nodes.get('Principled BSDF')
shader.inputs['Sheen Weight'].default_value = 0.25
links.new(noise.outputs['Fac'], bump.inputs['Height'])
links.new(bump.outputs[0], shader.inputs['Normal'])


def seam(a):
    # One continuous curved band around the sphere.
    lat = 0.83 * cos(2 * a)
    slope = -1.66 * sin(2 * a) / cos(lat)
    return lat, 0.042 * sqrt(1 + slope * slope)


def point(a, lat):
    return Vector((cos(a) * cos(lat), sin(a) * cos(lat), sin(lat)))


def make_ball():
    verts, faces, slots = [], [], []
    sides, bands = 240, 60
    for i in range(sides):
        a = tau * i / sides
        mid, half = seam(a)
        lo, hi = mid - half, mid + half
        rows = [(-pi / 2 + (lo + pi / 2 - 0.015) * j / bands, 1)
                for j in range(bands + 1)]
        rows += [(lo, 0.990), (mid, 0.997), (hi, 0.990)]
        rows += [(hi + 0.015 + (pi / 2 - hi - 0.015) * j / bands, 1)
                 for j in range(bands + 1)]
        n = len(rows)
        for j, (lat, radius) in enumerate(rows):
            verts.append(point(a, lat) * radius)
            if j:
                k, m = i * n + j, (i + 1) % sides * n + j
                faces.append((k - 1, m - 1, m, k))
                slots.append(int(j in (bands + 2, bands + 3)))
    obj = mesh('Ball / rolling seam', verts, faces, felt, rubber)
    obj.data.polygons.foreach_set('material_index', slots)
    return obj


def add_fibers(parent):
    # Seeded, tapered ribbons. Their roots rotate and squash with the shell.
    rng = random.Random(48)
    verts, faces = [], []
    from math import asin
    for _ in range(82000):
        a, lat = rng.uniform(0, tau), asin(rng.uniform(-1, 1))
        mid, half = seam(a)
        if abs(lat - mid) < half + 0.012:
            continue
        normal = point(a, lat)
        tangent = Vector((-sin(a), cos(a), 0))
        angle = rng.uniform(0, tau)
        lean = tangent * cos(angle) + normal.cross(tangent) * sin(angle)
        side = lean.cross(normal) * 0.00145
        h = rng.uniform(0.006, 0.024)
        root = normal * 0.998
        tip = normal * (1 + h) + lean * 0.022
        k = len(verts)
        verts.extend([root - side, root + side, tip])
        faces.append((k, k + 1, k + 2))
    obj = mesh('Felt / individual fibers', verts, faces, felt)
    obj.parent = parent


def make_bed():
    # Weave two families of tubes. Each endpoint stays on the oval.
    verts, pressed, faces = [], [], []
    pitch, sides, steps = 0.424, 10, 160
    for vertical, count in [(True, 9), (False, 11)]:
        for line in range(-count, count + 1):
            fixed = line * pitch
            limit, length = (3.95, 4.85) if vertical else (4.85, 3.95)
            end = length * sqrt(1 - (fixed / limit) ** 2)
            for j in range(steps + 1):
                t = end * (2 * j / steps - 1)
                y, z = (fixed, t) if vertical else (t, fixed)
                weave = CORD * cos(pi * (line + t / pitch)) * (1 if vertical else -1)
                weight = exp(-0.49 * (y*y + z*z)) * (1 - (t/end)**4)
                for i in range(sides):
                    a = tau * i / sides
                    x = weave + CORD * cos(a)
                    d = CORD * sin(a)
                    xyz = (x, y + d, z) if vertical else (x, y, z - d)
                    k, m = len(verts), len(verts) + (1 if i + 1 < sides else 1 - sides)
                    verts.append(xyz)
                    pressed.append((x - BED_DEPTH * weight, xyz[1], xyz[2]))
                    if j:
                        faces.append((k - sides, m - sides, m, k))
    obj = mesh('String bed / fixed ends', verts, faces, nylon)
    obj.shape_key_add(name='Basis')
    key = obj.shape_key_add(name='Pocket')
    key.data.foreach_set('co', [v for p in pressed for v in p])
    return key


def oval(name, x, offset, width, height, mat):
    verts, faces = [], []
    steps, sides = 360, 24
    for j in range(steps):
        t = tau * j / steps
        for i in range(sides):
            a = tau * i / sides
            d = offset + height * sin(a)
            verts.append((x + width * cos(a), (3.95 + d) * cos(t), (4.85 + d) * sin(t)))
            k, m = len(verts) - 1, j * sides + (i + 1) % sides
            faces.append((k, m, (m + sides) % (steps*sides), (k + sides) % (steps*sides)))
    return mesh(name, verts, faces, mat)


def aim(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat('-Z', 'Y').to_euler()


def softbox(name, xyz, energy, span, color):
    lamp = bpy.data.lights.new(name, type='AREA')
    lamp.energy, lamp.size, lamp.color = energy, span, color
    aim(add(name, lamp, xyz), (0.65, 0, 0))


hub = add('Impact / X axis', None)
ball = make_ball()
ball.parent = hub
if FIBERS:
    add_fibers(ball)
pocket = make_bed()
oval('Racket / hoop', 0, 0.085, 0.27, 0.133, rim)
oval('Racket / inlay', 0.235, 0.02, 0.016, 0.016, trim)
softbox('Key', (3.4, -4.6, 5.8), 575, 3.7, (1, 0.92, 0.76))
softbox('Edge', (-1.7, 3, 3.1), 870, 2.6, (0.72, 0.86, 1))
softbox('Bounce', (4.7, 1.3, -1), 160, 2.1, (1, 0.77, 0.52))
camera = add('Contact / side view', bpy.data.cameras.new('Prime'))
scene.camera = camera
camera.data.lens = 83
camera.data.dof.use_dof = True
camera.data.dof.aperture_fstop = 0.78
camera.data.dof.focus_object = hub

for frame in range(1, 97):
    x, rx, bed = pose(frame)
    hub.location.x = x
    hub.scale = (rx, 1 + 0.36 * (1 - rx), 1 + 0.36 * (1 - rx))
    ball.rotation_euler = (0.44, -0.33 + 0.024 * (frame - 48), 0.79)
    pocket.value = bed
    hub.keyframe_insert('location', frame=frame)
    hub.keyframe_insert('scale', frame=frame)
    ball.keyframe_insert('rotation_euler', frame=frame)
    pocket.keyframe_insert('value', frame=frame)
    target = (0.12 + 0.55 * x, 0, -0.08)
    camera.location = (3.49 + 1.58 * cos(pi * (frame - 48) / 48), -11.8, 1.55 - frame * 0.022)
    aim(camera, target)
    camera.keyframe_insert('location', frame=frame)
    camera.keyframe_insert('rotation_euler', frame=frame)

if bpy.context.window:
    bpy.context.window.scene = scene
scene.frame_set(48)
print('Ready /', scene.name, '/ Frame 48 / F12 for a still.')
