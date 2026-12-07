from nordwand_mono.glyphs import Glyph
from nordwand_mono.draw.rect import draw_rect
from nordwand_mono.draw.square_corner import draw_square_corner


class LowercaseLGlyph(Glyph):
    name = "lowercase_l"
    unicode = "0x6C"
    offset = {400: -11, 700: -5}
    width_ratio = 1.34
    mid_ratio = 0.455
    expand_factor = 0.5
    height = "ascent"

    def stem_center(self, dc):
        b = dc.body_bounds(
            offset=self.offset, height=self.height, width_ratio=self.width_ratio, expand_factor=self.expand_factor
        )
        return b.x1 + self.mid_ratio * b.width

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset, height=self.height, width_ratio=self.width_ratio, expand_factor=self.expand_factor
        )
        sx, sy = self.get_strokes(dc)
        xmid = self.stem_center(dc)

        # Footer
        draw_square_corner(
            pen,
            sx,
            sy,
            xmid - sx / 2,
            b.y2,
            b.x2,
            b.y1,
            gx=dc.square_corner_gx,
            gy=dc.square_corner_gy,
            orientation="bottom-right",
        )

        # Left cap
        draw_rect(
            pen,
            b.x1,
            b.y2 - dc.stroke_y,
            xmid,
            b.y2,
        )
