"""Cut the trailer: 3D frames (shots.py) + words (titles.py) + soundtrack (music.py), with a quick
transition and a lens flare at every cut.

    python edit.py /tmp/tr out.mp4                 the whole film
    python edit.py /tmp/tr stills 12.0 40.5 ...    single frames as PNG files in the folder `stills`"""

import os
import subprocess
import sys

import cv2
import numpy as np

import timeline as T

W, H = 1920, 1080
SRC = sys.argv[1]
# ffmpeg would convert with the older BT.601 matrix, which turns the red of the electric field orange
VIDEO = "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,noise=c0s=3:c0f=t"


def page(kind, i):
    a = cv2.imread(os.path.join(SRC, "titles", f"{kind}-{i:02d}.png"), cv2.IMREAD_GRAYSCALE)
    ys, xs = np.nonzero(a.max(1))[0], np.nonzero(a.max(0))[0]
    y0, y1, x0, x1 = max(ys[0] - 4, 0), ys[-1] + 5, max(xs[0] - 4, 0), xs[-1] + 5
    return a[y0:y1, x0:x1], x0, y0


LAYERS = [(a, b, page("words", i), pos, 14) for i, (a, b, _, pos) in enumerate(T.WORDS)]
LAYERS += [(a, b, page("tags", i), "tag", 0) for i, (a, b, _, _) in enumerate(T.TAGS)]
LAYERS += [(a, b, page("notes", i), "note", 0) for i, (a, b, _) in enumerate(T.NOTES)]
LAYERS += [(*T.CARD, page("card", 0), "card", 0)]

# darker lower part under the words, as 8-bit gains
y = np.arange(H, dtype=np.float32)[:, None]
SHADE = np.clip((y - 700) / 260, 0, 1) ** 1.2

CORNER = np.clip((220 - np.arange(220, dtype=np.float32)[:, None]) / 120, 0, 1) * np.clip((1000 - np.arange(1000, dtype=np.float32)[None]) / 350, 0, 1)


def smooth(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


# quick transitions: the camera whips sideways or pushes in, fastest at the cut, where the picture changes
CUT_AT = T.cut_times()
BEFORE, AFTER = 0.17, 0.25  # seconds of movement on each side of a cut
IN_RECAP = {t for t in CUT_AT if T.RECAP_AT[0] < t < T.RECAP_AT[1]}  # half a second apart: smaller and shorter


def whip(img, shift, blur):
    """Picture moved sideways by `shift` pixels, with a motion blur `blur` pixels wide; mirrored past its edge."""
    big = cv2.copyMakeBorder(img, 0, 0, W - 1, W - 1, cv2.BORDER_REFLECT_101)
    x = int(round(W - 1 - shift))
    out = big[:, x:x + W]
    return cv2.blur(cv2.blur(out, (blur | 1, 1)), (max(blur // 2, 1) | 1, 1)) if blur > 2 else out.copy()


def push(img, scale, blur):
    """Picture scaled about its centre, blurred along the radius over a range of scales 1 to 1 + `blur`."""
    def zoom(im, s):
        return cv2.warpAffine(im, np.float32([[s, 0, (1 - s) * W / 2], [0, s, (1 - s) * H / 2]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101)
    out = zoom(img, scale)
    for i in range(1, 5):  # each pass doubles the number of averaged pictures
        if blur > 0.004:
            out = cv2.addWeighted(out, 0.5, zoom(out, 1 + blur / 2 ** i), 0.5, 0)
    return out


def moved(img, t):
    """The picture with the movement of the nearest cut."""
    i = min(range(len(CUT_AT)), key=lambda j: abs(CUT_AT[j] - t))
    u = t - CUT_AT[i]
    size = 0.6 if CUT_AT[i] in IN_RECAP else 1.0
    a, b = BEFORE * size, AFTER * size
    if not -a < u < b:
        return img
    # p rises to 1 at the cut; `speed` is the change of p**3 during one frame
    p, width = (1 + u / a, a) if u < 0 else (1 - u / b, b)
    speed = min(3 * p * p / (width * T.FPS), 1)
    if i % 3 == 2:  # push in: the old picture grows, the new one arrives from small to full size
        return push(img, 1 + 0.55 * size * p ** 3 if u < 0 else 1 - 0.32 * size * p ** 3, 0.4 * size * speed)
    way = 1 if i % 3 == 0 else -1
    return whip(img, way * (1 if u < 0 else -1) * 0.8 * size * W * p ** 3, int(0.42 * size * W * speed))


# lens flare, drawn at half size: a bright point that crosses the upper third during the cut
FX, FY = np.meshgrid(np.arange(W // 2, dtype=np.float32), np.arange(H // 2, dtype=np.float32))
ICE, WHITE, WARM = (1.0, 0.93, 0.84), (1.0, 1.0, 1.0), (0.80, 0.91, 1.0)  # blue, green, red
# reflections inside the lens: (place on the line through the picture centre, radius, strength, tint)
GHOSTS = [(0.45, 26, 0.10, WARM), (0.72, 12, 0.16, ICE), (1.25, 44, 0.07, ICE), (1.55, 18, 0.13, WARM), (1.95, 78, 0.06, WARM), (2.3, 34, 0.08, ICE)]


def flare(t):
    """8-bit light to add to the picture at time t, or None."""
    best = (0.004, None)
    for i, c in enumerate(CUT_AT):
        u = t - c
        size = 0.55 if c in IN_RECAP else 1.0
        k = size * (np.exp(-(u / 0.075) ** 2) if u < 0 else np.exp(-(u / (0.17 if size < 1 else 0.24)) ** 1.6))
        best = max(best, (k, i), key=lambda v: v[0])
    k, i = float(best[0]), best[1]
    if i is None:
        return None
    u = t - CUT_AT[i]
    way = 1 if i % 2 == 0 else -1
    x0 = float(W / 4 + way * W / 2 * (-0.06 + 0.62 * np.tanh(2.2 * u)))
    y0 = H / 2 * (0.27 + 0.07 * ((i * 5) % 4 - 1.5) / 1.5)
    dx, dy = FX - x0, FY - y0
    r = cv2.magnitude(dx, dy)
    out = np.zeros((H // 2, W // 2, 3), np.float32)
    turn = cv2.phase(dx, dy)
    rays = 0.5 + 0.5 * np.cos(6 * turn + 0.6 * i) ** 9
    core = 1.5 * np.exp(-(r / (6 + 7 * k)) ** 2) + 0.75 * k * np.exp(-r / 26) + 0.36 * k * np.exp(-r / 75) * (0.6 + 0.7 * rays) + 0.16 * k * np.exp(-r / 260)
    line = 0.95 * np.exp(-np.abs(dy) / 1.7 - (dx / (420 * (0.35 + 0.65 * k))) ** 2) + 0.16 * np.exp(-np.abs(dy) / 9 - (dx / 300) ** 2)
    for tint, light in ((WHITE, core), (ICE, line)):
        out += light[:, :, None] * np.float32(tint)
    for channel, radius in enumerate((168, 175, 182)):  # a thin ring, its colours slightly apart as in glass
        out[:, :, channel] += 0.06 * np.exp(-((r - radius) / 8) ** 2)
    for place, radius, strength, tint in GHOSTS:
        gx, gy = x0 + place * (W / 4 - x0), y0 + place * (H / 4 - y0)
        d = np.hypot(FX - gx, FY - gy) / radius
        disc = np.clip((1 - d) * radius / 2.5, 0, 1) * (0.55 + 0.45 * d ** 4)
        out += (strength * disc)[:, :, None] * np.float32(tint)
    grain = np.random.default_rng(int(t * T.FPS)).random((H // 2, W // 2, 1), np.float32)  # hides steps in the soft glow
    out = np.clip(255 * k * out + grain * (out > 0.002) - 0.5, 0, 255).astype(np.uint8)
    return cv2.resize(out, (W, H), interpolation=cv2.INTER_LINEAR)


def frame_of(shot, s):
    n = int(round(T.length(shot) * T.FPS))
    img = cv2.imread(os.path.join(SRC, shot, f"{min(int(round(s * T.FPS)), n - 1):04d}.png"))
    if img is None:
        raise FileNotFoundError(f"{shot} at {s:.2f} s")
    return img


def picture(t):
    """8-bit picture at trailer time t, before the words."""
    shot, a, b = next(c for c in T.CUTS if c[1] <= t < c[2] or c[2] == T.END and t >= c[1])
    gain = 1.0
    if shot is None:
        return None
    if shot == "recap":
        k = int((t - a) / T.BEAT)
        name, s0 = T.RECAP[min(k, len(T.RECAP) - 1)]
        img = frame_of(name, s0 + (t - a - k * T.BEAT))
    else:
        img = frame_of(shot, t - a)
        if shot == "product":
            gain = smooth(t / 1.5)
    # halo round the bright field lines, made at quarter size
    small = cv2.resize(img, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    bright = cv2.subtract(small, (70, 70, 70, 0))
    halo = cv2.addWeighted(cv2.GaussianBlur(bright, (0, 0), 3), 0.2, cv2.GaussianBlur(bright, (0, 0), 14), 0.36, 0)
    img = cv2.resize(img, (W, H), interpolation=cv2.INTER_CUBIC)
    img = cv2.add(img, cv2.resize(halo, (W, H), interpolation=cv2.INTER_LINEAR))
    return img if gain >= 1 else cv2.convertScaleAbs(img, alpha=gain)


def compose(t):
    img = picture(t)
    img = np.zeros((H, W, 3), np.uint8) if img is None else moved(img, t)
    light = flare(t)
    if light is not None:
        img = cv2.add(img, light)
    dark = max([smooth((t - a) / 0.3) * smooth((b - t) / 0.3) for a, b, _, p, _ in LAYERS if p in ("low", "note") and a <= t < b] or [0])
    if dark > 0:
        y0 = 700
        g = (255 * (1 - 0.72 * dark * SHADE[y0:])).astype(np.uint8)
        part = img[y0:]
        img[y0:] = cv2.multiply(part, np.repeat(np.repeat(g, W, 1)[:, :, None], 3, 2), scale=1 / 255)
    tag = max([smooth((t - a) / 0.35) * smooth((b - t) / 0.22) for a, b, _, p, _ in LAYERS if p == "tag" and a <= t < b] or [0])
    if tag > 0:  # and a darker corner behind the lecture label
        g = (255 * (1 - 0.8 * tag * CORNER)).astype(np.uint8)
        img[:220, :1000] = cv2.multiply(img[:220, :1000], cv2.merge([g, g, g]), scale=1 / 255)
    for a, b, (m, x0, y0), pos, rise in LAYERS:
        if not a <= t < b:
            continue
        up, down = (0.9, 0.9) if pos == "card" else (0.35, 0.22)
        k = smooth((t - a) / up) * smooth((b - t) / down)
        if k <= 0:
            continue
        dy = rise * (1 - smooth((t - a) / 0.5)) if rise else 0
        if dy > 0.01:
            m = cv2.warpAffine(cv2.copyMakeBorder(m, 0, 20, 0, 0, cv2.BORDER_CONSTANT), np.float32([[1, 0, 0], [0, 1, dy]]), (m.shape[1], m.shape[0] + 20))
        h, w = m.shape
        h = min(h, H - y0)
        al = cv2.convertScaleAbs(m[:h], alpha=k)
        al = cv2.merge([al, al, al])
        part = img[y0:y0 + h, x0:x0 + w]
        img[y0:y0 + h, x0:x0 + w] = cv2.add(cv2.multiply(part, 255 - al, scale=1 / 255), al)
    return img


def main():
    if sys.argv[2].endswith(".mp4"):
        cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(T.FPS), "-i", "-",
               "-i", os.path.join(SRC, "music.wav"), "-vf", VIDEO, "-c:v", "libx264", "-preset", "medium", "-crf", "22",
               "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
               "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "-t", str(T.END), sys.argv[2]]
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for i in range(int(round(T.END * T.FPS))):
            p.stdin.write(compose(i / T.FPS).tobytes())
        p.stdin.close()
        sys.exit(p.wait())
    os.makedirs(sys.argv[2], exist_ok=True)
    for t in map(float, sys.argv[3:]):
        cv2.imwrite(os.path.join(sys.argv[2], f"{t:06.2f}.png"), compose(t))


if __name__ == "__main__":
    main()
