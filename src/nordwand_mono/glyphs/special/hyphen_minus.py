from nordwand_mono.glyphs import InfiniteLigatureGlyph


class HyphenMinusGlyph(InfiniteLigatureGlyph):
    name = "hyphen_minus"
    unicode = "0x2D"
    offset = 0
    width_ratio = 0.55
    stroke_x_ratio = 1

    def horizontal_bar_heights(self, dc):
        return (dc.math,)

    def horizontal_bar_stroke(self, dc):
        return self.get_strokes(dc)[0]

    def horizontal_bar_bounds(self, dc):
        b = dc.body_bounds(
            offset=self.offset,
            height="cap",
            width_ratio=self.width_ratio,
            expand_factor=self.expand_factor,
        )
        return b.x1, b.x2
