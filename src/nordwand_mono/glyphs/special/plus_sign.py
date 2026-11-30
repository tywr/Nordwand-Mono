from nordwand_mono.glyphs import Glyph
from nordwand_mono.draw.rect import draw_rect


class PlusSignGlyph(Glyph):
    name = "plus_sign"
    unicode = "0x2B"
    offset = 0
    width_ratio = 1
    side_offset = 0.05
    stroke_x_ratio = 0.92
    stroke_x_dampening = 0.7

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset, height="cap", width_ratio=self.width_ratio
        )
        s, _ = self.get_strokes(dc)
        so = self.side_offset * dc.window_width
        x1, x2 = so, dc.window_width - so
        w = (x2 - x1)

        draw_rect(pen, x1, dc.math - s / 2, x2, dc.math + s / 2)
        draw_rect(
            pen,
            b.xmid - s / 2,
            dc.math - w / 2,
            b.xmid + s / 2,
            dc.math + w / 2,
        )
