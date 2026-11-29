from nordwand_mono.glyphs import Glyph
from nordwand_mono.glyphs.uppercase.k import draw_k


class CyrillicLowercaseKaGlyph(Glyph):
    name = "cyrillic_lowercase_ka"
    unicode = "0x043A"
    offset = 34
    width_ratio = 1.00
    branch_ratio = 0.75
    mid_ratio = 0.57
    upper_branch_offset = 0.055
    # As the latin k: an ink trap in the crotch, with the arm and leg made
    # slightly heavier to keep the weight it removes (see draw_k)
    lower_stroke_ratio = 1.1  # was 1.0
    branch_overlap = 0.8
    trap_depth = 0.6
    trap_height = 1.4

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset,
            width_ratio=self.width_ratio,
            overshoot_right=True,
            overshoot_left=True,
        )
        draw_k(pen, dc, self, b, b.y2)
