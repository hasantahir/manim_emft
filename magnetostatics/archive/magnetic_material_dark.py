from manim import *
import random

class MagneticMaterials(Scene):
    def construct(self):
        # ---------------------------------------------------------
        # SCENE 1: Introduction
        # ---------------------------------------------------------
        title = Text("Magnetic Materials", font_size=56, color=BLUE)
        subtitle = Text("Inspired by MIT 8.02", font_size=32, color=GRAY)
        subtitle.next_to(title, DOWN)
        
        self.play(Write(title))
        self.play(FadeIn(subtitle))
        self.wait(2)
        self.play(FadeOut(title), FadeOut(subtitle))

        # ---------------------------------------------------------
        # SCENE 2: Paramagnetism
        # ---------------------------------------------------------
        para_title = Text("Paramagnetism", font_size=40).to_edge(UP)
        para_desc = Text("Atomic dipoles are randomly oriented", font_size=24, color=GRAY).next_to(para_title, DOWN)
        self.play(Write(para_title), FadeIn(para_desc))

        # Create randomly oriented dipoles (arrows)
        dipoles = VGroup()
        for i in range(-5, 6):
            for j in range(-2, 3):
                angle = random.uniform(0, 2 * PI)
                arrow = Arrow(ORIGIN, UP * 0.6, buff=0, color=BLUE_B).rotate(angle)
                arrow.move_to(RIGHT * i * 1.2 + UP * j * 1.2 + DOWN * 0.5)
                dipoles.add(arrow)

        self.play(
            LaggedStart(*[Create(arrow) for arrow in dipoles], lag_ratio=0.01),
            run_time=2,
        )
        self.wait(1)

        # Apply External B-Field
        b_field_text = Text("External B-Field Applied", color=YELLOW, font_size=30).to_edge(DOWN)
        b_field_arrows = VGroup(*[
            Line(LEFT * 7, RIGHT * 7, color=YELLOW, stroke_opacity=0.3).shift(UP * k * 1.2 + DOWN * 0.5) 
            for k in range(-2, 3)
        ])
        
        self.play(Write(b_field_text), FadeIn(b_field_arrows))

        # Partially align dipoles to represent weak paramagnetism
        para_align_anims = []
        for arrow in dipoles:
            # They align roughly to the right (angle 0), but with some thermal noise
            target_angle = random.uniform(-PI/4, PI/4)
            current_angle = arrow.get_angle()
            para_align_anims.append(Rotate(arrow, target_angle - current_angle))
            
        self.play(*para_align_anims, run_time=2)
        self.wait(2)
        self.play(FadeOut(dipoles), FadeOut(b_field_arrows), FadeOut(b_field_text), FadeOut(para_title), FadeOut(para_desc))

        # ---------------------------------------------------------
        # SCENE 3: Ferromagnetism & Domains
        # ---------------------------------------------------------
        ferro_title = Text("Ferromagnetism", font_size=40).to_edge(UP)
        ferro_desc = Text("Dipoles form highly aligned 'Magnetic Domains'", font_size=24, color=GRAY).next_to(ferro_title, DOWN)
        self.play(Write(ferro_title), FadeIn(ferro_desc))

        # Create 4 distinct magnetic domains
        domain_centers_and_angles = [
            (UP * 1.5 + RIGHT * 3, PI / 4, TEAL),
            (UP * 1.5 + LEFT * 3, 3 * PI / 4, GREEN),
            (DOWN * 1.5 + RIGHT * 3, -PI / 4, PURPLE),
            (DOWN * 1.5 + LEFT * 3, -3 * PI / 4, MAROON)
        ]

        domain_groups = VGroup()
        for pos, angle, color in domain_centers_and_angles:
            group = VGroup()
            for i in range(-2, 3):
                for j in range(-1, 2):
                    arrow = Arrow(ORIGIN, RIGHT * 0.7, buff=0, color=color).rotate(angle)
                    arrow.move_to(pos + RIGHT * i * 1.0 + UP * j * 1.0)
                    group.add(arrow)
            domain_groups.add(group)

        self.play(FadeIn(domain_groups, shift=UP))
        self.wait(2)

        # Apply Strong B Field (Barkhausen effect representation)
        ferro_b_text = Text("Strong External B-Field Applied", color=YELLOW, font_size=30).to_edge(DOWN)
        self.play(Write(ferro_b_text), FadeIn(b_field_arrows))

        # All domains snap into nearly perfect alignment
        ferro_align_anims = []
        for group in domain_groups:
            for arrow in group:
                current_angle = arrow.get_angle()
                # Snap exactly to the field direction (0 radians)
                ferro_align_anims.append(Rotate(arrow, 0 - current_angle))
                ferro_align_anims.append(arrow.animate.set_color(YELLOW_C))

        self.play(*ferro_align_anims, run_time=1.5)
        self.wait(2)

        # ---------------------------------------------------------
        # SCENE 4: Curie Temperature
        # ---------------------------------------------------------
        curie_text = Text("Heating above Curie Temperature (Thermal Agitation)", color=RED, font_size=30).to_edge(DOWN)
        self.play(
            Transform(ferro_b_text, curie_text), 
            FadeOut(b_field_arrows),
            ferro_desc.animate.become(Text("Thermal energy destroys domain alignment", font_size=24, color=RED).next_to(ferro_title, DOWN))
        )

        # Randomize the arrows aggressively to simulate thermal breakdown
        curie_anims = []
        for group in domain_groups:
            for arrow in group:
                target_angle = random.uniform(0, 2 * PI)
                current_angle = arrow.get_angle()
                curie_anims.append(Rotate(arrow, target_angle - current_angle))
                curie_anims.append(arrow.animate.set_color(RED_B))
                
        self.play(*curie_anims, run_time=2)
        self.wait(2)

        # Outro
        self.play(
            *[FadeOut(m) for m in self.mobjects]
        )


class MagneticMaterial(MagneticMaterials):
    pass