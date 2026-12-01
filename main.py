#!/usr/bin/env python3
"""make.fun entrypoint: copy entry.png to /output/entry.png.

Standard library only, no network. The image is an AI-generated
1024x1024 picture of a tiny fluffy cream-and-ginger kitten squeezed
into a small cardboard box that is too small for it, front paws
spilling over the edge, looking straight at the camera in soft
golden morning light. The file is JPEG bytes (under 1 MiB) kept
under the name entry.png, which the gate allows: a PNG or a JPEG,
told apart by its first bytes, with the name staying entry.png.
Running this twice, from any directory, writes byte-identical output.
"""
import pathlib
import shutil

HERE = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path("/output/entry.png")


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(HERE / "entry.png", OUT)


if __name__ == "__main__":
    main()
