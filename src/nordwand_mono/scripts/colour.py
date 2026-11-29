"""Shared measurements for the colour scripts (colour_audit, glyph_colour,
colour_heatmap, outline_overlay, colour_proof).

Typographic colour is how dark a glyph reads in running text. Two numbers
describe it here, both comparable across fonts and weights:

- density: the glyph's ink area divided by the mean ink area of its group
  (capitals, lowercase, digits or symbols). A letter well above its peers
  reads as a dark spot; well below, as a pale one.
- hot spot: the peak of the glyph's outline blurred at about one stem width
  (a Gaussian with sigma = 0.9 x the H stem), divided by the same peak for H
  (n for lowercase). This is a knot as the eye sees it when squinting: where
  strokes pile up in one place, even if the glyph's total ink is normal.

Outlines are rasterized without hinting at 0.2 px per font unit, 4x
supersampled, from overlap-free paths, so fonts built by any tool compare
fairly. Shapes from this repository's glyph classes go through the same code
(see glyph_colour), so a change can be measured before building the font.
"""

import math

import numpy as np
import pathops
from fontTools.pens.basePen import BasePen
from fontTools.ttLib import TTFont
from PIL import Image, ImageChops, ImageDraw

PX_PER_UNIT = 0.2  # raster scale for the hot-spot measure, per font unit
SUPERSAMPLE = 4
BLUR_STEMS = 0.9  # Gaussian sigma, in H stem widths

GROUPS = {
    "upper": ("ABCDEFGHIJKLMNOPQRSTUVWXYZ", "H"),
    "lower": ("abcdefghijklmnopqrstuvwxyz", "n"),
    "digit": ("0123456789", "H"),
    "symbol": ("@#%&$*+=<>{}[]()/\\|~^_-:;!?", "H"),
}


def group_of(ch):
    """Group a character is measured against. Characters outside the Latin
    groups (Cyrillic, Greek, accented letters) are measured against the Latin
    capitals or lowercase, by case."""
    for name, (chars, _) in GROUPS.items():
        if ch in chars:
            return name
    return "upper" if ch.isupper() else "lower"


class PolyPen(BasePen):
    """Flattens outlines into polygons: one list of (x, y) per contour."""

    def __init__(self, glyph_set=None, steps=12):
        super().__init__(glyph_set)
        self.polys, self.current, self.steps = [], [], steps

    def _moveTo(self, p):
        self.current = [p]

    def _lineTo(self, p):
        self.current.append(p)

    def _curveToOne(self, a, b, c):
        p0, n = self.current[-1], self.steps
        for i in range(1, n + 1):
            t = i / n
            u = 1 - t
            self.current.append(
                tuple(
                    u**3 * p0[k]
                    + 3 * u * u * t * a[k]
                    + 3 * u * t * t * b[k]
                    + t**3 * c[k]
                    for k in (0, 1)
                )
            )

    def _qCurveToOne(self, a, b):
        p0, n = self.current[-1], self.steps
        for i in range(1, n + 1):
            t = i / n
            u = 1 - t
            self.current.append(
                tuple(u * u * p0[k] + 2 * u * t * a[k] + t * t * b[k] for k in (0, 1))
            )

    def _closePath(self):
        if self.current:
            self.polys.append(self.current)
        self.current = []

    _endPath = _closePath


def polygons(path):
    pen = PolyPen()
    path.draw(pen)
    return pen.polys


def simplified(path):
    """Overlap-free copy of a pathops path, so areas and rasters count each
    point of ink once."""
    out = pathops.Path(path)
    out.simplify(fix_winding=True)
    return out


def glyph_class_path(glyph, dc):
    """Overlap-free outline of a glyph class instance at a DrawConfig."""
    path = pathops.Path()
    glyph.draw(path.getPen(), dc)
    return simplified(path)


def rasterize(path, px_per_unit=PX_PER_UNIT, box=None, margin=0):
    """Coverage raster (floats 0-1) of a path. `box` = (xmin, ymin, xmax,
    ymax) in font units, defaulting to the path's bounds; `margin` adds that
    many font units on each side."""
    polys = polygons(path)
    if box is None:
        xs = [x for p in polys for x, _ in p] or [0]
        ys = [y for p in polys for _, y in p] or [0]
        box = (min(xs), min(ys), max(xs), max(ys))
    x0, y0, x1, y1 = box[0] - margin, box[1] - margin, box[2] + margin, box[3] + margin
    s = px_per_unit * SUPERSAMPLE
    w = max(1, math.ceil((x1 - x0) * px_per_unit)) * SUPERSAMPLE
    h = max(1, math.ceil((y1 - y0) * px_per_unit)) * SUPERSAMPLE
    mask = Image.new("1", (w, h), 0)
    for poly in polys:
        if len(poly) < 3:
            continue
        contour = Image.new("1", (w, h), 0)
        ImageDraw.Draw(contour).polygon(
            [((x - x0) * s, (y1 - y) * s) for x, y in poly], fill=1
        )
        mask = ImageChops.logical_xor(mask, contour)
    a = np.asarray(mask.convert("L"), dtype=float) / 255
    return a.reshape(h // SUPERSAMPLE, SUPERSAMPLE, w // SUPERSAMPLE, SUPERSAMPLE).mean(
        axis=(1, 3)
    )


def gaussian_blur(a, sigma):
    """Separable Gaussian blur; the input needs a margin of 4 sigma."""
    r = max(1, math.ceil(4 * sigma))
    x = np.arange(-r, r + 1)
    k = np.exp(-(x**2) / (2 * sigma * sigma))
    k /= k.sum()
    a = np.apply_along_axis(np.convolve, 1, a, k, mode="same")
    return np.apply_along_axis(np.convolve, 0, a, k, mode="same")


def blur_sigma_units(stem):
    return BLUR_STEMS * stem


def peak(path, stem):
    """Densest spot of a path: the maximum of its blurred raster."""
    sigma_units = blur_sigma_units(stem)
    a = rasterize(path, margin=4 * sigma_units + 10)
    return float(gaussian_blur(a, sigma_units * PX_PER_UNIT).max())


def runs_at(path, y):
    """Lengths of the ink runs along the horizontal line at height y."""
    xs = []
    for poly in polygons(path):
        for (ax, ay), (bx, by) in zip(poly, poly[1:] + poly[:1]):
            if (ay <= y < by) or (by <= y < ay):
                xs.append(ax + (y - ay) * (bx - ax) / (by - ay))
    xs.sort()
    return [b - a for a, b in zip(xs[::2], xs[1::2])]


class FontSample:
    """A font file, with what the measurements need from it."""

    def __init__(self, path):
        self.path = str(path)
        self.font = TTFont(self.path)
        self.glyph_set = self.font.getGlyphSet()
        self.cmap = self.font.getBestCmap()
        self.upm = self.font["head"].unitsPerEm
        self._paths = {}
        h = self.path_for("H")
        cap = getattr(self.font["OS/2"], "sCapHeight", 0) or path_bounds(h)[3]
        self.cap = cap
        self.stem = runs_at(h, 0.25 * cap)[0]
        self._ref_peaks = {}
        self._peaks = {}

    def has(self, ch):
        return ord(ch) in self.cmap

    def glyph_name(self, ch):
        return self.cmap[ord(ch)]

    def path_for(self, ch):
        if ch not in self._paths:
            path = pathops.Path()
            self.glyph_set[self.glyph_name(ch)].draw(
                path.getPen(glyphSet=self.glyph_set)
            )
            self._paths[ch] = simplified(path)
        return self._paths[ch]

    def area(self, ch):
        return abs(self.path_for(ch).area)

    def ref_peak(self, group):
        ref = GROUPS[group][1]
        if ref not in self._ref_peaks:
            self._ref_peaks[ref] = self.peak(ref)
        return self._ref_peaks[ref]

    def group_mean(self, group):
        chars = [c for c in GROUPS[group][0] if self.has(c)]
        return sum(self.area(c) for c in chars) / len(chars)

    def peak(self, ch):
        if ch not in self._peaks:
            self._peaks[ch] = peak(self.path_for(ch), self.stem)
        return self._peaks[ch]

    def measure(self, ch):
        """(density, hot spot) of a character, or None if the font lacks it."""
        if not self.has(ch):
            return None
        group = group_of(ch)
        return (
            self.area(ch) / self.group_mean(group),
            self.peak(ch) / self.ref_peak(group),
        )

    def same_shape(self, other, ch):
        """Whether `other` draws `ch` with the same outline, judged by its ink
        area and raw densest spot."""
        return (
            abs(self.area(ch) - other.area(ch)) <= 1e-6 * max(1, other.area(ch))
            and abs(self.peak(ch) - other.peak(ch)) <= 1e-9
        )

    def style_name(self):
        name = self.font["name"]
        return (name.getDebugName(17) or name.getDebugName(2) or "").strip()


def path_bounds(path):
    xs = [x for p in polygons(path) for x, _ in p]
    ys = [y for p in polygons(path) for _, y in p]
    return min(xs), min(ys), max(xs), max(ys)


def flags(value, refs, tolerance=0.03):
    """Flags for a (density, hot spot) pair against reference pairs: 'dark'
    or 'light' when the density is outside the references' range by more
    than `tolerance`, 'knot' when the hot spot is above it."""
    if value is None or not refs:
        return []
    d, h = value
    out = []
    if d > max(r[0] for r in refs) + tolerance:
        out.append("dark")
    if d < min(r[0] for r in refs) - tolerance:
        out.append("light")
    if h > max(r[1] for r in refs) + tolerance:
        out.append("knot")
    return out


def label_font(size):
    """A Pillow font for labels in the images: DejaVu Sans, shipped with
    matplotlib."""
    from matplotlib import font_manager
    from PIL import ImageFont

    path = font_manager.findfont(font_manager.FontProperties(family="DejaVu Sans"))
    return ImageFont.truetype(path, size)


def parse_labels(text, paths):
    """Labels for images: comma-separated --labels, else the fonts' full
    names."""
    if text:
        labels = [part.strip() for part in text.split(",")]
        if len(labels) != len(paths):
            raise SystemExit(f"--labels has {len(labels)} names for {len(paths)} fonts")
        return labels
    return [TTFont(p)["name"].getDebugName(4) for p in paths]
