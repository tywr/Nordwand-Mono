from fontTools.pens.reverseContourPen import ReverseContourPen
from fontTools.pens.transformPen import TransformPen

from nordwand_mono.glyphs import LigatureGlyph
from nordwand_mono.glyphs.ligatures.right_arrow import RightArrowGlyph
from nordwand_mono.glyphs.special.hyphen_minus import HyphenMinusGlyph
from nordwand_mono.draw.rect import draw_rect


class LeftArrowGlyph(LigatureGlyph):
    """Ligature glyph for <-, the -> turned to the left"""

    name = "left_arrow_liga"
    components = ["less_than_sign", "hyphen_minus"]
    feature_tags = (
        "liga",
        "ss02",
    )
    number_characters = 2
    joinable_right = True
    mirrored_class = RightArrowGlyph

    def draw(self, pen, dc, join_right=False):
        w = dc.window_width
        # The ->, mirrored over its two cells, reversed to keep the winding
        mirror = TransformPen(ReverseContourPen(pen), (-1, 0, 0, 1, 2 * w, 0))
        self.mirrored_class().draw(mirror, dc, join_left=join_right)
        if join_right:
            # Junction into the `-` after, as the joined `-` draw it
            s = HyphenMinusGlyph().horizontal_bar_stroke(dc)
            jw = s * dc.ligature_junction_width
            d = s * dc.ligature_dent_stroke
            draw_rect(pen, 2 * w - jw / 2, dc.math - d / 2, 2 * w + jw / 2, dc.math + d / 2)
