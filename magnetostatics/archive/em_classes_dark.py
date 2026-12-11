from manim import *
import numpy as np

# ==========================================
# 1. DIVERGENCE SCENE
# ==========================================
class DivergenceScene(Scene):
    def construct(self):
        title = Text("Divergence").to_edge(UP)
        formula = MathTex(r"\nabla \cdot \mathbf{E} = \frac{\rho}{\epsilon_0}").next_to(title, DOWN)
        
        # Radial outward field
        def div_func(pos):
            x, y, z = pos
            dist = max(np.sqrt(x**2 + y**2), 0.1)
            return np.array([x, y, 0]) / (dist**2)

        vector_field = ArrowVectorField(
            div_func, x_range=[-7, 7, 1], y_range=[-3, 3, 1], colors=[BLUE, YELLOW, RED]
        )
        
        charge = Dot(ORIGIN, radius=0.2, color=RED)
        label = MathTex("+q").next_to(charge, DOWN)

        self.play(Write(title), Write(formula))
        self.play(Create(vector_field))
        self.play(FadeIn(charge), FadeIn(label))
        self.wait(2)


# ==========================================
# 2. COULOMB'S LAW SCENE
# ==========================================
class CoulombScene(Scene):
    def construct(self):
        title = Text("Coulomb's Law").to_edge(UP)
        formula = MathTex(r"\mathbf{F} = k \frac{q_1 q_2}{r^2} \hat{\mathbf{r}}").next_to(title, DOWN)
        
        # Create two interacting positive charges
        q1 = Dot(LEFT * 2.5, radius=0.3, color=RED)
        q2 = Dot(RIGHT * 2.5, radius=0.3, color=RED)
        
        q1_label = MathTex("+q_1").next_to(q1, UP)
        q2_label = MathTex("+q_2").next_to(q2, UP)

        # Distance indicator
        distance_line = DashedLine(q1.get_center(), q2.get_center(), color=GRAY)
        r_label = MathTex("r").next_to(distance_line, UP)

        # Repulsive force vectors
        force1 = Arrow(start=q1.get_center(), end=q1.get_center() + LEFT * 2, color=YELLOW, buff=0.4)
        force2 = Arrow(start=q2.get_center(), end=q2.get_center() + RIGHT * 2, color=YELLOW, buff=0.4)
        
        f1_label = MathTex(r"\mathbf{F}_{12}").next_to(force1, UP)
        f2_label = MathTex(r"\mathbf{F}_{21}").next_to(force2, UP)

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
        title = Text("Curl").to_edge(UP)
        formula = MathTex(r"\nabla \times \mathbf{B} = \mu_0 \mathbf{J}").next_to(title, DOWN)
        
        # Circulating field
        def curl_func(pos):
            x, y, z = pos
            dist = max(np.sqrt(x**2 + y**2), 0.1)
            return np.array([-y, x, 0]) / dist

        vector_field = ArrowVectorField(
            curl_func, x_range=[-7, 7, 1], y_range=[-3, 3, 1], colors=[GREEN, YELLOW, RED]
        )
        
        wire = Dot(ORIGIN, radius=0.2, color=BLUE)
        wire_cross = Cross(stroke_color=WHITE, stroke_width=4).scale(0.1).move_to(wire)
        label = MathTex(r"\mathbf{J} \otimes").next_to(wire, DOWN, buff=0.4)

        self.play(Write(title), Write(formula))
        self.play(Create(vector_field))
        self.play(FadeIn(wire), Create(wire_cross), FadeIn(label))
        self.wait(2)


# ==========================================
# 4. BIOT-SAVART LAW SCENE
# ==========================================
class BiotSavartScene(Scene):
    def construct(self):
        title = Text("Biot-Savart Law").to_edge(UP)
        formula = MathTex(r"d\mathbf{B} = \frac{\mu_0 I}{4\pi} \frac{d\mathbf{l} \times \hat{\mathbf{r}}}{r^2}").next_to(title, DOWN)
        
        # The wire and current element
        wire = Line(DOWN * 3, UP * 3, color=BLUE, stroke_width=6)
        dl_element = Arrow(start=ORIGIN, end=UP, color=YELLOW, buff=0)
        dl_label = MathTex(r"I d\mathbf{l}").next_to(dl_element, LEFT)

        # The observation point
        point_p = Dot(RIGHT * 3 + UP * 1, color=WHITE)
        p_label = MathTex("P").next_to(point_p, RIGHT)

        # The position vector r
        r_vector = Arrow(start=ORIGIN, end=point_p.get_center(), color=GRAY, buff=0)
        r_label = MathTex(r"\mathbf{r}").move_to(r_vector.get_center() + UP * 0.3)

        # The resulting magnetic field (into the screen at P)
        b_field_cross = Cross(stroke_color=GREEN, stroke_width=4).scale(0.2).move_to(point_p)
        circle_around_cross = Circle(radius=0.2, color=GREEN).move_to(point_p)
        b_label = MathTex(r"d\mathbf{B} \otimes").next_to(circle_around_cross, DOWN)

        self.play(Write(title), Write(formula))
        self.play(Create(wire))
        self.play(GrowArrow(dl_element), Write(dl_label))
        self.play(GrowArrow(r_vector), Write(r_label), FadeIn(point_p), Write(p_label))
        
        # Highlight that cross product creates a vector into the page
        self.play(Create(b_field_cross), Create(circle_around_cross), Write(b_label))
        self.wait(2)