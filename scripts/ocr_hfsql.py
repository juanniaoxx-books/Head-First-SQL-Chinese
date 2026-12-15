#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""OCR Head First SQL (image-only PDF) -> work/ocr_raw/pNNNN.txt + page images.

用法: python scripts/ocr_hfsql.py --chapters 1-12 --workers 8
渲染 200dpi 给 tesseract，另存 110dpi 页面图供译者对照。
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import subprocess
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / "O'Reilly Head First SQL.pdf"
RAW = ROOT / "work" / "ocr_raw"
PAGES = ROOT / "work" / "pages"
SRC = ROOT / "work" / "src"

RANGES = {
    1: (35, 86), 2: (87, 151), 3: (152, 191), 4: (192, 228),
    5: (229, 265), 6: (266, 311), 7: (312, 373), 8: (374, 409),
    9: (410, 447), 10: (448, 485), 11: (486, 523), 12: (524, 555),
    13: (556, 572), 14: (573, 579), 15: (580, 586),
}


def do_page(pno: int) -> tuple[int, int]:
    raw = RAW / ("p%04d.txt" % pno)
    if raw.exists() and raw.stat().st_size > 20:
        return pno, len(raw.read_text(encoding="utf-8"))
    doc = pymupdf.open(PDF)
    page = doc[pno - 1]
    # 200dpi OCR 用临时图
    tmpdir = ROOT / "work" / "ocr_tmp"
    tmpdir.mkdir(parents=True, exist_ok=True)
    tmppng = tmpdir / ("hfsql_ocr_%04d.png" % pno)
    page.get_pixmap(dpi=200).save(str(tmppng))
    r = subprocess.run(["tesseract", str(tmppng), "stdout", "-l", "eng",
                        "--psm", "3"], capture_output=True)
    text = r.stdout.decode("utf-8", "ignore").replace("\f", "\n").strip()
    RAW.mkdir(parents=True, exist_ok=True)
    raw.write_text(text, encoding="utf-8")
    # 110dpi 页面图供译者对照
    PAGES.mkdir(parents=True, exist_ok=True)
    page.get_pixmap(dpi=110).save(str(PAGES / ("p%04d.png" % pno)))
    tmppng.unlink(missing_ok=True)
    return pno, len(text)


def build_src(ch: int):
    a, b = RANGES[ch]
    chunks = []
    for pno in range(a, b + 1):
        t = (RAW / ("p%04d.txt" % pno)).read_text(encoding="utf-8")
        chunks.append("\n<!-- p%d -->\n\n%s\n" % (pno, t))
    (SRC / ("ch%02d.en.txt" % ch)).write_text("\n".join(chunks), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chapters", default="1-12")
    ap.add_argument("--workers", type=int, default=8)
    args = ap.parse_args()
    if "-" in args.chapters:
        a, b = [int(x) for x in args.chapters.split("-")]
        chs = list(range(a, b + 1))
    else:
        chs = [int(x) for x in args.chapters.split(",")]
    pages = []
    for c in chs:
        a, b = RANGES[c]
        pages.extend(range(a, b + 1))
    print("OCR", len(pages), "pages with", args.workers, "workers", flush=True)
    with cf.ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = [ex.submit(do_page, p) for p in pages]
        done = 0
        for f in cf.as_completed(futs):
            p, n = f.result()
            done += 1
            if done % 20 == 0 or done == len(pages):
                print("  %d/%d last p%d %d chars" % (done, len(pages), p, n), flush=True)
    for c in chs:
        build_src(c)
        print("wrote src ch%02d" % c, flush=True)


if __name__ == "__main__":
    main()
