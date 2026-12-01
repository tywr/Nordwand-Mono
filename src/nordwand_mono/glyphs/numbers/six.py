from nordwand_mono.utils.pens import NullPen
from math import cos, sin, atan
from nordwand_mono.glyphs.numbers import NumberGlyph
from nordwand_mono.draw.loop import draw_loop
from nordwand_mono.draw.arch import draw_arch
from nordwand_mono.draw.spine import draw_spine


class SixGlyph(NumberGlyph):
    name = "six"
    unicode = "0x36"
    offset = 5
    loop_ratio = 0.64
    taper = 0.3
    cap_x = 0.69
    joint_x = 1.4
    stroke_ratio = 1.0
    stroke_dampening = 1.0
    control_coef_1 = 0.66
    control_coef_2 = 0.15
    offset_coef_1 = 0.11
    offset_coef_2 = 0.45
    spine_junction = 0.7
    spine_k_ratio = 0.75

    def body(self, dc):
        return dc.body_bounds(
            offset=self.offset,
            height="cap",
            overshoot_bottom=True,
            overshoot_left=True,
            overshoot_right=True,
            width_ratio=self.width_ratio,
            number=True,
        )

    def draw(self, pen, dc):
        b = self.body(dc)
        sx, sy = self.get_strokes(dc)
        s = self.stroke_ratio * self.get_thinned_stroke(dc, self.stroke_dampening)
        hx, hy = self.hx_ratio * b.hx, self.hy_ratio * b.hy
        xo = self.offset_coef_2 * (sx - dc.default_stroke)
        yo = self.offset_coef_1 * (sx - dc.default_stroke)

        ymid = b.y1 + self.loop_ratio * b.height + yo
        xc = b.x1 + self.cap_x * b.width + xo

        self.xc = xc

        # Bottom loop
        params = draw_arch(
            pen,
            sx,
            sy,
            b.x1,
            b.y1,
            b.x2,
            ymid,
            hx,
            hy * (ymid - b.y1) / b.height,
            taper=self.taper * dc.taper,
            side="left",
            cut="bottom",
        )
        draw_loop(
            pen,
            sx,
            sy,
            b.x1,
            b.y1,
            b.x2,
            ymid,
            hx,
            hy * (ymid - b.y1) / b.height,
            quarter="bottom-right"
        )

        self.spine = draw_spine(
            pen,
            s,
            sx,
            sy,
            b.xmid,
            b.y1,
            b.x1,
            (b.y1 + ymid) / 2,
            xc,
            b.y2,
            hx,
            hy * self.loop_ratio,
            self.spine_junction,
            k=self.spine_k_ratio,
            orientation="top-right",
            inner_hy=params["inner"].hy,
        )
