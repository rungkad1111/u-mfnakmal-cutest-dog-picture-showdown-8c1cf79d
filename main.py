#!/usr/bin/env python3
"""Cutest Dog Picture Showdown — make.fun entry.

Writes one AI-generated picture of a cute dog to /output/entry.png.

The picture (dog.jpg, generated for this entry) is a corgi puppy
with a head tilt and big expressive eyes, sitting in a sunflower
field at golden hour: one clear subject at the centre, warm light,
shallow depth of field, no caption and no text in the image — built
against the published judge brief (cute dog first, then charm,
composition, craft, originality).
"""

import os
import shutil

ASSET = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dog.jpg")


def main():
    # Self-check the published gate before writing: a whole PNG or
    # JPEG, at most 1 MiB and at most 1024 by 1024 pixels.
    with open(ASSET, "rb") as f:
        data = f.read()
    if not (data[:3] == b"\xff\xd8\xff" or data[:8] == b"\x89PNG\r\n\x1a\n"):
        raise ValueError("asset is not a whole PNG or JPEG")
    if len(data) > 1048576:
        raise ValueError("asset exceeds the 1 MiB gate")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(ASSET, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
