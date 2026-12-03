#!/usr/bin/env python3
"""Visualize a single glyph (by slug name) or a text string."""

import math
import numpy as np
import argparse
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.path import Path
import pathops
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.transformPen import TransformPen
from fontTools.misc.transform import Transform

from nordwand_mono.config import FontConfig as fc
from nordwand_mono.config import DrawConfig, WEIGHT_NAMES, weight_name
from nordwand_mono.glyphs import (
    Glyph,
    InfiniteLigatureForm,
    JoinedLigatureForm,
    LigatureGlyph,
)
from nordwand_mono.generate_font import (
    discover_glyphs,
    select_style_glyphs,
    italicize_path,
)


def _italic_transform():
    """Horizontal shear matching generate_font.skew_path (without the fit
    into the cell of italicize_path)."""
    s = math.tan(math.radians(fc.italic_angle))
    return Transform(1, 0, s, 1, -s * (fc.window_ascent + fc.window_descent) / 2, 0)


def recording_to_mpl_path(recording):
    """Convert RecordingPen operations to a matplotlib Path."""
    verts = []
    codes = []
    for op, args in recording.value:
        if op == "moveTo":
            verts.append(args[0])
            codes.append(Path.MOVETO)
        elif op == "lineTo":
            verts.append(args[0])
            codes.append(Path.LINETO)
        elif op == "curveTo":
            for pt in args:
                verts.append(pt)
            codes.extend([Path.CURVE4, Path.CURVE4, Path.CURVE4])
        elif op == "closePath":
            verts.append(verts[-len(verts) + codes.index(Path.MOVETO)])
            codes.append(Path.CLOSEPOLY)
    return Path(verts, codes)


def plot_control_points(ax, recording, on_color="#2ecc71", off_color="#e74c3c"):
    """Plot on-curve points and off-curve control points with connecting lines."""
    for op, args in recording.value:
        if op == "moveTo":
            ax.plot(*args[0], "o", color=on_color, markersize=5, zorder=5)
        elif op == "lineTo":
            ax.plot(*args[0], "o", color=on_color, markersize=5, zorder=5)
        elif op == "curveTo":
            cp1, cp2, pt = args
            ax.plot(*cp1, "x", color=off_color, markersize=6, zorder=5)
            ax.plot(*cp2, "x", color=off_color, markersize=6, zorder=5)
            ax.plot(*pt, "o", color=on_color, markersize=5, zorder=5)
            ax.plot(
                [cp1[0], cp2[0]],
                [cp1[1], cp2[1]],
                "-",
                color=off_color,
                linewidth=0.5,
                alpha=0.5,
                zorder=4,
            )


def _recording_x_bounds(recording):
    """Return (x_min, x_max) over all points (incl. control points) of a recording."""
    xs = [pt[0] for op, args in recording.value for pt in args]
    return (min(xs), max(xs)) if xs else (0, 0)


def load_reference(font_path, char):
    """Record a reference font's glyph for `char`.

    Returns (recording, x_height, advance) in the reference font's own units.
    Components are decomposed and quadratic (TTF) curves are converted to cubic,
    so the recording always contains only moveTo/lineTo/curveTo — matching the
    project's cubic glyphs — and works for both .otf and .ttf. The glyph keeps
    its real position, so its side bearings are preserved.
    """
    from fontTools.ttLib import TTFont
    from fontTools.pens.boundsPen import BoundsPen
    from fontTools.pens.recordingPen import DecomposingRecordingPen
    from fontTools.pens.qu2cuPen import Qu2CuPen

    font = TTFont(font_path)
    cmap = font.getBestCmap()
    glyph_set = font.getGlyphSet()
    if ord(char) not in cmap:
        raise SystemExit(f"Reference font {font_path!r} has no glyph for {char!r}")

    name = cmap[ord(char)]
    # Decompose composite glyphs, then convert any quadratic curves to cubic.
    decomposed = DecomposingRecordingPen(glyph_set)
    glyph_set[name].draw(decomposed)
    rec = RecordingPen()
    decomposed.replay(Qu2CuPen(rec, max_err=1.0, all_cubic=True))
    advance = font["hmtx"][name][0]

    # x-height: prefer OS/2 sxHeight, else measure 'x', else this glyph's height.
    x_height = getattr(font.get("OS/2"), "sxHeight", 0) or 0
    if not x_height and ord("x") in cmap:
        bp = BoundsPen(glyph_set)
        glyph_set[cmap[ord("x")]].draw(bp)
        if bp.bounds:
            x_height = bp.bounds[3] - bp.bounds[1]
    if not x_height:
        bp = BoundsPen(glyph_set)
        glyph_set[name].draw(bp)
        x_height = (bp.bounds[3] - bp.bounds[1]) if bp.bounds else fc.x_height

    font.close()
    return rec, x_height, advance


def overlay_reference(ax, font_path, char, show_controls, rescale=False):
    """Overlay a reference glyph kept at the pen origin.

    With ``rescale`` the glyph is scaled so its advance matches the project's
    cell width (fc.window_width); the same factor is applied vertically so the
    glyph's proportions are preserved. Otherwise it is scaled to fc.x_height.
    Origin-aligned (not centered) so the reference's own side bearings and
    advance line up against the project glyph's. Returns the scaled advance.
    """
    ref_rec, ref_xh, ref_adv = load_reference(font_path, char)
    # scale about (0, 0): baseline + origin preserved. A single uniform factor
    # keeps the reference's proportions in both axes.
    if rescale:
        scale = fc.window_width / ref_adv
    else:
        scale = fc.x_height / ref_xh

    out = RecordingPen()
    ref_rec.replay(TransformPen(out, Transform(scale, 0, 0, scale, 0, 0)))

    path = recording_to_mpl_path(out)
    patch = mpatches.PathPatch(
        path,
        facecolor="none",
        edgecolor="#111",
        linewidth=1.5,
        linestyle="--",
        alpha=0.9,
    )
    ax.add_patch(patch)
    if show_controls:
        plot_control_points(ax, out, on_color="#2980b9", off_color="#e67e22")

    scaled_adv = scale * ref_adv
    ax.axvline(scaled_adv, color="#111", linewidth=1.2, linestyle="--", alpha=0.7)
    ax.text(
        scaled_adv, fc.window_descent, " ref adv", fontsize=7, color="#111", va="bottom"
    )

    basis = f"cell width={fc.window_width}" if rescale else f"x-height={fc.x_height}"
    lo, hi = _recording_x_bounds(out)
    print(
        f"Reference '{char}' from {font_path}: scale={scale:.3f}; "
        f"advance={scaled_adv:.0f}, LSB={lo:.0f}, RSB={scaled_adv - hi:.0f} "
        f"(scaled to project {basis})"
    )
    return scaled_adv


COLORS = ["#222222", "#e74c3c", "#3498db", "#2ecc71", "#e67e22", "#9b59b6", "#1abc9c"]


def _flatten_bezier(p0, p1, p2, p3, n=16):
    """Sample a cubic bezier into n line segments."""
    pts = []
    for i in range(1, n + 1):
        t = i / n
        u = 1 - t
        x = u**3 * p0[0] + 3 * u**2 * t * p1[0] + 3 * u * t**2 * p2[0] + t**3 * p3[0]
        y = u**3 * p0[1] + 3 * u**2 * t * p1[1] + 3 * u * t**2 * p2[1] + t**3 * p3[1]
        pts.append((x, y))
    return pts


def compute_optical_center(recording):
    """Compute area-weighted centroid from RecordingPen operations."""
    contours = []
    current = []
    for op, args in recording.value:
        if op == "moveTo":
            current = [args[0]]
        elif op == "lineTo":
            current.append(args[0])
        elif op == "curveTo":
            prev = current[-1]
            current.extend(_flatten_bezier(prev, args[0], args[1], args[2]))
        elif op == "closePath":
            if current:
                contours.append(current)
                current = []

    total_area = 0
    cx_sum = 0
    cy_sum = 0
    for pts in contours:
        n = len(pts)
        a = 0
        sx = 0
        sy = 0
        for i in range(n):
            j = (i + 1) % n
            cross = pts[i][0] * pts[j][1] - pts[j][0] * pts[i][1]
            a += cross
            sx += (pts[i][0] + pts[j][0]) * cross
            sy += (pts[i][1] + pts[j][1]) * cross
        a *= 0.5
        if abs(a) < 1e-6:
            continue
        sx /= 6 * a
        sy /= 6 * a
        total_area += a
        cx_sum += sx * a
        cy_sum += sy * a

    if abs(total_area) < 1e-6:
        return None
    return cx_sum / total_area, cy_sum / total_area


def _generated_only_glyph(slug_name):
    """The `generated_only` glyph named `slug_name` (e.g. an accent only used
    inside composed glyphs), which discover_glyphs leaves out."""

    def walk(cls):
        for sub in cls.__subclasses__():
            yield sub
            yield from walk(sub)

    for cls in walk(Glyph):
        if (
            getattr(cls, "generated_only", False)
            and getattr(cls, "name", None) == slug_name
        ):
            return cls()
    return None


def find_glyph(slug_name, all_glyphs):
    for g in all_glyphs:
        if g.name == slug_name:
            return g
    g = _generated_only_glyph(slug_name)
    if g is not None:
        return g
    raise SystemExit(f"No glyph found with name '{slug_name}'")


def visualize_glyph(
    slug_name,
    show_controls=False,
    show_optical_center=False,
    configs=None,
    labels=None,
    italic=False,
    ref_font=None,
    ref_char=None,
    ref_rescale=False,
):
    if configs is None:
        configs = [DrawConfig()]

    all_glyphs = discover_glyphs()
    glyph_inst = find_glyph(slug_name, all_glyphs)

    if italic and glyph_inst.unicode:
        code = int(glyph_inst.unicode, 16)
        for g in all_glyphs:
            if g.unicode and int(g.unicode, 16) == code and g.default_italic:
                glyph_inst = g
                break
    draw_fn = glyph_inst.draw
    n_chars = glyph_inst.number_characters
    total_width = fc.window_width * n_chars

    fig, ax = plt.subplots(1, 1, figsize=(3 + 3 * n_chars, 8))

    italic_t = _italic_transform() if italic else None

    def record(dc):
        rec = RecordingPen()
        target = TransformPen(rec, italic_t) if italic_t else rec
        draw_fn(target, dc=dc)
        return rec

    for i, dc in enumerate(configs):
        rec = record(dc)
        path = recording_to_mpl_path(rec)
        color = COLORS[i % len(COLORS)]
        label = labels[i] if labels else None
        patch = mpatches.PathPatch(
            path, facecolor=color, edgecolor="none", alpha=0.7, label=label
        )
        ax.add_patch(patch)

        if show_controls:
            plot_control_points(ax, rec)

    if labels and len(configs) > 1:
        ax.legend(loc="upper right")

    ref_advance = None
    if ref_font:
        char = ref_char
        if char is None:
            if not glyph_inst.unicode:
                raise SystemExit(f"Glyph '{slug_name}' has no unicode; pass --ref-char")
            char = chr(int(glyph_inst.unicode, 16))
        ref_advance = overlay_reference(
            ax, ref_font, char, show_controls, rescale=ref_rescale
        )

    if show_optical_center:
        rec = record(configs[0])
        center = compute_optical_center(rec)
        if center:
            ax.plot(
                *center,
                "+",
                color="#e74c3c",
                markersize=20,
                markeredgewidth=3,
                zorder=10,
            )
            ax.annotate(
                f"({center[0]:.0f}, {center[1]:.0f})",
                xy=center,
                xytext=(12, -12),
                textcoords="offset points",
                fontsize=9,
                color="#e74c3c",
                fontweight="bold",
            )

    for y, label, color in [
        (0, "baseline", "#e74c3c"),
        (fc.x_height, "x-height", "#3498db"),
        (fc.cap, "cap", "#2ecc71"),
        (fc.descent, "descent", "#e67e22"),
        (fc.ascent, "ascent", "#9b59b6"),
    ]:
        ax.axhline(y, color=color, linewidth=0.5, linestyle="--", alpha=0.6)
        ax.text(total_width + 10, y, label, fontsize=7, color=color, va="center")

    ax.axvline(0, color="#555", linewidth=1.5, linestyle="-")
    ax.axvline(total_width, color="#555", linewidth=1.5, linestyle="-")
    for i in range(1, n_chars):
        ax.axvline(i * fc.window_width, color="#555", linewidth=0.8, linestyle=":")
    ax.axhline(fc.window_descent, color="#555", linewidth=1.5, linestyle="-")
    ax.axhline(fc.window_ascent, color="#555", linewidth=1.5, linestyle="-")

    ax.set_xlim(-50, max(total_width, ref_advance or 0) + 80)
    ax.set_ylim(fc.window_descent - 50, fc.window_ascent + 50)
    ax.set_aspect("equal")
    ax.set_title(f"'{slug_name}'", fontsize=16)
    plt.tight_layout()
    plt.show()


def ink_density(paths, x1, x2, y1, y2, sigma, step=5):
    """Ink coverage of the paths on a grid of `step` units, blurred by a
    gaussian of `sigma` units: about the grey seen at reading distance, 1 where
    all is ink."""
    xs = np.arange(x1, x2, step)
    ys = np.arange(y1, y2, step)
    grid = np.stack(np.meshgrid(xs, ys), axis=-1).reshape(-1, 2)
    # Even-odd over every contour, as contains_points fills the counters
    ink = np.zeros(len(grid), dtype=bool)
    for path in paths:
        for polygon in path.to_polygons(closed_only=False):
            ink ^= Path(polygon).contains_points(grid)
    ink = ink.reshape(len(ys), len(xs)).astype(float)
    # Separable gaussian, on both axes
    r = np.arange(-3 * sigma, 3 * sigma + step, step)
    kernel = np.exp(-(r**2) / (2 * sigma**2))
    kernel /= kernel.sum()
    for axis in (0, 1):
        ink = np.apply_along_axis(np.convolve, axis, ink, kernel, mode="same")
    return ink


def glyph_path(glyph, dc, italic, x=0):
    """The glyph's outline as a matplotlib Path, shifted by x."""
    raw_path = pathops.Path()
    glyph.draw(pathops.PathPen(raw_path), dc=dc)
    simplified = pathops.simplify(raw_path, clockwise=False, keep_starting_points=True)
    if italic and glyph.italic_skew:
        simplified = italicize_path(
            simplified, fc.window_width * glyph.number_characters
        )
    rec = RecordingPen()
    simplified.draw(TransformPen(rec, (1, 0, 0, 1, x, 0)))
    return recording_to_mpl_path(rec)


def visualize_text(
    text,
    point_size=None,
    guides=False,
    dc=None,
    italic=False,
    variants=None,
    heatmap=None,
    heatmap_ref="t",
):
    if dc is None:
        dc = DrawConfig()
    variants = variants or {}
    all_glyphs = discover_glyphs()

    active_glyphs, _ = select_style_glyphs(all_glyphs, italic)

    glyph_map = {}
    for g in active_glyphs:
        if g.unicode and not g.font_feature:
            char = chr(int(g.unicode, 16))
            glyph_map[char] = g
    # Any of its features activates an alternate, like in the font. Alternates
    # of an alternate last, applying only over that alternate
    for g in sorted(active_glyphs, key=lambda g: g.alternate_of is not None):
        if (
            g.unicode
            and g.font_feature
            and any(variants.get(k) == v for k, v in g.font_feature.items())
        ):
            char = chr(int(g.unicode, 16))
            if g.alternate_of is None or glyph_map[char].name == g.alternate_of:
                glyph_map[char] = g

    ligature_map = {}
    for g in active_glyphs:
        if not isinstance(g, LigatureGlyph):
            continue
        seq = ""
        for comp_name in g.components:
            for og in active_glyphs:
                if og.name == comp_name and og.unicode and not og.font_feature:
                    seq += chr(int(og.unicode, 16))
                    break
        if len(seq) == len(g.components):
            ligature_map[seq] = g
    ligatures = sorted(ligature_map.keys(), key=len, reverse=True)
    joined_map = {
        g.source_name: g for g in active_glyphs if isinstance(g, JoinedLigatureForm)
    }

    infinite_ligature_map = {}
    glyphs_by_name = {g.name: g for g in active_glyphs}
    for g in active_glyphs:
        if not isinstance(g, InfiniteLigatureForm):
            continue
        source = glyphs_by_name[g.source_name]
        char = chr(int(source.unicode, 16))
        infinite_ligature_map.setdefault(char, {})[g.position] = g

    fig, ax = plt.subplots(1, 1, figsize=(max(6, len(text) * 1.5), 4), dpi=200)

    cursor_x = 0
    paths = []
    i = 0
    while i < len(text):
        glyph = None
        consumed = 1
        for seq in ligatures:
            if text[i : i + len(seq)] == seq:
                glyph = ligature_map[seq]
                consumed = len(seq)
                # After a run of its first character, e.g. `--->`
                if i > 0 and text[i - 1] == seq[0] and glyph.name in joined_map:
                    glyph = joined_map[glyph.name]
                break

        ch = text[i]
        if glyph is None and ch in infinite_ligature_map:
            joins_left = i > 0 and text[i - 1] == ch
            joins_right = i + 1 < len(text) and text[i + 1] == ch
            if joins_left or joins_right:
                position = (
                    "middle"
                    if joins_left and joins_right
                    else "end"
                    if joins_left
                    else "start"
                )
                glyph = infinite_ligature_map[ch][position]

        if glyph is None:
            if ch == " ":
                cursor_x += fc.window_width
                i += 1
                continue
            glyph = glyph_map.get(ch)
            if glyph is None:
                cursor_x += fc.window_width
                i += 1
                continue

        path = glyph_path(glyph, dc, italic, cursor_x)
        paths.append(path)
        # Faded under the heatmap, to keep the shapes readable
        color = "#bbbbbb" if heatmap else "#222222"
        ax.add_patch(mpatches.PathPatch(path, facecolor=color, edgecolor="none"))

        cursor_x += fc.window_width * glyph.number_characters
        i += consumed

    if heatmap:
        y1, y2 = fc.window_descent - 50, fc.window_ascent + 50
        extent = (-50, cursor_x + 80, y1, y2)
        density = ink_density(paths, *extent, sigma=heatmap)
        # Baseline: a density, or the darkest grey of a reference glyph (the
        # junction of the `n` by default), so only what is darker shows
        try:
            baseline = float(heatmap_ref)
        except ValueError:
            ref = glyph_path(glyph_map[heatmap_ref], dc, italic)
            baseline = ink_density(
                [ref], -50, fc.window_width + 50, y1, y2, heatmap
            ).max()
        im = ax.imshow(
            np.ma.masked_less_equal(density, baseline),
            cmap="YlOrRd",
            origin="lower",
            extent=extent,
            vmin=baseline,
            vmax=1,
            zorder=2,
        )
        fig.colorbar(im, ax=ax, fraction=0.02, label="ink density")
        print(f"Baseline ({heatmap_ref}): {baseline:.3f}, max: {density.max():.3f}")

    if guides:
        for i in range(len(text) + 1):
            x = i * fc.window_width
            ax.axvline(x, color="#aaa", linewidth=0.5, linestyle=":")

        for y, label, color in [
            (0, "baseline", "#e74c3c"),
            (fc.x_height, "x-height", "#3498db"),
            (fc.ascent, "ascent", "#9b59b6"),
            (fc.descent, "descent", "#e67e22"),
        ]:
            ax.axhline(y, color=color, linewidth=0.5, linestyle="--", alpha=0.6)
            ax.text(cursor_x + 10, y, label, fontsize=7, color=color, va="center")

    ax.set_xlim(-50, cursor_x + 80)
    ax.set_ylim(fc.window_descent - 50, fc.window_ascent + 50)
    ax.set_aspect("equal")
    if point_size is not None:
        ax.set_title(f"{point_size}pt", fontsize=14)
    else:
        ax.set_title(text, fontsize=14)
    ax.set_axis_off()

    if point_size is not None:
        ipu = point_size / (72 * fc.units_per_em)

        def _apply_fixed_scale(event=None):
            fig_w, fig_h = fig.get_size_inches()
            ax_pos = ax.get_position()
            ax_w = fig_w * ax_pos.width
            ax_h = fig_h * ax_pos.height
            units_w = ax_w / ipu
            units_h = ax_h / ipu
            cx = cursor_x / 2
            cy = (fc.ascent + fc.descent) / 2
            ax.set_xlim(cx - units_w / 2, cx + units_w / 2)
            ax.set_ylim(cy - units_h / 2, cy + units_h / 2)
            fig.canvas.draw_idle()

        fig.canvas.mpl_connect("resize_event", _apply_fixed_scale)
        plt.tight_layout()
        _apply_fixed_scale()
    else:
        plt.tight_layout()

    plt.show()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Visualize a Kassiopea glyph (by slug name) or a text string"
    )
    parser.add_argument(
        "slug",
        nargs="?",
        help="Glyph slug name (e.g. lowercase_o). Ignored when -t is used.",
    )
    parser.add_argument(
        "-t", "--text", type=str, default=None, help="Render a text string"
    )
    parser.add_argument(
        "-c", action="store_true", help="Show bezier control points (construction)"
    )
    parser.add_argument("-o", action="store_true", help="Show optical center")
    parser.add_argument(
        "-s",
        type=str,
        default="regular",
        help=(
            "Comma-separated styles to overlay (e.g. 'regular,bold'): weight "
            "names (thin, light, regular, book, bold, ... or a name from the "
            "config), 'italic', or stroke widths. Text mode uses the first."
        ),
    )
    parser.add_argument("--pt", type=float, default=None, help="Point size (text mode)")
    parser.add_argument(
        "--guides", action="store_true", help="Show helper lines (text mode)"
    )
    parser.add_argument(
        "--heatmap",
        type=float,
        nargs="?",
        const=40,
        metavar="SIGMA",
        help="Show the ink density blurred over SIGMA units (default 40) "
        "instead of the glyphs, to find dark spots (text mode)",
    )
    parser.add_argument(
        "--heatmap-ref-value",
        default="t",
        metavar="CHAR|DENSITY",
        help="Heatmap baseline, shown only above it: the darkest density of "
        "this character (default 't', the darkest where its bar crosses the stem), or a density between 0 and 1",
    )
    parser.add_argument(
        "-v",
        "--variants",
        default="",
        help="Comma-separated features to enable in text mode (e.g. 'cv04=1,ss01')",
    )
    parser.add_argument(
        "--config",
        metavar="FILE.yml",
        help="YAML file whose values overwrite the default FontConfig values",
    )
    parser.add_argument(
        "--ref",
        metavar="FONT",
        help="Overlay a reference glyph from this font file (e.g. an SF Pro OTF), "
        "scaled to the project x-height and origin-aligned. Glyph mode only.",
    )
    parser.add_argument(
        "--ref-char",
        metavar="CHAR",
        help="Character to pull from --ref (default: the visualized glyph's own char)",
    )
    parser.add_argument(
        "--rescale",
        action="store_true",
        help="Scale the --ref glyph so its advance matches the project cell "
        "width (fc.window_width), scaling vertically by the same factor to "
        "preserve proportions, instead of matching x-height.",
    )
    args = parser.parse_args()

    if args.config:
        from nordwand_mono.config import load_config

        applied = load_config(args.config)
        print(f"Loaded config overrides from {args.config}: {applied}")

    WEIGHT_ALIASES = {name.lower(): w for w, name in WEIGHT_NAMES.items()}
    WEIGHT_ALIASES.update({weight_name(w).lower(): w for w in fc.weights})

    italic = False
    configs, labels = [], []
    for style in args.s.lower().split(","):
        style = style.strip()
        if style == "italic":
            configs.append(DrawConfig.for_italic())
            italic = True
        elif style in WEIGHT_ALIASES:
            w = WEIGHT_ALIASES[style]
            configs.append(DrawConfig() if w == 400 else DrawConfig.weight(w=w))
        elif style.isdigit():
            configs.append(DrawConfig(stroke_x=int(style), stroke_y=int(style) - 10))
        else:
            parser.error(f"Unknown style {style!r} in -s")
        labels.append(style)

    variants = {}
    for feature in filter(None, (f.strip() for f in args.variants.split(","))):
        tag, _, value = feature.partition("=")
        variants[tag.strip()] = int(value) if value else 1

    if args.text is not None:
        visualize_text(
            args.text,
            point_size=args.pt,
            guides=args.guides,
            dc=configs[0],
            italic=italic,
            variants=variants,
            heatmap=args.heatmap,
            heatmap_ref=args.heatmap_ref_value,
        )
    else:
        if not args.slug:
            parser.error("Provide a glyph slug name (e.g. lowercase_o) or use -t TEXT")
        visualize_glyph(
            args.slug,
            show_controls=args.c,
            show_optical_center=args.o,
            configs=configs,
            labels=labels,
            italic=italic,
            ref_font=args.ref,
            ref_char=args.ref_char,
            ref_rescale=args.rescale,
        )
