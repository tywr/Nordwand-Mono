from nordwand_mono.glyphs import Glyph
from nordwand_mono.draw.polygon import draw_polygon


def draw_tapered_bar(pen, x, s, y1, y2, taper):
    """Vertical bar centered on x, s wide at the top y2, narrowing to
    taper * s at the bottom y1."""
    sb = taper * s
    draw_polygon(
        pen,
        points=[(x - sb / 2, y1), (x + sb / 2, y1), (x + s / 2, y2), (x - s / 2, y2)],
    )


class QuotationMarkGlyph(Glyph):
    name = "quotation_mark"
    unicode = "0x22"
    offset = 0
    width_ratio = 1
    height_ratio = 0.6
    taper = 0.8
    gap = 0.3
    stroke_x_ratio = 1.15
    stroke_x_dampening = 0.7

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset, height="x_height", width_ratio=self.width_ratio
        )
        h = self.height_ratio * b.height
        s, _ = self.get_strokes(dc)
        g = self.gap * b.width - s / 2
        xm1 = b.xmid - g / 2 - dc.stroke_x / 2
        xm2 = b.xmid + g / 2 + dc.stroke_x / 2

        draw_tapered_bar(pen, xm1, s, dc.ascent - h, dc.ascent, self.taper)
        draw_tapered_bar(pen, xm2, s, dc.ascent - h, dc.ascent, self.taper)
