import ufoLib2
from booleanOperations.booleanGlyph import BooleanGlyph
from nordwand_mono.glyphs.uppercase.stem_diagonal import StemDiagonalUppercaseGlyph
from nordwand_mono.draw.rect import draw_rect
from nordwand_mono.draw.parallelogramm import draw_parallelogramm
from nordwand_mono.draw.polygon import draw_polygon


class UppercaseMGlyph(StemDiagonalUppercaseGlyph):
    name = "uppercase_m"
    unicode = "0x4D"
    offset = 0
    mid_overlap = 0.45  # was 0.6: narrower flat bottom on the vertex
    depth = 0.6
    inner_thickness_ratio = 1.6  # was 2.4: shorter, lighter junction at the vertex
    inner_height = 0.33  # was 0.2: vertex raised, shorter diagonals, bigger counters
    width_ratio = 1.06  # was 1.16: more room to the neighbours, closer to JetBrains Mono
    stroke_dampening = 0.8
    # Optical compensation. The M packs four strokes into one cell, so drawn
    # like the N it reads as a dark spot in running text. The weight comes out
    # of the V, not the legs: the legs keep the H's stem so they render as
    # solidly at small sizes, while the diagonals are thinner than the N's and
    # the vertex keeps only a short solid section above its flat bottom.
    inner_stroke_ratio = 0.75  # was 0.95 (inherited)
    vertex_section = 0.5  # solid junction above the vertex, in stroke_y (was 1), as in V and W

    def draw(self, pen, dc):
        b = self.body(dc)
        sx = max(0, self.stroke_dampening * (dc.stroke_x - dc.default_stroke)) + min(
            dc.default_stroke, dc.stroke_x
        )
        si = self.inner_stroke(sx, dc)
        ov = sx * self.overlap
        delta = self.inner_thickness_ratio * sx
        yi = b.y1 + self.inner_height * b.height
        # Ink trap tips, section_height below the top
        ush = self.section_height * dc.stroke_y
        yik = b.y2 - ush

        # Vertical stems

        glyph = ufoLib2.objects.Glyph()
        gpen = glyph.getPen()
        draw_rect(gpen, b.x1, b.y1, b.x1 + sx, b.y2)
        draw_rect(gpen, b.x2 - sx, b.y1, b.x2, b.y2)
        # Diagonals, from their top corner `ov` inside the stems down to the
        # middle; shared with the ink traps below so both stay in sync
        bottom = yi - delta / 2
        left_top, left_bottom = b.x1 + sx - ov, b.xmid + sx * self.mid_overlap
        right_top, right_bottom = b.x2 - sx + ov, b.xmid - sx * self.mid_overlap
        _, dl = draw_parallelogramm(
            gpen,
            si,
            left_top,
            b.y2,
            left_bottom,
            bottom,
            direction="bottom-right",
        )
        _, dr = draw_parallelogramm(
            gpen,
            si,
            right_top,
            b.y2,
            right_bottom,
            bottom,
            direction="bottom-left",
        )
        draw_rect(
            gpen,
            b.xmid,
            yi,
            b.xmid,
            yi + delta / 2,
        )
        draw_rect(
            gpen,
            b.x1 + sx,
            b.y2 - delta,
            b.x1 + sx,
            b.y2,
        )
        draw_rect(
            gpen,
            b.x2 - sx,
            b.y2 - delta,
            b.x2 - sx,
            b.y2,
        )
        cut_glyph = ufoLib2.objects.Glyph()
        draw_rect(
            cut_glyph.getPen(),
            b.x1 + sx,
            yi - delta / 2,
            b.x2 - sx,
            yi,
        )
        # Ink traps: the diagonals' lower edges run from their top corner
        # inside the stems down to the bottom of the parallelograms. Where
        # an edge leaves its stem, the trap carves along the edge's extension
        # up to yik, tapering back into the stem halfway down to the baseline.
        for x_stem, x_top, x_bottom in (
            (b.x1 + sx, left_top, left_bottom - dl),
            (b.x2 - sx, right_top, right_bottom + dr),
        ):

            def x_at(y):
                return x_top + (x_bottom - x_top) * (y - b.y2) / (bottom - b.y2)

            # Height where the lower edge crosses the stem's inner side
            yj = b.y2 + (x_stem - x_top) * (bottom - b.y2) / (x_bottom - x_top)
            if yik > yj:
                draw_polygon(
                    cut_glyph.getPen(),
                    points=[
                        (x_stem, yj),
                        (x_at(yik), yik),
                        (x_stem, (b.y1 + yj) / 2),
                    ],
                )

        # As in the V, cut between the diagonals' upper edges so the middle
        # vertex keeps a solid section above its flat bottom at yi
        draw_polygon(
            cut_glyph.getPen(),
            points=[
                (left_top + dl, b.y2),
                (right_top - dr, b.y2),
                (b.xmid, yi + self.vertex_section * dc.stroke_y),
            ],
        )

        res = BooleanGlyph(glyph).difference(BooleanGlyph(cut_glyph))
        res.draw(pen)
