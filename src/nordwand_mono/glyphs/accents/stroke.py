from math import atan2, cos
from nordwand_mono.draw.polygon import draw_polygon
from nordwand_mono.glyphs.accents import Accent


class Stroke(Accent):
    """Slanted bar crossing a stem, as in ł and Ł."""

    name = "stroke"
    unicode = None
    generated_only = True  # Only used inside composed glyphs
    left = 0.5  # Reach left of the stem center, as a fraction of the body width
    right = 0.6  # Reach right of the stem center
    rise = 0.4  # Vertical rise, as a fraction of the x-height
    stroke_ratio = 1.0

    def draw_at(self, pen, dc, x, y):
        x1, x2 = x - self.left * dc.accent_width, x + self.right * dc.accent_width
        h = self.rise * dc.x_height
        y1 = y - h * self.left / (self.left + self.right)
        y2 = y1 + h
        # Vertical thickness giving a perpendicular stroke of stroke_y weight.
        t = self.stroke_ratio * dc.stroke_y / cos(atan2(h, x2 - x1))
        draw_polygon(
            pen,
            points=[
                (x1, y1 - t / 2),
                (x2, y2 - t / 2),
                (x2, y2 + t / 2),
                (x1, y1 + t / 2),
            ],
        )


class UppercaseStroke(Stroke):
    # The L stem sits at the left of the cell, so the bar reaches mostly right.
    left = 0.33
    right = 0.7
    rise = 0.4
