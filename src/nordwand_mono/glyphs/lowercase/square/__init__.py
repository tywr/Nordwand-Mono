from abc import ABC
from nordwand_mono.glyphs import Glyph


class SquareLowercaseGlyph(Glyph, ABC):
    """Define common class variables for all squared lowercase glyphs"""

    taper = 0.65
    width_ratio = 0.99
    loop_ratio = 0.85
    handle_shift = 0.02
    stroke_y_ratio = 1.02
