from fontTools.pens.reverseContourPen import ReverseContourPen
from fontTools.pens.transformPen import TransformPen

from nordwand_mono.draw.rect import draw_rect
from nordwand_mono.glyphs import ContextualLigatureGlyph
from nordwand_mono.glyphs.ligatures.centered import TwoGreaterThanSignsGlyph
from nordwand_mono.glyphs.ligatures.right_arrow import RightArrowGlyph
from nordwand_mono.glyphs.special.greater_than_sign import GreaterThenSignGlyph
from nordwand_mono.glyphs.special.greater_than_sign_2 import GreaterThenSign2Glyph
from nordwand_mono.glyphs.special.hyphen_minus import HyphenMinusGlyph

SIGNS = ["hyphen_minus", "less_than_sign", "greater_than_sign"]
SIGNS_2 = ["hyphen_minus", "less_than_sign_2", "greater_than_sign_2"]


class GreaterHyphenGlyph(ContextualLigatureGlyph):
    """Ligature glyph for >-: the - stretched left until it meets the tip
    of the >. Left alone next to another -, < or >."""

    name = "greater_hyphen_liga"
    components = ["greater_than_sign", "hyphen_minus"]
    forbidden_neighbors = SIGNS
    feature_tags = ("ss10",)
    number_characters = 2
    sign_class = GreaterThenSignGlyph

    def draw(self, pen, dc):
        w = dc.window_width
        n = self.number_characters - 1
        # The chevrons placed as in the centered >> ligature
        p = TwoGreaterThanSignsGlyph().weighted(dc, "pitch") * w
        for i in range(n):
            dx = n * w / 2 + (i - (n - 1) / 2) * p - w / 2
            x_tip, _, _, delta = self.sign_class().draw_head(pen, dc, dx)
        # From the inner corner of the last tip, so the bar merges into it
        s = HyphenMinusGlyph().horizontal_bar_stroke(dc)
        x2 = self.number_characters * w - RightArrowGlyph.side_offset * w
        draw_rect(pen, x_tip - delta, dc.math - s / 2, x2, dc.math + s / 2)


class TwoGreaterHyphenGlyph(GreaterHyphenGlyph):
    name = "two_greater_hyphen_liga"
    components = ["greater_than_sign"] * 2 + ["hyphen_minus"]
    number_characters = 3


class HyphenLessGlyph(GreaterHyphenGlyph):
    """Ligature glyph for -<, the >- mirrored."""

    name = "hyphen_less_liga"
    components = ["hyphen_minus", "less_than_sign"]

    def draw(self, pen, dc):
        # Mirrored over its cells, reversed to keep the winding
        w = self.number_characters * dc.window_width
        super().draw(TransformPen(ReverseContourPen(pen), (-1, 0, 0, 1, w, 0)), dc)


class HyphenTwoLessGlyph(HyphenLessGlyph):
    name = "hyphen_two_less_liga"
    components = ["hyphen_minus"] + ["less_than_sign"] * 2
    number_characters = 3


class GreaterHyphen2Glyph(GreaterHyphenGlyph):
    """>- with the wide sign (ss03)."""

    name = "greater_hyphen_2_liga"
    components = ["greater_than_sign_2", "hyphen_minus"]
    forbidden_neighbors = SIGNS_2
    sign_class = GreaterThenSign2Glyph


class TwoGreaterHyphen2Glyph(TwoGreaterHyphenGlyph):
    """>>- with the wide signs (ss03)."""

    name = "two_greater_hyphen_2_liga"
    components = ["greater_than_sign_2"] * 2 + ["hyphen_minus"]
    forbidden_neighbors = SIGNS_2
    sign_class = GreaterThenSign2Glyph


class HyphenLess2Glyph(HyphenLessGlyph):
    """-< with the wide sign (ss03)."""

    name = "hyphen_less_2_liga"
    components = ["hyphen_minus", "less_than_sign_2"]
    forbidden_neighbors = SIGNS_2
    sign_class = GreaterThenSign2Glyph


class HyphenTwoLess2Glyph(HyphenTwoLessGlyph):
    """-<< with the wide signs (ss03)."""

    name = "hyphen_two_less_2_liga"
    components = ["hyphen_minus"] + ["less_than_sign_2"] * 2
    forbidden_neighbors = SIGNS_2
    sign_class = GreaterThenSign2Glyph
