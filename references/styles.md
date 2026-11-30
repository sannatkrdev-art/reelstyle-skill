# Style catalogue

Each style is a set of choices: background, card shape, type, colour, how the speaker is treated, how things move, and what music suits it. Pick one and stay in it.

Every style listed here is built: its scene page is in `engine/` and has been rendered and reviewed.

## The styles

| Style | Page | Look | Speaker | Motion | Music |
|---|---|---|---|---|---|
| **Glassmorphism** | `glass.html` | Frosted glass cards that blur what is behind them, soft white edges, dark grid at key moments | Cut-out, soft white rim, coloured glow on the grid | Eased blur-zooms, white light sweep | Modern, clean beat, 85-100 BPM |
| **Vector Art / Flat** | `styles.html?style=vector` | Bright flat colour, big simple shapes, white cards with thick black outlines and hard shadows | Cut-out with black outline on a colour circle | Two colour panels wipe across | Upbeat, bouncy, 100-120 BPM |
| **Big Type / Kinetic** | `styles.html?style=type` | Black, giant condensed words sliding in rows behind the speaker, one row in accent yellow | Cut-out, high contrast | Rows slide in opposite directions | Hard-hitting drums, sparse |
| **Editorial** | `styles.html?style=editorial` | Off-white page, hairlines, serif headings, lots of space | Not cut out: the video sits in a rounded frame that resizes | Slow, small moves; no wipes | Calm, piano or soft electronic |
| **Depth 3D** | `depth3d.html?p=<project>` | A calm studio from `palettes.js` around the clip (default graphite: warm charcoal, one soft light pool, grain, vignette). His video becomes a phone-like slab, splits into a cloud of Shorts in depth (own framing, index chip, lime progress bar), then grows back to full frame | **His real room is kept** (never dimmed or replaced). The cut-out mask is used only for layering: a solid word behind his head on his wall, a glass ribbon orbiting behind and then in front of him, a small glass prop beside his head | One smooth spline camera: pull back and arc, drift through the cards, slow push-in | Modern, cinematic pulse, 90-110 BPM |
| **Reel 3D** | `reel3d.html?p=<project>` | The same studio and slab as Depth 3D, but one timeline for a whole reel: metal 3D words (lime, chrome, gold, red) with a shimmer, glass chips, cards and shapes that can revolve around the speaker, a masking scan, a glass ribbon, sound bars, a fan of clip cards, a picture with wings that flies off, a typed comment box, captions, and a small voxel helper (the skill's own pet) | Real room kept. The video moves between full frame, a 4:3 card and a circle; a cut-out copy lets 3D things pass behind (z below 0.9) or in front (above 0.9) | Camera mostly at home (full frame), short pull-backs and orbits on big beats; springy arrivals, fast word runs, one slash | Energetic, modern beat, 100-125 BPM |

Depth 3D keeps the speaker's real background: `keepBackground:true` in scene.js (the default). The mask only decides what passes behind the speaker; it never replaces the room. Depth 3D needs `scripts/clips.sh` (the cards are other moments of the same source) and three.js from `scripts/node_modules` (setup installs it). Content lives in `<project>/scene.js`, not in the page. Times in it come from `words.json`; the 3D word should be the key word of its sentence, and its caption is left empty while it is on screen.

## Which one to pick
- **A whole reel (15-60 s) with many beats**, the user wants a lot happening (words, glass, a helper, a comment call to action): **Reel 3D**. Fields: `references/reel3d.md`; start from `examples/reel3d-scene.js`.
- **A short clip (about 10 s)** with one idea and three shots (slab, card cloud, back to the room): **Depth 3D**. Start from `examples/depth3d-scene.js`.
- **Calm, clear explainers**, or no 3D wanted: Glass, Vector, Big Type or Editorial. Editorial is the only one that needs no cut-out (use it off macOS).
- Do not mix looks inside one video.

## Covers (optional, after the main edit)
- `beforeafter.html`: the raw clip small, pointing to the edit, on the palette background.
- `rawedit.html`: "EDITED BY" title on top, small RAW clip lower left, a drawn arrow, large EDITED card. Both play the two frame folders in sync. Commands in SKILL.md, Build step 7.

## Fonts shipped
Anton, Montserrat (Black, SemiBold), Instrument Serif Italic. Check each font's licence before redistributing this skill; add fonts a style needs to `engine/fonts/`.
