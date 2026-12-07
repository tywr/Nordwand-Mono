from nordwand_mono.glyphs.special.single_right_pointing_angle_quotation_mark import (
    SingleRightPointingAngleQuotationMarkGlyph,
)


class RightPointingDoubleAngleQuotationMarkGlyph(
    SingleRightPointingAngleQuotationMarkGlyph
):
    name = "right_pointing_double_angle_quotation_mark"
    unicode = "0xBB"
    offset = 5
    width_ratio = 1.25
    chevron_ratio = 0.55
    stroke_x_ratio = {400: 1, 700: 0.797}

    def chevrons(self, b):
        w = (b.x2 - b.x1) * self.chevron_ratio
        return [(b.x1 + w, b.x1), (b.x2, b.x2 - w)]
