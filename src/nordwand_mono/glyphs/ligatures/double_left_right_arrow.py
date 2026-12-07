from nordwand_mono.glyphs import LigatureGlyph
from nordwand_mono.draw.chevron import draw_bar_to_chevrons
from nordwand_mono.glyphs.ligatures.left_right_arrow import draw_left_head
from nordwand_mono.glyphs.special.greater_than_sign import GreaterThenSignGlyph
from nordwand_mono.glyphs.special.equals_sign import EqualsSignGlyph


class DoubleLeftRightArrowGlyph(LigatureGlyph):
    """Ligature glyph for <=>. With dlig, its < also opens runs of =, as in
    <== or <===>, but never <= alone."""

    name = "double_left_right_arrow_liga"
    components = ["less_than_sign", "equals_sign", "greater_than_sign"]
    feature_tags = ("liga", "ss02")
    number_characters = 3
    run_head = True
    head_class = GreaterThenSignGlyph

    def draw_bars(self, pen, dc, left, right):
        """Bars of the = from `left` to `right`, each an x or a chevron
        (tip, back, height, stroke width) they stop short of, as in =>."""
        equals = EqualsSignGlyph()
        s = equals.horizontal_bar_stroke(dc)
        for yc in equals.horizontal_bar_heights(dc):
            draw_bar_to_chevrons(
                pen, yc - s / 2, yc + s / 2, dc.math, left, right, dc.ligature_arrow_gap
            )

    def draw(self, pen, dc):
        left = draw_left_head(self.head_class, pen, dc)
        right = self.head_class().draw_head(pen, dc, 2 * dc.window_width)
        self.draw_bars(pen, dc, left, right)

    def draw_run_head(self, pen, dc):
        """The < opening a run of = joined to its right (dlig)."""
        s = EqualsSignGlyph().horizontal_bar_stroke(dc)
        jw = s * dc.ligature_junction_width
        left = draw_left_head(self.head_class, pen, dc)
        # Full bars through the junction into the `=` after: no notch there,
        # the gap after the < already marks the two characters
        self.draw_bars(pen, dc, left, dc.window_width + jw / 2)
