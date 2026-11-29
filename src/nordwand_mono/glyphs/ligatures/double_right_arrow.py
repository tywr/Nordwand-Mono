from nordwand_mono.glyphs import LigatureGlyph
from nordwand_mono.draw.polygon import draw_polygon
from nordwand_mono.draw.rect import draw_rect
from nordwand_mono.glyphs.special.greater_than_sign import GreaterThenSignGlyph
from nordwand_mono.glyphs.special.equals_sign import EqualsSignGlyph


class RightArrowGlyph(LigatureGlyph):
    """Ligature glyph for =>"""

    name = "double_right_arrow_liga"
    components = ["equals_sign", "greater_than_sign"]
    feature_tags = (
        "liga",
        "ss02",
    )
    number_characters = 2
    joinable = True
    # Notch where the two cells meet, like the junctions of `====` (dlig),
    # showing the ligature stands for two characters
    dent = True
    side_offset = 0.05
    head_class = GreaterThenSignGlyph

    def draw(self, pen, dc, join_left=False):
        ymid = dc.math
        # Bars spaced and stroked like the `=` sign
        equals = EqualsSignGlyph()
        s = equals.horizontal_bar_stroke(dc)
        heights = equals.horizontal_bar_heights(dc)
        x1 = self.side_offset * dc.window_width
        if join_left:
            # Start where the junction of the `=` before ends
            x1 = s * dc.ligature_junction_width / 2
        # The head of the > sign, in the second cell
        x_tip, x_back, h, delta = self.head_class().draw_head(
            pen, dc, dc.window_width
        )

        def x_end(y):
            # Middle of the chevron stroke at height y, so the bar end stays
            # inside the stroke whatever the chevron angle.
            t = abs(y - ymid) / (h / 2)
            return x_tip - t * (x_tip - x_back - delta) - delta / 2

        w = dc.window_width
        jw = s * dc.ligature_junction_width
        d = s * dc.ligature_dent_stroke
        for yc in heights:
            y1, y2 = yc - s / 2, yc + s / 2
            # Bar part in the second cell, ending in the chevron
            x_start = w + jw / 2 if self.dent else x1
            draw_polygon(
                pen,
                points=[(x_start, y1), (x_end(y1), y1), (x_end(y2), y2), (x_start, y2)],
            )
            if self.dent:
                draw_rect(pen, x1, y1, w - jw / 2, y2)
                draw_rect(pen, w - jw / 2, yc - d / 2, w + jw / 2, yc + d / 2)
