"""Outline overlay of two builds: the new outline filled grey, the old one
drawn on top in red, so every change to a shape is visible at a glance.

Takes fonts in before/after pairs, one pair per style shown.

Usage:
    uv run python -m nordwand_mono.scripts.outline_overlay \\
        /tmp/main/fonts/ttf/NordwandMono-Regular.ttf fonts/ttf/NordwandMono-Regular.ttf \\
        /tmp/main/fonts/ttf/NordwandMono-Bold.ttf fonts/ttf/NordwandMono-Bold.ttf \\
        --chars "MWNVAXKkmwvxЖжк#" -o overlay.png
"""

import argparse

from PIL import Image, ImageChops, ImageDraw

from nordwand_mono.scripts.colour import FontSample, label_font, polygons

SS = 3  # supersampling


def main():
    parser = argparse.ArgumentParser(description="Outline overlay of two builds")
    parser.add_argument("fonts", nargs="+", help="BEFORE AFTER [BEFORE AFTER ...]")
    parser.add_argument("--chars", default="MWNKkm#", help="Characters to draw")
    parser.add_argument(
        "--per-row", type=int, default=8, help="Glyphs per row (default 8)"
    )
    parser.add_argument(
        "--px", type=int, default=240, help="Pixels per em (default 240)"
    )
    parser.add_argument(
        "-o", "--output", default="overlay.png", help="Output PNG (default overlay.png)"
    )
    args = parser.parse_args()
    if len(args.fonts) % 2:
        raise SystemExit("Give the fonts in before/after pairs")

    pairs = [
        (FontSample(a), FontSample(b))
        for a, b in zip(args.fonts[::2], args.fonts[1::2])
    ]
    upm = pairs[0][1].upm
    s = args.px / upm
    cell_w = (
        max(
            f.font["hmtx"][f.glyph_name(c)][0]
            for _, f in pairs
            for c in args.chars
            if f.has(c)
        )
        + 0.04 * upm
    )
    cell_h, ascent = 1.06 * upm, 0.86 * upm
    lines = [
        args.chars[i : i + args.per_row]
        for i in range(0, len(args.chars), args.per_row)
    ]
    margin, top, gap = 40, 60, 30
    width = int((2 * margin + args.per_row * cell_w * s) * SS)
    height = int((top + len(pairs) * (len(lines) * cell_h * s + gap)) * SS)
    img = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(img)
    font = label_font(22 * SS)
    draw.text(
        (margin * SS, 14 * SS),
        "grey: after      red line: before",
        font=font,
        fill="#10131a",
    )

    def to_px(x0, y0, poly):
        return [((x0 + x * s) * SS, (y0 - y * s) * SS) for x, y in poly + poly[:1]]

    y = top
    for before, after in pairs:
        draw.text(
            (margin * SS, (y + 6) * SS), after.style_name(), font=font, fill="#5b606b"
        )
        for line in lines:
            baseline = y + ascent * s
            for i, ch in enumerate(line):
                if not (before.has(ch) and after.has(ch)):
                    continue
                x0 = margin + i * cell_w * s + 0.02 * upm * s
                mask = Image.new("1", img.size, 0)
                for poly in polygons(after.path_for(ch)):
                    contour = Image.new("1", img.size, 0)
                    ImageDraw.Draw(contour).polygon(to_px(x0, baseline, poly), fill=1)
                    mask = ImageChops.logical_xor(mask, contour)
                img.paste((205, 209, 217), mask=mask)
                for poly in polygons(after.path_for(ch)):
                    draw.line(to_px(x0, baseline, poly), fill="#10131a", width=SS)
                for poly in polygons(before.path_for(ch)):
                    draw.line(
                        to_px(x0, baseline, poly), fill="#d0101e", width=int(1.6 * SS)
                    )
            y += cell_h * s
        y += gap
    img = img.resize((width // SS, height // SS), Image.LANCZOS)
    img.save(args.output, optimize=True)
    print(f"Wrote {args.output} ({img.width}x{img.height})")


if __name__ == "__main__":
    main()
