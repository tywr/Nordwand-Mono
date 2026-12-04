"""Composed glyphs with the dotless letters."""

from nordwand_mono.glyphs.lowercase.dotted.i import LowercaseIGlyph
from nordwand_mono.glyphs.lowercase.dotted.i_2 import LowercaseI2Glyph
from nordwand_mono.glyphs.lowercase.dotted.i_3 import LowercaseI3Glyph
from nordwand_mono.glyphs.lowercase.dotted.j import LowercaseJGlyph


class LowercaseDotlessIGlyph(LowercaseIGlyph):
    name = "lowercase_dotlessi"
    unicode = "0x131"

    def draw(self, pen, dc):
        self.draw_base(pen, dc)


class LowercaseDotlessI2Glyph(LowercaseI2Glyph):
    name = "lowercase_dotlessi_2"
    unicode = "0x131"

    def draw(self, pen, dc):
        self.draw_base(pen, dc)


class LowercaseDotlessI3Glyph(LowercaseI3Glyph):
    name = "lowercase_dotlessi_3"
    unicode = "0x131"

    def draw(self, pen, dc):
        self.draw_base(pen, dc)


class LowercaseDotlessJGlyph(LowercaseJGlyph):
    name = "lowercase_dotlessj"
    unicode = "0x237"

    def draw(self, pen, dc):
        self.draw_base(pen, dc)
