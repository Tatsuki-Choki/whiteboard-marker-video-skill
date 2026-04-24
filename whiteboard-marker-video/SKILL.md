---
name: whiteboard-marker-video
description: Create vertical whiteboard marker videos with a pure white background, black handwritten marker text, transparent hand asset, text-only reveal masks, and pen-tip-synchronized writing motion. Use when making Vyond/VideoScribe-style whiteboard animations, Instagram Reels/Shorts, or reusable Remotion workflows from generated images.
---

# Whiteboard Marker Video

## Core Rules

- Use a pure white background.
- Use black marker handwriting as the main visual style.
- Generate or use one scene image per scene.
- Remove the hand asset background before compositing.
- Mask only text regions. Do not mask illustrations unless the user explicitly asks.
- Align the mask boundary with the marker tip, not the hand center.
- Prefer short vertical videos: 9:16, 1080x1920, 30fps.

## Workflow

1. Generate the scene image first.
   - White background.
   - Black marker handwritten Japanese text.
   - Minimal decoration.
   - Keep illustrations separate from text when possible.
2. Generate the hand asset separately.
   - Hand holding black marker.
   - White or transparent background.
   - Remove the background before use.
3. Copy confirmed assets into the project, for example:
   - `assets/whiteboard-test/scene.png`
   - `assets/whiteboard-test/hand-transparent.png`
4. Detect text bounding boxes from the scene image.
   - Use `scripts/detect_text_regions.py`.
   - Treat non-text dark regions, such as MacBook drawings, as static areas.
5. Implement the Remotion animation.
   - Reveal text rows using cropped masks based on detected text coordinates.
   - Show illustrations from frame 0.
   - Place the hand by marker-tip coordinates.
   - Add small tremor, wave, rotation, and row-lift to avoid flat horizontal motion.
6. Render and inspect representative frames.

## Text Region Detection

Run:

```bash
python3 /Users/tatsuki/.codex/skills/whiteboard-marker-video/scripts/detect_text_regions.py path/to/scene.png
```

Use the output boxes as `rows` for text masks. If the script detects an illustration as a dark segment, classify that segment as a `staticArea` instead of a text row.

For the successful MacBook test, the useful coordinates were:

```ts
rows: [
  { y: 332, height: 127, xStart: 73, xEnd: 875, penY: 82, waves: 8 },
  { y: 536, height: 123, xStart: 129, xEnd: 818, penY: 78, waves: 8 },
],
staticAreas: [{ y: 764, height: 455 }],
```

## Hand Asset

Create a transparent hand PNG before rendering. If ImageMagick is available:

```bash
magick hand.png -alpha set -fuzz 10% -transparent white -trim +repage hand-transparent.png
```

If the white edge remains, increase `-fuzz` slightly. Keep the original image and save the transparent version separately.

## Remotion Pattern

Use a fixed marker tip point inside the displayed hand image:

```ts
const handDisplay = {
  width: 327,
  height: 360,
  tipX: 17,
  tipY: 154,
};
```

Compute the text reveal boundary and marker tip from the same value:

```ts
const revealBoundary = row.xStart + (row.xEnd - row.xStart + 18) * rowProgress;
const penX = imageX + revealBoundary + handTremorX;
const penY = imageY + row.y + row.penY + strokeWave - rowLift * 16 + handTremorY;
const handX = penX - handDisplay.tipX;
const handY = penY - handDisplay.tipY;
```

Use the same boundary for the mask width:

```ts
width: row.xStart + (row.xEnd - row.xStart + 18) * rowProgress
```

## Motion Feel

- Use `smoothstep()` for writing progress.
- Add small `sin()` tremors to x/y.
- Add per-row wave motion to `penY`.
- Rotate the hand a few degrees while writing.
- Fade the hand in at the beginning and out near the end.
- Do not move the hand in a perfectly straight horizontal line.
