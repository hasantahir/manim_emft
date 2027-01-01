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


# the lecture number and the words of each scene, then the closing card: (start, end, page, rise and fall time in seconds)
LAYERS = [(a + (0.06 if a else 0.9), b - 0.04, page("scene", i), 0.2, 0.15) for i, (a, b) in enumerate(zip(T.STARTS, T.STARTS[1:]))]
LAYERS += [(T.STARTS[-1] + 0.4, T.END, page("card", 0), 0.7, 0.8)]

# darker lower part under the words
y = np.arange(H, dtype=np.float32)[:, None]
SHADE = np.clip((y - 560) / 300, 0, 1) ** 1.2


def smooth(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


# quick transitions: the camera whips sideways or pushes in, fastest at the cut, where the picture changes
CUT_AT = T.cut_times()
BEFORE, AFTER = 0.17, 0.25  # seconds of movement on each side of a cut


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
    a, b = BEFORE, AFTER
    if not -a < u < b:
        return img
    # p rises to 1 at the cut; `speed` is the change of p**3 during one frame
    p, width = (1 + u / a, a) if u < 0 else (1 - u / b, b)
    speed = min(3 * p * p / (width * T.FPS), 1)
    if i % 3 == 2:  # push in: the old picture grows, the new one arrives from small to full size
        return push(img, 1 + 0.55 * p ** 3 if u < 0 else 1 - 0.32 * p ** 3, 0.4 * speed)
    way = 1 if i % 3 == 0 else -1
    return whip(img, way * (1 if u < 0 else -1) * 0.8 * W * p ** 3, int(0.42 * W * speed))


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
        k = np.exp(-(u / 0.075) ** 2) if u < 0 else np.exp(-(u / 0.24) ** 1.6)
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


def picture(t):
    """8-bit picture at trailer time t, before the words; None for the black card."""
    i = max(j for j, a in enumerate(T.STARTS) if a <= t + 1e-6)
    if i == len(T.SCENES):
        return None
    shot, first = T.SCENES[i][:2]
    n = first + int(round((t - T.STARTS[i]) * T.FPS))
    img = cv2.imread(os.path.join(SRC, shot, f"{n:04d}.png"))
    if img is None:
        raise FileNotFoundError(f"{shot}, frame {n}")
    gain = smooth(t / 1.2) if i == 0 else 1.0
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
    dark = max([smooth((t - a) / up) * smooth((b - t) / down) for a, b, _, up, down in LAYERS[:-1] if a <= t < b] or [0])
    if dark > 0:
        y0 = 560
        g = (255 * (1 - 0.74 * dark * SHADE[y0:])).astype(np.uint8)
        img[y0:] = cv2.multiply(img[y0:], np.repeat(np.repeat(g, W, 1)[:, :, None], 3, 2), scale=1 / 255)
    for a, b, (m, x0, y0), up, down in LAYERS:
        k = smooth((t - a) / up) * smooth((b - t) / down) if a <= t < b else 0
        if k <= 0:
            continue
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
