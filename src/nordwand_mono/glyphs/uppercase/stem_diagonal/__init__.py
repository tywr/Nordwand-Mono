from abc import ABC
from nordwand_mono.glyphs.uppercase import UppercaseGlyph


class StemDiagonalUppercaseGlyph(UppercaseGlyph, ABC):
    """M, N: two stems joined by thinner diagonals, with ink traps where the
    diagonals leave the stems"""

    height = "cap"
    overlap = 0.33
    inner_stroke_ratio = 0.85
    section_height = 0.5
    inner_stroke_dampening = 0.8
    inner_stroke_cutoff = 70
    stroke_x_ratio = {400: 1, 700: 0.919}

    def body(self, dc):
        return dc.body_bounds(
            offset=self.offset,
            height=self.height,
            width_ratio=self.width_ratio,
            uppercase=True,
            min_margin=dc.min_margin_uppercase,
        )

    def inner_stroke(self, stroke, dc):
        """Diagonal stroke, growing slower than `stroke` past the default weight"""
        return max(0, self.inner_stroke_dampening * (stroke - self.inner_stroke_cutoff)) + min(
            self.inner_stroke_cutoff, stroke
        ) * self.inner_stroke_ratio
