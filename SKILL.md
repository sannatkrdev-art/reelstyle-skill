---
name: reelstyle
description: Edit a talking-head clip into a designed, animated vertical video (Reels / Shorts) in a chosen design style - glass, flat vector, big type or editorial. Cuts retakes, masks the speaker, plans a graphic for every sentence, renders in the browser, adds sound, and reviews its own output. Use when the user asks to edit, style, or animate a face-to-camera video, or names one of the styles.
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
4. **Music:** do they have a licensed track? This skill ships no music.
5. **Anything they must not see?** (words, colours, effects)

If they say "you choose", choose and say why in one line.

### 3. Creative plan (show it, get a yes, then build)
1. `scripts/prepare.sh <video> <start> <length> <project>` then `python scripts/transcribe.py <project> <lang> "<hint>"`.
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
1. Mask: `python scripts/mask.py <project>` (macOS). Elsewhere, use the editorial layout (no cut-out) or user-supplied mask frames.
2. Scene: copy `engine/glass.html` or `engine/styles.html` plus `engine/fonts/` into the project as the scene page. Edit only the CONTENT (card markup, captions, beat times). Keep the camera, mask and easing code. Every time in the scene comes from `words.json`.
3. Test 6-8 single frames first: `FRAMES=20,66,138,205,262 node scripts/render.js "<scene>?style=<s>" <project>/test 30 <seconds>`. Look at them. Fix before the full render.
4. Full render: `node scripts/render.js "<scene>?style=<s>" <project>/frames 30 <seconds>`.
5. Sound: `python scripts/audio.py <project> <seconds> [music] [music start]`.
6. Finish: `python scripts/finish.py <project> <project>/frames <out.mp4>`.

### 5. Review (before the user sees anything)
Go through `references/review-checklist.md` on the finished file. `finish.py` gives the numbers; you look at `review.jpg` and close-up stills yourself. Fix what fails and run it again.

Then report, in this order: where the file is; what you checked and how; what is in it, beat by beat; what is still weak. Never say "done" for something you did not look at. Say plainly what you did not check (for example, you cannot listen).

## Hard rules
- Use only the user's own footage, original graphics, bundled fonts, and music the user supplies. Never pull in someone else's video, logos or characters.
- Do not claim a result (views, quality) you did not measure.
- If a step fails, say so with the error. Do not hide it behind a workaround the user did not agree to.

## Files
- `references/styles.md` - the styles: what each looks like, how the speaker is treated, what music suits it.
- `references/plan-template.md` - the per-sentence plan.
- `references/review-checklist.md` - the finishing checks.
- `engine/` - the two scene pages (four styles) and the fonts.
- `scripts/` - setup, prepare, transcribe, mask, render, audio, finish.
