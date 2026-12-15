from nordwand_mono.draw.parallelogramm import draw_parallelogramm
from nordwand_mono.draw.rect import draw_rect
from nordwand_mono.glyphs import LigatureGlyph
from nordwand_mono.glyphs.special.equals_sign import EqualsSignGlyph


class NotEqualGlyph(LigatureGlyph):
    """Ligature glyph for !=: the joined `==` with a slash through the
    junction."""

    name = "not_equal_liga"
    components = ["exclamation_mark", "equals_sign"]
    feature_tags = ("dlig", "ss10")
    number_characters = 2
    slash_stroke_ratio = 0.8
    slash_height_ratio = 1.66
    slash_width_ratio = 0.45

    def draw(self, pen, dc):
        eq = EqualsSignGlyph()
        w = dc.window_width
        stroke = eq.horizontal_bar_stroke(dc)
        dent = stroke * dc.ligature_dent_stroke
        jw = stroke * dc.ligature_junction_width
        x1, _ = eq.horizontal_bar_bounds(dc)

        # Same as the start and end forms of `==` side by side
        for y in eq.horizontal_bar_heights(dc):
            draw_rect(pen, x1, y - stroke / 2, w - jw / 2, y + stroke / 2)
            draw_rect(pen, w - jw / 2, y - dent / 2, w + jw / 2, y + dent / 2)
            draw_rect(pen, w + jw / 2, y - stroke / 2, 2 * w - x1, y + stroke / 2)

        b = dc.body_bounds(offset=0, height="x_height")
        h = self.slash_height_ratio * b.height
        sw = self.slash_width_ratio * w
        s = self.slash_stroke_ratio * dc.stroke_x
        draw_parallelogramm(
            pen, s, w - sw / 2, dc.math - h / 2, w + sw / 2, dc.math + h / 2
        )
