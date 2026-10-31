"""Check slide mapping, numeric examples, and publication exclusions."""
from __future__ import annotations

import json
import math
import re
from pathlib import Path

from PIL import Image


root = Path(__file__).resolve().parents[1]
slides = json.loads((root / "data.json").read_text(encoding="utf-8"))
manifest = json.loads((root / "assets/slide-manifest.json").read_text(encoding="utf-8"))
expected_counts = {"01-intro": 22, "02-risk-return": 22, "03-two-assets": 22, "04-mean-variance": 17, "05-capm": 31}
expected_total = sum(expected_counts.values())
assert len(slides) == len(manifest) == expected_total
assert len({slide["id"] for slide in slides}) == expected_total
assert [slide["image"] for slide in slides] == [entry["path"] for entry in manifest]
for slide in slides:
    image = root / slide["image"]
    assert image.is_file(), slide["id"]
    with Image.open(image) as picture:
        assert picture.width >= 1500 and picture.height >= 900, slide["id"]
    assert slide["title"] and slide["html"] and "\ufffd" not in slide["html"]
    for key in ("deep", "case", "supplement"):
        if key in slide:
            assert slide[key]["title"] and slide[key]["html"] and "\ufffd" not in slide[key]["html"]

for chapter_number, (chapter_slug, expected) in enumerate(expected_counts.items(), 1):
    page = (root / "lecture" / f"{chapter_number:02}.html").read_text(encoding="utf-8")
    chapter_slides = [slide for slide in slides if slide["chapter"] == chapter_slug]
    assert len(chapter_slides) == expected
    assert len(re.findall(r'<section class="slide" id="s\d{2}"', page)) == expected
    for slide in chapter_slides:
        assert f'id="s{slide["page"]:02}"' in page
        assert f'../{slide["image"]}' in page
    assert page.count('width="1600" height="1200"') == expected
    assert page.count('class="case-note"') == sum("case" in slide for slide in chapter_slides)
    assert page.count('class="deep-note"') == sum("deep" in slide for slide in chapter_slides)
    assert page.count('<details>') == sum("supplement" in slide for slide in chapter_slides)
assert (root / "index.html").read_text(encoding="utf-8").count('<a class="overview-card ') == len(expected_counts)

assert not list(root.rglob("*_original.txt"))
pdfs = [path for path in root.rglob("*.pdf") if "_build" not in path.parts and "_site" not in path.parts]
assert pdfs == [root / "guide.pdf"], pdfs
assert not (root / "slides").exists()
assert not (root / "scripts").exists()
assert not (root / "notes").exists()

cov = .2 * .15 * .2
w_gmv = (.2**2 - cov) / (.15**2 + .2**2 - 2*cov)
var_gmv = w_gmv**2 * .15**2 + (1-w_gmv)**2 * .2**2 + 2*w_gmv*(1-w_gmv)*cov
assert math.isclose(w_gmv, .6732673267326733, abs_tol=1e-12)
assert math.isclose(var_gmv, .01710891089108911, abs_tol=1e-12)
assert math.isclose(.10-1.96*.15, -.194, abs_tol=1e-12)
assert math.isclose((.12166405023547881-.05)/.13942890853347567, .5139827241656482, abs_tol=1e-12)
assert math.isclose(-.10 + .15 * math.exp(-1.96**2 / 2) / math.sqrt(2*math.pi) / .025, .2506456660007088, abs_tol=1e-12)
assert math.isclose(1.5*(-.20)-.5*.07, -.335, abs_tol=1e-12)
assert math.isclose(2*.6*.4*.15*.20, .0144, abs_tol=1e-12)
assert math.isclose(.5**2*.1**2+.3**2*.15**2+.2**2*.2**2+2*.5*.3*.003+2*.5*.2*.002+2*.3*.2*.009, .008505, abs_tol=1e-12)
assert math.isclose((.04*.05-.006*.09)/((.04-.006)*.05+(.0225-.006)*.09), .45839874411302983, abs_tol=1e-12)
omega_5 = ((.0256, .0096, .00448), (.0096, .0225, .0063), (.00448, .0063, .0196))
w_5 = (.55536343, .27468659, .16994998)
mu_5 = (.12, .10, .08)
ow_5 = [sum(row[j] * w_5[j] for j in range(3)) for row in omega_5]
mean_5 = sum(w_5[i] * mu_5[i] for i in range(3))
var_5 = sum(w_5[i] * ow_5[i] for i in range(3))
beta_5 = [value / var_5 for value in ow_5]
assert math.isclose(sum(w_5), 1, abs_tol=1e-8)
assert math.isclose(mean_5, .1077082690051257, abs_tol=1e-8)
assert math.isclose(var_5, .014522426842588728, abs_tol=1e-8)
assert all(math.isclose(.05 + beta_5[i] * (mean_5 - .05), mu_5[i], abs_tol=1e-8) for i in range(3))
assert all(math.isclose(beta_5[i], expected, abs_tol=1e-7) for i, expected in enumerate((1.21299774, .86642696, .51985618)))
assert all(math.isclose(omega_5[i][i] - beta_5[i] ** 2 * var_5, expected, abs_tol=1e-7) for i, expected in enumerate((.00423223, .01159808, .01567531)))
print(f"{expected_total} slide mappings, selected expansions, image dimensions, publication exclusions and calculations passed")
