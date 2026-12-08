from nordwand_mono.draw.arch import draw_arch
from nordwand_mono.draw.rect import draw_rect
from nordwand_mono.glyphs.lowercase.square import SquareLowercaseGlyph


class LowercaseNGlyph(SquareLowercaseGlyph):
    name = "lowercase_n"
    unicode = "0x6E"
    offset = 0

    def body(self, dc):
        return dc.body_bounds(
            offset=self.offset,
            overshoot_top=True,
            width_ratio=self.width_ratio,
            expand_factor=self.expand_factor,
        )

    def draw(self, pen, dc):
        b = self.body(dc)
        yl = b.y2 - self.loop_ratio * b.height
        hx = b.hx * self.weighted(dc, "hx_ratio")
        hy = b.hy * self.weighted(dc, "hy_ratio")

        # Top arch, cut at the bottom (only upper half drawn)
        draw_arch(
            pen,
            dc.stroke_x,
            self.weighted(dc, "stroke_y_ratio") * dc.stroke_y,
            b.x1,
            yl,
            b.x2,
            b.y2,
            hx,
            self.loop_ratio * hy,
            taper=self.taper * dc.taper,
            handle_shift=self.handle_shift,
            side="left",
            cut="bottom",
        )

        # Left stem
        draw_rect(pen, b.x1, 0, b.x1 + dc.stroke_x, dc.x_height)

        # Right stem — reaches up to the arch midpoint
        draw_rect(pen, b.x2 - dc.stroke_x, 0, b.x2, (b.y2 + yl) / 2)
