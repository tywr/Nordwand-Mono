from abc import ABC
from dataclasses import replace

import ufoLib2
from fontTools.pens.transformPen import TransformPen

from nordwand_mono.draw.rect import draw_rect
from nordwand_mono.glyphs import Glyph
from nordwand_mono.glyphs.composed import _italic_base


class JointGlyph(Glyph, ABC):
    """Two existing glyphs side by side in a single cell (digraphs such as
    ʧ). Each one is squeezed horizontally to fill its share of the body
    bounds: the left one the first `scale_left` of the body width (0.5 splits
    it 50/50), the right one the rest. They are drawn with a thicker vertical
    stroke beforehand, so their stems keep the stroke width of the font once
    squeezed. `overlap` extends the right one leftwards by that fraction of
    the body width, e.g. to join a bar of the left glyph to a stem of the
    right one.

    The stroke ratios and dampening of the joint glyph apply to the strokes
    of the whole drawing: the two glyphs draw with them as the weight's
    strokes, their own ratios and dampening on top."""

    left_class = None
    right_class = None
    offset = 0
    width_ratio = 1
    overlap = 0
    scale_left = 0.5
    # Attributes set on the right glyph, e.g. to leave out a part of it
    right_attrs = {}

    def _outline(self, glyph_class, dc):
        attrs = self.right_attrs if glyph_class is self.right_class else {}
        if dc.italic:
            glyph_class = _italic_base(glyph_class)
        glyph = ufoLib2.objects.Glyph()
        instance = glyph_class()
        instance.__dict__.update(attrs)
        instance.draw(glyph.getPen(), dc)
        x1, _, x2, _ = glyph.getBounds()
        return glyph, x1, x2

    def _spans(self, b, overlap):
        """Horizontal extent (x1, x2) of the left and the right glyph."""
        xj = b.x1 + self.scale_left * b.width
        return (b.x1, xj), (xj - overlap * b.width, b.x2)

    def _scales(self, b, parts, overlap):
        return [
            (s2 - s1) / (x2 - x1)
            for (s1, s2), (_, x1, x2) in zip(self._spans(b, overlap), parts)
        ]

    def extra_draw(self, pen, dc):
        """Drawn after the two glyphs, with `dc` already through `stroked`:
        its strokes are this glyph's, not to go through get_strokes again"""

    def stroked(self, dc):
        """`dc` with the strokes of this glyph, for everything it draws"""
        sx, sy = self.get_strokes(dc)
        return replace(dc, stroke_x=sx, stroke_y=sy)

    def draw(self, pen, dc):
        dc = self.stroked(dc)
        b = dc.body_bounds(
            offset=self.offset,
            width_ratio=self.width_ratio,
            min_margin=dc.min_margin_lowercase,
        )
        overlap=self.weighted(dc, "overlap")
        classes = (self.left_class, self.right_class)
        scales = self._scales(b, [self._outline(c, dc) for c in classes], overlap)
        # Redraw with the stems thickened by the inverse of each squeeze
        parts = [
            self._outline(c, replace(dc, stroke_x=dc.stroke_x / scale))
            for c, scale in zip(classes, scales)
        ]
        scales = self._scales(b, parts, overlap)

        for (glyph, x1, _), scale, (s1, _) in zip(parts, scales, self._spans(b, overlap)):
            glyph.draw(TransformPen(pen, (scale, 0, 0, 1, s1 - scale * x1, 0)))

        self.extra_draw(pen, dc)


class LeftBarJointGlyph(JointGlyph):
    """A solid vertical bar of the stroke width on the left of the body
    bounds, from the baseline to the ascent, joined to `right_class` squeezed
    into the remaining space (digraphs such as ɮ). `overlap` extends the
    right glyph leftwards by that fraction of the body width."""

    def draw(self, pen, dc):
        dc = self.stroked(dc)
        b = dc.body_bounds(
            offset=self.offset,
            width_ratio=self.width_ratio,
            min_margin=dc.min_margin_lowercase,
        )
        draw_rect(pen, b.x1, 0, b.x1 + dc.stroke_x, dc.ascent)

        s1 = b.x1 + dc.stroke_x - self.overlap * b.width
        _, x1, x2 = self._outline(self.right_class, dc)
        scale = (b.x2 - s1) / (x2 - x1)
        # Redraw with the stems thickened by the inverse of the squeeze
        glyph, x1, x2 = self._outline(
            self.right_class, replace(dc, stroke_x=dc.stroke_x / scale)
        )
        scale = (b.x2 - s1) / (x2 - x1)
        glyph.draw(TransformPen(pen, (scale, 0, 0, 1, s1 - scale * x1, 0)))

        self.extra_draw(pen, dc)
