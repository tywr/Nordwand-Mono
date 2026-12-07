from nordwand_mono.glyphs.uppercase import UppercaseGlyph
from nordwand_mono.glyphs.cyrillic.lowercase.nje import CyrillicLowercaseNjeGlyph


class CyrillicUppercaseNjeGlyph(UppercaseGlyph, CyrillicLowercaseNjeGlyph):
    """The њ on the cap height. UppercaseGlyph comes first for its stroke_y_ratio."""

    name = "cyrillic_uppercase_nje"
    unicode = "0x040A"
    offset = 15
    mid_ratio = 0.54
    width_ratio = 1.2
    stroke_x_ratio = {400: 0.88, 700: 0.826}

    def body(self, dc):
        return dc.body_bounds(
            offset=self.offset,
            height="cap",
            uppercase=True,
            width_ratio=self.width_ratio,
        )
