from nordwand_mono.glyphs import Glyph
from nordwand_mono.glyphs.uppercase.k import draw_k


class LowercaseKGlyph(Glyph):
    name = "lowercase_k"
    unicode = "0x6B"
    offset = 34
    width_ratio = 1.00
    branch_ratio = 0.75
    mid_ratio = 0.57
    upper_branch_offset = 0.055
    lower_stroke_ratio = 1.1  # was 1.0: gives back the ink the trap removes
    branch_overlap = 0.8
    # Ink trap in the crotch, in stroke widths (see draw_k)
    trap_depth = 0.6
    trap_height = 1.4

    def draw(self, pen, dc, draw_stem=True):
        b = dc.body_bounds(
            offset=self.offset,
            width_ratio=self.width_ratio,
            overshoot_right=True,
            overshoot_left=True,
        )
        draw_k(pen, dc, self, b, dc.ascent, draw_stem)
