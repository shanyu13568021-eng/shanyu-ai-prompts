"""Shanyu / E03   A four-second perfume study for Blender 5.1.
Open in the Scripting workspace. Run Script, then F12.
Each run creates a new scene. This script never renders or saves a file.
"""
TEST_LIGHT = True  # False removes the front reflection.
KEY_WIDTH = 0.94   # Try 0.47 only after turning off TEST_LIGHT.
FINISH = 'COPPER'
PERCENT = 50              # 50 gives 1280 x 720. Use 100 for 2560 x 1440.
SAMPLES = 16              # Try 64 after the look is locked.

import bpy
import math
from mathutils import Vector
from math import cos, sin, pi, tau

METALS = {'COPPER': (0.96, 0.32, 0.115), 'SILVER': (0.81, 0.87, 0.94)}
if FINISH not in METALS:
    raise ValueError("Choose 'COPPER' or 'SILVER' in FINISH.")
if not 1 <= PERCENT <= 100 or not 1 <= SAMPLES <= 512:
    raise ValueError("Use 1 to 100 for PERCENT and 1 to 512 for SAMPLES.")

assert isinstance(TEST_LIGHT, bool) and 0.1 <= KEY_WIDTH <= 2
scene = bpy.data.scenes.new('Lighting / ' + ('Glare' if TEST_LIGHT else 'Clear') + ' / ' + str(KEY_WIDTH))
scene.render.engine = 'CYCLES'
scene.cycles.device = 'CPU'
scene.cycles.samples = SAMPLES
scene.cycles.use_denoising = True
scene.cycles.max_bounces = 8
scene.cycles.transmission_bounces = 6
scene.cycles.glossy_bounces = 4
scene.cycles.sample_clamp_indirect = 3.0
scene.cycles.use_animated_seed = False
scene.render.resolution_x, scene.render.resolution_y = 2560, 1440
scene.render.resolution_percentage = PERCENT
scene.render.fps = 24
scene.frame_start, scene.frame_end = 1, 96
scene.render.image_settings.file_format = 'PNG'
scene.render.image_settings.color_mode = 'RGB'
scene.render.image_settings.color_depth = '16'
scene.render.use_overwrite = False
scene.render.filepath = '//afterglow_' + FINISH.lower() + '/frame_'
scene.view_settings.view_transform = 'AgX'
scene.view_settings.look = 'AgX - Medium High Contrast'
scene.world = bpy.data.worlds.new('Midnight')
scene.world.color = (0.012, 0.016, 0.025)


def link(name, data, location=(0, 0, 0)):
    obj = bpy.data.objects.new(name, data)
    scene.collection.objects.link(obj)
    obj.location = location
    return obj


def surface(name, color, rough, metal=0, glass=0, coat=0, glow=0, ior=1.46):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1)
    mat.use_nodes = True
    shader = mat.node_tree.nodes.get('Principled BSDF')
    for prop, value in {
        'Base Color': (*color, 1), 'Metallic': metal, 'Roughness': rough,
        'Transmission Weight': glass, 'IOR': ior, 'Coat Weight': coat,
        'Coat Roughness': 0.065, 'Emission Color': (*color, 1),
        'Emission Strength': glow,
    }.items():
        shader.inputs[prop].default_value = value
    return mat


def shape(name, verts, faces, mat):
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    mesh.materials.append(mat)
    return link(name, mesh)


def lathe(name, profile, mat, depth=1, power=1, flutes=0):
    # Each profile row describes one horizontal cross section (height, radius).
    sides = 768 if flutes else 192
    verts, faces = [], []
    for j, (z, radius) in enumerate(profile):
        for i in range(sides):
            a = tau * i / sides
            r = radius + flutes * (0.5 - 0.5 * cos(96 * a))
            x = math.copysign(abs(cos(a)) ** power, cos(a))
            y = math.copysign(abs(sin(a)) ** power, sin(a))
            verts.append((r * x, r * y * depth, z))
            if j:
                k, m = (j - 1) * sides + i, (j - 1) * sides + (i + 1) % sides
                faces.append((k, m, m + sides, k + sides))
    faces += [tuple(reversed(range(sides))), tuple(range(len(verts) - sides, len(verts)))]
    obj = shape(name, verts, faces, mat)
    for poly in obj.data.polygons:
        poly.use_smooth = len(poly.vertices) == 4
    return obj


def band(name, z, height, radius, bevel, mat, flutes=0):
    profile = []
    for j in range(9):
        angle = -pi / 2 + pi * j / 8
        center = z + bevel if j < 4 else z + height - bevel
        if j == 4:
            profile.append((z + bevel, radius))
        profile.append((center + bevel * sin(angle), radius - bevel + bevel * cos(angle)))
    return lathe(name, profile, mat, flutes=flutes)


def aim(obj, point):
    obj.rotation_euler = (Vector(point) - obj.location).to_track_quat('-Z', 'Y').to_euler()


def strip(name, xyz, width, height, watts, rgb, target=(0, 0, 1.55)):
    lamp = bpy.data.lights.new(name, 'AREA')
    lamp.shape = 'RECTANGLE'
    lamp.size, lamp.size_y = width, height
    lamp.energy, lamp.color = watts, rgb
    obj = link(name, lamp, xyz)
    aim(obj, target)
    return obj


# Materials. Only the ribbed lid reads FINISH.
lid = surface('Cap / ' + FINISH.title(), METALS[FINISH], .225, 1, coat=.12)
foil = surface('Burnished brass', (.84, .43, .14), .205, .96)
obsidian = surface('Black enamel', (.009, .010, .016), .21, .45, coat=.35)
stone = surface('Slate', (.022, .023, .028), .34, .42)
glass = surface('Crystal', (.98, .93, .83), .045, glass=1, ior=1.49)
perfume = surface('Amber', (.866, .243, .018), .125, glass=.84, coat=.15, ior=1.32)
ink = surface('Silk ink', (.99, .85, .58), .31, metal=.19, glow=.52)
back = surface('Backdrop', (.014, .017, .027), .96)
black = surface('Shadow', (.004, .007, .009), .72)

# A solid crystal shell and a separate, stylized liquid insert.
lathe('Glass', [(0, .88), (.008, .93), (.034, .958), (.075, .977),
    (.17, .987), (1.80, .987), (1.908, .982), (1.976, .96), (2.032, .92),
    (2.073, .857), (2.099, .774), (2.117, .535), (2.144, .355),
    (2.167, .30), (2.215, .292)], glass, .585, .325)
lathe('Eau de parfum', [(.175, .66), (.186, .782), (.213, .834), (.278, .87),
    (.32, .877), (1.819, .877), (1.85, .87), (1.865, .85), (1.85, .792)],
    perfume, .527, .34)
band('Neck ring', 2.157, .125, .343, .013, foil)
band('Seat', 2.248, .114, .407, .016, obsidian)
band('Witness line', 2.304, .018, .414, .004, foil)
band('Cap foot', 2.344, .062, .49, .013, lid)
band('Fine fluting', 2.402, .577, .477, .01, lid, .013)
band('Cap bevel', 2.976, .081, .49, .021, lid)
band('Onyx inset', 3.054, .006, .399, .002, obsidian)
band('Crown', 3.059, .004, .128, .001, lid)

# Front lettering stays within the flat part of the flask.
def print_on_glass(text, z, size, spacing):
    font = bpy.data.curves.new('Ink / ' + text, 'FONT')
    font.body, font.size, font.space_character = text, size, spacing
    font.align_x = font.align_y = 'CENTER'
    font.extrude = .001
    font.bevel_depth = .0004
    font.materials.append(ink)
    obj = link(text, font, (0, -.5778, z))
    obj.rotation_euler.x = pi / 2


print_on_glass('AFTERGLOW', 1.257, .191, 1.23)
print_on_glass('N° 03', 1.52, .097, 1.22)
print_on_glass('EAU DE PARFUM', 1.027, .073, 1.42)

# Three-piece pedestal, reflective floor and dusk background.
band('Foot', -.395, .321, 2.16, .023, obsidian)
band('Inlay', -.088, .017, 2.16, .006, foil)
band('Plinth', -.072, .072, 2.16, .02, stone)
face = [(0, 1, 2, 3)]
shape('Floor', [(-24,-20,-.395), (24,-20,-.395), (24,15,-.395), (-24,15,-.395)], face, black)
shape('Sweep', [(-24,5,-3), (24,5,-3), (24,5,20), (-24,5,20)], face, back)
if TEST_LIGHT:
    strip('Test light', (.90, -3.8, .92), .80, 3.1, 440, (1,.91,.82), (0,-.5,1.32))
strip('Tall key', (-3.7,-2.8,3.6), KEY_WIDTH, 4.5, 177, (1,.85,.73))
strip('Edge', (3.2,1.8,2.25), .24, 3.4, 155, (1,.65,.35))
strip('Proscenium', (2.65,-2.55,4.5), .89, 3.3, 92, (.76,.87,1))
strip('Top silk', (-.46,.45,5.8), 3.6, .9, 91, (1,.90,.83))
strip('Amber return', (-1.65,2.35,2.3), .32, 2.1, 71, (1,.61,.22))
strip('Backdrop fan', (1.35,2.95,3.95), 2.75, 1.25, 123, (.45,.68,1), (.65,5,1.63))

# A warm return fades into the label's dark background.
nodes = perfume.node_tree.nodes
links = perfume.node_tree.links
uv = nodes.new('ShaderNodeTexCoord')
xyz = nodes.new('ShaderNodeSeparateXYZ')
fade = nodes.new('ShaderNodeValToRGB')
fade.color_ramp.interpolation = 'EASE'
fade.color_ramp.elements[0].color = (.84, .167, .008, 1)
fade.color_ramp.elements[1].color = (.005, .0005, .0001, 1)
fade.color_ramp.elements[1].position = .49
links.new(uv.outputs['Generated'], xyz.inputs[0])
links.new(xyz.outputs['Z'], fade.inputs[0])
links.new(fade.outputs[0], nodes['Principled BSDF'].inputs['Emission Color'])
nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .37
# Camera glides on an arc. Smoothstep eases into both ends.
cam = link('Arc / 23 degrees', bpy.data.cameras.new('Portrait prime'))
scene.camera = cam
cam.data.lens = 74
cam.data.dof.use_dof = True
cam.data.dof.aperture_fstop = 3.2
cam.data.dof.focus_object = link('Focus / lettering', None, (0,-.42,1.62))
for frame in range(1, 97):
    t = (frame - 1) / 95
    u = t * t * (3 - 2 * t)
    theta = math.radians(-16 + 23 * u)
    distance = 14.25 - .85 * u
    cam.location = (distance * sin(theta), -distance * cos(theta), 2.69 - 1.08 * u)
    aim(cam, (0,0,1.44 + .045*u))
    cam.keyframe_insert(data_path='location', frame=frame)
    cam.keyframe_insert(data_path='rotation_euler', frame=frame)
scene.frame_set(1)
if bpy.context.window:
    bpy.context.window.scene = scene
print('Ready /', scene.name, '/ Frame 1 / Press F12 for a preview.')
