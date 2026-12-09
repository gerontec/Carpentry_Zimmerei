#!/usr/bin/env python3
"""Split two-page spreads p-NNN.png into single pages h-NNN.png (left = 2n-1, right = 2n)."""
import glob, os, re, sys
from PIL import Image
d = sys.argv[1]
for f in sorted(glob.glob(os.path.join(d, "p-*.png"))):
    n = int(re.search(r"p-(\d+)", f).group(1))
    im = Image.open(f)
    w, h = im.size
    im.crop((0, 0, int(w * 0.56), h)).save(os.path.join(d, f"h-{2*n-1:03d}.png"))
    im.crop((int(w * 0.44), 0, w, h)).save(os.path.join(d, f"h-{2*n:03d}.png"))
    os.remove(f)
