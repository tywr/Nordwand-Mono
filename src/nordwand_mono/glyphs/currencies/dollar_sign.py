from nordwand_mono.glyphs.currencies import CurrencyGlyph


class DollarSignGlyph(CurrencyGlyph):
    name = "dollar_sign"
    unicode = "0x24"

    def draw_s(self, pen, dc):
        """The S the bars go through, overridable by projects reusing it."""
        from nordwand_mono.glyphs.uppercase.s import UppercaseSGlyph

        sc = UppercaseSGlyph()
        sc.draw(pen, dc)

    def draw_base(self, pen, dc):
        self.draw_s(pen, dc)

    def draw_bars(self, pen, dc):
        self.draw_single_vertical_bar(pen, dc)
