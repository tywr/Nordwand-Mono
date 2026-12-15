from math import hypot

from nordwand_mono.draw.parallelogramm import (
    draw_parallelogramm_vertical,
    parallelogramm_delta,
)
from nordwand_mono.glyphs import ContextualLigatureGlyph
from nordwand_mono.glyphs.special.equals_sign import EqualsSignGlyph
from nordwand_mono.glyphs.special.greater_than_sign import GreaterThenSignGlyph


class LessThanOrEqualGlyph(ContextualLigatureGlyph):
    """Ligature glyph for <=: the chevron with a line parallel to its lower
    stroke underneath, all with vertical ends. Left alone next to < > or =, so `<==`, `<=>` and
    `<=<` keep their own ligatures or stay apart."""

    name = "less_than_or_equal_liga"
    components = ["less_than_sign", "equals_sign"]
    forbidden_neighbors = ["less_than_sign", "greater_than_sign", "equals_sign"]
    feature_tags = ("dlig", "ss10")
    number_characters = 2
    points_right = False
    chevron_width_ratio = 1.1
    span_ratio = 1.1
    gap_ratio = 1

    def draw(self, pen, dc):
        sign = GreaterThenSignGlyph()
        eq = EqualsSignGlyph()
        w = dc.window_width
        s, _ = sign.get_strokes(dc)
        h = dc.parenthesis_length * sign.weighted(dc, "span") * self.span_ratio
        cw = self.chevron_width_ratio * w
        x_left, x_right = w - cw / 2, w + cw / 2
        x_tip, x_back = (x_right, x_left) if self.points_right else (x_left, x_right)

        # Vertical ends: the section is solved with the span it adds itself
        delta = 0
        for _ in range(3):
            delta = parallelogramm_delta(s, 0, 0, h / 2 + delta / 2, cw)

        # Gap of the `=` bars, measured perpendicular to the lower stroke:
        # as a vertical offset, it grows with the stroke's slant
        y_top, y_bottom = eq.horizontal_bar_heights(dc)
        g = self.gap_ratio * (y_top - y_bottom)
        d = g * hypot(cw, h / 2 - delta / 2) / cw
        y = dc.math + d / 2

        for yt, yb in ((y, y + h / 2), (y, y - h / 2), (y - d, y - d - h / 2)):
            draw_arm(pen, s, delta, x_tip, yt, x_back, yb)


def draw_arm(pen, stroke, delta, x_tip, yt, x_back, yb):
    """Band with vertical ends from the tip, its end centered on yt, to the
    back, its outer corner at yb."""
    up = yb > yt
    if x_back > x_tip:
        direction = "top-right" if up else "bottom-right"
        args = (x_tip, yt - delta / 2 if up else yt + delta / 2, x_back, yb)
    else:
        direction = "bottom-right" if up else "top-right"
        args = (x_back, yb, x_tip, yt - delta / 2 if up else yt + delta / 2)
    draw_parallelogramm_vertical(
        pen, stroke, *args, direction=direction, overwrite_section=delta
    )
