# Planning shots (plan.json)

Example to copy: `examples/chai_tapri_30s/plan.json` (the 30 s proof demo). Every number below traces to
`STYLE_BIBLE.md`.

## Rhythm (bible §1, §3.1)
- **Camera is busy**: hold ~1.2 s → whip ~0.45 s → hold. On the canvas use `"autocam": true` and lay props out across
  the board (x 230–2000, y 900–3500) in the order they are spoken; ~10 camera events per 30 s.
- A visible change every **~2 s** (median 1.7–2.4 s), never more than **6 s** [D for shorts]. A change = a cut, a
  whip, a word/number landing, a prop drop, a card pop, a HUD tick, a stamp.
- Alternate the two looks: 2–4 canvas beats → one dark/colour **board** with the punch line → back to the canvas.
- Every board that lands a punch: `"impact": true` (bass hit + the bed goes dark) and often `"flash": true`.
- End on a board with the lesson; the channel line only if the user gave one.

## plan.json schema
```json
{
 "aspect": "9:16",            // or "16:9"; for "both" make two projects from one plan (x16/y16 overrides)
 "bpm": 112,                   // music bed tempo
 "hud": {"label": "HAATH MEIN", "prefix": "₹", "from": 0.6, "to": 25.4, "keys": [[0.6, 10], [4.2, 6]]},  // ABSOLUTE s
 "scenes": [ { "surface": "canvas", "dur": 9.0, "in": "cut", "cam": [[0, 540, 960, 1.0]], "items": [], "subs": [], "sfx": [] } ]
}
```
- Scene times: `dur` (seconds) or, with a voice, `fromw` / `tow` (word indexes into `work/words.tsv`).
- Item times: `at` = seconds **from the scene start**, or `atw` = word index (absolute, voice-synced). `out` = when it leaves.
- `statement` / `headline` can take `"wordsw": [i0, i1)` so each word lands exactly on its spoken word.
- World units: 1080×1920 design pixels; the camera key `[t, x, y, zoom, ease?]` is the world point at frame centre.
  Canvas scenes share one board, so far-apart coordinates + camera keys = glides and whips.

## Scene templates
| Template | Surface | Moves | Items |
|---|---|---|---|
| **Infinite dot-grid glide** | `canvas` + `"autocam": true` | the camera whips (0.45 s, ease `cam`) to each new prop group as it lands; spread props ≥ 800 px apart so every 1–2 s there is a whip of half a frame or more [M]. Manual `cam` keys still work (a whip = > 1,400 px/s between two keys) | headline (screen tl), cards, props |
| **Pastel blob mascot comparison** | `pastel` (`blobs`, `seed`) | push 1 → 1.06 | 2–4 `mascot` with `enter: drop`, staggered 0.6 s, labels = cost names |
| **Dark indigo statement** | `board` + `color: indigo` (or `surface: indigo`) | cut in, `impact`, slow push | `kicker` above, `statement` (`*word*` = yellow), `subs` mono line at the bottom |
| **Colour board big number** | `board` + `color: red/yellow/green/blue/orange/black` | cut / zoom / wipe-like whip | `kicker`, `number` (count-up, `unit`), `stamp` |
| **Top-right money HUD** | any (screen space) | ticks on each key, red down / green up | `hud` block at plan level |
| **Floating white UI card** | canvas / pastel | pop + float | `card` with `title`, `icon` (sparkle, check, cross, up, down, bolt, clock, home, rupee, book), `sub`, `tag` stamp |
| **Rupee maths card** | canvas or `slate` (`dark: true`) | rows every 0.45–0.55 s | `math` rows `{k, v}` (`v < 0` = red minus; `show: "× #"` for non-rupee rows), `resultLabel`, `resultValue` |
| **Flow / barrier** | canvas | glide along the flow | `barrier` (angle keys `[{t, a}]`, `sign`), `arrow` (3-point bezier, `dash`), `person` rows |
| **Comparison** | canvas / pastel | pop left then right | `compare` (left/right title + rows with ✗ / ✓) |
| **Quote card** | `peach` | words fade in, then `~struck~` word gets a line | `quote` with `who` chip |
| **Outro CTA** | `board` indigo/black | cut | `statement` + `kicker` with the user's channel line (only if given) |

Item list (engine `scripts/pd_engine.js`): `card, headline, statement, kicker, number, stamp, pill, text, mascot, person,
cup, coins, note, math, compare, bars, progress, arrow, barrier, block, phone, quote, image`.
Common keys: `x, y, at, out, enter (pop|rise|drop|slide|fade), dur, scale, rot, seed, space ("screen" + anchor tl/tr/bl/br/c, dx, dy)`.

## 9:16 vs 16:9 layout
- 9:16 (1080×1920): HUD top-right (x 652–1032, y 70–240). Screen headline `anchor: tl, dy: 300` (below the HUD row).
  Keep world props inside x 120–960; the bottom 260 px hold the mono sub line on boards.
- 16:9 (1920×1080): the same plan renders at camera zoom ×0.75 (shows more world). Canvas scenes with a left
  headline shift the world column right by 300 px (`wideShift`). For a tuned 16:9, give items `x16/y16` and camera
  keys `x16/y16`. Big statements wrap at 940 px in both.

## External props: drawn in code vs image prompts
- **Code** (always): cards, boards, pills, HUD, numbers, charts, coins, notes, barriers, signs, blob mascots, simple
  people, cutting-chai glass, isometric blocks, phones.
- **Image** (ask the user): anything with real detail: a petrol pump, a coaching building, a car, a shop front, a
  specific character, food, a machine, a document photo. In the plan write
  `{"type": "image", "src": "assets/img/pump.png", "prompt": "a small Indian highway petrol pump with a canopy", "angle": "iso", "label": "PUMP", "w": 520, "enter": "drop"}`
  then run `preel.py prompts PROJECT` → `work/prop_prompts.md` (copy-paste prompts for ChatGPT / Gemini with the
  2.5D style, lighting, angle and plain white background). When the user sends the image:
  `preel.py cutout PROJECT IMAGE pump` (rembg → trimmed transparent PNG in `comp/assets/img/`). The engine adds the
  contact shadow, bounce, idle bob and pill label. Never feed reference frames to the cut-out tool.

## SFX map (automatic, from `build_scene.py`)
| Event | Sound |
|---|---|
| card / image / cup pop | `pop` · pill `pop_hi` · phone / compare / math `swoosh` · note / quote `paper` |
| mascot / person drop | `fall` → `thud` + `boing` on landing (at 55 % of `dur`) |
| coins | `coin` per coin as it lands |
| statement word | `word` (accent word `word_hi`) · headline word `key`, pill word `pop_hi` · kicker `type` |
| number | `tick` roll during the count, `ding` at the end · stamp `stamp` |
| maths row | `tick_row`, result `cash` · compare rows `cross` / `check` · barrier key `clack` |
| HUD change | `hud_down` / `hud_up` + 6 ticks |
| camera whip (> 1400 px/s) | `whoosh` · slow glide `glide` |
| scene in: cut / whip / zoom / dissolve | `cut` / `whoosh` / `whoosh_up` / `swell`; `impact: true` adds the deep `impact` hit |
Extra cues: scene `"sfx": [{"at": 1.2, "name": "boing", "gain_db": -10}]` or `work/extra_sfx.json` (absolute times).

## Check before building
- List the scene start times: no gap between changes > 6 s; a board every 6–10 s in shorts.
- Every on-screen line matches the voice line it sits on (or the script line, before the voice exists).
- Only one accent word per statement; pills only on the 1–2 words that carry the money.
- No text under the HUD card; nothing in the bottom 260 px of boards except the sub line.
