from nordwand_mono.glyphs import Glyph
from nordwand_mono.draw.rect import draw_rect
from nordwand_mono.draw.parallelogramm import draw_parallelogramm


def draw_zhe(pen, dc, glyph, b, top, ymid, sx, sy):
    """Stem (`sx` wide), the arm and leg on each side, and the bar (`sy`)
    joining them at ymid. Arms and legs are `branch_stroke_ratio` of the stem.
    Each side's arm and leg meet `neck_ratio` x width plus `neck_stroke_ratio`
    x branch stroke away from the stem, so the gap between the stem and the
    joints, where the strokes crowd, opens up as the weight grows."""
    sb = glyph.branch_stroke_ratio * sx
    dn = glyph.neck_ratio * b.width + glyph.neck_stroke_ratio * sb
    tx1 = b.x1 + (1 - glyph.top_ratio) * b.width / 2
    tx2 = b.x2 - (1 - glyph.top_ratio) * b.width / 2

    draw_rect(pen, b.xmid - sx / 2, 0, b.xmid + sx / 2, top)

    _, dr = draw_parallelogramm(
        pen, sb, tx1, top, b.xmid - dn, ymid, direction="bottom-right"
    )
    draw_parallelogramm(
        pen,
        sb,
        b.x1,
        0,
        b.xmid - dn,
        ymid,
        direction="top-right",
        overwrite_section=dr,
    )
    _, dl = draw_parallelogramm(
        pen, sb, tx2, top, b.xmid + dn, ymid, direction="bottom-left"
    )
    draw_parallelogramm(
        pen,
        sb,
        b.x2,
        0,
        b.xmid + dn,
        ymid,
        direction="top-left",
        overwrite_section=dl,
    )

    draw_rect(pen, b.xmid - dn - dl, ymid - sy / 2, b.xmid + dn + dr, ymid + sy / 2)


class CyrillicLowercaseZheGlyph(Glyph):
    name = "cyrillic_lowercase_zhe"
    unicode = "0x0436"
    offset = 0
    neck_ratio = 0.1
    top_ratio = 0.96
    width_ratio = 1.35
    branch_stroke_ratio = 0.86  # was 1: arms and legs lighter than the stem, as in M and W
    stroke_dampening = 0.8
    stroke_y_ratio = 0.8  # was 1: lighter bar between the joints
    neck_stroke_ratio = 0.35  # gap to the joints grows with the weight

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset,
            width_ratio=self.width_ratio,
        )
        sy = dc.stroke_y * self.stroke_y_ratio
        sx = max(0, self.stroke_dampening * (dc.stroke_x - dc.default_stroke)) + min(
            dc.default_stroke, dc.stroke_x
        )
        ymid = (b.y1 + b.y2) / 2
        draw_zhe(pen, dc, self, b, b.y2, ymid, sx, sy)
