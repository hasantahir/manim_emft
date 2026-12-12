"""Timeline (s) for video 13, DisplacementCurrent (Blender layer + overlay)."""
FPS = 30
WIRE_IN = (0.0, 1.5)
Q = [(0.0, 14.7, 0.15, 1.0)]  # plate charge (E between the plates), grows while charging
PH_SPEED = 0.9  # current-mark phase per second (marks 1.2 apart)
RING_IN = (6.5, 7.7)  # Ampere ring C, H on it, flat surface S1
R1_IN = (7.7, 8.9)
BAG_SWAP = (11.0, 12.2)  # S1 out, S2 (through the gap) in
R2_IN = (12.2, 13.4)
HGAP_IN = (15.5, 16.7)
LAW_IN = (20.5, 21.7)
CAPS = (1.5, 5.7, 10.2, 14.7, 19.7)
FADE_OUT = (27.7, 28.9)
END = 28.9
GX, GAP, PR = 1.0, 0.35, 1.5  # gap centre, half gap, plate radius
RX, RR = -2.4, 0.9  # ring position and radius


def pw(t, segs):
    v = segs[0][2]
    for t0, t1, v0, v1 in segs:
        if t < t0:
            return v
        if t <= t1:
            return v0 + (v1 - v0) * (t - t0) / (t1 - t0)
        v = v1
    return v
