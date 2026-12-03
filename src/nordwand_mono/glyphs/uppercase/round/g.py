import ufoLib2
from booleanOperations.booleanGlyph import BooleanGlyph
from nordwand_mono.glyphs.uppercase.round import RoundUppercaseGlyph
from nordwand_mono.draw.rect import draw_rect
from nordwand_mono.draw.loop import draw_loop


class UppercaseGGlyph(RoundUppercaseGlyph):
    name = "uppercase_g"
    unicode = "0x47"
    offset = 1
    opening1 = 0.51
    xmid_ratio = 0.53
    stroke_x_right_dampening = 0.7
    stroke_y_right_dampening = 0.8
    thinning = 1
    mid_shift_coef = 0.2
    stroke_x_ratio = 1.0
    stroke_x_dampening = 0.95
    extra_cut_ratio = 0.3


    def draw(self, pen, dc):
        b = self.body(dc)
        ec = self.extra_cut(dc)
        sx, sy = self.get_strokes(dc)
        rsx = self.get_thinned_stroke(dc, coefficient=self.stroke_x_right_dampening)
        msy = self.get_thinned_stroke(dc, coefficient=self.stroke_x_right_dampening, stroke=sy)
        rhx, rhy = self.right_hx_ratio * b.hx, b.hy
        yo = self.mid_shift_coef * (dc.stroke_x - dc.default_stroke)
        yc1 = b.y1 + b.height * self.opening1 + yo
        yc2 = b.y1 + b.height * self.opening2 - ec

        glyph = ufoLib2.objects.Glyph()
        draw_loop(pen, sx, sy, b.x1, b.y1, b.x2, b.y2, b.hx, b.hy, cut="right")

        draw_loop(glyph.getPen(), rsx * self.thinning, sy, b.x1, b.y1, b.x2, b.y2, rhx, rhy, cut="left")

        cut_glyph = ufoLib2.objects.Glyph()
        draw_rect(
            cut_glyph.getPen(),
            b.xmid,
            yc1,
            b.x2 + 10,
            yc2,
        )
        res = BooleanGlyph(glyph).difference(BooleanGlyph(cut_glyph))
        res.draw(pen)

        draw_rect(
            pen,
            b.x1 + self.xmid_ratio * b.width,
            yc1 - msy,
            b.x2 - sx / 2,
            yc1,
        )
