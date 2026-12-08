from nordwand_mono.draw.rect import draw_rect
from nordwand_mono.draw.arch import draw_arch
from nordwand_mono.glyphs.lowercase import TailedLowercaseGlyph
from nordwand_mono.glyphs.lowercase.square import SquareLowercaseGlyph


class LowercaseY2Glyph(TailedLowercaseGlyph, SquareLowercaseGlyph):
    name = "lowercase_y_2"
    unicode = "0x79"
    default_italic = True
    offset = 0
    stroke_y_ratio = {400: 1.02, 700: 0.949}

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset,
            overshoot_bottom=True,
            width_ratio=self.width_ratio,
        )
        y1 = b.y1 + self.y1_offset * b.height
        yl = y1 + self.loop_ratio * b.height
        hx = b.hx * self.weighted(dc, "hx_ratio")
        hy = b.hy * self.weighted(dc, "hy_ratio")

        # Bottom arch, cut at top (only lower half drawn)
        draw_arch(
            pen,
            dc.stroke_x,
            self.weighted(dc, "stroke_y_ratio") * dc.stroke_y,
            b.x1,
            y1,
            b.x2,
            yl,
            hx,
            self.loop_ratio * hy,
            taper=self.taper * dc.taper,
            handle_shift=self.handle_shift,
            side="right",
            cut="top",
        )

        # Left stem — starts from arch midpoint
        draw_rect(pen, b.x1, (yl + y1) / 2, b.x1 + dc.stroke_x, dc.x_height)

        self.draw_tail(pen, dc, b)
