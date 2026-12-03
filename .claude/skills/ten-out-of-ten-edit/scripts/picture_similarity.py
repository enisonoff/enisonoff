#!/usr/bin/env python3
"""Rough check of how alike two or more videos LOOK across their whole runtime.

Samples 1 frame per second (via ffmpeg), shrinks each to a 32x32 grayscale thumbnail, and for every pair of videos
reports the share of aligned seconds whose thumbnails are near-identical. It is a home-made guide, not Instagram's
real matcher: under ~60 % is safer, over ~85 % is likely to be flagged as a near-duplicate.

usage: python3 scripts/picture_similarity.py a.mp4 b.mp4 [c.mp4 ...]
Needs only ffmpeg on PATH and the Python standard library.
"""
import itertools
import subprocess
import sys

SIZE = 32
THRESH = 12.0  # mean absolute pixel difference (0-255) below which two frames count as "the same picture"


def frames(path):
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", path, "-vf", f"fps=1,scale={SIZE}:{SIZE},format=gray",
         "-f", "rawvideo", "-"],
        capture_output=True, check=True).stdout
    n = SIZE * SIZE
    return [raw[i:i + n] for i in range(0, len(raw) - n + 1, n)]


def same(a, b):
    return sum(abs(x - y) for x, y in zip(a, b)) / len(a) < THRESH


def overlap(fa, fb):
    # allow the two videos to be offset by up to 2 s (a trimmed or re-timed opener)
    best = 0.0
    for shift in range(-2, 3):
        pairs = [(fa[i], fb[i + shift]) for i in range(len(fa)) if 0 <= i + shift < len(fb)]
        if pairs:
            best = max(best, sum(same(a, b) for a, b in pairs) / max(len(fa), len(fb)))
    return best


def main(paths):
    if len(paths) < 2:
        sys.exit(__doc__)
    data = {p: frames(p) for p in paths}
    for a, b in itertools.combinations(paths, 2):
        pct = overlap(data[a], data[b]) * 100
        verdict = "LIKELY FLAGGED" if pct >= 85 else "risky" if pct >= 60 else "ok"
        print(f"{pct:5.1f}%  {verdict:14s}  {a}  vs  {b}")


if __name__ == "__main__":
    main(sys.argv[1:])
