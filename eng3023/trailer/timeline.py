"""Shot list of the course trailer: one place for the timing and the words, used by the 3D shots
(shots.py), the titles (titles.py), the soundtrack (music.py) and the edit (edit.py).

The shots are rendered at 24 frames per second and shown at 30, so they run a quarter faster than they were made
and every rendered frame is used once. 80 beats per minute: each scene lasts one bar of 3 s."""

FPS = 30  # the film
BEAT = 0.75
BAR = 4 * BEAT

SHOT_FPS = 24  # the clock of the 3D shots
SHOTS = {"product": 8, "emission": 9, "coupling": 4, "trace": 4, "wave": 4, "skin": 4, "slot": 4, "ret": 4, "smith": 4,
         "cable": 4, "wifi": 4, "quantum": 4, "sky": 7, "hero": 7}  # rendered length in seconds; `hero` is not in this cut

# (shot, first rendered frame, length in seconds, lecture number or None, words)
SCENES = [
    ("product", 36, 4.5, None, "Electronic devices must work without interference"),
    ("emission", 28, BAR, 1, "Circuits emit unintended fields"),
    ("coupling", 6, BAR, 2, "A changing magnetic flux induces a voltage"),
    ("trace", 6, BAR, 3, "Maxwell’s equations hold at every point"),
    ("wave", 0, BAR, 4, "Electric and magnetic fields travel as a wave"),
    ("skin", 6, BAR, 5, "The field decays inside a metal"),
    ("slot", 6, BAR, 6, "A slot lets the field through a shield"),
    ("ret", 6, BAR, 7, "The return path depends on frequency"),
    ("smith", 6, BAR, 8, "Matching removes the reflected wave"),
    ("emission", 126, BAR, 9, "A changing current radiates"),
    ("cable", 0, BAR, 10, "A cable can act as an antenna"),
    ("wifi", 6, BAR, None, "Interference from USB 3.0 to Wi-Fi"),
    ("quantum", 6, BAR, None, "Resonance in a quantum chip package"),
    ("sky", 78, BAR, None, "Radio emissions from satellites"),
]
CARD = 4.5  # length of the closing card on black
CREDIT = "Earth image: NASA"  # NASA asks for it, and the scenes have no small print

STARTS = [sum(s[2] for s in SCENES[:i]) for i in range(len(SCENES) + 1)]  # the last one is the start of the card
END = STARTS[-1] + CARD


def cut_times():
    """Every change of picture, in seconds; the quick transitions, their lens flares and the sound use it."""
    return STARTS[1:]
