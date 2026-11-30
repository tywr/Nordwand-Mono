from nordwand_mono.glyphs.uppercase.bowl import BowlUppercaseGlyph
from nordwand_mono.draw.arch import draw_arch
from nordwand_mono.draw.rect import draw_rect


class UppercaseBGlyph(BowlUppercaseGlyph):
    name = "uppercase_b"
    unicode = "0x42"
    upper_ratio = 0.88  # Upper loop width as a fraction of the lower loop width
    mid_ratio = 0.515
    mid_stroke_ratio = 0.98
    stroke_y_dampening = 0.8

    def draw(self, pen, dc):
        b = self.body(dc)
        sx, sy = self.get_strokes(dc)
        smy = sy * self.mid_stroke_ratio
        hx, hy = b.hx * self.hx_ratio, b.hy * self.hy_ratio
        ymid = b.y1 + self.mid_ratio * b.height

        lower_x1 = b.x1
        lower_x2 = b.x2
        lower_width = lower_x2 - lower_x1
        upper_width = self.upper_ratio * lower_width
        delta = lower_width - upper_width
        upper_x1 = lower_x1 + delta / 2
        upper_x2 = lower_x2 - delta / 2

        # Left stem
        draw_rect(pen, b.x1, b.y1, b.x1 + sx, b.y2)

        # Upper loop (narrower, displaced left)
        draw_arch(
            pen,
            sx,
            sy,
            upper_x1,
            ymid - sy / 2,
            upper_x2,
            b.y2,
            hx * (upper_x2 - upper_x1) / b.width,
            hy * (1 - self.mid_ratio),
            taper=0.5,
            side="bottom",
            quarter="top-right"
        )
        draw_arch(
            pen,
            sx,
            smy,
            upper_x1,
            ymid - smy / 2,
            upper_x2,
            b.y2,
            hx * (upper_x2 - upper_x1) / b.width,
            hy * (1 - self.mid_ratio),
            taper=0.5,
            side="bottom",
            quarter="bottom-right"
        )
        # Lower loop (full width)
        draw_arch(
            pen,
            sx,
            smy,
            lower_x1,
            0,
            lower_x2,
            ymid + smy / 2,
            hx,
            hy * self.mid_ratio,
            taper=0.75,
            side="top",
            quarter="top-right"
        )
        draw_arch(
            pen,
            sx,
            sy,
            lower_x1,
            0,
            lower_x2,
            ymid + sy / 2,
            hx,
            hy * self.mid_ratio,
            taper=0.75,
            side="top",
            quarter="bottom-right"
        )

        # Connecting bars
        draw_rect(pen, b.x1, b.y2 - sy, upper_x2 - upper_width / 2, b.y2)
        draw_rect(pen, b.x1, 0, b.x2 - lower_width / 2, sy)
        draw_rect(
            pen,
            b.x1,
            ymid - smy / 2,
            b.xmid,
            ymid + smy / 2,
        )
