# manim -pqh main.py WireAttraction -- Renders class in high quality and immediately plays video
# manim -pqk for the best quality renndering, but takes much longer to render


from pathlib import Path

from manim import *

import numpy as np

STILLS = Path(__file__).resolve().parent / "stills"  # slide stills saved by this scene

class WireAttraction(ThreeDScene):
    def construct(self):
        self.camera.background_color = WHITE
        
        # Pulled the camera distance back from 9 to 11 to accommodate the wider field lines
        self.set_camera_orientation(phi=70*DEGREES, theta=45*DEGREES, distance=11)
        
        # Global styles for sleek vectors
        vec_thickness = 0.015
        vec_radius = 0.05
        
        # =======================================================
        # ACT 0: The Grid and Axes
        # =======================================================
        grid = NumberPlane(
            x_range=[-6, 6, 1],
            y_range=[-6, 6, 1],
            background_line_style={
                "stroke_color": LIGHT_GREY,
                "stroke_width": 1,
                "stroke_opacity": 0.5
            },
            axis_config={"stroke_color": GREY, "stroke_width": 2}
        )
        
        # Axis Arrows and Labels
        x_axis_arrow = Arrow3D(start=[0,0,0], end=[5,0,0], color=BLACK, thickness=0.01, base_radius=0.03)
        y_axis_arrow = Arrow3D(start=[0,0,0], end=[0,5,0], color=BLACK, thickness=0.01, base_radius=0.03)
        lbl_x = MathTex("x", color=BLACK).rotate(axis=X_AXIS, angle=90*DEGREES).rotate(axis=Z_AXIS, angle=135*DEGREES).move_to([5.5, 0, 0])
        lbl_y = MathTex("y", color=BLACK).rotate(axis=X_AXIS, angle=90*DEGREES).rotate(axis=Z_AXIS, angle=135*DEGREES).move_to([0, 5.5, 0])
        
        self.play(FadeIn(grid))
        self.play(Create(x_axis_arrow), Write(lbl_x), Create(y_axis_arrow), Write(lbl_y))

        # =======================================================
        # ACT 1: Setup the Parallel Wires (Color Coded & Solid)
        # =======================================================
        # Wires placed at x = -2 and x = 2. Stroke width 0 removes the mesh.
        wire1 = Cylinder(radius=0.08, height=8, direction=np.array([0,0,1]), color=BLUE, stroke_width=0, resolution=(16, 16)).move_to([-2, 0, 0])
        wire2 = Cylinder(radius=0.08, height=8, direction=np.array([0,0,1]), color=GREEN, stroke_width=0, resolution=(16, 16)).move_to([2, 0, 0])
        
        # Current Vectors
        i1_arrow = Arrow3D(start=[-2, 0, -2], end=[-2, 0, 2], color=BLUE, thickness=vec_thickness, base_radius=vec_radius)
        i2_arrow = Arrow3D(start=[2, 0, -2], end=[2, 0, 2], color=GREEN, thickness=vec_thickness, base_radius=vec_radius)
        
        lbl_i1 = MathTex(r"\vec{I}_1", color=BLUE).rotate(axis=X_AXIS, angle=90*DEGREES).rotate(axis=Z_AXIS, angle=135*DEGREES).next_to([-2,0,2], LEFT)
        lbl_i2 = MathTex(r"\vec{I}_2", color=GREEN).rotate(axis=X_AXIS, angle=90*DEGREES).rotate(axis=Z_AXIS, angle=135*DEGREES).next_to([2,0,2], RIGHT)

        self.play(FadeIn(wire1), FadeIn(wire2))
        self.play(Create(i1_arrow), Write(lbl_i1), Create(i2_arrow), Write(lbl_i2))
        self.wait(0.5)
        
        self.camera.get_image().save(STILLS / "Slide_1_magnetic_field.png")

        # =======================================================
        # ACT 2: Magnetic Fields (5 clustered rings, tapering thickness)
        # =======================================================
        radii = [0.6, 1.2, 2.0, 2.8, 4.0] # 5th ring hits the other wire (distance 4)
        thicknesses = [5, 4, 3, 2, 1]     # Tapering stroke width indicates 1/r dropoff
        
        # B-field from Wire 1 (Blue)
        b1_rings = VGroup()
        for r, sw in zip(radii, thicknesses):
            ring = ParametricFunction(
                lambda t, rad=r: np.array([-2 + rad*np.cos(t), rad*np.sin(t), 0]),
                t_range=[0, 2*PI, 0.05], color=BLUE, stroke_width=sw
            )
            b1_rings.add(ring)
            
        # Tangent B1 vector exactly at Wire 2's location
        b1_vec = Arrow3D(start=[2, 0, 0], end=[2, 2.5, 0], color=BLUE, thickness=vec_thickness, base_radius=vec_radius)
        lbl_b1 = MathTex(r"\vec{B}_1", color=BLUE).rotate(axis=X_AXIS, angle=90*DEGREES).rotate(axis=Z_AXIS, angle=135*DEGREES).next_to([2,2.5,0], RIGHT)

        # B-field from Wire 2 (Green)
        b2_rings = VGroup()
        for r, sw in zip(radii, thicknesses):
            ring = ParametricFunction(
                lambda t, rad=r: np.array([2 + rad*np.cos(t), rad*np.sin(t), 0.5]), # Z offset prevents clipping
                t_range=[0, 2*PI, 0.05], color=GREEN, stroke_width=sw
            )
            b2_rings.add(ring)
            
        # Tangent B2 vector exactly at Wire 1's location
        b2_vec = Arrow3D(start=[-2, 0, 0.5], end=[-2, -2.5, 0.5], color=GREEN, thickness=vec_thickness, base_radius=vec_radius)
        lbl_b2 = MathTex(r"\vec{B}_2", color=GREEN).rotate(axis=X_AXIS, angle=90*DEGREES).rotate(axis=Z_AXIS, angle=135*DEGREES).next_to([-2,-2.5,0.5], LEFT)

        # Play field animations
        self.play(Create(b1_rings), run_time=2.5)
        self.play(Create(b1_vec), Write(lbl_b1))
        self.wait(0.5)
        
        self.play(Create(b2_rings), run_time=2.5)
        self.play(Create(b2_vec), Write(lbl_b2))
        self.wait(1)
        
        self.camera.get_image().save(STILLS / "Slide_2_magnetic_field_2_wires.png")

        # =======================================================
        # ACT 3: Lorentz Force, Right Hand Rule & Color Formulas
        # =======================================================
        # Explicit Right-Hand Rule representation for Wire 2: I2 (Green) x B1 (Blue) = F12 (RED)
        i2_cross_vec = Arrow3D(start=[2, 0, 0], end=[2, 0, 2], color=GREEN, thickness=vec_thickness, base_radius=vec_radius)
        f12_vec = Arrow3D(start=[2, 0, 0], end=[0.5, 0, 0], color=RED, thickness=vec_thickness, base_radius=vec_radius)
        lbl_f12 = MathTex(r"\vec{F}_{12}", color=RED).rotate(axis=X_AXIS, angle=90*DEGREES).rotate(axis=Z_AXIS, angle=135*DEGREES).next_to([0.5,0,0], UP)
        
        # Explicit Right-Hand Rule representation for Wire 1: I1 (Blue) x B2 (Green) = F21 (RED)
        i1_cross_vec = Arrow3D(start=[-2, 0, 0.5], end=[-2, 0, 2.5], color=BLUE, thickness=vec_thickness, base_radius=vec_radius)
        f21_vec = Arrow3D(start=[-2, 0, 0.5], end=[-0.5, 0, 0.5], color=RED, thickness=vec_thickness, base_radius=vec_radius)
        lbl_f21 = MathTex(r"\vec{F}_{21}", color=RED).rotate(axis=X_AXIS, angle=90*DEGREES).rotate(axis=Z_AXIS, angle=135*DEGREES).next_to([-0.5,0,0.5], UP)

        # Formula 12 construction with targeted coloring
        formula12 = Tex(r"$d$", r"$\vec{F}_{12}$", r" $=$ ", r"$I_2$", r" $(d\vec{l} \times $ ", r"$\vec{B}_1$", r"$)$", color=BLACK)
        formula12[1].set_color(RED)
        formula12[3].set_color(GREEN)
        formula12[5].set_color(BLUE)
        
        # Formula 21 construction with targeted coloring
        formula21 = Tex(r"$d$", r"$\vec{F}_{21}$", r" $=$ ", r"$I_1$", r" $(d\vec{l} \times $ ", r"$\vec{B}_2$", r"$)$", color=BLACK)
        formula21[1].set_color(RED)
        formula21[3].set_color(BLUE)
        formula21[5].set_color(GREEN)

        formulas = VGroup(formula12, formula21).arrange(DOWN, aligned_edge=LEFT).to_corner(UL)
        self.add_fixed_in_frame_mobjects(formulas)

        # Emphasize the cross product on Wire 2
        self.play(Create(i2_cross_vec))
        self.play(Write(formula12))
        self.play(Create(f12_vec), Write(lbl_f12))
        self.wait(1)
        
        # Emphasize the cross product on Wire 1
        self.play(Create(i1_cross_vec))
        self.play(Write(formula21))
        self.play(Create(f21_vec), Write(lbl_f21))
        
        # Rotate camera to showcase the 3D geometry of the cross products
        self.begin_ambient_camera_rotation(rate=15*DEGREES, about="theta")
        self.wait(3)
        self.stop_ambient_camera_rotation()
        
        
        self.camera.get_image().save(STILLS / "Slide_3_two_wires.png")

        # =======================================================
        # ACT 4: The Physical Attraction
        # =======================================================
        # Group the respective wire elements together so they move as a single unit
        group1 = VGroup(wire1, i1_arrow, lbl_i1, b2_vec, lbl_b2, f21_vec, lbl_f21, i1_cross_vec)
        group2 = VGroup(wire2, i2_arrow, lbl_i2, b1_vec, lbl_b1, f12_vec, lbl_f12, i2_cross_vec)

        # Fade out the rings and formula to focus strictly on the motion
        self.play(
            FadeOut(b1_rings),
            FadeOut(b2_rings),
            FadeOut(formulas)
        )
        
        # Animate the wires pulling toward each other - make this a bit more realistic
        self.play(
            group1.animate.shift(RIGHT * 0.5),
            group2.animate.shift(LEFT * 0.5),
            run_time=2,
            rate_func=smooth
        )
        self.wait(2)
        
        self.camera.get_image().save(STILLS / "Slide_4_biot_savart.png")