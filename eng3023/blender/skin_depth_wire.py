"""Lecture 5 still: current density in a round copper wire of 2 mm diameter at four frequencies.

Each wire has a quarter cut away, so the current density shows on the round end face and on the two
faces along the axis. Colour alone carries the value: |J(r)| / |J(a)| = |J0(k r) / J0(k a)| with
k = (1 - j) / delta. The cut faces are flat and do not react to light, so equal colours are equal
values, and the colour bar of figures/lecture5/skin-wires.tex uses the same stops.

    /tmp/bvenv/bin/python skin_depth_wire.py outdir     # skin-1.png ... skin-4.png, transparent
    /tmp/bvenv/bin/python skin_depth_wire.py --table    # delta, |J| at the centre, R_AC / R_DC
"""

import sys

import numpy as np
from scipy.special import jv

SIGMA, MU0 = 5.8e7, 4e-7 * np.pi
A = 1.0  # wire radius in mm, and in world units
FREQS = (1e3, 1e4, 1e5, 1e6)
STOPS = [(0.0, "#FFF9E8"), (0.2, "#FBE3A6"), (0.45, "#EDB045"), (0.7, "#C9730F"), (1.0, "#7A3200")]
LENGTH, CUT = 2.35, 1.35


def delta(f):
    return 1e3 / np.sqrt(np.pi * f * MU0 * SIGMA)


def density(f, r):
    k = (1 - 1j) / delta(f)
    return np.abs(jv(0, k * r) / jv(0, k * A))


def resistance_ratio(f):
    k = (1 - 1j) / delta(f)
    return (k * A / 2 * jv(0, k * A) / jv(1, k * A)).real


def table():
    for f in FREQS:
        print(f"{f:9.0f} Hz  delta {delta(f):6.3f} mm  centre {density(f, 0.0):6.4f}  R_AC/R_DC {resistance_ratio(f):5.2f}")


def render(outdir):
    import bl_common as bl  # imports bpy

    def flat(name):
        """Emission only, colour from the vertex attribute: the picture shows the value and no shading."""
        m = bl.bpy.data.materials.new(name)
        m.use_nodes = True
        nt = m.node_tree
        nt.nodes.clear()
        out, em = nt.nodes.new("ShaderNodeOutputMaterial"), nt.nodes.new("ShaderNodeEmission")
        at = nt.nodes.new("ShaderNodeAttribute")
        at.attribute_name = "col"
        nt.links.new(at.outputs["Color"], em.inputs["Color"])
        nt.links.new(em.outputs["Emission"], out.inputs["Surface"])
        return m

    class Wires(bl.Video):
        WORLD = 0.9
        KEY = 900.0
        RIM = 300.0

        def build(self):
            self.sc.render.film_transparent = True
            cd = self.cam.data
            cd.type, cd.ortho_scale = "ORTHO", 3.62
            self.camera(63, -58, target=(0.0, 1.17, 0.0))
            # wire along y, end face at y = 0; the quarter towards +x and +z is removed to y = CUT
            self.body = bl.solid("body", "#B4703C", rough=0.42, metallic=0.25, emit=0.22)
            edge = bl.solid("edge", "#3A2A18", rough=0.6, emit=0.4)
            full, cut = np.linspace(0, 2 * np.pi, 181), np.linspace(np.pi / 2, 2 * np.pi, 136)
            ring = lambda th, y, r=A: np.stack([r * np.cos(th), np.full_like(th, y), r * np.sin(th)], -1)
            bl.static("side1", [bl.grid_surface(np.stack([ring(cut, y) for y in (0.0, CUT)]))], self.body)
            bl.static("side2", [bl.grid_surface(np.stack([ring(full, y) for y in (CUT, LENGTH)]))], self.body)
            w = 0.008
            quarter = np.linspace(0, np.pi / 2, 46)
            line = lambda *p: bl.tube(np.array(p, float), w, sides=8)
            bl.static("edges", [bl.tube(ring(cut, 0.0), w, sides=8), bl.tube(ring(quarter, CUT), w, sides=8),
                                line((0, 0, A), (0, 0, 0)), line((0, 0, 0), (A, 0, 0)), line((0, 0, 0), (0, CUT, 0)),
                                line((0, 0, A), (0, CUT, A)), line((A, 0, 0), (A, CUT, 0)),
                                line((0, CUT, 0), (0, CUT, A)), line((0, CUT, 0), (A, CUT, 0))], edge)
            # radial grid, fine near the surface where the skin is thin
            self.r = A * (1 - np.linspace(1, 0, 220) ** 2.2)
            R, T = np.meshgrid(self.r, cut, indexing="ij")
            Q, U = np.meshgrid(self.r, quarter, indexing="ij")
            Rl, Y = np.meshgrid(self.r, np.array([0.0, CUT]), indexing="ij")
            e = 1e-3
            faces = {"end": (np.stack([R * np.cos(T), 0 * R - e, R * np.sin(T)], -1), R),
                     "back": (np.stack([Q * np.cos(U), 0 * Q + CUT - e, Q * np.sin(U)], -1), Q),
                     "upright": (np.stack([0 * Rl + e, Y, Rl], -1), Rl),
                     "level": (np.stack([Rl, Y, 0 * Rl + e], -1), Rl)}
            self.faces = []
            for name, (P, rad) in faces.items():
                d = bl.Dyn(name, flat(name), smooth=False)
                d.set(*bl.grid_surface(P))
                self.faces.append((d.me, rad.ravel()))

        def update(self, t, geometry=True):
            f = FREQS[int(t)]
            for me, rad in self.faces:
                at = me.color_attributes.get("col") or me.color_attributes.new("col", "FLOAT_COLOR", "POINT")
                c = bl.colour_ramp(density(f, rad), STOPS)
                at.data.foreach_set("color", np.c_[c, np.ones(len(c))].astype(np.float32).ravel())
                me.update()

    v = Wires()
    v.configure(24)
    v.sc.render.resolution_x, v.sc.render.resolution_y = 900, 800
    v.sc.render.image_settings.color_mode = "RGBA"
    for i in range(4):
        v.render_frame(float(i), f"{outdir}/skin-{i + 1}.png")


if __name__ == "__main__":
    table() if sys.argv[1:] == ["--table"] else render(sys.argv[-1])
