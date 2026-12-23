# PersonaForge
Vector graphic avatar maker

## Build Queue

_Empty — nothing here yet._

## Build Planner

#1. Handoff mismatch: the top sets dark brown to `#32221a` / `#1f140f` (the app uses this), the hair color preset table still says TBD.

#2. `avatar-head.js`: build also writes one file (head art + drawing code, no UI) for DiceVerse. DiceVerse keeps emoji until our art can replace all its choices (male adult only so far); or offer our heads as an extra option beside emoji.

#3. Other groups, after the male set: female adult, male child, female child heads and hair. More parts and more complex.

#4. Clothes with color picker: hoodie, V-neck, crew neck, blazer, sweater, overalls.

#5. Expressions pack: eyes, brows, mouths (wink, squint, happy, surprised, tongue, concerned, raised). Needs overlays or a separate face layer; blink and eye movement off during wink/closed eyes.

#6. Background: solid or gradient, color list, on/off toggle.

#7. Accessories: glasses (opacity slider), earrings, earphones.

#8. Forehead shadow under the hair fringe for depth.

#9. More male hairstyles: mohawk and buzz cut first.

#10. Per-part color themes (e.g. clothing palettes).

#11. Export options: size presets (Play icon, profile photo, token), crop shape (circle, rounded, square) with corner radius, possibly SVG. Replace CSS variables with real colors first; eyes open and centered.

#12. Save slots.

#13. Weighted randomize: rare options (afro, bushy beard) come up less.

#14. Seeded random: a character name always gives the same avatar (RPG NPCs).

#15. Flip (mirror).

#16. Revenue: free app; ads or asset packs, undecided.

#17. Merge with the full-body builder: one app, two modes (head and shoulders, or full body with skeleton animation). Head is a shared part plugged onto the skeleton; export settings so other apps take only what they need. Get the body builder (built file + source) first to check canvas, style and skeleton fit; hold clothes (#4) until body proportions are known.

## Build Log

1. Imported Avatar Maker source and app.
   Files: `avatar-maker.html`, `assets/`, `tools/`, handoff, spec, prompts.
   Worked? Yes, 0 JS errors.

2. Renamed app to `index.html`.
   Files: `index.html`, `tools/make_app.py` (default output).
   Worked? Yes, 0 JS errors.
