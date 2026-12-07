from nordwand_mono.glyphs.lowercase.dotted import DottedLowercaseGlyph
from nordwand_mono.glyphs.lowercase.l import LowercaseLGlyph


class LowercaseI2Glyph(DottedLowercaseGlyph, LowercaseLGlyph):
    """The l stopping at the x-height, as the iota, with the dot of the i over
    its stem"""

    name = "lowercase_i_2"
    unicode = "0x69"
    font_feature = {"cv08": 1}
    # The italic has it as its default, i_3
    regular_only = True
    alternative_character_comment = "Only applies in regular font, the italic has it by default"
    height = "x_height"
    accent_x_anchor = "stem"

    def draw_base(self, pen, dc):
        """Draw the letter without the dot (for use with accents)."""
        LowercaseLGlyph.draw(self, pen, dc)

    def dot_x(self, dc):
        return self.stem_center(dc)
