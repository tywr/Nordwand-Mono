from nordwand_mono.glyphs.uppercase import UppercaseGlyph
from nordwand_mono.draw.rect import draw_rect


class UppercaseLGlyph(UppercaseGlyph):
    name = "uppercase_l"
    unicode = "0x4C"
    offset = {400: 30, 700: 22}
    width_ratio = 0.93
    stroke_x_ratio = 1.00
    height = "cap"

    def stem_center(self, dc):
        b = dc.body_bounds(
            offset=self.offset, height=self.height, width_ratio=self.width_ratio
        )
        return b.x1 + dc.stroke_x * self.stroke_x_ratio / 2

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset, height=self.height, width_ratio=self.width_ratio
        )
        sx, sy = dc.stroke_x * self.stroke_x_ratio, dc.stroke_y * self.stroke_y_ratio

        # Vertical stem
        draw_rect(pen, b.x1, b.y1, b.x1 + sx, b.y2)
        # Bottom bar
        draw_rect(pen, b.x1, b.y1, b.x2, b.y1 + sy)
