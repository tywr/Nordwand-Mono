from nordwand_mono.glyphs.ligatures.less_greater import LessGreaterGlyph
from nordwand_mono.glyphs.special.greater_than_sign_2 import GreaterThenSign2Glyph


class LessGreater2Glyph(LessGreaterGlyph):
    """Ligature glyph for <> with the wide signs (ss03)."""

    name = "less_greater_2_liga"
    components = ["less_than_sign_2", "greater_than_sign_2"]
    forbidden_neighbors = ["less_than_sign_2", "greater_than_sign_2"]
    sign_class = GreaterThenSign2Glyph
    overlap = {400: 1, 700: 0.5}
