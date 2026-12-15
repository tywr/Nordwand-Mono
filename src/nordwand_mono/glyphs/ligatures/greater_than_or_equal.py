from nordwand_mono.glyphs.ligatures.less_than_or_equal import LessThanOrEqualGlyph


class GreaterThanOrEqualGlyph(LessThanOrEqualGlyph):
    """Ligature glyph for >=, the mirror of <=."""

    name = "greater_than_or_equal_liga"
    components = ["greater_than_sign", "equals_sign"]
    points_right = True
