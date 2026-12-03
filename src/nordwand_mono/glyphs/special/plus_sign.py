from nordwand_mono.glyphs import Glyph
from nordwand_mono.draw.rect import draw_rect


class PlusSignGlyph(Glyph):
    name = "plus_sign"
    unicode = "0x2B"
    offset = 0
    width_ratio = 1.2
    side_offset = 0.05
    stroke_x_ratio = 0.92
    stroke_x_dampening = 0.8
    expand_factor = 0.5

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset,
            height="cap",
            width_ratio=self.width_ratio,
            expand_factor=self.expand_factor,
        )
        s, _ = self.get_strokes(dc)

        draw_rect(pen, b.x1, dc.math - s / 2, b.x2, dc.math + s / 2)
        draw_rect(
            pen,
            b.xmid - s / 2,
            dc.math - b.width / 2,
            b.xmid + s / 2,
            dc.math + b.width / 2,
        )
