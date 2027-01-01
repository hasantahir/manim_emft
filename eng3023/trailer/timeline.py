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

# (shot, first rendered frame, length in seconds, lecture number or None, question in two lines)
# The correct answer to every question is "no" (Betteridge's law of headlines), and the lecture explains why. The terms are
# those that students of electronic and electrical engineering know from their first two years.
# Questions 1, 6, 7 and 9 are also on the covers of these lectures.
SCENES = [
    ("product", 36, 4.5, None, "Do circuits interact|only through wires?"),
    ("emission", 28, BAR, 1, "Does a 10 MHz clock|radiate only at 10 MHz?"),
    ("coupling", 6, BAR, 2, "Is the mutual inductance|of two separate cables zero?"),
    ("trace", 6, BAR, 3, "Does Kirchhoff’s voltage law|always hold?"),
    ("wave", 0, BAR, 4, "Can a radio wave exist|without a magnetic field?"),
    ("skin", 6, BAR, 5, "Does a high-frequency current|fill the whole conductor?"),
    ("slot", 6, BAR, 6, "Is a metal enclosure|a complete shield?"),
    ("ret", 6, BAR, 7, "Does the return current|always take the shortest path?"),
    ("smith", 6, BAR, 8, "Does every load receive|maximum power from its source?"),
    ("emission", 126, BAR, 9, "Does every current|radiate?"),
    ("cable", 0, BAR, 10, "Do only antennas|radiate?"),
    ("wifi", 6, BAR, None, "Is the 2.4 GHz band|free of USB 3.0 noise?"),
    ("quantum", 6, BAR, None, "Is a quantum chip package|free of resonances?"),
    ("sky", 78, BAR, None, "Do satellites radiate|only in their allocated bands?"),
]
CARD = 4.5  # length of the closing card on black
CREDIT = "Earth image: NASA"  # NASA asks for it, and the scenes have no small print

STARTS = [sum(s[2] for s in SCENES[:i]) for i in range(len(SCENES) + 1)]  # the last one is the start of the card
END = STARTS[-1] + CARD


def cut_times():
    """Every change of picture, in seconds; the quick transitions, their lens flares and the sound use it."""
    return STARTS[1:]
