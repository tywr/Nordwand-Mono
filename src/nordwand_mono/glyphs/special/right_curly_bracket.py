from nordwand_mono.glyphs import Glyph
from nordwand_mono.draw.rect import draw_rect
from nordwand_mono.draw.corner import draw_corner
from nordwand_mono.draw.square_corner import draw_square_corner


class RightCurlyBracketGlyph(Glyph):
    name = "right_curly_bracket"
    unicode = "0x7D"
    offset = 0
    width_ratio = 1.0
    peak_ratio = 0.35
    stroke_x_ratio = 0.9
    stroke_y_ratio = 0.95
    stroke_x_dampening = 0.8
    stroke_y_dampening = 0.8
    # Width of the curved body, fixed so peak_ratio only sizes the protrusion
    body_ratio = 0.65
    protusion_stroke_ratio = 1.0

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset, height="x_height", width_ratio=self.width_ratio
        )
        pl = self.peak_ratio * b.width
        ymid = dc.parenthesis
        sx, sy = self.get_strokes(dc)
        sp = sx * self.protusion_stroke_ratio
        y1, y2 = ymid - dc.parenthesis_length / 2, ymid + dc.parenthesis_length / 2
        x1, x2 = b.x1, b.x1 + self.body_ratio * b.width
        xmid = (x1 + x2) / 2
        l4 = dc.parenthesis_length / 4
        hx = self.body_ratio * b.hx
        hy = b.hy

        draw_square_corner(
            pen,
            sx,
            sy,
            xmid + sx / 2,
            y2 - l4,
            x1,
            y2,
            gx=dc.square_corner_gx,
            gy=dc.square_corner_gy,
            orientation="top-left",
        )
        draw_corner(
            pen,
            sx,
            0.75 * sp,
            xmid - sx / 2,
            y2 - l4,
            x2,
            ymid - 0.25 * sp,
            hx,
            hy,
            orientation="bottom-right",
        )

        draw_square_corner(
            pen,
            sx,
            sy,
            xmid + sx / 2,
            y1 + l4,
            x1,
            y1,
            gx=dc.square_corner_gx,
            gy=dc.square_corner_gy,
            orientation="bottom-left",
        )
        draw_corner(
            pen,
            sx,
            0.75 * sp,
            xmid - sx / 2,
            y1 + l4,
            x2,
            ymid + 0.25 * sp,
            hx,
            hy,
            orientation="top-right",
        )

        # Same height as the curves' meeting tip (each ends 0.25 * sp past
        # ymid with a 0.75 * sp stroke), so the protrusion continues it flush
        draw_rect(pen, x2, ymid - sp / 2, x2 + pl, ymid + sp / 2)
