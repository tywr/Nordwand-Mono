from nordwand_mono.glyphs.lowercase.dotted.i_2 import LowercaseI2Glyph


class LowercaseI3Glyph(LowercaseI2Glyph):
    """Italic version of i"""

    name = "lowercase_i_3"
    unicode = "0x69"
    default_italic = True
    # Not the cv08 alternate of the regular it inherits from
    font_feature = None
    regular_only = False
    alternative_character_comment = None
