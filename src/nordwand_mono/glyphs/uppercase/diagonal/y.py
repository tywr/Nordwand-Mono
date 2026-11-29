import ufoLib2
from booleanOperations.booleanGlyph import BooleanGlyph
from nordwand_mono.glyphs.uppercase.diagonal import DiagonalUppercaseGlyph
from nordwand_mono.draw.parallelogramm import draw_parallelogramm, parallelogramm_delta
from nordwand_mono.draw.polygon import draw_polygon
from nordwand_mono.draw.rect import draw_rect


class UppercaseYGlyph(DiagonalUppercaseGlyph):
    name = "uppercase_y"
    unicode = "0x59"
    offset = 0
    width_ratio = 1.18
    junction_ratio = 0.46
    branch_stroke_ratio = 0.9
    junction_shift_coef = 0.55
    section_height = 1

    def draw(self, pen, dc):
        b = self.body(dc)
        sx = dc.stroke_x * self.stroke_x_ratio

        yo = self.junction_shift_coef * max(dc.stroke_x - dc.default_stroke, 0)
        yj = b.y1 + self.junction_ratio * b.height - yo

        # Both feet centered on the stem, which they cover within a unit
        s = self.branch_stroke_ratio * sx
        d = parallelogramm_delta(s, b.xmid - sx / 2, yj, b.x2, b.y2)
        glyph = ufoLib2.objects.Glyph()
        gpen = glyph.getPen()
        _, delta = draw_parallelogramm(gpen, s, b.xmid - d / 2, yj, b.x2, b.y2)
        draw_parallelogramm(
            gpen, s, b.xmid + d / 2, yj, b.x1, b.y2, direction="top-left"
        )
        # As in the V, the branches meet ish above the junction
        ish = self.section_height * dc.stroke_y
        cut_glyph = ufoLib2.objects.Glyph()
        draw_polygon(
            cut_glyph.getPen(),
            points=[(b.x1 + delta, b.y2), (b.x2 - delta, b.y2), (b.xmid, yj + ish)],
        )
        res = BooleanGlyph(glyph).difference(BooleanGlyph(cut_glyph))
        res.draw(pen)

        draw_rect(pen, b.xmid - delta / 2, b.y1, b.xmid + delta / 2, yj)
