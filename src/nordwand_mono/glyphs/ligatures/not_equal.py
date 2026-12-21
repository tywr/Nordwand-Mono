from nordwand_mono.draw.parallelogramm import draw_parallelogramm, parallelogramm_delta
from nordwand_mono.draw.polygon import draw_polygon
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
    # Middle of the slash, in window widths from the left
    slash_center = 1
    # Whether the bars start at the left edge of the slash instead of
    # running through it
    bars_from_slash = False

    def draw(self, pen, dc):
        eq = EqualsSignGlyph()
        w = dc.window_width
        stroke = eq.horizontal_bar_stroke(dc)
        dent = stroke * dc.ligature_dent_stroke
        jw = stroke * dc.ligature_junction_width
        x1, _ = eq.horizontal_bar_bounds(dc)

        b = dc.body_bounds(offset=0, height="x_height")
        h = self.slash_height_ratio * b.height
        sw = self.slash_width_ratio * w
        s = self.slash_stroke_ratio * dc.stroke_x
        xc = self.weighted(dc, "slash_center") * w
        sx1, sy1 = xc - sw / 2, dc.math - h / 2
        sx2, sy2 = xc + sw / 2, dc.math + h / 2

        def slash_left(y):
            # Left edge of the slash, from (sx1, sy1) to (sx2 - delta, sy2)
            delta = parallelogramm_delta(s, sx1, sy1, sx2, sy2)
            return sx1 + (y - sy1) / (sy2 - sy1) * (sx2 - delta - sx1)

        # Same as the start and end forms of `==` side by side
        for y in eq.horizontal_bar_heights(dc):
            y1, y2 = y - stroke / 2, y + stroke / 2
            if self.bars_from_slash:
                xa, xb = slash_left(y1), slash_left(y2)
                xj = w - jw / 2
                draw_polygon(pen, [(xa, y1), (xj, y1), (xj, y2), (xb, y2)])
            else:
                draw_rect(pen, x1, y1, w - jw / 2, y2)
            draw_rect(pen, w - jw / 2, y - dent / 2, w + jw / 2, y + dent / 2)
            draw_rect(pen, w + jw / 2, y1, 2 * w - x1, y2)

        draw_parallelogramm(pen, s, sx1, sy1, sx2, sy2)


class SlashEqualGlyph(NotEqualGlyph):
    """Ligature glyph for /=: the != with its slash on the left part, the
    bars starting from it."""

    name = "slash_equal_liga"
    components = ["solidus", "equals_sign"]
    slash_center = 0.35
    bars_from_slash = True
