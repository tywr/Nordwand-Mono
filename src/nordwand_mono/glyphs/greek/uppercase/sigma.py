from nordwand_mono.glyphs.uppercase import UppercaseGlyph
from nordwand_mono.draw.rect import draw_rect
from nordwand_mono.draw.parallelogramm import draw_parallelogramm


class GreekUppercaseSigmaGlyph(UppercaseGlyph):
    name = "greek_uppercase_sigma"
    unicode = "0x3A3"
    offset = 0
    x_mid_ratio = 0.77
    diag_stroke_ratio = 1
    diag_stroke_dampening = 0.8

    def draw(self, pen, dc):
        b = dc.body_bounds(offset=self.offset, height="cap", uppercase=True)
        sx, sy = self.get_strokes(dc)
        xmid = b.x1 + self.x_mid_ratio * b.width

        draw_rect(pen, b.x1, b.y2 - sy, b.x2, b.y2)
        draw_rect(pen, b.x1, b.y1, b.x2, b.y1 + sy)

        s = self.get_thinned_stroke(dc, self.diag_stroke_dampening) * self.diag_stroke_ratio
        draw_parallelogramm(
            pen, s, b.x1, b.y1 + sy, xmid, b.ymid, direction="top-right"
        )
        draw_parallelogramm(
            pen, s, b.x1, b.y2 - sy, xmid, b.ymid, direction="bottom-right"
        )
