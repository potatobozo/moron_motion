# Coretanfery-style system — HyperFrames + Three.js (style steal, proof)

Reusable style extracted from Instagram reel `DhkRPqvK2gQ` by @coretanfery
(reference thumbnail: `~/workspace/instagram-style-qz7l/thumbnail.jpg`).
Saved as reusable skill 2027-01-01: `~/workspace/custom-skills/moron_motion/SKILL.md`
(assets/ holds copies of template/build/spec). v5 continuous rendered:
`out/coretanfery-style-proof-v5-20270101-050657.mp4` (21s, silent).
Watermark in our renders is the placeholder `@studiokamu` — style steal,
not impersonation. Proof build: `template.html` + `build.py` in this folder.

**Unverified** (not claimed): exact original font, exact original duration
(~30s estimated), original software (likely Blender/After Effects — unknown),
exact original easing curves. Numbers below are our measured/chosen values
that reproduce the look, not the creator's project settings.

## Format
- 1080×1920, 30fps, 9:16. One continuous 3D diorama scene, no scene changes.
- Silent proof (no VO). Captions carry the whole message, muted-first.

## Characters (chibi clay/vinyl)
- Proportions: ~2.6 units tall, head ≈ 40–45% of height (sphere r 0.62,
  scaled y 0.96 / z 0.94), tiny bell-shaped torso (lathe profile), mitten
  sphere hands (**no fingers**), big rounded shoes planted on y=0.
- Face: big oval eyes (white oval + black pupil + white specular dot),
  tiny nose bump, small smile (torus arc) that swaps to an "O" torus when
  shocked, pink blush discs (transparent, flattened), simple brow bars.
  Face parts sit proud of the skull surface (z ≈ 0.54–0.60), flat-drawn feel.
- Materials: `MeshStandardMaterial`, roughness 0.6–0.9, **no black outlines**,
  colour blocking only, soft shading/AO from lighting. Matte clay, not glossy.
- **Rig — STANDING RULE (user correction 2026-12-31, applies to EVERY
  character build): elbows + knees always, limbs physically connected.**
  Single stubby capsule/cylinder limbs = failed rig, do not deliver.
  - Arms (two-segment): shoulder pivot INSIDE torso surface (x ±0.40) ->
    upper arm (shoulder->elbow 0.30) -> elbow pivot -> forearm
    (elbow->hand 0.28) -> mitten hand. Hierarchy: shoulder group >
    upper mesh + elbow group > forearm mesh + hand.
  - Legs (two-segment): hip pivot embedded in torso/sarong -> thigh
    (hip->knee 0.24) -> knee pivot -> shin (knee->ankle 0.20) ->
    shoe/sandal on shin end, sole y=0. Hierarchy: hip group > thigh +
    knee group > shin + foot.
  - Neck: one smooth tapered column from torso top into the skull;
    head pivots at neck base (y 1.52), skull overlaps column top, so
    yaw/pitch/bob never opens a gap. No collar blob.
  - **Rigging is INTERNAL pivots only (user correction 2026-12-31:
    'what you need to add is rigging not elbow or knee bump').** NO
    visible joint balls/bumps/ridges: limb segments are smooth tapered
    lathe tubes, radius matched at the joint (arm 0.128 shoulder ->
    0.108 elbow -> 0.092 wrist; leg 0.12 hip -> 0.105 knee -> 0.088
    ankle), same material across the joint, segment ends overlapping
    inside the neighbour segment. One smooth silhouette; the bend
    reads from segment ANGLE only.
  - Poses must USE the joints visibly: idle elbows bent (forearm in/up),
    gesturing arm bent ~70–90°, umbrella arm = real rigged arm via
    two-bone IK (hand centre locked on shaft, elbow pole down-out — no
    planted-arm hacks), shock arms up WITH elbow bend (goalpost),
    anticipation + landing knee crouch (hip flex forward, knee flex
    backward, knees-out splay, body drop compensates bend geometry so
    soles stay planted), tucked knees in jump air, idle weight-shift
    knee bend. Elbow flexes forearm forward/up, knee flexes shin backward.
  - QC gate: rig proof sheet with bent-elbow gesture, umbrella-grip elbow,
    shock arms-up, landing crouch, shoulder + neck closeups at extremes
    (arms up, head turned, jump apex) proving no gap/detach, before render.
  - Rest of rig (deterministic function of t): root → body (jump, sway,
    crouch drop) → torso (breathing scale), head group at neck
    (yaw/pitch/roll), eye groups (blink = scaleY, shock = scale up).
- Cast used in proof:
  - Left: deep-brown skin `#6b3f26`, full bubble afro = solid base cap
    (ellipsoid shell, face protrudes clear, ends ear level sides/back) +
    100 chunky bubble curls (r 0.16–0.225) Fibonacci-distributed on the
    cap + hairline row above brows + rim row; zero scalp gaps, matte
    `#241610`. Random sparse bubbles without a cap read patchy — don't.
    burnt-orange coat `#d97b36`, teal sleeves `#2e7d74`. **Belly details
  removed entirely (user 2026-12-31, unnecessary): plain orange torso,
  no stripe, no pockets.**
  - Right (elderly): tan skin `#b07a4e`, grey side hair + bun + moustache
    `#d8d5cc`, blue knit beanie `#4a6fa5` (dome + ribbed brim above brows +
    pom), plain brown shirt torso (vest/pockets/buttons removed entirely,
  user 2026-12-31), plaid sarong
    (dark navy `#33415e` cylinder + thin stripe rings/verticals), sandals,
    mustard umbrella `#e3b23c` (lathe canopy, ribs, hook handle) held by
    the real rigged left arm (two-bone IK, hand centre on the shaft,
    elbow bent down-out) so the hand visibly wraps the shaft.

## Environment (minimal diorama)
- Flat apartment blocks behind (z ≈ −3.5): centre tan `#b99a6e`, sides
  orange/salmon; grid windows (planes), ~1/3 warm lit `#e8cf9a`, rest dark
  navy `#26304f`. Buildings fill the top half; no sky detail.
- Bus shelter: teal roof slab `#2e7d74` on thin dark posts, bench,
  translucent glass back, mustard `HALTE` sign (canvas texture, black caps),
  partial blue `BUS` sign behind glass.
- Sidewalk (warm grey) + wet asphalt `#4a4a55` foreground, pale lane mark,
  fake wet reflections = translucent colour planes under characters/lamp.
- Green tree-blob (clustered spheres) left, street lamp right with warm
  glowing bulb `#ffd98a` + point light.
- Rain everywhere: ~340 instanced thin streaks, slight diagonal slant,
  recycled purely by t (no accumulated state), opacity ~0.34 so faces stay clear.

## Palette
Navy night `#1b2340`, facade tan `#b99a6e`–`#c9a877`, mustard `#e3b23c`,
teal `#2e7d74`, orange `#d97b36`, beanie blue `#4a6fa5`, asphalt `#4a4a55`,
warm glow `#ffd98a`, caption yellow `#ffc400`.

## Lighting
- Warm key directional upper-left (`#ffe3b0`, ~1.95) with soft shadows
  (PCFSoft, radius 4), cool blue hemisphere ambient (`#8fa8e8`/`#2a2f45`, 0.62),
  faint blue fill from right, warm point light at the lamp.
- ACES tone mapping, exposure 1.0, sRGB output, antialias on.
- Grey "before" state: `scene.overrideMaterial` = single grey standard
  material (statues) + idle amplitude 0. Colour/alive = override off.

## Captions
- Bold rounded sans (proof: Poppins 600; original font unverified),
  white, soft dark shadow, upper third (top ≈ 262px), sentence case,
  **one keyword yellow `#ffc400`** karaoke-style.
- Numbered beats: line 1 = `N/6 Technique Name` (84px, nowrap),
  line 2 = smaller Indonesian explainer (57px).
- Phrase swaps pop in: scale 0.86→1 ease-out-back over 0.32s, fade in/out 0.12s.
- Small white watermark right side (`@studiokamu` placeholder).
- CTA = mustard pill, dark bold text, pop with overshoot near the end.

## Beat structure (proof timing, 22s compressed from ~30s reference)
| Time | Beat |
|---|---|
| 0.0–2.0 | Hook: grey frozen statues — "Animasi ini / tadinya kaku begini." |
| 2.0–3.3 | Colour + alive — "Jangan ketik 'bikin lebih hidup'" |
| 3.3–4.6 | Setup — "Sebut 6 hal ini" |
| 4.6–6.6 | 1/6 Idle Motion |
| 6.6–8.6 | 2/6 Camera Orbit |
| 8.6–10.8 | 3/6 Reaction Beat |
| 10.8–12.6 | 4/6 Camera Shake |
| 12.6–14.4 | 5/6 Lightning Flicker |
| 14.4–17.0 | 6/6 Shot Variation (wide 14.4 / medium 15.3 / close 16.1) |
| 17.0–19.6 | Split SEBELUM (grey) vs SESUDAH (colour) |
| 19.6–22.0 | CTA pill pop + slow push-in, loops to hook |

## The 6 motion techniques (timing / easing numbers used)
1. **Idle Motion** — breathing: torso scale ±2% sine @ ~2.1 rad/s, head bob
   ±0.018; blink every 2.9s (0.13s, scaleY→0.08, offset per character);
   body sway ±0.022 rad, head roll ±2.2°, arm sway ±0.07 rad. Amplitude 0
   in the frozen hook so the contrast is visible.
2. **Camera Orbit** — arc −15°→+15° (≈30° total) around the pair over 2s,
   smoothstep, slight height rise mid-arc; parallax from shelter/buildings.
3. **Reaction Beat** — anticipation first: head yaw 0→40° toward partner
   over 0.47s, hold ~0.2s, anticipation knee crouch, **then** shock at
   t=9.62: jump parabola 0.34 high over 0.62s with tucked knees, both arms
   swing up-out WITH elbow bend (shoulder rz ±2.42 rad, elbow flex,
   ease-out-back 0.34s), eyes scale ×1.3, brows up, mouth swaps to O.
   Partner startles 0.09s later at half amplitude (umbrella arm stays on
   grip via IK, free arm raises bent). Landing knee crouch 10.16–11.0s
   (body drop + knees-out splay, soles planted), settles by ~11.0s.
4. **Camera Shake** — trigger at 11.0s, decaying jitter: position
   ±0.14/±0.11 at 47/53 rad/s × exp(−2.6·Δt), roll ±1.6°; characters and
   umbrella/sign wobble in sync, feet stay planted (no skating).
5. **Lightning Flicker** — two full-frame flashes (13.05s, 13.42s):
   hemisphere/key intensity spike + white overlay ≤0.34 opacity (captions
   stay readable above it), characters look up during the flicker.
6. **Shot Variation** — hard cuts only: wide (cam z 11.4) → medium (6.7) →
   close (6.2, raised look-at). No zooms; the cut is the technique.
- Split screen: render scene twice with scissor + `camera.setViewOffset`
  (left half grey override = SEBELUM, right half colour = SESUDAH,
  white divider, label pills pop in). View-offset crop, never squash.

## Camera (default)
FOV 40, position (0, 2.3, 8.7), lookAt (0, 2.02, 0). Characters at x ±0.92
fill the middle band; caption zone above the shelter roof; asphalt foreground
≈ bottom quarter. Everything is a pure function of t (seekable, HyperFrames
`hf-seek` → `renderAt(t)`), no accumulated state.

## Build steps (HyperFrames + Three.js)
1. Template: single `template.html`, root div `data-duration`, canvas +
   HTML caption overlay, importmap → vendored three.js + addons
   (`RoundedBoxGeometry`), fonts from the kit.
2. `build.py` uses `~/workspace/claude-animation-skills/kit/anim.py`:
   `anim.prepare(template, {}, 22.0, .work, three=True)` fills
   `__SPEC__`/`__DURATION__`, links fonts/GSAP/three; `anim.render` runs
   HyperFrames 0.8.34 at 30fps; `anim.sheet` makes the contact sheet.
3. Render with `TMPDIR=$HOME/workspace/.tmp-render`.
   Snapshots first: `python3 build.py --snap 1,5.5,9.85,...` for QC stills.
4. Output filename carries a timestamp every iteration (no cached replays).
5. QC before delivery: contact sheet + dense motion strip vs reference
   thumbnail (hook scale, frame fill, proportions, palette, caption place,
   beat order; breathing/blink/head-turn-before-shock/arms-up/shake decay/
   flash ×2/shot cuts; no skating/snapping/floating, feet grounded,
   umbrella contact, rain off faces), ffprobe 1080×1920/30fps/duration.

## Surface detail = texture, not geometry (2027-01-01)
Vest opening, coat stripe, pockets, plaid are surface pattern: paint them in a canvas texture on the torso/sarong UVs. Geometry only for silhouette/volume. Building surface detail as 3D boxes/panels caused the white/green belly-box defect; details currently removed, restore only as texture.
Restored 2027-01-01 as canvas textures (1024, torso lathe UV, u=0.5 front via mesh rotY=PI, v mapped through profile points): coat teal centre + gold collar + pockets, vest cream + brown opening + buttons + pockets, sarong plaid painted (stripe geometry deleted). Stills in out/texture-stills-20270101-033630/, verdict pending, NO video render yet. Grey hook uses scene.overrideMaterial so texture cannot leak into statue state.

## v5 continuous motion (proof strip 2027-01-01, NOT yet rendered/approved)
- 21s exactly. ONE camera journey: azimuth monotonic -28°→+28° left→right
  (Fritsch-Carlson monotone cubic over CAMKEYS in template.html; distance/
  height/lookY same spline). No snap/cut/reset at technique boundaries.
- Beats: 0-1.8 grey statue (camera already drifting), 1.8-3 colour wakes,
  3-5 idle, 5-7 orbit, 7-9.5 reaction (shock 8.55), 9.5-11 shake jitter
  on top of moving path, 11-12.8 lightning (11.45/11.85), 12.8-16 shot
  variation as continuous dolly wide→medium→close, 16-18.8 SEBELUM/SESUDAH
  grey wipe over same camera, 18.8-21 CTA settle right/closer.
- Idle/gesture/blink/umbrella/rain ramp in with alive, one global clock,
  phases never restart; heads drift with travelling camera (az*0.35-0.40).
- v4 reproducible from template-v4-backup-20270101-043524.html +
  build-v4-backup-20270101-043524.py. build.py now DUR=21, v5 output name.
- Proof: out/v5-proof-strip-20270101-043909/ (43 frames @0.5s, 3 strips,
  camera-audit txt/json). Full render only on user go.
