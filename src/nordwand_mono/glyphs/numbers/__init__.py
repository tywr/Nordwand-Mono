from abc import ABC
from nordwand_mono.glyphs import Glyph


class NumberGlyph(Glyph, ABC):
    """Define common class variables for all number glyphs"""

    width_ratio = 1.06
    stroke_x_ratio = 1.00
    stroke_y_ratio = 1.00
    hx_ratio = 0.9
    hy_ratio = 0.9
    stroke_x_dampening = 0.9
    stroke_y_dampening = 0.95
