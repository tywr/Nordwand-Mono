from nordwand_mono.glyphs import Glyph
from nordwand_mono.draw.polygon import draw_polygon


class CommaGlyph(Glyph):
    name = "comma"
    unicode = "0x2C"
    offset = 20
    width_ratio = 1
    height_ratio = 0.75
    top_offset = 0.23
    top_offset_shift_coefficient = 0.4
    foot_offset = 0.12
    ending_offset = 0.08
    taper = 0.15
    stroke_x_ratio = 1.5
    stroke_x_dampening = 0.7

    def points(self, dc):
        b = dc.body_bounds(
            offset=self.offset, height="x_height", width_ratio=self.width_ratio
        )
        sx, _ = self.get_strokes(dc)
        yo = self.top_offset_shift_coefficient * max(0, sx - dc.default_stroke)
        oy = self.top_offset * b.height + yo
        fx = self.foot_offset * b.width
        yd = dc.descent + self.ending_offset * b.height

        return [
            (b.xmid - sx / 2, oy),
            (b.xmid + sx / 2, oy),
            (b.xmid + self.taper * sx / 2 - fx, yd),
            (b.xmid - sx / 2 - fx, yd),
        ]

    def draw(self, pen, dc):
        draw_polygon(pen, points=self.points(dc))
