from fontTools.pens.basePen import NullPen
from nordwand_mono.draw.loop import draw_loop
from nordwand_mono.draw.rect import draw_rect
from nordwand_mono.glyphs.lowercase.square import SquareLowercaseGlyph


class MicroSignGlyph(SquareLowercaseGlyph):
    """u-like bowl between a left stem reaching the descender and a right stem.

    The bowl is one smooth bottom half: its inner curve is the one of a full
    loop between the stems, its outer curve that loop narrowed on both sides,
    so it thins to `taper` where it joins each stem.
    """

    name = "micro_sign"
    unicode = "0xB5"
    offset = 0

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset,
            overshoot_bottom=True,
            width_ratio=self.width_ratio,
        )
        sx, sy = dc.stroke_x, dc.stroke_y
        yl = b.y1 + self.loop_ratio * b.height

        st = self.taper * dc.taper * sx
        x1 = b.x1 + sx - st
        x2 = b.x2 - sx + st
        draw_loop(pen, st, sy, x1, b.y1, x2, yl, b.hx * (x2 - x1) / b.width, self.loop_ratio * b.hy, cut="top")

        # Left stem down to the descender, right stem from the baseline
        draw_rect(pen, b.x1, dc.descent, b.x1 + sx, dc.x_height)
        draw_rect(pen, b.x2 - sx, 0, b.x2, dc.x_height)
