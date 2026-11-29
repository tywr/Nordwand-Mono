from nordwand_mono.draw.polygon import draw_polygon


def draw_crotch_trap(pen, apex, upper, lower, depth, height):
    """Ink trap for a crotch where two straight edges meet at `apex`: the edge
    from `apex` towards `upper` (above it) and the edge from `apex` towards
    `lower` (below it). Draws, as a shape to cut away, a triangle that pushes
    the crotch `depth` units further in (positive: to the right, negative: to
    the left) and tapers back to the original edges `height` units above and
    below the apex, so the strokes meeting there keep the weight of one."""
    ax, ay = apex

    def along(far, dy):
        return ax + (far[0] - ax) * dy / (far[1] - ay)

    draw_polygon(
        pen,
        points=[
            (ax + depth, ay),
            (along(upper, height), ay + height),
            (along(lower, -height), ay - height),
        ],
    )
