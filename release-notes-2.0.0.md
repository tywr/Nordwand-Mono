### Breaking changes

- **New default zero.** The default `0` is now the straight-sided zero with a
  dot (Berkeley Mono style, formerly `cv01=2`). The `cv01` values are
  reassigned:

  | `cv01` | 1.6.0 | 2.0.0 |
  | --- | --- | --- |
  | off | round, dotted | straight-sided, dotted |
  | `1` | round, slashed | straight-sided, slashed |
  | `2` | straight-sided, dotted | round, dotted |
  | `3` | | round, slashed |

  To keep the 1.6.0 zero, enable `cv01=2`.
- **Wider lowercase spacing.** `min_margin_lowercase` goes from 26 to 30, and
  the spacing of the lowercase was reworked (notably `i`, `j`, `k`, `r`, `v`,
  `y`). Line lengths in the lowercase change slightly.
- **Bold weights redrawn.** The weights above Regular were reworked across the
  font (strokes, joints, openings), so outlines and colour differ noticeably
  from 1.6.0.
- **Custom builds and glyph code:**
  - `stroke_x_dampening` and `stroke_y_dampening` are removed. A glyph's stroke
    ratios are now a number or a `{weight: ratio}` dict, e.g.
    `stroke_x_ratio = {400: 0.95, 700: 0.854}`, interpolated between weights.
  - Weight-dependent glyph parameters use the same dict syntax, read with
    `self.weighted(dc, "name")`. The `*_shift_coefficient` attributes are
    removed.
  - The currency glyphs (`$`, `¢`, `¥`) moved to
    `nordwand_mono.glyphs.currencies`. `zero_hexagon` and
    `latin/lowercase/tesh.py` are removed: the straight-sided zero is now
    `zero`, and `ʧ` lives with the other digraphs.

### Added

- Arrow ligatures `<-`, `<->` and `<=>` (`<=` stays as is). Like `->` and
  `=>`, they're on by default with `liga` and with `ss02`, and `liga=0` turns
  them off. With `dlig` as well, the arrows join the runs of `-` and `=` next
  to them (`<---->`, `<====>`).
- Round zeros: dotted (`cv01=2`) and slashed (`cv01=3`).
- Open single-story `a` (`cv02=2`), in the regular only.
- Alternative `i` and `ı` (`cv08=1`), in the regular only. The italic uses
  them by default.
- Number sign with slanted bars (`cv30=1`).
- Config options: `accent_width`, and `square_corner_gx` and
  `square_corner_gy` for the handles of square corners (tails of `l`, `t`,
  `f`, `j`). Every config key, including `hx` and `hy`, can now be set per
  weight.
- `use_config(cls)` and `generate_font.main(config=cls)` build the font from
  a `FontConfig` subclass.
- Tooling: a glyph gallery page; the lab gets a home page, and `make lab`
  rebuilds on change. There's an ink density heat map in the previewer
  (`visualize --heatmap`), and a `colour_heatmap` script compares builds and
  fonts. The colour checks are described in `CONTRIBUTING.md`.

### Changed

- **Colour and bold weights:** stroke weights were evened out across all
  weights, with deeper ink traps and fewer dark spots. Dense glyphs (`M`, `W`,
  `N`, `m`, `w`, `#`) have a lighter colour.
- **Numbers:** reshaped across weights (`2`, `3`, `4`, `5`, `6`, `9`), with
  less taper on `6` and `9`, a wider opening on `5`, and a smaller dot in the
  zero in bold.
- **Uppercase:** reworked `M`, `N`, `X` and `W` (strokes, joints, widths).
  Also adjusted: the openings of `P` and `R`, the bar of `A`, the junction of
  `B`, the joint of `Y`, the tail of `Q`, `G`, `J` and `K`, and the curve
  thinning of `S`.
- **Lowercase:** adjusted `a` (bottom bowl, higher arch), `e`, `f`, `t`, `g`
  (the middle bar moves in bold), `m`, `s`, `v`, `y`, `w`, `æ`, `ð`, `ß` and
  `ø`. The `r` is slightly narrower, and the alternative `r` was reworked.
- **Punctuation and symbols:** redrawn `&`, `!`, `?` (smaller gap), quotes,
  comma, `%`, `‰`, `{}`, `«»`, `§`, primes and `$ ¢ ¥`. The `@` centers its
  `a`, and `#` sits on the baseline.
- **Arrow ligatures** are drawn as an arrow head and an extended hyphen or
  equals sign.
- **Accents:** better scaling across weights and positions, and a slight
  offset on the grave. The tilde stroke and width are adjusted in bold.
- **Greek:** `π`, `σ`, `ι`, `μ` (bold) and `δ` were reworked, and the tailed
  lowercase letters are adjusted in bold.
- **Digraphs** (`ʣ`, `ʤ`, `ʦ`, `ʧ`, `ɮ`): lighter strokes, and fixes for thin
  weights. `ʦ` joins the foot of the `t` to the `s` in one continuous stroke.

### Fixed

- Stacked accents bleeding above the top of the cell.
- `ǫ` and the other ogonek glyphs, and the accent anchor of `r`.
- Uppercase letters with tonos.
- `љ` and `њ` in bold.
- Weight of the italic `e` and the low-bar `f` in bold.
- `v`, `w` and `y` overlaps in bold, and the bold `K` and `w`.
- Heavy check mark.
- Circumflex at the boldest weights.
- `stroke_alt` in the light build.
