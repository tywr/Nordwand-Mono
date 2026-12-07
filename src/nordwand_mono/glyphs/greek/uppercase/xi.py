from nordwand_mono.glyphs.uppercase import UppercaseGlyph
from nordwand_mono.draw.rect import draw_rect


class GreekUppercaseXiGlyph(UppercaseGlyph):
    name = "greek_uppercase_xi"
    unicode = "0x39E"
    offset = 0
    upper_bar_ratio = 1
    mid_bar_ratio = 0.85
    mid_ratio = 0.51
    width_ratio = 0.95

    def draw(self, pen, dc):
        b = dc.body_bounds(
            width_ratio=self.width_ratio,
            offset=self.offset,
            height="cap",
            uppercase=True,
        )
        sy = dc.stroke_y * self.weighted(dc, "stroke_y_ratio")
        ymid = self.mid_ratio * b.height
        lm = self.mid_bar_ratio * b.width

        # Top bar
        draw_rect(pen, b.x1, b.y2 - sy, b.x2, b.y2)

        # Middle bar
        draw_rect(
            pen,
            b.xmid - lm / 2,
            ymid - sy / 2,
            b.xmid + lm / 2,
            ymid + sy / 2,
        )

        # Bottom bar
        draw_rect(pen, b.x1, b.y1, b.x2, b.y1 + sy)
