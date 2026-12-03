from nordwand_mono.glyphs.numbers.zero_round import ZeroRoundGlyph
from nordwand_mono.glyphs.numbers.zero_slashed import ZeroSlashedGlyph


class ZeroRoundSlashedGlyph(ZeroRoundGlyph, ZeroSlashedGlyph):
    """Round zero with a slash (cv01=3): the ring of zero_round, the mark of
    zero_slashed."""

    name = "zero_round_slashed"
    font_feature = {"cv01": 3}
