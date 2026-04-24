#!/usr/bin/env python3
import json
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    print("Pillow is required. Install with: python3 -m pip install Pillow", file=sys.stderr)
    sys.exit(1)


def detect_regions(path: Path, threshold: int = 80, min_dark_per_row: int = 10, min_height: int = 8):
    image = Image.open(path).convert("RGB")
    width, height = image.size
    dark_points = []

    pixels = image.load()
    for y in range(height):
        for x in range(width):
            r, g, b = pixels[x, y]
            if r < threshold and g < threshold and b < threshold:
                dark_points.append((x, y))

    histogram = [0] * height
    for _, y in dark_points:
        histogram[y] += 1

    segments = []
    in_segment = False
    start = 0

    for y, count in enumerate(histogram):
        if count > min_dark_per_row and not in_segment:
            start = y
            in_segment = True
        if in_segment and (count <= min_dark_per_row or y == height - 1):
            end = y - 1
            if end - start >= min_height:
                segment_points = [(x, py) for x, py in dark_points if start <= py <= end]
                xs = [p[0] for p in segment_points]
                ys = [p[1] for p in segment_points]
                segments.append(
                    {
                        "xStart": min(xs),
                        "xEnd": max(xs),
                        "y": min(ys),
                        "height": max(ys) - min(ys) + 1,
                        "darkPixels": len(segment_points),
                    }
                )
            in_segment = False

    return {
        "image": str(path),
        "width": width,
        "height": height,
        "regions": segments,
    }


def main():
    if len(sys.argv) != 2:
        print("Usage: detect_text_regions.py path/to/scene.png", file=sys.stderr)
        sys.exit(2)

    result = detect_regions(Path(sys.argv[1]))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
