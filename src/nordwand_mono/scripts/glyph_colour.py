"""Measure a glyph's colour straight from its class, with any of its settings
overridden, without building the font: the quick loop for tuning a shape.

Prints the glyph's density and hot spot (see scripts/colour.py) as drawn now
and with the overrides, at each weight, and the range of the same character
in reference fonts if given. Upright styles only.

Usage:
    uv run python -m nordwand_mono.scripts.glyph_colour uppercase_m
    uv run python -m nordwand_mono.scripts.glyph_colour uppercase_m \\
        --set inner_stroke_ratio=0.75 --set inner_height=0.33 -w 300,400,700 \\
        --ref "refs/JetBrainsMono-{style}.ttf" --ref "refs/SourceCodePro-{style}.ttf"

In --ref paths, {style} is replaced by each weight's style name (Light,
Regular, Bold, ...). Overrides are class attributes of the glyph, set on a
fresh instance; values are Python literals (0.8, True, "left").
"""

import argparse
import ast
import os

from nordwand_mono.config import DrawConfig, weight_name
from nordwand_mono.generate_font import discover_glyphs, select_style_glyphs
from nordwand_mono.scripts.colour import (
    GROUPS,
    FontSample,
    glyph_class_path,
    group_of,
    peak,
    runs_at,
)


def parse_override(text):
    name, sep, value = text.partition("=")
    if not sep or not name.strip():
        raise SystemExit(f"--set expects name=value, got '{text}'")
    try:
        value = ast.literal_eval(value.strip())
    except (ValueError, SyntaxError):
        value = value.strip()
    return name.strip(), value


def measure(glyph, dc, stem, ref_peak, areas, ch):
    """(density, hot spot) of a glyph instance drawn at `dc`, against its
    group's `areas` with its own area put in place of the character's."""
    path = glyph_class_path(glyph, dc)
    group_areas = dict(areas)
    if ch in group_areas:
        group_areas[ch] = abs(path.area)
    mean = sum(group_areas.values()) / len(group_areas)
    return abs(path.area) / mean, peak(path, stem) / ref_peak


def fmt(value):
    return f"{value[0]:.2f} / {value[1]:.2f}"


def main():
    parser = argparse.ArgumentParser(
        description="Measure a glyph's colour from its class, with settings overridden"
    )
    parser.add_argument("glyph", help="Glyph slug, e.g. uppercase_m")
    parser.add_argument(
        "--set",
        dest="overrides",
        action="append",
        default=[],
        metavar="NAME=VALUE",
        help="Override a class attribute (repeatable)",
    )
    parser.add_argument(
        "-w", "--weights", default="400", help="Comma-separated weights (default 400)"
    )
    parser.add_argument(
        "--ref",
        action="append",
        default=[],
        help="Reference font path; {style} becomes each weight's style name (repeatable)",
    )
    args = parser.parse_args()

    overrides = dict(parse_override(o) for o in args.overrides)
    all_glyphs = discover_glyphs()
    matches = [g for g in all_glyphs if g.name == args.glyph]
    if not matches:
        raise SystemExit(f"No glyph found with name '{args.glyph}'")
    target_cls = type(matches[-1])
    for name in overrides:
        if not hasattr(target_cls, name):
            raise SystemExit(f"{target_cls.__name__} has no attribute '{name}'")
    if not target_cls.unicode:
        raise SystemExit(f"'{args.glyph}' has no code point to measure it against")
    ch = chr(int(target_cls.unicode, 16))
    group = group_of(ch)

    active, default_names = select_style_glyphs(all_glyphs, italic=False)
    by_char = {
        chr(int(g.unicode, 16)): g
        for g in active
        if g.unicode and g.name in default_names
    }
    members = [c for c in GROUPS[group][0] if c in by_char]

    print(
        f"{args.glyph} ({ch}), measured against the {group} group: density / hot spot"
    )
    if overrides:
        print("overrides: " + ", ".join(f"{k}={v!r}" for k, v in overrides.items()))
    print(
        f"\n{'weight':12s}{'now':16s}{'with overrides' if overrides else '':18s}{'references' if args.ref else ''}"
    )

    for w in (int(x) for x in args.weights.split(",")):
        dc = DrawConfig.for_weight(w)
        h_path = glyph_class_path(by_char["H"], dc)
        stem = runs_at(h_path, 0.25 * dc.cap)[0]
        ref_peak = peak(glyph_class_path(by_char[GROUPS[group][1]], dc), stem)
        areas = {c: abs(glyph_class_path(by_char[c], dc).area) for c in members}
        context = (dc, stem, ref_peak, areas, ch)

        now = measure(target_cls(), *context)
        line = f"{weight_name(w):12s}{fmt(now):16s}"
        if overrides:
            tuned = target_cls()
            for k, v in overrides.items():
                setattr(tuned, k, v)
            line += f"{fmt(measure(tuned, *context)):18s}"
        refs = []
        for pattern in args.ref:
            path = pattern.format(style=weight_name(w))
            if os.path.exists(path):
                value = FontSample(path).measure(ch)
                if value:
                    refs.append(value)
        if refs:
            d = [r[0] for r in refs]
            h = [r[1] for r in refs]
            line += f"[{min(d):.2f}-{max(d):.2f} / {min(h):.2f}-{max(h):.2f}]"
        elif args.ref:
            line += "(no reference file for this weight)"
        print(line)


if __name__ == "__main__":
    main()
