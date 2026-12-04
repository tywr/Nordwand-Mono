from nordwand_mono.glyphs.lowercase.dotted import DottedLowercaseGlyph
from nordwand_mono.glyphs.lowercase.l import LowercaseLGlyph


class LowercaseI2Glyph(DottedLowercaseGlyph, LowercaseLGlyph):
    """The l stopping at the x-height, as the iota, with the dot of the i over
    its stem"""

    name = "lowercase_i_2"
    unicode = "0x69"
    default_italic = True
    height = "x_height"
    # Accents over the stem, which is off the middle of the body
    accent_x_anchor = "stem"

    def draw_base(self, pen, dc):
        """Draw the letter without the dot (for use with accents)."""
        LowercaseLGlyph.draw(self, pen, dc)

    def dot_x(self, dc):
        return self.stem_center(dc)
