import ufoLib2
from booleanOperations.booleanGlyph import BooleanGlyph
from bisect import bisect
from math import atan, cos, sin, dist, hypot
from nordwand_mono.utils.pens import NullPen
from nordwand_mono.glyphs import Glyph
from nordwand_mono.draw.loop import draw_loop
from nordwand_mono.draw.rect import draw_rect
from nordwand_mono.draw.parallelogramm import draw_parallelogramm
from nordwand_mono.draw.spine import draw_spine


class AmpersandGlyph(Glyph):
    name = "ampersand"
    unicode = "0x26"
    width_ratio = 1.6
    offset = -5

    opening1 = 0.5
    opening2 = 0.75
    stroke_x_dampening = 0.7
    stroke_y_dampening = 0.6
    stroke_ratio = 0.95
    stroke_dampening = 0.6
    thinning = 0.8

    # Top parameters
    top_loop_y_left_shift_coef = 1.0
    top_loop_x_ratio = 0.55
    top_loop_y_left_ratio = 0.55
    top_loop_y_right_ratio = 0.6
    spine_junction = 0.7
    spine_k_ratio = 0.8

    # Bottom parameters
    bottom_mid_x_ratio = 0.5
    bottom_right_y_ratio = 0.75
    bottom_right_x_offset = 0.12
    bottom_left_x_ratio = 0.1
    bottom_left_y_ratio = 0.6
    bottom_junction_height = 0.16
    leg_junction = 0.7
    leg_k = 0.8


    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset,
            height="cap",
            overshoot_top=True,
            overshoot_bottom=True,
            width_ratio=self.width_ratio,
            uppercase=True,
        )
        sx, sy = self.get_strokes(dc)
        s = self.get_thinned_stroke(dc, self.stroke_dampening) * self.stroke_ratio
        ec = self.extra_cut(dc)
        yc1 = b.y1 + self.opening1 * b.height + ec
        yc2 = b.y1 + self.opening2 * b.height - ec
        xr = b.xmid + self.top_loop_x_ratio * b.width / 2
        yr = b.y2 - self.top_loop_y_right_ratio * b.height
        xl = b.xmid - self.top_loop_x_ratio * b.width / 2
        yl = b.y2 - self.top_loop_y_left_ratio * b.height / 2

        # Top right hook
        thy = b.hy * (b.y2 - yr) / b.height
        draw_loop(
            pen,
            sx,
            sy,
            xl,
            yr,
            xr,
            b.y2,
            b.hx * (xr - xl) / b.width,
            thy,
            quarter="top-right",
        )

        # Spine drawing
        spine = draw_spine(
            pen,
            s,
            sx,
            sy,
            b.xmid,
            b.y2,
            xl,
            yl,
            b.x2,
            0,
            b.hx * 2 * (b.xmid - xl) / b.width,
            (thy + b.hy) * (b.y2 - yl) / b.height,
            junction=self.spine_junction,
            k=self.spine_k_ratio,
            orientation="bottom-right",
        )

        # Second spine
        xbl, ybl = (
            b.x1 + self.bottom_left_x_ratio * b.width,
            b.y1 + self.bottom_left_y_ratio * b.height,
        )
        xbm, ybm = b.x1 + self.bottom_mid_x_ratio * b.width, b.y1
        xbr, ybr = (
            b.x2 - self.bottom_right_x_offset * b.width,
            self.bottom_right_y_ratio * b.height,
        )

        # Bottom loop, going left from (xb1, yb1), and the leg on its right
        bhx = b.hx * 2 * (xbm - xbl) / b.width
        bhy = b.hy * (ybl - ybm) / b.height
        bottom = draw_loop(
            pen,
            sx,
            sy,
            xbl,
            ybm,
            2 * xbm - xbl,
            ybl,
            bhx,
            bhy,
            quarter="bottom-left",
        )
        bottom = draw_loop(
            pen,
            self.get_thinned_stroke(dc),
            sy,
            xbm - (xbr - xbm),
            ybm,
            xbr,
            ybr,
            bhx,
            bhy,
            quarter="bottom-right",
        )
        draw_rect(
            pen,
            xbr - self.get_thinned_stroke(dc),
            (ybm + ybr) / 2,
            xbr,
            yc1
        )

        # Junction from hook to the bottom loop
        dx = self.bottom_junction_height * b.height
        xo, yo = spine.point(dx=dx)
        xi, yi = spine.point(dx=dx + sy)

        rx = bottom["inner"].hx / bottom["outer"].hx
        ry = bottom["inner"].hy / bottom["outer"].hy
        ohx = 0.5 * b.hx * (xbm - xo) / b.width
        ohy = b.hy * (yo - ybm) / b.height
        ihx, ihy = rx * ohx, ry * ohy


        pen.moveTo((xo, yo))
        pen.curveTo((xo - ohx, yo), (xbl, (ybm + ybl) / 2 + ohy), (xbl, (ybm + ybl) / 2))
        pen.lineTo((xbl + sx, (ybm + ybl) / 2))
        pen.curveTo((xbl + sx, (ybm + ybl) / 2 + ihy), (xi - ihx, yi), (xi, yi))
        pen.closePath()
