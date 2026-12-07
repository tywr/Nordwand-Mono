from math import cos, sin
from fontTools.misc.transform import Transform
from fontTools.pens.transformPen import TransformPen
from nordwand_mono.glyphs.numbers.six import SixGlyph
from nordwand_mono.draw.rect import draw_rect


class LowercaseEthGlyph(SixGlyph):
    """The 6 turned to the left"""

    name = "lowercase_eth"
    unicode = "0xF0"
    offset = 0
    cap_x = {100: 0.811, 400: 0.85, 700: 0.878}
    taper = 0.2
    crossbar_offset = 0.15
    crossbar_stroke_dampening = 0.6
    crossbar_stroke_ratio = 0.7
    crossbar_width = 0.7
    spine_k_ratio = 0.85
    stroke_ratio = 0.92
    stroke_dampening = 0.8
    angle = 22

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
        self.offset = -dc.weighted(offset)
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
        w = self.crossbar_width * b.width
        dx = self.crossbar_offset * b.height
        # The spine is in the frame of the 6: move from its outer edge to the
        # middle of the branch, then mirror like the 6
        xs, ys = self.spine.point(dx=self.spine.length - dx)
        xs += self.spine.stroke / 2 * cos(self.spine.theta)
        ys -= self.spine.stroke / 2 * sin(self.spine.theta)
        xs = dc.window_width - xs
        # Mirror the xc-value
        # xt, yt = b.x1 + (b.x2 - self.xc), b.y2
        #
        #
        # xs = xt + self.spine.delta / 2 + r * cos(self.spine.theta)
        # ys = yt - r * sin(self.spine.theta)
        #
        draw_rect(
            pen,
            xs - w / 2,
            ys + s / 2,
            xs + w / 2,
            ys - s / 2,
            rotate=self.angle,
        )
