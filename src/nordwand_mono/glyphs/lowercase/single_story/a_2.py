from nordwand_mono.draw.arch import draw_arch
from nordwand_mono.draw.rect import draw_rect
from nordwand_mono.glyphs.lowercase.single_story import SingleStoryLowercaseGlyph


class LowercaseA2Glyph(SingleStoryLowercaseGlyph):
    name = "lowercase_a_2"
    default_italic = True
    unicode = "0x61"
    offset = -13
    tail_length = 0.15
    width_ratio = 0.99

    def draw(self, pen, dc):
        b = dc.body_bounds(
            width_ratio=self.width_ratio,
            offset=self.offset,
            overshoot_bottom=True,
            overshoot_top=True,
            overshoot_left=True,
        )
        hx, hy = self.hx_ratio * b.hx, self.hy_ratio * b.hy
        bsx, bsy = (
            self.weighted(dc, "bowl_stroke_x_ratio") * dc.stroke_x,
            self.weighted(dc, "bowl_stroke_y_ratio") * dc.stroke_y,
        )
        dx = bsx - dc.stroke_x

        draw_arch(
            pen,
            bsx,
            bsy,
            b.x1,
            b.y1,
            b.x2 + dx,
            b.y2,
            hx * (b.x2 + dx - b.x1) / b.width,
            hy,
            taper=dc.taper * self.taper,
            side="right",
        )

        draw_rect(pen, b.x2 - dc.stroke_x, 0, b.x2, dc.x_height)
        draw_rect(
            pen,
            b.x2,
            0,
            b.x2 + self.tail_length * b.width,
            dc.stroke_y,
        )
