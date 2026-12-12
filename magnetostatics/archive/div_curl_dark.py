from manim import *

class ElectromagneticsVectorFields(Scene):
    def construct(self):
        # ==========================================
        # SCENE 1: DIVERGENCE (Gauss's Law)
        # ==========================================
        div_title = Text("Divergence: Electric Field of a Point Charge").to_edge(UP)
        
        # Define a radiating vector field (Positive Divergence)
        def div_func(pos):
            x, y, z = pos
            # Prevent division by zero at the origin
            distance = max(np.sqrt(x**2 + y**2), 0.1)
            # Inverse square law approximation for the visual field
            return np.array([x, y, 0]) / (distance ** 2)

        # Create the vector field
        div_field = ArrowVectorField(
            div_func,
            x_range=[-7, 7, 1],
            y_range=[-4, 4, 1],
            colors=[BLUE, YELLOW, RED] # Color gradient based on vector length
        )
        
        # Create the source (Point Charge)
        charge = Dot(ORIGIN, radius=0.2, color=RED)
        charge_label = MathTex("+q").next_to(charge, DOWN)

        # Animate Divergence
        self.play(Write(div_title))
        self.play(Create(div_field), FadeIn(charge), FadeIn(charge_label))
        self.wait(3)
        
        # Clear scene for the next concept
        self.play(
            FadeOut(div_field), 
            FadeOut(charge), 
            FadeOut(charge_label), 
            FadeOut(div_title)
        )

        # ==========================================
        # SCENE 2: CURL (Ampere's Law)
        # ==========================================
        curl_title = Text("Curl: Magnetic Field around a Wire").to_edge(UP)
        
        # Define a circulating vector field (Non-zero Curl)
        def curl_func(pos):
            x, y, z = pos
            distance = max(np.sqrt(x**2 + y**2), 0.1)
            # Magnetic field drops off as 1/r
            return np.array([-y, x, 0]) / distance

        # Create the vector field
        curl_field = ArrowVectorField(
            curl_func,
            x_range=[-7, 7, 1],
            y_range=[-4, 4, 1],
            colors=[GREEN, YELLOW, RED]
        )
        
        # Create the source (Current carrying wire)
        wire = Dot(ORIGIN, radius=0.2, color=BLUE)
        wire_label = MathTex("I").next_to(wire, DOWN, buff=0.4)
        # Add a cross to indicate current going "into" the screen
        cross = Cross(stroke_color=WHITE, stroke_width=4).scale(0.1).move_to(wire) 

        # Animate Curl
        self.play(Write(curl_title))
        self.play(Create(curl_field), FadeIn(wire), FadeIn(wire_label), Create(cross))
        self.wait(3)
        
        # Wrap up
        self.play(
            FadeOut(curl_field), 
            FadeOut(wire), 
            FadeOut(wire_label), 
            FadeOut(cross), 
            FadeOut(curl_title)
        )