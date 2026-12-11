from pathlib import Path

from manim import *

STILLS = Path(__file__).resolve().parent / "stills"  # slide stills saved by this scene

class RelativisticMagnetism(Scene):
    def construct(self):
        # ---------------------------------------------------------
        # SETUP: WHITE BACKGROUND & HELVETICA TEMPLATE
        # ---------------------------------------------------------
        self.camera.background_color = WHITE
        text_color = BLACK

        # Create a LaTeX template to enforce Helvetica (sans-serif) in MathTex
        helvetica_template = TexTemplate()
        helvetica_template.add_to_preamble(r"\usepackage[scaled]{helvet}")
        helvetica_template.add_to_preamble(r"\renewcommand\familydefault{\sfdefault}")
        helvetica_template.add_to_preamble(r"\usepackage[T1]{fontenc}")
        helvetica_template.add_to_preamble(r"\usepackage{sansmath}")
        helvetica_template.add_to_preamble(r"\sansmath")

        # ---------------------------------------------------------
        # PART 1: THE SETUP (THE LAB FRAME)
        # ---------------------------------------------------------
        
        title_lab = Text("1. The Setup (Lab Frame)", font="Helvetica", font_size=32, color=text_color).to_edge(UP)
        self.play(Write(title_lab))

        # Create the wire: MUST have a solid white fill to hide the back-half of the magnetic loops
        wire = Rectangle(width=12, height=1.2, color=BLACK, fill_color=WHITE, fill_opacity=1)
        wire.set_z_index(1) 
        self.play(Create(wire))

        # Show the current I explicitly with a distinct ORANGE arrow above the wire
        current_arrow = Arrow(LEFT * 2, RIGHT * 2, color=ORANGE, stroke_width=6).next_to(wire, UP, buff=0.2)
        current_label = MathTex("I", tex_template=helvetica_template, color=ORANGE).next_to(current_arrow, RIGHT)
        current_group = VGroup(current_arrow, current_label)
        current_group.set_z_index(2)

        num_charges = 8
        spacing = 1.0
        
        # Stationary positive ions in the lab frame 
        ions = VGroup(*[
            VGroup(Circle(radius=0.2, color=RED, fill_opacity=0.5), MathTex("+", tex_template=helvetica_template, font_size=30, color=WHITE))
            .move_to(RIGHT * (i - num_charges/2 + 0.5) * spacing + UP * 0.25)
            for i in range(num_charges)
        ]).set_z_index(2) # Render on top of the solid wire
        
        # Electrons moving left 
        electrons = VGroup(*[
            VGroup(Circle(radius=0.15, color=BLUE, fill_opacity=0.8), MathTex("-", tex_template=helvetica_template, font_size=30, color=WHITE))
            .move_to(RIGHT * (i - num_charges/2 + 0.5) * spacing + DOWN * 0.25)
            for i in range(num_charges)
        ]).set_z_index(2)

        self.play(FadeIn(ions), FadeIn(electrons))
        self.play(GrowArrow(current_arrow), Write(current_label))

        # External test charge q moving with the electrons
        test_charge = VGroup(Circle(radius=0.15, color=GREEN, fill_opacity=1), MathTex("+q", tex_template=helvetica_template, font_size=20, color=WHITE)).move_to(DOWN * 2.5)
        test_charge.set_z_index(2) 
        
        # Velocity arrow (z_index=0 puts it behind the green charge, but above the background)
        q_vel = Arrow(start=test_charge.get_center(), end=test_charge.get_center() + LEFT * 1.5, color=text_color, buff=0)
        q_vel.set_z_index(0)
        v_label = MathTex("v", tex_template=helvetica_template, color=text_color).next_to(q_vel, UP)
        
        self.play(FadeIn(test_charge), GrowArrow(q_vel), Write(v_label))

        # Animate electron motion
        def move_electrons(mob, dt):
            for e in mob:
                e.shift(LEFT * 1.5 * dt)
                if e.get_x() < -6:
                    e.shift(RIGHT * 12)

        electrons.add_updater(move_electrons)
        self.wait(3)
        electrons.remove_updater(move_electrons)

        # --> EXPORT FRAME FOR SLIDES <--
        self.renderer.camera.get_image().save(STILLS / "Step1_LabFrame.png")

        # ---------------------------------------------------------
        # PART 2: THE PARADIGM SHIFT (THE ELECTRON FRAME)
        # ---------------------------------------------------------
        
        self.play(FadeOut(title_lab), FadeOut(q_vel), FadeOut(v_label), FadeOut(current_group))
        
        title_shift = Text("2. The Paradigm Shift (Electron Frame)", font="Helvetica", font_size=32, color=text_color).to_edge(UP)
        self.play(Write(title_shift))

        # Lorentz contraction: Ions contract (moving), electrons expand (stationary)
        contracted_spacing = 0.6
        expanded_spacing = 1.6

        new_ions = VGroup(*[
            VGroup(Circle(radius=0.2, color=RED, fill_opacity=0.5), MathTex("+", tex_template=helvetica_template, font_size=30, color=WHITE))
            .move_to(RIGHT * (i - (num_charges+4)/2 + 0.5) * contracted_spacing + UP * 0.25)
            for i in range(num_charges + 4) 
        ]).set_z_index(2)

        new_electrons = VGroup(*[
            VGroup(Circle(radius=0.15, color=BLUE, fill_opacity=0.8), MathTex("-", tex_template=helvetica_template, font_size=30, color=WHITE))
            .move_to(RIGHT * (i - (num_charges-3)/2 + 0.5) * expanded_spacing + DOWN * 0.25)
            for i in range(num_charges - 3)
        ]).set_z_index(2)

        self.play(Transform(ions, new_ions), Transform(electrons, new_electrons), run_time=2)

        def move_ions(mob, dt):
            for ion in mob:
                ion.shift(RIGHT * 1.5 * dt)
                if ion.get_x() > 6:
                    ion.shift(LEFT * 12)

        ions.add_updater(move_ions)
        self.wait(2.5)
        ions.remove_updater(move_ions)

        # --> EXPORT FRAME FOR SLIDES <--
        self.renderer.camera.get_image().save(STILLS / "Step2_ElectronFrame.png")

        # ---------------------------------------------------------
        # PART 3: THE BROKEN NEUTRALITY
        # ---------------------------------------------------------
        
        self.play(FadeOut(title_shift))
        
        title_broken = Text("3. The Broken Neutrality", font="Helvetica", font_size=32, color=text_color).to_edge(UP)
        self.play(Write(title_broken))

        charged_label = MathTex(r"\lambda' > 0", tex_template=helvetica_template, color=RED).next_to(wire, UP, buff=0.5)
        self.play(Write(charged_label))

        # Show electric field line and force
        e_field_line = Arrow(start=wire.get_bottom() + DOWN*0.1, end=test_charge.get_top() + UP*0.1, color=ORANGE, stroke_width=4)
        e_field_line.set_z_index(3)
        e_label = MathTex(r"\mathbf{E}'", tex_template=helvetica_template, color=ORANGE).next_to(e_field_line, RIGHT)
        
        f_elec = Arrow(start=test_charge.get_bottom(), end=test_charge.get_bottom() + DOWN * 1.2, color=RED, buff=0.1)
        f_elec.set_z_index(3)
        f_elec_label = MathTex(r"\mathbf{F}' = q\mathbf{E}'", tex_template=helvetica_template, color=RED).next_to(f_elec, RIGHT)

        self.play(GrowArrow(e_field_line), Write(e_label))
        self.play(GrowArrow(f_elec), Write(f_elec_label))
        self.wait(2)

        # --> EXPORT FRAME FOR SLIDES <--
        self.renderer.camera.get_image().save(STILLS / "Step3_BrokenNeutrality.png")

        # ---------------------------------------------------------
        # PART 4: WHY WE NEED THE "MAGNETIC FIELD"
        # ---------------------------------------------------------
        
        self.play(
            FadeOut(title_broken), FadeOut(e_field_line), FadeOut(e_label), 
            FadeOut(f_elec), FadeOut(f_elec_label), FadeOut(charged_label),
            FadeOut(ions), FadeOut(electrons)
        )

        title_mag = Text("4. Why We Need the \"Magnetic Field\"", font="Helvetica", font_size=32, color=text_color).to_edge(UP)
        self.play(Write(title_mag))

        # Re-establish Lab Frame Spacing
        ions = VGroup(*[
            VGroup(Circle(radius=0.2, color=RED, fill_opacity=0.5), MathTex("+", tex_template=helvetica_template, font_size=30, color=WHITE))
            .move_to(RIGHT * (i - num_charges/2 + 0.5) * spacing + UP * 0.25)
            for i in range(num_charges)
        ]).set_z_index(2)
        
        electrons = VGroup(*[
            VGroup(Circle(radius=0.15, color=BLUE, fill_opacity=0.8), MathTex("-", tex_template=helvetica_template, font_size=30, color=WHITE))
            .move_to(RIGHT * (i - num_charges/2 + 0.5) * spacing + DOWN * 0.25)
            for i in range(num_charges)
        ]).set_z_index(2)
        
        self.play(FadeIn(ions), FadeIn(electrons), FadeIn(current_group))
        self.play(GrowArrow(q_vel), Write(v_label))

        # Shift the current group to the far right to prevent ANY overlap with the upcoming loops
        self.play(current_group.animate.shift(RIGHT * 4.5))

        # Define B directly beneath the title 
        eq_def = MathTex(r"\text{Define }\mathbf{B} \equiv \frac{\mu_o I}{2\pi r} \hat{\phi}", tex_template=helvetica_template, color=TEAL).next_to(title_mag, DOWN, buff=0.4)
        self.play(Write(eq_def))

        # --- THE 3D MAGNETIC FLUX LOOPS (SPLIT VERTICALLY) ---
        b_loops_left = VGroup()
        b_loops_right = VGroup()
        b_arrows = VGroup()

        for i in range(7):
            center_x = i - 3
            
            # RIGHT HALF: z_index = -1 sends it strictly behind the solid white wire
            # t_range from -PI/2 (bottom) to PI/2 (top) creates the right-side curve
            right_half = ParametricFunction(
                lambda t: np.array([center_x + 0.5 * np.cos(t), 1.4 * np.sin(t), 0]),
                t_range=[-PI/2, PI/2],
                color=TEAL, stroke_width=3
            ).set_z_index(-1)

            # LEFT HALF: z_index = 3 brings it strictly in front of the solid white wire and charges
            # t_range from PI/2 (top) to 3*PI/2 (bottom) creates the left-side curve
            left_half = ParametricFunction(
                lambda t: np.array([center_x + 0.5 * np.cos(t), 1.4 * np.sin(t), 0]),
                t_range=[PI/2, 3*PI/2],
                color=TEAL, stroke_width=3
            ).set_z_index(3)

            b_loops_right.add(right_half)
            b_loops_left.add(left_half)
            
            # ARROW: Attached to the bottom, pointing right
            arrow = Triangle(color=TEAL, fill_opacity=1).scale(0.12).rotate(-PI/2)
            arrow.move_to(np.array([center_x, -1.4, 0])).set_z_index(3)
            b_arrows.add(arrow)

        # Draw the left and right halves simultaneously to create the looping effect
        self.play(Create(b_loops_left), Create(b_loops_right), FadeIn(b_arrows), run_time=2)

        # Final force arrow with broken-up MathTex to color B correctly
        f_mag = Arrow(start=test_charge.get_bottom(), end=test_charge.get_bottom() + DOWN * 1.2, color=RED, buff=0.1)
        f_mag.set_z_index(3)
        
        f_mag_label = MathTex(r"\mathbf{F} = q\mathbf{v} \times ", r"\mathbf{B}", tex_template=helvetica_template)
        f_mag_label[0].set_color(RED)
        f_mag_label[1].set_color(TEAL)
        f_mag_label.next_to(f_mag, RIGHT)

        self.play(GrowArrow(f_mag), Write(f_mag_label))
        self.wait(1)

        # --> EXPORT FRAME FOR SLIDES <--
        self.renderer.camera.get_image().save(STILLS / "Step4_MagneticField.png")
        
        # Re-start the electrons so the final scene is animated while you talk
        electrons.add_updater(move_electrons)
        self.wait(4)
        electrons.remove_updater(move_electrons)