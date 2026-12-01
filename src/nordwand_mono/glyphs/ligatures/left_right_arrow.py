from fontTools.pens.reverseContourPen import ReverseContourPen
from fontTools.pens.transformPen import TransformPen

from nordwand_mono.glyphs import LigatureGlyph
from nordwand_mono.glyphs.special.greater_than_sign import GreaterThenSignGlyph
from nordwand_mono.draw.rect import draw_rect


def draw_left_head(head_class, pen, dc):
    """The head of the > sign turned to the left, in the first cell. Returns
    its tip, back, height and stroke width, as draw_head, in the cell."""
    w = dc.window_width
    mirror = TransformPen(ReverseContourPen(pen), (-1, 0, 0, 1, w, 0))
    x_tip, x_back, h, delta = head_class().draw_head(mirror, dc)
    return w - x_tip, w - x_back, h, delta


class LeftRightArrowGlyph(LigatureGlyph):
    """Ligature glyph for <->"""

    name = "left_right_arrow_liga"
    components = ["less_than_sign", "hyphen_minus", "greater_than_sign"]
    feature_tags = (
        "liga",
        "ss02",
    )
    number_characters = 3
    # Notches where the cells meet, as in ->
    dent = True
    head_class = GreaterThenSignGlyph

    def draw(self, pen, dc):
        w = dc.window_width
        ymid = dc.math
        s = dc.stroke_x
        x_tip, _, _, delta = draw_left_head(self.head_class, pen, dc)
        x1 = x_tip + delta
        x_tip, _, _, delta = self.head_class().draw_head(pen, dc, 2 * w)
        x2 = x_tip - delta
        if not self.dent:
            draw_rect(pen, x1, ymid - s / 2, x2, ymid + s / 2)
            return
        jw = s * dc.ligature_junction_width
        d = s * dc.ligature_dent_stroke
        ends = [x1, w - jw / 2, w + jw / 2, 2 * w - jw / 2, 2 * w + jw / 2, x2]
        for i, (xa, xb) in enumerate(zip(ends, ends[1:])):
            # Bars and notches in turn
            t = s if i % 2 == 0 else d
            draw_rect(pen, xa, ymid - t / 2, xb, ymid + t / 2)
