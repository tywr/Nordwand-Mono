from nordwand_mono.glyphs import Glyph
from nordwand_mono.draw.arch import draw_arch
from nordwand_mono.draw.rect import draw_rect
from nordwand_mono.draw.loop import draw_loop


class SharpSGlyph(Glyph):
    name = "lowercase_sharp_s"
    unicode = "0xdf"
    offset = 12
    upper_ratio = 0.7
    mid_ratio = 0.52
    width_ratio = 1.06
    offset_lower_bar = 0.24
    reach_upper_bar = 0.9
    tail_reach = 0.0
    stroke_x_ratio = 1.00
    stroke_y_ratio = 1.00
    hx_ratio = 1
    hy_ratio = 1
    height = "ascent"
    reduce_v_overshoot = 0

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset,
            height=self.height,
            uppercase=True,
            overshoot_top=True,
            width_ratio=self.width_ratio,
        )
        if self.weighted(dc, "reduce_v_overshoot"):
            b.reduce_v_overshoot(self.weighted(dc, "reduce_v_overshoot"))
        sx, sy = self.get_strokes(dc)
        hx, hy = (
            b.hx * self.weighted(dc, "hx_ratio"),
            b.hy * self.weighted(dc, "hy_ratio"),
        )
        ymid = b.y1 + self.mid_ratio * b.height
        o = self.offset_lower_bar * b.width + sx / 2
        yt = -self.tail_reach * b.height

        lower_x1 = b.x1
        lower_x2 = b.x2
        lower_width = lower_x2 - lower_x1
        upper_width = self.upper_ratio * lower_width
        delta = lower_width - upper_width
        upper_x2 = lower_x2 - delta / 2

        # Left stem
        draw_rect(pen, b.x1, yt, b.x1 + sx, (ymid - sy / 2 + b.y2) / 2)

        draw_arch(
            pen,
            sx,
            sy,
            b.x1,
            ymid - sy / 2,
            upper_x2,
            b.y2,
            hx * (upper_x2 - b.x1) / b.width,
            hy * (b.y2 - ymid + sy / 2) / b.height,
            taper=0.5,
            side="bottom",
            cut="left",
        )
        draw_loop(
            pen,
            sx,
            sy,
            b.x1,
            ymid - sy / 2,
            upper_x2,
            b.y2,
            hx * (upper_x2 - b.x1) / b.width,
            hy * (b.y2 - ymid + sy / 2) / b.height,
            quarter="top-left"
        )

        # Lower loop (full width)
        draw_arch(
            pen,
            sx,
            sy,
            lower_x1,
            0,
            lower_x2,
            ymid + sy / 2,
            hx * (lower_x2 - lower_x1) / b.width,
            hy * (ymid + sy / 2) / b.height,
            taper=0.75,
            cut="left",
            side="top",
        )

        # Extension
        draw_rect(
            pen,
            b.x1 + o,
            ymid - sy / 2,
            b.xmid,
            ymid + sy / 2,
        )
        draw_rect(
            pen,
            b.x1 + o,
            0,
            (lower_x1 + lower_x2) / 2,
            0 + sy,
        )


class SharpS2Glyph(SharpSGlyph):
    name = "sharp_s_2"
    unicode = "0xdf"
    tail_reach = 0.15
    font_feature = {"cv20": 1}
