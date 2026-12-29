"""Prepare the supplied KOReader screenshots for the Kindle guide."""
import argparse
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw

CAPTURES = {
    "152705": ("clock-1527.png", "invert"),
    "153219": ("clock-1532.png", "invert"),
    "154611": ("clock-1546.png", "invert"),
    "161710": ("clock-1617.png", "invert"),
    "163202": ("clock-controls.png", "dialog"),
    "163215": ("clock-menu.png", "keep"),
    "163240": ("more-tools.png", "keep"),
    "163245": ("keep-alive.png", "keep"),
}


def prepare(source, destination):
    destination.mkdir(parents=True, exist_ok=True)
    for stamp, (name, treatment) in CAPTURES.items():
        with Image.open(source / f"FileManager_2015-03-01_{stamp}.png") as image:
            original = image.convert("L")
        if treatment == "keep":
            result = original
        else:
            result = ImageChops.invert(original)
            if treatment == "dialog":
                # Preserve the normally rendered KOReader dialog over the clock.
                if original.size != (758, 1024):
                    raise ValueError("Unexpected dimensions for the controls capture")
                mask = Image.new("L", original.size, 0)
                ImageDraw.Draw(mask).rounded_rectangle((40, 383, 717, 639), radius=9, fill=255)
                result.paste(original, mask=mask)
        result.save(destination / name, optimize=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    prepare(args.source, args.destination)
