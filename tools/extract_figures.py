#!/usr/bin/env python3
"""Cut the figures out of the page scans of an Internet Archive book.

Uses the ABBYY OCR (lines with coordinates) to find figure captions ("Figure 12. ...").
The figure is the region between the caption and the nearest full-width body text line
above it (or below it, when the caption stands above the drawing). The crop is trimmed
to its ink.

Photographs (many mid-grey pixels) are kept as greyscale JPEG, drawings become 1-bit PNG.
A vertical caption means the figure is printed sideways: the page left of the caption is
taken and turned upright. Captions the OCR garbled can be given by hand with --extra.

If the first argument is a PDF instead of an ABBYY file, the text layer of the PDF
(pdftotext -bbox-layout) is used; page images may then have any resolution, crop boxes are
scaled from page coordinates to pixels. --caption fig matches captions like
"FIG. 9.— Iron Post" and "FIGS. 7 and 8.— ..." (older British books).

Usage: extract_figures.py <abbyy.gz|book.pdf> <page_dir> <out_dir> [--caption figure|fig]
                          [--extra PAGE:NUMBER:CAPTION ...]
Writes <out_dir>/fig-NNN.{png,jpg} and <out_dir>/figures.tsv (file, number, page, caption).
"""
import argparse
import gzip
import os
import re
import subprocess

from PIL import Image, ImageOps

CAPTION = re.compile(r"^\s*Figure\s+(\d+)\s*(?:\([^)]*\))?\s*[.,]?\s*[-—]*\s*(.*)$")
CAPTION_FIG = re.compile(r"^\s*FIGS?\.\s*(\d+)\b[^\u2014]*?[.,]?\s*[-\u2014\u2013]+\s*(.*)$")
GARBLED = re.compile(r"^\s*F\w{4,6}\s")      # a line that starts like "Fiqitre fO."


def lines_of(page_xml):
    out = []
    for m in re.finditer(r"<line baseline=\"\d+\" l=\"(\d+)\" t=\"(\d+)\" r=\"(\d+)\" b=\"(\d+)\">(.*?)</line>",
                         page_xml, re.S):
        l, t, r, b = map(int, m.groups()[:4])
        text = "".join(re.findall(r">([^<]*)</charParams>", m.group(5)))
        out.append((l, t, r, b, text))
    return out


def pages_from_pdf(path):
    """Pages as (width, height, lines) in PDF points from the text layer of the PDF."""
    xml = subprocess.run(["pdftotext", "-bbox-layout", path, "-"], capture_output=True, text=True,
                         check=True).stdout
    pages = []
    for m in re.finditer(r'<page width="([\d.]+)" height="([\d.]+)">(.*?)</page>', xml, re.S):
        lines = []
        for ln in re.finditer(r'<line xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">'
                              r'(.*?)</line>', m.group(3), re.S):
            l, t, r, b = (float(v) for v in ln.groups()[:4])
            words = re.findall(r">([^<]*)</word>", ln.group(5))
            lines.append((l, t, r, b, " ".join(words)))
        pages.append((float(m.group(1)), float(m.group(2)), lines))
    return pages


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("abbyy")
    ap.add_argument("page_dir")
    ap.add_argument("out_dir")
    ap.add_argument("--extra", action="append", default=[], help="PAGE:NUMBER:CAPTION for a garbled caption")
    ap.add_argument("--min-body-width", type=float, default=0.55, help="share of page width of a body text line")
    ap.add_argument("--caption", choices=["figure", "fig"], default="figure", help="caption style")
    a = ap.parse_args()
    caption_re = CAPTION_FIG if a.caption == "fig" else CAPTION
    os.makedirs(a.out_dir, exist_ok=True)
    extra = {}
    for e in a.extra:
        pg, num, cap = e.split(":", 2)
        extra.setdefault(int(pg), []).append((int(num), cap))
    if a.abbyy.endswith(".pdf"):
        pages = pages_from_pdf(a.abbyy)
    else:
        xml = gzip.open(a.abbyy, "rt", encoding="utf-8").read()
        pages = [(int(w), int(h), lines_of(body)) for w, h, body in
                 re.findall(r"<page width=\"(\d+)\" height=\"(\d+)\"[^>]*>(.*?)</page>", xml, re.S)]
    scans = sorted(f for f in os.listdir(a.page_dir) if f.endswith((".tif", ".png")))
    seen = {}
    rows = []
    for pno, (w, h, plines) in enumerate(pages, 1):
        if pno > len(scans):             # trailing OCR pages without an image (unused leaves)
            break
        lines = sorted(plines, key=lambda x: x[1])
        is_body = [(r - l) > a.min_body_width * w for l, t, r, b, _ in lines]
        found = [(i, int(m.group(1)), m.group(2).strip())
                 for i, m in ((i, caption_re.match(ln[4])) for i, ln in enumerate(lines)) if m]
        for num, cap in extra.get(pno, []):
            i = next((k for k, ln in enumerate(lines) if GARBLED.match(ln[4])), None)
            if i is not None:
                found.append((i, num, cap))
        for i, num, cap in found:
            l, t, r, b, _ = lines[i]
            sideways = (b - t) > 3 * (r - l)
            if sideways:
                box = (0, int(0.06 * h), max(l - 20, 1), int(0.86 * h))
            else:
                # search upward for body text; if the gap is tiny, the drawing is below the caption
                up = next((lines[j][3] for j in range(i - 1, -1, -1) if is_body[j]), 0)
                down = next((lines[j][1] for j in range(i + 1, len(lines)) if is_body[j]), h)
                if t - up > 0.04 * h:
                    box = (0, up + 5, w, b + 5)
                elif down - b > 0.04 * h:
                    box = (0, t - 5, w, down - 5)
                else:
                    continue
            im = Image.open(os.path.join(a.page_dir, scans[pno - 1])).convert("L")
            sx, sy = im.width / w, im.height / h
            im = im.crop(tuple(int(v * s) for v, s in zip(box, (sx, sy, sx, sy))))
            bbox = ImageOps.invert(im).point(lambda v: 255 if v > 60 else 0).getbbox()
            if not bbox:
                continue
            im = im.crop((max(bbox[0] - 15, 0), max(bbox[1] - 15, 0), bbox[2] + 15, bbox[3] + 15))
            if sideways:
                im = im.rotate(-90, expand=True)     # caption reads top to bottom: turn clockwise
            name = f"fig-{num:03d}" + ("" if num not in seen else f"-{seen[num] + 1}")
            seen[num] = seen.get(num, 0) + 1
            hist = im.histogram()
            if sum(hist[60:200]) > 0.15 * sum(hist):          # photograph
                im.thumbnail((1600, 1600))
                name += ".jpg"
                im.save(os.path.join(a.out_dir, name), quality=80, optimize=True)
            else:
                name += ".png"
                im.point(lambda v: 255 if v > 150 else 0).convert("1").save(os.path.join(a.out_dir, name),
                                                                           optimize=True)
            rows.append((name, num, pno, cap))
    with open(os.path.join(a.out_dir, "figures.tsv"), "w", encoding="utf-8") as fh:
        fh.write("file\tfigure\tpage\tcaption\n")
        for r in sorted(rows, key=lambda r: (r[1], r[0])):
            fh.write("\t".join(map(str, r)) + "\n")
    print(len(rows), "figures")


if __name__ == "__main__":
    main()
