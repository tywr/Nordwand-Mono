from nordwand_mono.glyphs.special.greater_than_sign import GreaterThenSignGlyph


class GreaterThenSign2Glyph(GreaterThenSignGlyph):
    name = "greater_than_sign_2"
    font_feature = {"ss03": 1}
    alternative_character_comment = "Also changes the arrow ligatures"
    span = {400: 0.85, 700: 0.877}
    stroke_ratio = 1
