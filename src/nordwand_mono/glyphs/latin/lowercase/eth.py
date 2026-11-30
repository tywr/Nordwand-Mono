from math import cos, sin, pi, degrees
from fontTools.misc.transform import Transform
from fontTools.pens.transformPen import TransformPen
from nordwand_mono.glyphs.numbers.six import SixGlyph
from nordwand_mono.draw.rect import draw_rect


class LowercaseEthGlyph(SixGlyph):
    """The 6 turned to the left"""

    name = "lowercase_eth"
    unicode = "0xF0"
    offset = 0
    cap_x = 0.85
    crossbar_offset = 0.2
    crossbar_stroke_dampening = 0.6
    crossbar_stroke_ratio = 0.7
    crossbar_width = 0.6
    angle = None

    def body(self, dc):
        return dc.body_bounds(
            offset=self.offset,
            height="ascent",
            overshoot_bottom=True,
            overshoot_left=True,
            overshoot_right=True,
            width_ratio=self.width_ratio,
        )

    def draw(self, pen, dc):
        # The rotation mirrors the offset around the middle of the cell, so
        # draw the 6 on the other side
        offset = self.offset
        self.offset = -offset
        try:
            rotate = Transform(-1, 0, 0, 1, dc.window_width, 0)
            super().draw(TransformPen(pen, rotate), dc)
        finally:
            self.offset = offset

        # Fetch the drawing context
        b = self.body(dc)
        s = (
            self.get_thinned_stroke(dc, coefficient=self.crossbar_stroke_dampening)
            * self.crossbar_stroke_ratio
        )
        # Mirror the xc-value
        xt, yt = b.x1 + (b.x2 - self.xc), b.y2
        delta, theta = self.delta, self.theta

        r = self.crossbar_offset * b.height
        w = self.crossbar_width * b.width

        xs = xt + delta / 2 + r * cos(theta)
        ys = yt - r * sin(theta)

        if self.angle:
            alpha = self.angle
        else:
            alpha = degrees(pi/2 - theta)
        draw_rect(
            pen,
            xs - w / 2,
            ys + s / 2,
            xs + w / 2,
            ys - s / 2,
            rotate=alpha,
        )
