from nordwand_mono.glyphs.accents import Accent
from nordwand_mono.glyphs.special.tilde import TildeGlyph


class Tilde(Accent):
    """The tilde glyph's shape, at the same width and height as the breve and
    circumflex, drawn with the breve's stroke (`stroke_alt`) so that it stays
    light in bold."""

    name = "accent_tilde"
    unicode = "0x2DC"
    width = 1
    stroke_x_ratio = 0.7
    stroke_x_dampening = 0.65

    def draw_at(self, pen, dc, x, y):
        tilde = TildeGlyph()
        b = dc.body_bounds(
            offset=tilde.offset, height="x_height", width_ratio=tilde.width_ratio
        )
        s, _ = self.get_strokes(dc)
        tilde.draw_shape(
            pen,
            dc,
            b,
            x,
            y,
            s,
            s,
            width=self.width * dc.accent_width,
            height=self.height * dc.x_height,
        )
