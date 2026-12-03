from nordwand_mono.glyphs import Glyph
from nordwand_mono.draw.parallelogramm import draw_parallelogramm
from nordwand_mono.glyphs.special.solidus import SolidusGlyph


class ReverseSolidusGlyph(SolidusGlyph):
    name = "reverse_solidus"
    unicode = "0x5C"
    offset = 0

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset, height="ascent", width_ratio=self.width_ratio, expand_factor=self.expand_factor
        )
        ymid = dc.parenthesis
        h = self.height_ratio * dc.parenthesis_length
        s, _ = self.get_strokes(dc)
        draw_parallelogramm(
            pen,
            s,
            b.x2,
            ymid - h / 2,
            b.x1,
            ymid + h / 2,
            direction="top-left",
        )
