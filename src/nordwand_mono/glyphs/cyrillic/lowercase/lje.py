from nordwand_mono.glyphs.cyrillic.lowercase.nje import CyrillicLowercaseNjeGlyph
from nordwand_mono.draw.rect import draw_rect
from nordwand_mono.draw.square_corner import draw_square_corner


class CyrillicLowercaseLjeGlyph(CyrillicLowercaseNjeGlyph):
    """Љ љ: the њ with the л on the left of the middle stem."""

    name = "cyrillic_lowercase_lje"
    unicode = "0x0459"
    offset = 0
    corner_ratio = 0.30
    width_ratio = 1.32

    def draw_left(self, pen, dc, b, sx, sy, lx1, ymid):
        """The part left of the middle stem: the л."""
        xc = b.x1 + self.corner_ratio * b.width
        draw_rect(pen, xc, b.y2 - sy, lx1, b.y2)
        draw_square_corner(
            pen,
            sx,
            sy,
            xc,
            b.y2,
            b.x1,
            b.y1,
            gx=dc.square_corner_gx,
            gy=dc.square_corner_gy,
            orientation="bottom-left",
        )
