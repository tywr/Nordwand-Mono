from nordwand_mono.glyphs import Glyph
from nordwand_mono.glyphs.special.quotation_mark import QuotationMarkGlyph
from nordwand_mono.draw.dot import draw_dot, dot_size
from nordwand_mono.draw.square_corner import draw_square_corner
from nordwand_mono.draw.rect import draw_rect


class QuoteGlyph(Glyph):
    """Base shape of the curly quotes: a wedge hanging from the ascent."""

    name = "quote"
    offset = 0
    width_ratio = 1
    tail_ratio = 1.35
    foot_offset = 0.05
    dot_ratio = 1.4
    min_dot_height = 100
    tail_stroke_ratio = 0.8
    gap = QuotationMarkGlyph.gap
    turned = False
    double = False
    low = False
    reversed = False
    stroke_x_ratio = 0.66
    stroke_y_ratio = 0.66

    def draw(self, pen, dc):
        sx, sy = self.get_strokes(dc)
        w, h = dot_size(dc, self.dot_ratio)
        w = max(dc.stroke_y, w)
        h = max(self.min_dot_height, h)
        ht = self.tail_ratio * h

        # Position of the dot drawing
        if self.low:
            yd, y1, y2 = h / 2, 0, -ht
        else:
            yd, y1, y2 = dc.ascent - h / 2, dc.ascent - h, dc.ascent - h - ht

        # Mirrored, the foot is the tail's lower-right corner
        sm = -1 if self.reversed else 1
        if self.turned:
            orientation = "top-right" if self.reversed else "top-left"
            yd = y2 + h / 2
            y1 = y2 + h
            y2 = y2 + h + ht
        else:
            orientation = "bottom-right" if self.reversed else "bottom-left"

        b = dc.body_bounds(
            offset=self.offset, height="x_height", width_ratio=self.width_ratio
        )
        offsets = (0,)
        if self.double:
            d = (self.gap * b.width + self.stroke_x_ratio * dc.stroke_x) / 2
            offsets = (-d, d)
        for dx in offsets:
            draw_dot(pen, dc, b.xmid + dx, yd, self.dot_ratio)
            draw_rect(
                pen,
                b.xmid + dx - w / 2,
                yd - h / 2,
                b.xmid + dx + w / 2,
                yd + h / 2,
            )
            draw_square_corner(
                pen,
                sx,
                sy,
                b.xmid + dx + sm * w / 2,
                y1,
                b.xmid + dx - sm * w / 2,
                y2,
                gy=min(dc.square_corner_gy, ht),
                orientation=orientation,
            )
            print(b.xmid + dx + sm * w / 2)
