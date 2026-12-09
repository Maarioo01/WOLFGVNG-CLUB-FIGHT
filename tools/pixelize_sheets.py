#!/usr/bin/env python3
"""Put every base design sheet on the same pixel-art grid.

ChatGPT draws each sheet differently: some with a 4-6 px pixel grid, some
painted with gradients and no grid at all, some on a gradient magenta. This
re-draws every sheet the same way:

  - pure #FF00FF background, 1775x885 canvas, 4 figures in a row;
  - every sheet scaled so the front-view figure (pose 1) is FIG_H art px tall;
  - one art pixel = SCALE image pixels, hard edges;
  - a limited palette per sheet (COLORS colours, no dithering);
  - a dark 1 art px outline around the silhouette.

Usage: python3 tools/pixelize_sheets.py [files…]
Default: every PNG in "images/Fotos nuevas/Sprites/". Writes to its norm/ folder.
Needs Pillow + numpy.
"""
import sys, os, glob
import numpy as np
from PIL import Image

SRC = 'images/Fotos nuevas/Sprites'
OUT = os.path.join(SRC, 'norm')
SCALE = 5            # image px per art px
ART_W, ART_H = 355, 177
FIG_H = 140          # front-view height in art px
COLORS = 32
OUTLINE = (24, 14, 28)
MAGENTA = (255, 0, 255)


def bg_mask(a):
    """Magenta-ish background, flat or gradient."""
    r, g, b = (a[..., i].astype(int) for i in range(3))
    return (np.minimum(r, b) - g > 110) & (np.abs(r - b) < 80)


def split_figures(fg):
    """Column ranges holding a figure (gaps of empty columns between them)."""
    cols = fg.sum(0) > 2
    spans, x = [], 0
    W = len(cols)
    while x < W:
        if cols[x]:
            s = x
            while x < W and cols[x]:
                x += 1
            spans.append([s, x])
        x += 1
    # merge spans split by thin gaps (between legs, arm and body)
    merged = []
    for s in spans:
        if merged and s[0] - merged[-1][1] < 25:
            merged[-1][1] = s[1]
        else:
            merged.append(s)
    return [s for s in merged if s[1] - s[0] > 30]


def clean_mask(fg):
    # drop specks: keep pixels with >=3 foreground neighbours
    p = np.pad(fg, 1)
    n = sum(p[1 + dy:p.shape[0] - 1 + dy, 1 + dx:p.shape[1] - 1 + dx]
            for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dy or dx)
    return fg & (n >= 3)


def process(path):
    im = Image.open(path).convert('RGB')
    a = np.asarray(im)
    fg = clean_mask(~bg_mask(a))
    spans = split_figures(fg)
    if len(spans) != 4:
        print(f'  ! {len(spans)} figures found, expected 4')
    rows = np.flatnonzero(fg[:, spans[0][0]:spans[0][1]].any(1))
    k = FIG_H / (rows[-1] - rows[0] + 1)          # source px -> art px
    allrows = np.flatnonzero(fg.any(1))
    foot = allrows[-1]

    # premultiplied box downsample of the whole sheet
    W2, H2 = round(a.shape[1] * k), round(a.shape[0] * k)
    alpha = fg.astype(np.float32)
    rgb = a.astype(np.float32) * alpha[..., None]
    def down(x):
        return np.asarray(Image.fromarray(x).resize((W2, H2), Image.BOX))
    A = down(alpha)
    C = np.stack([down(np.ascontiguousarray(rgb[..., i])) for i in range(3)], -1)
    solid = A > 0.5
    C = np.where(solid[..., None], C / np.maximum(A, 1e-3)[..., None], 0)
    C = np.clip(C, 0, 255).astype(np.uint8)

    # palette: median cut over the figure pixels only
    px = C[solid].reshape(-1, 1, 3)
    pal = Image.fromarray(px).quantize(COLORS, method=Image.MEDIANCUT,
                                       dither=Image.Dither.NONE)
    q = np.asarray(Image.fromarray(C).quantize(palette=pal,
                   dither=Image.Dither.NONE).convert('RGB')).copy()

    # outline: silhouette border pixels go dark unless they already are
    p = np.pad(solid, 1)
    edge = solid & ~(p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:])
    luma = q @ np.array([.3, .59, .11])
    q[edge & (luma > 70)] = OUTLINE
    q[~solid] = MAGENTA

    # onto the fixed art canvas: one equal slot per figure, centred in it,
    # feet 8 px above the bottom
    out = np.zeros((ART_H, ART_W, 3), np.uint8); out[:] = MAGENTA
    dy = ART_H - 8 - round((foot + 1) * k)
    slot = ART_W / len(spans)
    top = ART_H
    for i, (s0, s1) in enumerate(spans):
        a0, a1 = int(s0 * k), min(W2, int(np.ceil(s1 * k)) + 1)
        sub = solid[:, a0:a1]
        ys, xs = np.nonzero(sub)
        if not len(xs):
            continue
        cx = (xs.min() + xs.max() + 1) / 2
        dx = round(slot * (i + .5) - cx)
        Y, X = ys + dy, xs + dx
        ok = (X >= 0) & (X < ART_W) & (Y >= 0) & (Y < ART_H)
        if not ok.all():
            print(f'  ! figure {i + 1} cropped')
        out[Y[ok], X[ok]] = q[ys[ok], xs[ok] + a0]
        top = min(top, Y.min())
    big = Image.fromarray(out).resize((ART_W * SCALE, ART_H * SCALE), Image.NEAREST)
    name = os.path.basename(path)
    big.save(os.path.join(OUT, name))
    print(f'{name:24} figures={len(spans)} k={k:.3f} top={top}')


def main():
    os.makedirs(OUT, exist_ok=True)
    files = sys.argv[1:] or sorted(glob.glob(os.path.join(SRC, '*.png')))
    for f in files:
        process(f)


if __name__ == '__main__':
    main()
