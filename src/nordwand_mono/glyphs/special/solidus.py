from nordwand_mono.glyphs import Glyph
from nordwand_mono.draw.parallelogramm import draw_parallelogramm


class SolidusGlyph(Glyph):
    name = "solidus"
    unicode = "0x2F"
    offset = 0
    width_ratio = 1.0
    height_ratio = 0.85
    stroke_x_ratio = 0.9
    expand_factor = 0.75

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
            b.x1,
            ymid - h / 2,
            b.x2,
            ymid + h / 2,
        )
