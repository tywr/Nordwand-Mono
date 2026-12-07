import math

from nordwand_mono.draw.parallelogramm import draw_parallelogramm
from nordwand_mono.draw.polygon import draw_polygon


def draw_chevron(pen, stroke, x_tip, x_back, y, height):
    """Draw a `<` / `>` shaped point whose tip is at (x_tip, y).

    The chevron points right when x_tip > x_back and left otherwise. Its
    two strokes, of perpendicular thickness `stroke`, span `height`
    vertically, centered on `y`. Returns the (phi, delta) of the lower
    stroke, delta being the horizontal width of the tip.
    """
    points_right = x_tip > x_back
    draw_parallelogramm(
        pen,
        stroke,
        x_tip,
        y,
        x_back,
        y + height / 2,
        direction="top-left" if points_right else "top-right",
    )
    return draw_parallelogramm(
        pen,
        stroke,
        x_back,
        y - height / 2,
        x_tip,
        y,
        direction="top-right" if points_right else "top-left",
    )


def chevron_inner_edge(x_tip, x_back, height, delta, y, y_at, gap=0):
    """x of the inner edge (on the x_back side) of the strokes of a chevron
    drawn by draw_chevron, at height y_at, moved back by `gap` measured
    perpendicular to the stroke."""
    sign = 1 if x_tip > x_back else -1
    run = abs(x_tip - x_back) - delta
    t = abs(y_at - y) / (height / 2)
    shift = gap * math.hypot(run, height / 2) / (height / 2)
    return x_tip - sign * (delta + t * run + shift)


def draw_bar_to_chevrons(pen, y1, y2, y, left, right, gap):
    """Horizontal bar between y1 and y2 from `left` to `right`, each either
    an x or a chevron (x_tip, x_back, height, delta) centered on y, whose
    inner edge the bar end follows `gap` away, so the bar reads as a
    separate character."""
    ys = [y1, y, y2] if y1 < y < y2 else [y1, y2]

    def side(end):
        if isinstance(end, tuple):
            return [(chevron_inner_edge(*end, y, yy, gap), yy) for yy in ys]
        return [(end, yy) for yy in ys]

    draw_polygon(pen, side(right) + side(left)[::-1])
