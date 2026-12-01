from nordwand_mono.utils.pens import NullPen
from nordwand_mono.draw.parallelogramm import draw_parallelogramm

# Mirror factors on x and y from the top-right spine
ORIENTATIONS = {
    "top-right": (1, 1),
    "top-left": (-1, 1),
    "bottom-right": (1, -1),
    "bottom-left": (-1, -1),
}


def draw_spine(
    pen,
    sx,
    sy,
    x1,
    y1,
    x2,
    y2,
    xc,
    yc,
    hx,
    hy,
    stroke,
    junction,
    k=0.55,
    orientation="top-right",
):
    """Quarter of a bowl, from its bottom or top (x1, y1) to its side
    (x2, y2), going on into a slanted branch up to (xc, yc), heading towards
    `orientation`: "top-right" (as in the six), "top-left", "bottom-right" or
    "bottom-left". The vertical side and the branch meet at a corner hy past
    y2, rounded by a curve tangent to both, so the side blends into the
    branch. The branch has a perpendicular thickness of `stroke`.

    `junction`, from 0 to 1, places the point where the curve turns into the
    straight branch, from that corner (sharp, all straight) up to the end of
    the branch (all curve). `k` is the length of the rounding handles, as a
    share of their distance to the corner."""
    fx, fy = ORIENTATIONS[orientation]
    # Draw the top-right spine, mirrored into it and back
    x1, x2, xc = fx * x1, fx * x2, fx * xc
    y1, y2, yc = fy * y1, fy * y2, fy * yc

    yq = y2 + hy
    _, delta = draw_parallelogramm(NullPen(), stroke, x2, yq, xc, yc, no_draw=True)

    def edge(x, y, d):
        # Corner (x, y) on the side, the top of the branch shifted by d, and
        # the point at `junction` between them, where the curve meets it
        ax, ay = xc - delta + d, yc
        tx, ty = x + junction * (ax - x), y + junction * (ay - y)
        return (x, y), (tx, ty), (ax, ay)

    # The inner edge of the branch, delta to the right, crosses the inner
    # side sx to the right of the outer one
    dx, dy = xc - delta - x2, yc - yq
    (qx, qy), (tx, ty), (ax, ay) = edge(x2, yq, 0)
    (qxi, qyi), (txi, tyi), (axi, ayi) = edge(
        x2 + sx, yq + (sx - delta) * dy / dx, delta
    )
    # Inner quarter handles, scaled down with the quarter
    hxi = hx * (x1 - x2 - sx) / (x1 - x2)
    hyi = hy * (y2 - y1 - sy) / (y2 - y1)

    # Counter-clockwise: up the inner edge, down the outer one
    start = (x1, y1 + sy)
    segments = [
        [(x1 - hxi, y1 + sy), (qxi, y2 - hyi), (qxi, y2)],
        [
            (qxi, y2 + k * (qyi - y2)),
            (txi + k * (qxi - txi), tyi + k * (qyi - tyi)),
            (txi, tyi),
        ],
        [(axi, ayi)],
        [(ax, ay)],
        [(tx, ty)],
        [
            (tx + k * (qx - tx), ty + k * (qy - ty)),
            (x2, y2 + k * (qy - y2)),
            (x2, y2),
        ],
        [(x2, y2 - hy), (x1 - hx, y1), (x1, y1)],
    ]
    if fx * fy < 0:
        # A single mirror turns the contour clockwise: walk it backwards
        ends = [start] + [seg[-1] for seg in segments]
        start = ends[-1]
        segments = [
            seg[-2::-1] + [ends[i]] for i, seg in reversed(list(enumerate(segments)))
        ]

    pen.moveTo((fx * start[0], fy * start[1]))
    for seg in segments:
        seg = [(fx * x, fy * y) for x, y in seg]
        if len(seg) == 1:
            pen.lineTo(seg[0])
        else:
            pen.curveTo(*seg)
    pen.closePath()


if __name__ == "__main__":
    from fontTools.pens.areaPen import AreaPen

    # Every orientation is counter-clockwise (positive area)
    for orientation, (fx, fy) in ORIENTATIONS.items():
        pen = AreaPen()
        draw_spine(
            pen, 80, 76, fx * 300, fy * -10, fx * 64, fy * 220,
            fx * 420, fy * 730, 120, 100, 80, 0.7, orientation=orientation,
        )
        assert pen.value > 0, (orientation, pen.value)
    print("ok")
