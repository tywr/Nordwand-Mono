from nordwand_mono.glyphs.currencies import CurrencyGlyph


class YenSignGlyph(CurrencyGlyph):
    name = "yen_sign"
    unicode = "0xA5"
    # The bars sit on the stem, below the arms
    horizontal_bar_offset = -0.14

    def draw_base(self, pen, dc):
        from nordwand_mono.glyphs.uppercase.diagonal.y import UppercaseYGlyph

        UppercaseYGlyph().draw(pen, dc)

    def draw_bars(self, pen, dc):
        self.draw_double_horizontal_bar(pen, dc)
