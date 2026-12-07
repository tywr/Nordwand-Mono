"""Ink density of glyphs: inked area / cell area.

The cell is advance width x (hhea ascender - descender), i.e. the terminal
cell. The area comes straight from the outlines, so no rasterizing.

Usage:
    uv run python -m nordwand_mono.scripts.ink_density -c "mwMWN" -s bold
    uv run python -m nordwand_mono.scripts.ink_density -c "mwMWN" -s bold -b n -e JetBrainsMono-Bold
"""

import argparse
from pathlib import Path

from fontTools.pens.areaPen import AreaPen
from fontTools.ttLib import TTFont

FONT_DIR = Path("fonts/otf")
EXT_FONT_DIR = Path("ext-fonts")


def find_font(style):
    """fonts/otf/NordwandMono-<Style>.otf, matching the style case-insensitively."""
    for path in FONT_DIR.glob("NordwandMono-*.otf"):
        if path.stem.split("-", 1)[1].lower() == style.lower():
            return path
    raise SystemExit(f"No NordwandMono-{style}.otf in {FONT_DIR}")


def ink_densities(font, chars):
    glyphs = font.getGlyphSet()
    cmap = font.getBestCmap()
    cell_h = font["hhea"].ascent - font["hhea"].descent
    out = []
    for ch in chars:
        name = cmap[ord(ch)]
        pen = AreaPen(glyphs)
        glyphs[name].draw(pen)
        # ponytail: assumes overlaps are removed (true for built fonts)
        out.append(abs(pen.value) / (glyphs[name].width * cell_h))
    return out


def find_ext_font(name):
    """A path, or a file name in ext-fonts/ (extension optional)."""
    if Path(name).exists():
        return Path(name)
    for path in EXT_FONT_DIR.glob(f"{name}*"):
        return path
    raise SystemExit(f"No {name} in {EXT_FONT_DIR}")


def main():
    parser = argparse.ArgumentParser(description="Ink density of glyphs")
    parser.add_argument("-c", "--chars", required=True, help="Characters to measure")
    parser.add_argument("-s", "--style", default="regular", help="e.g. bold, semibold")
    parser.add_argument("-f", "--font", help="Font file (overrides --style)")
    parser.add_argument("-b", "--base", default="n", help="Baseline character (default n)")
    parser.add_argument(
        "-e", "--ext", help="Font to compare against, e.g. JetBrainsMono-Bold (from ext-fonts/)"
    )
    args = parser.parse_args()

    fonts = [Path(args.font) if args.font else find_font(args.style)]
    if args.ext:
        fonts.append(find_ext_font(args.ext))

    chars = args.base + args.chars.replace(args.base, "")
    print(f"{'':>4}" + "".join(f"{p.stem:>28}" for p in fonts))
    print(f"{'':>4}" + f"{'density':>18}{'/ ' + args.base:>10}" * len(fonts))
    columns = [ink_densities(TTFont(p), chars) for p in fonts]
    for i, ch in enumerate(chars):
        row = "".join(f"{col[i]:>18.4f}{col[i] / col[0]:>10.3f}" for col in columns)
        print(f"{ch:>4}{row}")


if __name__ == "__main__":
    main()
