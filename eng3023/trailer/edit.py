"""Cut the trailer: 3D frames (shots.py) + words (titles.py) + soundtrack (music.py).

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
        if shot == "hero":
            gain = smooth((t - a) / 0.6) * smooth((b - t) / 0.5)
        if shot == "emission":
            gain = smooth((t - a) / 0.25) * smooth((b - t) / 0.35)
        if shot in ("cable", "sky"):
            gain = smooth((b - t) / 0.2) if shot == "cable" else smooth((t - a) / 0.3)
    # halo round the bright field lines, made at quarter size
    small = cv2.resize(img, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    bright = cv2.subtract(small, (70, 70, 70, 0))
    halo = cv2.addWeighted(cv2.GaussianBlur(bright, (0, 0), 3), 0.2, cv2.GaussianBlur(bright, (0, 0), 14), 0.36, 0)
    img = cv2.resize(img, (W, H), interpolation=cv2.INTER_CUBIC)
    img = cv2.add(img, cv2.resize(halo, (W, H), interpolation=cv2.INTER_LINEAR))
    return img if gain >= 1 else cv2.convertScaleAbs(img, alpha=gain)


def compose(t):
    img = picture(t)
    if img is None:
        img = np.zeros((H, W, 3), np.uint8)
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
               "-i", os.path.join(SRC, "music.wav"), "-vf", "noise=alls=3:allf=t,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "22",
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
