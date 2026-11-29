"""Heat maps of where each glyph's ink concentrates.

For each font, draws the chosen glyphs and, under them, their outline
blurred at about one stem width (the hot-spot measure in scripts/colour.py)
on one colour scale: 1.0 is the densest spot of that font's H, and yellow
marks anything denser. Knots show as bright spots.

Usage:
    uv run python -m nordwand_mono.scripts.colour_heatmap \\
        /tmp/main/fonts/ttf/NordwandMono-Regular.ttf fonts/ttf/NordwandMono-Regular.ttf \\
        JetBrainsMono-Regular.ttf --labels "main,this branch,JetBrains Mono" \\
        --chars "MWNKkm#" -o heatmap.png
"""

import argparse

import numpy as np
from matplotlib import colormaps
from PIL import Image, ImageDraw

from nordwand_mono.scripts.colour import (
    BLUR_STEMS,
    FontSample,
    gaussian_blur,
    label_font,
    parse_labels,
    rasterize,
)

SCALE_TOP = 1.3  # heat value drawn as the brightest colour


def cells(sample, chars, px_per_em):
    """Glyph raster and heat raster per character, on a shared cell box."""
    s = px_per_em / sample.upm
    adv = max(
        sample.font["hmtx"][sample.glyph_name(c)][0] for c in chars if sample.has(c)
    )
    box = (
        -0.08 * sample.upm,
        -0.28 * sample.upm,
        adv + 0.08 * sample.upm,
        1.0 * sample.upm,
    )
    sigma = BLUR_STEMS * sample.stem * s
    ref = gaussian_blur(rasterize(sample.path_for("H"), s, box, margin=0), sigma).max()
    out = []
    for ch in chars:
        if not sample.has(ch):
            out.append(None)
            continue
        a = rasterize(sample.path_for(ch), s, box)
        out.append((a, gaussian_blur(a, sigma) / ref))
    return out


def main():
    parser = argparse.ArgumentParser(
        description="Heat maps of where each glyph's ink concentrates"
    )
    parser.add_argument("fonts", nargs="+", help="Fonts to compare, one row each")
    parser.add_argument("--chars", default="MWNKkmw#", help="Characters to draw")
    parser.add_argument(
        "--labels", help="Comma-separated row labels (default: the fonts' names)"
    )
    parser.add_argument(
        "--px", type=int, default=120, help="Pixels per em (default 120)"
    )
    parser.add_argument(
        "-o", "--output", default="heatmap.png", help="Output PNG (default heatmap.png)"
    )
    args = parser.parse_args()

    labels = parse_labels(args.labels, args.fonts)
    rows = [cells(FontSample(p), args.chars, args.px) for p in args.fonts]
    cell_w = max(c[0].shape[1] for r in rows for c in r if c)
    cell_h = max(c[0].shape[0] for r in rows for c in r if c)
    label_w, gap, top = 190, 14, 34
    img = Image.new(
        "RGB",
        (label_w + cell_w * len(args.chars), top + len(rows) * (2 * cell_h + gap)),
        (18, 18, 18),
    )
    draw = ImageDraw.Draw(img)
    font = label_font(15)
    draw.text(
        (label_w, 8),
        f"top: glyph   bottom: local ink, 1.0 = the H's densest spot, yellow above {SCALE_TOP}",
        font=font,
        fill=(150, 150, 150),
    )
    cmap = colormaps["inferno"]
    for j, (label, row) in enumerate(zip(labels, rows)):
        y = top + j * (2 * cell_h + gap)
        draw.text((10, y + cell_h - 9), label, font=font, fill=(140, 170, 200))
        for i, cell in enumerate(row):
            if cell is None:
                continue
            glyph, heat = cell
            x = label_w + i * cell_w
            img.paste(
                Image.fromarray((18 + glyph * 212).astype(np.uint8)).convert("RGB"),
                (x, y),
            )
            rgb = (cmap(np.clip(heat / SCALE_TOP, 0, 1))[:, :, :3] * 255).astype(
                np.uint8
            )
            img.paste(Image.fromarray(rgb), (x, y + cell_h))
    img.save(args.output, optimize=True)
    print(f"Wrote {args.output} ({img.width}x{img.height})")


if __name__ == "__main__":
    main()
