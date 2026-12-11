from pathlib import Path

from manim import *

STILLS = Path(__file__).resolve().parent / "stills"  # slide stills saved by this scene

class HallEffectWhiteBg(Scene):
    def construct(self):
        # 1. Use white background
        self.camera.background_color = WHITE

        # Create the "wire" (The aluminum plate)
        # Using dark borders and a light fill so it pops on the white background
        wire = Rectangle(width=10, height=4, color=BLACK, fill_color=LIGHT_GREY, fill_opacity=0.3)
        wire_label = Text("Conductor", font_size=24, color=BLACK, font="Helvetica").next_to(wire, UP)
        
        self.play(Create(wire), Write(wire_label))
        self.wait(1)

        # ---------------------------------------------------------
        # Scene 2: Normal Charge Flow (No Magnetic Field)
        # ---------------------------------------------------------
        no_b_text = Text("No Magnetic Field: Straight Flow", font_size=32, color=DARK_BLUE, font="Helvetica").to_edge(UP)
        self.play(Transform(wire_label, no_b_text))

        # The "Green Ball" representing an electron
        electron1 = Dot(color=GREEN_D, radius=0.25).move_to(LEFT * 6)
        e_label1 = Text("-", color=WHITE, font_size=24, font="Helvetica").move_to(electron1.get_center())
        charge1 = VGroup(electron1, e_label1)

        self.play(FadeIn(charge1))
        # Moves straight across the board
        self.play(charge1.animate.shift(RIGHT * 12), run_time=3, rate_func=linear)
        self.remove(charge1)

        # ---------------------------------------------------------
        # Scene 3: Applying the Magnetic Field & *Subtle* Deflection
        # ---------------------------------------------------------
        b_text = Text("Magnetic Field Applied (Into Screen)", font_size=32, color=DARK_BLUE, font="Helvetica").to_edge(UP)
        self.play(Transform(wire_label, b_text))

        # Create a grid of "X" marks to represent a uniform magnetic field into the screen
        b_field = VGroup(*[
            Text("x", font_size=24, color=RED_D, font="Helvetica").move_to(np.array([x, y, 0]))
            for x in range(-4, 5, 2) for y in range(-1, 2, 2)
        ])
        self.play(FadeIn(b_field))

        # A new green ball enters, but bends due to Lorentz Force
        electron2 = Dot(color=GREEN_D, radius=0.25).move_to(LEFT * 5)
        e_label2 = Text("-", color=WHITE, font_size=24, font="Helvetica").move_to(electron2.get_center())
        charge2 = VGroup(electron2, e_label2)
        
        self.play(FadeIn(charge2))
        
        # 3. The bend should not be that much
        # Decreased the angle drastically (to -PI/16) and pushed the end point further right 
        # to create a very gentle, drawn-out curve rather than a sharp drop.
        subtle_arc_path = ArcBetweenPoints(start=LEFT * 5, end=np.array([2, -1.75, 0]), angle=-PI/16)
        self.play(MoveAlongPath(charge2, subtle_arc_path), run_time=2.5, rate_func=linear)
        self.wait(1)
        
        self.camera.get_image().save(STILLS / "Slide_1_tilt.png")

        # ---------------------------------------------------------
        # Scene 4: The "Traffic Jam" (Charge Buildup)
        # ---------------------------------------------------------
        buildup_text = Text("Charges accumulate on the edges", font_size=32, color=DARK_BLUE, font="Helvetica").to_edge(UP)
        self.play(Transform(wire_label, buildup_text))

        # Populate the bottom with Green Balls (Negative)
        neg_charges = VGroup(*[
            Dot(color=GREEN_D, radius=0.25).move_to(np.array([x, -1.75, 0]))
            for x in range(-3, 4, 1)
        ])
        # Populate the top with Blue Balls (Positive 'holes' left behind)
        pos_charges = VGroup(*[
            Dot(color=BLUE_D, radius=0.25).move_to(np.array([x, 1.75, 0]))
            for x in range(-3, 4, 1)
        ])

        self.play(
            FadeOut(charge2),
            FadeIn(neg_charges),
            FadeIn(pos_charges)
        )
        self.wait(2)
        
        self.camera.get_image().save(STILLS / "Slide_2_charge_buildup.png")

        # ---------------------------------------------------------
        # Scene 5: Steady State (Forces Balancing)
        # ---------------------------------------------------------
        balance_text = Text("Steady State: Forces Cancel Out", font_size=32, color=DARK_BLUE, font="Helvetica").to_edge(UP)
        self.play(Transform(wire_label, balance_text))

        # New charge enters
        electron3 = Dot(color=GREEN_D, radius=0.25).move_to(LEFT * 5)
        e_label3 = Text("-", color=WHITE, font_size=24, font="Helvetica").move_to(electron3.get_center())
        charge3 = VGroup(electron3, e_label3)
        
        self.play(FadeIn(charge3))
        self.play(charge3.animate.move_to(LEFT * 2), run_time=1)

        # Draw force vectors
        # Magnetic force pushes down
        f_mag = Arrow(start=charge3.get_center(), end=charge3.get_center() + DOWN*1.5, color=RED_D, buff=0.1)
        f_mag_label = Text("Magnetic Force", font_size=18, color=RED_D, font="Helvetica").next_to(f_mag, RIGHT)
        
        # Electric force (from charge buildup) pushes up
        f_elec = Arrow(start=charge3.get_center(), end=charge3.get_center() + UP*1.5, color=BLUE_D, buff=0.1)
        f_elec_label = Text("Electric Force", font_size=18, color=BLUE_D, font="Helvetica").next_to(f_elec, RIGHT)

        self.play(GrowArrow(f_mag), Write(f_mag_label))
        self.play(GrowArrow(f_elec), Write(f_elec_label))
        self.wait(1.5)

        # Move the charge, vectors, and labels straight across the middle together
        moving_group = VGroup(charge3, f_mag, f_mag_label, f_elec, f_elec_label)
        self.play(moving_group.animate.shift(RIGHT * 7), run_time=3, rate_func=linear)
        self.play(FadeOut(moving_group))
        
        self.camera.get_image().save(STILLS / "Slide_3_forces_balancing.png")

        # ---------------------------------------------------------
        # Scene 6: Measuring the Hall Voltage
        # ---------------------------------------------------------
        voltage_text = Text("Voltage across the conductor = Hall Voltage", font_size=32, color=DARK_BLUE, font="Helvetica").to_edge(UP)
        self.play(Transform(wire_label, voltage_text))

        # Draw Voltmeter (Black outlines so it shows on white background)
        voltmeter_body = Circle(radius=0.6, color=BLACK, fill_color=WHITE, fill_opacity=1).move_to(RIGHT * 5)
        v_text = Text("V", font_size=36, color=BLACK, font="Helvetica").move_to(voltmeter_body.get_center())
        
        wire_up = Line(start=RIGHT * 5 + UP*0.6, end=np.array([5, 1.75, 0]), color=BLACK)
        wire_down = Line(start=RIGHT * 5 + DOWN*0.6, end=np.array([5, -1.75, 0]), color=BLACK)

        self.play(
            Create(wire_up),
            Create(wire_down),
            FadeIn(voltmeter_body),
            Write(v_text)
        )

        vh_label = MathTex("V_H", font_size=48, color=BLACK).next_to(voltmeter_body, RIGHT)
        self.play(Write(vh_label))
        self.wait(3)
        
        self.camera.get_image().save(STILLS / "Slide_4_hall_voltage.png")