from fontTools.pens.reverseContourPen import ReverseContourPen
from fontTools.pens.transformPen import TransformPen

from nordwand_mono.glyphs import LigatureGlyph
from nordwand_mono.glyphs.special.greater_than_sign import GreaterThenSignGlyph
from nordwand_mono.glyphs.special.hyphen_minus import HyphenMinusGlyph
from nordwand_mono.draw.chevron import draw_bar_to_chevrons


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
    feature_tags = ("liga", "ss02")
    number_characters = 3
    head_class = GreaterThenSignGlyph

    def draw(self, pen, dc):
        ymid = dc.math
        # The `-` stretched between both heads, short of them by a gap as in ->
        s = HyphenMinusGlyph().horizontal_bar_stroke(dc)
        left = draw_left_head(self.head_class, pen, dc)
        right = self.head_class().draw_head(pen, dc, 2 * dc.window_width)
        draw_bar_to_chevrons(
            pen, ymid - s / 2, ymid + s / 2, ymid, left, right, dc.ligature_arrow_gap
        )
