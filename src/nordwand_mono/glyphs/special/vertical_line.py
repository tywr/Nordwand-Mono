from nordwand_mono.glyphs import Glyph
from nordwand_mono.draw.rect import draw_rect


class VerticalLineGlyph(Glyph):
    name = "vertical_line"
    unicode = "0x7C"
    offset = 0
    width_ratio = 1
    stroke_x_ratio = 0.9

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset, height="ascent", width_ratio=self.width_ratio
        )
        sx, _ = self.get_strokes(dc)
        ymid = dc.parenthesis
        y1, y2 = ymid - dc.parenthesis_length / 2, ymid + dc.parenthesis_length / 2
        draw_rect(pen, b.xmid - sx / 2, y1, b.xmid + sx / 2, y2)
