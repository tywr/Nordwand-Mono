import ufoLib2
from booleanOperations.booleanGlyph import BooleanGlyph
from nordwand_mono.glyphs import Glyph
from nordwand_mono.draw.parallelogramm import draw_parallelogramm
from nordwand_mono.draw.polygon import draw_polygon


class LowercaseVGlyph(Glyph):
    name = "lowercase_v"
    unicode = "0x76"
    offset = 0
    width_ratio = 1.02
    overlap = {400: 0.4, 700: 0.45}
    lower_section_height = 1.0
    stroke_x_ratio = {400: 0.95, 700: 1.008}
    expand_factor = 1.5

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset,
            width_ratio=self.width_ratio,
            expand_factor=self.expand_factor,
        )
        s, _ = self.get_strokes(dc)
        ov = self.weighted(dc, "overlap") * s
        lsh = self.lower_section_height * dc.stroke_y

        glyph = ufoLib2.objects.Glyph()
        gpen = glyph.getPen()
        _, delta = draw_parallelogramm(
            gpen, s, b.xmid - ov, 0, b.x2, b.y2, cuts=[b.xmid]
        )
        draw_parallelogramm(
            gpen, s, b.xmid + ov, 0, b.x1, b.y2, direction="top-left", cuts=[b.xmid]
        )
        cut_glyph = ufoLib2.objects.Glyph()
        draw_polygon(
            cut_glyph.getPen(),
            points=[(b.x1 + delta, b.y2), (b.x2 - delta, b.y2), (b.xmid, b.y1 + lsh)],
        )
        res = BooleanGlyph(glyph).difference(BooleanGlyph(cut_glyph))
        res.draw(pen)
