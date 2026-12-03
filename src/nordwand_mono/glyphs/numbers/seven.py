from nordwand_mono.glyphs.numbers import NumberGlyph
from nordwand_mono.draw.rect import draw_rect
from nordwand_mono.draw.parallelogramm import draw_parallelogramm


class SevenGlyph(NumberGlyph):
    name = "seven"
    unicode = "0x37"
    offset = -10
    offset_foot = 0.22
    offset_coef = 0.4
    width_ratio = 0.97
    stroke_x_ratio = 1.00
    stroke_y_ratio = 1.00
    stroke_x_dampening = 1
    stroke_y_dampening = 1

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset, height="cap", width_ratio=self.width_ratio, number=True
        )
        s, sy = self.get_strokes(dc)
        xo = self.offset_coef * (dc.default_stroke - s)
        ox = self.offset_foot * b.width + xo

        # Top bar
        draw_rect(pen, b.x1, b.y2 - sy, b.x2, b.y2)

        # Diagonal stroke
        draw_parallelogramm(pen, s, b.x1 + ox, b.y1, b.x2, b.y2 - sy)
