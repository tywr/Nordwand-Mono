from nordwand_mono.glyphs.ligatures.left_arrow import LeftArrowGlyph
from nordwand_mono.glyphs.ligatures.right_arrow_2 import RightArrow2Glyph


class LeftArrow2Glyph(LeftArrowGlyph):
    """Ligature glyph for <- with the wide `ss03` arrow head"""

    name = "left_arrow_liga_2"
    components = ["less_than_sign_2", "hyphen_minus"]
    mirrored_class = RightArrow2Glyph
