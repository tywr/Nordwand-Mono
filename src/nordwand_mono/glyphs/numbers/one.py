from nordwand_mono.glyphs.numbers import NumberGlyph
from nordwand_mono.draw.rect import draw_rect
from nordwand_mono.draw.parallelogramm import draw_parallelogramm_vertical


class OneGlyph(NumberGlyph):
    name = "one"
    unicode = "0x31"
    offset = 20
    branch_height = 0.29
    branch_offset = 0.04
    width_ratio = 1.08
    rl_ratio = 0.51
    branch_shift_ratio = -0.75
    serif = True
    stroke_x_dampening = 1
    stroke_y_dampening = 1

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset, height="cap", width_ratio=self.width_ratio, number=True
        )
        sx, sy = self.get_strokes(dc)
        xb = b.x1 + self.branch_offset * b.width
        xmid = b.x1 + self.rl_ratio * b.width
        yo = self.branch_shift_ratio * (sx - dc.default_stroke)

        # Vertical stem (centered)
        draw_rect(pen, xmid - sx / 2, b.y1, xmid + sx / 2, b.y2)

        # Horizontal stem
        if self.serif:
            draw_rect(pen, b.x1, b.y1, b.x2, b.y1 + sy)

        draw_parallelogramm_vertical(
            pen,
            sy,
            xb,
            b.y1 + b.height * (1 - self.branch_height) + yo,
            xmid - sx / 2,
            b.y2,
        )
