from math import cos, radians, tan
import ufoLib2
from booleanOperations.booleanGlyph import BooleanGlyph
from nordwand_mono.glyphs.uppercase import UppercaseGlyph
from nordwand_mono.draw.parallelogramm import draw_parallelogramm
from nordwand_mono.draw.polygon import draw_polygon


class UppercaseWGlyph(UppercaseGlyph):
    name = "uppercase_w"
    unicode = "0x57"
    offset = 0
    overlap = {400: 0.66, 700: 0.4}
    mid_overlap = {400: 0.66, 700: 0.6}
    outer_angle = {400: 5.5, 700: 4}
    inner_height = 1.0
    width_ratio = 1.27
    inner_stroke_ratio = {400: 0.92, 700: 0.826}
    lower_section_height = 1.0
    stroke_x_ratio = {400: 0.96, 700: 0.902}
    expand_factor = 1.05

    def draw(self, pen, dc):
        b = dc.body_bounds(
            height="cap",
            offset=self.offset,
            width_ratio=self.width_ratio,
            expand_factor=self.expand_factor,
        )
        lsh = self.lower_section_height * dc.stroke_y
        sx, _ = self.get_strokes(dc)
        si = (
            sx * self.weighted(dc, "inner_stroke_ratio")
        )
        a = radians(self.weighted(dc, "outer_angle"))
        run = b.height * tan(a) + sx / cos(a)
        xi1 = b.x1 + run
        xi2 = b.x2 - run
        yi = b.y1 + self.inner_height * b.height

        glyph = ufoLib2.objects.Glyph()
        gpen = glyph.getPen()

        # Outer branches' horizontal width `do`, inner ones' `di`
        _, do = draw_parallelogramm(
            None, sx, b.x1, b.y2, xi1, b.y1, no_draw=True
        )
        ov = self.weighted(dc, "overlap") * do
        ovm = self.weighted(dc, "mid_overlap") * do
        _, di = draw_parallelogramm(
            None, si, xi1 - ov, b.y1, b.xmid + ov / 2, yi, no_draw=True
        )
        def x_at(p, q, y):
            """x of the line through p and q at height y."""
            return p[0] + (q[0] - p[0]) * (y - p[1]) / (q[1] - p[1])

        def x_cross(e, f):
            """x where the lines e and f, as (bottom, top) points, cross."""
            ae, af = x_at(*e, 0), x_at(*f, 0)
            se, sf = x_at(*e, 1) - ae, x_at(*f, 1) - af
            return ae + se * (af - ae) / (se - sf)

        # Inner edges of the strokes, as (bottom, top) points
        outer_l = ((xi1, b.y1), (b.x1 + do, b.y2))
        outer_r = ((xi2, b.y1), (b.x2 - do, b.y2))
        inner_l_out = ((xi1 - ov, b.y1), (b.xmid + ovm / 2 - di, yi))
        inner_r_out = ((xi2 + ov, b.y1), (b.xmid - ovm / 2 + di, yi))
        # Middles of the three junctions, where the edges facing their
        # counter cross: each band is cut past them so it never bleeds out
        # on the other side
        mid_l = x_cross(outer_l, inner_l_out)
        mid_r = x_cross(outer_r, inner_r_out)

        draw_parallelogramm(
            gpen, sx, b.x1, b.y2, xi1, b.y1, direction="bottom-right", cuts=[mid_l]
        )
        draw_parallelogramm(
            gpen, sx, b.x2, b.y2, xi2, b.y1, direction="bottom-left", cuts=[mid_r]
        )

        # Inner branches, their feet starting where the outer ones do and
        # meeting at the middle
        draw_parallelogramm(
            gpen,
            si,
            xi1 - ov,
            b.y1,
            b.xmid + ov / 2,
            yi,
            direction="top-right",
            cuts=[mid_l, b.xmid],
        )
        draw_parallelogramm(
            gpen,
            si,
            xi2 + ov,
            b.y1,
            b.xmid - ov / 2,
            yi,
            direction="top-left",
            cuts=[mid_r, b.xmid],
        )

        # The feet's inner ends, whichever stroke reaches further in
        foot_l = max(xi1, xi1 - ov + di)
        foot_r = min(xi2, xi2 + ov - di)

        cut_glyph = ufoLib2.objects.Glyph()
        # Lower counters, as in the V: their tips sit lsh above the baseline,
        # halfway between the two edges they cut
        for outer, inner in ((outer_l, inner_l_out), (outer_r, inner_r_out)):
            draw_polygon(
                cut_glyph.getPen(),
                points=[
                    (x_at(*outer, b.y2), b.y2),
                    (x_at(*inner, b.y2), b.y2),
                    ((x_at(*outer, lsh) + x_at(*inner, lsh)) / 2, lsh),
                ],
            )
        # Middle counter, its tip lsh below the top of the inner branches
        draw_polygon(
            cut_glyph.getPen(),
            points=[(foot_l, b.y1), (foot_r, b.y1), (b.xmid, yi - lsh)],
        )
        res = BooleanGlyph(glyph).difference(BooleanGlyph(cut_glyph))
        res.draw(pen)
