"""Render one web image per page of the local course PDFs.

Run from the repository root with a private source directory as argument.
The PDFs and temporary raster files are never copied into this repository.
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image


SOURCES = [
    ("01-intro", "01_intro.pdf"),
    ("02-risk-return", "02_risk-return.pdf"),
    ("03-two-assets", "03_two-asset-portfolios.pdf"),
    ("04-mean-variance", "04_mean-variance-analysis.pdf"),
    ("05-capm", "05_capital-asset-pricing.pdf"),
    ("06-goldman-sachs", "06_goldman-sachs.pdf"),
    ("07-fundamental-valuation", "07_fundamental-valuation-1.pdf"),
]


def page_count(pdf: Path) -> int:
    result = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, check=True)
    return int(next(line.split(b":", 1)[1].strip() for line in result.stdout.splitlines() if line.startswith(b"Pages:")))


def main() -> None:
    source = Path(sys.argv[1]).resolve()
    destination = Path("assets/slides")
    destination.mkdir(parents=True, exist_ok=True)
    manifest = []
    requested = set(sys.argv[2:])
    if requested and requested - {slug for slug, _ in SOURCES}:
        raise ValueError(f"Unknown chapter: {requested}")
    previous = Path("assets/slide-manifest.json")
    if requested and previous.exists():
        manifest = [item for item in json.loads(previous.read_text(encoding="utf-8")) if item["chapter"] not in requested]
    for slug, name in SOURCES:
        if requested and slug not in requested:
            continue
        pdf = source / name
        count = page_count(pdf)
        with tempfile.TemporaryDirectory() as temporary:
            stem = Path(temporary) / "slide"
            subprocess.run(["pdftoppm", "-f", "1", "-l", str(count), "-scale-to-x", "1600", "-scale-to-y", "-1", "-png", str(pdf), str(stem)], check=True)
            images = sorted(Path(temporary).glob("slide-*.png"))
            if len(images) != count:
                raise RuntimeError(f"{name}: expected {count} pages, rendered {len(images)}")
            for number, path in enumerate(images, 1):
                target = destination / f"{slug}-{number:02}.webp"
                with Image.open(path) as image:
                    image.convert("RGB").save(target, "WEBP", quality=88, method=6)
                    width, height = image.size
                entry = {"chapter": slug, "page": number, "path": target.as_posix()}
                if (width, height) != (1600, 1200):
                    entry.update(width=width, height=height)
                manifest.append(entry)
        print(f"{name}: {count} pages")
    order = {slug: index for index, (slug, _) in enumerate(SOURCES)}
    manifest.sort(key=lambda item: (order[item["chapter"]], item["page"]))
    previous.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
