from nordwand_mono.glyphs import InfiniteLigatureGlyph
from nordwand_mono.draw.rect import draw_rect


class PlusSignGlyph(InfiniteLigatureGlyph):
    name = "plus_sign"
    unicode = "0x2B"
    offset = 0
    width_ratio = 1.2
    side_offset = 0.05
    stroke_x_ratio = {400: 0.92, 700: 0.845}
    expand_factor = 0.5

    def bounds(self, dc):
        return dc.body_bounds(
            offset=self.offset,
            height="cap",
            width_ratio=self.width_ratio,
            expand_factor=self.expand_factor,
        )

    def horizontal_bar_heights(self, dc):
        return (dc.math,)

    def horizontal_bar_stroke(self, dc):
        return self.get_strokes(dc)[0]

    def horizontal_bar_bounds(self, dc):
        b = self.bounds(dc)
        return b.x1, b.x2

    def draw_non_horizontal(self, pen, dc):
        b = self.bounds(dc)
        s = self.horizontal_bar_stroke(dc)
        draw_rect(
            pen,
            b.xmid - s / 2,
            dc.math - b.width / 2,
            b.xmid + s / 2,
            dc.math + b.width / 2,
        )
