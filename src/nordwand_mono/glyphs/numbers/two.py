import ufoLib2
from booleanOperations.booleanGlyph import BooleanGlyph

from nordwand_mono.glyphs.numbers import NumberGlyph
from nordwand_mono.draw.rect import draw_rect
from nordwand_mono.draw.loop import draw_loop
from nordwand_mono.draw.spine import draw_spine


def handle_on_line(x, y, ux, uy, qx, qy, h):
    """Point (x, y) + t * (ux, uy), with t >= 0 and (ux, uy) a unit vector,
    at distance `h` from (qx, qy), on the side of (x, y). Falls back to the
    closest point of the line when `h` is shorter than its distance to it."""
    px, py = x - qx, y - qy
    b = px * ux + py * uy
    disc = b * b - (px * px + py * py) + h * h
    t = max(0, -b - max(disc, 0) ** 0.5)
    return x + t * ux, y + t * uy


class TwoGlyph(NumberGlyph):
    name = "two"
    unicode = "0x32"
    offset = 0
    diag_stroke_ratio = {400: 0.92, 700: 0.845}
    width_ratio = 1.04
    loop_y_left_ratio = 0.6
    loop_y_right_ratio = 0.55
    loop_y_right_shift = {400: 0, 700: -10.4}
    top_right_hx_ratio = 1.0
    top_right_offset = 0.01
    bottom_left_offset = 0.01
    bottom_left_y_offset = 0.01
    opening = 0.69
    spine_junction_ratio = 0.7
    spine_k_ratio = 0.8
    foot_stroke_ratio = 1
    thinning = 1

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset,
            height="cap",
            overshoot_top=True,
            width_ratio=self.width_ratio,
            number=True,
        )
        ec = self.extra_cut(dc)
        sx, sy = self.get_strokes(dc)
        sd = self.weighted(dc, "diag_stroke_ratio") * sx
        hx, hy = self.hx_ratio * b.hx, self.hy_ratio * b.hy
        xt2 = b.x2 - b.width * self.weighted(dc, "top_right_offset")
        xb1 = b.x1 + b.width * self.bottom_left_offset
        yb1 = b.y1 + sy - b.height * self.bottom_left_y_offset
        yl1 = b.y2 - self.loop_y_left_ratio * b.height - ec
        yr = (
            b.y2
            - self.weighted(dc, "loop_y_right_ratio") * b.height / 2
            + self.weighted(dc, "loop_y_right_shift")
        )

        loop_glyph = ufoLib2.objects.Glyph()
        thy = hy * (b.y2 - yl1) / b.height
        draw_loop(
            loop_glyph.getPen(),
            self.get_thinned_stroke(dc),
            sy,
            b.x1,
            yl1,
            b.x2,
            b.y2,
            hx,
            thy,
            quarter="top-left",
        )
        cut_glyph = ufoLib2.objects.Glyph()
        draw_rect(
            cut_glyph.getPen(),
            b.x1 - 10,
            b.y1,
            b.xmid,
            b.y1 + self.opening * b.height - self.extra_cut(dc),
        )
        BooleanGlyph(loop_glyph).difference(BooleanGlyph(cut_glyph)).draw(pen)

        spine = draw_spine(
            pen,
            sd,
            sx,
            sy,
            b.xmid,
            b.y2,
            xt2,
            yr,
            xb1,
            yb1,
            b.hx * (xt2 - b.x1) / b.width * self.weighted(dc, "top_right_hx_ratio"),
            0.5 * (b.hy + thy) * self.weighted(dc, "loop_y_right_ratio"),
            junction=self.weighted(dc, "spine_junction_ratio"),
            k=self.weighted(dc, "spine_k_ratio"),
            orientation="bottom-left",
        )

        # Bottom bar
        draw_rect(pen, xb1, 0, b.x2, yb1)
        draw_rect(
            pen,
            xb1 + spine.delta / 2,
            0,
            b.x2,
            dc.stroke_y * self.weighted(dc, "foot_stroke_ratio"),
        )
