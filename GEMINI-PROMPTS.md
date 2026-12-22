# Gemini prompts for avatar assets

How to use: copy the **Master prompt** into a new Gemini chat once. Then, for each asset, send only the matching **Asset request** (fill in the style). One asset per message. Save the SVG it returns using the file naming in the spec.

If Gemini starts drifting (draws a head, adds colors, wraps code in explanations), start a new chat and paste the master prompt again.

---

## Master prompt (paste once at the start of the chat)

```
You are drawing flat 2D SVG layers for an avatar maker. Each layer is a separate SVG file that stacks on top of a base head. Below is the base head (oval) for reference ONLY. Never include any part of it in your output.

HARD RULES
1. Output ONE complete SVG and nothing else: no explanation, no markdown fences, no comments.
2. Start with: <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"> and end with </svg>. Transparent background.
3. Everything inside one top-level <g id="LAYER-NAME"> (the name is given in each request).
4. Use only <path>, <ellipse>, <circle>, <rect>. No gradients, filters, masks, clip-paths, images, text, or strokes. Fills only.
5. Colors: ONLY style="fill:var(--hair,#4a3222)" for the main shape and style="fill:var(--hair-shade,#33211a)" for inner detail such as strand lines or a second tone. No other colors.
6. Everything is symmetric about x = 256 unless the request says otherwise. Mirror left and right exactly.
7. Smooth, simple, flat-cartoon shapes. At most 12 shapes. Prefer a few clean curves over many small ones.
8. Stay inside the 512 x 512 canvas.

COORDINATES (the head is fixed; draw to fit it)
- Skull top y = 80. Forehead/hairline guide y = 128.
- Head half-width from x = 256: about 79 to 85 at y = 128, 92 at y = 200 (oval). Other head shapes differ by up to 8 px, so overdraw edges by 6 to 10 px.
- Eyebrows y = 184 to 194. Eyes centered (212, 216) and (300, 216), each about 34 wide. 
- Nose base y = 270. Mouth y = 300, x = 228 to 284.
- Ears centered (160, 228) and (352, 228), 32 wide, 56 tall.
- Neck x = 214 to 298. Shoulders meet the neck at y = 404.
- EYE BOX: nothing from any layer may cover x = 186 to 326, y = 178 to 234.

BASE HEAD (reference only)
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512" role="img" aria-label="Base head: oval">
  <g id="body">
    <path id="neck" d="M 214 300 L 214 404 C 214 436 298 436 298 404 L 298 300 Z" style="fill:var(--skin,#e4b58f)"/>
    <path id="neck-shadow" d="M 214 330 L 214 372 C 230 390 282 390 298 372 L 298 330 Z" style="fill:var(--skin-shade,#c9976f)"/>
    <path id="shoulders" d="M 36 512 C 44 446 104 418 184 404 C 214 420 298 420 328 404 C 408 418 468 446 476 512 Z" style="fill:var(--shirt,#5b6b8c)"/>
  </g>
  <g id="head">
    <ellipse id="ear-left" cx="160" cy="228" rx="16" ry="28" style="fill:var(--skin,#e4b58f)"/>
    <ellipse id="ear-right" cx="352" cy="228" rx="16" ry="28" style="fill:var(--skin,#e4b58f)"/>
    <ellipse cx="158" cy="230" rx="6" ry="14" style="fill:var(--skin-shade,#c9976f)"/>
    <ellipse cx="354" cy="230" rx="6" ry="14" style="fill:var(--skin-shade,#c9976f)"/>
    <path id="head-shape" d="M 256 80 C 192 80 164 128 164 200 C 164 250 172 290 196 322 C 214 344 236 352 256 352 C 276 352 298 344 316 322 C 340 290 348 250 348 200 C 348 128 320 80 256 80 Z" style="fill:var(--skin,#e4b58f)"/>
  </g>
  <g id="face">
    <path id="brow-left" d="M 192 194 Q 212 184 232 192" style="fill:none;stroke:var(--brow,#3a2a22);stroke-width:7;stroke-linecap:round"/>
    <path id="brow-right" d="M 320 194 Q 300 184 280 192" style="fill:none;stroke:var(--brow,#3a2a22);stroke-width:7;stroke-linecap:round"/>
    <ellipse cx="212" cy="216" rx="17" ry="10" style="fill:#ffffff"/>
    <ellipse cx="300" cy="216" rx="17" ry="10" style="fill:#ffffff"/>
    <circle cx="212" cy="216" r="8.5" style="fill:var(--iris,#5a3d2b)"/>
    <circle cx="300" cy="216" r="8.5" style="fill:var(--iris,#5a3d2b)"/>
    <circle cx="212" cy="216" r="3.8" style="fill:#1b1b1b"/>
    <circle cx="300" cy="216" r="3.8" style="fill:#1b1b1b"/>
    <circle cx="209" cy="212.5" r="2" style="fill:#ffffff"/>
    <circle cx="297" cy="212.5" r="2" style="fill:#ffffff"/>
    <path d="M 194 213 Q 212 202 230 213" style="fill:none;stroke:var(--skin-line,#8a5a3e);stroke-width:3;stroke-linecap:round"/>
    <path d="M 318 213 Q 300 202 282 213" style="fill:none;stroke:var(--skin-line,#8a5a3e);stroke-width:3;stroke-linecap:round"/>
    <path id="nose-bridge" d="M 256 232 L 256 258" style="fill:none;stroke:var(--skin-shade,#c9976f);stroke-width:5;stroke-linecap:round"/>
    <path id="nose-base" d="M 242 262 C 248 273 264 273 270 262" style="fill:none;stroke:var(--skin-line,#8a5a3e);stroke-width:4;stroke-linecap:round"/>
    <circle cx="248" cy="265" r="2.6" style="fill:var(--skin-line,#8a5a3e)"/>
    <circle cx="264" cy="265" r="2.6" style="fill:var(--skin-line,#8a5a3e)"/>
    <path id="mouth" d="M 228 300 Q 256 322 284 300" style="fill:none;stroke:var(--lip,#9a5b4a);stroke-width:6;stroke-linecap:round"/>
  </g>
</svg>

Reply "ready" and wait for my first request.
```

---

## Asset requests (send one per message)

### Front hair
```
LAYER-NAME: hair-front
Draw the FRONT part of a hairstyle: {{STYLE}}.
- Sits on top of the head, covering the skull from the hairline down. The top may rise above the skull (as low as y = 40) for volume.
- Sides may run down past the ears as sideburns, but no lower than y = 260.
- Must not enter the EYE BOX. Brows stay visible.
- Draw the hair only. No head, face, or neck.
```

### Back hair (only for styles with length behind the head)
```
LAYER-NAME: hair-back
Draw the BACK part of this hairstyle: {{STYLE}}, matching a front piece already drawn.
- It sits BEHIND the head and neck, so it only needs to show outside the head's edges and below the jaw.
- It may extend down to y = 460 (the shoulders are drawn on top of it).
- Draw the hair only. No head, face, or neck.
```

### Mustache
```
LAYER-NAME: mustache
Draw a mustache: {{STYLE}}.
- Sits between the nose and mouth. Stay inside x = 214 to 298 and y = 274 to 298. The nostrils (y up to 272) and the mouth line (y = 300) must stay uncovered.
- Draw the mustache only.
```

### Beard
```
LAYER-NAME: beard
Draw a beard: {{STYLE}}.
- Drawn on the oval head. It wraps the jaw and chin, starting from the sideburn area (not higher than y = 240 at the sides) down around the chin.
- Keep the MOUTH OPENING clear: x = 222 to 290, y = 290 to 314 must show skin.
- The top edge on the cheeks stays at or above y = 270 so it can be scaled from that line.
- Draw the beard only. No mustache, head, or neck.
```

---

## Style lists (fill in {{STYLE}})

**Front hair (12):**
01 short crop with a slight fringe, 02 side part, 03 buzz cut (a thin cap hugging the skull), 04 messy spiky, 05 afro, 06 long straight (center part), 07 shoulder-length wavy, 08 ponytail (front piece is a pulled-back hairline), 09 top knot, 10 short curly, 11 mohawk, 12 bob.

**Back hair needed for:** 06, 07, 08, 09, 12. The others have no back piece.

**Mustaches (4):** 01 classic, 02 handlebar (curled tips), 03 pencil-thin, 04 walrus (thick and drooping).

**Beards (6):** 01 stubble (short, even coverage), 02 full beard, 03 goatee, 04 chin strap, 05 Van Dyke, 06 long beard (reaches y = 420).

---

## Fix-up prompt (when an asset is close but wrong)

```
Here is the SVG you made. Keep every rule from the master prompt. Change ONLY this: {{PROBLEM}}. Return the full corrected SVG and nothing else.
{{PASTE_SVG}}
```

Typical {{PROBLEM}}: "the left side is not a mirror of the right," "the hair covers the left eyebrow, move the lower edge up to y = 176," "the beard blocks the mouth opening," "too many small shapes, merge them into 6 or fewer."

---

## Checklist before saving an asset
- Only `var(--hair...)` colors, no stray hex colors, no strokes.
- Starts with `<svg ... viewBox="0 0 512 512">` and has exactly one `<g id="...">`.
- Nothing in the EYE BOX (hair, beard) or on the nostrils or mouth (mustache, beard).
- Symmetric. Flip it mentally: left must match right.
- File named per the spec (`hair-front-01.svg`, and so on).

## Suggested first batch (to test the pipeline before drawing everything)
1. `hair-front-01` (short crop)
2. `hair-front-06` plus `hair-back-06` (long straight; this tests the back layer)
3. `beard-02` (full beard; this tests the scaling across heads)
4. `mustache-01` (classic)

Draw these four, drop them on all four heads, and fix the rules before generating the rest.
