from nordwand_mono.glyphs.uppercase import UppercaseGlyph
from nordwand_mono.draw.rect import draw_rect


class UppercaseFGlyph(UppercaseGlyph):
    name = "uppercase_f"
    unicode = "0x46"
    offset = 9
    mid_bar_ratio = 0.93
    mid_ratio = {100: 0.493, 400: 0.48, 700: 0.468}
    width_ratio=0.88

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset, height="cap", width_ratio=self.width_ratio
        )
        sx, sy = self.get_strokes(dc)
        ymid = self.weighted(dc, "mid_ratio") * b.height

        # Vertical stem
        draw_rect(pen, b.x1, b.y1, b.x1 + sx, b.y2)
        # Top bar
        draw_rect(pen, b.x1, b.y2 - sy, b.x2, b.y2)
        # Middle bar
        draw_rect(
            pen,
            b.x1,
            ymid - sy / 2,
            b.x1 + self.mid_bar_ratio * b.width,
            ymid + sy / 2,
        )
