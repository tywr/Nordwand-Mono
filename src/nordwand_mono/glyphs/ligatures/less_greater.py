from math import hypot

from nordwand_mono.draw.parallelogramm import parallelogramm_delta
from nordwand_mono.draw.polygon import draw_polygon
from nordwand_mono.glyphs import ContextualLigatureGlyph
from nordwand_mono.glyphs.special.greater_than_sign import GreaterThenSignGlyph


class LessGreaterGlyph(ContextualLigatureGlyph):
    """Ligature glyph for <>: the < and > moved together until their backs
    meet at the junction of the cells, drawn as one stroked diamond so the
    top and bottom corners are mitered like the tips. Left alone next to
    another < or >, so `<<>>` stays apart."""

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
        y = dc.math
        # Half diagonals of the outer diamond: tips where the chevrons had
        # them, edges at the slope of the chevrons' outer edges
        a = b.width - o
        delta = parallelogramm_delta(s, 0, 0, b.width, h / 2)
        H = a * (h / 2) / (b.width - delta)
        # Inner diamond: edges moved in by the stroke, i.e. scaled about the
        # center by (r - s) / r, r being the inradius
        k = 1 - s * hypot(a, H) / (a * H)
        ai, Hi = a * k, H * k
        draw_polygon(pen, [(w - a, y), (w, y - H), (w + a, y), (w, y + H)])
        draw_polygon(pen, [(w - ai, y), (w, y + Hi), (w + ai, y), (w, y - Hi)])
