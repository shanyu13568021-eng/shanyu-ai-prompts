"""Grow a keyboard around the Z axis. Blender 5.1."""
RISE_PER_TURN = 1.35  # Try 0.85. Compare both scenes at frame 96.
KEYS_PER_TURN = 24   # Count white keys. Leave this fixed for the comparison.

if not 0.8 <= RISE_PER_TURN <= 1.4:
    raise ValueError("Use 0.8 to 1.4 for RISE_PER_TURN with this camera.")
if KEYS_PER_TURN != 24:
    raise ValueError("This study uses 24 white keys per turn. Edit RISE_PER_TURN.")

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


scene = new_scene(f"Spiral - rise {RISE_PER_TURN}")
ivory = material("Porcelain", (0.75, 0.81, 0.85), rough=0.22)
ebony = material("Ebony", (0.007, 0.011, 0.016), rough=0.20)
brass = material("Brass", (0.85, 0.43, 0.12), 0.83, 0.21)
bronze = material("Bronze", (0.51, 0.18, 0.069), 0.82, 0.32)
steel = material("Steel", (0.38, 0.54, 0.66), 0.92, 0.19)
slate = material("Slate", (0.01, 0.019, 0.036), 0.65, 0.31)
box("Stage", (0, 0, -0.48), (120, 120, 0.20), slate)

inner_radius = 1.47
step = tau / KEYS_PER_TURN


def wedge(parent, name, start, end, center, width, bottom, top, mat, edge):
    """Make one tapered piece. Angles are local to its parent socket."""
    bm = bmesh.new()
    a, b = center - width / 2, center + width / 2
    corners = [(start, a), (end, a), (end, b), (start, b)]
    vertices = [bm.verts.new((r * cos(theta) - inner_radius, r * sin(theta), z))
                for z in (bottom, top) for r, theta in corners]
    for face in [(3, 2, 1, 0), (4, 5, 6, 7),
                 (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]:
        bm.faces.new([vertices[j] for j in face])
    return finish(name, bm, mat, (0, 0, 0), parent, edge)


def inner_rail(socket, height):
    # Neighboring rail ends meet half a step above and below the socket.
    def end(sign):
        a = sign * step / 2
        dz = sign * RISE_PER_TURN / (2 * KEYS_PER_TURN)
        return (1.40 * cos(a) - inner_radius, 1.40 * sin(a), height + dz)
    rod("Rail", end(-1), end(1), 0.025, brass, socket)


def reveal(socket, i):
    # One group of 24 fills 32 frames. A new group waits for the next frame.
    group, offset = divmod(i, KEYS_PER_TURN)
    boundary = 32 * group
    end = boundary + (offset + 1) * 32 / KEYS_PER_TURN
    start = max(1, boundary, end - 3.2)
    if i == 0:
        return
    socket.scale = (0, 0, 0)
    socket.keyframe_insert("scale", frame=start)
    socket.scale = (1, 1, 1)
    socket.keyframe_insert("scale", frame=end)


# One index controls the angle AND the height. The radius stays constant.
for i in range(3 * KEYS_PER_TURN):
    turns = i / KEYS_PER_TURN
    angle = tau * turns
    z = RISE_PER_TURN * turns
    x = inner_radius * cos(angle)
    y = inner_radius * sin(angle)
    socket = place(f"Socket {i + 1:02d}", None, (x, y, z))
    socket.rotation_euler.z = angle

    wedge(socket, "White key", 1.47, 3.49, 0, 0.96 * step, -0.07, 0.07, ivory, 0.015)
    wedge(socket, "Shoe", 1.31, 3.45, 0, 0.99 * step, -0.18, -0.07, ebony, 0.010)
    wedge(socket, "Edge trim", 1.33, 3.46, 0, 0.98 * step, -0.118, -0.099, bronze, 0.004)
    # C D E F G A B repeat. The raised keys fall before D, E, G, A and B.
    if i % 7 in (1, 2, 4, 5, 6):
        wedge(socket, "Black key", 1.53, 2.71, -step / 2, 0.46 * step,
              0.07, 0.253, ebony, 0.019)

    rod("Post", (-0.07, 0, -0.28), (-0.07, 0, 0.42), 0.029, steel, socket)
    rod("Pin cap", (-0.07, 0, 0.404), (-0.07, 0, 0.449), 0.046, brass, socket)
    inner_rail(socket, 0.04)
    inner_rail(socket, 0.33)
    reveal(socket, i)

# The camera path and lighting stay fixed between experiments.
softbox("North", (-4.5, 1, 7.5), (0, 0, 2), 850, (0.59, 0.76, 1.0), 6.5, 2)
softbox("Key light", (4.2, -4, 7.8), (0, 0, 2), 780, (0.87, 0.95, 1.0), 5.2, 3)
softbox("Gold edge", (-1.1, 6.1, 4.9), (0, 0, 2), 660, (1.0, 0.58, 0.25), 3, 1.8)
view = camera((15, 2, 7), (0, 0, 2), 55)
for frame, azimuth, distance, height, target in [
    (1, -20, 8.3, 2.9, (2.18, 0.2, -0.025)),
    (18, 3, 13.9, 5.0, (0.0, 0.6, 0.08)),
    (32, 16, 15.1, 5.3, (0, 0, 0.20)),
    (64, 37, 17.4, 6.6, (0, 0, 0.92)),
    (96, 56, 19.4, 7.9, (0, 0, 1.48)),
]:
    a = radians(azimuth)
    view.location = (distance * cos(a), distance * sin(a), height)
    aim(view, target)
    view.keyframe_insert("location", frame=frame)
    view.keyframe_insert("rotation_euler", frame=frame)

for n in (1, 2, 3):
    scene.timeline_markers.new(f"{n * KEYS_PER_TURN} white keys", frame=32 * n)
show(1)
