"""Combine image files into an animated GIF using Pillow.

Usage:
    python 06-files-and-data/create_animated_gif.py frame1.png frame2.png
"""


import sys
from PIL import Image


def main():
    if len(sys.argv) < 3:
        raise SystemExit(
            "Usage: python create_animated_gif.py image1 image2 [image3 ...]"
        )

    frames = []
    for filename in sys.argv[1:]:
        try:
            frames.append(Image.open(filename).convert("RGBA"))
        except (OSError, ValueError) as error:
            raise SystemExit(f"Cannot open image {filename!r}: {error}")

    first, *remaining = frames
    first.save(
        "animation.gif",
        save_all=True,
        append_images=remaining,
        duration=200,
        loop=0,
    )
    print("Created animation.gif")


if __name__ == "__main__":
    main()
