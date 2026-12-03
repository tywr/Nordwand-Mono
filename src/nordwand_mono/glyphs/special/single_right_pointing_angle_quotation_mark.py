from nordwand_mono.glyphs import Glyph
from nordwand_mono.draw.chevron import draw_chevron


class SingleRightPointingAngleQuotationMarkGlyph(Glyph):
    name = "single_right_pointing_angle_quotation_mark"
    unicode = "0x203A"
    offset = 28
    width_ratio = 0.55
    span = 0.8
    stroke_x_ratio = 1
    stroke_x_dampening = 0.8

    def chevrons(self, b):
        """(x_tip, x_back) of each chevron, given the body bounds."""
        return [(b.x2, b.x1)]

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset, height="x_height", width_ratio=self.width_ratio
        )
        h = dc.x_height * self.span
        s, _ = self.get_strokes(dc)
        for x_tip, x_back in self.chevrons(b):
            draw_chevron(pen, s, x_tip, x_back, dc.x_height / 2, h)
