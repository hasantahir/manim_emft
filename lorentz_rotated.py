from manim import *
import numpy as np

class VideoConcept1(ThreeDScene):
    def construct(self):
        self.camera.background_color = WHITE
        
        # Global styles for sleek, mathematical vectors
        vec_thickness = 0.015
        vec_radius = 0.05
        
        # Helper function to generate a clean x-y grid for our white background
        def create_grid():
            return NumberPlane(
                x_range=[-10, 10, 1],
                y_range=[-10, 10, 1],
                background_line_style={
                    "stroke_color": LIGHT_GREY,
                    "stroke_width": 1,
                    "stroke_opacity": 0.5
                },
                axis_config={
                    "stroke_color": GREY,
                    "stroke_width": 2
                }
            )
        
        # =======================================================
        # ACT 1: THE HOOK - Lorentz Force on a Single Charge
        # =======================================================
        # Camera theta is 30 degrees. Text rotation around Z needs to be 30 + 90 = 120 degrees to face camera.
        self.set_camera_orientation(phi=70*DEGREES, theta=30*DEGREES, distance=8)
        
        grid1 = create_grid()
        self.play(FadeIn(grid1))
        
        # The Charged Particle
        charge = Sphere(radius=0.15, color=RED).move_to(ORIGIN)
        lbl_charge = MathTex("+q", color=BLACK).rotate(axis=X_AXIS, angle=90*DEGREES).rotate(axis=Z_AXIS, angle=120*DEGREES).next_to(charge, UP)
        
        # Velocity, B-Field, and Force Vectors
        v_vec = Arrow3D(start=ORIGIN, end=[0, 3, 0], color=GREEN, thickness=vec_thickness, base_radius=vec_radius)
        lbl_v = MathTex(r"\vec{v}", color=GREEN).rotate(axis=X_AXIS, angle=90*DEGREES).rotate(axis=Z_AXIS, angle=120*DEGREES).next_to(v_vec, RIGHT)
        
        b_vec = Arrow3D(start=ORIGIN, end=[0, 0, 2], color=BLUE, thickness=vec_thickness, base_radius=vec_radius)
        lbl_b = MathTex(r"\vec{B}", color=BLUE).rotate(axis=X_AXIS, angle=90*DEGREES).rotate(axis=Z_AXIS, angle=120*DEGREES).next_to(b_vec, OUT)
        
        f_vec = Arrow3D(start=ORIGIN, end=[2, 0, 0], color=ORANGE, thickness=vec_thickness, base_radius=vec_radius)
        lbl_f = MathTex(r"\vec{F}_m = q(\vec{v} \times \vec{B})", color=ORANGE).rotate(axis=X_AXIS, angle=90*DEGREES).rotate(axis=Z_AXIS, angle=120*DEGREES).next_to(f_vec, RIGHT)
        
        # Animation Sequence
        self.play(FadeIn(charge), Write(lbl_charge))
        self.play(Create(v_vec), Write(lbl_v))
        self.play(Create(b_vec), Write(lbl_b))
        self.wait(0.5)
        self.play(Create(f_vec), Write(lbl_f))
        
        self.begin_ambient_camera_rotation(rate=20*DEGREES, about="theta")
        self.wait(3)
        self.stop_ambient_camera_rotation()
        
        # Clear the stage
        self.play(*[FadeOut(mob) for mob in self.mobjects])
        
        # =======================================================
        # ACT 2: THE CORE - Biot-Savart on a Straight Wire
        # =======================================================
        # Camera theta is 45 degrees. Text rotation around Z needs to be 45 + 90 = 135 degrees.
        self.set_camera_orientation(phi=75*DEGREES, theta=45*DEGREES, distance=10)
        
        grid2 = create_grid()
        self.play(FadeIn(grid2))
        
        wire_z = Cylinder(radius=0.05, height=8, direction=np.array([0,0,1]), color=GREY, fill_opacity=0.8)
        
        # Differential Current Element
        idl_start = np.array([0, 0, -0.5])
        idl_end = np.array([0, 0, 0.5])
        current_seg = Line(idl_start, idl_end, color=RED, stroke_width=8)
        lbl_idl = MathTex(r"I d\vec{l}", color=RED).rotate(axis=X_AXIS, angle=90*DEGREES).rotate(axis=Z_AXIS, angle=135*DEGREES).next_to(current_seg, LEFT)
        
        # Point P
        p_coord = np.array([0, 4, 0])
        point_p = Dot3D(point=p_coord, color=BLACK, radius=0.1)
        lbl_p = MathTex("P", color=BLACK).rotate(axis=X_AXIS, angle=90*DEGREES).rotate(axis=Z_AXIS, angle=135*DEGREES).next_to(point_p, UP)
        
        # Separation Vector
        r_vec = Arrow3D(start=[0,0,0], end=p_coord, color=DARK_BLUE, thickness=vec_thickness, base_radius=vec_radius)
        lbl_r = MathTex(r"\vec{r}_{sep}", color=DARK_BLUE).rotate(axis=X_AXIS, angle=90*DEGREES).rotate(axis=Z_AXIS, angle=135*DEGREES).next_to(r_vec, UP)
        
        # Resulting dB Vector
        db_vec = Arrow3D(start=p_coord, end=p_coord + np.array([-2, 0, 0]), color=ORANGE, thickness=vec_thickness, base_radius=vec_radius)
        lbl_db = MathTex(r"d\vec{B}", color=ORANGE).rotate(axis=X_AXIS, angle=90*DEGREES).rotate(axis=Z_AXIS, angle=135*DEGREES).next_to(db_vec, LEFT)
        
        formula1 = MathTex(r"d\vec{B} = \frac{\mu_0 I}{4\pi} \frac{d\vec{l} \times \hat{r}_{sep}}{r_{sep}^2}", color=BLACK)
        self.add_fixed_in_frame_mobjects(formula1)
        formula1.to_corner(UL)
        
        # Animation Sequence
        self.play(FadeIn(wire_z))
        self.play(Create(current_seg), Write(lbl_idl))
        self.play(FadeIn(point_p), Write(lbl_p))
        self.play(Create(r_vec), Write(lbl_r))
        self.play(Create(db_vec), Write(lbl_db))
        self.play(Write(formula1))
        
        self.begin_ambient_camera_rotation(rate=30*DEGREES, about="theta")
        self.wait(3)
        self.stop_ambient_camera_rotation()
        
        # Clear the stage
        self.play(*[FadeOut(mob) for mob in self.mobjects])
        
        # =======================================================
        # ACT 3: THE CLIMAX - Circular Loop Integration
        # =======================================================
        # Camera theta is 20 degrees. Text rotation around Z needs to be 20 + 90 = 110 degrees.
        self.set_camera_orientation(phi=70*DEGREES, theta=20*DEGREES, distance=10)
        
        grid3 = create_grid()
        self.play(FadeIn(grid3))
        
        loop = Torus(major_radius=3, minor_radius=0.05, color=GREY)
        p_loop = np.array([0, 0, 4])
        dot_p2 = Dot3D(point=p_loop, color=BLACK, radius=0.1)
        lbl_p2 = MathTex("P", color=BLACK).rotate(axis=X_AXIS, angle=90*DEGREES).rotate(axis=Z_AXIS, angle=110*DEGREES).next_to(dot_p2, RIGHT)
        
        # Opposite Differential Elements
        dl1_pos = np.array([3, 0, 0])
        dl2_pos = np.array([-3, 0, 0])
        
        seg1 = Line(dl1_pos + [0,-0.2,0], dl1_pos + [0,0.2,0], color=RED, stroke_width=8)
        seg2 = Line(dl2_pos + [0,0.2,0], dl2_pos + [0,-0.2,0], color=RED, stroke_width=8)
        
        # Separation Vectors
        r1 = Arrow3D(start=dl1_pos, end=p_loop, color=DARK_BLUE, thickness=vec_thickness, base_radius=vec_radius)
        r2 = Arrow3D(start=dl2_pos, end=p_loop, color=DARK_BLUE, thickness=vec_thickness, base_radius=vec_radius)
        
        # Opposing dB Vectors
        db1 = Arrow3D(start=p_loop, end=p_loop + np.array([-1.5, 0, 1.125]), color=ORANGE, thickness=vec_thickness, base_radius=vec_radius)
        db2 = Arrow3D(start=p_loop, end=p_loop + np.array([1.5, 0, 1.125]), color=ORANGE, thickness=vec_thickness, base_radius=vec_radius)
        
        lbl_db1 = MathTex(r"d\vec{B}_1", color=ORANGE).rotate(axis=X_AXIS, angle=90*DEGREES).rotate(axis=Z_AXIS, angle=110*DEGREES).next_to(db1, UP)
        lbl_db2 = MathTex(r"d\vec{B}_2", color=ORANGE).rotate(axis=X_AXIS, angle=90*DEGREES).rotate(axis=Z_AXIS, angle=110*DEGREES).next_to(db2, UP)
        
        # Net B Vector (Vertical addition, horizontal cancellation)
        db_net = Arrow3D(start=p_loop, end=p_loop + np.array([0, 0, 2.25]), color=RED, thickness=0.02, base_radius=0.08)
        lbl_net = MathTex(r"\vec{B}_{net}", color=RED).rotate(axis=X_AXIS, angle=90*DEGREES).rotate(axis=Z_AXIS, angle=110*DEGREES).next_to(db_net, RIGHT)
        
        formula2 = MathTex(r"\vec{B}_{net} = \int d\vec{B}_z \hat{k}", color=BLACK)
        self.add_fixed_in_frame_mobjects(formula2)
        formula2.to_corner(UR)
        
        # Animation Sequence
        self.play(FadeIn(loop), FadeIn(dot_p2), Write(lbl_p2))
        self.wait(0.5)
        self.play(Create(seg1), Create(r1))
        self.play(Create(db1), Write(lbl_db1))
        self.wait(0.5)
        self.play(Create(seg2), Create(r2))
        self.play(Create(db2), Write(lbl_db2))
        self.wait(1)
        
        # Show horizontal cancellation and vertical addition
        self.play(ReplacementTransform(VGroup(db1, db2), db_net), Write(lbl_net), Write(formula2))
        self.wait(1)
        
        # The Integral Sweep: Generate a cone of separation vectors wrapping around the loop
        cone_vectors = VGroup()
        for angle in np.linspace(0, 2*PI, 15):
            start_pt = np.array([3*np.cos(angle), 3*np.sin(angle), 0])
            r_vec_sweep = Arrow3D(start=start_pt, end=p_loop, color=DARK_BLUE, thickness=0.005, base_radius=0.02)
            cone_vectors.add(r_vec_sweep)
            
        self.play(Create(cone_vectors), run_time=3)
        
        self.begin_ambient_camera_rotation(rate=30*DEGREES, about="theta")
        self.wait(4)
        self.stop_ambient_camera_rotation()