# Remotion Single Scene Notes

Use this reference when implementing a one-scene proof of concept.

## Composition

- `durationInFrames`: 180-240 for a short test.
- `fps`: 30.
- `width`: 1080.
- `height`: 1920.
- `background`: `#ffffff`.

## Layering

1. White canvas.
2. Static illustration crop from the scene image.
3. Text crops revealed by row masks.
4. Transparent hand PNG.

## Coordinate Flow

- Keep all detected coordinates in source image space.
- Compute `imageX` and `imageY` after centering the source image.
- Convert to video coordinates only at render time:
  - `videoX = imageX + sourceX`
  - `videoY = imageY + sourceY`

## Acceptance Checks

- Text is hidden at frame 0.
- Illustration is visible at frame 0.
- Marker tip sits on or very near the reveal boundary.
- Hand does not show a white rectangle.
- Movement includes small natural variation, not a flat slide.
