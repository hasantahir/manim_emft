"""Timeline (s) for video 25, PropagationSpiral (Blender layer + overlay)."""
FPS = 30
T = [(1.2, 4.2, 0.0, 2.0), (6.2, 9.2, 2.0, 4.0), (11.2, 14.2, 4.0, 6.0), (15.0, 16.2, 6.0, 7.2),
     (16.2, 20.7, 7.2, 10.0), (22.7, 27.2, 10.0, 13.0)]
ALPHA = [(15.0, 16.2, 0.0, 0.17)]
HELIX_IN = (0.0, 1.2)
SHADOW_IN = (10.0, 11.2)
ENV_IN = (15.0, 16.2)
CAPS = (0.0, 4.2, 9.2, 14.2, 20.7)
FADE_OUT = (29.2, 30.4)
END = 30.4
BETA, Z0, Z1, R = 2 * 3.141592653589793 / 2.5, -6.0, 5.5, 1.4


def pw(t, segs):
    v = segs[0][2]
    for t0, t1, v0, v1 in segs:
        if t < t0:
            return v
        if t <= t1:
            return v0 + (v1 - v0) * (t - t0) / (t1 - t0)
        v = v1
    return v
