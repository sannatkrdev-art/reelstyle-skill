# reelstyle

A Claude Code skill that edits a face-to-camera clip into a designed, animated vertical video.

![The same clip in four styles: Glass, Flat vector, Big type, Editorial](assets/demo.gif)

*One 10-second clip, edited four ways. Every graphic follows what is being said.*

- **Styles:** Glass, Flat vector, Big type, Editorial, Depth 3D, Reel 3D.
- **Flow:** setup -> brief -> creative plan (approved by you) -> build -> self-review.
- **Runs on your machine.** Your video is never uploaded.

## New: Reel 3D
One timeline for a whole reel. Your video becomes a slab in a 3D studio, and a cut-out copy of you lets things pass behind or in front of you: metal 3D words, glass cards and shapes that circle you, a masking scan, a glass ribbon, sound bars, a fan of clip cards, a typed comment box, captions, and a small voxel helper character (made for this skill). Everything is listed with times in one `scene.js` file; every field is in `references/reel3d.md`.

```bash
cp examples/reel3d-scene.js <project>/scene.js        # then set real times and captions from words.json
FRAMES=20,150,300 node scripts/render.js "engine/reel3d.html?p=<project>" <project>/test 30 15   # a few test frames
FMT=jpg node scripts/render.js "engine/reel3d.html?p=<project>" <project>/frames 30 15
SFXDIR=<your sounds folder> .venv/bin/python scripts/audio.py <project> 15 <your music.mp3>
.venv/bin/python scripts/finish.py <project> <project>/frames out.mp4
```
The project needs the frames and cut-outs from `prepare.sh` and `mask.py` first. `engine/rawedit.html` makes an optional "raw to edited" cover.

Sound effects: events can be `[time, name]` or `[time, name, volume]`. With `SFXDIR`, a file named `<name>.wav` or `.mp3` in your folder is used; otherwise a simple built-in sound, or it is skipped with a warning.

## Install
1. Copy this folder to `~/.claude/skills/reelstyle`.
2. In Claude Code say: "Use reelstyle to edit <your clip>".

## Needs
ffmpeg, Node 18+, Python 3.10-3.12, Google Chrome. `scripts/setup.sh` checks these and installs the Python and Node packages.

## Known limits (version 0.1)
- The person cut-out uses Apple Vision, so it is **macOS only**. On other systems use the Editorial layout, or bring your own mask frames.
- The two scene pages are worked examples; the agent adapts them per video. A reusable scene library is the next step.
- No music, sound files or pictures are included. Simple sounds are generated; bring your own licensed music, sounds and pictures.
- Depth 3D and Reel 3D need three.js (installed by `setup.sh`) and the macOS cut-out. Reel 3D has been used on one real 30-second reel so far.
- Tested by its author on one Mac only.

## Licence

MIT, see [LICENSE](LICENSE). The bundled fonts keep their own open licences in `engine/fonts/licences/`.
