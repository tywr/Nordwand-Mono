import ufoLib2
from booleanOperations.booleanGlyph import BooleanGlyph
from nordwand_mono.glyphs.uppercase.stem_diagonal import StemDiagonalUppercaseGlyph
from nordwand_mono.draw.rect import draw_rect
from nordwand_mono.draw.parallelogramm import draw_parallelogramm
from nordwand_mono.draw.polygon import draw_polygon


class UppercaseNGlyph(StemDiagonalUppercaseGlyph):
    name = "uppercase_n"
    unicode = "0x4E"
    offset = 0
    width_ratio = 1.06
    ink_traps = True
    overlap = 0.33
    section_height = 1.0
    inner_stroke_ratio = 0.82
    inner_stroke_dampening = 0.7
    stroke_x_ratio = {400: 0.95, 700: 0.854}

    def draw(self, pen, dc):
        b = self.body(dc)
        sx, _ = self.get_strokes(dc)
        si = self.inner_stroke(dc.stroke_x, dc)
        ov = sx * self.weighted(dc, "overlap")
        sh = self.section_height * dc.stroke_y

        glyph = ufoLib2.objects.Glyph()
        gpen = glyph.getPen()

        # Vertical stems
        draw_rect(gpen, b.x1, b.y1, b.x1 + sx, b.y2)
        draw_rect(gpen, b.x2 - sx, b.y1, b.x2, b.y2)

        # Diagonal, from its bottom corner `ov` inside the right stem to its
        # top corner `ov` inside the left one
        x_bottom, x_top = b.x2 - sx + ov, b.x1 + sx - ov
        _, delta = draw_parallelogramm(
            gpen,
            si,
            x_bottom,
            b.y1,
            x_top,
            b.y2,
            direction="top-left",
            # Cut past the stems' middles so it never bleeds out of them
            cuts=[b.x1 + sx / 2, b.x2 - sx / 2],
        )

        # Ink traps, as in the M. Each edge of the diagonal leaves a stem at
        # an acute angle: the lower edge leaves the left stem under the top,
        # the upper edge leaves the right stem above the baseline. Where it
        # does, the trap carves along the edge's extension into the stem up
        # to `sh` from the stem's end, tapering back halfway to the other end.
        cut_glyph = ufoLib2.objects.Glyph()
        if self.ink_traps:
            for x_stem, edge, y_end, y_far in (
                # Lower edge, from the top-left corner down to the bottom-left one
                (b.x1 + sx, ((x_top, b.y2), (x_bottom - delta, b.y1)), b.y2, b.y1),
                # Upper edge, from the bottom-right corner up to the top-right one
                (b.x2 - sx, ((x_bottom, b.y1), (x_top + delta, b.y2)), b.y1, b.y2),
            ):
                (xa, ya), (xb, yb) = edge

                def x_at(y):
                    return xa + (xb - xa) * (y - ya) / (yb - ya)

                # Height where the edge crosses the stem's inner side
                yj = ya + (x_stem - xa) * (yb - ya) / (xb - xa)
                # Trap tip, `sh` from the stem's end on the diagonal's side
                y_tip = y_end - sh if y_end > y_far else y_end + sh
                if (y_tip - yj) * (y_end - y_far) > 0:
                    draw_polygon(
                        cut_glyph.getPen(),
                        points=[
                            (x_stem, yj),
                            (x_at(y_tip), y_tip),
                            (x_stem, (y_far + yj) / 2),
                        ],
                    )

        res = BooleanGlyph(glyph).difference(BooleanGlyph(cut_glyph))
        res.draw(pen)
