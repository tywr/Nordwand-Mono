from nordwand_mono.glyphs import Glyph
from nordwand_mono.glyphs.special.greater_than_sign import GreaterThenSignGlyph
from nordwand_mono.draw.chevron import draw_chevron


class LessThenSignGlyph(Glyph):
    name = "less_than_sign"
    unicode = "0x3C"
    offset = 0
    width_ratio = 1
    overlap = 0.6
    span = GreaterThenSignGlyph.span
    span_shift_coef = GreaterThenSignGlyph.span_shift_coef
    stroke_ratio = 1

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset, height="x_height", width_ratio=self.width_ratio
        )
        s, _ = self.get_strokes(dc)
        oh = self.span_shift_coef * max(0, s - dc.default_stroke)
        h = dc.parenthesis_length * self.span + oh
        draw_chevron(pen, s, b.x1, b.x2, dc.math, h)
