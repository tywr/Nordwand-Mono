from abc import ABC, abstractmethod
from dataclasses import replace

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.transformPen import TransformPen

from nordwand_mono.config import FontConfig
from nordwand_mono.glyphs import Glyph
from nordwand_mono.draw.rect import draw_rect


class CurrencyGlyph(Glyph, ABC):
    """Define common class variables for all currency signs, drawn as a base
    character (`draw_base`) with bars added on top of it (`draw_bars`): the
    strokes of the bars, the gap between the bars of the double barred ones,
    and where the bars sit on the base."""

    offset = 0
    width_ratio = 1
    vertical_ratio = 0.85
    # Vertical bars ($, ¢): width relative to the weight's stem, and share
    # of its growth past the regular weight that is kept
    vertical_stroke_ratio = 0.8
    vertical_stroke_dampening = 0.8
    # Horizontal bars (£, €, ¥), the same relative to the weight's bar
    horizontal_stroke_ratio = 1.0
    horizontal_stroke_dampening = 0.8
    # Space between double bars (€, ¥), relative to the cap height
    stroke_gap = 0.12
    # Length of the vertical bars past the base, relative to its height
    overflow_ratio = 0.25
    # Length of the horizontal bars, relative to the width of the base
    bar_length = 0.75
    # Shifts of the bars from the middle of the base, relative to its width
    # (vertical bar, to the right) and to its height (horizontal bars, up)
    vertical_bar_offset = 0
    horizontal_bar_offset = 0

    @abstractmethod
    def draw_base(self, pen, dc) -> None:
        """The character the bars go through, standing on the baseline."""

    def draw_bars(self, pen, dc):
        """The bars, drawn after the base with the draw_*_bar methods. None
        by default."""

    def draw(self, pen, dc):
        recording = RecordingPen()
        self.draw_scaled_base(recording, dc)
        bounds = BoundsPen(None)
        recording.replay(bounds)
        # (x1, y1, x2, y2) of the base, where the bars are placed
        self.base_bounds = bounds.bounds
        recording.replay(pen)
        self.draw_bars(pen, dc)

    def draw_scaled_base(self, pen, dc):
        """The base drawn for a cap height of `vertical_ratio` of the cap
        height, which keeps its strokes, and centered between the baseline
        and the cap height."""
        if self.vertical_ratio is None:
            self.draw_base(pen, dc)
            return
        recording = RecordingPen()
        self.draw_base(recording, replace(dc, cap=self.vertical_ratio * dc.cap))
        bounds = BoundsPen(None)
        recording.replay(bounds)
        _, y1, _, y2 = bounds.bounds
        dy = (dc.cap - y1 - y2) / 2
        recording.replay(TransformPen(pen, (1, 0, 0, 1, 0, dy)))

    def bar_strokes(self, dc):
        """Strokes (vertical, horizontal) of the bars, damped as in
        `get_strokes`."""

        def damp(stroke, default, dampening):
            return max(0, dampening * (stroke - default)) + min(default, stroke)

        sv = self.vertical_stroke_ratio * damp(
            dc.stroke_x, dc.default_stroke, self.vertical_stroke_dampening
        )
        sh = self.horizontal_stroke_ratio * damp(
            dc.stroke_y, FontConfig.stroke_y, self.horizontal_stroke_dampening
        )
        return sv, sh

    def draw_single_vertical_bar(self, pen, dc):
        """A bar sticking out of the top and the bottom of the base, by
        `overflow_ratio` of its height, and reaching half a stroke into it."""
        x1, y1, x2, y2 = self.base_bounds
        sv, _ = self.bar_strokes(dc)
        x = (x1 + x2) / 2 + self.vertical_bar_offset * (x2 - x1)
        dh = self.overflow_ratio * (y2 - y1)
        overlap = dc.stroke_y / 2
        draw_rect(pen, x - sv / 2, y2 - overlap, x + sv / 2, y2 + dh)
        draw_rect(pen, x - sv / 2, y1 - dh, x + sv / 2, y1 + overlap)

    def horizontal_bar_middle(self):
        """Height of the middle of the horizontal bars."""
        _, y1, _, y2 = self.base_bounds
        return (y1 + y2) / 2 + self.horizontal_bar_offset * (y2 - y1)

    def horizontal_bar_ends(self, x1=None):
        """Ends of the horizontal bars, `bar_length` of the width of the base
        long, starting at x1 or centered on the base."""
        bx1, _, bx2, _ = self.base_bounds
        length = self.bar_length * (bx2 - bx1)
        if x1 is None:
            x1 = (bx1 + bx2 - length) / 2
        return x1, x1 + length

    def draw_single_horizontal_bar(self, pen, dc, x1=None):
        """A bar across the base, starting at x1 or centered on it."""
        x1, x2 = self.horizontal_bar_ends(x1)
        _, sh = self.bar_strokes(dc)
        y = self.horizontal_bar_middle()
        draw_rect(pen, x1, y - sh / 2, x2, y + sh / 2)

    def draw_double_horizontal_bar(self, pen, dc, x1=None):
        """Two bars across the base, `stroke_gap` apart, starting at x1 or
        centered on it."""
        x1, x2 = self.horizontal_bar_ends(x1)
        _, sh = self.bar_strokes(dc)
        y = self.horizontal_bar_middle()
        g = self.stroke_gap * dc.cap
        draw_rect(pen, x1, y - g / 2 - sh, x2, y - g / 2)
        draw_rect(pen, x1, y + g / 2, x2, y + g / 2 + sh)
