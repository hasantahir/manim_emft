from manim import *
import numpy as np

class AmperesLawDerivation(Scene):
    def construct(self):
        # --- Set White Background ---
        self.camera.background_color = WHITE

        # --- Title ---
        # Set color to BLACK for visibility on white

        # --- 1. Starting Point: Integral Form ---
        step1_text = Text("Ampere's Law (Integral Form)", font_size=32, color=BLACK).to_edge(UP, buff=0.5)
        
        # Geometry: Line current (Wire)
        wire = Line(start=DOWN*3, end=UP*3, color=GREY_E) # Darker grey for white bg
        current_arrow = Arrow(start=DOWN*0.5, end=UP*1.5, color=GOLD, buff=0)
        current_label = MathTex("I_C", color=GOLD).next_to(current_arrow, RIGHT)
        
        # Amperian Path C (using Ellipse for perspective)
        path_c = Ellipse(width=4, height=1.5, color=BLUE_D) # Darker blue
        label_c = MathTex("C", color=BLUE_D).next_to(path_c, UR, buff=0.1)
        
        # Surface S (filled ellipse)
        surface_s = Ellipse(width=4, height=1.5, fill_opacity=0.3, color=BLUE_B, stroke_width=0)
        label_s = MathTex("S", color=BLUE_B).move_to(path_c.get_center() + DOWN*0.2 + RIGHT*0.5)

        # Magnetic Field H vectors around the ellipse
        h_field = VGroup()
        for i in range(8):
            p = i / 8
            pos = path_c.point_from_proportion(p)
            pos_next = path_c.point_from_proportion((p + 0.01) % 1)
            tangent = pos_next - pos
            angle = np.arctan2(tangent[1], tangent[0])
            
            # Changed arrow color to BLACK
            arrow = Arrow(max_tip_length_to_length_ratio=0.2, color=BLACK).scale(0.2).move_to(pos).rotate(angle)
            h_field.add(arrow)

        # Integral Equation (Color set to BLACK)
        integral_eq = MathTex(
            r"\oint_C \mathbf{H} \cdot d\mathbf{l}", "=", r"\int_S \mathbf{J} \cdot d\mathbf{S}",
            font_size=42, color=BLACK
        ).to_edge(DOWN, buff=.5)

        self.play(Write(step1_text))
        self.play(Create(wire), GrowArrow(current_arrow), Write(current_label))
        self.play(Create(path_c), Write(label_c))
        self.play(FadeIn(surface_s), Write(label_s))
        self.play(Create(h_field))
        self.play(Write(integral_eq))
        self.wait(2)
        
        self.camera.get_image().save("Slide_1_ampere_law.png")

        # --- 2. Stokes' Theorem ---
        self.play(
            FadeOut(wire), FadeOut(current_arrow), FadeOut(current_label), 
            FadeOut(h_field), FadeOut(label_s), FadeOut(label_c), 
            FadeOut(surface_s), FadeOut(path_c),
            step1_text.animate.become(Text("Stokes' Theorem", font_size=32, color=BLACK).to_edge(UP, buff=1.2))
        )
        
        stokes_eq = MathTex(
            r"\oint_C \mathbf{H} \cdot d\mathbf{l}", "=", r"\int_S (\nabla \times \mathbf{H}) \cdot d\mathbf{S}",
            font_size=42, color=BLACK
        ).move_to(ORIGIN)

        self.play(Write(stokes_eq))
        self.wait(2)
        
        self.camera.get_image().save("Slide_2_stokes.png")

        # --- 3. The Connection ---
        
        self.play(
            integral_eq.animate.move_to(UP*1),
            stokes_eq.animate.move_to(DOWN*1)
        )
        
        # Rectangles look better in dark colors on white bg
        rect1 = SurroundingRectangle(integral_eq[0], color=GOLD_E)
        rect2 = SurroundingRectangle(stokes_eq[0], color=GOLD_E)
        
        self.play(Create(rect1), Create(rect2))
        self.wait(1)

        connection_eq = MathTex(
            r"\int_S (\nabla \times \mathbf{H}) \cdot d\mathbf{S}", "=", r"\int_S \mathbf{J} \cdot d\mathbf{S}",
            font_size=42, color=BLACK
        ).move_to(ORIGIN)

        self.play(
            FadeOut(rect1), FadeOut(rect2),
            ReplacementTransform(VGroup(integral_eq, stokes_eq), connection_eq)
        )
        self.wait(2)

        # --- 4. Differential Form ---
        self.play(step1_text.animate.become(Text("Differential Form", font_size=32, color=BLACK).to_edge(UP, buff=1.2)))
        
        explanation = Text(
            "Equality holds for any arbitrary surface S.",
            font_size=24, color=BLUE_E
        ).next_to(connection_eq, UP, buff=0.5)

        differential_eq = MathTex(
            r"\nabla \times \mathbf{H}", "=", r"\mathbf{J}",
            font_size=60, color=GOLD_E # Darker gold for better contrast
        ).move_to(ORIGIN)

        self.play(Write(explanation))
        self.wait(1)
        self.play(
            ReplacementTransform(connection_eq, differential_eq), 
            FadeOut(explanation)
        )
        
        box = SurroundingRectangle(differential_eq, color=GOLD_E, buff=0.3)
        self.play(Create(box))
        self.wait(2)

        # --- Summary ---
        summary_text = Text(
            "Microscopic view: Curl of H at a point = Current density J at that point.",
            font_size=24, slant=ITALIC, color=BLACK
        ).to_edge(DOWN, buff=1)
        
        self.play(Write(summary_text))
        self.wait(3)