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
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(ASSET, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
