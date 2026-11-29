from nordwand_mono.glyphs import Glyph
from nordwand_mono.draw.chevron import draw_chevron


class GreaterThenSignGlyph(Glyph):
    name = "greater_than_sign"
    unicode = "0x3E"
    offset = 0
    width_ratio = 1
    overlap = 0.6
    span = 0.50
    span_shift_coef = 0.5
    stroke_ratio = 1

    def draw_head(self, pen, dc, dx=0):
        """The chevron, moved right by dx, also drawn by the arrow ligatures
        so their heads match the sign. Returns its tip and back x, its height
        and the horizontal width of its strokes."""
        b = dc.body_bounds(
            offset=self.offset, height="x_height", width_ratio=self.width_ratio
        )
        s, _ = self.get_strokes(dc)
        oh = self.span_shift_coef * max(0, s - dc.default_stroke)
        h = dc.parenthesis_length * self.span + oh
        x_tip, x_back = b.x2 + dx, b.x1 + dx
        _, delta = draw_chevron(pen, s, x_tip, x_back, dc.math, h)
        return x_tip, x_back, h, delta

    def draw(self, pen, dc):
        self.draw_head(pen, dc)
