from math import sqrt
from nordwand_mono.glyphs.accents import Accent


K_CIRCLE = 4 * (sqrt(2) - 1) / 3


def _draw_circle(pen, cx, cy, r, clockwise=False):
    k = K_CIRCLE * r
    pen.moveTo((cx + r, cy))
    if clockwise:
        pen.curveTo((cx + r, cy - k), (cx + k, cy - r), (cx, cy - r))
        pen.curveTo((cx - k, cy - r), (cx - r, cy - k), (cx - r, cy))
        pen.curveTo((cx - r, cy + k), (cx - k, cy + r), (cx, cy + r))
        pen.curveTo((cx + k, cy + r), (cx + r, cy + k), (cx + r, cy))
    else:
        pen.curveTo((cx + r, cy + k), (cx + k, cy + r), (cx, cy + r))
        pen.curveTo((cx - k, cy + r), (cx - r, cy + k), (cx - r, cy))
        pen.curveTo((cx - r, cy - k), (cx - k, cy - r), (cx, cy - r))
        pen.curveTo((cx + k, cy - r), (cx + r, cy - k), (cx + r, cy))
    pen.closePath()


class Ring(Accent):
    name = "ring"
    unicode = "0x2DA"
    width = 0.65
    stroke_x_ratio = 0.6
    stroke_x_dampening = 0.5
    vertical_offset = 0.01

    def draw_at(self, pen, dc, x, y):
        vo = self.vertical_offset * dc.x_height
        s, _ = self.get_strokes(dc)
        r_outer = dc.accent_width * self.width / 2
        r_inner = r_outer - s
        _draw_circle(pen, x, y + vo, r_outer, clockwise=False)
        _draw_circle(pen, x, y + vo, r_inner, clockwise=True)
