from math import radians, tan

from nordwand_mono.glyphs import Glyph
from nordwand_mono.draw.polygon import draw_polygon


class PrimeGlyph(Glyph):
    """Minutes and feet: a wedge hanging from the ascent, leaning right and
    thinning towards its foot. As tall as the apostrophe."""

    name = "prime"
    unicode = "0x2032"
    offset = 0
    width_ratio = 1
    height_ratio = 0.66
    gap = 0.2
    angle = 12
    foot_ratio = 0.8
    count = 1
    stroke_x_ratio = {400: 1.2, 700: 1.078}

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset, height="x_height", width_ratio=self.width_ratio
        )
        h = self.height_ratio * b.height
        s, _ = self.get_strokes(dc)
        sf = self.foot_ratio * s
        lean = h * tan(radians(self.angle))
        # Spaced like the bars of `"` when there are several
        step = self.gap * b.width + s
        first = b.xmid - (self.count - 1) * step / 2
        for i in range(self.count):
            x = first + i * step
            xt, xb = x + lean / 2, x - lean / 2
            draw_polygon(
                pen,
                [
                    (xb - sf / 2, dc.ascent - h),
                    (xb + sf / 2, dc.ascent - h),
                    (xt + s / 2, dc.ascent),
                    (xt - s / 2, dc.ascent),
                ],
            )


class DoublePrimeGlyph(PrimeGlyph):
    """Seconds and inches."""

    name = "double_prime"
    unicode = "0x2033"
    count = 2
    gap = 0.2

class TriplePrimeGlyph(PrimeGlyph):
    """Seconds and inches."""

    name = "triple_prime"
    unicode = "0x2034"
    count = 3
    stroke_x_ratio = {400: 1.2, 700: 0.859}
    gap = 0.15
