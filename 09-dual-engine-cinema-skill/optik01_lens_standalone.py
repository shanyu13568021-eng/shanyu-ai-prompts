"""
@OPCshanyu Episode 2 — Procedural OPTIK-01 50mm f/1.2 Cinema Lens (Blender 5.1+ Cycles OptiX v5.0)
Museum-grade deterministic optical cinema lens built 100% in Python:
  - Knurled anodized black aluminum + brushed titanium collar + glowing amber witness pin
  - True 3D engraved optical typography (OPTIK-01 · 50mm · 1:1.2 · ASPH & barrel f-stop scale)
  - Thin-shell Fresnel multi-coated optical glass (crystal-clear center showing internal iris + emerald/amber grazing sheen!)
  - Physically bounded 9-blade mechanical iris (100% inside barrel; 1-line edit APERTURE_F = 1.2 -> 5.6!)
  - Exact camera-locked passes: --mode hero | clay | iris_close | iso_wide
  - Uses opc_cycles_studio.py v5.0: 32-bit Softbox World, GPU Fog Glow, Light Linking, 16-bit PNG, RTX 3090 GPU Lock.
"""
import bpy
import bmesh
import math
import os
import sys
import time
from pathlib import Path
from mathutils import Vector

def speed_ramp(t, v_start=0.26):
    x = max(0.0, min(1.0, float(t)))
    smooth = x * x * x * (x * (x * 6.0 - 15.0) + 10.0)
    return v_start * x + (1.0 - v_start) * smooth


def get_principled_bsdf(nt):
    for node in nt.nodes:
        if node.type == "BSDF_PRINCIPLED":
            return node
    out = next((n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"), None) or nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return bsdf


def setup_studio_world(scene, bg_rgba=(0.0008, 0.0010, 0.0015, 1.0), bg_strength=0.35, softbox_strength=1.35):
    w = bpy.data.worlds.new("OPTIK_Studio_World")
    scene.world = w
    if bpy.app.version < (5, 0, 0):
        w.use_nodes = True
    nt = w.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputWorld")
    mix = nt.nodes.new("ShaderNodeMixShader")
    lp = nt.nodes.new("ShaderNodeLightPath")
    bg_cam = nt.nodes.new("ShaderNodeBackground")
    bg_cam.inputs["Color"].default_value = bg_rgba
    bg_cam.inputs["Strength"].default_value = bg_strength
    bg_ref = nt.nodes.new("ShaderNodeBackground")
    bg_ref.inputs["Color"].default_value = (0.28, 0.30, 0.34, 1.0)
    bg_ref.inputs["Strength"].default_value = softbox_strength
    nt.links.new(lp.outputs["Is Camera Ray"], mix.inputs["Fac"])
    nt.links.new(bg_ref.outputs["Background"], mix.inputs[1])
    nt.links.new(bg_cam.outputs["Background"], mix.inputs[2])
    nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])


def setup_cinema_compositor(scene, glare_strength=0.14, glare_threshold=1.35, lens_dispersion=0.0018):
    if hasattr(scene.render, "compositor_device"):
        try:
            scene.render.compositor_device = "GPU"
        except Exception:
            pass
    if hasattr(scene, "compositing_node_group"):
        ng = bpy.data.node_groups.new("OPTIK_Comp", "CompositorNodeTree")
        scene.compositing_node_group = ng
        try:
            ng.interface.new_socket(name="Image", in_out="OUTPUT", socket_type="NodeSocketColor")
        except Exception:
            pass
        nt = ng
        out = nt.nodes.new("NodeGroupOutput")
    else:
        scene.use_nodes = True
        nt = scene.node_tree
        nt.nodes.clear()
        out = nt.nodes.new("CompositorNodeComposite")
    rl = nt.nodes.new("CompositorNodeRLayers")
    glare = nt.nodes.new("CompositorNodeGlare")
    try:
        glare.inputs["Type"].default_value = "Fog Glow"
        glare.inputs["Quality"].default_value = "High"
        glare.inputs["Threshold"].default_value = float(glare_threshold)
        glare.inputs["Strength"].default_value = float(glare_strength)
    except Exception:
        try:
            glare.glare_type = "FOG_GLOW"
            glare.quality = "HIGH"
            glare.threshold = float(glare_threshold)
            glare.mix = -0.82
        except Exception:
            pass
    nt.links.new(rl.outputs["Image"], glare.inputs["Image"])
    nt.links.new(glare.outputs["Image"], out.inputs["Image"])


def apply_light_linking(light_obj, target_objs, collection_name="LinkedTarget"):
    col = bpy.data.collections.new(collection_name)
    for o in target_objs:
        try:
            col.objects.link(o)
        except RuntimeError:
            pass
    if hasattr(light_obj, "light_linking"):
        light_obj.light_linking.receiver_collection = col


class gpu_lock:
    def __init__(self, name=""): pass
    def __enter__(self): return self
    def __exit__(self, *a): return False

argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []


def get_arg(flag, default):
    return argv[argv.index(flag) + 1] if flag in argv and argv.index(flag) + 1 < len(argv) else default


OUT_DIR = get_arg("--out", os.path.join(os.getcwd(), "optik01_out"))
MODE = get_arg("--mode", "hero")  # hero | clay | iris_close | iso_wide
APERTURE_F = float(get_arg("--aperture", "1.2"))
ANIMATE_IRIS = "--animate-iris" in argv
FPS = int(get_arg("--fps", "24"))
DUR = float(get_arg("--dur", "4.0"))
RES = get_arg("--res", "1080")
SAMPLES = int(get_arg("--samples", "64"))
TEST_ONLY = "--test-only" in argv
TEST_FRAME = int(get_arg("--frame", "0"))
if "--no-gpu-lock" in argv:
    os.environ["OPC_NO_GPU_LOCK"] = "1"

RES_MAP = {
    "1080": (1920, 1080),
    "1440": (2560, 1440),
    "vertical": (1080, 1920),
    "vertical2k": (1440, 2560),
}
RES_W, RES_H = RES_MAP.get(str(RES), (1920, 1080))
FRAMES = max(2, int(round(DUR * FPS)))
os.makedirs(OUT_DIR, exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

# ---- CYCLES OPTIX RTX 3090 FAIL-FAST GPU SETUP ----
scene.render.engine = "CYCLES"
prefs = bpy.context.preferences.addons["cycles"].preferences
prefs.compute_device_type = "OPTIX"
prefs.get_devices()
active_backend = None
for d in prefs.devices:
    if d.type == "OPTIX":
        d.use = True
        active_backend = "OPTIX"
        print(f"[OPTIK-01] Enabled OPTIX GPU: {d.name}")
    else:
        d.use = False
if not active_backend:
    prefs.compute_device_type = "CUDA"
    prefs.get_devices()
    for d in prefs.devices:
        if d.type == "CUDA":
            d.use = True
            active_backend = "CUDA"
            print(f"[OPTIK-01] Enabled CUDA GPU: {d.name}")
        else:
            d.use = False
if not active_backend:
    raise RuntimeError("[OPTIK-01 FATAL] No OPTIX/CUDA GPU found!")

scene.cycles.device = "GPU"
scene.cycles.samples = SAMPLES if MODE != "clay" else max(32, SAMPLES // 2)
scene.cycles.use_adaptive_sampling = True
scene.cycles.adaptive_threshold = 0.02
scene.cycles.use_denoising = True
scene.cycles.denoiser = "OPTIX" if active_backend == "OPTIX" else "OPENIMAGEDENOISE"
scene.cycles.denoising_input_passes = "RGB_ALBEDO_NORMAL"
scene.cycles.max_bounces = 10
scene.cycles.diffuse_bounces = 3
scene.cycles.glossy_bounces = 5
scene.cycles.transmission_bounces = 8
scene.cycles.transparent_max_bounces = 8
scene.cycles.sample_clamp_indirect = 10.0
scene.render.use_persistent_data = True
scene.render.use_motion_blur = (not TEST_ONLY)
scene.render.motion_blur_shutter = 0.50

scene.render.resolution_x = RES_W
scene.render.resolution_y = RES_H
scene.render.resolution_percentage = 100
scene.render.fps = FPS
scene.frame_start = 1
scene.frame_end = FRAMES
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGB"
scene.render.image_settings.color_depth = "16"
scene.render.image_settings.compression = 15

scene.view_settings.view_transform = "AgX"
for cand in ("AgX - Punchy", "AgX - Medium High Contrast", "None"):
    try:
        scene.view_settings.look = cand
        break
    except Exception:
        continue
scene.view_settings.exposure = -0.35 if MODE != "clay" else -0.78

# 32-bit Studio Softbox World (Is Camera Ray separation!) + GPU Fog Glow
setup_studio_world(
    scene,
    bg_rgba=(0.0008, 0.0010, 0.0015, 1.0) if MODE != "clay" else (0.010, 0.012, 0.016, 1.0),
    bg_strength=0.35 if MODE != "clay" else 0.30,
    softbox_strength=1.35 if MODE != "clay" else 0.50,
)
if MODE != "clay":
    setup_cinema_compositor(scene, glare_strength=0.14, glare_threshold=1.35, lens_dispersion=0.0018)


def set_in(bsdf, name, val):
    if name in bsdf.inputs:
        bsdf.inputs[name].default_value = val


def new_mat(name):
    m = bpy.data.materials.new(name)
    if bpy.app.version < (5, 0, 0):
        m.use_nodes = True
    return m


def make_anodized_black():
    m = new_mat("Anodized_Black_Alu")
    n, l = m.node_tree.nodes, m.node_tree.links
    bsdf = get_principled_bsdf(m.node_tree)
    set_in(bsdf, "Base Color", (0.025, 0.027, 0.032, 1.0))
    set_in(bsdf, "Metallic", 0.92)
    set_in(bsdf, "Anisotropic", 0.55)
    set_in(bsdf, "Coat Weight", 0.10)
    tc = n.new("ShaderNodeTexCoord")
    mp = n.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (4.0, 4.0, 240.0)
    noise = n.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 18.0
    noise.inputs["Detail"].default_value = 6.0
    ramp = n.new("ShaderNodeMapRange")
    ramp.inputs["From Min"].default_value = 0.35
    ramp.inputs["From Max"].default_value = 0.65
    ramp.inputs["To Min"].default_value = 0.24
    ramp.inputs["To Max"].default_value = 0.33
    bump = n.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.016
    bump.inputs["Distance"].default_value = 0.00022
    l.new(tc.outputs["Object"], mp.inputs["Vector"])
    l.new(mp.outputs["Vector"], noise.inputs["Vector"])
    l.new(noise.outputs["Fac"], ramp.inputs["Value"])
    l.new(noise.outputs["Fac"], bump.inputs["Height"])
    l.new(ramp.outputs["Result"], bsdf.inputs["Roughness"])
    l.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return m


def make_brushed_titanium():
    m = new_mat("Brushed_Titanium_Collar")
    n, l = m.node_tree.nodes, m.node_tree.links
    bsdf = get_principled_bsdf(m.node_tree)
    set_in(bsdf, "Base Color", (0.36, 0.34, 0.31, 1.0))
    set_in(bsdf, "Metallic", 0.98)
    set_in(bsdf, "Anisotropic", 0.78)
    set_in(bsdf, "Coat Weight", 0.14)
    tc = n.new("ShaderNodeTexCoord")
    mp = n.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (3.0, 3.0, 400.0)
    noise = n.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 22.0
    noise.inputs["Detail"].default_value = 6.0
    ramp = n.new("ShaderNodeMapRange")
    ramp.inputs["From Min"].default_value = 0.35
    ramp.inputs["From Max"].default_value = 0.65
    ramp.inputs["To Min"].default_value = 0.17
    ramp.inputs["To Max"].default_value = 0.25
    bump = n.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.014
    bump.inputs["Distance"].default_value = 0.0002
    l.new(tc.outputs["Object"], mp.inputs["Vector"])
    l.new(mp.outputs["Vector"], noise.inputs["Vector"])
    l.new(noise.outputs["Fac"], ramp.inputs["Value"])
    l.new(noise.outputs["Fac"], bump.inputs["Height"])
    l.new(ramp.outputs["Result"], bsdf.inputs["Roughness"])
    l.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return m


def make_iris_blade_mat():
    m = new_mat("Iris_Graphite_Blade")
    n, l = m.node_tree.nodes, m.node_tree.links
    bsdf = get_principled_bsdf(m.node_tree)
    set_in(bsdf, "Base Color", (0.016, 0.018, 0.022, 1.0))
    set_in(bsdf, "Metallic", 0.78)
    set_in(bsdf, "Anisotropic", 0.0)  # Zero radial UV-less cones — silky matte Leica black optical steel!
    tc = n.new("ShaderNodeTexCoord")
    noise = n.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 110.0
    noise.inputs["Detail"].default_value = 5.0
    ramp = n.new("ShaderNodeMapRange")
    ramp.inputs["From Min"].default_value = 0.35
    ramp.inputs["From Max"].default_value = 0.65
    ramp.inputs["To Min"].default_value = 0.36
    ramp.inputs["To Max"].default_value = 0.48
    l.new(tc.outputs["Object"], noise.inputs["Vector"])
    l.new(noise.outputs["Fac"], ramp.inputs["Value"])
    l.new(ramp.outputs["Result"], bsdf.inputs["Roughness"])
    return m


def make_leica_coated_glass(name, sheen_rgba, edge_strength=0.38):
    """Architectural thin-shell optical glass: crystal clear center revealing iris + emerald/amber multi-coated grazing reflection!"""
    m = new_mat(name)
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    mix = nt.nodes.new("ShaderNodeMixShader")
    transp = nt.nodes.new("ShaderNodeBsdfTransparent")
    transp.inputs["Color"].default_value = (0.97, 0.99, 0.98, 1.0)
    glossy = nt.nodes.new("ShaderNodeBsdfGlossy")
    glossy.inputs["Color"].default_value = sheen_rgba
    glossy.inputs["Roughness"].default_value = 0.028
    lw = nt.nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = edge_strength
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = (0.06, 0.06, 0.06, 1.0)  # 94% clear straight-on -> razor-sharp iris!
    ramp.color_ramp.elements[1].position = 0.88
    ramp.color_ramp.elements[1].color = (0.78, 0.78, 0.78, 1.0)  # vivid emerald/amber grazing coat rim!
    nt.links.new(lw.outputs["Facing"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], mix.inputs["Fac"])
    nt.links.new(transp.outputs["BSDF"], mix.inputs[1])
    nt.links.new(glossy.outputs["BSDF"], mix.inputs[2])
    nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])
    return m


def make_engrave_mat(name, rgba, emit_strength=0.45):
    m = new_mat(name)
    bsdf = get_principled_bsdf(m.node_tree)
    set_in(bsdf, "Base Color", rgba)
    set_in(bsdf, "Roughness", 0.24)
    set_in(bsdf, "Emission Color", rgba)
    set_in(bsdf, "Emission Strength", emit_strength)
    return m


def make_amber_accent():
    m = new_mat("Cinema_Amber_Pin")
    bsdf = get_principled_bsdf(m.node_tree)
    set_in(bsdf, "Base Color", (0.98, 0.65, 0.20, 1.0))
    set_in(bsdf, "Metallic", 0.35)
    set_in(bsdf, "Roughness", 0.18)
    set_in(bsdf, "Emission Color", (0.98, 0.65, 0.20, 1.0))
    set_in(bsdf, "Emission Strength", 2.2)
    return m


def make_obsidian_slate():
    m = new_mat("Obsidian_Slate")
    n, l = m.node_tree.nodes, m.node_tree.links
    bsdf = get_principled_bsdf(m.node_tree)
    set_in(bsdf, "Base Color", (0.0035, 0.0040, 0.0052, 1.0))
    set_in(bsdf, "Metallic", 0.55)
    set_in(bsdf, "Anisotropic", 0.45)
    tc = n.new("ShaderNodeTexCoord")
    noise = n.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 26.0
    noise.inputs["Detail"].default_value = 8.0
    ramp = n.new("ShaderNodeMapRange")
    ramp.inputs["From Min"].default_value = 0.30
    ramp.inputs["From Max"].default_value = 0.70
    ramp.inputs["To Min"].default_value = 0.14
    ramp.inputs["To Max"].default_value = 0.28
    bump = n.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.018
    bump.inputs["Distance"].default_value = 0.0004
    l.new(tc.outputs["Object"], noise.inputs["Vector"])
    l.new(noise.outputs["Fac"], ramp.inputs["Value"])
    l.new(noise.outputs["Fac"], bump.inputs["Height"])
    l.new(ramp.outputs["Result"], bsdf.inputs["Roughness"])
    l.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return m


def make_clay_mat(tone=0.26, wire=False):
    m = new_mat(f"Studio_Clay_{tone:.2f}")
    bsdf = get_principled_bsdf(m.node_tree)
    set_in(bsdf, "Base Color", (tone, tone * 1.02, tone * 1.05, 1.0))
    set_in(bsdf, "Metallic", 0.0)
    set_in(bsdf, "Roughness", 0.68)
    if wire:
        set_in(bsdf, "Emission Color", (0.96, 0.68, 0.26, 1.0))
        set_in(bsdf, "Emission Strength", 1.2)
    return m


if MODE == "clay":
    mat_black = make_clay_mat(0.18)
    mat_ti = make_clay_mat(0.32)
    mat_iris = make_clay_mat(0.28)
    mat_glass_front = make_leica_coated_glass("Clay_Glass", (0.55, 0.60, 0.66, 1.0), 0.25)
    mat_glass_inner = make_leica_coated_glass("Clay_Glass2", (0.45, 0.50, 0.56, 1.0), 0.20)
    mat_engrave_w = make_clay_mat(0.65)
    mat_engrave_a = make_clay_mat(0.55, wire=True)
    mat_amber = make_clay_mat(0.75, wire=True)
    mat_desk = make_clay_mat(0.08)
else:
    mat_black = make_anodized_black()
    mat_ti = make_brushed_titanium()
    mat_iris = make_iris_blade_mat()
    mat_glass_front = make_leica_coated_glass("Optical_Glass_Emerald", (0.24, 0.96, 0.72, 1.0), 0.34)
    mat_glass_inner = make_leica_coated_glass("Optical_Glass_Amber", (0.98, 0.66, 0.26, 1.0), 0.28)
    mat_engrave_w = make_engrave_mat("Engrave_White", (0.95, 0.96, 0.98, 1.0), 0.42)
    mat_engrave_a = make_engrave_mat("Engrave_Amber", (0.98, 0.70, 0.26, 1.0), 0.85)
    mat_amber = make_amber_accent()
    mat_desk = make_obsidian_slate()


def smooth_obj(obj):
    for p in obj.data.polygons:
        p.use_smooth = True


def add_tube(name, r_outer, r_inner, z0, z1, segs=96, mat=None, parent=None, bevel_w=0.0005):
    bm = bmesh.new()
    top_out, bot_out, top_in, bot_in = [], [], [], []
    for i in range(segs):
        a = 2.0 * math.pi * i / segs
        ca, sa = math.cos(a), math.sin(a)
        bot_out.append(bm.verts.new((r_outer * ca, r_outer * sa, z0)))
        top_out.append(bm.verts.new((r_outer * ca, r_outer * sa, z1)))
        bot_in.append(bm.verts.new((r_inner * ca, r_inner * sa, z0)))
        top_in.append(bm.verts.new((r_inner * ca, r_inner * sa, z1)))
    for i in range(segs):
        j = (i + 1) % segs
        bm.faces.new((bot_out[i], bot_out[j], top_out[j], top_out[i]))
        bm.faces.new((top_in[i], top_in[j], bot_in[j], bot_in[i]))
        bm.faces.new((top_out[i], top_out[j], top_in[j], top_in[i]))
        bm.faces.new((bot_in[i], bot_in[j], bot_out[j], bot_out[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    scene.collection.objects.link(obj)
    if bevel_w > 0:
        bv = obj.modifiers.new("Bevel", "BEVEL")
        bv.width = bevel_w
        bv.segments = 3
        bv.limit_method = "ANGLE"
        bv.angle_limit = math.radians(35)
    smooth_obj(obj)
    if mat:
        obj.data.materials.append(mat)
    if parent:
        obj.parent = parent
    return obj


def add_knurled_ring(name, r_base, r_ridge, r_inner, z0, z1, teeth=84, mat=None, parent=None):
    segs = teeth * 2
    bm = bmesh.new()
    top_out, bot_out, top_in, bot_in = [], [], [], []
    for i in range(segs):
        a = 2.0 * math.pi * i / segs
        ca, sa = math.cos(a), math.sin(a)
        ro = r_ridge if (i % 2 == 0) else r_base
        bot_out.append(bm.verts.new((ro * ca, ro * sa, z0)))
        top_out.append(bm.verts.new((ro * ca, ro * sa, z1)))
        bot_in.append(bm.verts.new((r_inner * ca, r_inner * sa, z0)))
        top_in.append(bm.verts.new((r_inner * ca, r_inner * sa, z1)))
    for i in range(segs):
        j = (i + 1) % segs
        bm.faces.new((bot_out[i], bot_out[j], top_out[j], top_out[i]))
        bm.faces.new((top_in[i], top_in[j], bot_in[j], bot_in[i]))
        bm.faces.new((top_out[i], top_out[j], top_in[j], top_in[i]))
        bm.faces.new((bot_in[i], bot_in[j], bot_out[j], bot_out[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    scene.collection.objects.link(obj)
    if mat:
        obj.data.materials.append(mat)
    if parent:
        obj.parent = parent
    return obj


def add_lens_dome(name, radius, z_center, dome_height, mat, parent):
    """Single ultra-clean thin convex spherical meniscus shell (prevents dark double-refraction blackout)."""
    bm = bmesh.new()
    rings = 18
    segs = 96
    top_rings = []
    pole = bm.verts.new((0.0, 0.0, z_center + dome_height))
    for r_i in range(1, rings + 1):
        frac = r_i / rings
        r = radius * frac
        z_t = z_center + dome_height * (1.0 - frac * frac)
        tr = []
        for s in range(segs):
            a = 2.0 * math.pi * s / segs
            tr.append(bm.verts.new((r * math.cos(a), r * math.sin(a), z_t)))
        top_rings.append(tr)
    for s in range(segs):
        ns = (s + 1) % segs
        bm.faces.new((pole, top_rings[0][s], top_rings[0][ns]))
    for r_i in range(rings - 1):
        for s in range(segs):
            ns = (s + 1) % segs
            bm.faces.new((top_rings[r_i][s], top_rings[r_i + 1][s], top_rings[r_i + 1][ns], top_rings[r_i][ns]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    scene.collection.objects.link(obj)
    smooth_obj(obj)
    obj.data.materials.append(mat)
    obj.parent = parent
    return obj


def add_curved_engraving(name, text_str, r_ring, z_pos, start_deg, step_deg, size, mat, parent, on_front_face=False):
    objs = []
    for idx, ch in enumerate(text_str):
        if ch == " ":
            continue
        # On front face (+Z): clockwise decreasing angle reads left-to-right along top arc.
        # On side barrel (outer wall): CCW increasing angle matches FONT +X tangent so text reads cleanly left-to-right!
        ang = math.radians(start_deg - idx * step_deg) if on_front_face else math.radians(start_deg + idx * step_deg)
        fc = bpy.data.curves.new(name=f"{name}_{idx}", type="FONT")
        fc.body = ch
        fc.size = size
        fc.extrude = 0.00022
        fc.align_x = "CENTER"
        fc.align_y = "CENTER"
        obj = bpy.data.objects.new(f"{name}_{idx}", fc)
        scene.collection.objects.link(obj)
        obj.location = (r_ring * math.cos(ang), r_ring * math.sin(ang), z_pos)
        if on_front_face:
            obj.rotation_euler = (0.0, 0.0, ang - math.pi / 2.0)
        else:
            obj.rotation_euler = (math.pi / 2.0, 0.0, ang + math.pi / 2.0)
        obj.data.materials.append(mat)
        obj.parent = parent
        objs.append(obj)
    return objs


def iris_inward_rad(fstop):
    """Map f/1.2 (wide open) -> f/8.0 (stopped down) to guaranteed INWARD blade rotation inside barrel!"""
    f = max(1.2, min(8.0, float(fstop)))
    t = math.log(f / 1.2) / math.log(8.0 / 1.2)
    return 0.52 * t


# ---- STUDIO FLOOR ----
bpy.ops.mesh.primitive_plane_add(size=5.0, location=(0, 0, 0))
floor = bpy.context.active_object
floor.data.materials.append(mat_desk)

# ---- BUILD OPTIK-01 50mm f/1.2 CINEMA LENS ----
# Local +Z points forward-left toward camera; resting solidly on obsidian slate
lens_root = bpy.data.objects.new("OPTIK01_Root", None)
scene.collection.objects.link(lens_root)
lens_root.location = (0.0, 0.0, 0.0435)
lens_root.rotation_euler = (math.radians(82.0), math.radians(0.0), math.radians(-34.0))

hero_parts = []

# 1. Rear bayonet mount & dark back-chamber
hero_parts.append(add_tube("Mount_Flange", 0.0335, 0.024, -0.062, -0.052, 84, mat_ti, lens_root, 0.0004))
hero_parts.append(add_tube("Rear_Barrel", 0.0378, 0.027, -0.052, -0.034, 96, mat_black, lens_root, 0.0005))
bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=0.028, depth=0.004, location=(0, 0, -0.046))
backplate = bpy.context.active_object
backplate.data.materials.append(mat_black)
backplate.parent = lens_root

# 2. Aperture control ring & brushed titanium collar
hero_parts.append(add_knurled_ring("Aperture_Knurl", 0.0384, 0.0398, 0.030, -0.0335, -0.0215, 72, mat_black, lens_root))
hero_parts.append(add_tube("Titanium_Collar", 0.0394, 0.031, -0.0215, -0.0110, 96, mat_ti, lens_root, 0.00045))

# 3. Main Focus Ring (precision machined cinema flutes)
hero_parts.append(add_tube("Focus_Shoulder_Rear", 0.0402, 0.032, -0.0110, -0.005, 96, mat_black, lens_root, 0.0004))
hero_parts.append(add_knurled_ring("Focus_Knurl", 0.0406, 0.0422, 0.032, -0.005, 0.022, 96, mat_black, lens_root))
hero_parts.append(add_tube("Focus_Shoulder_Front", 0.0418, 0.034, 0.022, 0.033, 96, mat_black, lens_root, 0.00055))

# 4. Brushed titanium front luxury trim bezel & front nameplate ring
hero_parts.append(add_tube("Front_Bezel_Ti", 0.0426, 0.0365, 0.033, 0.0390, 96, mat_ti, lens_root, 0.00045))
hero_parts.append(add_tube("Front_Hood_Rim", 0.0432, 0.0388, 0.0390, 0.0455, 96, mat_black, lens_root, 0.0005))
hero_parts.append(add_tube("Front_Nameplate_Ring", 0.0388, 0.0306, 0.0340, 0.0382, 96, mat_black, lens_root, 0.00025))
for bi, bz in enumerate((0.004, 0.011, 0.018)):
    hero_parts.append(add_tube(f"Baffle_{bi}", 0.0335, 0.0296 - bi * 0.0004, bz, bz + 0.0020, 72, mat_black, lens_root, 0.00015))

# 5. Glowing warm-amber cinema index witness pin on visible upper-right side of collar
pin_ang = math.radians(24.0)
bpy.ops.mesh.primitive_cylinder_add(
    vertices=24, radius=0.0014, depth=0.0026,
    location=(0.0394 * math.cos(pin_ang), 0.0394 * math.sin(pin_ang), -0.0162),
)
pin = bpy.context.active_object
pin.rotation_euler = (0.0, math.pi / 2.0, pin_ang)
pin.data.materials.append(mat_amber)
pin.parent = lens_root
hero_parts.append(pin)

# 6. 3D Precision Optical Engravings (100% upright, crisp spacing, zero overlap!)
# Front face nameplate: centered on top-left visible arc (182 deg -> +52 deg) so 100% of "OPTIK-01 50mm 1:1.2 ASPH" stays clear of right hood rim!
hero_parts += add_curved_engraving(
    "Front_Title", "OPTIK-01  50mm  1:1.2  ASPH", 0.0347, 0.0384,
    start_deg=182.0, step_deg=4.8, size=0.0031, mat=mat_engrave_w, parent=lens_root, on_front_face=True,
)
hero_parts += add_curved_engraving(
    "Front_Spec", "9-BLADE  MULTI-COATED", 0.0347, 0.0384,
    start_deg=-64.0, step_deg=5.2, size=0.0025, mat=mat_engrave_a, parent=lens_root, on_front_face=True,
)
# Side barrel markings oriented cleanly left-to-right on the visible right-3/4 flank (local -18 deg -> +72 deg)
hero_parts += add_curved_engraving(
    "Barrel_Model", "OPTIK-01  50mm", 0.0421, 0.0275,
    start_deg=-8.0, step_deg=5.6, size=0.0038, mat=mat_engrave_a, parent=lens_root, on_front_face=False,
)
hero_parts += add_curved_engraving(
    "Barrel_Fstops", "1.2   2   2.8   4   5.6   8", 0.0397, -0.0162,
    start_deg=-26.0, step_deg=4.6, size=0.0031, mat=mat_engrave_w, parent=lens_root, on_front_face=False,
)

# 7. MATHEMATICALLY BOUNDED 9-BLADE MECHANICAL IRIS (STRICTLY CONVEX FLAT STEEL BLADES, ZERO CREASES!)
iris_pivots = []
n_blades = 9
pivot_r = 0.0282
z_iris = 0.0135
for i in range(n_blades):
    a = 2.0 * math.pi * i / n_blades
    piv = bpy.data.objects.new(f"IrisPivot_{i}", None)
    scene.collection.objects.link(piv)
    piv.parent = lens_root
    piv.location = (pivot_r * math.cos(a), pivot_r * math.sin(a), z_iris + i * 0.00014)

    # Strictly convex tapered Leica spring-steel blade: wider overlap leaves zero gap at f/5.6 and flat-shades cleanly!
    bm = bmesh.new()
    pts = [
        (0.0000, -0.0025),
        (-0.0006, 0.0105),
        (-0.0042, 0.0235),
        (-0.0108, 0.0280),
        (-0.0168, 0.0225),
        (-0.0142, 0.0085),
        (-0.0075, -0.0020),
    ]
    v_bot = [bm.verts.new((px, py, 0.0)) for px, py in pts]
    v_top = [bm.verts.new((px, py, 0.00042)) for px, py in pts]
    bm.faces.new(v_top)
    bm.faces.new(list(reversed(v_bot)))
    for k in range(len(pts)):
        nk = (k + 1) % len(pts)
        bm.faces.new((v_bot[k], v_bot[nk], v_top[nk], v_top[k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new(f"IrisBladeMesh_{i}")
    bm.to_mesh(mesh)
    bm.free()
    blade = bpy.data.objects.new(f"IrisBlade_{i}", mesh)
    scene.collection.objects.link(blade)
    blade.data.materials.append(mat_iris)
    blade.parent = piv
    iris_pivots.append((piv, a))
    hero_parts.append(blade)

if ANIMATE_IRIS:
    for f in range(1, FRAMES + 1):
        u = (f - 1) / max(1, FRAMES - 1)
        if u < 0.22:
            f_val = 1.2
        elif u < 0.45:
            f_val = 1.2 + (5.6 - 1.2) * speed_ramp((u - 0.22) / 0.23, 0.25)
        elif u < 0.72:
            f_val = 5.6
        else:
            f_val = 5.6 - (5.6 - 1.2) * speed_ramp((u - 0.72) / 0.28, 0.25)
        inward = iris_inward_rad(f_val)
        for piv, base_a in iris_pivots:
            piv.rotation_euler = (0.0, 0.0, base_a + inward)
            piv.keyframe_insert(data_path="rotation_euler", frame=f)
else:
    inward = iris_inward_rad(APERTURE_F)
    for piv, base_a in iris_pivots:
        piv.rotation_euler = (0.0, 0.0, base_a + inward)

# 8. Dual Thin-Shell Multi-Coated Optical Glass Elements (crystal clear center + emerald/amber edge sheen!)
glass_front = add_lens_dome("Glass_Front_Element", 0.0306, 0.0255, 0.0085, mat_glass_front, lens_root)
glass_inner = add_lens_dome("Glass_Inner_Element", 0.0265, 0.0040, 0.0045, mat_glass_inner, lens_root)
hero_parts.extend([glass_front, glass_inner])

# ---- 3-POINT DARK-STUDIO OPTICAL LIGHTING + LIGHT LINKING ----
# Key warm 3400K strip softbox grazing brushed titanium + engraved markings
bpy.ops.object.light_add(type="AREA", location=(-0.22, -0.34, 0.28))
l_key = bpy.context.active_object
l_key.data.shape = "RECTANGLE"
l_key.data.size = 0.34
l_key.data.size_y = 0.08
l_key.data.energy = 4.6 if MODE != "clay" else 2.2
l_key.data.color = (1.0, 0.78, 0.48) if MODE != "clay" else (1.0, 0.98, 0.96)
l_key.data.spread = math.radians(52)
l_key.rotation_euler = (Vector((0.0, 0.0, 0.045)) - l_key.location).to_track_quat("-Z", "Y").to_euler()
if MODE != "clay":
    apply_light_linking(l_key, hero_parts, collection_name="OPTIK01_KeyTarget")

# Subtle dedicated floor grazing bounce (keeps obsidian floor true #080A0E black with crisp mirror contact reflection!)
bpy.ops.object.light_add(type="AREA", location=(-0.10, -0.22, 0.18))
l_floor = bpy.context.active_object
l_floor.data.shape = "RECTANGLE"
l_floor.data.size = 0.24
l_floor.data.size_y = 0.12
l_floor.data.energy = 0.35 if MODE != "clay" else 0.8
l_floor.data.color = (0.85, 0.88, 0.96)
l_floor.data.spread = math.radians(40)
l_floor.rotation_euler = (Vector((0.0, 0.0, 0.0)) - l_floor.location).to_track_quat("-Z", "Y").to_euler()
if MODE != "clay":
    apply_light_linking(l_floor, [floor], collection_name="OPTIK01_FloorSubtle")

# Cool 7600K edge rim highlighting barrel knurling & titanium collar (light-linked to hero!)
bpy.ops.object.light_add(type="AREA", location=(0.28, -0.10, 0.30))
l_rim = bpy.context.active_object
l_rim.data.shape = "RECTANGLE"
l_rim.data.size = 0.40
l_rim.data.size_y = 0.07
l_rim.data.energy = 5.4 if MODE != "clay" else 1.8
l_rim.data.color = (0.68, 0.90, 1.0) if MODE != "clay" else (0.90, 0.94, 1.0)
l_rim.data.spread = math.radians(55)
l_rim.rotation_euler = (Vector((0.0, 0.0, 0.045)) - l_rim.location).to_track_quat("-Z", "Y").to_euler()
if MODE != "clay":
    apply_light_linking(l_rim, hero_parts, collection_name="OPTIK01_RimTarget")

# Dedicated soft frontal fill aimed into the optical throat so the 9 iris blades catch crisp metallic specular edges!
bpy.ops.object.light_add(type="AREA", location=(-0.10, -0.26, 0.14))
l_iris = bpy.context.active_object
l_iris.data.shape = "RECTANGLE"
l_iris.data.size = 0.14
l_iris.data.size_y = 0.04
l_iris.data.energy = 2.6 if MODE != "clay" else 0.9
l_iris.data.color = (0.85, 0.98, 0.94) if MODE != "clay" else (1.0, 1.0, 1.0)
l_iris.data.spread = math.radians(42)
l_iris.rotation_euler = (Vector((0.0, 0.0, 0.046)) - l_iris.location).to_track_quat("-Z", "Y").to_euler()
if MODE != "clay":
    apply_light_linking(l_iris, hero_parts, collection_name="OPTIK01_IrisFill")

# ---- CAMERA & CHOREOGRAPHY ----
cam_target = bpy.data.objects.new("CamTarget", None)
scene.collection.objects.link(cam_target)
focus_pt = bpy.data.objects.new("FocusPt", None)
scene.collection.objects.link(focus_pt)

bpy.ops.object.camera_add()
cam = bpy.context.active_object
scene.camera = cam
cam.data.dof.use_dof = (MODE != "clay")
cam.data.dof.focus_object = focus_pt
cam.data.dof.aperture_blades = 9
tc = cam.constraints.new(type="TRACK_TO")
tc.target = cam_target
tc.track_axis = "TRACK_NEGATIVE_Z"
tc.up_axis = "UP_Y"

if MODE in ("hero", "clay"):
    # Classic Leica/Apple luxury 3/4 establishing shot: entire lens + front glass + iris + barrel engravings!
    cam.data.lens = 65.0
    cam.data.dof.aperture_fstop = 6.3
    cam_target.location = (-0.004, 0.0, 0.044)
    focus_pt.location = (-0.015, -0.025, 0.048)
    p0 = Vector((0.085, -0.320, 0.145))
    p1 = Vector((0.015, -0.305, 0.125))
elif MODE == "iris_close":
    # Dramatic front-3/4 macro straight into the glass & 9 mechanical iris blades + front "OPTIK-01 50mm 1:1.2" ring!
    cam.data.lens = 85.0
    cam.data.dof.aperture_fstop = 8.0
    cam_target.location = (-0.012, -0.018, 0.046)
    focus_pt.location = (-0.018, -0.025, 0.048)
    p0 = Vector((-0.095, -0.225, 0.092))
    p1 = Vector((-0.055, -0.210, 0.082))
else:  # iso_wide (Luxury Law #1: isolated architectural monument on obsidian slate)
    cam.data.lens = 50.0
    cam.data.dof.aperture_fstop = 5.6
    cam_target.location = (0.0, 0.0, 0.042)
    focus_pt.location = (-0.010, -0.020, 0.045)
    p0 = Vector((0.12, -0.46, 0.18))
    p1 = Vector((0.05, -0.43, 0.16))

for f in range(1, FRAMES + 1):
    e = speed_ramp((f - 1) / max(1, FRAMES - 1), 0.28)
    cam.location = p0.lerp(p1, e)
    cam.keyframe_insert(data_path="location", frame=f)

t0 = time.time()
with gpu_lock("opc-e02-optik01"):
    if TEST_ONLY:
        mid = TEST_FRAME if TEST_FRAME > 0 else max(1, FRAMES // 2)
        scene.frame_set(mid)
        out = os.path.join(OUT_DIR, f"test_{MODE}_f{APERTURE_F:.1f}_frame{mid:04d}.png")
        scene.render.filepath = out
        bpy.ops.render.render(write_still=True)
        dt = time.time() - t0
        print(f"[OPTIK-01 TEST] mode={MODE} aperture=f/{APERTURE_F:.1f} res={RES_W}x{RES_H} samples={scene.cycles.samples} elapsed={dt:.2f}s -> {out}")
    else:
        scene.render.filepath = os.path.join(OUT_DIR, "frame_")
        bpy.ops.render.render(animation=True)
        dt = time.time() - t0
        print(f"[OPTIK-01 COMPLETE] mode={MODE} aperture=f/{APERTURE_F:.1f} frames={FRAMES} elapsed={dt:.1f}s -> {OUT_DIR}")

