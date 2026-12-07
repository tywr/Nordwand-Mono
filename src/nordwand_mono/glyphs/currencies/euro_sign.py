from fontTools.misc.transform import Transform
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.transformPen import TransformPen

from nordwand_mono.config import FontConfig as fc
from nordwand_mono.glyphs.currencies import CurrencyGlyph


class EuroSignGlyph(CurrencyGlyph):
    name = "euro_sign"
    unicode = "0x20AC"
    offset = -10
    c_width_ratio = 0.94
    overhang = 0.2

    def draw_base(self, pen, dc):
        from nordwand_mono.glyphs.uppercase.round.c import UppercaseCGlyph

        c = UppercaseCGlyph()
        c.width_ratio = self.c_width_ratio
        recording = RecordingPen()
        c.draw(recording, dc)
        bounds = BoundsPen(None)
        recording.replay(bounds)
        cx1, _, cx2, _ = bounds.bounds

        # Center the C and the bars together in the cell
        ov = self.overhang * (cx2 - cx1)
        dx = fc.window_width / 2 - (cx1 - ov + cx2) / 2
        recording.replay(TransformPen(pen, Transform(1, 0, 0, 1, dx, 0)))

    def draw_bars(self, pen, dc):
        cx1, _, cx2, _ = self.base_bounds
        self.draw_double_horizontal_bar(pen, dc, cx1 - self.overhang * (cx2 - cx1))
