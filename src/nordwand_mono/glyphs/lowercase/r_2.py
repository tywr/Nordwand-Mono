from nordwand_mono.glyphs import Glyph
from nordwand_mono.draw.loop import draw_loop
from nordwand_mono.draw.rect import draw_rect


class LowercaseR2Glyph(Glyph):
    name = "lowercase_r_2"
    unicode = "0x72"
    font_feature = {"cv06": 1, "ss01": 1}
    regular_only = True
    alternative_character_comment = "Only applies in regular font"
    stroke_y_ratio = 1.12
    stroke_x_ratio = 0.96
    offset = 19
    loop_y_ratio = 1.3
    loop_x_ratio = 1
    hx_ratio = 1.00
    hy_ratio = 1.00
    taper = 0.65
    width_ratio = 1.11
    rl_ratio = 0.395
    serif_length = 0.81

    def stem_center(self, dc):
        b = dc.body_bounds(offset=self.offset, width_ratio=self.width_ratio)
        return b.x1 + self.rl_ratio * b.width

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset,
            width_ratio=self.width_ratio,
            overshoot_top=True,
        )
        sx, sy = self.get_strokes(dc)
        stx = sx * min(1, dc.taper * self.taper)
        hx, hy = b.hx * self.hx_ratio, b.hy * self.hy_ratio
        ys = b.y2 - self.loop_y_ratio * b.height
        xmid = b.x1 + self.rl_ratio * b.width
        x1, x2 = xmid + 0.5 * sx - stx, xmid + 0.5 * sx - stx + self.loop_x_ratio * b.width
        xl2 = b.x1 + self.serif_length * b.width

        draw_loop(
            pen,
            stx,
            sx,
            x1,
            ys,
            x2,
            b.y2,
            hx * self.loop_x_ratio,
            hy * self.loop_y_ratio,
            quarter="top-left",
        )
        # Top part
        draw_rect(pen, (x1 + x2) / 2, b.y2 - sx, b.x2, b.y2)

        # Left stem
        draw_rect(pen, xmid - sx / 2, 0, xmid + sx / 2, dc.x_height)

        # Hook
        draw_rect(
            pen,
            b.x1,
            dc.x_height - dc.stroke_y,
            xmid,
            dc.x_height,
        )

        # Bottom serif
        draw_rect(
            pen,
            b.x1,
            b.y1,
            xl2,
            b.y1 + dc.stroke_y,
        )
