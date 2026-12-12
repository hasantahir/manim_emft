from pathlib import Path

from manim import *

STILLS = Path(__file__).resolve().parent / "stills"  # slide stills saved by this scene

class ElectromagneticsVectorFields(Scene):
    def construct(self):
        
        # Create a LaTeX template to enforce Helvetica (sans-serif) in MathTex
        helvetica_template = TexTemplate()
        helvetica_template.add_to_preamble(r"\usepackage[scaled]{helvet}")
        helvetica_template.add_to_preamble(r"\renewcommand\familydefault{\sfdefault}")
        helvetica_template.add_to_preamble(r"\usepackage[T1]{fontenc}")
        helvetica_template.add_to_preamble(r"\usepackage{sansmath}")
        helvetica_template.add_to_preamble(r"\sansmath")

        # 
        # Change the background to white
        self.camera.background_color = WHITE
        
        # ==========================================
        # SCENE 1: DIVERGENCE (Gauss's Law)
        # ==========================================
        div_title = Text("Divergence: Electric Field of a Point Charge", color=BLACK, font="Helvetica").to_edge(UP)
        
        def div_func(pos):
            x, y, z = pos
            # Prevent division by zero
            distance = max(np.sqrt(x**2 + y**2), 0.1)
            return np.array([x, y, 0]) / (distance ** 2)

        # Removed invalid 'colors' list argument, using a solid high-contrast color
        div_field = ArrowVectorField(
            div_func,
            x_range=[-7, 7, 1],
            y_range=[-4, 4, 1],
            color=ORANGE 
        )
        
        charge = Dot(ORIGIN, radius=0.2, color=RED)
        charge_label = MathTex("+q", color=BLACK).next_to(charge, DOWN)

        # Animate Divergence
        self.play(Write(div_title))
        self.play(Create(div_field), FadeIn(charge), FadeIn(charge_label))
        self.wait(2)
        
        # ------------------------------------------
        # SAVE SCENE 1 FRAME FOR SLIDES
        # ------------------------------------------
        self.camera.get_image().save(STILLS / "Slide_1_Electric_Divergence.png")
        
        self.play(
            FadeOut(div_field), 
            FadeOut(charge), 
            FadeOut(charge_label), 
            FadeOut(div_title)
        )

        # ==========================================
        # SCENE 2: CURL (Ampere's Law) & ZERO DIVERGENCE
        # ==========================================
        curl_title = Text("Curl & Divergence: Magnetic Field", color=BLACK, font="Helvetica").to_edge(UP)
        
        def curl_func(pos):
            x, y, z = pos
            distance = max(np.sqrt(x**2 + y**2), 0.1)
            return np.array([-y, x, 0]) / distance

        curl_field = ArrowVectorField(
            curl_func,
            x_range=[-7, 7, 1],
            y_range=[-4, 4, 1],
            color=BLUE_D
        )
        
        wire = Dot(ORIGIN, radius=0.2, color=BLUE)
        wire_label = MathTex("I", color=BLACK).next_to(wire, DOWN, buff=0.4)
        cross = Cross(stroke_color=BLACK, stroke_width=4).scale(0.1).move_to(wire) 

        self.play(Write(curl_title))
        self.play(Create(curl_field), FadeIn(wire), FadeIn(wire_label), Create(cross))
        self.wait(1)

        # --- INTUITIVE EXPLANATION: ZERO DIVERGENCE ---
        # Used DashedVMobject to safely draw a dashed boundary
        gauss_circle = DashedVMobject(Circle(radius=1.5, color=PURPLE)).shift(RIGHT * 0 + UP * 0)
        gauss_label = Text("What flows IN...\n...exactly flows OUT", color=PURPLE, font_size=20, font="Helvetica").next_to(gauss_circle, UP)
        
        div_zero_eq = MathTex(r"\nabla \cdot \mathbf{B} = 0", color=BLACK).to_corner(DL)
        div_zero_text = Text("Zero Divergence\n(No magnetic monopoles)", color=BLUE_D, font_size=20, font="Helvetica").next_to(div_zero_eq, UP, aligned_edge=LEFT)
        div_group = VGroup(div_zero_eq, div_zero_text)

        self.play(Create(gauss_circle), Write(gauss_label))
        self.play(Write(div_group))
        self.wait(1.5)

        # --- EXPLANATION: CURL ---
        curl_current_eq = MathTex(r"\nabla \times \mathbf{B} = \mu_0 \mathbf{J}", color=BLACK).to_corner(DR)
        curl_current_text = Text("Non-Zero Curl\n(Wire is the source of circulation)", color=RED_D, font_size=20, font="Helvetica").next_to(curl_current_eq, UP, aligned_edge=RIGHT)
        curl_group = VGroup(curl_current_eq, curl_current_text)

        self.play(Write(curl_group))
        self.wait(3)

        # ------------------------------------------
        # SAVE SCENE 2 FRAME FOR SLIDES
        # ------------------------------------------
        self.camera.get_image().save(STILLS / "Slide_2_Magnetic_Curl_Div.png")
        
        # Wrap up
        self.play(
            *[FadeOut(m) for m in self.mobjects]
        )