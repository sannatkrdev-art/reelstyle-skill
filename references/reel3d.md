# reel3d: scene.js reference

`engine/reel3d.html?p=<project>` plays a whole reel on one timeline. The speaker's real video is a slab in a 3D studio. A cut-out copy of the speaker sits a little nearer the camera, so 3D things can pass behind or in front of them. Everything on screen is listed with times in `<project>/scene.js` as `window.SCENE={...}`. Start from `examples/reel3d-scene.js`.

The project folder needs:
- `bj/f00000.jpg ...` - the frames (`scripts/prepare.sh`).
- `pc2/f00000.png ...` - the cut-outs (`scripts/mask.py`).
- `clips/c00/ ...` - only for `styles` (`scripts/clips.sh`).
- `scene.js` - the content.

## Units
- **Time:** seconds from the start of the clip. Every time comes from `words.json`.
- **x, y, w, h, px, size:** pixels in the 1080x1920 frame, as seen when the camera is home (full frame). x 540 is the centre, y 0 is the top.
- **z (depth):** `0.9` is the speaker's cut-out layer. Below 0.9 is behind the speaker (on the wall, hidden by their body). Above 0.9 is in front of them. 0 is the video itself. Up to about 1.6 works; nearer things look bigger when the camera moves.
- **World units** (camera, orbit, ribbon, pet `w`): the video slab is 1.8 wide and 3.2 tall, centred on 0,0. +x is right, +y is up.
- **Angles:** radians (0.5 is about 30 degrees).
- Keep text and cards inside the safe area (x 90-930, y 250-1480; see Safe area in SKILL.md).

## Top level
| Field | Meaning | Example |
|---|---|---|
| `frames` | Frame count (seconds x 30). Required. | `frames:450` |
| `seconds` | Length. Required. | `seconds:15` |
| `palette` | Studio seen when the camera pulls back: `graphite` (default), `emerald`, `cream`, `blue` (`engine/palettes.js`). | `palette:'graphite'` |
| `head` | Centre of the speaker's head [x, y] px. Keeps the head in view when the video is cropped to a card or circle, and is where the cut-out "pops" from during `mask`. Default [540, 900]. | `head:[540,860]` |

## cam - the camera
Keys `[time, distance, yaw, pitch, look-at x, look-at y]`, joined by one smooth spline. `distance` `'F'` = home (full frame, about 4.7 world units). Larger numbers pull back and show the studio (5.5-8.5 works). It never goes nearer than about 4.2. Yaw turns around the slab (+ swings the camera right), pitch looks down from above. Look-at is in world units. Missing values are 0. To hold a shot, repeat a key. Without `cam` the camera stays home.

`cam:[[0,5.6,.14,.03],[1.2,'F'],[5.4,'F'],[6.0,6.8,-.20,.06,0,.25],[7.0,'F']]`

## layout - where the video sits
Keys `[time, centre x, centre y, width, height, roundness]` in px, or `[time,'F']` for full frame. Eased between keys; repeat a key to hold. Roundness 0 = rounded card on a thick slab, 1 = circle (use width = height). The video is cropped to the new shape around `head`. A centre off-screen (for example x 1950) slides it in from the side. Default: full frame.

`layout:[[0,'F'],[3.5,'F'],[3.9,540,640,900,675,0],[5.3,540,640,900,675,0],[5.7,'F']]`

## words - solid metal 3D words (Anton)
| Field | Meaning | Default |
|---|---|---|
| `t` | The text. | required |
| `in`, `out` | Arrive, leave. | out: never |
| `x`, `y` | Centre, px. | 540, 390 |
| `z` | Depth. Below 0.9 also casts a soft shadow on the wall. | 0.35 (behind) |
| `h`, `w` | Max height and max width, px (the word fits both). | 240, 860 |
| `col` | `lime`, `chrome`, `gold`, `red`. | lime |
| `fast` | Snap in (0.16 s) instead of the springy 0.5 s arrival. For rapid word runs. | false |
| `punch` | Lime cube burst and a size kick on arrival. | false |
| `fall` | Time it drops off with gravity (set `out` about 0.6 s later). | none |
| `ry` | Turn, radians. | -0.18 |
| `depth` | Thickness, world units. | 0.32 |
A light shimmer sweeps across every word each 1.5 s.

`{t:'NOW',in:2.72,out:3.30,fast:true,h:250,punch:true}` / `{t:'BEFORE',in:4.0,fall:4.8,out:5.3,z:.5,y:1170,h:200,w:800,col:'red'}`

## chips and cards - glass plates
Both lists use the same fields (chips are for short hook labels, cards for the explaining graphics).
| Field | Meaning |
|---|---|
| `in`, `out` | Arrive, leave. Both required. Several items with the same `in` arrive 0.07 s apart. |
| `x`, `y`, `z` | Centre px and depth (ignored when `a0` is set). |
| `w`, `h` | Size, px. |
| `ry`, `rz` | Turn and tilt, radians. |
| one of `art`, `label`, `img` | `art`: built-in graphic `chart`, `wave` or `swatch`. `label`: a word in Anton with a lime underline. `img`: a picture path inside the project (user-supplied only). |
| `a0` | Start angle on `orbit`: the plate revolves around the speaker instead of standing still. |

`chips:[{in:.9,out:1.7,x:220,y:1180,z:.9,w:360,h:150,ry:.35,label:'HOOK'}]` / `{in:7.2,out:8.6,a0:2.2,w:300,h:220,art:'chart'}`

## gems - solid glass shapes
`in`, `out`, `size` (px), `shape` (`torus`, `ico`, `ball`, `pill`), `tint` [r,g,b] 0..1 (default [.88,1,.66], a light lime), and either `x`,`y`,`z` or `a0` (revolve on `orbit`). They spin slowly.

`{in:7.6,out:8.6,a0:3.2,size:170,shape:'ico',tint:[1,.93,.8]}`

## orbit - the ring that `a0` items revolve on
`{cx, cy, dy, rx, rz, w}` in world units. Centre (cx, cy); rx = side-to-side radius; rz = how far in front of / behind the speaker it swings (around z 0.9); dy = tilt (the front of the ring is dy lower, the back dy higher, so items pass high behind the head and low across the chest); w = speed in radians per second. An item's angle is `a0 + w x (time - in)`.

`orbit:{cx:-.10,cy:.18,dy:.66,rx:.74,rz:.62,w:2.5}`

## mask - the "masking" beat
`[in, out]`. The room blurs and darkens, the cut-out pops forward slightly from `head`, and a glowing lime outline with a scan band runs down the speaker.

`mask:[8.7,9.3]`

## ribbon - one glass belt around the speaker
`{t:[start,end], cx, cy, dy, rx, rz, hw, turns}` in world units, same ring idea as `orbit`. It starts behind the head, passes in front of the body (with a soft shadow on them), and goes back. `hw` = half the band width. `turns` default 1.

`ribbon:{t:[9.2,10.5],cx:-.10,cy:-.135,dy:.455,rx:.56,rz:.55,hw:.15}`

## eq and eqAt - sound bars
`eq:[in,out]` shows 13 lime bars bouncing. `eqAt:[first bar x, base y, spacing, max height]` in px, default [150,1330,44,300].

`eq:[10.9,11.6], eqAt:[110,1340,40,330]`

## styles - a fan of clip cards
`{in, out, n, frames, names}`. Up to 11 cards (`n`) fan out around the slab, which shrinks to half and lifts. Card k plays `clips/cKK/` (loop length `frames`, at most the frames in each clip folder; `clips.sh` makes 150). `names` = one label per card. Pull the camera back while they are out.

`styles:{in:11.7,out:12.3,n:11,frames:108,names:['Style 1','Style 2', ...]}`

## flyer - a picture with wings that flies away
| Field | Meaning | Default |
|---|---|---|
| `in`, `fly` | Arrives at `in`, takes off at `fly`, gone 0.8 s later. | required |
| `x`, `y`, `h`, `z` | Centre px, height px, depth. | z 1.3 |
| `img` | A picture inside the project. **Only a picture the user supplies and has the right to use.** Without it a grey stand-in card shows. | none |
| `label` | Text on the stand-in card. | '' |
| `cutout` | true for a transparent PNG (no white photo border). | false |
| `wing` | Wing hinge [x, y] as a share of the picture width / height. | [.30,.12] |
| `wingSize`, `wingUp` | Wing size; wing lift in radians. | 1.15, 0 |
| `halo` | Halo position [x, y] (share of height). | [0,.56] |
| `rays` | Light ray strength 0..1. | 0.8 |
| `dim` | 0..1: blur and darken the room while it is on screen. | 0 |
Feathers fall as it takes off.

`flyer:{label:'YOUR PIC',in:.1,fly:1.3,x:540,y:1000,h:900,z:1.3,rays:.8}`

## pet - the skill's own helper character
A small orange voxel creature (original to this skill). A list of keys; each key is where it is and what it does from time `t`.
| Field | Meaning |
|---|---|
| `t` | Time it arrives at this key. |
| `d` | Travel time before `t` (it hops there; with `walk:true` it walks). 0 = jumps cut. |
| `p` | [x px, y px, z] - a screen place at a depth. Or `w`: [x, y, z] in world units (for studio shots). |
| `px` | Height in px at that depth (or `s` = world size). `px:0` shrinks it away. |
| `act` | `idle`, `wave`, `cheer`, `power` (spin + ring), `type`, `kick`, `point`. |
| `ry` | Turn, radians (try -0.5..0.5 so it faces the speaker or the camera). |
A key without `p`/`w`/`px` keeps the last place and size. The first key must have `p` (or `w`) and `px` (or `s`); it drops in from above. Keep it off the face.

`pet:[{t:5.9,d:.4,p:[880,1150,1.25],px:178,act:'wave',ry:-.3},{t:6.4,act:'power'},{t:11.8,d:.22,px:0}]`

## comment - a typed comment box
`{in, text, keys, send}`. The box slides up at `in` (fixed at y about 1180-1290). `keys` = one time per letter typed; `send` = time the send button is hit. Leave the caption empty while it is up.

`comment:{in:13.2,text:'YES',keys:[13.4,13.52,13.64],send:14.1}`

## caps - captions
`[[start, text], ...]`. Each shows until the next start, in a dark pill at y about 1430. `*word*` = lime accent. `''` = no caption (use it while a 3D word or the comment box carries the line).

`caps:[[0,'This is the *hook*'],[1.8,''],[3.4,'Line *two*']]`

## slash
A time. A bright lime streak cuts across the frame with a short camera shake.

`slash:13.05`

## events - sounds
`[[time, name], ...]` or `[[time, name, volume 0..1], ...]`. `render.js` writes them to `<project>/events.json`; `scripts/audio.py` plays them. See SKILL.md, Sound.

`events:[[2.0,'pop'],[2.72,'impact',.5]]`

## Front and back
Everything 3D follows its z: below 0.9 the speaker's body covers it, above 0.9 it covers the speaker. Captions, the comment box and the slash are flat page layers, always on top.
