from manim import *
import random

class MagneticMaterialsClear(Scene):
    def construct(self):
        # Set background to white for clarity
        self.camera.background_color = WHITE
        
        # --- Helper for B-Field Arrows ---
        def get_b_field(direction=RIGHT, color=BLUE_B):
            arrows = VGroup(*[
                Arrow(LEFT * 7 * direction[0], RIGHT * 7 * direction[0], buff=0, color=color, stroke_opacity=0.3)
                .shift(UP * k * 1.2) for k in range(-3, 4)
            ])
            return arrows

        # ---------------------------------------------------------
        # PART 1: Diamagnetism
        # ---------------------------------------------------------
        dia_title = Text("Diamagnetism", font="Helvetica", color=BLACK).to_edge(UP)
        self.play(Write(dia_title))

        atoms = VGroup(*[Dot(radius=0.15, color=GRAY) for _ in range(15)])
        atoms.arrange_in_grid(rows=3, cols=5, buff=2).shift(DOWN * 0.5)
        self.play(FadeIn(atoms))
        self.wait(1)

        # B-Field On (Pointing Right)
        b_field_right = get_b_field(RIGHT)
        b_label = Text("External B-Field", font="Helvetica", color=BLUE_E, font_size=24).to_edge(UR)
        self.play(FadeIn(b_field_right), Write(b_label))

        # Diamagnetic dipoles point Left
        dia_dipoles = VGroup()
        for atom in atoms:
            arrow = Arrow(atom.get_center() + RIGHT * 0.3, atom.get_center() + LEFT * 0.6, buff=0, color=RED_D, max_tip_length_to_length_ratio=0.25)
            dia_dipoles.add(arrow)

        self.play(
            LaggedStart(*[GrowArrow(arrow) for arrow in dia_dipoles], lag_ratio=0.1),
            run_time=1.5,
        )
        self.wait(2)
        
        self.play(
            FadeOut(dia_dipoles), FadeOut(atoms), FadeOut(b_field_right), 
            FadeOut(b_label), FadeOut(dia_title)
        )

        # ---------------------------------------------------------
        # PART 2: Paramagnetism (Synchronized Alignment)
        # ---------------------------------------------------------
        para_title = Text("Paramagnetism", font="Helvetica", color=BLACK).to_edge(UP)
        self.play(Write(para_title))

        # Initial random state
        para_dipoles = VGroup()
        random.seed(42) # Fixed seed for predictable clean random angles
        for _ in range(40):
            dot_pos = [random.uniform(-5, 5), random.uniform(-2, 2), 0]
            arrow = Arrow(ORIGIN, RIGHT * 0.5, color=BLACK, buff=0).rotate(random.uniform(0, 2*PI))
            arrow.move_to(dot_pos)
            para_dipoles.add(arrow)
        
        self.play(
            LaggedStart(*[Create(arrow) for arrow in para_dipoles], lag_ratio=0.01),
            run_time=1.5,
        )
        self.wait(1)

        # Field ON (Right) -> Dipoles align SIMULTANEOUSLY with the field fading in
        self.play(
            FadeIn(b_field_right, shift=RIGHT), # Field sweeps in from the left
            FadeIn(b_label),
            *[arrow.animate.set_color(BLUE_E).set_angle(0) for arrow in para_dipoles],
            run_time=2
        )
        self.wait(1.5)

        # Field OFF -> Loses magnetization instantly
        off_label = Text("Field Removed: Magnetisation Lost", font="Helvetica", color=RED_E, font_size=24).to_edge(UR)
        self.play(
            FadeOut(b_field_right), 
            Transform(b_label, off_label),
            *[arrow.animate.set_color(BLACK).set_angle(random.uniform(0, 2*PI)) for arrow in para_dipoles], 
            run_time=1.5
        )
        self.wait(1.5)

        # Field ON (Left) -> Aligns Left (Attracted to opposite pole) SIMULTANEOUSLY
        b_field_left = get_b_field(LEFT)
        rev_label = Text("Reversed B-Field Applied", font="Helvetica", color=BLUE_E, font_size=24).to_edge(UR)
        self.play(
            FadeIn(b_field_left, shift=LEFT), # Field sweeps in from the right
            Transform(b_label, rev_label),
            *[arrow.animate.set_color(BLUE_E).set_angle(PI) for arrow in para_dipoles], 
            run_time=2
        )
        self.wait(2)

        self.play(FadeOut(para_dipoles), FadeOut(b_field_left), FadeOut(b_label), FadeOut(para_title))

        # ---------------------------------------------------------
        # PART 3: Ferromagnetism (Domain Snap & Retention)
        # ---------------------------------------------------------
        ferro_title = Text("Ferromagnetism", font="Helvetica", color=BLACK).to_edge(UP)
        self.play(Write(ferro_title))

        # 8x8 Domain Grid
        domain_grid = VGroup()
        for x in range(8):
            for y in range(8):
                pos_x = x - 3.5
                pos_y = y - 3.5
                
                if pos_x < 0 and pos_y >= 0:
                    base_angle, color = PI/4, TEAL_E
                elif pos_x >= 0 and pos_y >= 0:
                    base_angle, color = 3*PI/4, GREEN_E
                elif pos_x < 0 and pos_y < 0:
                    base_angle, color = -PI/2, PURPLE_E
                else:
                    base_angle, color = -PI/8, MAROON_E
                
                arrow = Arrow(ORIGIN, RIGHT*0.45, buff=0, color=color).rotate(base_angle)
                arrow.move_to(RIGHT * pos_x * 0.7 + UP * pos_y * 0.7)
                domain_grid.add(arrow)

        self.play(FadeIn(domain_grid))
        self.wait(1)

        # Field ON (Right) -> Domains snap
        f_label = Text("External B-Field", font="Helvetica", color=BLUE_E, font_size=24).to_edge(UR)
        self.play(FadeIn(b_field_right, shift=RIGHT), FadeIn(f_label))

        snap_anims = []
        for color_target in [TEAL_E, GREEN_E, PURPLE_E, MAROON_E]:
            domain_anims = [
                arrow.animate(rate_func=rush_into).set_color(BLUE_E).set_angle(0)
                for arrow in domain_grid if arrow.get_color() == color_target
            ]
            if domain_anims:
                self.play(*domain_anims, run_time=0.5)

        self.wait(1.5)

        # Field OFF -> Retention (Becomes a permanent magnet)
        perm_label = Text("Field Removed: Stays Magnetised!", font="Helvetica", color=RED_E, font_size=24).to_edge(UR)
        self.play(FadeOut(b_field_right), Transform(f_label, perm_label))
        
        # A slight pulse to emphasize it's now generating its own field
        self.play(domain_grid.animate.scale(1.05), rate_func=there_and_back, run_time=0.8)
        self.wait(2)

        # Outro
        self.play(*[FadeOut(m) for m in self.mobjects])