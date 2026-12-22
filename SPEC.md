# Avatar Maker: layer spec (v1)

Every asset (heads, hair, beards, mustaches, accessories) follows this spec. Paste it into every Gemini prompt along with the base head SVG.

## Canvas
- `viewBox="0 0 512 512"`, transparent background, no width/height tricks, no `<image>`, no filters, no gradients.
- Everything is symmetric about **x = 256**.
- Flat shapes only. Paths, ellipses, circles, rects.

## Layer order (bottom to top)
1. `hair-back` (hair behind the head and neck)
2. `body` (neck, neck shadow, shoulders)
3. `head` (ears, head shape)
4. `face` (brows, eyes, nose, mouth)
5. `beard`
6. `mustache`
7. `hair-front` (hair on top of the head)
8. `accessories` (later)

Each asset file contains one top-level `<g id="...">` named for its layer, nothing else.

## Fixed anchors (identical on all 4 heads)
| Anchor | Value |
|---|---|
| Skull top | y = 80 |
| Hairline (forehead top, guide) | y = 128 |
| Brows | y = 184 to 194 |
| Eye centers | (212, 216) and (300, 216) |
| Nose base | y = 270 |
| Mouth | y = 300, x = 228 to 284 |
| Ears | centers (160, 228) and (352, 228), rx 16, ry 28 |
| Neck | x = 214 to 298, from y = 300 down |
| Shoulders meet neck | y = 404 |
| Mustache zone | x = 226 to 286, y = 274 to 298 |

## Head shapes (the only things that vary)
Half-width = distance from x = 256 to the head edge.

| Head | Chin y | Half-width at y=200 | y=280 | y=300 | y=320 | y=340 |
|---|---|---|---|---|---|---|
| oval | 352 | 92 | 82 | 74 | 62 | 41 |
| round | 344 | 100 | 85 | 74 | 58 | 27 |
| square | 352 | 92 | 89 | 83 | 71 | 52 |
| narrow | 366 | 84 | 77 | 72 | 63 | 50 |

Full numbers are in `anchors.json`.

## Fitting rules
- **Hair** is drawn against the skull (top y = 80, half-width about 80 to 100 at y = 128 to 200). It must cover the forehead/hairline area on all four heads, so overdraw the sides by 6 to 10 px rather than hugging one head.
- **Mustaches** stay inside the mustache zone and are never scaled.
- **Beards** are drawn on the **oval** head. The app scales them per head around the point (256, 270): `scaleX = halfWidthAt280(head) / 82` and `scaleY = (chinY(head) - 270) / (352 - 270)`. Keep the beard top edge at or above y = 270 so the scale origin stays hidden.

## Colors: CSS variables only
Use `style="fill:var(--NAME,#fallback)"`. Never hardcode other colors (except white and near-black on the eyes).

| Variable | Used for |
|---|---|
| `--skin`, `--skin-shade`, `--skin-line`, `--lip` | head, ears, neck, face lines (see `tones.json`) |
| `--iris` | eye color |
| `--brow` | eyebrows (the app sets this to the hair color) |
| `--shirt` | shoulders |
| `--hair`, `--hair-shade` | all hair, beards, mustaches (shade is for flat strand lines and inner shapes) |

The skin tones are the six DiceVerse `TONE_COLORS`, in the same order. The app must **inline** the SVGs. An `<img>` tag cannot see the page's CSS variables.

## File naming
`hair-front-01.svg`, `hair-back-01.svg`, `mustache-01.svg`, `beard-01.svg`. Two digits, starting at 01. A hairstyle with no back piece has no `hair-back` file.

## Launch asset targets
4 heads, 6 skin tones, 10 to 12 hairstyles, 4 mustaches, 5 to 6 beards.
