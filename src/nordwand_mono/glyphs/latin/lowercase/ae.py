from dataclasses import replace

from nordwand_mono.glyphs.lowercase.a import LowercaseAGlyph
from nordwand_mono.glyphs.lowercase.round.e import LowercaseEGlyph


class LowercaseAeGlyph(LowercaseAGlyph, LowercaseEGlyph):
    """An a and an e sharing the middle stroke, each drawn by its own glyph's
    code within its half of the body."""

    name = "lowercase_ae"
    unicode = "0xE6"
    offset = 0
    width_ratio = 1.27
    mid_height = 0.52
    cap_height = 0.74
    tail_height = 0.268
    stroke_x_ratio = {400: 0.95, 700: 0.796}
    stroke_y_ratio = {400: 1.01, 700: 0.87}
    extra_cut_ratio = 0.2
    xmid_ratio = 0.5
    mid_taper = 0.75

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset,
            overshoot_top=True,
            overshoot_bottom=True,
            width_ratio=self.width_ratio,
        )
        sx, sy = self.get_strokes(dc)
        xmid = b.x1 + self.xmid_ratio * b.width

        # Each half keeps the body's o shape once rescaled
        def half(x1, x2):
            return replace(b, x1=x1, x2=x2, hx=b.hx * (x2 - x1) / b.width)

        self.draw_a(
            pen, dc, half(b.x1, xmid + sx / 2), sx, sy, stem=False, right_taper=self.mid_taper
        )
        self.draw_e(pen, dc, half(xmid - sx / 2, b.x2), sx, sy, left_taper=self.mid_taper)
