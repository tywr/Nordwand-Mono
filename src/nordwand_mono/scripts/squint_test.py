"""The squint test as an image: running text in each font, sharp on the left
and blurred on the right. In the blurred copy, letters that read as dark
spots show up as bright blobs.

Usage:
    uv run python -m nordwand_mono.scripts.squint_test \\
        /tmp/main/fonts/ttf/NordwandMono-Regular.ttf fonts/ttf/NordwandMono-Regular.ttf \\
        --labels "main,this branch" -o squint.png

    # your own text, one line per --text:
    uv run python -m nordwand_mono.scripts.squint_test fonts/ttf/NordwandMono-Regular.ttf \\
        --text "MINIMUM HAMMER" --text "# comment"
"""

import argparse

from PIL import Image, ImageDraw, ImageFilter, ImageFont

from nordwand_mono.scripts.colour import label_font, parse_labels

TEXT = [
    "HAMMER MINIMUM WALKWAY KNACK",
    "awkward knack mammoth NAVY",
    "# TODO: make max-width work",
    "ЖУРНАЛ жук кожа камин",
]
BG, FG = (22, 24, 29), (225, 225, 225)


def main():
    parser = argparse.ArgumentParser(description="Running text, sharp and blurred")
    parser.add_argument("fonts", nargs="+", help="Fonts to compare, one block each")
    parser.add_argument(
        "--labels", help="Comma-separated labels (default: the fonts' names)"
    )
    parser.add_argument(
        "--text",
        action="append",
        help="A line of text (repeatable; default: a sample with M, W, K, m, # and Cyrillic)",
    )
    parser.add_argument(
        "--size", type=int, default=42, help="Font size in px (default 42)"
    )
    parser.add_argument(
        "--blur", type=float, default=6.5, help="Blur radius in px (default 6.5)"
    )
    parser.add_argument(
        "-o", "--output", default="squint.png", help="Output PNG (default squint.png)"
    )
    args = parser.parse_args()

    lines = args.text or TEXT
    labels = parse_labels(args.labels, args.fonts)
    fonts = [ImageFont.truetype(p, args.size) for p in args.fonts]
    label = label_font(20)
    line_h = int(args.size * 1.38)
    text_w = max(int(f.getlength(t)) for f in fonts for t in lines) + 40
    half = text_w + 30
    block_h = 34 + line_h * len(lines) + 26
    img = Image.new("RGB", (30 + 2 * half, 52 + block_h * len(fonts)), BG)
    draw = ImageDraw.Draw(img)
    draw.text((30, 16), "as rendered", font=label, fill=(160, 160, 160))
    draw.text(
        (30 + half, 16),
        "blurred: bright blobs are dark spots",
        font=label,
        fill=(160, 160, 160),
    )
    y = 52
    for name, font in zip(labels, fonts):
        draw.text((30, y), name, font=label, fill=(140, 170, 200))
        ty = y + 34
        for t in lines:
            draw.text((30, ty), t, font=font, fill=FG)
            draw.text((30 + half, ty), t, font=font, fill=FG)
            ty += line_h
        box = (30 + half - 15, y + 30, img.width, ty + 4)
        img.paste(img.crop(box).filter(ImageFilter.GaussianBlur(args.blur)), box[:2])
        y += block_h
    img.save(args.output, optimize=True)
    print(f"Wrote {args.output} ({img.width}x{img.height})")


if __name__ == "__main__":
    main()
