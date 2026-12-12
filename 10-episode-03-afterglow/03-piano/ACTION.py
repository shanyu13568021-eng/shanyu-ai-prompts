"""A single piano key, a lifting post and a hammer. Blender 5.1."""
STRIKE_FRAME = 32  # Try 48. Run again and compare both scenes at frame 32.

if not 16 <= STRIKE_FRAME <= 60 or not isinstance(STRIKE_FRAME, int):
    raise ValueError("Choose an integer from 16 to 60 for STRIKE_FRAME.")

# Every run makes a scene. No files are written, and other scenes are kept.
from math import cos, sin, tau, radians, asin
import bpy
import bmesh
from mathutils import Vector, Matrix


def new_scene(label):
    if bpy.context.mode != "OBJECT":
        raise RuntimeError("Switch to Object Mode before running this lesson.")
    s = bpy.data.scenes.new(label)
    bpy.context.window.scene = s
    s.frame_start, s.frame_end, s.render.fps = 1, 96, 24
    s.render.resolution_x, s.render.resolution_y = 2560, 1440
    s.render.resolution_percentage = 100
    s.render.engine = 'CYCLES'
    s.render.threads_mode, s.render.threads = 'FIXED', 5
    s.cycles.device = 'CPU'
    s.cycles.samples = 24
    s.cycles.max_bounces = 4
    s.cycles.use_denoising = True
    s.cycles.denoiser = 'OPENIMAGEDENOISE'
    s.cycles.denoising_use_gpu = False
    s.view_settings.view_transform = 'AgX'
    s.view_settings.look = 'AgX - Medium High Contrast'
    s.world = bpy.data.worlds.new("Midnight studio")
    s.world.color = (0.011, 0.019, 0.038)
    return s


def material(name, color, metal=0.0, rough=0.34):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1)
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1)
    bsdf.inputs["Metallic"].default_value = metal
    bsdf.inputs["Roughness"].default_value = rough
    return m


def place(name, data, xyz, parent=None):
    obj = bpy.data.objects.new(name, data)
    scene.collection.objects.link(obj)
    obj.parent = parent
    obj.location = xyz
    if data is None:
        obj.empty_display_size = 0.10
    return obj


def finish(name, bm, mat, at, parent, edge):
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    mesh.materials.append(mat)
    obj = place(name, mesh, at, parent)
    if edge:
        bevel = obj.modifiers.new("Soft edges", 'BEVEL')
        bevel.width, bevel.segments = edge, 3
        bevel.harden_normals = True
        obj.modifiers.new("Face normals", 'WEIGHTED_NORMAL')
    return obj


def box(name, xyz, size, mat, parent=None, edge=0.016):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1, matrix=Matrix.Diagonal((*size, 1)))
    return finish(name, bm, mat, xyz, parent, edge)


def rod(name, start, end, radius, mat, parent=None):
    a, b = Vector(start), Vector(end)
    v = b - a
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=48,
                          radius1=radius, radius2=radius, depth=v.length)
    for face in bm.faces:
        face.smooth = len(face.verts) == 4
    obj = finish(name, bm, mat, (a + b) / 2, parent, min(0.005, radius / 9))
    obj.rotation_euler = v.to_track_quat('Z', 'Y').to_euler()
    return obj


def aim(obj, point):
    obj.rotation_euler = (Vector(point) - obj.location).to_track_quat('-Z', 'Y').to_euler()


def softbox(name, position, target, watts, color, width, height):
    data = bpy.data.lights.new(name, 'AREA')
    data.energy, data.color = watts, color
    data.shape, data.size, data.size_y = 'RECTANGLE', width, height
    aim(place(name, data, position), target)


def camera(position, target, lens):
    data = bpy.data.cameras.new("Lesson camera")
    data.lens = lens
    scene.camera = place("Lesson camera", data, position)
    aim(scene.camera, target)
    return scene.camera


def show(frame):
    scene.frame_set(frame)
    bpy.context.view_layer.update()
    print(f"{scene.name} ready at frame {frame}. Press Numpad 0 in Layout.")


scene = new_scene(f"Action - strike at {STRIKE_FRAME}")
ivory = material("Ivory", (0.82, 0.80, 0.71), rough=0.22)
ebony = material("Lacquer", (0.009, 0.012, 0.019), rough=0.18)
maple = material("Maple", (0.42, 0.18, 0.056))
walnut = material("Walnut", (0.26, 0.093, 0.038))
brass = material("Brass", (0.84, 0.42, 0.11), 0.88, 0.23)
steel = material("Steel", (0.61, 0.72, 0.85), 0.68, 0.28)
gunmetal = material("Blue steel", (0.043, 0.064, 0.097), 0.68)
felt = material("Felt", (0.86, 0.46, 0.14), rough=0.79)
underfelt = material("Underfelt", (0.42, 0.044, 0.013), rough=0.84)
slate = material("Slate", (0.011, 0.019, 0.034), 0.42, 0.31)

# The front of the key is on the left. Both hinges turn about their local Y axis.
key = place("Key pivot", None, (-0.63, 0, 0.86))
hammer = place("Hammer pivot", None, (0.29, 0, 1.90))
jack = place("Lifting post", None, (0.72, 0, 0.86))
rest, held, hit = map(radians, (-12, 7, 21))
tail = 1.35
head_x, head_z, head_radius = 2.95, 0.36, 0.50


def roller_bottom(angle):
    return hammer.location.z + 0.45 * sin(angle) - 0.08 * cos(angle) - 0.117


def pin(name, x, z, radius, depth, mat, parent=None):
    return rod(name, (x, -depth / 2, z), (x, depth / 2, z), radius, mat, parent)


# Key bed, balance pin, and neighboring keys for scale.
box("Studio wall", (0, 9, 3.5), (60, 0.18, 20), slate)
box("Stage", (0, 0, -0.18), (80, 80, 0.30), slate)
box("Key bed", (-1.07, 1.80, 0.10), (6.50, 4.92, 0.25), ebony, edge=0.055)
box("Bed binding", (-1.07, -0.664, 0.14), (6.36, 0.018, 0.022), brass, edge=0.003)
box("Rear cradle", (-1.30, 2.25, 0.49), (4.24, 3.81, 0.55), gunmetal)
box("Landing pad", (-3.85, 0, 0.310), (0.22, 0.45, 0.170), underfelt)
for i in range(1, 8):
    y = 0.56 * i
    box("Neighbor", (-1.55, y, 0.86), (4.96, 0.54, 0.20), walnut)
    box("White key", (-2.37, y, 1.02), (3.38, 0.54, 0.12), ivory)
    if i in (1, 2, 4, 5, 6):
        box("Black key", (-1.67, y + 0.28, 1.20), (1.91, 0.32, 0.24), ebony)
box("Support", (-0.63, 0, 0.47), (0.48, 0.49, 0.49), gunmetal)
box("Lever", (-0.92, 0, 0), (4.96, 0.54, 0.20), maple, key)
box("Playing surface", (-1.74, 0, 0.16), (3.38, 0.54, 0.12), ivory, key)
box("Front lip", (-3.42, 0, 0.035), (0.044, 0.54, 0.30), ivory, key, 0.009)
box("Side inlay", (-0.92, -0.271, -0.022), (4.88, 0.004, 0.028), walnut, key, 0.001)
pin("Balance bearing", -0.63, 0.86, 0.163, 0.566, brass)
pin("Balance pin", -0.63, 0.86, 0.103, 0.600, gunmetal)
pin("Pin center", -0.63, 0.86, 0.045, 0.618, steel)

# The post follows the key tail. Its top touches the roller at rest and on hold.
length = roller_bottom(rest) - key.location.z
rod("Post shaft", (0, 0, 0.09), (0, 0, length - 0.065), 0.064, brass, jack)
rod("Thread collar", (0, 0, 0.09), (0, 0, 0.24), 0.097, gunmetal, jack)
box("Post shoe", (0, 0, length - 0.049), (0.31, 0.31, 0.098), walnut, jack)
pin("Roller", 0.45, -0.08, 0.117, 0.294, ebony, hammer)
pin("Roller axle", 0.45, -0.08, 0.041, 0.32, steel, hammer)
box("Flange post", (0.29, 0.38, 1.50), (0.21, 0.17, 1.08), gunmetal)
rod("Bearing seat", (0.29, 0.20, 1.90), (0.29, 0.32, 1.90), 0.11, gunmetal)
pin("Hammer hinge", 0.29, 1.90, 0.149, 0.51, brass)
pin("Hinge center", 0.29, 1.90, 0.078, 0.55, gunmetal)
pin("Hinge screw", 0.29, 1.90, 0.044, 0.59, steel)
rod("Shank", (0, 0, 0), (3.05, 0, 0), 0.077, maple, hammer)
rod("Ferrule", (0.07, 0, 0), (0.28, 0, 0), 0.099, walnut, hammer)
for x in (0.30, 0.36, 2.64, 2.70):
    rod("Shank ring", (x, 0, 0), (x + 0.024, 0, 0), 0.081, brass, hammer)
rod("Head collar", (2.78, 0, 0), (3.08, 0, 0), 0.121, walnut, hammer)

# Each oval is a layer of the head. The felt stands upright on the strike frame.
for name, mat, width, height, depth in [
    ("Crown", felt, 0.326, head_radius, 0.302),
    ("Felt lining", underfelt, 0.245, 0.402, 0.309),
    ("Head core", maple, 0.179, 0.309, 0.316),
]:
    layer = pin(name, head_x, head_z, 1, depth, mat, hammer)
    layer.rotation_euler = (radians(90), hit, 0)
    layer.scale = (width, height, 1)
pin("Core pin", head_x, head_z, 0.035, 0.34, brass, hammer)

# Place the underside of the wire exactly at the top of the felt.
crown_z = hammer.location.z + head_x * sin(hit) + head_z * cos(hit) + head_radius
wire_z = crown_z + 0.017
rod("String", (-15, 0, wire_z), (15, 0, wire_z), 0.017, steel)
for y in (0.56, 1.12, 1.68):
    rod("Neighbor string", (-15, y, wire_z), (15, y, wire_z), 0.012, gunmetal)

# Contact is prescribed by the pose. A short free swing separates the two pivots.
def ease(t):
    t = min(1, max(0, t))
    return t * t * (3 - 2 * t)


for frame in range(1, 97):
    t = frame - STRIKE_FRAME
    press = ease((frame - 1) / (STRIKE_FRAME - 5))
    release = ease((t - 16) / (80 - STRIKE_FRAME))
    supported_angle = rest + (held - rest) * (press - release)
    lift = roller_bottom(supported_angle) - roller_bottom(rest)
    key.rotation_euler.y = -asin(lift / tail)
    jack.location.z = key.location.z + lift
    jack.location.x = key.location.x + tail * cos(key.rotation_euler.y)
    swing = (max(0, 1 + t / 4) ** 2 if t <= 0 else max(0, 1 - t / 12) ** 2)
    hammer.rotation_euler.y = -(supported_angle + (hit - held) * swing)
    key.keyframe_insert("rotation_euler", index=1, frame=frame)
    jack.keyframe_insert("location", frame=frame)
    hammer.keyframe_insert("rotation_euler", index=1, frame=frame)

for name, frame in [("Rest", 1), ("Strike", STRIKE_FRAME),
                    ("Rebound", STRIKE_FRAME + 12), ("Reset", 96)]:
    scene.timeline_markers.new(name, frame=frame)

softbox("Key light", (-3, -3.6, 7.2), (0, 0, 1), 580, (1.0, 0.86, 0.70), 6, 3)
softbox("Rim", (2, 3, 6), (0, 0, 1), 830, (0.44, 0.69, 1.0), 6, 0.94)
softbox("Bounce", (4, -3, 2.4), (2, 0, 2), 130, (0.78, 0.87, 1.0), 3, 3)
view = camera((-4, -17, 4.35), (-0.25, 0, 1.82), 67)
for frame, x in [(1, -4.1), (96, -2.1)]:
    view.location.x = x
    aim(view, (-0.25, 0, 1.82))
    view.keyframe_insert("location", frame=frame)
    view.keyframe_insert("rotation_euler", frame=frame)

show(1)
