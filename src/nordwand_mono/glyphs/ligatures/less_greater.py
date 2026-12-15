from nordwand_mono.draw.chevron import draw_chevron
from nordwand_mono.glyphs import ContextualLigatureGlyph
from nordwand_mono.glyphs.special.greater_than_sign import GreaterThenSignGlyph


class LessGreaterGlyph(ContextualLigatureGlyph):
    """Ligature glyph for <>: the < and > moved together until their backs
    meet at the junction of the cells. Left alone next to another < or >,
    so `<<>>` stays apart."""

    name = "less_greater_liga"
    components = ["less_than_sign", "greater_than_sign"]
    forbidden_neighbors = ["less_than_sign", "greater_than_sign"]
    feature_tags = ("ss10",)
    number_characters = 2
    sign_class = GreaterThenSignGlyph
    overlap = {400: 1.5, 700: 1}

    def draw(self, pen, dc):
        sign = self.sign_class()
        w = dc.window_width
        b = dc.body_bounds(
            offset=sign.offset, height="x_height", width_ratio=sign.width_ratio
        )
        s, _ = sign.get_strokes(dc)
        h = dc.parenthesis_length * sign.weighted(dc, "span")
        o = self.weighted(dc, "overlap") * s / 2
        draw_chevron(pen, s, w - b.width + o, w + o, dc.math, h)
        draw_chevron(pen, s, w + b.width - o, w - o, dc.math, h)
