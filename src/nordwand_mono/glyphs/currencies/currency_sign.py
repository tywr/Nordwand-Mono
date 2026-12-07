import ufoLib2
from booleanOperations.booleanGlyph import BooleanGlyph
from nordwand_mono.glyphs.currencies import CurrencyGlyph
from nordwand_mono.draw.rect import draw_rect
from nordwand_mono.draw.circle import draw_circle


class CurrencySignGlyph(CurrencyGlyph):
    name = "currency_sign"
    unicode = "0xA4"
    radius_ratio = 0.5
    arm_ratio = 1.4
    width_ratio = 1.08
    vertical_ratio = 0.55

    def draw_base(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset, height="cap", width_ratio=self.width_ratio
        )
        s = dc.stroke_x
        la = self.arm_ratio * b.width
        rd = self.radius_ratio * b.width

        glyph = ufoLib2.objects.Glyph()
        draw_rect(
            glyph.getPen(),
            b.xmid - la / 2,
            b.ymid - s / 2,
            b.xmid + la / 2,
            b.ymid + s / 2,
            rotate=45,
        )
        draw_rect(
            glyph.getPen(),
            b.xmid - la / 2,
            b.ymid - s / 2,
            b.xmid + la / 2,
            b.ymid + s / 2,
            rotate=-45,
        )
        draw_circle(
            glyph.getPen(),
            b.xmid,
            b.ymid,
            rd,
        )
        cut_glyph = ufoLib2.objects.Glyph()
        draw_circle(
            cut_glyph.getPen(),
            b.xmid,
            b.ymid,
            rd - s,
        )
        res = BooleanGlyph(glyph).difference(BooleanGlyph(cut_glyph))
        res.draw(pen)
