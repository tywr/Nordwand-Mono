from nordwand_mono.glyphs.numbers import NumberGlyph
from nordwand_mono.draw.loop import draw_loop
from nordwand_mono.draw.arch import draw_arch
from nordwand_mono.draw.spine import draw_spine


class SixGlyph(NumberGlyph):
    name = "six"
    unicode = "0x36"
    offset = 0
    loop_ratio = 0.64
    taper_shift = 12
    cap_x = {100: 0.651, 400: 0.69, 700: 0.718}
    joint_x = 1.4
    stroke_ratio = 1.0
    control_coef_1 = 0.66
    control_coef_2 = 0.15
    loop_shift = {100: -6.6, 400: 0, 700: 5.4}
    spine_junction = 0.7
    spine_k_ratio = 0.75
    stroke_x_ratio = {400: 1, 700: 0.939}
    stroke_y_ratio = {400: 1, 700: 0.948}
    stroke_dampening = 0.8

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
        taper = self.taper_shift / (1 + sx)

        ymid = b.y1 + self.loop_ratio * b.height + self.weighted(dc, "loop_shift")
        xc = b.x1 + self.weighted(dc, "cap_x") * b.width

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
            taper=taper,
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
