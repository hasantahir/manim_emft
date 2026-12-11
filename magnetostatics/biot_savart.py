# manim -pqh main.py (Class Name) -- Renders class in high quality and immediately plays video
# manim -pql main.py (Class Name) -- Renders class in low quality and immediately plays video

from manim import *
from math import sqrt
import numpy as np

class AmpLaw(ThreeDScene):
    def construct(self):
        self.camera.background_color = WHITE
        self.set_camera_orientation(phi=90*DEGREES, theta=-90*DEGREES, distance=10)

        # Mobjects/Groups
        infiniteWire1 = Cylinder(height=8, radius=1, fill_opacity=0.5, color=BLUE, direction=[0,1,0], show_ends=False)  
        infiniteWire2 = Cylinder(height=8, radius=1, fill_opacity=0.5, color=BLUE, direction=[0,1,0], show_ends=False)      
        infiniteWire3 = Cylinder(height=8, radius=1, fill_opacity=0.5, color=BLUE, direction=[0,1,0], show_ends=False)       
        wire = Cylinder(height=8, radius=1, fill_opacity=0.5, color=BLUE, direction=[0,1,0], show_ends=False)  
        wireCap1 = Cylinder(height=0.01, radius=1, fill_opacity=0.25, color=BLUE, direction=[0,1,0])
        wireCap2 = Cylinder(height=0.01, radius=1, fill_opacity=0.25, color=BLUE, direction=[0,1,0])
        loop = Cylinder(height=0.05, radius=2, fill_opacity=0, color=BLACK)  
        pointP = Dot3D(color=BLACK)
        current = Arrow3D(start=[0,-4,0], end=[0,-6,0], thickness=0.05, base_radius=0.1, height=0.5, color=BLACK)
        radiusArrow = Arrow3D(start=[0,0,0], end=[sqrt(2),0,sqrt(2)], thickness=0.05, base_radius=0.1, height=0.5, color=BLACK)
        texRadius = Tex("r", font_size=70, color=BLACK)
        texCurrent = Tex("I", font_size=70, color=BLACK)
        wireGroup = Group(wire, wireCap1, wireCap2, loop, pointP, current, texCurrent, radiusArrow, texRadius)
        radiusArrow2 = Arrow3D(start=[0,-8,0], end=[sqrt(0.125),-8,sqrt(0.125)], thickness=0.025, base_radius=0.05, height=0.25, color=BLACK)
        totalArrow = Arrow3D(start=[0,-8,0], end=[1,-8,0], thickness=0.025, base_radius=0.05, height=0.25, color=BLACK)
        texRadiusArrow2 = Tex("r", font_size=40, color=BLACK)
        texTotalArrow = Tex("a", font_size=40, color=BLACK)

        # creating infinite wire
        self.next_section(skip_animations=False)
        wireCap1.move_to([0,-4,0])
        wireCap2.move_to([0,4,0])   
        infiniteWire1.move_to([0,8,0])
        infiniteWire2.move_to([0,16,0])
        infiniteWire3.move_to([0,24,0])
        self.add_fixed_in_frame_mobjects(texCurrent)
        texCurrent.shift(LEFT*3+DOWN*2)
        self.remove(texCurrent)
        self.play(FadeIn(wire, infiniteWire1, infiniteWire2, infiniteWire3, wireCap1, current))
        self.move_camera(phi=80*DEGREES, theta=-75*DEGREES, distance=10)
        self.wait(0.5)
        self.play(FadeIn(texCurrent))
        
        # infinite wire to part of wire
        self.next_section(skip_animations=False)
        self.play(FadeOut(infiniteWire1, infiniteWire2, infiniteWire3), FadeIn(wireCap2)) 
        self.wait(1)

        # showing magnetic field
        self.next_section(skip_animations=False)
        def spiral_function(t):
            x = 2*np.cos(3 * t)
            y = -0.5 * t
            z = 2*np.sin(3 * t)
            return np.array([x, y, z])
        spiral = ParametricFunction(spiral_function, t_range=[-2*TAU, 2 * TAU, 0.01], color=RED, stroke_width=2)
        self.play(Create(spiral))
        self.wait(3)

        # creating pointP
        self.next_section(skip_animations=False)
        pointP.next_to(wire, RIGHT*7+UP*6)  
        self.play(FadeIn(pointP))
        self.play(pointP.animate.move_to([sqrt(2),0,sqrt(2)]), run_time=1)
        self.wait(1)
        self.play(FadeOut(spiral))

        # creating and centering circle
        self.next_section(skip_animations=False)
        loop.move_to(wire).rotate(axis=X_AXIS, angle=90*DEGREES)  
        self.play(FadeIn(loop))  
        self.wait(1)

        # creating radius
        self.next_section(skip_animations=False)
        self.add_fixed_in_frame_mobjects(texRadius)
        texRadius.shift(UP*0.5)
        self.remove(texRadius)
        self.play(FadeIn(radiusArrow, texRadius)) 
        self.wait(1)

        # revolving around wire
        self.next_section(skip_animations=False)
        self.play(FadeOut(texCurrent, texRadius))
        self.begin_ambient_camera_rotation(rate=30*DEGREES, about="theta")
        self.wait(4)
        self.stop_ambient_camera_rotation()

        # moving wire to left
        self.next_section(skip_animations=False)
        self.move_camera(phi=80*DEGREES, theta=-75*DEGREES, distance=10, run_time=3)
        self.play(FadeIn(texCurrent, texRadius))
        self.play(wireGroup.animate.shift(LEFT*3), run_time=2)

        # displaying Ampere's Law
        self.next_section(skip_animations=False)
        texTitle = MathTex(r"Ampere's Law", font_size=40, color=BLACK)
        tex1 = MathTex(r"\oint_{}^{}\overrightarrow{B}\space\bullet\space d\overrightarrow{s}\space=\space\mu_oI_{total}", font_size=40, color=BLACK)
        tex2 = MathTex(r"\oint_{}^{}\overrightarrow{B}\space\bullet\space d\overrightarrow{s}\space=\space\mu_oI", font_size=40, color=BLACK)
        tex3 = MathTex(r"\overrightarrow{B}\oint_{}^{}d\overrightarrow{s}\space=\space\mu_oI", font_size=40, color=BLACK)
        tex4 = MathTex(r"\overrightarrow{B}(2\pi r)\space=\space\mu_oI", font_size=40, color=BLACK)
        tex5 = MathTex(r"\overrightarrow{B}\space=\space\frac{\mu_oI}{2\pi r}", font_size=70, color=BLACK)

        for tex in [texTitle, tex1, tex2, tex3, tex4, tex5]:
            tex.rotate(axis=X_AXIS, angle=90*DEGREES).rotate(axis=Z_AXIS, angle=15*DEGREES)

        texTitle.shift(RIGHT*3+OUT*2)
        tex1.shift(RIGHT*3+OUT*2)
        tex2.shift(RIGHT*3+OUT*1)
        tex3.shift(RIGHT*3+OUT*0)
        tex4.shift(RIGHT*3+OUT*-1)
        tex5.shift(RIGHT*3+OUT*0.5)

        self.play(Write(texTitle))
        self.wait()
        self.play(Transform(texTitle, tex1))
        self.wait()
        self.play(Transform(tex1, tex2))
        self.wait()
        self.play(Transform(tex2, tex3))
        self.wait()
        self.play(Transform(tex3, tex4))
        self.wait()
        self.play(FadeOut(texTitle, tex1, tex2, tex3), ReplacementTransform(tex4, tex5))

        # scaling the wire
        self.next_section(skip_animations=False)
        self.play(FadeOut(tex5))
        self.play(wireGroup.animate.shift(RIGHT*3), run_time=2)
        self.play(FadeOut(texRadius, radiusArrow, texCurrent, current))
        self.move_camera(phi=90*DEGREES, theta=-90*DEGREES, distance=5, run_time=2)
        self.add_fixed_in_frame_mobjects(texRadiusArrow2, texTotalArrow)
        self.remove(texRadiusArrow2, texTotalArrow)
        texRadiusArrow2.shift(LEFT*3.5+UP*0.5)
        texTotalArrow.next_to(LEFT*3.25+DOWN*0.25)
        self.play(wireCap1.animate.move_to([0,-8,0]), wireCap2.animate.move_to([0, 0, 0]), wire.animate.move_to([0, -4, 0]), loop.animate.move_to([0,-8,0]).scale(0.25), pointP.animate.move_to([sqrt(0.125),-8,sqrt(0.125)]))
        
        # Moving the wire
        self.next_section(skip_animations=False)
        self.play(FadeIn(radiusArrow2, totalArrow))
        self.play(wireCap1.animate.shift(LEFT*2), wireCap2.animate.shift(LEFT*2), wire.animate.shift(LEFT*2), loop.animate.shift(LEFT*2), radiusArrow2.animate.shift(LEFT*2), pointP.animate.shift(LEFT*2), totalArrow.animate.shift(LEFT*2))
        self.play(FadeIn(texRadiusArrow2, texTotalArrow))

        # displaying Ampere's Law inner
        self.next_section(skip_animations=False)
        texTitle2 = MathTex(r"Ampere's Law", font_size=40, color=BLACK)
        tex6 = MathTex(r"\oint_{}^{}\overrightarrow{B}\space\bullet\space d\overrightarrow{s}\space=\space\mu_oI_{total}", font_size=40, color=BLACK)
        tex7 = MathTex(r"\oint_{}^{}\overrightarrow{B}\space\bullet\space d\overrightarrow{s}\space=\space\mu_o\frac{Ir^2}{a^2}", font_size=40, color=BLACK)
        tex8 = MathTex(r"\overrightarrow{B}\oint_{}^{}d\overrightarrow{s}\space=\space\frac{\mu_oIr^2}{a^2}", font_size=40, color=BLACK)
        tex9 = MathTex(r"\overrightarrow{B}(2\pi r)\space=\space\frac{\mu_oIr^2}{a^2}", font_size=40, color=BLACK)
        tex10 = MathTex(r"\overrightarrow{B}\space=\space\frac{\mu_oIr}{2\pi a^2}", font_size=70, color=BLACK)
        tex11 = MathTex(r"I_{total}\neq I", font_size=40, color=BLACK)
        tex12 = MathTex(r"I_{total}=J\space\bullet\space area", font_size=40, color=BLACK)
        tex13 = MathTex(r"I_{total}=\frac{I}{\pi a^2}\space\bullet\space \pi r^2", font_size=40, color=BLACK)
        tex14 = MathTex(r"I_{total}=\frac{Ir^2}{a^2}", font_size=40, color=BLACK)

        for tex in [texTitle2, tex6, tex7, tex8, tex9, tex10, tex11, tex12, tex13, tex14]:
            tex.rotate(axis=X_AXIS, angle=90*DEGREES)

        texTitle2.shift(RIGHT*2.5+OUT*2)
        tex6.shift(RIGHT*2.5+OUT*2)
        tex7.shift(RIGHT*2.5+OUT*1)
        tex8.shift(RIGHT*2.5+OUT*0)
        tex9.shift(RIGHT*2.5+OUT*-1)
        tex10.shift(RIGHT*2.5+OUT*0.5)
        tex11.shift(LEFT*3.5+OUT*2.5)
        tex12.shift(LEFT*3.5+OUT*2.5)
        tex13.shift(LEFT*3.5+OUT*2.5)
        tex14.shift(LEFT*3.5+OUT*2.5)

        self.play(Write(texTitle2))
        self.wait()
        self.play(Write(tex11))
        self.wait()
        self.play(ReplacementTransform(tex11, tex12))
        self.wait()
        self.play(ReplacementTransform(tex12, tex13))
        self.wait()
        self.play(ReplacementTransform(tex13, tex14))
        self.wait()
        self.play(Transform(texTitle2, tex6))
        self.wait()
        self.play(Transform(tex6, tex7))
        self.wait()
        self.play(Transform(tex7, tex8))
        self.wait()
        self.play(Transform(tex8, tex9))
        self.wait()
        self.play(FadeOut(texTitle2, tex6, tex7, tex8), ReplacementTransform(tex9, tex10))

        # showing the two final solutions and placing them
        self.next_section(skip_animations=False)
        tex5.rotate(axis=X_AXIS, angle=-90*DEGREES).rotate(axis=Z_AXIS, angle=2*DEGREES)
        tex5.shift(LEFT*0.5+UP*2.5)
        self.play(FadeOut(tex14, tex10, texRadiusArrow2, texTotalArrow, totalArrow, radiusArrow2, wireCap1, wireCap2, wire, loop, pointP))
        self.move_camera(phi=0*DEGREES, theta=-90*DEGREES, distance=5, run_time=0.5)
        tex10.shift(LEFT*5+UP*2.5).rotate(axis=X_AXIS, angle=-90*DEGREES)
        self.play(FadeIn(tex5, tex10))

        # showing graph of the two solutions
        self.next_section(skip_animations=False)
        axes = Axes(x_range = [0, 6, 1], y_range = [0, 3, 1], 
                           x_length=6, y_length=3,
                           axis_config={"include_tip": False, "color": BLACK} 
                           )
        axis_labels = axes.get_axis_labels(x_label="r", y_label="B(r)")
        axis_labels.set_color(BLACK)
        axis_r = MathTex(r"a", font_size=40, color=BLACK).shift(DOWN*2+LEFT*2)
        axis_max = MathTex(r"\frac{\mu_oI}{2\pi a}", font_size=40, color=BLACK).shift(LEFT*3.5)
        graph_vary1 = MathTex(r"r", font_size=40, color=BLACK).shift(LEFT*2.5+UP*0.5)
        graph_vary2 = MathTex(r"\frac{1}{r}", font_size=40, color=BLACK).shift(UP*0.5)
        graph = axes.plot(lambda x : 2*x if x<1 else 2/x, x_range = [0,6], color=RED)
        
        graphGroup = VGroup(axis_labels, axis_r, graph_vary1, graph_vary2, graph, axes)
        graphGroup.shift(DOWN*1)
        self.play(DrawBorderThenFill(axes), Write(axis_labels))
        self.play(Create(graph))
        self.play(FadeIn(axis_r, axis_max, graph_vary1, graph_vary2))


class BiotSavartLaw(ThreeDScene):
    def construct(self):
        self.camera.background_color = WHITE
        self.set_camera_orientation(phi=70*DEGREES, theta=45*DEGREES, distance=10)

        # Global configs for slimmer vectors
        vec_thickness = 0.015
        vec_radius = 0.05

        # =======================================================
        # SCENE 1: Straight Wire along Z-axis
        # =======================================================
        axes = ThreeDAxes(color=BLACK)
        wire_z = Cylinder(radius=0.1, height=8, direction=np.array([0,0,1]), color=BLUE, fill_opacity=0.6)
        
        # Current element Idl and Point P
        idl_start = np.array([0, 0, -1])
        idl_end = np.array([0, 0, 1])
        current_segment = Line(idl_start, idl_end, color=ORANGE, stroke_width=6)
        point_p_coord = np.array([3, 0, 2])
        point_p = Dot3D(point=point_p_coord, color=BLACK, radius=0.15)
        
        # Vectors (made thinner)
        vec_r = Arrow3D(start=[0,0,0], end=point_p_coord, color=BLACK, thickness=vec_thickness, base_radius=vec_radius)
        vec_r_prime = Arrow3D(start=[0,0,0], end=[0,0,0.5], color=DARK_BLUE, thickness=vec_thickness, base_radius=vec_radius)
        vec_sep = Arrow3D(start=[0,0,0.5], end=point_p_coord, color=GREEN, thickness=vec_thickness, base_radius=vec_radius)
        
        # Resulting dB
        db_vec = Arrow3D(start=point_p_coord, end=point_p_coord + np.array([0, 2, 0]), color=RED, thickness=vec_thickness, base_radius=vec_radius)
        
        # Text Labels (rotated to face upright)
        lbl_p = MathTex("P", color=BLACK).rotate(axis=X_AXIS, angle=90*DEGREES).next_to(point_p, RIGHT)
        lbl_sep = MathTex(r"\vec{r}_{sep}", color=GREEN).rotate(axis=X_AXIS, angle=90*DEGREES).next_to(vec_sep, UP)
        lbl_db = MathTex(r"d\vec{B}", color=RED).rotate(axis=X_AXIS, angle=90*DEGREES).next_to(db_vec, OUT)
        formula = MathTex(r"d\vec{B} = \frac{\mu_0 I}{4\pi} \frac{d\vec{l} \times \hat{r}_{sep}}{r_{sep}^2}", color=BLACK)
        
        self.add_fixed_in_frame_mobjects(formula)
        formula.to_corner(UL)
        
        self.play(FadeIn(axes), FadeIn(wire_z))
        self.play(Create(current_segment))
        self.play(FadeIn(point_p), Write(lbl_p))
        self.play(Create(vec_r), Create(vec_r_prime))
        self.play(Create(vec_sep), Write(lbl_sep))
        self.play(Create(db_vec), Write(lbl_db))
        self.play(Write(formula))
        self.begin_ambient_camera_rotation(rate=30*DEGREES, about="theta")
        self.wait(3)
        self.stop_ambient_camera_rotation()
        
        # Clear out scene 1
        self.play(*[FadeOut(mob) for mob in self.mobjects])

        # =======================================================
        # SCENE 2: Loop of Current
        # =======================================================
        self.set_camera_orientation(phi=60*DEGREES, theta=30*DEGREES, distance=10)
        axes2 = ThreeDAxes(color=BLACK)
        loop = Torus(major_radius=3, minor_radius=0.1, color=BLUE)
        
        p_loop = np.array([0, 0, 4])
        dot_p_loop = Dot3D(point=p_loop, color=BLACK)
        
        # Current elements on opposite sides
        dl_1 = np.array([3, 0, 0])
        dl_2 = np.array([-3, 0, 0])
        
        # Thinner Vectors
        sep_1 = Arrow3D(start=dl_1, end=p_loop, color=GREEN, thickness=vec_thickness, base_radius=vec_radius)
        sep_2 = Arrow3D(start=dl_2, end=p_loop, color=GREEN, thickness=vec_thickness, base_radius=vec_radius)
        db_1 = Arrow3D(start=p_loop, end=p_loop + np.array([-1.5, 0, 2]), color=RED, thickness=vec_thickness, base_radius=vec_radius)
        db_2 = Arrow3D(start=p_loop, end=p_loop + np.array([1.5, 0, 2]), color=RED, thickness=vec_thickness, base_radius=vec_radius)
        db_net = Arrow3D(start=p_loop, end=p_loop + np.array([0, 0, 4]), color=ORANGE, thickness=vec_thickness, base_radius=vec_radius)
        
        # Upright Labels
        lbl_db_net = MathTex(r"\vec{B}_{net}", color=ORANGE).rotate(axis=X_AXIS, angle=90*DEGREES).next_to(db_net, RIGHT)
        formula2 = MathTex(r"B_z = \frac{\mu_0 I R^2}{2(R^2 + z^2)^{3/2}}", color=BLACK)
        
        self.add_fixed_in_frame_mobjects(formula2)
        formula2.to_corner(UL)
        
        self.play(FadeIn(axes2), Create(loop))
        self.play(FadeIn(dot_p_loop))
        self.play(Create(sep_1), Create(sep_2))
        self.play(Create(db_1), Create(db_2))
        self.wait(1)
        self.play(ReplacementTransform(VGroup(db_1, db_2), db_net), Write(lbl_db_net))
        self.play(Write(formula2))
        self.wait(2)
        
        # Clear out scene 2
        self.play(*[FadeOut(mob) for mob in self.mobjects])

        # =======================================================
        # SCENE 3: Uniformly Magnetized Cylinder
        # =======================================================
        self.set_camera_orientation(phi=75*DEGREES, theta=45*DEGREES, distance=10)
        
        magnet = Cylinder(radius=1.5, height=4, direction=np.array([0,0,1]), color=GREY, fill_opacity=0.5)
        
        # Thinner Vector
        magnetization_vec = Arrow3D(start=[0,0,-1], end=[0,0,1], color=RED, thickness=vec_thickness, base_radius=vec_radius)
        
        # Upright Labels
        lbl_M = MathTex(r"\vec{M}", color=RED).rotate(axis=X_AXIS, angle=90*DEGREES).next_to(magnetization_vec, RIGHT)
        
        # Bound Surface Current (Spiraling arrows to represent K_b)
        def kb_path(t):
            return np.array([1.6 * np.cos(t), 1.6 * np.sin(t), -2 + 4 * (t/(4*PI))])
        
        kb_spiral = ParametricFunction(kb_path, t_range=[0, 4*PI, 0.1], color=BLUE, stroke_width=4)
        
        # Keep fixed in frame since it reads best as a 2D overlay
        lbl_Kb = MathTex(r"\vec{K}_b = \vec{M} \times \hat{n}", color=BLUE)
        self.add_fixed_in_frame_mobjects(lbl_Kb)
        lbl_Kb.to_corner(UR)
        
        self.play(FadeIn(magnet))
        self.play(Create(magnetization_vec), Write(lbl_M))
        self.wait(1)
        self.play(Create(kb_spiral), Write(lbl_Kb))
        self.begin_ambient_camera_rotation(rate=45*DEGREES, about="theta")
        self.wait(3)
        self.stop_ambient_camera_rotation()
        
        # Clear out scene 3
        self.play(*[FadeOut(mob) for mob in self.mobjects])

        # =======================================================
        # SCENE 4: Toroid with Air Gap
        # =======================================================
        self.set_camera_orientation(phi=45*DEGREES, theta=-45*DEGREES, distance=12)
        
        # Parametric Surface for Toroid Core (Leaves a gap from 2*PI - 0.3 to 2*PI + 0.3)
        def param_torus(u, v):
            R = 3.0
            r = 0.8
            x = (R + r * np.cos(v)) * np.cos(u)
            y = (R + r * np.cos(v)) * np.sin(u)
            z = r * np.sin(v)
            return np.array([x, y, z])
            
        toroid_core = Surface(
            param_torus,
            u_range=[0.3, 2*PI - 0.3],
            v_range=[0, 2*PI],
            resolution=(32, 16),
            color=DARK_GREY,
            fill_opacity=0.8
        )
        
        # Coil wrapping around the toroid
        def coil_path(t):
            R = 3.0
            r_tube = 0.9 # Slightly larger than the core to sit on the surface
            N = 40 # Number of turns
            x = (R + r_tube * np.cos(N * t)) * np.cos(t)
            y = (R + r_tube * np.cos(N * t)) * np.sin(t)
            z = r_tube * np.sin(N * t)
            return np.array([x, y, z])
            
        coil = ParametricFunction(coil_path, t_range=[0.35, 2*PI - 0.35, 0.01], color=ORANGE, stroke_width=3)
        
        # Main Magnetic field line going through the center of the torus
        def b_field_path(t):
            R = 3.0
            return np.array([R * np.cos(t), R * np.sin(t), 0])
            
        b_field_core = ParametricFunction(b_field_path, t_range=[0.3, 2*PI - 0.3, 0.05], color=RED, stroke_width=5)
        b_field_gap = ParametricFunction(b_field_path, t_range=[-0.3, 0.3, 0.05], color=RED_A, stroke_width=5) # Fringing field across gap
        
        lbl_N_turns = MathTex(r"N \text{ turns}", color=ORANGE)
        self.add_fixed_in_frame_mobjects(lbl_N_turns)
        lbl_N_turns.to_corner(UL)
        
        lbl_air_gap = MathTex(r"\text{Air Gap}", color=BLACK)
        self.add_fixed_in_frame_mobjects(lbl_air_gap)
        lbl_air_gap.to_corner(UR)
        
        self.play(Create(toroid_core))
        self.play(Create(coil), Write(lbl_N_turns))
        self.wait(1)
        self.play(Create(b_field_core))
        self.play(Create(b_field_gap), Write(lbl_air_gap))
        
        self.begin_ambient_camera_rotation(rate=30*DEGREES, about="theta")
        self.wait(4)
        self.stop_ambient_camera_rotation()