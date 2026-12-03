from nordwand_mono.draw.loop import draw_loop
from nordwand_mono.glyphs.lowercase.round import RoundLowercaseGlyph
from nordwand_mono.draw.rect import draw_rect


class OSlashGlyph(RoundLowercaseGlyph):
    name = "oslash"
    unicode = "0xF8"
    offset = 0
    slash_stroke_dampening = 0.3
    slash_length = 1.55
    slash_stroke = 0.8

    def draw(
        self,
        pen,
        dc,
    ):
        b = dc.body_bounds(
            offset=self.offset,
            overshoot_bottom=True,
            overshoot_top=True,
            overshoot_left=True,
            overshoot_right=True,
            width_ratio=self.width_ratio,
        )
        sx, sy = self.get_strokes(dc)
        ss = self.get_thinned_stroke(dc, self.slash_stroke_dampening) * self.slash_stroke
        sl = self.slash_length * b.width
        draw_loop(pen, sx, sy, b.x1, b.y1, b.x2, b.y2, b.hx, b.hy)
        draw_rect(
            pen,
            b.xmid - sl / 2,
            b.ymid - ss / 2,
            b.xmid + sl / 2,
            b.ymid + ss / 2,
            rotate=50,
        )
