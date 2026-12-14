import ufoLib2
from booleanOperations.booleanGlyph import BooleanGlyph
from nordwand_mono.glyphs.uppercase.diagonal import DiagonalUppercaseGlyph
from nordwand_mono.draw.parallelogramm import draw_parallelogramm
from nordwand_mono.draw.polygon import draw_polygon


class UppercaseVGlyph(DiagonalUppercaseGlyph):
    name = "uppercase_v"
    unicode = "0x56"
    offset = 0

    def draw(self, pen, dc):
        b = self.body(dc)
        s, _ = self.get_strokes(dc)
        ov = self.weighted(dc, "overlap") * s
        lsh = self.section_height * dc.stroke_y

        glyph = ufoLib2.objects.Glyph()
        gpen = glyph.getPen()
        _, delta = draw_parallelogramm(
            gpen,
            s,
            b.xmid - ov,
            0,
            b.x2,
            b.y2,
            cuts=[b.xmid],
        )
        draw_parallelogramm(
            gpen,
            s,
            b.xmid + ov,
            0,
            b.x1,
            b.y2,
            direction="top-left",
            cuts=[b.xmid],
        )
        cut_glyph = ufoLib2.objects.Glyph()
        draw_polygon(
            cut_glyph.getPen(),
            points=[(b.x1 + delta, b.y2), (b.x2 - delta, b.y2), (b.xmid, b.y1 + lsh)],
        )
        res = BooleanGlyph(glyph).difference(BooleanGlyph(cut_glyph))
        res.draw(pen)
