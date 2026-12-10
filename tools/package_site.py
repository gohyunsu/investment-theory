"""Prepare an explicit allowlist of files for GitHub Pages."""
from __future__ import annotations

import json
import shutil
from pathlib import Path

from build import EXPECTED_PAGES

ROOT = Path(__file__).resolve().parents[1]
TARGET = (ROOT / "_site").resolve()
if TARGET.parent != ROOT.resolve():
    raise RuntimeError("Unexpected publication directory")

manifest = json.loads((ROOT / "assets/slide-manifest.json").read_text(encoding="utf-8"))
expected_total = sum(EXPECTED_PAGES.values())
if len(manifest) != expected_total:
    raise RuntimeError(f"Expected exactly {expected_total} slide images")

allowed = [
    "index.html",
    "exam.html",
    "solution-videos.html",
    "solution-replay.js",
    "favicon.svg",
    "style.css",
    "app.js",
    "data.json",
    ".nojekyll",
    "lecture/01.html",
    "lecture/02.html",
    "lecture/03.html",
    "lecture/04.html",
    "lecture/05.html",
    "lecture/06.html",
    "lecture/07.html",
]
allowed += [entry["path"] for entry in manifest]
if any(Path(entry["path"]).parent.as_posix() != "assets/slides" or Path(entry["path"]).suffix != ".webp" for entry in manifest):
    raise RuntimeError("Slide images must be WebP files inside assets/slides")
if len(allowed) != len(set(allowed)):
    raise RuntimeError("Duplicate publication path")
for relative in allowed:
    source = (ROOT / relative).resolve()
    if not source.is_relative_to(ROOT.resolve()) or not source.is_file():
        raise RuntimeError(f"Invalid publication source: {relative}")
    if source.suffix.lower() not in {".html", ".svg", ".css", ".js", ".json", ".webp"} and source.name != ".nojekyll":
        raise RuntimeError(f"Unexpected source format: {relative}")

if TARGET.exists():
    shutil.rmtree(TARGET)
TARGET.mkdir()
for relative in allowed:
    destination = TARGET / relative
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / relative, destination)
files = [path for path in TARGET.rglob("*") if path.is_file()]
if len(files) != len(allowed):
    raise RuntimeError("Published file count differs from allowlist")
print(f"Packaged {len(files)} public files; {len(manifest)} slide images")
