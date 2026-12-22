"""Blender frame sets for the ENG3023 marimo notebooks.

Blender cannot run in the browser, so each notebook's 3D view is rendered ahead of
time for every combination of its slider values; the notebook shows the matching
frame when a slider moves. A scene subclasses `FrameSet`:

    keys()        -> list of (name, params) to render, name is the file stem
    pose(**params)   moves the geometry to that state

    /tmp/bvenv/bin/python notebooks/blender/l7_surface.py -- --out notebooks/public/l7 [--only name ...]

Frames are written as WebP (quality 84) at W x H. Existing frames are skipped, so a run
can be resumed. Reuses the palette, materials and mesh helpers of eng3023/blender/bl_common.py.
"""

import argparse
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "eng3023", "blender"))

import bpy  # noqa: E402,I001
import numpy as np  # noqa: E402
from bl_common import (  # noqa: E402,F401
    AXIS, COPPER, DIELECTRIC, E_COLOR, H_COLOR, METAL, PURPLE, REFLECTED, TOTAL,
    Dyn, Video, arrow, concat, glass, grid_surface, lin, solid, sphere, static, tube,
)
from PIL import Image  # noqa: E402


def vertex_colour_material(name, rough=0.5, emit=0.15):
    """Principled material whose base colour comes from the point colour attribute 'col'."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    p = nt.nodes["Principled BSDF"]
    a = nt.nodes.new("ShaderNodeAttribute")
    a.attribute_name = "col"
    nt.links.new(a.outputs["Color"], p.inputs["Base Color"])
    nt.links.new(a.outputs["Color"], p.inputs["Emission Color"])
    p.inputs["Emission Strength"].default_value = emit
    p.inputs["Roughness"].default_value = rough
    return m


def set_point_colours(me, rgba):
    attr = me.color_attributes.get("col") or me.color_attributes.new("col", "FLOAT_COLOR", "POINT")
    attr.data.foreach_set("color", np.asarray(rgba, dtype=np.float32).ravel())


def ramp_colours(values, lo_hex, hi_hex):
    lo, hi = np.array(lin(lo_hex)), np.array(lin(hi_hex))
    v = np.clip(np.asarray(values, float), 0, 1)[:, None]
    return lo * (1 - v) + hi * v


class FrameSet(Video):
    W, H = 1120, 700
    SAMPLES = 16
    END = 1.0

    def keys(self):
        return []

    def pose(self, **params):
        pass

    def render_all(self, outdir, only=None, samples=None):
        self.configure(samples or self.SAMPLES)
        self.sc.render.resolution_x, self.sc.render.resolution_y = self.W, self.H
        self.sc.render.resolution_percentage = 100
        os.makedirs(outdir, exist_ok=True)
        tmp = os.path.join(outdir, "_tmp.png")
        todo = [(n, p) for n, p in self.keys() if (not only or n in only)]
        for i, (name, params) in enumerate(todo):
            path = os.path.join(outdir, f"{name}.webp")
            if os.path.exists(path) and not only:
                continue
            self.pose(**params)
            bpy.context.view_layer.update()
            self.sc.render.filepath = tmp
            bpy.ops.render.render(write_still=True)
            Image.open(tmp).convert("RGB").save(path, "WEBP", quality=84, method=4)
            print(f"[{i + 1}/{len(todo)}] {name}", flush=True)
        if os.path.exists(tmp):
            os.remove(tmp)


def run_frames(cls):
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--samples", type=int)
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args(argv)
    s = cls()
    if a.list:
        print(len(s.keys()), "frames")
        return
    s.render_all(a.out, a.only, a.samples)
