# manim -pqh main.py (Class Name) -- Renders class in high quality and immediately plays video
# manim -pql main.py (Class Name) -- Renders class in low quality and immediately plays video

from manim import *
from math import sqrt

class AmpLaw(ThreeDScene):
   def construct(self):
         self.set_camera_orientation(phi=90*DEGREES, theta=-90*DEGREES, distance=10)

         #Mobjects/Groups
         infiniteWire1 = Cylinder(height=8, radius=1, fill_opacity=0.5, color=BLUE, direction=[0,1,0], show_ends=False)  # create a cylinder    
         infiniteWire2 = Cylinder(height=8, radius=1, fill_opacity=0.5, color=BLUE, direction=[0,1,0], show_ends=False)  # create a cylinder     
         infiniteWire3 = Cylinder(height=8, radius=1, fill_opacity=0.5, color=BLUE, direction=[0,1,0], show_ends=False)  # create a cylinder      
         wire = Cylinder(height=8, radius=1, fill_opacity=0.5, color=BLUE, direction=[0,1,0], show_ends=False)  # create a cylinder
         wireCap1 = Cylinder(height=0.01, radius=1, fill_opacity=0.25, color=BLUE, direction=[0,1,0])
         wireCap2 = Cylinder(height=0.01, radius=1, fill_opacity=0.25, color=BLUE, direction=[0,1,0])
         loop = Cylinder(height=0.05, radius=2, fill_opacity=0, color=WHITE)  # create a circle
         pointP = Dot3D(color=WHITE)
         current = Arrow3D(start=[0,-4,0], end=[0,-6,0], thickness=0.05, base_radius=0.1, height=0.5, color=WHITE)
         radiusArrow = Arrow3D(start=[0,0,0], end=[sqrt(2),0,sqrt(2)], thickness=0.05, base_radius=0.1, height=0.5, color=WHITE)
         texRadius = Tex("r", font_size=70)
         texCurrent = Tex("I", font_size=70)
         wireGroup = Group(wire, wireCap1, wireCap2, loop, pointP, current, texCurrent, radiusArrow, texRadius)
         radiusArrow2 = Arrow3D(start=[0,-8,0], end=[sqrt(0.125),-8,sqrt(0.125)], thickness=0.025, base_radius=0.05, height=0.25, color=WHITE)
         totalArrow = Arrow3D(start=[0,-8,0], end=[1,-8,0], thickness=0.025, base_radius=0.05, height=0.25, color=WHITE)
         texRadiusArrow2 = Tex("r", font_size=40)
         texTotalArrow = Tex("a", font_size=40)

         #creating infinite wire
         self.next_section(skip_animations=False)
         
         #infinite wire to part of wire
         self.next_section(skip_animations=False)


         #showing magnetic field
         self.next_section(skip_animations=False)


         #creating pointP
         self.next_section(skip_animations=False)
         

         #creating and centering circle
         self.next_section(skip_animations=False)
      
         #creating radius
         self.next_section(skip_animations=False)
         

         #revolving around wire
         self.next_section(skip_animations=False)
         
         #moving wire to left
         self.next_section(skip_animations=False)
         self.move_camera(phi=80*DEGREES, theta=-75*DEGREES, distance=10, run_time=3)
         self.play(FadeIn(texCurrent, texRadius))
         self.play(wireGroup.animate.shift(LEFT*3), run_time=2)

         #displaying Ampere's Law
         self.next_section(skip_animations=False)
         texTitle = MathTex(r"Ampere's Law", font_size=40)
         tex1 = MathTex(r"\oint_{}^{}\overrightarrow{B}\space\bullet\space d\overrightarrow{s}\space=\space\mu_oI_{total}", font_size=40)
         tex2 = MathTex(r"\oint_{}^{}\overrightarrow{B}\space\bullet\space d\overrightarrow{s}\space=\space\mu_oI", font_size=40)
         tex3 = MathTex(r"\overrightarrow{B}\oint_{}^{}d\overrightarrow{s}\space=\space\mu_oI", font_size=40)
         tex4 = MathTex(r"\overrightarrow{B}(2\pi r)\space=\space\mu_oI", font_size=40)
         tex5 = MathTex(r"\overrightarrow{B}\space=\space\frac{\mu_oI}{2\pi r}", font_size=70)

         texTitle.rotate(axis=X_AXIS, angle=90*DEGREES).rotate(axis=Z_AXIS, angle=15*DEGREES)
         tex1.rotate(axis=X_AXIS, angle=90*DEGREES).rotate(axis=Z_AXIS, angle=15*DEGREES)
         tex2.rotate(axis=X_AXIS, angle=90*DEGREES).rotate(axis=Z_AXIS, angle=15*DEGREES)
         tex3.rotate(axis=X_AXIS, angle=90*DEGREES).rotate(axis=Z_AXIS, angle=15*DEGREES)
         tex4.rotate(axis=X_AXIS, angle=90*DEGREES).rotate(axis=Z_AXIS, angle=15*DEGREES)
         tex5.rotate(axis=X_AXIS, angle=90*DEGREES).rotate(axis=Z_AXIS, angle=15*DEGREES)

         texTitle.shift(RIGHT*3+OUT*2)
         tex1.shift(RIGHT*3+OUT*2)
         tex2.shift(RIGHT*3+OUT*1)
         tex3.shift(RIGHT*3+OUT*0)
         tex4.shift(RIGHT*3+OUT*-1)
         tex5.shift(RIGHT*3+OUT*0.5)

         #displaying Ampere's Law
         self.next_section(skip_animations=False)
         texTitle2 = MathTex(r"Ampere's Law", font_size=40)
         tex6 = MathTex(r"\oint_{}^{}\overrightarrow{B}\space\bullet\space d\overrightarrow{s}\space=\space\mu_oI_{total}", font_size=40)
         tex7 = MathTex(r"\oint_{}^{}\overrightarrow{B}\space\bullet\space d\overrightarrow{s}\space=\space\mu_o\frac{Ir^2}{a^2}", font_size=40)
         tex8 = MathTex(r"\overrightarrow{B}\oint_{}^{}d\overrightarrow{s}\space=\space\frac{\mu_oIr^2}{a^2}", font_size=40)
         tex9 = MathTex(r"\overrightarrow{B}(2\pi r)\space=\space\frac{\mu_oIr^2}{a^2}", font_size=40)
         tex10 = MathTex(r"\overrightarrow{B}\space=\space\frac{\mu_oIr}{2\pi a^2}", font_size=70)
         tex11 = MathTex(r"I_{total}\neq I", font_size=40)
         tex12 = MathTex(r"I_{total}=J\space\bullet\space area", font_size=40)
         tex13 = MathTex(r"I_{total}=\frac{I}{\pi a^2}\space\bullet\space \pi r^2", font_size=40)
         tex14 = MathTex(r"I_{total}=\frac{Ir^2}{a^2}", font_size=40)

         texTitle2.rotate(axis=X_AXIS, angle=90*DEGREES)
         tex6.rotate(axis=X_AXIS, angle=90*DEGREES)
         tex7.rotate(axis=X_AXIS, angle=90*DEGREES)
         tex8.rotate(axis=X_AXIS, angle=90*DEGREES)
         tex9.rotate(axis=X_AXIS, angle=90*DEGREES)
         tex10.rotate(axis=X_AXIS, angle=90*DEGREES)
         tex11.rotate(axis=X_AXIS, angle=90*DEGREES)
         tex12.rotate(axis=X_AXIS, angle=90*DEGREES)
         tex13.rotate(axis=X_AXIS, angle=90*DEGREES)
         tex14.rotate(axis=X_AXIS, angle=90*DEGREES)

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

         

         #showing the two final solutions and placing them
         self.next_section(skip_animations=False)
         tex5.rotate(axis=X_AXIS, angle=-90*DEGREES).rotate(axis=Z_AXIS, angle=2*DEGREES)
         tex5.shift(LEFT*0.5+UP*2.5)
         self.play(FadeOut(tex14, tex10, texRadiusArrow2, texTotalArrow, totalArrow, radiusArrow2, wireCap1, wireCap2, wire, loop, pointP))
         self.move_camera(phi=0*DEGREES, theta=-90*DEGREES, distance=5, run_time=0.5)
         tex10.shift(LEFT*5+UP*2.5).rotate(axis=X_AXIS, angle=-90*DEGREES)
         with self.voiceover(text="Now we have our two solutions for magnetic field, we can create a graph to visual how magnetic field varies with distance or r"):
            self.play(FadeIn(tex5, tex10))

         #showing graph of the two solutions
         self.next_section(skip_animations=False)
         axes = Axes(x_range = [0, 6, 1], y_range = [0, 3, 1], 
                           x_length=6, y_length=3,
                           axis_config={"include_tip": False} 
                           )
         axis_labels = axes.get_axis_labels(x_label="r", y_label="B(r)")
         axis_r = MathTex(r"a", font_size=40)
         axis_r.shift(DOWN*2+LEFT*2)
         axis_max = MathTex(r"\frac{\mu_oI}{2\pi a}", font_size=40)
         axis_max.shift(LEFT*3.5)
         graph_vary1 = MathTex(r"r", font_size=40)
         graph_vary1.shift(LEFT*2.5+UP*0.5)
         graph_vary2 = MathTex(r"\frac{1}{r}", font_size=40)
         graph_vary2.shift(UP*0.5)
         graph = axes.plot(lambda x : 2*x if x<1 else 2/x, x_range = [0,6], color = WHITE)
         graphGroup = VGroup(axis_labels, axis_r, graph_vary1, graph_vary2, graph, axes)
         graphGroup.shift(DOWN*1)

class BiotSavartLaw(ThreeDScene, VoiceoverScene):
   def construct(self):
      self.set_camera_orientation(phi=90*DEGREES, theta=-90*DEGREES, distance=10)