from nordwand_mono.glyphs.accents import Accent
from nordwand_mono.draw.rect import draw_rect


class Macron(Accent):
    name = "macron"
    unicode = "0xAF"
    width = 0.95
    stroke_y_ratio = 1.0
    stroke_y_dampening = 0.75

    def draw_at(self, pen, dc, x, y):
        _, s = self.get_strokes(dc)
        w = self.width * dc.accent_width
        draw_rect(pen, x - w / 2, y - s / 2, x + w / 2, y + s / 2)
