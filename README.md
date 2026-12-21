![Nordwand Mono](assets/banner.png)

Nordwand Mono is a compact neo-grotesk monospaced typeface designed for programming. Every glyph is drawn procedurally in Python, so the metrics and stroke weights can be adjusted to produce custom builds.

See the [specimen (PDF)](specimens/specimen.pdf) for an overview of the character set and weights.

To contribute, please read the [contribution guide](CONTRIBUTING.md).

## Design

Nordwand Mono combines elements of Adrian Frutiger's Univers with the proportions of JetBrains Mono. The name refers to the north faces (*Nordwände*) of the Swiss Alps, and to the Swiss typographic tradition the design draws on.

Other references include:

- Univers (Adrian Frutiger)
- SF Pro and SF Mono (Apple)
- Alpes Mono (Sharp Type)
- Ubuntu Mono (Dalton Maag)
- Berkeley Mono (U.S Graphic Company)

## OpenType features

### Character variants

Alternative designs are available for several characters. See [alternative characters](doc/alternative_characters.md) for a visual comparison and the corresponding feature tags.

### Stylistic sets

Stylistic sets switch groups of related glyphs at once:

| Tag | Effect |
| --- | --- |
| `ss01` | Classic `l` and `m`, serifed `r` and `f` (upright `l` and `f` only) |
| `ss02` | Arrow ligatures |
| `ss03` | Wide-angled `<`, `>` and arrow heads |
| `ss10` | All optional ligatures (see below) |

See [stylistic sets](doc/stylistic_sets.md) for details and for instructions on enabling them in common editors and terminals.

### Ligatures

Ligatures are minimal and mostly opt-in:

| Ligatures | Enabled by |
| --- | --- |
| `->` `<-` `<->` `=>` `<=>` | On by default (`liga`), or `ss02` where `liga` is off |
| Joined runs of `-` `=` `_` `#` `+` (`<---->`, `<====>`, `####`) | `dlig` or `ss10` |
| `<=` `>=` `!=` `/=` | `dlig` or `ss10` |
| `..` `...` `::` `!!` `??` `&&` `\|\|` `***` | `ss10` |
| `<<` `>>` `<<<` `>>>` `<>` | `ss10` |
| `>-` `-<` `>>-` `-<<` | `ss10` |

`ss10` turns on every optional ligature at once. The `ss10` ones only apply to the exact sequence: a longer run such as `....` or `<<<<` stays as typed. With `ss03`, the ligatures made of `<` and `>` use the wide-angled signs.

To turn them all on, enable `ss10` in your editor or terminal, for example:

```
# VS Code (settings.json)
"editor.fontLigatures": "'ss10'"

# Ghostty
font-feature = ss10

# kitty, once per style (names from `kitty +list-fonts --psnames`)
font_features <PostScript name> +ss10

# WezTerm
config.harfbuzz_features = { "ss10" }

/* CSS */
font-feature-settings: "ss10";
```

See [stylistic sets](doc/stylistic_sets.md#enabling-a-feature) for more.

## Installation

Prebuilt font files are attached to each [release](../../releases).

## Building from source

Requirements: [uv](https://docs.astral.sh/uv/getting-started/installation/).

```sh
make install     # install the Python dependencies
make build-font  # build TTF, WOFF and WOFF2 into ./fonts
make build       # build the fonts, banner, specimen, samples and docs
```

### Nerd Font variant

Nerdwand Mono is the [Nerd Font](https://www.nerdfonts.com) variant of Nordwand Mono, patched with the complete icon set. Icons occupy a single cell, so the font remains strictly monospaced. OTF and TTF files are attached to each [release](../../releases). To build it locally:

```sh
make build-font      # build the regular family into ./fonts
make build-nerd-font # patch it into ./fonts/nerd-font
```

This additionally requires [FontForge](https://fontforge.org) (`brew install fontforge` on macOS, `apt install fontforge` on Debian and Ubuntu), and network access on the first run to download the Nerd Fonts patcher. The patched fonts are written to `./fonts/nerd-font/{otf,ttf}`, alongside the font license and the licenses of the bundled icon sets.

## Custom builds

Each glyph is a Python class drawn from a drawing context that holds the font metrics (x-height, cap height, stroke weights, etc.). Overriding these values produces a custom build.

1. Copy `config.example.yml` to `config.yml` and edit the values.
2. Preview individual glyphs:

   ```sh
   uv run python -m nordwand_mono.visualize --config config.yml lowercase_a
   ```

3. Build the fonts:

   ```sh
   uv run python -m nordwand_mono.generate_font --config config.yml
   ```

   The files are written to `./custom-fonts/<FamilyName>`, so they do not overwrite the default build.

> [!WARNING]
> The design is tuned for the default metrics. Some glyphs may need adjustments when the metrics are changed.

### Example configurations

The [`configs`](configs) folder contains alternative configurations, each with a `config.yml` and a `sample.png` rendered from it. To add one, create `configs/<name>/config.yml` and run:

```sh
uv run python -m nordwand_mono.scripts.config_sample <name>
```

This builds the Regular weight (or another weight with `--weight`) and writes `configs/<name>/sample.png`.

### Weights

The stroke widths in the configuration define the Regular weight; all other weights are derived from them. To select which weights are exported, or to give a weight explicit stroke widths, add a `weights` section:

```yaml
weights:
  400:
  425:
    name: Book
    stroke_x: 90   # vertical strokes
    stroke_y: 84   # horizontal strokes
    stroke_alt: 72 # crossbars, e.g. the bar of e
  700:
```

Only the listed weights are built.

## Character set

![Character set](assets/samples/sample_char.png)

The font covers Latin (including the accented letters of most European languages) and Cyrillic.

It also includes the [Powerline](https://github.com/powerline/powerline) symbols (U+E0A0–U+E0A3) and segment dividers (U+E0B0–U+E0BF): arrows, rounded ends, corner triangles and diagonals. The dividers span the full line height and slightly overlap the adjacent cell, so status lines render without the Nerd Font variant.

## Weights

![Weights](assets/samples/sample_weights.png)

## Samples

![Les Drus](assets/samples/les_drus.png)

### Python

![Python sample](assets/samples/sample_1.png)

### C++

![C++ sample](assets/samples/sample_2.png)

### Haskell

![Haskell sample](assets/samples/sample_3.png)

### Cyrillic

![Cyrillic sample](assets/samples/sample_cyrillic.jpg)

### Greek

![Greek sample](assets/samples/sample_greek.jpg)

### Powerline

![Powerline sample](assets/samples/sample_powerline.png)

## License

The font files are licensed under the [SIL Open Font License 1.1](LICENSE-FONT.txt). The source code is licensed under the [MIT License](LICENSE.txt).
