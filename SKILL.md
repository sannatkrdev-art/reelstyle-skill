---
name: reelstyle
description: Edit a talking-head clip into a designed, animated vertical video (Reels / Shorts) in a chosen design style - glass, flat vector, big type, editorial, or a 3D studio look (depth3d for a short clip, reel3d for a whole reel with 3D words, glass, a helper character and captions). Cuts retakes, masks the speaker, plans a graphic for every sentence, renders in the browser, adds sound, and reviews its own output. Use when the user asks to edit, style, or animate a face-to-camera video, or names one of the styles.
---

# reelstyle

You are the editor. The user gives a raw talking clip; you return a finished 1080x1920 video where every graphic explains the sentence being spoken, in one consistent design style.

Speak to the user in short, plain language. They may not be an editor.

## The five stages (never skip one, never reorder)

### 1. Setup
Run `scripts/setup.sh`. It checks ffmpeg, Node, Python and Chrome, creates `.venv`, and installs the packages. If it reports something missing, tell the user the exact install line it printed and stop until it is fixed.

### 2. Brief (ask, do not guess)
Ask these, in one message, and wait:
1. **Which clip, and which part?** (file path; start and length if they know it)
2. **Which style?** Offer the styles in `references/styles.md`. If they ask for a look that is not there, say it is not included and offer the closest one.
3. **Where will it be posted, and what is the goal?** (advert, explainer, hook for a longer video)
4. **Music and sounds:** do they have a licensed track, or a folder of sound effects they may use? This skill ships no music or sound files.
5. **Anything they must not see?** (words, colours, effects)

If they say "you choose", choose and say why in one line.

### 3. Creative plan (show it, get a yes, then build)
1. `scripts/prepare.sh <video> <start> <length> <project>` then `.venv/bin/python scripts/transcribe.py <project> <lang> "<hint>"`. For Hinglish the hint must be a plain sentence in Roman letters (without one the words come back in Devanagari); never a list of words, which gets repeated back.
2. Find retakes and long pauses in the transcript. Keep the last clean take of each line; cut pauses over 0.3 s down to about 0.1 s. List every cut.
3. Fill in `references/plan-template.md`: one row per sentence. For each row decide the ONE thing on screen that shows what is being said.
4. Show the plan and the cut list. Do not render until the user approves.

Rules for the plan:
- **Logic first.** A graphic must show the thing being said (a setting -> its toggle; "every time" -> a counter). No decoration without a reason.
- **One style.** Colours, fonts, card shape and motion all come from the chosen style. Do not mix.
- **The speaker moves.** Use full size for hooks and conclusions; shrink the speaker to a corner frame while a card explains something.
- **Smooth.** One continuous eased camera. Moves take 0.5-0.8 s and overlap. No three-frame jolts, no hard cuts.
- **Restraint.** No sparkles, no colour echoes, no effect used more than it earns.

### 4. Build
1. Mask: `.venv/bin/python scripts/mask.py <project>` (macOS). Elsewhere, use the editorial layout (no cut-out) or user-supplied mask frames.
2. Scene: copy `engine/glass.html` or `engine/styles.html` plus `engine/fonts/` into the project as the scene page. Edit only the CONTENT (card markup, captions, beat times). Keep the camera, mask and easing code. Every time in the scene comes from `words.json`.
   Depth 3D and Reel 3D are different: do not copy the page; the content goes in `<project>/scene.js`.
   **Depth 3D** (a short clip, about 10 s, three shots): Run `scripts/clips.sh <video> <project>`, write `<project>/scene.js` (shot times, word, captions, events; start from `examples/depth3d-scene.js`), and render `engine/depth3d.html?p=<project>` from the skill folder. The speaker's real room is kept (`keepBackground:true`); the mask is only for layering 3D objects behind and in front of the speaker. The studio around the slab and cards is `palette:` in scene.js (graphite, emerald, cream, blue; see `engine/palettes.js`); graphite is the default.
   **Reel 3D** (a whole reel, 15-60 s, many beats): write `<project>/scene.js` from `examples/reel3d-scene.js`, with every field as in `references/reel3d.md`, and render `engine/reel3d.html?p=<project>` from the skill folder. It needs `bj/` and `pc2/` (prepare + mask); `clips.sh` only if you use `styles`. Put each element on the word it explains: a 3D word on the key word (empty caption while it is up), cards while a list is spoken, the pet only where it adds something and never over the face. Keep z below 0.9 for things behind the speaker, above 0.9 for things in front.
3. Test 6-8 single frames first: `FRAMES=20,66,138,205,262 node scripts/render.js "<scene>?style=<s>" <project>/test 30 <seconds>`. Look at them. Fix before the full render.
4. Full render (add `FMT=jpg` to save disk; finish.py reads either): `node scripts/render.js "<scene>?style=<s>" <project>/frames 30 <seconds>`.
5. Sound: `.venv/bin/python scripts/audio.py <project> <seconds> [music] [music start]`. See **Sound** below.
6. Finish: `.venv/bin/python scripts/finish.py <project> <project>/frames <out.mp4>`.
7. Optional before/after cover (raw clip small, pointing to the edit): `FMT=jpg node scripts/render.js "engine/beforeafter.html?before=<project>/bj&bext=jpg&after=<project>/frames&aext=jpg&palette=graphite" <project>/ba_frames 30 <seconds>`, then `CRF=20 .venv/bin/python scripts/finish.py <project> <project>/ba_frames <cover.mp4>`.
   Raw-to-edited cover (title on top, small RAW clip, an arrow, large EDITED card): `FMT=jpg node scripts/render.js "engine/rawedit.html?before=<project>/bj&bext=jpg&after=<project>/frames&aext=jpg&n=<frames>" <project>/re_frames 30 <seconds>`, then finish it the same way. Both folders must hold `f00000.jpg ...` with the same count. For other title words, copy the page inside `engine/` (it loads `fonts/` next to it) and change the `#ttl` text.

### Sound
`audio.py` makes `mix.wav`: the voice (high-pass, compressor, levelled), the music bed (if given) ducked under the voice, and one sound per event, each delayed to its time.
- Events come from the page (`EVENTS`, saved by `render.js` as `<project>/events.json`). Each is `[time, name]` or `[time, name, volume]` (0..1).
- Built-in sounds are generated, not files: `click`, `pop`, `select`, `correct`, `swipe`, `impact`.
- The user's own sounds: `SFXDIR=<folder> .venv/bin/python scripts/audio.py ...`. For each event, `<folder>/<name>.wav` (or `.mp3`) is used if it exists, else the built-in sound, else it is skipped with a warning. Read the warnings. Files are cut to 2.2 s with a soft tail.
- `SFX=1.5` makes all effects louder; `MUSICVOL=0.14` sets the music bed (default 0.19).
- Put sounds only on real events (a word landing, a card arriving, a key typed). Keep effects under the voice: 0.3-0.5 for most, up to 0.7 for one big hit.

### 5. Review (before the user sees anything)
Go through `references/review-checklist.md` on the finished file. `finish.py` gives the numbers; you look at `review.jpg` and close-up stills yourself. Fix what fails and run it again.

Then report, in this order: where the file is; what you checked and how; what is in it, beat by beat; what is still weak. Never say "done" for something you did not look at. Say plainly what you did not check (for example, you cannot listen).

## Safe area (Reels and Shorts)
Measured on a posted Reel: the app does not show the whole 1080x1920 frame.
- Tall phones crop about 50 px off the left and right.
- The top 240 px sits under the status bar and the back button.
- The bottom 420 px sits under the caption, user name and music line.
- The like, comment and share buttons cover x > 920 from y 1000 down.

So keep every word, card, label, face and picture-in-picture inside **x 90-930, y 250-1480**. Backgrounds and the speaker's own full-frame video may run to the edge; anything a viewer must read may not. `engine/rawedit.html` already sits inside this box. Check it on the review sheet before delivery: if a title, caption or small card touches the edge of that box, move it.

## Hard rules
- Use only: the user's own footage; the graphics this skill draws; the bundled fonts; and music, sounds and pictures the user supplies and says they may use.
- Never download or fetch a photo, logo, video, music or sound yourself. If a beat needs a picture of a person, a brand or a show, ask the user to supply one they have the right to use; until then use the stand-in card or a text label.
- The pet is this skill's own original character. Do not restyle it to look like an existing mascot or character, and do not add someone else's.
- Do not claim a result (views, quality) you did not measure.
- If a step fails, say so with the error. Do not hide it behind a workaround the user did not agree to.

## Files
- `references/styles.md` - the styles: what each looks like, how the speaker is treated, what music suits it.
- `references/plan-template.md` - the per-sentence plan.
- `references/review-checklist.md` - the finishing checks.
- `references/reel3d.md` - every scene.js field for reel3d, with units and examples.
- `examples/` - starting scene.js files: `depth3d-scene.js`, `reel3d-scene.js`.
- `engine/` - the scene pages (glass, styles: vector/type/editorial, depth3d, reel3d, and the covers beforeafter and rawedit), `palettes.js` and the fonts.
- `scripts/` - setup, prepare, transcribe, mask, clips, render, audio, finish.
