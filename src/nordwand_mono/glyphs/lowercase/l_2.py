from nordwand_mono.glyphs import Glyph
from nordwand_mono.draw.rect import draw_rect


class LowercaseL2Glyph(Glyph):
    name = "lowercase_l_2"
    unicode = "0x6C"
    font_feature = {"cv03": 1, "ss01": 1}
    regular_only = True
    alternative_character_comment = "Only applies in regular font"
    offset = 16
    width_ratio = 1.00
    cap = 0.49
    rl_ratio = 0.5
    # Moves the dot of ŀ right, away from the stem (l_3 too)
    ldot_padding = 0.05

    def stem_center(self, dc):
        return dc.body_bounds(
            offset=self.offset, height="ascent", width_ratio=self.width_ratio
        ).xmid

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset, height="ascent", width_ratio=self.width_ratio
        )
        right_len = self.rl_ratio * b.width - dc.stroke_x / 2
        left_len = (1 - self.rl_ratio) * b.width - dc.stroke_x / 2

        # Stem
        draw_rect(pen, b.xmid - dc.stroke_x / 2, 0, b.xmid + dc.stroke_x / 2, dc.ascent)

        # Footer
        draw_rect(
            pen,
            b.xmid - left_len - dc.stroke_x / 2,
            0,
            b.xmid + right_len + dc.stroke_x / 2,
            dc.stroke_y,
        )
        # Left cap
        draw_rect(
            pen,
            b.xmid - b.width * self.cap,
            dc.ascent - dc.stroke_y,
            b.xmid,
            dc.ascent,
        )
