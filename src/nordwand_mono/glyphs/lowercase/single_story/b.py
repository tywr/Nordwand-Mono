from nordwand_mono.draw.arch import draw_arch
from nordwand_mono.draw.rect import draw_rect
from nordwand_mono.glyphs.lowercase.single_story import SingleStoryLowercaseGlyph


class LowercaseBGlyph(SingleStoryLowercaseGlyph):
    name = "lowercase_b"
    unicode = "0x62"
    offset = 10

    def draw(self, pen, dc, draw_stem=True):
        b = dc.body_bounds(
            width_ratio=self.width_ratio,
            offset=self.offset,
            overshoot_bottom=True,
            overshoot_top=True,
            overshoot_right=True,
        )
        bsx, bsy = (
            self.weighted(dc, "bowl_stroke_x_ratio") * dc.stroke_x,
            self.weighted(dc, "bowl_stroke_y_ratio") * dc.stroke_y,
        )
        hx, hy = self.hx_ratio * b.hx, self.hy_ratio * b.hy
        dx = bsx - dc.stroke_x
        draw_arch(
            pen,
            bsx,
            bsy,
            b.x1 - dx,
            b.y1,
            b.x2,
            b.y2,
            hx * (b.x2 + dx - b.x1) / b.width,
            hy,
            taper=dc.taper * self.taper,
            side="left",
        )

        if draw_stem:
            draw_rect(pen, b.x1, 0, b.x1 + dc.stroke_x, dc.ascent)
