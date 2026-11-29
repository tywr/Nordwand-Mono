from nordwand_mono.glyphs import LigatureGlyph
from nordwand_mono.glyphs.special.greater_than_sign import GreaterThenSignGlyph
from nordwand_mono.glyphs.special.hyphen_minus import HyphenMinusGlyph
from nordwand_mono.draw.rect import draw_rect


class RightArrowGlyph(LigatureGlyph):
    """Ligature glyph for ->"""

    name = "right_arrow_liga"
    components = ["hyphen_minus", "greater_than_sign"]
    feature_tags = (
        "liga",
        "ss02",
    )
    number_characters = 2
    joinable = True
    # Notch where the two cells meet, like the junctions of `----` (dlig),
    # showing the ligature stands for two characters
    dent = True
    side_offset = 0.05
    gap = 0.0
    head_class = GreaterThenSignGlyph

    def draw(self, pen, dc, join_left=False):
        ymid = dc.math
        s = dc.stroke_x
        x1 = self.side_offset * dc.window_width
        hyphen = HyphenMinusGlyph()
        if join_left:
            # Start where the junction of the `-` before ends, as thick as it
            s = hyphen.horizontal_bar_stroke(dc)
            x1 = s * dc.ligature_junction_width / 2
        g = self.gap * dc.window_width
        # The head of the > sign, in the second cell
        x_tip, _, _, delta = self.head_class().draw_head(pen, dc, dc.window_width)
        x2 = x_tip - delta - g
        if not self.dent:
            draw_rect(pen, x1, ymid - s / 2, x2, ymid + s / 2)
            return
        w = dc.window_width
        jw = s * dc.ligature_junction_width
        d = s * dc.ligature_dent_stroke
        draw_rect(pen, x1, ymid - s / 2, w - jw / 2, ymid + s / 2)
        draw_rect(pen, w - jw / 2, ymid - d / 2, w + jw / 2, ymid + d / 2)
        draw_rect(pen, w + jw / 2, ymid - s / 2, x2, ymid + s / 2)
