from nordwand_mono.glyphs.numbers import NumberGlyph
from nordwand_mono.draw.arch import draw_arch


class EightGlyph(NumberGlyph):
    name = "eight"
    unicode = "0x38"
    offset = 0
    height_ratio = 0.52
    loop_width_ratio = {400: 0.88, 700: 0.903}
    extra_overshoot = 0.000
    hx_ratio = 0.9
    hy_ratio = 0.9
    width_ratio = 1.08
    stroke_x_ratio = {400: 1, 700: 0.939}
    stroke_y_ratio = {400: 1, 700: 0.965}
    thinning = 0.85
    reduce_v_overshoot = 0

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset,
            height="cap",
            overshoot_bottom=True,
            overshoot_top=True,
            overshoot_left=True,
            overshoot_right=True,
            width_ratio=self.width_ratio,
            number=True,
        )
        if self.weighted(dc, "reduce_v_overshoot") >= 0:
            b.reduce_v_overshoot(self.weighted(dc, "reduce_v_overshoot"))
        sx, sy = self.get_strokes(dc)
        hx, hy = b.hx * self.hx_ratio, b.hy * self.hy_ratio
        ymid = b.y1 + b.height * self.weighted(dc, "height_ratio")
        wtop = self.weighted(dc, "loop_width_ratio") * b.width
        dtop = (b.width - wtop) / 2
        ov = self.extra_overshoot * b.height

        # Top loop
        draw_arch(
            pen,
            sx,
            sy,
            b.x1 + dtop,
            ymid - sy / 2,
            b.x2 - dtop,
            b.y2 + ov,
            hx,
            hy * (1 - self.weighted(dc, "height_ratio")),
            taper=0.63,
            side="bottom",
        )

        # Bottom loop
        draw_arch(
            pen,
            sx,
            sy,
            b.x1,
            b.y1 - ov,
            b.x2,
            ymid + sy / 2,
            hx,
            hy * self.weighted(dc, "height_ratio"),
            taper=0.75,
            side="top",
        )
