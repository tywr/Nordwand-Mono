from math import cos, sin, radians
from nordwand_mono.glyphs import Glyph
from nordwand_mono.draw.polygon import draw_polygon


class AsteriskGlyph(Glyph):
    name = "asterisk"
    unicode = "0x2A"
    offset = 0
    width_ratio = 1.31
    stroke_x_ratio = 1.2
    stroke_x_dampening = 0.7
    # Width of the bars at the center, relative to their ends
    taper = 0.36

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset, height="x_height", width_ratio=self.width_ratio
        )
        s, _ = self.get_strokes(dc)
        ymid = dc.math
        half, t = b.width / 2, self.taper * s
        # Bars through the center, s wide at the ends and t at the center
        bar = [(-half, -s / 2), (0, -t / 2), (half, -s / 2)]
        bar += [(half, s / 2), (0, t / 2), (-half, s / 2)]
        for angle in (30, -30, 90):
            c, sn = cos(radians(angle)), sin(radians(angle))
            draw_polygon(
                pen,
                points=[(b.xmid + x * c - y * sn, ymid + x * sn + y * c) for x, y in bar],
            )
