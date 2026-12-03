from nordwand_mono.glyphs.currencies import CurrencyGlyph
from nordwand_mono.draw.rect import draw_rect
from nordwand_mono.draw.loop import draw_loop
from nordwand_mono.draw.square_corner import draw_square_corner


class PoundSignGlyph(CurrencyGlyph):
    name = "pound_sign"
    unicode = "0xA3"
    mid_ratio = 0.25
    loop_ratio = 0.33
    vertical_ratio = 0.9

    def draw_base(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset, height="cap", width_ratio=self.width_ratio
        )
        sx, sy = dc.stroke_x, dc.stroke_y
        xmid = b.x1 + self.mid_ratio * b.width + sx / 2
        yl = b.y1 + (1 - self.loop_ratio) * b.height
        draw_rect(
            pen,
            b.x1,
            b.y1,
            b.x2,
            b.y1 + sy,
        )
        draw_square_corner(
            pen,
            sx,
            sy,
            xmid,
            b.ymid,
            b.x1,
            b.y1,
            gx=dc.square_corner_gx,
            gy=dc.square_corner_gy,
            orientation="bottom-left",
        )
        draw_rect(
            pen,
            xmid - sx,
            b.ymid,
            xmid,
            yl,
        )
        draw_rect(
            pen,
            xmid - sx,
            b.ymid,
            xmid,
            yl,
        )
        draw_loop(
            pen,
            sx,
            sy,
            xmid - sx,
            yl - (b.y2 - yl),
            b.x2,
            b.y2,
            b.hx,
            b.hy * self.loop_ratio * 2,
            cut="bottom",
        )

    def draw_bars(self, pen, dc):
        # From the left of the base
        self.draw_single_horizontal_bar(pen, dc, self.base_bounds[0])
