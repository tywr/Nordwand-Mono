from nordwand_mono.glyphs.cyrillic.lowercase.lje import CyrillicLowercaseLjeGlyph
from nordwand_mono.glyphs.cyrillic.uppercase.nje import CyrillicUppercaseNjeGlyph


class CyrillicUppercaseLjeGlyph(CyrillicUppercaseNjeGlyph, CyrillicLowercaseLjeGlyph):
    """The љ on the cap height: the body of Њ, the л of љ."""

    name = "cyrillic_uppercase_lje"
    unicode = "0x0409"
    offset = 5
    corner_ratio = 0.30
    width_ratio = 1.28
