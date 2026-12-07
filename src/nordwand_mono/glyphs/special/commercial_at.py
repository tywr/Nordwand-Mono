from nordwand_mono.glyphs import Glyph
from nordwand_mono.draw.loop import draw_loop
from nordwand_mono.draw.arch import draw_arch
from nordwand_mono.draw.rect import draw_rect
from nordwand_mono.draw.corner import draw_corner


class CommercialAtGlyph(Glyph):
    name = "commercial_at"
    unicode = "0x40"
    offset = 0
    width_ratio = 1.22
    bottom_offset_ratio = 0.12
    bottom_reach = 0.66
    inner_ratio_x = 0.66
    inner_ratio_y = 0.55
    ending_thickness = 0.8
    hx_ratio = 1
    hy_ratio = 1
    taper = 0.65
    stroke_x_ratio = {400: 1, 700: 0.838}
    stroke_y_ratio = {400: 1, 700: 0.862}

    def draw(self, pen, dc):
        b = dc.body_bounds(
            offset=self.offset,
            height="cap",
            overshoot_top=True,
            overshoot_left=True,
            overshoot_right=True,
            width_ratio=self.width_ratio,
            uppercase=True,
        )
        sx, sy = self.get_strokes(dc)
        xb = b.x1 + b.width * self.bottom_reach
        y1 = b.y1 - b.height * self.bottom_offset_ratio
        # The a centered in the loop, from its bottom y1 to its top: as much
        # room above it as below
        ymid = (y1 + b.y2) / 2
        wi, hi = self.inner_ratio_x * b.width, self.inner_ratio_y * b.height
        xi1, xi2 = b.x2 - wi, b.x2
        yi1, yi2 = ymid - hi / 2, ymid + hi / 2
        hx, hy = self.hx_ratio * b.hx, self.hy_ratio * b.hy
        ihx, ihy = self.inner_ratio_x * b.hx, self.inner_ratio_y * b.hy

        draw_arch(
            pen,
            sx,
            sy,
            xi1,
            yi1,
            xi2,
            yi2,
            ihx,
            ihy,
            side="right",
            taper=min(1, self.taper * dc.taper),
        )

        draw_corner(
            pen,
            sx,
            sy,
            b.x2,
            b.ymid,
            b.xmid,
            b.y2,
            hx,
            hy,
            orientation="top-left",
        )
        draw_loop(
            pen,
            sx,
            sy,
            b.x1,
            y1,
            b.x2,
            b.y2,
            hx,
            hy,
            cut="right",
        )

        draw_rect(pen, b.x2 - sx, yi1, b.x2, b.ymid)
        draw_rect(pen, b.xmid, y1, xb, y1 + sy)
