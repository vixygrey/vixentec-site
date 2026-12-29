# VixenTec brand guide

VixenTec is a room in **the estate**, the shared visual theme across [vixygrey](https://github.com/vixygrey)'s repositories.
Each project has its own glyph, room, and motif, and all of them share one palette, one type system, and one voice.

## Identity

| | |
| --- | --- |
| **Name** | VixenTec |
| **Room** | *the parlour* |
| **Glyph** | 🦊 |
| **Hook** | Blooded in healthcare IT. Fresh blooms in Rust and AWS. |

**Motif.** A full moon behind a blossoming branch that grows from a trunk on the ground, after the hero art on vixentec.com (`site/img/hero.svg`).

**Why.** The parlour is where the estate receives its guests and does its business. VixenTec is Grey's consulting practice, so it gets the quietest room and the plainest voice.

## Assets

The artwork lives in `.assets/`.
[Gildframe](https://github.com/vixygrey/gildframe) draws it with `gildframe frame --motif vixentec-site`.

| File | Size | Use |
| --- | --- | --- |
| `vixentec-masthead.png` | 2400×600 (4:1, 2× density) | Top of the README |
| `vixentec-social-preview.png` | 1280×640 (2:1) | Repository settings, social preview |
| `vixentec-masthead.svg`, `vixentec-social-preview.svg` | Sources | What `frame` draws |

Redraw them, from the repository's root, with:

```sh
gildframe frame --motif vixentec-site --name VixenTec --room "the parlour" --tagline "Blooded in healthcare IT. Fresh blooms in Rust and AWS." > .assets/vixentec-masthead.svg
gildframe frame --motif vixentec-site --name VixenTec --room "the parlour" --tagline "Blooded in healthcare IT. Fresh blooms in Rust and AWS." --png > .assets/vixentec-masthead.png
gildframe frame --size social --motif vixentec-site --name VixenTec --room "the parlour" --tagline "Blooded in healthcare IT. Fresh blooms in Rust and AWS." > .assets/vixentec-social-preview.svg
gildframe frame --size social --motif vixentec-site --name VixenTec --room "the parlour" --tagline "Blooded in healthcare IT. Fresh blooms in Rust and AWS." --png > .assets/vixentec-social-preview.png
```

Use the PNGs, not the SVGs, in READMEs, because SVG text depends on the viewer's installed fonts.

## Voice

- The GitHub description starts with the glyph, then the hook, then a plain sentence saying what the project is.
- Keep it dry and witty rather than edgy: "unholy by night," not horror.
- The theme never hides technical facts. Commands, APIs, errors, and machine-readable output stay plain.
- The fox is VixenTec's glyph, for the vixen in its name, while the sakura stays its mark in the artwork and favicon (`site/favicon.svg`) and 🌸 marks the GitHub profile as a whole.
- The site follows the Estate colour palette. The theme lives in the colours, the type, the headline, the hero art, and the estate projects' own names. Everything else on the page is plain business copy ([theme-on-the-site](../docs/decisions/theme-on-the-site.md)).
- Copy follows the copy-integrity rules in [AGENTS.md](../AGENTS.md#copy-integrity): nothing Grey can't defend in an interview, AWS shown as recent work, no invented figures, testimonials or logos.

## The site

The page uses the full Estate terminal palette as CSS tokens; the table and contrast notes are in [design §3.3](../docs/design.md#33-visual-system).
Its type differs from the artwork in one way: body text is Inter and labels are JetBrains Mono, with Liberation Serif for headings only.
`crimson` is used for the rule under section titles and never for text.

## Palette

| Role | Name | Hex |
| --- | --- | --- |
| Sky, top | Nightshade | `#14060B` |
| Sky, bottom | Wine | `#3D0716` |
| Silhouettes and ground | Ink | `#0B0306` |
| Accent: lit windows, rules, glows | Crimson | `#C2185B` |
| Petals and subtitles | Blossom | `#F4B6C2` |
| Titles, moon, candles | Bone | `#F6ECE4` |
| Body and tagline text | Mist | `#D9C3C8` |

The background is always a vertical gradient from Nightshade to Wine.
Crimson is the only saturated color, so keep it to small accents.
Blossom petals drift across every piece in small numbers: five or six, never a flurry.
The full terminal palette, with syntax and status colors, is Estate in [Hallow's `theme/palette.json`](https://github.com/vixygrey/hallow/blob/main/theme/palette.json).

## Typography

| Element | Typeface | Style |
| --- | --- | --- |
| Project name | Liberation Serif (fallback: Georgia, serif) | Regular, slight letter-spacing, Bone |
| Room title | Liberation Serif | Italic, wide letter-spacing, Blossom, lowercase |
| Tagline | Liberation Sans (fallback: sans-serif) | Regular, Mist |

A thin Crimson rule separates the room title from the tagline.

## Layout

- Text block on the left, motif on the right, ground band along the bottom in Ink.
- Keep the name and motif clear of the outer 40 px, because social previews get cropped at the edges in some places.
- One motif per project. Don't borrow another room's motif.

## Don't

- Add new colors, gradients, or drop shadows.
- Use emoji inside SVG text, because it can render as an empty box on GitHub. Draw a petal instead.
- Use real logos, characters, or other people's artwork in estate pieces.
- Stretch the masthead to fit a 2:1 slot; use the social preview there instead.
