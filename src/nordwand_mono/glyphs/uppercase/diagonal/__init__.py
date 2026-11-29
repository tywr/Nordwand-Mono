from abc import ABC
from nordwand_mono.glyphs.uppercase import UppercaseGlyph


class DiagonalUppercaseGlyph(UppercaseGlyph, ABC):
    """A, V, W, X, Y: diagonal branches meeting at a vertex. The counter is cut
    where they cross, so the vertex keeps `section_height` of solid stroke
    instead of thickening"""

    width_ratio = 1.15
    height = "cap"
    branch_stroke_ratio = 1
    overlap = 0.25
    # Half a stroke (was 1): a full stroke of solid section made each vertex
    # read as a dark knot; M, N and the lowercase v, w follow the same rule
    section_height = 0.5

    def body(self, dc):
        return dc.body_bounds(
            offset=self.offset, height=self.height, width_ratio=self.width_ratio
        )
