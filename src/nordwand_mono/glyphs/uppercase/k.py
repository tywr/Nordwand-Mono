import ufoLib2
from booleanOperations.booleanGlyph import BooleanGlyph
from nordwand_mono.glyphs.uppercase import UppercaseGlyph
from nordwand_mono.draw.rect import draw_rect
from nordwand_mono.draw.polygon import draw_polygon
from nordwand_mono.draw.parallelogramm import draw_parallelogramm


class UppercaseKGlyph(UppercaseGlyph):
    name = "uppercase_k"
    unicode = "0x4B"
    offset = {400: 42, 700: 37}
    width_ratio = 1.05
    branch_ratio = 0.65
    mid_ratio = 0.55
    upper_branch_offset = 0.05
    stroke_ratio = 1.0
    branch_overlap = 0.91
    upper_branch_shift_ratio = 0.2
    cut_shift_ratio = -0.25

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset,
            width_ratio=self.width_ratio,
            overshoot_right=True,
            overshoot_left=True,
            height="cap",
        )
        sx, _ = self.get_strokes(dc)
        s = self.stroke_ratio * sx
        xb = b.x1 + self.branch_overlap * sx
        xo = self.upper_branch_shift_ratio * max(dc.stroke_x - dc.default_stroke, 0)
        xc = self.cut_shift_ratio * max(sx, 0)
        xtop = b.x2 - self.upper_branch_offset * b.width + xo
        ymid = b.y1 + self.mid_ratio * b.height

        # Left ascender stem
        draw_rect(pen, b.x1, 0, b.x1 + sx, dc.cap)

        glyph = ufoLib2.objects.Glyph()

        # Lower branch
        _, d = draw_parallelogramm(
            glyph.getPen(),
            s,
            xb,
            ymid,
            b.x2,
            b.y1,
            direction="bottom-right",
        )

        # Upper branch
        draw_parallelogramm(
            glyph.getPen(),
            0,
            xb,
            ymid,
            xtop,
            b.y2,
            overwrite_section=d,
        )

        cut_glyph = ufoLib2.objects.Glyph()
        draw_polygon(cut_glyph.getPen(), [(b.x2, b.y1), (xtop, b.y2), (b.x1 + sx + d + xc, ymid)])
        res = BooleanGlyph(glyph).difference(BooleanGlyph(cut_glyph))
        res.draw(pen)
