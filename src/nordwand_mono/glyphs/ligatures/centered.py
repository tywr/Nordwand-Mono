from fontTools.pens.transformPen import TransformPen

from nordwand_mono.glyphs import ContextualLigatureGlyph
from nordwand_mono.glyphs.special.asterisk import AsteriskGlyph
from nordwand_mono.glyphs.special.colon import ColonGlyph
from nordwand_mono.glyphs.special.exclamation_mark import ExclamationMarkGlyph
from nordwand_mono.glyphs.special.full_stop import FullStopGlyph
from nordwand_mono.glyphs.special.greater_than_sign import GreaterThenSignGlyph
from nordwand_mono.glyphs.special.greater_than_sign_2 import GreaterThenSign2Glyph
from nordwand_mono.glyphs.special.less_than_sign import LessThenSignGlyph
from nordwand_mono.glyphs.special.less_than_sign_2 import LessThenSign2Glyph
from nordwand_mono.glyphs.special.question_mark import QuestionMarkGlyph
from nordwand_mono.glyphs.special.vertical_line import VerticalLineGlyph
from nordwand_mono.glyphs.special.ampersand import AmpersandGlyph


class CenteredLigatureGlyph(ContextualLigatureGlyph):
    """Run of one glyph (e.g. `..`, `!!`) moved together and centered on
    the ligature, `pitch` window widths apart. Left alone next to another
    copy, so longer runs stay apart. `stagger` raises every other copy
    (e.g. the middle star of `***`) by that many window widths, so wide
    glyphs can sit closer without touching."""

    feature_tags = ("ss10",)
    sign_class = None
    pitch = 0.75
    stagger = 0

    def draw(self, pen, dc):
        n = len(self.components)
        w = dc.window_width
        p = self.weighted(dc, "pitch") * w
        for i in range(n):
            # From the middle of the first cell to its place in the run
            dx = n * w / 2 + (i - (n - 1) / 2) * p - w / 2
            dy = self.weighted(dc, "stagger") * w * (i % 2)
            self.sign_class().draw(TransformPen(pen, (1, 0, 0, 1, dx, dy)), dc)


class TwoFullStopsGlyph(CenteredLigatureGlyph):
    name = "two_full_stops_liga"
    components = ["full_stop"] * 2
    forbidden_neighbors = ["full_stop"]
    number_characters = 2
    sign_class = FullStopGlyph


class ThreeFullStopsGlyph(CenteredLigatureGlyph):
    name = "three_full_stops_liga"
    components = ["full_stop"] * 3
    forbidden_neighbors = ["full_stop"]
    number_characters = 3
    sign_class = FullStopGlyph


class TwoColonsGlyph(CenteredLigatureGlyph):
    name = "two_colons_liga"
    components = ["colon"] * 2
    forbidden_neighbors = ["colon"]
    number_characters = 2
    sign_class = ColonGlyph


class TwoExclamationMarksGlyph(CenteredLigatureGlyph):
    name = "two_exclamation_marks_liga"
    components = ["exclamation_mark"] * 2
    forbidden_neighbors = ["exclamation_mark"]
    number_characters = 2
    sign_class = ExclamationMarkGlyph


class TwoQuestionMarksGlyph(CenteredLigatureGlyph):
    name = "two_question_marks_liga"
    components = ["question_mark"] * 2
    forbidden_neighbors = ["question_mark"]
    number_characters = 2
    sign_class = QuestionMarkGlyph
    pitch = {400: 0.85, 700: 0.92}


class TwoAmpersandGlyph(CenteredLigatureGlyph):
    name = "two_ampersand_marks_liga"
    components = ["ampersand"] * 2
    forbidden_neighbors = ["ampersand"]
    number_characters = 2
    sign_class = AmpersandGlyph
    pitch = {400: 0.85, 700: 0.92}


class TwoLessThanSignsGlyph(CenteredLigatureGlyph):
    """Left alone next to any < or >, like `<>`."""

    name = "two_less_than_signs_liga"
    components = ["less_than_sign"] * 2
    forbidden_neighbors = ["less_than_sign", "greater_than_sign"]
    number_characters = 2
    sign_class = LessThenSignGlyph


class TwoGreaterThanSignsGlyph(CenteredLigatureGlyph):
    name = "two_greater_than_signs_liga"
    components = ["greater_than_sign"] * 2
    forbidden_neighbors = ["less_than_sign", "greater_than_sign"]
    number_characters = 2
    sign_class = GreaterThenSignGlyph


class TwoLessThanSigns2Glyph(TwoLessThanSignsGlyph):
    """<< with the wide signs (ss03)."""

    name = "two_less_than_signs_2_liga"
    components = ["less_than_sign_2"] * 2
    forbidden_neighbors = ["less_than_sign_2", "greater_than_sign_2"]
    sign_class = LessThenSign2Glyph


class TwoGreaterThanSigns2Glyph(TwoGreaterThanSignsGlyph):
    """>> with the wide signs (ss03)."""

    name = "two_greater_than_signs_2_liga"
    components = ["greater_than_sign_2"] * 2
    forbidden_neighbors = ["less_than_sign_2", "greater_than_sign_2"]
    sign_class = GreaterThenSign2Glyph


class ThreeLessThanSignsGlyph(TwoLessThanSignsGlyph):
    name = "three_less_than_signs_liga"
    components = ["less_than_sign"] * 3
    number_characters = 3


class ThreeGreaterThanSignsGlyph(TwoGreaterThanSignsGlyph):
    name = "three_greater_than_signs_liga"
    components = ["greater_than_sign"] * 3
    number_characters = 3


class ThreeLessThanSigns2Glyph(TwoLessThanSigns2Glyph):
    """<<< with the wide signs (ss03)."""

    name = "three_less_than_signs_2_liga"
    components = ["less_than_sign_2"] * 3
    number_characters = 3


class ThreeGreaterThanSigns2Glyph(TwoGreaterThanSigns2Glyph):
    """>>> with the wide signs (ss03)."""

    name = "three_greater_than_signs_2_liga"
    components = ["greater_than_sign_2"] * 3
    number_characters = 3


class TwoVerticalLinesGlyph(CenteredLigatureGlyph):
    name = "two_vertical_lines_liga"
    components = ["vertical_line"] * 2
    forbidden_neighbors = ["vertical_line"]
    number_characters = 2
    sign_class = VerticalLineGlyph


class ThreeAsterisksGlyph(CenteredLigatureGlyph):
    name = "three_asterisks_liga"
    components = ["asterisk"] * 3
    forbidden_neighbors = ["asterisk"]
    number_characters = 3
    sign_class = AsteriskGlyph
    pitch = {400: 0.85, 700: 0.95}
    stagger = 0.2
