"""Video 55 (RadiationPattern), 3D layer rendered in Blender (Cycles).

The short-dipole power pattern U ~ sin^2(theta): its E-plane cut grows, then the H-plane cut, then the
E-plane cut is swept round the z axis and fills the doughnut. Text is not drawn here: the captions,
the z label and the dB polar plot come from the Manim overlay (l6_overlays.py::RadiationPatternOverlay),
which is composited on top by blender/composite_rp.sh.

Run with the Blender Python module (pip install bpy):
    python radiation_pattern.py -- --project out.json     # camera projection of the z label, per frame
    python radiation_pattern.py -- --render outdir [--frames a b] [--samples n]
"""

import argparse
import json
import math
import os
import shutil
import sys

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import timeline_rp as TL  # noqa: E402

PURPLE = "#6A1B9A"  # style.POYNTING
COPPER = "#8D6E63"  # style.COPPER
MUTED = "#5F5F5F"  # style.MUTED


def lin(hexcol):
    """sRGB hex -> linear RGBA for Blender materials."""
    h = hexcol.lstrip("#")
    out = []
    for i in (0, 2, 4):
        c = int(h[i:i + 2], 16) / 255
        out.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return (*out, 1.0)


def smooth(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * x * (x * (6 * x - 15) + 10)


def progress(t, span):
    a, b = span
    return smooth((t - a) / (b - a))


# ---------------------------------------------------------------- materials
def mat_principled(name, col, metallic=0.0, rough=0.4, emit=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = lin(col)
    p.inputs["Metallic"].default_value = metallic
    p.inputs["Roughness"].default_value = rough
    if emit:
        p.inputs["Emission Color"].default_value = lin(col)
        p.inputs["Emission Strength"].default_value = emit
    return m


def mat_glass_purple():
    """Tinted see-through surface, more opaque at grazing angles so the outline reads clearly."""
    m = bpy.data.materials.new("pattern")
    m.use_nodes = True
    nt = m.node_tree
    nodes, links = nt.nodes, nt.links
    nodes.clear()
    out = nodes.new("ShaderNodeOutputMaterial")
    p = nodes.new("ShaderNodeBsdfPrincipled")
    p.inputs["Base Color"].default_value = lin(PURPLE)
    p.inputs["Roughness"].default_value = 0.3
    p.inputs["Coat Weight"].default_value = 0.4
    p.inputs["Emission Color"].default_value = lin(PURPLE)
    p.inputs["Emission Strength"].default_value = 0.15
    tr = nodes.new("ShaderNodeBsdfTransparent")
    lw = nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.35
    ramp = nodes.new("ShaderNodeMapRange")
    ramp.inputs["To Min"].default_value = 0.38  # opacity facing the camera
    ramp.inputs["To Max"].default_value = 0.85  # opacity at the silhouette
    mix = nodes.new("ShaderNodeMixShader")
    links.new(lw.outputs["Facing"], ramp.inputs["Value"])
    links.new(ramp.outputs["Result"], mix.inputs["Fac"])
    links.new(tr.outputs["BSDF"], mix.inputs[1])
    links.new(p.outputs["BSDF"], mix.inputs[2])
    links.new(mix.outputs["Shader"], out.inputs["Surface"])
    return m


# ---------------------------------------------------------------- objects
def link(ob):
    bpy.context.scene.collection.objects.link(ob)
    return ob


def tube(name, pts, radius, mat, cyclic=False):
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth = radius
    cu.bevel_resolution = 4
    cu.use_fill_caps = True
    cu.bevel_factor_mapping_end = "SPLINE"
    sp = cu.splines.new("POLY")
    sp.points.add(len(pts) - 1)
    for p, q in zip(sp.points, pts):
        p.co = (*q, 1.0)
    sp.use_cyclic_u = cyclic
    ob = link(bpy.data.objects.new(name, cu))
    ob.data.materials.append(mat)
    return ob


def ecut_points(n=480):
    A = TL.A
    out = []
    for k in range(n + 1):
        u = 2 * math.pi * k / n
        r = A * math.sin(u) ** 2
        out.append((r * math.sin(u), 0.0, r * math.cos(u)))
    return out


def build_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.render.resolution_x, sc.render.resolution_y = 1920, 1080
    sc.render.fps = TL.FPS
    sc.frame_start, sc.frame_end = 0, round(TL.END * TL.FPS) - 1
    sc.view_settings.view_transform = "Standard"  # keeps the background pure white
    sc.view_settings.look = "None"

    # world: white to the camera, soft grey light for the objects
    w = bpy.data.worlds.new("world")
    sc.world = w
    w.use_nodes = True
    nt = w.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputWorld")
    lp = nt.nodes.new("ShaderNodeLightPath")
    bg_light = nt.nodes.new("ShaderNodeBackground")
    bg_light.inputs["Color"].default_value = (0.75, 0.75, 0.78, 1)
    bg_light.inputs["Strength"].default_value = 0.6
    bg_cam = nt.nodes.new("ShaderNodeBackground")
    bg_cam.inputs["Color"].default_value = (1, 1, 1, 1)
    bg_cam.inputs["Strength"].default_value = 1.0
    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(lp.outputs["Is Camera Ray"], mix.inputs["Fac"])
    nt.links.new(bg_light.outputs["Background"], mix.inputs[1])
    nt.links.new(bg_cam.outputs["Background"], mix.inputs[2])
    nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])

    # lights: key from upper left, rim from behind
    def area(name, loc, size, energy):
        ld = bpy.data.lights.new(name, "AREA")
        ld.size, ld.energy = size, energy
        ob = link(bpy.data.objects.new(name, ld))
        ob.location = loc
        tc = ob.constraints.new("TRACK_TO")
        tc.target = target
        return ob

    target = link(bpy.data.objects.new("target", None))
    area("key", (-6.0, -9.0, 9.0), 7.0, 1900)
    area("rim", (7.0, 8.0, 4.0), 6.0, 900)

    # materials
    m_line = mat_principled("cut", PURPLE, rough=0.45)
    m_cu = mat_principled("copper", COPPER, metallic=0.7, rough=0.35)
    m_axis = mat_principled("axis", MUTED, rough=0.8)
    m_pat = mat_glass_purple()

    # z axis, dashed
    z, dash, gap = -2.6, 0.16, 0.1
    k = 0
    while z < 2.6:
        z1 = min(z + dash, 2.6)
        tube(f"axis{k}", [(0, 0, z), (0, 0, z1)], 0.012, m_axis)
        z, k = z1 + gap, k + 1

    # dipole: two copper rods with a feed gap
    for s in (1, -1):
        tube(f"rod{s}", [(0, 0, s * 0.06), (0, 0, s * 0.45)], 0.045, m_cu)

    # E-plane cut (grows), H-plane cut (grows), sweeping copy
    ecut = tube("ecut", ecut_points(), 0.032, m_line)
    hpts = [(TL.A * math.cos(2 * math.pi * k / 360), TL.A * math.sin(2 * math.pi * k / 360), 0.0) for k in range(361)]
    hcut = tube("hcut", hpts, 0.032, m_line)
    sweep = tube("sweepcut", ecut_points(), 0.026, m_line)

    # doughnut: the E-plane profile swept about z by a Screw modifier (angle animated)
    me = bpy.data.meshes.new("pattern")
    prof = ecut_points(240)
    me.from_pydata(prof, [(i, i + 1) for i in range(len(prof) - 1)], [])
    pat = link(bpy.data.objects.new("pattern", me))
    scr = pat.modifiers.new("Screw", "SCREW")
    scr.axis = "Z"
    scr.steps = scr.render_steps = 90
    scr.use_smooth_shade = True
    scr.use_merge_vertices = True
    scr.merge_threshold = 1e-4
    me.materials.append(m_pat)

    # camera
    cd = bpy.data.cameras.new("cam")
    cd.lens = TL.FOCAL
    cd.sensor_width = 36.0
    cd.sensor_fit = "HORIZONTAL"
    cd.shift_x = TL.SHIFT_X
    cam = link(bpy.data.objects.new("cam", cd))
    tc = cam.constraints.new("TRACK_TO")
    tc.target = target
    tc.track_axis, tc.up_axis = "TRACK_NEGATIVE_Z", "UP_Y"
    sc.camera = cam

    # keyframes, one per frame
    n = sc.frame_end + 1
    for f in range(n):
        t = f / TL.FPS
        ecut.data.bevel_factor_end = max(progress(t, TL.E_CUT), 1e-4)
        ecut.data.keyframe_insert("bevel_factor_end", frame=f)
        hcut.data.bevel_factor_end = max(progress(t, TL.H_CUT), 1e-4)
        hcut.data.keyframe_insert("bevel_factor_end", frame=f)
        s = progress(t, TL.SWEEP)
        sweep.rotation_euler = (0, 0, math.pi * s)
        sweep.keyframe_insert("rotation_euler", frame=f)
        sweep.hide_render = not (TL.SWEEP[0] <= t <= TL.SWEEP[1])
        sweep.keyframe_insert("hide_render", frame=f)
        scr.angle = max(math.pi * s, 1e-4)
        pat.keyframe_insert('modifiers["Screw"].angle', frame=f)
        pat.hide_render = t < TL.SWEEP[0]
        pat.keyframe_insert("hide_render", frame=f)
        phi = math.radians(TL.PHI0 + (TL.PHI1 - TL.PHI0) * progress(t, TL.CAM_MOVE))
        th = math.radians(TL.THETA)
        cam.location = (TL.DIST * math.sin(phi) * math.cos(th), TL.DIST * math.sin(phi) * math.sin(th),
                        TL.DIST * math.cos(phi))
        cam.keyframe_insert("location", frame=f)
    return sc, cam


def project(sc, cam, path):
    """Screen position (Manim units) of the z-axis label anchor, per frame."""
    out = []
    for f in range(sc.frame_start, sc.frame_end + 1):
        sc.frame_set(f)
        bpy.context.view_layer.update()
        v = world_to_camera_view(sc, cam, Vector((0.0, 0.0, 2.85)))
        out.append([(v.x - 0.5) * 14.222, (v.y - 0.5) * 8.0])
    with open(path, "w") as fh:
        json.dump({"fps": TL.FPS, "z_label": out}, fh)


def render(sc, outdir, frames, samples):
    sc.cycles.samples = samples
    sc.cycles.use_adaptive_sampling = True
    sc.cycles.adaptive_threshold = 0.02
    sc.cycles.use_denoising = False
    sc.cycles.max_bounces = 6
    sc.cycles.transparent_max_bounces = 16
    sc.render.use_persistent_data = True
    sc.render.image_settings.file_format = "PNG"
    a, b = frames if frames else (sc.frame_start, sc.frame_end)
    prev, prev_path = None, None
    for f in range(a, b + 1):
        path = os.path.join(outdir, f"{f:04d}.png")
        st = state(f / TL.FPS)
        if st == prev and prev_path:  # nothing moves: reuse the last frame
            shutil.copyfile(prev_path, path)
            continue
        sc.frame_set(f)
        sc.render.filepath = path
        bpy.ops.render.render(write_still=True)
        prev, prev_path = st, path


def state(t):
    """Everything that changes on screen; equal states give identical frames."""
    return tuple(round(progress(t, sp), 6) for sp in (TL.E_CUT, TL.H_CUT, TL.SWEEP, TL.CAM_MOVE)) + (
        TL.SWEEP[0] <= t <= TL.SWEEP[1], t < TL.SWEEP[0])


if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    ap = argparse.ArgumentParser()
    ap.add_argument("--project")
    ap.add_argument("--render")
    ap.add_argument("--frames", type=int, nargs=2)
    ap.add_argument("--samples", type=int, default=32)
    a = ap.parse_args(argv)
    sc, cam = build_scene()
    if a.project:
        project(sc, cam, a.project)
    if a.render:
        render(sc, a.render, a.frames, a.samples)
