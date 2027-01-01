# Moron motion — rainy halte chibi 3D diorama (HyperFrames + Three.js)

Reusable style saved at user direction 2027-01-01 ("Save this style as
reusable skill") after the continuous-motion v5 render. Style extracted
from Instagram reel `DhkRPqvK2gQ` by @coretanfery (reference thumbnail:
`~/workspace/instagram-style-qz7l/thumbnail.jpg`). Style steal, not
impersonation: renders carry a placeholder handle (`@studiokamu` in the
proof) — never the reference creator's handle.

## When to use

- A short vertical explainer/demo where the hook is "this animation was
  stiff like a statue" and the payoff is naming the motion techniques
  that make characters feel alive.
- Rainy-night bus-stop ("HALTE") 3D diorama, two chibi clay/vinyl
  characters, one continuous scene, no scene changes.
- Structure: grey frozen statue hook → colour/alive wake → 6 numbered
  motion techniques (idle, camera orbit, reaction beat, camera shake,
  lightning flicker, shot variation) → SEBELUM/SESUDAH split → CTA pill.
- Format: 1080×1920, 30fps, 9:16, 21s continuous version. Silent by
  default, captions carry the message, muted-first. No VO and no
  ElevenLabs unless the user explicitly says so for that build.

## Reference + proof files

- Proof render (current standard): `~/workspace/coretanfery-style/out/coretanfery-style-proof-v5-20270101-050657.mp4`
  (21.000s, 1080×1920, 30fps, silent, continuous camera, no resets).
- Working project: `~/workspace/coretanfery-style/` — `template.html`
  (single-file Three.js scene + HTML caption overlay), `build.py`,
  `STYLE-SPEC.md` (full measured spec; read it before building).
- Self-contained copies in this skill: `assets/template.html`,
  `assets/build.py`, `assets/STYLE-SPEC.md` (byte-identical to the
  project files at save time; if they drift, the project folder wins).
- Dependencies: HyperFrames 0.8.34 via `~/workspace/claude-animation-skills/kit/anim.py`
  (`anim.prepare(..., three=True)` links vendored Three.js + addons,
  fonts, GSAP; template importmap points at `./vendor/three/`).
  Renders need `TMPDIR=$HOME/workspace/.tmp-render` (`/tmp` is 512 MB).
  Full render takes ~30–35 min (software WebGL): snapshot-QC first,
  render once. `python3 build.py --snap 1,3,5.5,...` for stills only.

## LOCKED rules (learned from user corrections — do not relearn them)

1. **Rigging always, internal pivots only.** Every character has elbow +
   knee rigging: two-segment arms/legs, never single stubby
   capsule/cylinder limbs. Limbs physically connected: shoulder pivot
   inside torso, neck column into skull, hip embedded in garment,
   segments overlap at pivots — no gaps at any pose angle (arms up,
   jump, landing, folded). Rigging is NOT visible bumps: no
   elbow/knee/shoulder joint balls, no puffy segmented sleeves. Smooth
   tapered lathe-tube segments, radius matched at joints; bend reads
   from segment angle only. (User 2026-12-31: "what you need to add is
   rigging not elbow or knee bump.")
2. **Surface detail = texture, not geometry.** Vest openings, coat
   stripes, pockets, plaid, prints are surface pattern: paint them in a
   canvas texture on the torso/sarong UVs (1024², sRGB, anisotropy 8;
   torso lathe rotated π so u=0.5 is front-centre, seam at back; paint
   Y mapped through profile (y,v) pairs because lathe v is point-index,
   not arc length). Geometry only for silhouette/volume. Before adding
   a mesh ask "silhouette or surface?" — surface built as boxes/panels
   is the defect (the white/green belly-box failure, user root cause
   2027-01-01). Grey statue state uses `scene.overrideMaterial`, so
   texture can never leak into the frozen hook.
3. **Hair full = cap volume + bubbles.** A solid base cap (ellipsoid
   shell, face protrudes clear, ends at ear level sides/back) guarantees
   coverage; ~100 chunky bubbles (r 0.16–0.225) Fibonacci-distributed
   evenly on the cap + hairline row above brows + rim row. Random sparse
   bubbles without a cap leave scalp gaps — that was the defect.
4. **Continuous motion, no reset.** Handle the full duration's motion
   from the beginning: one monotonic camera arc (v5: azimuth −28°→+28°
   left→right over 21s, Fritsch–Carlson monotone cubic over CAMKEYS for
   azimuth/distance/height/lookY), direction never reverses, never
   stops, no snap/cut/reset at technique boundaries. Shake is jitter on
   top of the still-moving camera. Shot variation is a continuous dolly
   wide→medium→close, not hard cuts. Split is a grey wipe in/out over
   the same moving camera, not a framing restart. Breathing/sway/blink/
   umbrella/rain run on one global clock, phases never restart; idle
   ramps in with the colour wake, no on/off switch. Everything is a
   pure function of t (seekable, no accumulated state).
5. **Don't overcomplicate.** Simple correct solution first (user
   2027-01-01). Detail that cannot be delivered properly is removed,
   not shipped broken — but restoring it the simple correct way
   (texture, cap) beats both the broken geometry and the removal.
6. **Stage approvals.** Stills / proof strip before full render; hook,
   stills, and render are separate approvals. Never render the full
   video on a stills approval.
7. **Delivery.** Individual files, never zip. Unique filename every
   iteration (reused names show the user a cached old version).
   Nothing published unless the user directs it.

## Beat timeline (21s continuous, v5)

| Time | Beat | Camera |
|---|---|---|
| 0–1.8 | Grey frozen statues — "Animasi ini tadinya kaku begini." | Already drifting in, wide left, azimuth −28° |
| 1.8–3 | Colour wakes, idle ramps in — "Sebut 6 hal ini" | Push continues |
| 3–5 | 1/6 Idle Motion (breathing, blink, sway) | Closing in |
| 5–7 | 2/6 Camera Orbit (arc most visible, parallax) | Fastest azimuth travel |
| 7–9.5 | 3/6 Reaction Beat (head-turn anticipation → shock 8.55, land, recover into idle) | Arc continues |
| 9.5–11 | 4/6 Camera Shake (decaying jitter on moving path) | Direction preserved underneath |
| 11–12.8 | 5/6 Lightning Flicker (flashes 11.45/11.85, look up, settle) | Arc continues |
| 12.8–16 | 6/6 Shot Variation (continuous dolly wide 9.4 → close 7.0) | No cuts |
| 16–18.8 | SEBELUM/SESUDAH grey wipe over same camera, wipe out | Still travelling |
| 18.8–21 | CTA pill, settle right-side closer framing (+28°) | Ends, never returns to start |

Camera audit (v5): azimuth delta per 0.5s always +0.77°…+2.14° —
never reverses, never stops; max distance delta 0.61/0.5s, height
0.13, lookY 0.04 — no jumps. Heads drift with the travelling camera
(az×0.35–0.40) so faces stay readable at arc extremes.

## Characters (chibi clay/vinyl)

- ~2.6 units tall, head ≈40–45% of height (sphere r 0.62), tiny bell
  torso (lathe profile), mitten sphere hands (no fingers), big rounded
  shoes planted y=0. Face: big oval eyes (white + black pupil + specular
  dot), tiny nose, smile torus swapping to "O" when shocked, pink blush
  discs, brow bars, flat-drawn feel proud of the skull.
- Materials: `MeshStandardMaterial` roughness 0.6–0.9, no black
  outlines, colour blocking, matte clay. Warm key + cool hemisphere +
  lamp point light, ACES, sRGB, antialias on.
- Cast in proof: left deep-brown skin `#6b3f26`, full bubble afro
  `#241610`, burnt-orange coat `#d97b36` with teal centre/sleeves
  `#2e7d74` (canvas texture); right elderly tan `#b07a4e`, grey side
  hair/bun/moustache, blue beanie `#4a6fa5`, cream vest texture over
  brown, plaid sarong texture, sandals, mustard umbrella `#e3b23c` held
  by the real rigged arm via two-bone IK (hand centre on shaft, elbow
  pole down-out — no planted-arm hacks).
- Poses use the joints visibly: idle elbows bent, gesture ~70–90°,
  shock arms up WITH elbow bend (goalpost), anticipation + landing knee
  crouch (soles planted), tucked knees in jump, partner startles 0.09s
  later at half amplitude.

## Environment, palette, captions

- Flat apartment blocks (tan `#b99a6e`–`#c9a877`, orange/salmon sides,
  grid windows ~1/3 warm lit), teal halte roof `#2e7d74`, bench, glass
  back, mustard `HALTE` sign (canvas texture), wet asphalt `#4a4a55`
  with fake translucent reflections, tree-blob, warm street lamp
  `#ffd98a`, ~340 instanced diagonal rain streaks recycled by t,
  opacity ~0.34 so faces stay clear. Navy night `#1b2340`.
- Captions: bold rounded sans (proof Poppins 600; original font
  unverified), white with soft dark shadow, upper third, sentence case,
  one keyword yellow `#ffc400` karaoke-style; numbered beats
  `N/6 Technique` (84px) + smaller Indonesian explainer (57px); pop-in
  scale 0.86→1 ease-out-back 0.32s. CTA = mustard pill, dark bold text.
  Small placeholder watermark right side. Captions inside Instagram
  safe area, readable over the lightning flash.

## QC gates (before any delivery)

- Proof strip first: frames every 0.5s across the full duration,
  time+beat labelled; read them yourself — framing must progress frame
  to frame, characters never badly cropped at arc extremes/close shot.
- Camera audit: azimuth/distance/height sampled (0.05s) proving
  monotonic azimuth, no jumps, shake segment underlying path still
  monotonic. Contact sheet alone does not prove camera work.
- Character closeups: belly (texture sits in surface, no box/seam/
  pixelation), hair (zero scalp gaps front/3-4/head-turn/shock/close),
  bent-elbow/knee poses + shoulder/neck closeups at extremes.
- Side-by-side vs reference thumbnail; max-effort audit (density,
  motion, camera, atmosphere, clarity, payoff) — fix losing lines
  internally or declare failed, never ship known-failing under
  "honest gaps".
- Final render QC from the MP4 itself: contact sheet + dense strip
  (2fps), ffprobe 1080×1920/30fps/exact duration, no snap/reset,
  umbrella grip, feet grounded, grey statue clean.

## Known gaps (v5, honest)

Brighter/less deep-navy than reference, checkerboard-flat windows,
grey opening has a large blank building slab (override material kills
window texture), hair bubbles smaller/more uniform than reference
chunky curls with slightly flatter top, vest opening wider/straighter,
collar arc flatter, camera speed varies ~2.8× slow-to-fast (orbit
emphasis), knee bend subtle in stills, silent. Exact original font,
duration (~30s estimated), and software unverified — numbers here are
our measured/chosen values, not the creator's settings.

## Adapting to a new topic

Keep: structure (statue hook → 6 techniques → split → CTA), continuous
monotonic camera, rig rules, texture-not-geometry, full-hair method,
caption system, QC gates. Swap: scene dressing, character cast/colours,
technique labels/explainers if the topic teaches different motion
points, CTA/handle (user's own, never impersonation). Copy
`assets/template.html` + `assets/build.py` into the new project folder,
adjust CAMKEYS only if framing demands it (azimuth stays monotonic),
retime captions to beats, proof strip → user verdict → full render.
