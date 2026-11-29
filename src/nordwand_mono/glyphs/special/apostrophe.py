from nordwand_mono.glyphs import Glyph
from nordwand_mono.glyphs.special.quotation_mark import (
    QuotationMarkGlyph,
    draw_tapered_bar,
)


class ApostropheMarkGlyph(Glyph):
    name = "apostrophe"
    unicode = "0x27"
    offset = 0
    width_ratio = 1
    stroke_x_ratio = 1.15
    stroke_x_dampening = 0.8
    height_ratio = QuotationMarkGlyph.height_ratio
    taper = QuotationMarkGlyph.taper

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset, height="x_height", width_ratio=self.width_ratio
        )
        h = self.height_ratio * b.height
        s, _ = self.get_strokes(dc)
        draw_tapered_bar(pen, b.xmid, s, dc.ascent - h, dc.ascent, self.taper)
