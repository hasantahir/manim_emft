"""Timelines (s) for the Blender wave videos 20 (LeapfrogWave), 23 (IntrinsicImpedance), 24 (PoyntingVector).
Pure Python: imported by both the Blender scripts and the Manim overlays."""

FPS = 30
L = 6.0  # half-length of the z axis drawn


def pw(t, segs):
    """Piecewise-linear value: segs = [(t0, t1, v0, v1), ...]; holds between and after segments."""
    v = segs[0][2]
    for t0, t1, v0, v1 in segs:
        if t < t0:
            return v
        if t <= t1:
            return v0 + (v1 - v0) * (t - t0) / (t1 - t0)
        v = v1
    return v


# 20 LeapfrogWave: FDTD time step index for the burst (phase 1) and the driven wave (phase 2)
LF_N, LF_DZ = 300, 0.04
LF_STEPS1 = int(4.6 / LF_DZ)
LF_STEPS2 = int(15.0 / LF_DZ)
LF_SWITCH = 11.7
LF_SEG1 = [(1.7, 3.7, 0, 12), (5.7, 11.7, 12, LF_STEPS1)]
LF_SEG2 = [(13.7, 19.7, 0, int(9 / LF_DZ)), (21.7, 26.7, int(9 / LF_DZ), LF_STEPS2)]
LF_CAPS = (0.0, 3.7, 11.7, 19.7)
LF_FADE = (29.7, 30.9)
LF_END = 30.9

# 23 IntrinsicImpedance: wave phase time tw and relative permittivity
II_T = [(1.2, 5.2, 0.0, 3.0), (6.0, 7.2, 3.0, 4.2), (7.2, 10.2, 4.2, 6.0), (12.2, 17.2, 6.0, 9.0),
        (17.2, 21.2, 9.0, 12.0), (23.2, 27.2, 12.0, 15.0)]
II_ER = [(12.2, 17.2, 1.0, 4.0)]
II_CAPS = (0.0, 5.2, 10.2, 21.2)
II_FADE = (29.2, 30.4)
II_END = 30.4

# 24 PoyntingVector
PV_T = [(1.2, 6.7, 0.0, 3.0), (8.7, 12.7, 3.0, 6.0), (14.7, 20.7, 6.0, 9.0), (20.7, 24.7, 9.0, 12.0)]
PV_CAPS = (0.0, 6.7, 12.7)
PV_T0 = 3.0  # wave time at which the S(t) trace starts
PV_FADE = (26.7, 27.9)
PV_END = 27.9
