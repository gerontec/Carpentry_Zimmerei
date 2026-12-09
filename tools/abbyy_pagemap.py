#!/usr/bin/env python3
"""Map book page numbers (e.g. 12-3) to half-page indices h-NNN from ABBYY line coordinates."""
import gzip, re, sys
import xml.etree.ElementTree as ET
pat = re.compile(r"^\s*([0-9]{1,2}|[A-G])\s*[-_.]\s*([0-9]{1,2})\s*$")
n = 0
for ev, el in ET.iterparse(gzip.open(sys.argv[1]), events=("end",)):
    if el.tag.endswith("}page"):
        n += 1
        w = int(el.get("width"))
        for line in el.iter():
            if line.tag.endswith("}line"):
                t = "".join(c.text or "" for c in line.iter() if c.tag.endswith("}charParams"))
                m = pat.match(t)
                if m:
                    x = (int(line.get("l")) + int(line.get("r"))) / 2
                    half = 2 * n - 1 if x < w / 2 else 2 * n
                    print(f"{m.group(1)}-{m.group(2)}\t{half}")
        el.clear()
