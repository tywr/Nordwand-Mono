from nordwand_mono.glyphs.ligatures.double_left_right_arrow import (
    DoubleLeftRightArrowGlyph,
)
from nordwand_mono.glyphs.special.greater_than_sign_2 import GreaterThenSign2Glyph


class DoubleLeftRightArrow2Glyph(DoubleLeftRightArrowGlyph):
    """Ligature glyph for <=> with the wide `ss03` arrow heads"""

    name = "double_left_right_arrow_liga_2"
    components = ["less_than_sign_2", "equals_sign", "greater_than_sign_2"]
    head_class = GreaterThenSign2Glyph
