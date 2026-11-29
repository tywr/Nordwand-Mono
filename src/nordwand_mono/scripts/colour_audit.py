"""Find glyphs whose colour stands out: too dark, too light, or with a knot.

Measures every capital, lowercase letter, digit and common symbol (plus any
--chars) of a built font, as described in scripts/colour.py, and compares
each with the same character in reference fonts of the same weight.

Usage:
    uv run python -m nordwand_mono.scripts.colour_audit fonts/ttf/NordwandMono-Regular.ttf \\
        --ref JetBrainsMono-Regular.ttf --ref SourceCodePro-Regular.ttf --ref IBMPlexMono-Regular.ttf

    # what a change did, compared with a build of main:
    uv run python -m nordwand_mono.scripts.colour_audit fonts/ttf/NordwandMono-Regular.ttf \\
        --before /tmp/main/fonts/ttf/NordwandMono-Regular.ttf --ref ...

Without --ref, it lists the densest glyphs and the strongest knots of each
group. Densities are relative to the group's mean, so changing some glyphs
nudges the others' figures slightly too.
"""

import argparse
import json

from nordwand_mono.scripts.colour import GROUPS, FontSample, flags


def characters(extra):
    chars = "".join(chars for chars, _ in GROUPS.values())
    return chars + "".join(c for c in extra if c not in chars)


def measure_all(sample, chars):
    return {ch: sample.measure(ch) for ch in chars if sample.has(ch)}


def ref_values(refs, ch):
    return [r[ch] for r in refs if ch in r]


def fmt(value):
    return f"{value[0]:.2f} / {value[1]:.2f}" if value else "  -  "


def ref_range(values):
    if not values:
        return ""
    d = [v[0] for v in values]
    h = [v[1] for v in values]
    return f"[{min(d):.2f}-{max(d):.2f} / {min(h):.2f}-{max(h):.2f}]"


def main():
    parser = argparse.ArgumentParser(description="Find glyphs whose colour stands out")
    parser.add_argument("font", help="Font to audit (TTF or OTF)")
    parser.add_argument(
        "--ref",
        action="append",
        default=[],
        help="Reference font of the same weight (repeatable)",
    )
    parser.add_argument(
        "--before", help="An earlier build of the same style, to report what changed"
    )
    parser.add_argument(
        "--chars", default="", help="Extra characters to measure, e.g. 'ЖжкΚκ'"
    )
    parser.add_argument(
        "--tolerance",
        type=float,
        default=0.03,
        help="Margin outside the references' range before a glyph is flagged (default 0.03)",
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="Print every glyph, not only the flagged ones",
    )
    parser.add_argument("--json", help="Write all measurements to this JSON file")
    args = parser.parse_args()

    chars = characters(args.chars)
    font = FontSample(args.font)
    values = measure_all(font, chars)
    refs = [measure_all(FontSample(p), chars) for p in args.ref]
    before_font = FontSample(args.before) if args.before else None
    before = measure_all(before_font, chars) if before_font else None

    print(f"{font.font['name'].getDebugName(4)}: density / hot spot", end="")
    if args.ref:
        print(", references' range in brackets")
        print(
            f"references: {', '.join(FontSample(p).font['name'].getDebugName(4) for p in args.ref)}"
        )
    else:
        print()

    if before is not None:
        print("\nGlyphs whose outline changed (before -> after):")
        changed = False
        for ch in chars:
            b, a = before.get(ch), values.get(ch)
            if not (a and b) or font.same_shape(before_font, ch):
                continue
            changed = True
            rv = ref_values(refs, ch)
            fb, fa = flags(b, rv, args.tolerance), flags(a, rv, args.tolerance)
            note = f"  {'+'.join(fb) or 'ok'} -> {'+'.join(fa) or 'ok'}" if rv else ""
            print(f"  {ch}  {fmt(b)} -> {fmt(a)}  {ref_range(rv)}{note}")
        if not changed:
            print("  none")
        else:
            print(
                "  (other glyphs' densities can shift slightly too, as their group's mean moves)"
            )

    latin = "".join(c for c, _ in GROUPS.values())
    for group in list(GROUPS) + ["other"]:
        if group == "other":
            # extra characters, measured against the Latin group of their case
            members = [c for c in chars if c in values and c not in latin]
        else:
            members = [c for c in GROUPS[group][0] if c in values]
        if not members:
            continue
        print(f"\n{group}:")
        if refs:
            shown = 0
            for ch in members:
                rv = ref_values(refs, ch)
                f = flags(values[ch], rv, args.tolerance)
                if f or args.all:
                    shown += 1
                    print(f"  {ch}  {fmt(values[ch])}  {ref_range(rv)}  {'+'.join(f)}")
            if not shown:
                print("  nothing outside the references' range")
        elif args.all:
            for ch in members:
                print(f"  {ch}  {fmt(values[ch])}")
        else:
            dense = sorted(members, key=lambda c: -values[c][0])
            knots = sorted(members, key=lambda c: -values[c][1])
            print(
                "  densest:   "
                + "  ".join(f"{c} {values[c][0]:.2f}" for c in dense[:6])
            )
            print(
                "  knottiest: "
                + "  ".join(f"{c} {values[c][1]:.2f}" for c in knots[:6])
            )

    if args.json:
        data = {"font": values, "refs": dict(zip(args.ref, refs))}
        if before is not None:
            data["before"] = before
        with open(args.json, "w") as f:
            json.dump(data, f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
