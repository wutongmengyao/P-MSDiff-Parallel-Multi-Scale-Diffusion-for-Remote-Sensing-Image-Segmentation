#!/usr/bin/env python3
"""Convert binary mask images to indexed PNGs with a black/white palette."""

import argparse
from pathlib import Path

import numpy as np
from PIL import Image


def convert(source: Path, destination: Path) -> int:
    destination.mkdir(parents=True, exist_ok=True)
    palette = [0, 0, 0, 255, 255, 255] + [0] * (256 * 3 - 6)
    files = sorted(source.glob("*.png"))
    for filename in files:
        values = np.asarray(Image.open(filename).convert("L"))
        # Accept masks encoded as either {0, 1} or {0, 255}.
        indexed = (values > 0).astype(np.uint8)
        output = Image.fromarray(indexed, mode="P")
        output.putpalette(palette)
        output.save(destination / filename.name)
    return len(files)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="directory containing PNG masks")
    parser.add_argument("--destination", type=Path,
                        help="output directory (defaults to in-place conversion)")
    args = parser.parse_args()
    destination = args.destination or args.source
    count = convert(args.source, destination)
    print(f"Converted {count} mask(s) into {destination.resolve()}")


if __name__ == "__main__":
    main()
