from dataclasses import dataclass, field
from math import hypot

from fontTools.misc.bezierTools import calcCubicArcLength, splitCubicAtT

from nordwand_mono.utils.pens import NullPen
from nordwand_mono.draw.parallelogramm import draw_parallelogramm

# Mirror factors on x and y from the top-right spine
ORIENTATIONS = {
    "top-right": (1, 1),
    "top-left": (-1, 1),
    "bottom-right": (1, -1),
    "bottom-left": (-1, -1),
}

# fontTools' default arc length tolerance is off by a few tenths of a unit
ARC_TOLERANCE = 1e-6


def _cubic_point_at(p0, p1, p2, p3, d):
    """Point at an arc length d along a cubic, by bisection on t."""
    lo, hi = 0.0, 1.0
    for _ in range(30):
        t = (lo + hi) / 2
        half = splitCubicAtT(p0, p1, p2, p3, t)[0]
        if calcCubicArcLength(*half, tolerance=ARC_TOLERANCE) < d:
            lo = t
        else:
            hi = t
    return splitCubicAtT(p0, p1, p2, p3, (lo + hi) / 2)[0][-1]


@dataclass
class Spine:
    """What draw_spine drew, in the glyph's frame. `outer` and `inner` are
    the edges of the spine from the side of the bowl to the end of the
    branch: a cubic (4 points) where the side bends, then the end of the
    straight branch. The outer edge starts at (x2, y2) and the inner one
    ends at (xc, yc)."""

    x1: float
    y1: float
    x2: float
    y2: float
    xc: float
    yc: float
    hx: float
    hy: float
    stroke: float
    junction_ratio: float
    k: float
    orientation: str
    delta: float  # horizontal width of the end of the branch
    theta: float  # angle of the branch from vertical, in radians
    outer: tuple
    inner: tuple
    outer_length: float = field(init=False)
    inner_length: float = field(init=False)

    def __post_init__(self):
        self.outer_length = self._length("outer")
        self.inner_length = self._length("inner")

    def _length(self, side):
        cubic, end = getattr(self, side)
        return calcCubicArcLength(*cubic, tolerance=ARC_TOLERANCE) + hypot(
            end[0] - cubic[3][0], end[1] - cubic[3][1]
        )

    @property
    def length(self):
        return self.outer_length

    def point(self, dx, side="outer"):
        """Point at a distance dx along the `side` ("outer" or "inner")
        edge, from the side of the bowl (dx=0, (x2, y2) on the outer edge)
        to the end of the branch."""
        cubic, end = getattr(self, side)
        if not 0 <= dx <= getattr(self, f"{side}_length"):
            raise ValueError(f"dx={dx} is off the {side} edge of the spine")
        curve_length = calcCubicArcLength(*cubic, tolerance=ARC_TOLERANCE)
        if dx <= curve_length:
            return _cubic_point_at(*cubic, dx)
        (tx, ty), (ax, ay) = cubic[3], end
        u = (dx - curve_length) / hypot(ax - tx, ay - ty)
        return (tx + u * (ax - tx), ty + u * (ay - ty))


def draw_spine(
    pen,
    stroke,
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
    junction,
    k=0.55,
    orientation="top-right",
    inner_hy=None,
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
    share of their distance to the corner. `inner_hy` replaces the handle
    leaving the inner side towards the branch, e.g. to match the handle of
    the inner curve of the bowl the spine runs into.

    Returns the Spine, to find points along it."""
    args = (x1, y1, x2, y2, xc, yc, hx, hy, stroke, junction, k, orientation)
    fx, fy = ORIENTATIONS[orientation]
    # Draw the top-right spine, mirrored into it and back
    x1, x2, xc = fx * x1, fx * x2, fx * xc
    y1, y2, yc = fy * y1, fy * y2, fy * yc

    yq = y2 + hy
    theta, delta = draw_parallelogramm(
        NullPen(), stroke, x2, yq, xc, yc, no_draw=True
    )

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
    if inner_hy is None:
        inner_hy = k * (qyi - y2)

    # Counter-clockwise: up the inner edge, down the outer one
    start = (x1, y1 + sy)
    segments = [
        [(x1 - hxi, y1 + sy), (qxi, y2 - hyi), (qxi, y2)],
        [
            (qxi, y2 + inner_hy),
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

    def mirror(*points):
        return tuple((fx * x, fy * y) for x, y in points)

    outer = (
        mirror(
            (x2, y2),
            (x2, y2 + k * (qy - y2)),
            (tx + k * (qx - tx), ty + k * (qy - ty)),
            (tx, ty),
        ),
        *mirror((ax, ay)),
    )
    inner = (
        mirror(
            (qxi, y2),
            (qxi, y2 + inner_hy),
            (txi + k * (qxi - txi), tyi + k * (qyi - tyi)),
            (txi, tyi),
        ),
        *mirror((axi, ayi)),
    )
    return Spine(*args, delta, theta, outer, inner)


if __name__ == "__main__":
    from fontTools.pens.areaPen import AreaPen

    # Every orientation is counter-clockwise (positive area)
    for orientation, (fx, fy) in ORIENTATIONS.items():
        pen = AreaPen()
        spine = draw_spine(
            pen, 80, 80, 76, fx * 300, fy * -10, fx * 64, fy * 220,
            fx * 420, fy * 730, 120, 100, 0.7, orientation=orientation,
        )
        assert pen.value > 0, (orientation, pen.value)
        # The edges run from (x2, y2) on the outer one to (xc, yc) on the inner
        x, y = spine.point(0)
        assert abs(x - fx * 64) < 1e-3 and abs(y - fy * 220) < 1e-3
        x, y = spine.point(spine.inner_length, side="inner")
        assert abs(x - fx * 420) < 1e-3 and abs(y - fy * 730) < 1e-3
        # Points are evenly spaced along the edge: n equal steps add up to
        # its length
        n = 200
        points = [spine.point(spine.length * i / n) for i in range(n + 1)]
        steps = [hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(points, points[1:])]
        assert abs(sum(steps) - spine.length) < 0.5, (sum(steps), spine.length)
        assert max(steps) - min(steps) < 1e-2, (min(steps), max(steps))
    print("ok")
