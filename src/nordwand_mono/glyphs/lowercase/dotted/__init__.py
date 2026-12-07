from abc import ABC, abstractmethod
from nordwand_mono.glyphs import Glyph

from nordwand_mono.draw.dot import draw_dot


class DottedLowercaseGlyph(Glyph, ABC):
    """Define common class variables for single-story lowercase glyphs"""

    dot_position = "xmid"
    dot_ratio = 1.3
    rl_ratio = 0.5

    @abstractmethod
    def draw_base(self, pen, dc): ...

    def dot_x(self, dc):
        """Center of the dot, over the stem"""
        b = dc.body_bounds(offset=self.offset, width_ratio=self.width_ratio)
        return b.x1 + self.rl_ratio * b.width

    def draw(self, pen, dc):
        self.draw_base(pen, dc)
        draw_dot(pen, dc, self.dot_x(dc), dc.accent, self.dot_ratio)
