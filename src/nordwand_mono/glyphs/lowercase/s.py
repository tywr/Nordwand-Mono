from nordwand_mono.glyphs import Glyph
from nordwand_mono.draw.corner import draw_corner
from nordwand_mono.draw.polygon import draw_polygon


class LowercaseSGlyph(Glyph):
    name = "lowercase_s"
    unicode = "0x73"
    offset = 0
    width_ratio = 0.95
    hx_ratio = 1
    hy_ratio = 1
    mid_height = 0.508
    opening1 = 0.265
    opening2 = 0.74
    thinning = 0.85
    left_offset = 0.04
    right_offset = 0.03
    curve_thinning = {100: 0.014, 400: 0.022, 700: 0.029}
    curve_ratio = {400: 2.2, 700: 2.316}
    stroke_x_ratio = 1
    stroke_y_ratio = {400: 1, 700: 0.904}
    ending_hx_ratio = 1.15
    extra_cut_ratio = 0.2
    bottom_ending = True

    def draw(self, pen, dc):
        b = dc.body_bounds(
            width_ratio=self.width_ratio,
            offset=self.offset,
            overshoot_bottom=self.bottom_ending,
            overshoot_top=True,
        )
        ec = self.extra_cut(dc)
        sx, sy = self.get_strokes(dc)
        hx, hy = b.hx * self.hx_ratio, b.hy * self.hy_ratio
        yc1 = b.y1 + b.height * self.opening1 + ec
        yc2 = b.y1 + b.height * self.opening2 - ec
        ymid = b.y1 + self.weighted(dc, "mid_height") * b.height
        x1 = b.x1 + self.weighted(dc, "left_offset") * b.width
        x2 = b.x2 - self.weighted(dc, "right_offset") * b.width
        hxt = (
            1 - self.weighted(dc, "left_offset") - self.weighted(dc, "right_offset")
        ) * hx
        ym1 = (b.y2 + ymid - sy / 2) / 2
        ym2 = (b.y1 + ymid + sy / 2) / 2
        th = self.weighted(dc, "curve_thinning") * b.height
        r = self.weighted(dc, "curve_ratio")

        thx, thy, tihx, tihy = draw_corner(
            pen,
            sx,
            sy,
            x1,
            ym1,
            b.xmid,
            b.y2,
            hxt,
            hy * (1 - self.weighted(dc, "mid_height")),
            orientation="top-right",
        )

        bhx, bhy, bihx, bihy = draw_corner(
            pen,
            sx,
            sy,
            b.x2,
            ym2,
            b.xmid,
            b.y1,
            hx,
            hy * self.weighted(dc, "mid_height"),
            orientation="bottom-left",
        )

        # Mid Curve
        pen.moveTo((x1, ym1))
        pen.curveTo(
            (x1, ym1 - r * thy + th), (b.x2 - sx, ym2 + r * bihy + th), (b.x2 - sx, ym2)
        )
        pen.lineTo((b.x2, ym2))
        pen.curveTo(
            (b.x2, ym2 + r * bhy - th), (x1 + sx, ym1 - r * tihy - th), (x1 + sx, ym1)
        )
        pen.closePath()

        # Endings, from the openings to the middle of the top and bottom
        draw_corner(
            pen,
            self.get_thinned_stroke(dc),
            sy,
            x2,
            yc2,
            b.xmid,
            b.y2,
            hxt * self.ending_hx_ratio,
            hy * (b.y2 - yc2) / b.height,
            orientation="top-left",
        )
        if not self.bottom_ending:
            draw_polygon(
                pen,
                [
                    (b.x1, 0),
                    (b.xmid, b.y1),
                    (b.xmid, b.y1 + sy),
                    (b.x1, dc.stroke_y),
                ],
            )
            return
        draw_corner(
            pen,
            self.get_thinned_stroke(dc),
            sy,
            b.x1,
            yc1,
            b.xmid,
            b.y1,
            hx * self.ending_hx_ratio,
            hy * (yc1 - b.y1) / b.height,
            orientation="bottom-right",
        )
