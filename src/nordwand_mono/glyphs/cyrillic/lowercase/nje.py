from nordwand_mono.glyphs import Glyph
from nordwand_mono.draw.arch import draw_arch
from nordwand_mono.draw.rect import draw_rect


class CyrillicLowercaseNjeGlyph(Glyph):
    """Њ њ: the uppercase inherits this drawing, on the cap height."""

    name = "cyrillic_lowercase_nje"
    unicode = "0x045A"
    offset = 8
    mid_ratio = 0.56
    xmid_ratio = 0.45
    xmid_shift_coef = -0.5
    width_ratio = 1.22
    hx_ratio = 1
    hy_ratio = 1
    stroke_x_ratio = 0.88
    stroke_x_dampening = 0.85

    def body(self, dc):
        return dc.body_bounds(offset=self.offset, width_ratio=self.width_ratio)

    def draw(self, pen, dc):
        b = self.body(dc)
        sx, sy = self.get_strokes(dc)
        hx, hy = (
            b.hx * self.hx_ratio * (1 - self.xmid_ratio),
            b.hy * self.hy_ratio * self.mid_ratio,
        )
        ymid = b.y1 + self.mid_ratio * b.height

        xo = self.xmid_shift_coef * max(0, sx - dc.default_stroke)
        lx1 = b.x1 + self.xmid_ratio * b.width + xo
        lx2 = b.x2

        # Middle stem
        draw_rect(pen, lx1, 0, lx1 + sx, b.y2)

        # Lower loop
        draw_arch(
            pen,
            sx,
            sy,
            lx1,
            0,
            lx2,
            ymid + sy / 2,
            hx,
            hy,
            taper=1,
            side="top",
            cut="left",
        )

        # Connecting bars
        draw_rect(pen, lx1, 0, (lx1 + lx2) / 2, sy)
        draw_rect(
            pen,
            lx1,
            ymid - sy / 2,
            (lx1 + lx2) / 2,
            ymid + sy / 2,
        )

        self.draw_left(pen, dc, b, sx, sy, lx1, ymid)

    def draw_left(self, pen, dc, b, sx, sy, lx1, ymid):
        """The part left of the middle stem: the н."""
        draw_rect(pen, b.x1, ymid - sy / 2, lx1, ymid + sy / 2)
        draw_rect(pen, b.x1, b.y1, b.x1 + sx, b.y2)
