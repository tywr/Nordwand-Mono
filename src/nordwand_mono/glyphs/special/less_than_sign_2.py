from nordwand_mono.glyphs.special.greater_than_sign_2 import GreaterThenSign2Glyph
from nordwand_mono.glyphs.special.less_than_sign import LessThenSignGlyph


class LessThenSign2Glyph(LessThenSignGlyph):
    name = "less_than_sign_2"
    font_feature = {"ss03": 1}
    span = GreaterThenSign2Glyph.span
    stroke_ratio = 1
