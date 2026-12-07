from nordwand_mono.glyphs.numbers import NumberGlyph
from nordwand_mono.draw.rect import draw_rect
from nordwand_mono.draw.parallelogramm import draw_parallelogramm


class SevenGlyph(NumberGlyph):
    name = "seven"
    unicode = "0x37"
    offset = 0
    offset_foot = {100: 0.204, 400: 0.15, 700: 0.105}
    width_ratio = 1.08
    stroke_x_ratio = 1.00
    stroke_y_ratio = 1.00
    stroke_x_dampening = 1
    stroke_y_dampening = 1

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset, height="cap", width_ratio=self.width_ratio, number=True
        )
        s, sy = self.get_strokes(dc)
        ox = self.weighted(dc, "offset_foot") * b.width

        # Top bar
        draw_rect(pen, b.x1, b.y2 - sy, b.x2, b.y2)

        # Diagonal stroke
        draw_parallelogramm(pen, s, b.x1 + ox, b.y1, b.x2, b.y2 - sy)
