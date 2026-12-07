from nordwand_mono.glyphs import LigatureGlyph
from nordwand_mono.draw.chevron import draw_bar_to_chevrons
from nordwand_mono.glyphs.special.greater_than_sign import GreaterThenSignGlyph
from nordwand_mono.glyphs.special.equals_sign import EqualsSignGlyph


class RightArrowGlyph(LigatureGlyph):
    """Ligature glyph for =>"""

    name = "double_right_arrow_liga"
    components = ["equals_sign", "greater_than_sign"]
    feature_tags = ("liga", "ss02")
    number_characters = 2
    joinable = True
    side_offset = 0.05
    head_class = GreaterThenSignGlyph

    def draw(self, pen, dc, join_left=False):
        # Bars spaced and stroked like the `=` sign, stretched up to the head
        # of the > sign, in the second cell, short of it by a gap as in ->
        equals = EqualsSignGlyph()
        s = equals.horizontal_bar_stroke(dc)
        x1 = self.side_offset * dc.window_width
        if join_left:
            # Start where the junction of the `=` before ends
            x1 = s * dc.ligature_junction_width / 2
        head = self.head_class().draw_head(pen, dc, dc.window_width)
        for yc in equals.horizontal_bar_heights(dc):
            draw_bar_to_chevrons(
                pen, yc - s / 2, yc + s / 2, dc.math, x1, head, dc.ligature_arrow_gap
            )
