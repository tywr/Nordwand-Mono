from nordwand_mono.draw.rect import draw_rect


def dot_size(dc, ratio, dampening=1):
    """Optically even dot (width, height) for the current weight.

    `ratio` is the dot size relative to the stroke at the regular weight.
    Growing with stroke ** dot_exponent (< 1) makes dots relatively bigger in
    thin weights and smaller in bold ones. The height borrows dot_squash of
    the x/y stroke contrast so the dot doesn't look tall.
    """
    sx = max(0, dampening * (dc.stroke_x - dc.default_stroke)) + min(
        dc.default_stroke, dc.stroke_x
    )
    sy = max(0, dampening * (dc.stroke_y - dc.default_stroke)) + min(
        dc.default_stroke, dc.stroke_y
    )
    w = ratio * dc.default_stroke * (sx / dc.default_stroke) ** dc.dot_exponent
    h = w * (sy / sx) ** dc.dot_squash
    return w, h


def draw_dot(pen, dc, x, y, ratio, dampening=1):
    """Dot centered on (x, y)."""
    w, h = dot_size(dc, ratio, dampening=dampening)
    draw_rect(pen, x - w / 2, y - h / 2, x + w / 2, y + h / 2)
    return w, h
