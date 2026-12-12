"""Shared timeline (seconds) for video 55, RadiationPattern: the Blender 3D layer and the Manim overlay
both key their events to these times, so the two layers line up frame for frame when composited."""

FPS = 30

# geometry (Manim units; Blender uses the same numbers, z up)
A = 2.5  # pattern radius at theta = 90 deg

# camera: polar angle phi from +z and azimuth theta, as in Manim's set_camera_orientation
PHI0, PHI1 = 68.0, 80.0
THETA = -55.0
DIST = 20.0
FOCAL = 60.0  # 36 mm sensor: frame width at the origin = 36 * DIST / FOCAL = 12 Manim units
SHIFT_X = 0.2  # lens shift: the pattern sits left of centre, leaving room for the dB plot

# events
E_CUT = (0.0, 2.5)  # E-plane cut grows
H_CUT = (5.3, 7.3)  # H-plane cut grows
SWEEP = (10.1, 14.1)  # E-plane cut swept round the axis, filling the doughnut
CAM_MOVE = (14.1, 17.6)  # camera tilts from PHI0 to PHI1
FADE_OUT = (28.3, 29.5)  # everything fades to white
END = 29.5
