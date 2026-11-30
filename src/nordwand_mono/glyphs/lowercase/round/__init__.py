from abc import ABC
from nordwand_mono.glyphs import Glyph


class RoundLowercaseGlyph(Glyph, ABC):
    """Define common class variables for round lowercase glyphs"""
    width_ratio = 1

    stroke_x_ratio = 1.00
    stroke_y_ratio = 1.01

    hy_ratio = 1
    hx_ratio = 1

    thinning = 0.85

    stroke_x_dampening = 0.99
