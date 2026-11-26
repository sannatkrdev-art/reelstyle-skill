# reelstyle

A Claude Code skill that edits a face-to-camera clip into a designed, animated vertical video.

![The same clip in four styles: Glass, Flat vector, Big type, Editorial](assets/demo.gif)

*One 10-second clip, edited four ways. Every graphic follows what is being said.*

- **Styles:** Glass, Flat vector, Big type, Editorial.
- **Flow:** setup -> brief -> creative plan (approved by you) -> build -> self-review.
- **Runs on your machine.** Your video is never uploaded.

## Install
1. Copy this folder to `~/.claude/skills/reelstyle`.
2. In Claude Code say: "Use reelstyle to edit <your clip>".

## Needs
ffmpeg, Node 18+, Python 3.10-3.12, Google Chrome. `scripts/setup.sh` checks these and installs the Python and Node packages.

## Known limits (version 0.1)
- The person cut-out uses Apple Vision, so it is **macOS only**. On other systems use the Editorial layout, or bring your own mask frames.
- The two scene pages are worked examples; the agent adapts them per video. A reusable scene library is the next step.
- No music or sound files are included. Simple sounds are generated; bring your own licensed music.
- Tested by its author on one Mac only.
