from nordwand_mono.glyphs.numbers import NumberGlyph
from nordwand_mono.glyphs.latin.open_e import OpenEGlyph


class ThreeGlyph(NumberGlyph, OpenEGlyph):
    name = "three"
    unicode = "0x33"
    offset = -4
    loop_width_ratio = 0.92
    mid_ratio = 0.52
    taper = 1
    hx_ratio = 0.9
    hy_ratio = 0.9
    width_ratio = 1.06
    mid_length = 0.64
    opening1 = 0.285
    opening2 = 0.72
    number = True
    stroke_y_ratio = {400: 1, 700: 0.965}
    stroke_x_ratio = {400: 1, 700: 0.959}
    extra_cut_ratio = 0.3
