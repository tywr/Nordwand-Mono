from nordwand_mono.glyphs.lowercase.square.m import LowercaseMGlyph


class LowercaseM2Glyph(LowercaseMGlyph):
    """The m with its middle stem running down to the baseline"""

    name = "lowercase_m_2"
    font_feature = {"cv12": 1, "ss01": 1}
    mid_len = 1.0
    stroke_x_ratio = {400: 0.88, 700: 0.826}
