from nordwand_mono.glyphs.accents import Accent
from nordwand_mono.draw.loop import draw_loop


class Horn(Accent):
    """Spur growing out of the right shoulder of o and u (Vietnamese ơ, ư):
    a stroke going right, then curving up.

    Unlike most accents, `draw_at` anchors the mark by the left end of its
    bottom edge, which callers place inside the base outline so the two
    merge.
    """

    name = "horn"
    unicode = None
    generated_only = True  # Only used inside composed glyphs
    width = 0.43
    width_shift_ratio = 0.00
    height = 0.22
    stroke_y_ratio = 0.9
    stroke_x_ratio = 1.0
    stroke_y_dampening = 0.6

    def draw_at(self, pen, dc, x, y, width_ratio=None):
        """`sx` and `sy` are the base glyph's strokes, `dc`'s by default."""
        sx, sy = self.get_strokes(dc)
        wo = self.width_shift_ratio * max(0, sx - dc.default_stroke)
        w = self.width * dc.accent_width + wo
        h = self.height * dc.x_height + sy

        b = dc.body_bounds(offset=0)
        draw_loop(
            pen,
            sx,
            sy,
            x - w,
            y - sy,
            x + w,
            y + 2 * h - sy,
            b.hx * 2 * w / b.width,
            b.hy * 2 * h / b.height,
            quarter="bottom-right",
        )

    def draw(self, pen, dc):
        b = dc.body_bounds(offset=self.offset)
        self.draw_at(pen, dc, x=b.xmid, y=0.8 * dc.x_height)
