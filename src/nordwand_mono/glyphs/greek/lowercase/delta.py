from fontTools.misc.transform import Transform
from fontTools.pens.transformPen import TransformPen
from nordwand_mono.glyphs.numbers.six import SixGlyph
from nordwand_mono.draw.rect import draw_rect


class GreekLowercaseDeltaGlyph(SixGlyph):
    """Like the 6, mirrored: the stroke leaves the loop towards the top-left"""

    name = "greek_lowercase_delta"
    unicode = "0x3B4"
    offset = 0
    cap_x = {100: 0.861, 400: 0.9, 700: 0.928}
    bar_length = 0.8
    spine_k_ratio = 0.85
    stroke_ratio = {400: 0.92, 700: 0.852}
    angle = 22
    loop_ratio = 0.72

    def body(self, dc):
        return dc.body_bounds(
            offset=self.offset,
            height="ascent",
            height_offset=-dc.stroke_y,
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

        b = self.body(dc)
        w = self.bar_length * b.width
        xc = dc.window_width - self.spine.xc
        draw_rect(pen, xc, b.y2 + dc.stroke_y, xc + w, b.y2)
