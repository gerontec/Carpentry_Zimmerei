#!/usr/bin/env python3
"""Render translated chapters (Markdown with figures) to PDF.

Usage: build_pdf.py CHAPTER.md [...] [--out DIR]   (default DIR: pdf/, not in the repo)
Figures are resolved relative to the Markdown file; A5 pages, figures scaled to the page width.
"""
import argparse
import os

import markdown
from weasyprint import HTML

CSS = """
@page { size: A5; margin: 14mm 12mm 16mm 12mm;
        @bottom-center { content: counter(page); font-size: 8pt; color: #555; } }
body { font-family: "DejaVu Serif", serif; font-size: 9.5pt; line-height: 1.35; }
h1 { font-size: 15pt; margin: 0 0 4mm; } h2 { font-size: 12pt; margin-top: 6mm; }
h3 { font-size: 10.5pt; }
img { max-width: 100%; max-height: 120mm; display: block; margin: 3mm auto 1mm; }
p:has(> img) { page-break-inside: avoid; }
blockquote { margin: 3mm 0; padding: 1mm 3mm; border-left: 2px solid #888; color: #333; }
table { border-collapse: collapse; font-size: 8pt; width: 100%; margin: 2mm 0; }
th, td { border: 0.4pt solid #888; padding: 1mm 1.5mm; vertical-align: top; }
th { background: #eee; }
tr { page-break-inside: avoid; }
em { color: #222; }
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--out", default="pdf")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    for path in a.files:
        text = open(path, encoding="utf-8").read()
        body = markdown.markdown(text, extensions=["tables", "sane_lists"])
        html = f"<html><head><meta charset=\"utf-8\"><style>{CSS}</style></head><body>{body}</body></html>"
        name = os.path.dirname(path).replace("/", "_") + "_" + os.path.splitext(os.path.basename(path))[0] + ".pdf"
        out = os.path.join(a.out, name)
        HTML(string=html, base_url=os.path.dirname(os.path.abspath(path))).write_pdf(out)
        print(out, os.path.getsize(out) // 1024, "KiB")


if __name__ == "__main__":
    main()
