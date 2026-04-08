from manim import *
import numpy as np

# Set the global background color to white
config.background_color = WHITE

# ==========================================
# 1. DIVERGENCE SCENE
# ==========================================
class DivergenceScene(Scene):
    def construct(self):
        # Text and formulas must explicitly be set to BLACK
        title = Text("Divergence", color=BLACK).to_edge(UP)
        formula = MathTex(r"\nabla \cdot \mathbf{E} = \frac{\rho}{\epsilon_0}", color=BLACK).next_to(title, DOWN)
        
        def div_func(pos):
            x, y, z = pos
            dist = max(np.sqrt(x**2 + y**2), 0.1)
            return np.array([x, y, 0]) / (dist**2)

        # Using darker variants for the vector field for better contrast on white
        vector_field = ArrowVectorField(
            div_func, x_range=[-7, 7, 1], y_range=[-3, 3, 1], colors=[BLUE_E, BLUE, RED_D]
        )
        
        charge = Dot(ORIGIN, radius=0.2, color=RED)
        label = MathTex("+q", color=BLACK).next_to(charge, DOWN)

        self.play(Write(title), Write(formula))
        self.play(Create(vector_field))
        self.play(FadeIn(charge), FadeIn(label))
        self.wait(2)


# ==========================================
# 2. COULOMB'S LAW SCENE
# ==========================================
class CoulombScene(Scene):
    def construct(self):
        title = Text("Coulomb's Law", color=BLACK).to_edge(UP)
        formula = MathTex(r"\mathbf{F} = k \frac{q_1 q_2}{r^2} \hat{\mathbf{r}}", color=BLACK).next_to(title, DOWN)
        
        q1 = Dot(LEFT * 2.5, radius=0.3, color=RED)
        q2 = Dot(RIGHT * 2.5, radius=0.3, color=RED)
        
        q1_label = MathTex("+q_1", color=BLACK).next_to(q1, UP)
        q2_label = MathTex("+q_2", color=BLACK).next_to(q2, UP)

        # Switched from GRAY to DARK_GRAY for visibility
        distance_line = DashedLine(q1.get_center(), q2.get_center(), color=DARK_GRAY)
        r_label = MathTex("r", color=BLACK).next_to(distance_line, UP)

        # Switched YELLOW to ORANGE because yellow is hard to read on white
        force1 = Arrow(start=q1.get_center(), end=q1.get_center() + LEFT * 2, color=ORANGE, buff=0.4)
        force2 = Arrow(start=q2.get_center(), end=q2.get_center() + RIGHT * 2, color=ORANGE, buff=0.4)
        
        f1_label = MathTex(r"\mathbf{F}_{12}", color=BLACK).next_to(force1, UP)
        f2_label = MathTex(r"\mathbf{F}_{21}", color=BLACK).next_to(force2, UP)

        self.play(Write(title), Write(formula))
        self.play(FadeIn(q1), FadeIn(q2), Write(q1_label), Write(q2_label))
        self.play(Create(distance_line), Write(r_label))
        self.play(GrowArrow(force1), GrowArrow(force2), Write(f1_label), Write(f2_label))
        self.wait(2)


# ==========================================
# 3. CURL SCENE
# ==========================================
class CurlScene(Scene):
    def construct(self):
        title = Text("Curl", color=BLACK).to_edge(UP)
        formula = MathTex(r"\nabla \times \mathbf{B} = \mu_0 \mathbf{J}", color=BLACK).next_to(title, DOWN)
        
        def curl_func(pos):
            x, y, z = pos
            dist = max(np.sqrt(x**2 + y**2), 0.1)
            return np.array([-y, x, 0]) / dist

        # Darkened the green for better contrast
        vector_field = ArrowVectorField(
            curl_func, x_range=[-7, 7, 1], y_range=[-3, 3, 1], colors=[TEAL_E, GREEN_D, RED_E]
        )
        
        wire = Dot(ORIGIN, radius=0.2, color=BLUE_D)
        # Stroke color changed to BLACK
        wire_cross = Cross(stroke_color=BLACK, stroke_width=4).scale(0.1).move_to(wire)
        label = MathTex(r"\mathbf{J} \otimes", color=BLACK).next_to(wire, DOWN, buff=0.4)

        self.play(Write(title), Write(formula))
        self.play(Create(vector_field))
        self.play(FadeIn(wire), Create(wire_cross), FadeIn(label))
        self.wait(2)


# ==========================================
# 4. BIOT-SAVART LAW SCENE
# ==========================================
class BiotSavartScene(Scene):
    def construct(self):
        title = Text("Biot-Savart Law", color=BLACK).to_edge(UP)
        formula = MathTex(r"d\mathbf{B} = \frac{\mu_0 I}{4\pi} \frac{d\mathbf{l} \times \hat{\mathbf{r}}}{r^2}", color=BLACK).next_to(title, DOWN)
        
        wire = Line(DOWN * 3, UP * 3, color=BLUE_D, stroke_width=6)
        # Switched YELLOW to ORANGE
        dl_element = Arrow(start=ORIGIN, end=UP, color=ORANGE, buff=0)
        dl_label = MathTex(r"I d\mathbf{l}", color=BLACK).next_to(dl_element, LEFT)

        # Switched WHITE point to BLACK
        point_p = Dot(RIGHT * 3 + UP * 1, color=BLACK)
        p_label = MathTex("P", color=BLACK).next_to(point_p, RIGHT)

        # Switched to DARK_GRAY
        r_vector = Arrow(start=ORIGIN, end=point_p.get_center(), color=DARK_GRAY, buff=0)
        r_label = MathTex(r"\mathbf{r}", color=BLACK).move_to(r_vector.get_center() + UP * 0.3)

        # Darkened the green indicators
        b_field_cross = Cross(stroke_color=GREEN_D, stroke_width=4).scale(0.2).move_to(point_p)
        circle_around_cross = Circle(radius=0.2, color=GREEN_D).move_to(point_p)
        b_label = MathTex(r"d\mathbf{B} \otimes", color=BLACK).next_to(circle_around_cross, DOWN)

        self.play(Write(title), Write(formula))
        self.play(Create(wire))
        self.play(GrowArrow(dl_element), Write(dl_label))
        self.play(GrowArrow(r_vector), Write(r_label), FadeIn(point_p), Write(p_label))
        self.play(Create(b_field_cross), Create(circle_around_cross), Write(b_label))
        self.wait(2)