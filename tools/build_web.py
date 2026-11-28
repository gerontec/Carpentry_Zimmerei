#!/usr/bin/env python3
"""Build the reading site (books.heissa.de) from the repository.

For every chapter listed in web/books.json:
  - the German translation (<work>/<file>.md) is rendered to an HTML fragment,
  - the pages of the English original are cut from the page scans in sources/ and saved as
    greyscale JPEGs (the "English" view of a chapter),
  - figures (<work>/abb) and chapter PDFs (pdf/) are copied.
The PHP front end (web/index.php) and the manifest are copied alongside.

Usage: tools/build_web.py OUT_DIR        (e.g. /var/www/books)
Existing scan JPEGs are kept, so a rebuild only renders what is new.
"""
import json
import os
import re
import shutil
import sys

import markdown
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCAN_WIDTH = 1100


def render_md(path, work):
    text = open(path, encoding="utf-8").read()
    html = markdown.markdown(text, extensions=["tables", "sane_lists"])
    # figures and links are relative to the chapter file in the repo
    html = re.sub(r'src="abb/', f'src="data/{work}/abb/', html)
    html = re.sub(r'href="(\.\./)?QUELLEN\.md"', 'href="?p=sources"', html)
    html = re.sub(r'href="\.\./([a-z0-9-]+)/?"', r'href="?w=\1"', html)
    html = re.sub(r'href="(?:\.\./([a-z0-9-]+)/)?([0-9a-z_]+)\.md"',
                  lambda m: f'href="?w={m.group(1) or work}&amp;c={m.group(2)}"', html)
    html = html.replace("<table>", '<div class="table-responsive"><table class="table table-sm">')
    html = html.replace("</table>", "</table></div>")
    html = html.replace("<img ", '<img loading="lazy" class="img-fluid d-block mx-auto my-3" ')
    html = html.replace("<blockquote>", '<blockquote class="border-start border-4 ps-3 text-body-secondary">')
    return html


def scan_pages(ranges):
    pages = []
    for a, b in zip(ranges[0::2], ranges[1::2]):
        pages.extend(range(a, b + 1))
    return pages


def main():
    out = sys.argv[1]
    manifest = json.load(open(os.path.join(ROOT, "web", "books.json"), encoding="utf-8"))
    data = os.path.join(out, "data")
    os.makedirs(data, exist_ok=True)
    for w in manifest["works"]:
        wid = w["id"]
        wdir = os.path.join(data, wid)
        os.makedirs(os.path.join(wdir, "scan"), exist_ok=True)
        if os.path.isdir(os.path.join(ROOT, wid, "abb")):
            shutil.copytree(os.path.join(ROOT, wid, "abb"), os.path.join(wdir, "abb"), dirs_exist_ok=True)
        full = os.path.join(ROOT, "pdf", f"{wid}_gesamt.pdf")
        if os.path.exists(full):
            shutil.copy2(full, os.path.join(wdir, "gesamt.pdf"))
        for c in w["chapters"]:
            md = os.path.join(ROOT, wid, c["file"] + ".md")
            with open(os.path.join(wdir, c["file"] + ".html"), "w", encoding="utf-8") as fh:
                fh.write(render_md(md, wid))
            pdf = os.path.join(ROOT, "pdf", f"{wid}_{c['file']}.pdf")
            if os.path.exists(pdf):
                shutil.copy2(pdf, os.path.join(wdir, c["file"] + ".pdf"))
            pages = scan_pages(c.get("scan", []))
            c["pages"] = pages
            for n in pages:
                dst = os.path.join(wdir, "scan", f"{n:04d}.jpg")
                if os.path.exists(dst):
                    continue
                src = os.path.join(ROOT, "sources", w["scan"]["dir"], w["scan"]["pattern"] % n)
                im = Image.open(src).convert("L")
                im.thumbnail((SCAN_WIDTH, SCAN_WIDTH * 2))
                im.save(dst, quality=70, optimize=True, progressive=True)
            print(f"{wid}/{c['file']}: {len(pages)} pages")
    with open(os.path.join(out, "books.json"), "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=1)
    for name in ("index.php", "robots.txt"):
        shutil.copy2(os.path.join(ROOT, "web", name), os.path.join(out, name))
    with open(os.path.join(ROOT, "QUELLEN.md"), encoding="utf-8") as fh:
        src = markdown.markdown(fh.read(), extensions=["tables"])
    src = src.replace("<table>", '<div class="table-responsive"><table class="table table-sm">')
    src = src.replace("</table>", "</table></div>")
    with open(os.path.join(data, "quellen.html"), "w", encoding="utf-8") as fh:
        fh.write(src)


if __name__ == "__main__":
    main()
