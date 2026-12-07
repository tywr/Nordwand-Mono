from nordwand_mono.glyphs.numbers import NumberGlyph
from nordwand_mono.draw.rect import draw_rect
from nordwand_mono.draw.parallelogramm import draw_parallelogramm


class FourGlyph(NumberGlyph):
    name = "four"
    unicode = "0x34"
    offset = 10
    slant_ratio = {100: 0.693, 400: 0.75, 700: 0.791}
    horizontal_ratio = {100: 0.745, 400: 0.72, 700: 0.702}
    vertical_ratio = {100: 0.272, 400: 0.31, 700: 0.341}
    mid_bar_ratio = 0.61
    width_ratio = 1.16
    diag_stroke_dampening = 0.85
    stroke_x_ratio = {400: 1, 700: 0.939}

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset, height="cap", width_ratio=self.width_ratio
        )
        sx, sy = self.get_strokes(dc)

        xmid = b.x1 + self.weighted(dc, "horizontal_ratio") * b.width
        xtop = b.x1 + self.weighted(dc, "slant_ratio") * b.width
        ymid = b.y1 + self.weighted(dc, "vertical_ratio") * b.height
        ybar = b.y1 + self.mid_bar_ratio * b.height

        s = self.get_thinned_stroke(dc, coefficient=self.diag_stroke_dampening, stroke=sx)

        # Diagonal bar
        draw_parallelogramm(pen, s, b.x1, ymid, xtop - sx / 2, b.y2)

        # Horizontal line
        draw_rect(pen, b.x1, ymid - dc.stroke_y, b.x2, ymid)

        # Vertical line
        draw_rect(pen, xmid - sx / 2, b.y1, xmid + sx / 2, ybar)
