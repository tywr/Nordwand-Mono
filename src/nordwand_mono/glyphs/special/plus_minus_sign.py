from nordwand_mono.glyphs import Glyph
from nordwand_mono.draw.rect import draw_rect


class PlusMinusSignGlyph(Glyph):
    name = "plus_minus_sign"
    unicode = "0xB1"
    offset = 0
    width_ratio = 1.2
    stroke_x_ratio = 0.92
    stroke_y_ratio = 1.06
    plus_y_offset = {400: 0.12, 700: 0.153}
    expand_factor = 0.5

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset, height="cap", width_ratio=self.width_ratio, expand_factor=self.expand_factor
        )
        sx, sy = self.get_strokes(dc)
        yp = self.weighted(dc, "plus_y_offset") * b.height

        draw_rect(pen, b.x1, dc.math + yp - sy / 2, b.x2, dc.math + yp + sy / 2)
        draw_rect(
            pen,
            b.xmid - sx / 2,
            dc.math + yp - b.width / 2,
            b.xmid + sx / 2,
            dc.math + yp + b.width / 2,
        )
        draw_rect(pen, b.x1, b.y1, b.x2, b.y1 + sy)
