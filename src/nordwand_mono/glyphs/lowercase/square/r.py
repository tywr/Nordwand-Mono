import ufoLib2
from booleanOperations.booleanGlyph import BooleanGlyph

from nordwand_mono.draw.rect import draw_rect
from nordwand_mono.draw.arch import draw_arch
from nordwand_mono.glyphs.lowercase.square.n import LowercaseNGlyph


class LowercaseRGlyph(LowercaseNGlyph):
    """The n with its right stem cut, the cut ending the terminal."""

    name = "lowercase_r"
    unicode = "0x72"
    offset = 21
    width_ratio = 0.99
    tail_cut_ratio = 0.44
    extra_cut_ratio = 0.2
    thinning = 0.85
    expand_factor = 0.97

    def draw(self, pen, dc):
        b = self.body(dc)

        ec = self.extra_cut(dc)
        sx, sy = self.get_strokes(dc)
        sr = self.get_thinned_stroke(dc)
        yl = b.y2 - self.loop_ratio * b.height
        yc = b.y2 - self.tail_cut_ratio * b.height - ec
        hx = b.hx * self.weighted(dc, "hx_ratio")
        hy = b.hy * self.weighted(dc, "hy_ratio")

        # Top arch, cut at the bottom (only upper half drawn)
        glyph = ufoLib2.objects.Glyph()
        draw_arch(
            glyph.getPen(),
            sr,
            sy,
            b.x1 + sx - sr,
            yl,
            b.x2,
            b.y2,
            hx,
            self.loop_ratio * hy,
            taper=self.taper * dc.taper,
            handle_shift=self.handle_shift,
            side="left",
            cut="bottom",
        )

        # Left stem
        draw_rect(glyph.getPen(), b.x1, 0, b.x1 + dc.stroke_x, dc.x_height)

        # Right stem
        draw_rect(glyph.getPen(), b.x2 - sr, 0, b.x2, (b.y2 + yl) / 2)

        # Cut the right stem horizontally
        cut_glyph = ufoLib2.objects.Glyph()
        draw_rect(
            cut_glyph.getPen(),
            b.xmid,
            -10,
            b.x2 + 10,
            yc,
        )
        result = BooleanGlyph(glyph).difference(BooleanGlyph(cut_glyph))
        result.draw(pen)
