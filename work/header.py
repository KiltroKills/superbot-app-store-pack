"""Render the App Store product page header for superbot.gg.

Apple spec (App Store Connect Help, "Creative assets specifications", read 2026-11-26):
product page header 21:9, 3840 x 1646 px, PNG only, no alpha; art safe area 1646 x 661 at (1097, 493).

The user asked for the app icon's black: the icon tile is a soft vertical gradient, sampled from it at
#2f2f2f (top), #232323 (middle) and #161617 (bottom). The header is that same gradient, full width, with a
light dither so the 25 grey steps do not band. (Earlier versions: photo cards, then the screenshots' wash.)
"""
import os
import numpy as np
from PIL import Image, ImageDraw

WORK = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(WORK), 'header')               # repo root/header
HW, HH = 3840, 1646
SAFE = (1097, 493, 1646, 661)          # x, y, w, h
STOPS = [(0.0, (0x2f, 0x2f, 0x2f)), (0.5, (0x23, 0x23, 0x23)), (1.0, (0x16, 0x16, 0x17))]


def gradient():
    t = np.linspace(0.0, 1.0, HH)[:, None]
    col = np.zeros((HH, 1, 3))
    for (t0, c0), (t1, c1) in zip(STOPS, STOPS[1:]):
        m = ((t >= t0) & (t <= t1))[:, :, None]
        f = ((t - t0) / (t1 - t0))[:, :, None]
        col = np.where(m, np.array(c0) + (np.array(c1) - np.array(c0)) * f, col)
    img = np.repeat(col, HW, axis=1)
    rng = np.random.default_rng(7)
    img = img + rng.uniform(-0.5, 0.5, img.shape)   # sub-step dither against banding
    return Image.fromarray(np.clip(np.round(img), 0, 255).astype(np.uint8), 'RGB')


def main():
    header = gradient()
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, 'product-page-header-3840x1646.png')
    header.save(p, optimize=True)
    check = header.copy()
    d = ImageDraw.Draw(check)
    x, y, w, h = SAFE
    for i in range(0, w, 36):                               # dashed outline of the art safe area
        d.line([(x + i, y), (x + min(i + 20, w), y)], fill=(255, 61, 154), width=4)
        d.line([(x + i, y + h), (x + min(i + 20, w), y + h)], fill=(255, 61, 154), width=4)
    for i in range(0, h, 36):
        d.line([(x, y + i), (x, y + min(i + 20, h))], fill=(255, 61, 154), width=4)
        d.line([(x + w, y + i), (x + w, y + min(i + 20, h))], fill=(255, 61, 154), width=4)
    check.save(os.path.join(OUT, 'header-safe-area-check.png'), optimize=True)
    im = Image.open(p)
    assert im.size == (HW, HH) and im.mode == 'RGB', (im.size, im.mode)
    print(p, im.size, im.mode, ['#%02x%02x%02x' % im.getpixel((1920, y)) for y in (2, 823, 1643)])


if __name__ == '__main__':
    main()
