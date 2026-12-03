from nordwand_mono.glyphs import Glyph
from nordwand_mono.draw.rect import draw_rect


class RightSquareBracketGlyph(Glyph):
    name = "right_square_bracket"
    unicode = "0x5D"
    offset = 0
    width_ratio = 0.6
    stroke_x_ratio = 0.9
    stroke_y_ratio = 0.95
    stroke_x_dampening = 0.8
    stroke_y_dampening = 0.8

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset, height="x_height", width_ratio=self.width_ratio
        )
        sx, sy = self.get_strokes(dc)
        ymid = dc.parenthesis

        draw_rect(
            pen,
            b.x2 - sx,
            ymid - dc.parenthesis_length / 2,
            b.x2,
            ymid + dc.parenthesis_length / 2,
        )
        draw_rect(
            pen,
            b.x1,
            ymid + dc.parenthesis_length / 2 - sy,
            b.x2,
            ymid + dc.parenthesis_length / 2,
        )
        draw_rect(
            pen,
            b.x1,
            ymid - dc.parenthesis_length / 2,
            b.x2,
            ymid - dc.parenthesis_length / 2 + sy,
        )
