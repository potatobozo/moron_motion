# moron_motion

**Rainy halte chibi 3D diorama motion skill for HyperFrames + Three.js.**

A grey statue wakes up in colour, then proves six motion techniques —
idle, orbit, reaction, shake, lightning flicker, shot variation — in
one continuous 21-second camera journey. No cuts. No resets. The
camera never reverses direction.

<p align="center">
  <a href="https://github.com/potatobozo/moron_motion/releases/download/v1.0/moron_motion-preview.mp4">
    <img src="preview/preview.gif" width="270" alt="moron_motion continuous v5 preview — click for video">
  </a>
</p>

<p align="center">
  <a href="https://github.com/potatobozo/moron_motion/releases/download/v1.0/moron_motion-preview.mp4">▶ Watch preview video</a>
  ·
  <a href="https://github.com/potatobozo/moron_motion/releases/download/v1.0/moron-motion-v5-1080x1920.mp4">Download full 1080×1920 render</a>
</p>

## The idea

Most AI-prompted animation is stiff like a statue because "make it more
alive" names nothing. This skill names six concrete things and shows
each one happening, in sequence, without ever restarting the shot:

| Time | Beat | What moves |
|---|---|---|
| 0.0–1.8s | Grey statue hook | Frozen characters, camera already drifting in |
| 1.8–3.0s | Colour wakes | Idle phases ramp in with the colour |
| 3.0–5.0s | 1/6 Idle Motion | Breathing, blink, gentle sway |
| 5.0–7.0s | 2/6 Camera Orbit | Arc speeds up, parallax from halte + lamp |
| 7.0–9.5s | 3/6 Reaction Beat | Head-turn anticipation → startle jump → recover |
| 9.5–11.0s | 4/6 Camera Shake | Decaying jitter on top of the moving camera |
| 11.0–12.8s | 5/6 Lightning Flicker | Double white flash, characters look up |
| 12.8–16.0s | 6/6 Shot Variation | Continuous dolly wide → medium → close, no cuts |
| 16.0–18.8s | SEBELUM vs SESUDAH | Grey wipe over the same moving camera |
| 18.8–21.0s | CTA | Settles at final right-side framing |

## Continuous motion, no resets

The whole video is planned as one motion from the first frame:

- Camera azimuth travels monotonically **−28° → +28°** over 21s —
  verified by audit: every 0.5s step moves +0.77°…+2.14°, never
  reverses, never stops, never jumps.
- Shot variation is a dolly, not hard cuts. The before/after split is
  a wipe over the same travelling camera, not a framing restart.
- Breathing, sway, blink, umbrella and rain run on one global clock;
  phases never restart at technique boundaries.
- Shake and lightning are layered on top of the moving camera — the
  underlying direction is preserved underneath.

## Character rules (learned the hard way)

- **Rigging is internal pivots, not bumps.** Every character has
  elbow + knee rigging (two-segment arms/legs), smooth limb silhouette,
  bend reads from segment angle. No joint balls, no puffy sleeves.
- **Limbs stay connected.** Shoulder/neck/hip overlap the torso/head;
  segments overlap at pivots at every pose angle.
- **Surface detail is texture, not geometry.** Vest openings, coat
  stripes, pockets and plaid are painted into canvas textures on the
  torso UVs. Building them from 3D boxes is the defect. Geometry is
  only for silhouette and volume.
- **Hair is full.** A solid cap volume guarantees coverage; bubbles
  on top give the curly read. Random spheres alone leave scalp gaps.
- **Don't overcomplicate.** Prefer the simple correct solution.

## Preview frames

![Contact sheet](preview/contact-sheet.jpg)

## What's in here

| Path | Contents |
|---|---|
| `SKILL.md` | The skill: locked rules, beat timeline, camera audit, QC gates |
| `assets/template.html` | Three.js scene template (characters, halte, rain, captions) |
| `assets/build.py` | HyperFrames render build script |
| `assets/STYLE-SPEC.md` | Full style specification |
| `preview/` | Preview GIF, poster, contact sheet |

## Use it

Clone into your skills folder:

```bash
git clone https://github.com/potatobozo/moron_motion.git
```

Then ask your agent to use the `moron_motion` skill. To adapt it to a
new topic, keep the structure, camera journey and rig rules; swap the
scene, characters and captions. Proof strip first, full render second —
renders are slow, stills are cheap.

Format: 1080×1920, 30fps, 21s, silent by default. Captions are bold
rounded sans, upper third, one yellow keyword advancing karaoke-style.

## Credit

Style extracted from an Instagram reel by
[@coretanfery](https://www.instagram.com/coretanfery/) ("my animation
used to be stiff as a statue"). This is a style study, not
impersonation — renders carry a placeholder handle, never the
reference creator's.
