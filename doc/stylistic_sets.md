# Stylistic Sets and Optional Ligatures

These OpenType features switch a group of related glyphs at once. They are off
by default and can be turned on independently.

| Feature | Affects | Effect |
| --- | --- | --- |
| `ss01` | `l` `m` `r` `f` | Uses the standard constructions of the `l` and the `m`, and the serifed `r` and `f` |
| `ss02` | `->` `<-` `<->` `=>` `<=>` | Turns on the arrow ligatures, even where standard ligatures (`liga`) are disabled |
| `ss03` | `<` `>` `->` `=>` | Uses a wide angle for the comparison signs and the arrow heads |
| `ss10` | `==` `<=` `!=` `::` `<<` `>-` … | Turns on all the optional ligatures |

## `ss01` — classic flavour

For those who prefer more conventional letterforms, `ss01` switches the `l`
and the `m` to their standard constructions, and the `r` and the `f` to their
serifed designs, in one go. It is equivalent to `cv03=1`, `cv06=1`, `cv11=1`
and `cv12=1`. In the italic, only the `m` changes; the `l`, the `r` and the
`f` keep their italic designs so the two styles stay easy to tell apart.

| Character | Default | `ss01` |
| --- | --- | --- |
| `l` | ![lowercase_l](alternative_characters/lowercase_l.png) | ![lowercase_l_2](alternative_characters/lowercase_l_2.png) |
| `m` | ![lowercase_m](alternative_characters/lowercase_m.png) | ![lowercase_m_2](alternative_characters/lowercase_m_2.png) |
| `r` | ![lowercase_r](alternative_characters/lowercase_r.png) | ![lowercase_r_2](alternative_characters/lowercase_r_2.png) |
| `f` | ![lowercase_f](alternative_characters/lowercase_f.png) | ![lowercase_f_5](alternative_characters/lowercase_f_5.png) |

To get the classic `l` in the italic as well, use `cv03=2` together with the
other character variants instead.

## `ss02` — arrow ligatures

`->`, `<-`, `<->`, `=>` and `<=>` are drawn as single arrows. They belong to
both the standard ligatures (`liga`, on by default) and `ss02`: turn `liga`
off (`liga=0`) to draw them as separate characters. Many editors and terminals
turn off `liga` for code; enabling `ss02` brings the arrows back without
enabling any other ligature. With `ss10` on as well, the arrows join
the runs of `-` and `=` before or after them (`<---->`, `<====>`).

## `ss03` — wide comparison signs and arrows

By default, `<` and `>` use a narrow angle, close to most coding fonts. `ss03`
switches them to a taller, wider-angled design, and gives the `->` and `=>`
ligatures the matching arrow head.

| Character | Default | `ss03` |
| --- | --- | --- |
| `<` | ![less_than_sign](alternative_characters/less_than_sign.png) | ![less_than_sign_2](alternative_characters/less_than_sign_2.png) |
| `>` | ![greater_than_sign](alternative_characters/greater_than_sign.png) | ![greater_than_sign_2](alternative_characters/greater_than_sign_2.png) |

`ss03` works together with `ss02`: with both on, the arrows use the wide head.

## `ss10` — optional ligatures

Every ligature other than the arrows is opt-in through `ss10`:

- Runs of two or more `=`, `-`, `_`, `#` or `+` join into a continuous line,
  e.g. for `====`, `----` or `____` separators. The run can be any length and
  every character keeps its own cell, so alignment and cursor movement are
  unaffected. Mixed runs such as `=-` are not joined. With the arrow ligatures
  on, the arrows join the runs before or after them (`<---->`, `<====>`).
- `<=`, `>=`, `!=` and `/=` are drawn as single signs over their two cells.
- `..`, `...`, `::`, `!!`, `??`, `&&`, `||` and `***` are moved together and
  centered on their cells.
- `<<`, `>>`, `<<<`, `>>>` and `<>` move their chevrons together, and `>-`,
  `-<`, `>>-` and `-<<` join the `-` to the chevron's tip. With `ss03`, they
  use the wide signs.

These only apply to the exact sequence: a longer run such as `....`, `!!!` or
`<<<<` stays as typed.

## Enabling a feature

CSS:

```css
code {
  font-family: "Nordwand Mono";
  font-feature-settings: "ss02", "ss03", "ss10";
}
```

kitty (`kitty.conf`), once per style you use, with the PostScript names listed
by `kitty +list-fonts --psnames`:

```
font_features <PostScript name> +ss02 +ss03 +ss10
```

Ghostty:

```
font-feature = ss02
font-feature = ss03
font-feature = ss10
```

WezTerm:

```lua
config.harfbuzz_features = { "ss02", "ss03", "ss10" }
```

The same mechanism enables the character variants listed in the
[alternative characters document](alternative_characters.md), e.g. `cv01` for
the slashed zero.
