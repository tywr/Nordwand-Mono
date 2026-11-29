from nordwand_mono.glyphs import Glyph
from nordwand_mono.draw.rect import draw_rect


class DollarSignGlyph(Glyph):
    name = "dollar_sign"
    unicode = "0x24"
    offset = 0
    width_ratio = 1
    overflow_ratio = 0.2
    stroke_x_ratio = 0.8
    stroke_x_dampening = 0.8

    def draw_s(self, pen, dc):
        """The S the bars go through, overridable by projects reusing it."""
        from nordwand_mono.glyphs.uppercase.s import UppercaseSGlyph

        UppercaseSGlyph().draw(pen, dc)

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset, height="cap", width_ratio=self.width_ratio
        )
        sx, _ = self.get_strokes(dc)
        self.draw_s(pen, dc)

        dh = self.overflow_ratio * b.height
        draw_rect(
            pen,
            b.xmid - sx / 2,
            b.y2 - sx / 2,
            b.xmid + sx / 2,
            b.y2 + dh,
        )
        draw_rect(
            pen,
            b.xmid - sx / 2,
            b.y1 - dh,
            b.xmid + sx / 2,
            b.y1 + sx / 2,
        )
