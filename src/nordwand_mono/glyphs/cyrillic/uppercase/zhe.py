from nordwand_mono.glyphs.cyrillic.uppercase import CyrillicUppercaseGlyph
from nordwand_mono.glyphs.cyrillic.lowercase.zhe import draw_zhe


class CyrillicUppercaseZheGlyph(CyrillicUppercaseGlyph):
    name = "cyrillic_uppercase_zhe"
    unicode = "0x0416"
    offset = 0
    neck_ratio = 0.1
    top_ratio = 0.96
    width_ratio = 1.35
    branch_stroke_ratio = 0.86  # was 1: arms and legs lighter than the stem, as in M and W
    inner_stroke_ratio = 1.25
    stroke_dampening = 0.8
    neck_stroke_ratio = 0.35  # gap to the joints grows with the weight
    stroke_y_ratio = 0.8  # was 1 (inherited): lighter bar between the joints

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset,
            height="cap",
            uppercase=True,
            width_ratio=self.width_ratio,
        )
        sy = dc.stroke_y * self.stroke_y_ratio
        sx = max(0, self.stroke_dampening * (dc.stroke_x - dc.default_stroke)) + min(
            dc.default_stroke, dc.stroke_x
        )
        ymid = dc.cap / 2
        draw_zhe(pen, dc, self, b, dc.cap, ymid, sx, sy)
