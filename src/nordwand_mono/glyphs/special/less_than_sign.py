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
    stroke_ratio = 1

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset, height="x_height", width_ratio=self.width_ratio
        )
        s, _ = self.get_strokes(dc)
        h = dc.parenthesis_length * self.weighted(dc, "span")
        draw_chevron(pen, s, b.x1, b.x2, dc.math, h)
