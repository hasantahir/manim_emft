"""Shot list of the course trailer: one place for the timing and the words, used by the 3D shots
(shots.py), the titles (titles.py), the soundtrack (music.py) and the edit (edit.py).

120 beats per minute, so a beat is 0.5 s (12 frames) and every cut falls on a beat."""

FPS = 24
BEAT = 0.5

# (shot, start, end) in seconds of the trailer; `None` is a black screen
CUTS = [
    ("product", 0.0, 8.0),
    ("emission", 8.0, 17.0),
    (None, 17.0, 19.0),
    ("coupling", 19.0, 23.0),
    ("trace", 23.0, 27.0),
    ("wave", 27.0, 31.0),
    ("skin", 31.0, 35.0),
    ("slot", 35.0, 39.0),
    ("ret", 39.0, 43.0),
    ("smith", 43.0, 47.0),
    ("cable", 47.0, 51.0),
    (None, 51.0, 54.0),
    ("wifi", 54.0, 58.0),
    ("quantum", 58.0, 62.0),
    ("sky", 62.0, 69.0),
    ("recap", 69.0, 73.0),
    (None, 73.0, 74.0),
    ("hero", 74.0, 81.0),
    (None, 81.0, 86.0),
]
END = 86.0

# fast repeat of the shots, half a second each: (shot, seconds into that shot)
RECAP = [("coupling", 2.6), ("wave", 2.2), ("skin", 0.4), ("slot", 2.4), ("ret", 2.8), ("smith", 1.0), ("cable", 2.5), ("sky", 6.2)]

RECAP_AT = next((a, b) for s, a, b in CUTS if s == "recap")

# (start, end, text, position); position: "low" (lower third) or "mid" (centre of a black screen)
WORDS = [
    (2.0, 4.6, "This is a motor controller.", "low"),
    (5.0, 7.6, "It works.", "low"),
    (8.8, 11.0, "It also radiates.", "low"),
    (11.5, 14.2, "Its field at 30 MHz is 2.5 times the legal limit.", "low"),
    (14.6, 16.8, "It cannot be sold.", "low"),
    (17.0, 18.9, "Why?", "mid"),
    (19.3, 21.0, "20 A switches in one cable.", "low"),
    (21.2, 22.9, "2.2 V appears in another.", "low"),
    (23.3, 25.0, "A 15 cm copper trace.", "low"),
    (25.2, 26.9, "At 30 MHz, it is a 23 Ω impedance.", "low"),
    (27.3, 30.8, "Three billionths of a watt reaches the limit.", "low"),
    (31.3, 33.0, "In 15.5 µm of aluminium, the field falls to 37%.", "low"),
    (33.2, 34.9, "The wall is 64 times thicker.", "low"),
    (35.3, 36.8, "The wall: 650 dB of shielding.", "low"),
    (37.0, 38.9, "With a 10 cm slot: 34 dB.", "low"),
    (39.3, 41.0, "At 1 kHz, the return current spreads out.", "low"),
    (41.2, 42.9, "At 30 MHz, it follows the trace.", "low"),
    (43.3, 45.0, "38% of the radio’s power is reflected.", "low"),
    (45.2, 46.9, "Two components bring it to zero.", "low"),
    (47.3, 50.8, "40 µA on one cable is enough to fail.", "low"),
    (51.2, 53.8, "The same physics, at every scale.", "mid"),
    (54.3, 57.8, "USB 3.0 noise can cut a wireless link from 10 m to 1 m.", "low"),
    (58.3, 61.8, "The package of a quantum chip resonates at 6.5 GHz.", "low"),
    (62.4, 64.7, "One satellite: 2 dB below the radio astronomy threshold.", "low"),
    (65.6, 68.8, "4,408 satellites: 11 dB above it.", "low"),
    (74.6, 76.6, "Ten lectures.", "low"),
    (76.8, 78.6, "One product.", "low"),
    (78.8, 80.8, "Make it pass.", "low"),
]

# small label at the top left: where the course answers it
TAGS = [
    (8.8, 16.8, "Lecture 1", "Emissions and limits"),
    (19.2, 22.9, "Lecture 2", "Maxwell’s equations, integral form"),
    (23.2, 26.9, "Lecture 3", "Maxwell’s equations, point form"),
    (27.2, 30.9, "Lecture 4", "Plane waves"),
    (31.2, 34.9, "Lecture 5", "Lossy media and skin depth"),
    (35.2, 38.9, "Lecture 6", "Reflection and shielding"),
    (39.2, 42.9, "Lecture 7", "Boundary value problems"),
    (43.2, 46.9, "Lecture 8", "Smith chart and matching"),
    (47.2, 50.9, "Lectures 9 and 10", "Antennas"),
    (54.2, 57.9, "Tutorial", "USB 3.0 and Wi-Fi"),
    (58.2, 61.9, "Tutorial", "A quantum processor package"),
    (62.4, 68.9, "Tutorial", "Satellites and radio astronomy"),
]

# small print at the bottom: the conditions behind the numbers
NOTES = [
    (11.5, 16.8, "Example product, calculated: 48 dBµV/m at 3 m, limit 40 dBµV/m (CISPR 32 Class B)"),
    (21.2, 22.9, "20 A in 0.5 µs, cables 5 cm apart for 1.5 m"),
    (27.3, 30.8, "3 nW radiated at 30 MHz gives 100 µV/m at 3 m"),
    (35.3, 38.9, "Calculated at 30 MHz for 1 mm of aluminium"),
    (43.3, 46.9, "2.4 GHz, antenna 20 + j40 Ω on a 50 Ω cable"),
    (47.3, 50.8, "1 m cable, 30 MHz, common-mode current"),
    (54.3, 57.8, "Free space, noise raised by 20 dB in the 2.4 GHz band"),
    (58.3, 61.8, "30 mm package, lowest mode"),
    (62.4, 68.8, "Calculated at 150 MHz, every satellite radiating at the household emission limit. Earth image: NASA"),
]
CARD = (81.4, 86.0)  # closing card


def cut_times():
    """Every change of picture, in seconds; the quick transitions, their lens flares and the sound use it."""
    t = [a for _, a, _ in CUTS[1:]]
    a, b = RECAP_AT
    return sorted(set(t) | {a + BEAT * i for i in range(int((b - a) / BEAT))})


def length(shot):
    return next(b - a for s, a, b in CUTS if s == shot)
