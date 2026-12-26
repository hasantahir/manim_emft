"""Soundtrack of the trailer: an original trance track with a Highland bagpipe as its lead voice.
Everything is synthesised with numpy, so there is no recording and no licence.

    python music.py out.wav            120 beats per minute, 4/4: two bars for each lecture shot
    python music.py out.wav --stems    also writes pipes.wav, drums.wav, bass.wav, synth.wav and fx.wav next to it

120 beats per minute is slow for trance, but every cut of the film falls on a beat; the sixteenth notes of the
bass, the arpeggio and the hats give the drive. The key is B minor as a piper would write it (it sounds as C minor):
B minor, G, E minor and F sharp minor use only the nine notes of the chanter, g a b c d e f G A. The chanter is
tuned in equal temperament here, unlike a real one, so that it agrees with the synthesisers."""

import os
import sys
import wave

import numpy as np
from scipy.signal import butter, fftconvolve, lfilter, sosfilt

import timeline as T

SR = 48000
N = int(T.END * SR)
BEAT = T.BEAT
STEP = BEAT / 4  # a sixteenth note
A = 466.16  # low A of the chanter
S = {"g": -2, "a": 0, "b": 2, "c": 4, "d": 5, "e": 7, "f": 9, "G": 10, "A": 12}  # semitones above low A
CHORD = {"Bm": (2, 5, 9), "G": (-2, 2, 5), "Em": (-5, -2, 2), "F#m": (-3, 0, 4), "A": (0, 4, 7)}
ROOT = {"Bm": 2, "G": -2, "Em": -5, "F#m": -3, "A": 0}
rng = np.random.default_rng(7)
NAMES = ("pipes", "drums", "bass", "synth", "fx")
BUS = {k: [np.zeros((N + 8 * SR, 2)) for _ in range(3)] for k in NAMES}  # dry, to reverb, to echo
KICKS = []  # times of the bass drum: the other instruments give way to it


def hz(semitones):
    return A * 2.0 ** (semitones / 12)


def add(bus, t, x, gain=1.0, pan=0.0, send=0.0, echo=0.0):
    if x.ndim == 1:
        x = np.stack([x * np.sqrt(0.5 * (1 - pan)), x * np.sqrt(0.5 * (1 + pan))], 1) * 1.2
    i = int(round(t * SR))
    if i < 0:
        x, i = x[-i:], 0
    n = min(len(x), N + 8 * SR - i)
    for line, g in zip(BUS[bus], (1.0, send, echo)):
        if g:
            line[i:i + n] += gain * g * x[:n]


def tt(d):
    return np.arange(int(d * SR)) / SR


def flt(x, kind, f, order=2):
    return sosfilt(butter(order, np.asarray(f) / (SR / 2), kind, output="sos"), x, axis=0)


def fade(n, a, b):
    """Envelope of n samples with a rise of a and a fall of b seconds."""
    i = np.arange(n) / SR
    return np.clip(np.minimum(i / a, (n / SR - i) / b), 0, 1)


# ---------------------------------------------------------------------------------------- bagpipe
GRACE = 0.034  # length of a gracenote in seconds


def tune(t0, text, beat=BEAT):
    """'f1.5 e.5 d1 b1' to [(time, note, length in beats)]; a dash is a rest."""
    out, t = [], t0
    for w in text.replace("|", " ").split():
        out.append((t, w[0], float(w[1:])))
        t += float(w[1:]) * beat
    return out


def fingering(notes):
    """Melody notes as [(time, note)], each lasting until the next. Few gracenotes: on long notes, and between equal ones."""
    out, before = [], None
    for t, n, d in notes:
        if n == before or d >= 1.5:
            g = "G" if n in "gabcdef" else "f" if n == "G" else "G"
            out.append((t, g))
            t += GRACE
        out.append((t, n))
        before = n
    return out


def tone(f):
    """Level of a partial at frequency f: conical bore with a double reed, strongest from 1 to 3.5 kHz."""
    x = np.minimum(1, (f / 1000) ** 0.8) / (1 + (f / 3300) ** 2.6)
    return x * (1 + 0.5 * np.exp(-((f - 1500) / 450) ** 2) + 0.35 * np.exp(-((f - 3000) / 600) ** 2))


def wander(n, rate, seed):
    """Slow random movement with a standard deviation of 1."""
    r = np.random.default_rng(seed)
    p = r.normal(size=int(n / SR * rate) + 4)
    x = np.interp(np.arange(n) / SR * rate, np.arange(len(p)), p)
    return x / x.std()


def chanter(phrase, end, seed, cents=0.0, late=0.0, partials=15):
    """phrase: [(time, note)]; sounds from its first note until `end`. Returns the start time and the sound."""
    r = np.random.default_rng(seed)
    t0 = phrase[0][0]
    n = int((end - t0) * SR)
    f = np.empty(n)
    edges = [0] + [max(1, int((t - t0 + late + r.normal() * 0.004) * SR)) for t, _ in phrase[1:]] + [n]
    edges = np.maximum.accumulate(np.clip(edges, 0, n))
    for (_, q), i, j in zip(phrase, edges[:-1], edges[1:]):
        f[i:j] = hz(S[q])
    w = np.hanning(int(0.005 * SR))
    f = np.convolve(np.pad(f, len(w), "edge"), w / w.sum(), "same")[len(w):-len(w)]
    f *= 2 ** ((cents + 2.5 * wander(n, 5, seed + 1)) / 1200)
    ph = 2 * np.pi * np.cumsum(f) / SR
    slow = np.arange(0, n, 48)
    x = np.zeros(n)
    for k in range(1, partials + 1):
        x += np.interp(np.arange(n), slow, tone(k * f[slow])) * np.sin(k * ph + 0.35 * k * k)
    x *= 1 + 0.03 * wander(n, 9, seed + 2)
    x += 0.05 * flt(r.normal(size=n), "band", (1500, 7000))  # air
    edge = np.minimum(1, np.minimum(np.arange(n) / (0.012 * SR), (n - np.arange(n)) / (0.02 * SR)))
    return t0, 0.22 * x * edge


def pipes(text, end, players=1, gain=1.0, send=0.35, echo=0.3, double=0.0):
    """The tune on the chanter, by one player or a few slightly apart; `double` adds a synthesiser an octave lower."""
    p = fingering(text)
    for i in range(players):
        s = 100 + 10 * i + int(text[0][0] * 7)
        t, x = chanter(p, end, s, 0 if players == 1 else rng.normal() * 4, 0 if players == 1 else abs(rng.normal()) * 0.006)
        x = np.tanh(1.3 * flt(flt(x, "high", 380), "low", 5200, 1)) / 1.3
        add("pipes", t, x, gain / players ** 0.6, 0 if players == 1 else -0.6 + 1.2 * i / (players - 1), send, echo)
    if double:
        for t, n, d in text:
            add("synth", t, supersaw([S[n] - 12], d * BEAT * 0.96, attack=0.008, release=0.12), double, send=0.3, echo=0.3)


def drones(a, b, gain=1.0, rise=2.0, fall=0.3, gate=None):
    """Two tenor drones and a bass drone on B, the key note; `gate` cuts them into sixteenth notes."""
    n = int((b - a) * SR)
    for f0, g, pan, kmax, s in ((hz(-10), 0.55, -0.5, 22, 1), (hz(-10) * 1.0012, 0.55, 0.5, 22, 2), (hz(-22), 0.7, 0.0, 30, 3)):
        ph = 2 * np.pi * np.cumsum(f0 * 2 ** (1.2 * wander(n, 2, s) / 1200)) / SR
        x = sum(np.sin(k * ph + 0.6 * k * k) * k ** -0.85 / (1 + (k * f0 / 2600) ** 2) for k in range(1, kmax))
        x = flt(x, "high", 110) * fade(n, rise, fall)
        if gate:
            x *= gating(n, gate)
        add("pipes", a, 0.1 * x, gain * g, pan, 0.35, 0.1)


# ---------------------------------------------------------------------------------------- synthesisers
TABLE = {}


def saw(f, n, phase=0.0):
    """Sawtooth wave without aliasing: a table with every harmonic below 15 kHz."""
    k = max(1, int(15000 / f))
    if k not in TABLE:
        spec = np.zeros(2049, complex)
        spec[1:min(k, 2047) + 1] = -1j / np.arange(1, min(k, 2047) + 1)
        w = np.fft.irfft(spec) * 4096 / np.pi
        TABLE[k] = np.append(w, w[0])
    u = (f * np.arange(n) / SR + phase) % 1.0 * 4096
    i = u.astype(int)
    w = TABLE[k]
    return w[i] + (w[i + 1] - w[i]) * (u - i)


def supersaw(notes, d, attack=0.01, release=0.15, detune=11):
    """Chord of seven detuned sawtooth waves for each note, spread over the stereo field."""
    n = int((d + release) * SR)
    out = np.zeros((n, 2))
    for s in notes:
        for i in range(7):
            v = (i - 3) / 3
            x = saw(hz(s) * 2 ** (detune * v * abs(v) ** 0.3 / 1200), n, rng.random()) * (1.0 if i == 3 else 0.6)
            p = 0.85 * v * (1 if i % 2 else -1)
            out[:, 0] += x * np.sqrt(0.5 * (1 - p))
            out[:, 1] += x * np.sqrt(0.5 * (1 + p))
    return out * fade(n, attack, release)[:, None] / (3.2 * len(notes) ** 0.7)


def gating(n, pattern):
    """Trance gate: the pattern of sixteenth notes ('x' open, '-' closed) as a smooth envelope."""
    i = (np.arange(n) / SR / STEP).astype(int) % len(pattern)
    g = np.array([1.0 if c == "x" else 0.06 for c in pattern])[i]
    w = np.hanning(int(0.008 * SR))
    return np.convolve(g, w / w.sum(), "same")


PLUCK = {}


def pluck(s, bright=1.0):
    """Short synthesiser note whose high harmonics die first."""
    key = (s, round(bright, 1))
    if key not in PLUCK:
        t = tt(0.42)
        out = np.zeros((len(t), 2))
        for c, det in ((0, -5), (1, 5)):
            f = hz(s) * 2 ** (det / 1200)
            for k in range(1, min(28, int(14000 / f)) + 1):
                out[:, c] += np.sin(2 * np.pi * k * f * t + k) / k * np.exp(-t * (7 + 2.6 * k * (f / 500) / key[1]))
        PLUCK[key] = out * np.minimum(1, t / 0.002)[:, None] * np.clip((0.42 - t) / 0.05, 0, 1)[:, None]
    return PLUCK[key]


ORDER = (0, 2, 4, 3, 1, 4, 2, 5, 0, 2, 4, 3, 5, 4, 2, 1)


def arpeggio(t0, chord, beats=4, gain=0.3, bright=1.0, up=0, echo=0.35):
    """Sixteenth notes over the chord in two octaves."""
    q = CHORD[chord]
    q = q + tuple(x + 12 for x in q)
    for i in range(int(beats * 4)):
        v = (1.0, 0.62, 0.8, 0.7)[i % 4] * (1.12 if i % 16 in (0, 3, 6, 10, 13) else 0.9)
        add("synth", t0 + i * STEP, pluck(q[ORDER[i % 16]] + up, bright), gain * v, 0.45 * (-1) ** i, 0.18, echo)


def rolling(t0, chord, beats=4, gain=0.6, bright=1.0):
    """Bass on the three sixteenth notes after every bass drum."""
    s = ROOT[chord] - 36
    s += 12 if hz(s) < 42 else 0
    for i in range(int(beats * 4)):
        if i % 4:
            t = tt(STEP * 0.96)
            f = hz(s + (12 if i % 16 == 14 else 0))
            x = sum(np.sin(2 * np.pi * k * f * t) / k * np.exp(-t * (3 + 1.5 * k / bright)) for k in range(1, 26))
            x = np.tanh(1.5 * (x + 0.5 * np.sin(2 * np.pi * f * t)))
            add("bass", t0 + i * STEP, x * fade(len(t), 0.003, 0.018), gain * (0, 0.82, 0.9, 1.0)[i % 4])


def chords(t0, chord, beats=4, gain=0.5, gate="x-xx-xx-x-xx-x-x", top=True, attack=0.01, release=0.12):
    q = CHORD[chord]
    notes = [x - 12 for x in q] + ([q[0], q[2]] if top else [])
    x = supersaw(notes, beats * BEAT - 0.02, attack, release)
    if gate:
        x *= gating(len(x), gate)[:, None]
    add("synth", t0, flt(x, "high", 190), gain, send=0.3, echo=0.12)


# ---------------------------------------------------------------------------------------- drums
def _kick():
    t = tt(0.36)
    f = 49 + 130 * np.exp(-t * 34) + 1500 * np.exp(-t * 330)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 5.2)
    x = np.tanh(2.3 * x) + 0.18 * flt(rng.normal(size=len(t)), "high", 2500) * np.exp(-t * 260)
    return x * np.clip((0.36 - t) / 0.09, 0, 1)


def _noise(d, band, decay, attack=0.0008):
    t = tt(d)
    return flt(rng.normal(size=(len(t), 2)), "band", band, 3) * (np.exp(-t * decay) * np.minimum(1, t / attack))[:, None]


def _clap():
    x = np.zeros((int(0.4 * SR), 2))
    for d, g in ((0, 0.7), (0.011, 0.8), (0.023, 1.0)):
        y = _noise(0.3, (950, 5200), 24 if g == 1 else 130) * g
        x[int(d * SR):int(d * SR) + len(y)] += y
    return x


KICK, CLAP = _kick(), _clap()
CLOSED = [_noise(0.07, (7500, 15500), 75) for _ in range(6)]
OPEN = [_noise(0.24, (6200, 15000), 17) for _ in range(4)]
CRASH = _noise(2.6, (3200, 14500), 2.1)


def snare(v):
    t = tt(0.17)
    return flt(rng.normal(size=len(t)), "band", (1400, 9500)) * np.exp(-t * 28) + 0.8 * np.sin(2 * np.pi * (190 * t + 2 * (1 - np.exp(-t * 60)))) * np.exp(-t * 32)


def groove(t0, beats=4, level=1.0, hats=1.0, clap=True, dull=False):
    """Bass drum on every beat, clap on two and four, open hat between the beats, closed hats in sixteenth notes."""
    for i in range(int(beats * 4)):
        t = t0 + i * STEP
        if i % 4 == 0:
            KICKS.append(t)
            add("drums", t, flt(KICK, "low", 260) if dull else KICK, level)
            if clap and i % 8 == 4:
                add("drums", t, CLAP, 0.5 * level, send=0.25)
        if hats:
            if i % 4 == 2:
                add("drums", t, OPEN[i // 4 % 4], 0.62 * hats, 0.1, 0.05)
            add("drums", t, CLOSED[rng.integers(6)], hats * (0.2, 0.26, 0.1, 0.34)[i % 4], -0.2)


def build(a, b, v0=0.1, v1=0.8):
    """Snare roll: eighth notes, then sixteenths, then thirty-seconds, growing in loudness."""
    t = a
    while t < b - 1e-6:
        u = (t - a) / (b - a)
        add("drums", t, snare(u), v0 + (v1 - v0) * u ** 1.4, 0, 0.25)
        t += BEAT / 2 if u < 0.5 else STEP if u < 0.8 else STEP / 2


# ---------------------------------------------------------------------------------------- effects
def boom(d=3.5, f0=95, f1=33):
    t = tt(d)
    x = np.sin(2 * np.pi * np.cumsum(f1 + (f0 - f1) * np.exp(-t * 16)) / SR) * np.exp(-t * 1.5)
    n = flt(rng.normal(size=len(t)), "low", 900) * np.exp(-t * 9) * 0.9
    return np.tanh(1.9 * x + n) * 0.8


def riser(a, b, gain=0.4):
    """Noise and a gliding tone that rise until b."""
    t = tt(b - a)
    u = t / (b - a)
    x = rng.normal(size=(len(t), 2))
    y = flt(x, "band", (300, 1200)) * (1 - u)[:, None] + flt(x, "band", (1800, 11000)) * u[:, None]
    ph = np.cumsum(hz(-22) * 2 ** (2 * u ** 1.5)) / SR
    y += 0.5 * ((ph % 1) - 0.5)[:, None] * [1, -0.6]
    add("fx", a, y * (u ** 2.4)[:, None] * fade(len(t), 0.01, 0.012)[:, None], gain, send=0.3)


def whoosh(d=0.62, peak=0.45):
    """Air passing by, loudest at `peak`: one for each quick transition of the picture."""
    t = tt(d)
    u = t / d
    e = np.where(u < peak, (u / peak) ** 2.5, np.clip((1 - u) / (1 - peak), 0, 1) ** 1.8)
    x = rng.normal(size=len(t))
    y = flt(x, "band", (350, 1400)) * (1 - e) + flt(x, "band", (1200, 5200)) * e
    p = np.linspace(-0.8, 0.8, len(t)) * rng.choice([-1, 1])
    return np.stack([y * e * np.sqrt(0.5 * (1 - p)), y * e * np.sqrt(0.5 * (1 + p))], 1)


def hit(t, gain=0.7, crash=0.3):
    add("fx", t, boom(3.2, 110, 32.7), gain, send=0.5)
    if crash:
        add("fx", t, CRASH, crash, send=0.2)


# ---------------------------------------------------------------------------------------- the track
HOOK = "f1.5 e.5 d1 b1 | d1.5 e.5 b2 | e1.5 f.5 G1 e1 | f2.5 c.5 e1"
ANSWER = "f1.5 A1.5 f1 | G1.5 f.5 d2 | e1.5 f.5 G1 A1 | e3 c1"
LONG = "f4 | d3 e1 | G4 | f3 e1"
FOUR = ("Bm", "G", "Em", "F#m")
LIFT = ("Bm", "G", "Em", "A")


def score():
    # 0 to 8 s: the product. Drones far away, one phrase of the pipes, the arpeggio still closed
    hit(0.0, 0.3, 0)
    drones(0.4, 8.0, 0.5, rise=4.0)
    for i, c in enumerate(("Bm", "Bm", "G", "G")):
        chords(2.0 * i, c, 4, 0.3, None, False, 0.9, 0.5)
        if i > 0:
            arpeggio(2.0 * i, c, 4, 0.1 + 0.05 * i, 0.5 + 0.1 * i)
    pipes(tune(2.5, "f3 e1 d1 b3"), 7.0, 1, 0.5, 0.9, 0.5)
    # 8 to 17 s: it radiates. The track opens up, then a build
    hit(8.0, 0.6, 0.2)
    for i, c in enumerate(FOUR):
        t = 8.0 + 2 * i
        arpeggio(t, c, 4, 0.24 + 0.03 * i, 0.7 + 0.15 * i)
        chords(t, c, 4, 0.16 + 0.05 * i, None if i < 2 else "x-xx-xx-x-xx-x-x", i > 1, 0.3 if i < 2 else 0.01)
        groove(t, 4, 0.55 + 0.1 * i, 0.12 * i, clap=False, dull=i < 2)
        rolling(t, c, 4, 0.3 + 0.07 * i, 0.5 + 0.2 * i)
    arpeggio(16.0, "F#m", 2, 0.34, 1.3)
    chords(16.0, "F#m", 1.9, 0.4)
    pipes(tune(12.0, "e3 G1 f4.6"), 16.8, 1, 0.55, 0.7, 0.5)
    build(14.0, 17.0, 0.06, 0.7)
    riser(13.0, 17.0, 0.4)
    # 17 to 19 s: "Why?"
    hit(17.0, 1.0, 0.45)
    riser(17.8, 19.0, 0.35)
    build(18.5, 19.0, 0.35, 0.7)
    # 19 to 51 s: two bars for each lecture
    hit(19.0, 0.6, 0.5)
    pipes(tune(19.0, HOOK), 27.0, 1, 0.8, 0.35, 0.35)
    pipes(tune(27.0, ANSWER), 35.0, 2, 0.85, 0.35, 0.3, double=0.34)
    pipes(tune(35.0, LONG), 43.0, 1, 0.62, 0.6, 0.4)
    pipes(tune(43.0, ANSWER), 50.9, 3, 0.9, 0.35, 0.3, double=0.4)
    for i, c in enumerate(FOUR + LIFT + FOUR + LIFT):
        t, part = 19.0 + 2 * i, i // 4
        last = i in (7, 15)  # the last beat of a long phrase has no bass drum
        groove(t, 3 if last else 4, 1.0, (0.7, 0.9, 1.0, 1.15)[part])
        rolling(t, c, 3 if last else 4, 0.62, (0.9, 1.1, 1.2, 1.3)[part])
        arpeggio(t, c, 4, (0.3, 0.27, 0.42, 0.3)[part], (1.0, 1.2, 1.6, 1.4)[part], 12 if part == 2 and i % 2 else 0)
        if part == 0:
            chords(t, c, 4, 0.2, None, False, 0.05, 0.2)
        else:
            chords(t, c, 4, (0, 0.44, 0.34, 0.52)[part], "x--x--x-x--x--x-" if part == 2 else "x-xx-xx-x-xx-x-x")
        if part == 2:
            drones(t, t + 2, 0.5, 0.01, 0.01, "x-x-xx-x-x-xx-xx")
    for t in (27.0, 35.0, 43.0):
        hit(t, 0.35, 0.4)
        riser(t - 1.0, t, 0.22)
    build(34.5, 35.0, 0.3, 0.6)
    build(50.0, 51.0, 0.3, 0.75)
    riser(49.0, 51.0, 0.3)
    # 51 to 54 s: the same physics, at every scale
    hit(51.0, 0.9, 0.4)
    chords(51.0, "Bm", 5.6, 0.34, None, True, 0.02, 0.6)
    pipes(tune(51.0, "f3 e1 d1.6"), 53.8, 1, 0.55, 0.9, 0.5)
    riser(52.0, 54.0, 0.45)
    build(53.0, 54.0, 0.2, 0.75)
    # 54 to 62 s: second drop
    hit(54.0, 0.6, 0.5)
    pipes(tune(54.0, "f1.5 e.5 d1 b1 | d1.5 e.5 G2 | e1.5 f.5 G1 A1 | f3 e1"), 61.95, 3, 0.9, 0.35, 0.3, double=0.4)
    for i, c in enumerate(FOUR):
        t = 54.0 + 2 * i
        groove(t, 4, 1.0, 1.15)
        rolling(t, c, 4, 0.64, 1.3)
        arpeggio(t, c, 4, 0.32, 1.5)
        chords(t, c, 4, 0.52)
    hit(58.0, 0.3, 0.35)
    # 62 to 69 s: one satellite; then thousands. Breakdown and build
    hit(62.0, 0.8, 0.4)
    for t, c, b in ((62.0, "Bm", 4), (64.0, "G", 4), (66.0, "Em", 4), (68.0, "F#m", 2)):
        chords(t, c, b, 0.34 if t < 66 else 0.42, None if t < 66 else "x-xx-xx-x-xx-x-x", True, 0.2 if t < 66 else 0.01, 0.3)
        arpeggio(t, c, b, 0.22 + 0.03 * (t - 62), 0.6 + 0.14 * (t - 62))
    pipes(tune(62.0, "f3 e1 d1.5 e.5 b2 e1.5 f.5 G1 A1 f1.8"), 68.9, 1, 0.68, 0.8, 0.45)
    groove(66.0, 4, 0.8, 0.5, clap=False)
    for i in range(4):
        KICKS.append(68.0 + 0.25 * i)
        add("drums", 68.0 + 0.25 * i, KICK, 0.7)
    build(65.0, 69.0, 0.06, 0.8)
    riser(64.0, 69.0, 0.5)
    # 69 to 73 s: the fast repeat, an accent for each picture
    pipes(tune(69.0, "f.75 e.75 d.5 f.75 A.75 f.5 | d.75 e.75 d.5 G.75 f.75 e.5"), 72.95, 3, 0.95, 0.3, 0.2, double=0.45)
    for i, c in enumerate(("Bm", "G")):
        t = 69.0 + 2 * i
        groove(t, 4, 1.0, 1.3)
        rolling(t, c, 4, 0.66, 1.5)
        arpeggio(t, c, 4, 0.34, 1.8, 12)
        chords(t, c, 4, 0.58, "xxx-xx-xxxx-xxx-")
    for i in range(8):
        hit(69.0 + 0.5 * i, 0.22 if i else 0.6, 0.45 if i % 4 == 0 else 0.12)
    build(72.0, 73.0, 0.25, 0.7)
    riser(70.5, 73.0, 0.4)
    # 73 to 86 s: silence, the product again, and the last chord
    hit(74.0, 0.55, 0)
    drones(74.0, 81.0, 0.45, rise=1.0)
    for i, c in enumerate(("Bm", "G", "Em", "F#m")):
        t, b = 74.0 + 2 * i, 4 if i < 3 else 2
        chords(t, c, b, 0.3, None, i > 1, 0.4, 0.4)
        arpeggio(t, c, b, 0.24 + 0.03 * i, 0.7 + 0.2 * i)
        if i in (1, 2):
            groove(t, 4, 0.45 + 0.15 * i, 0.15 * i, clap=False, dull=True)
            rolling(t, c, 4, 0.2 + 0.1 * i, 0.6)
    pipes(tune(74.0, "f1.5 e.5 d1 b1 | d1.5 e.5 b2 | e1.5 f.5 G1 A1 | f1.8"), 80.9, 1, 0.66, 0.75, 0.45)
    build(80.0, 81.0, 0.1, 0.6)
    riser(78.0, 81.0, 0.4)
    hit(81.0, 1.0, 0.5)
    chords(81.0, "Bm", 6, 0.5, None, True, 0.01, 1.6)
    pipes(tune(81.0, "b6"), 84.0, 3, 0.7, 0.7, 0.3)
    drones(81.0, 84.2, 0.6, rise=0.05, fall=1.2)
    for i in range(16):
        q = CHORD["Bm"] + tuple(x + 12 for x in CHORD["Bm"])
        add("synth", 81.0 + i * STEP, pluck(q[ORDER[i]], 1.2 - 0.05 * i), 0.26 * (1 - i / 18), 0.45 * (-1) ** i, 0.3, 0.5)
    # the air of every quick transition, loudest on the cut
    for t in T.cut_times():
        add("fx", t - 0.45 * 0.62, whoosh(), 0.34 if t < 69 or t > 73 else 0.16, send=0.2)


# ---------------------------------------------------------------------------------------- the mix
LEVEL = {"pipes": 0.56, "drums": 0.8, "bass": 0.74, "synth": 1.35, "fx": 0.62}
DUCK = {"pipes": 0.3, "drums": 0.0, "bass": 0.75, "synth": 0.72, "fx": 0.25}  # how far each gives way to the bass drum
OPENING = ((0, 700), (8, 900), (13, 2500), (16.9, 9000), (17, 2500), (19, 5000), (27, 7000), (27.1, 9000), (51, 14000), (51.2, 2200),
           (53.9, 7000), (54, 14000), (62, 14000), (62.2, 1500), (66, 3500), (68.9, 13000), (73, 14000), (74, 1200), (79, 2500),
           (80.9, 7000), (81, 9000), (86, 700))  # low-pass filter of the synthesisers, Hz
MASTER = ((0, 0.8), (8, 0.85), (16.9, 1), (51, 1), (69, 1), (73, 1.05), (74, 0.85), (80.9, 0.95), (81, 1), (86, 1))


def lowpass_moving(x, points):
    """Resonant low-pass filter with a moving corner: a mixture of fixed filters."""
    corners = np.geomspace(500, 15000, 14)
    f = np.interp(np.arange(len(x)) / SR, *zip(*points))
    pos = np.clip(np.log(f / corners[0]) / np.log(corners[1] / corners[0]), 0, len(corners) - 1.001)
    out = np.zeros_like(x)
    for i, fc in enumerate(corners):
        w = np.clip(1 - np.abs(pos - i), 0, 1)
        if w.any():
            c, s = np.cos(2 * np.pi * fc / SR), np.sin(2 * np.pi * fc / SR) / (2 * 1.1)
            y = lfilter(np.array([(1 - c) / 2, 1 - c, (1 - c) / 2]) / (1 + s), [1, -2 * c / (1 + s), (1 - s) / (1 + s)], x, axis=0)
            out += w[:, None] * y
    return out


def echoes(x, delay=3 * STEP, feedback=0.52, n=7):
    """Dotted-eighth echo that alternates between left and right and gets duller."""
    y, out, d = flt(x.mean(1), "high", 350), np.zeros_like(x), int(delay * SR)
    for i in range(1, n + 1):
        y = flt(y, "low", 5200, 1)
        out[i * d:, i % 2] += feedback ** (i - 1) * y[:len(y) - i * d]
    return out


def ducking(depth, n):
    """Gain that drops at every bass drum and recovers before the next one."""
    g = np.ones(n)
    shape = np.clip(np.arange(int(0.3 * SR)) / (0.27 * SR), 0, 1) ** 1.3
    for t in KICKS:
        i = int(t * SR)
        g[i:i + len(shape)] = np.minimum(g[i:i + len(shape)], shape[:max(0, n - i)])
    w = np.hanning(int(0.004 * SR))
    return 1 - depth * (1 - np.convolve(g, w / w.sum(), "same"))


def mix():
    score()
    t = tt(2.8)
    ir = rng.normal(size=(len(t), 2)) * np.exp(-t * 2.5)[:, None]
    ir = flt(flt(ir, "low", 5200), "high", 260)
    ir /= np.sqrt((ir ** 2).sum(0))
    stems = {}
    for k, (dry, wet, echo) in BUS.items():
        if k == "synth":
            dry, wet, echo = (lowpass_moving(x, OPENING) for x in (dry, wet, echo))
        late = echoes(echo)
        wet = wet + 0.4 * late
        rev = np.stack([fftconvolve(wet[:, c], ir[:, c])[:len(wet)] for c in (0, 1)], 1)
        tail = 0.55 * rev + 0.6 * late
        i, j = int(73.0 * SR), int(74.0 * SR)
        tail[i:j] *= np.linspace(1, 0, j - i)[:, None] ** 3  # the pause at 73 s is almost silent
        dry = dry * ducking(DUCK[k], len(dry))[:, None] + tail * ducking(max(DUCK[k], 0.45), len(dry))[:, None]
        stems[k] = LEVEL[k] * dry[:N]
    return stems


def master(x):
    x = flt(x, "high", 28)
    x *= np.interp(np.arange(N) / SR, *zip(*MASTER))[:, None]
    x = np.tanh(0.62 * x / np.percentile(np.abs(x), 99.5))
    x[-int(0.8 * SR):] *= np.linspace(1, 0, int(0.8 * SR))[:, None]
    return x * 0.72 / np.abs(x).max()  # AAC coding adds up to 2.5 dB to the peaks


def save(path, x):
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((x * 32767).astype("<i2").tobytes())


if __name__ == "__main__":
    parts = mix()
    save(sys.argv[1], master(sum(parts.values())))
    if "--stems" in sys.argv:
        top = max(np.abs(x).max() for x in parts.values())  # one scale for all, so they add up to the mix
        for k, x in parts.items():
            save(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), k + ".wav"), 0.89 * x / top)
