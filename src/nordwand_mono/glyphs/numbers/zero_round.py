from nordwand_mono.draw.loop import draw_loop
from nordwand_mono.glyphs.numbers.zero import ZeroGlyph


class ZeroRoundGlyph(ZeroGlyph):
    """Round zero with a dot (cv01=2)."""

    name = "zero_round"
    font_feature = {"cv01": 2}
    width_ratio = 1.08
    alternative_character_comment = None

    def draw_ring(self, pen, dc, b):
        sx, sy = self.get_strokes(dc)
        hx = self.hx_ratio * b.hx
        hy = self.hy_ratio * b.hy
        draw_loop(pen, sx, sy, b.x1, b.y1, b.x2, b.y2, hx, hy)
