from nordwand_mono.glyphs.currencies import CurrencyGlyph


class YenSignGlyph(CurrencyGlyph):
    name = "yen_sign"
    unicode = "0xA5"
    vertical_ratio = 0.9
    horizontal_bar_offset = -0.18

    def draw_base(self, pen, dc):
        from nordwand_mono.glyphs.uppercase.diagonal.y import UppercaseYGlyph

        UppercaseYGlyph().draw(pen, dc)

    def draw_bars(self, pen, dc):
        self.draw_double_horizontal_bar(pen, dc)
