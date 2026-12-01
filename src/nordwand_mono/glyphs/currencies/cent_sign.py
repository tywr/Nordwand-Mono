from nordwand_mono.glyphs.currencies import CurrencyGlyph


class CentSignGlyph(CurrencyGlyph):
    name = "cent_sign"
    unicode = "0xA2"

    def draw_base(self, pen, dc):
        from nordwand_mono.glyphs.lowercase.round.c import LowercaseCGlyph

        LowercaseCGlyph().draw(pen, dc)

    def draw_bars(self, pen, dc):
        self.draw_single_vertical_bar(pen, dc)
