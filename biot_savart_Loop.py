from manim import *
import numpy as np

class BiotSavartLoop(ThreeDScene):
    def construct(self):
        # Change the background color to white
        self.camera.background_color = WHITE

        # 1. Setup the 3D axes and camera perspective
        # Make the axes black so they are visible on the white background
        axes = ThreeDAxes(
            x_axis_config={"color": BLACK},
            y_axis_config={"color": BLACK},
            z_axis_config={"color": BLACK}
        )
        
        # Add zoom parameter (< 1) to zoom out and ensure all text is visible
        self.set_camera_orientation(phi=70 * DEGREES, theta=45 * DEGREES, zoom=0.65)
        self.add(axes)

        # 2. Define the parameters
        R = 2.0  # Radius of the loop
        Z = 3.0  # Height of the observation point P on the z-axis
        p_pos = np.array([0, 0, Z])  # Coordinates of point P
        
        # 3. Create the current loop (switched to ORANGE for better contrast on white)
        loop = Circle(radius=R, color=ORANGE).set_stroke(width=6)
        # Manim circles are drawn in the XY plane by default
        self.add(loop)

        # Label for the current loop
        current_label = Text("I", color=ORANGE).scale(0.8)
        current_label.next_to(loop, RIGHT, buff=0.1)
        self.add_fixed_orientation_mobjects(current_label)

        # 4. Mark the observation point P (changed to BLACK for visibility)
        dot_p = Dot3D(point=p_pos, color=BLACK, radius=0.08)
        label_p = Text("P", color=BLACK).scale(0.8).next_to(dot_p, RIGHT)
        self.add_fixed_orientation_mobjects(label_p)
        self.add(dot_p)

        # 5. Setup the ValueTracker to animate around the loop (angle theta)
        theta = ValueTracker(0)

        # 6. Create the dynamic elements (updaters)
        # The differential length element dl on the loop
        dl_dot = always_redraw(
            lambda: Dot3D(
                point=np.array([R * np.cos(theta.get_value()), R * np.sin(theta.get_value()), 0]),
                color=RED,
                radius=0.1
            )
        )

        # Vector r from dl to P
        r_arrow = always_redraw(
            lambda: Arrow3D(
                start=np.array([R * np.cos(theta.get_value()), R * np.sin(theta.get_value()), 0]),
                end=p_pos,
                color=BLUE,
                thickness=0.02
            )
        )

        # Vector dB (Cross product of dl and r)
        def get_db_vector():
            t = theta.get_value()
            # Scaling down the vector lengths for visual neatness
            scale_factor = 0.4 
            db_dir = np.array([Z * np.cos(t), Z * np.sin(t), R]) * scale_factor
            return db_dir

        db_arrow = always_redraw(
            lambda: Arrow3D(
                start=p_pos,
                end=p_pos + get_db_vector(),
                color=GREEN,
                thickness=0.02
            )
        )

        # 7. Trace the path of the dB vector to show the cone
        db_path = TracedPath(db_arrow.get_end, stroke_color=GREEN, stroke_width=3)
        self.add(db_path)

        # Add fixed orientation labels for the vectors.
        # Keep each label as a persistent mobject and only update its position.
        dl_label = Text("dl", color=RED).scale(0.5)
        dl_label.add_updater(lambda m: m.move_to(dl_dot.get_center() + np.array([0, 0, -0.5])))

        r_label = Text("r", color=BLUE).scale(0.5)
        r_label.add_updater(lambda m: m.move_to(r_arrow.get_center() + np.array([0.2, 0.2, 0])))

        db_label = Text("dB", color=GREEN).scale(0.5)
        db_label.add_updater(lambda m: m.move_to(db_arrow.get_end() + np.array([0, 0.2, 0.2])))
        
        self.add_fixed_orientation_mobjects(dl_label, r_label, db_label)

        # 8. Start the initial scene and animation
        self.play(FadeIn(loop), FadeIn(current_label))
        self.play(FadeIn(dot_p), FadeIn(label_p))
        self.wait(0.5)
        
        self.play(FadeIn(dl_dot), FadeIn(dl_label))
        self.play(FadeIn(r_arrow), FadeIn(r_label))
        self.play(FadeIn(db_arrow), FadeIn(db_label))
        
        # Begin camera rotation to give a better 3D feel
        self.move_camera(phi=60 * DEGREES, theta=120 * DEGREES, run_time=6, rate_func=linear)
        
        # Animate the current element moving entirely around the loop
        self.play(theta.animate.set_value(2 * np.pi), run_time=6, rate_func=linear)
        self.wait(1)

        # 9. Show the resultant net Magnetic Field (B_net)
        # The horizontal components cancel, leaving only the Z component
        net_b_length = 0.4 * R * 2 * np.pi # Scaled integral of the Z component
        b_net_arrow = Arrow3D(
            start=p_pos,
            end=p_pos + np.array([0, 0, net_b_length / 3]), # arbitrary visual scaling
            color=TEAL,
            thickness=0.04
        )
        b_net_label = Text("B_net", color=TEAL).scale(0.7).next_to(b_net_arrow, UP)
        self.add_fixed_orientation_mobjects(b_net_label)

        self.play(
            FadeOut(dl_dot), FadeOut(dl_label),
            FadeOut(r_arrow), FadeOut(r_label),
            FadeOut(db_arrow), FadeOut(db_label),
            FadeOut(db_path)
        )
        self.play(FadeIn(b_net_arrow), FadeIn(b_net_label))
        
        # Final slow pan
        self.move_camera(phi=75 * DEGREES, theta=180 * DEGREES, run_time=3)
        self.wait(2)