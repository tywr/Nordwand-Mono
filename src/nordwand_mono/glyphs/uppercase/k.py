import ufoLib2
from booleanOperations.booleanGlyph import BooleanGlyph
from nordwand_mono.glyphs.uppercase import UppercaseGlyph
from nordwand_mono.draw.rect import draw_rect
from nordwand_mono.draw.parallelogramm import draw_parallelogramm
from nordwand_mono.draw.trap import draw_crotch_trap


def draw_k(pen, dc, glyph, b, stem_top, draw_stem=True):
    """Stem, leg and arm of K and k. The arm and leg leave the stem from the
    same section at ymid, so stem, arm and leg pile up in one solid wedge that
    reads as a dark knot. An ink trap cuts the crotch back towards the stem by
    `trap_depth` x stroke, tapering along each branch over `trap_height` x
    stroke, so the junction keeps the weight of a single stroke."""
    xb = b.x1 + glyph.branch_overlap * dc.stroke_x
    xtop = b.x2 - glyph.upper_branch_offset * b.width
    ymid = b.y1 + glyph.mid_ratio * b.height

    shape = ufoLib2.objects.Glyph()
    spen = shape.getPen()

    # Left ascender stem
    if draw_stem:
        draw_rect(spen, b.x1, 0, b.x1 + dc.stroke_x, stem_top)

    # Lower branch
    _, d = draw_parallelogramm(
        spen,
        glyph.lower_stroke_ratio * dc.stroke_x,
        xb,
        ymid,
        b.x2,
        b.y1,
        direction="bottom-right",
    )

    # Upper branch
    draw_parallelogramm(
        spen,
        0,
        xb,
        ymid,
        xtop,
        b.y2,
        overwrite_section=d,
    )

    if glyph.trap_depth <= 0:
        shape.draw(pen)
        return

    # Crotch: where the arm's lower edge meets the leg's upper edge. The trap
    # never reaches into the stem itself.
    xc = xb + d
    depth = min(glyph.trap_depth * dc.stroke_x, xc - (b.x1 + dc.stroke_x))
    cut = ufoLib2.objects.Glyph()
    draw_crotch_trap(
        cut.getPen(),
        (xc, ymid),
        (xtop, b.y2),
        (b.x2, b.y1),
        -depth,
        glyph.trap_height * dc.stroke_x,
    )
    BooleanGlyph(shape).difference(BooleanGlyph(cut)).draw(pen)


class UppercaseKGlyph(UppercaseGlyph):
    name = "uppercase_k"
    unicode = "0x4B"
    offset = 50
    width_ratio = 1.0
    branch_ratio = 0.65
    mid_ratio = 0.55
    upper_branch_offset = 0.05
    lower_stroke_ratio = 1.08  # was 1.0: gives back the ink the trap removes
    branch_overlap = 0.8
    # Ink trap in the crotch, in stroke widths (see draw_k)
    trap_depth = 0.6
    trap_height = 1.8

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset,
            width_ratio=self.width_ratio,
            overshoot_right=True,
            overshoot_left=True,
            height="cap",
        )
        draw_k(pen, dc, self, b, dc.cap)
