from nordwand_mono.glyphs import LigatureGlyph
from nordwand_mono.draw.polygon import draw_polygon
from nordwand_mono.draw.rect import draw_rect
from nordwand_mono.glyphs.ligatures.left_right_arrow import draw_left_head
from nordwand_mono.glyphs.special.greater_than_sign import GreaterThenSignGlyph
from nordwand_mono.glyphs.special.equals_sign import EqualsSignGlyph


def chevron_middle(x_tip, x_back, h, delta, ymid, y):
    """Middle of the stroke of a chevron at height y, so a bar end stays
    inside the stroke whatever the chevron angle, as in =>. x_back is on
    the side of the bars."""
    t = abs(y - ymid) / (h / 2)
    sign = 1 if x_back < x_tip else -1
    return x_tip - sign * (t * (abs(x_tip - x_back) - delta) + delta / 2)


class DoubleLeftRightArrowGlyph(LigatureGlyph):
    """Ligature glyph for <=>. With dlig, its < also opens runs of =, as in
    <== or <===>, but never <= alone."""

    name = "double_left_right_arrow_liga"
    components = ["less_than_sign", "equals_sign", "greater_than_sign"]
    feature_tags = (
        "liga",
        "ss02",
    )
    number_characters = 3
    run_head = True
    # Notches where the cells meet, as in =>
    dent = True
    head_class = GreaterThenSignGlyph

    def draw_bars(self, pen, dc, left, right, ends):
        """Bars of the = between the chevron strokes `left` and `right`
        (tip, back, height, stroke width) or None, cut by notches at the
        cell boundaries `ends` (pairs of x), as in =>."""
        equals = EqualsSignGlyph()
        s = equals.horizontal_bar_stroke(dc)
        d = s * dc.ligature_dent_stroke
        ymid = dc.math
        for yc in equals.horizontal_bar_heights(dc):
            y1, y2 = yc - s / 2, yc + s / 2

            def x_at(head, y, x):
                return x if head is None else chevron_middle(*head, ymid, y)

            xs = [ends[0], *ends[1:-1], ends[-1]]
            for i, (xa, xb) in enumerate(zip(xs, xs[1:])):
                if i % 2:
                    draw_rect(pen, xa, yc - d / 2, xb, yc + d / 2)
                    continue
                first, last = i == 0, i == len(xs) - 2
                draw_polygon(
                    pen,
                    points=[
                        (x_at(left if first else None, y1, xa), y1),
                        (x_at(right if last else None, y1, xb), y1),
                        (x_at(right if last else None, y2, xb), y2),
                        (x_at(left if first else None, y2, xa), y2),
                    ],
                )

    def draw(self, pen, dc):
        w = dc.window_width
        s = EqualsSignGlyph().horizontal_bar_stroke(dc)
        jw = s * dc.ligature_junction_width
        left = draw_left_head(self.head_class, pen, dc)
        right = self.head_class().draw_head(pen, dc, 2 * w)
        ends = [left[0], right[0]]
        if self.dent:
            ends[1:1] = [w - jw / 2, w + jw / 2, 2 * w - jw / 2, 2 * w + jw / 2]
        self.draw_bars(pen, dc, left, right, ends)

    def draw_run_head(self, pen, dc):
        """The < opening a run of = joined to its right (dlig)."""
        w = dc.window_width
        s = EqualsSignGlyph().horizontal_bar_stroke(dc)
        jw = s * dc.ligature_junction_width
        left = draw_left_head(self.head_class, pen, dc)
        # Junction into the `=` after, as the joined `=` draw it
        self.draw_bars(pen, dc, left, None, [left[0], w - jw / 2, w + jw / 2])
