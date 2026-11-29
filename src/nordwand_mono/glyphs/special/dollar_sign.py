from dataclasses import replace
from fontTools.pens.transformPen import TransformPen
from nordwand_mono.glyphs import Glyph
from nordwand_mono.draw.rect import draw_rect


class DollarSignGlyph(Glyph):
    name = "dollar_sign"
    unicode = "0x24"
    offset = 0
    width_ratio = 1
    overflow_ratio = 0.2
    stroke_x_ratio = 0.8
    stroke_x_dampening = 0.8
    vertical_ratio = 0.9

    def draw_s(self, pen, dc):
        """The S the bars go through, overridable by projects reusing it."""
        from nordwand_mono.glyphs.uppercase.s import UppercaseSGlyph

        sc = UppercaseSGlyph()
        sc.draw(pen, dc)

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset, height="cap", width_ratio=self.width_ratio
        )
        sx, _ = self.get_strokes(dc)
        h = b.height * self.vertical_ratio
        # The S drawn for a cap height of h, centered on the cap height
        dy = (b.height - h) / 2
        self.draw_s(TransformPen(pen, (1, 0, 0, 1, 0, dy)), replace(dc, cap=h))

        dh = self.overflow_ratio * b.height
        draw_rect(
            pen,
            b.xmid - sx / 2,
            b.y2 - dy - sx / 2,
            b.xmid + sx / 2,
            b.y2 + dh,
        )
        draw_rect(
            pen,
            b.xmid - sx / 2,
            b.y1 - dh,
            b.xmid + sx / 2,
            b.y1 + dy + sx / 2,
        )
