"""Check slide mapping, numeric examples, and publication exclusions."""
from __future__ import annotations

import json
import math
import re
from pathlib import Path

from PIL import Image

from build import EXPECTED_PAGES, render_markdown
from exam_builder import MOCK_IDS, load_questions, question_card
from video_builder import episode_outline, episode_section, load_video_guides

root = Path(__file__).resolve().parents[1]
slides = json.loads((root / "data.json").read_text(encoding="utf-8"))
manifest = json.loads((root / "assets/slide-manifest.json").read_text(encoding="utf-8"))
expected_counts = EXPECTED_PAGES
expected_total = sum(expected_counts.values())
chapter_sizes = {f"{number:02}": count for number, count in enumerate(expected_counts.values(), 1)}
assert len(slides) == len(manifest) == expected_total
assert len({slide["id"] for slide in slides}) == expected_total
assert [slide["image"] for slide in slides] == [entry["path"] for entry in manifest]
for slide, entry in zip(slides, manifest):
    image = root / slide["image"]
    assert image.is_file(), slide["id"]
    with Image.open(image) as picture:
        assert picture.width >= 1500 and picture.height >= 900, slide["id"]
        assert picture.size == (entry.get("width", 1600), entry.get("height", 1200)), slide["id"]
        assert picture.size == (slide.get("imageWidth", 1600), slide.get("imageHeight", 1200)), slide["id"]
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
        width, height = slide.get("imageWidth", 1600), slide.get("imageHeight", 1200)
        assert re.search(rf'<img src="../{re.escape(slide["image"])}" [^>]* width="{width}" height="{height}"', page), slide["id"]
    assert page.count('class="case-note"') == sum("case" in slide for slide in chapter_slides)
    assert page.count('class="deep-note"') == sum("deep" in slide for slide in chapter_slides)
    assert page.count('<details>') == sum("supplement" in slide for slide in chapter_slides)
    for chapter, target in re.findall(r'<a href="(?:(\d{2})\.html)?#s(\d{2})"', page):
        assert 1 <= int(target) <= chapter_sizes.get(chapter or f"{chapter_number:02}", 0), (chapter, target)
    assert "MATHPLACEHOLDER" not in page
    assert "guide.pdf" not in page and "guide.tex" not in page
    assert 'href="../exam.html"' in page
assert (root / "index.html").read_text(encoding="utf-8").count('<a class="overview-card ') == len(expected_counts)
assert "guide.pdf" not in (root / "index.html").read_text(encoding="utf-8")
assert 'href="exam.html"' in (root / "index.html").read_text(encoding="utf-8")

exam = (root / "exam.html").read_text(encoding="utf-8")
questions = load_questions(root / "content" / "final-practice.md", slides, render_markdown)
assert exam.count('class="exam-question"') == len(questions)
assert exam.count('class="exam-solution"') == len(questions)
assert exam.count('data-mock="true"') == len(MOCK_IDS)
assert all(question_card(question) in exam for question in questions)
assert "MATHPLACEHOLDER" not in exam and "\ufffd" not in exam
assert not re.search(r'href="[^"]+\.(pdf|docx|tex|xlsx)"', exam, re.I)
print(f"{len(questions)} practice questions, solutions, rubrics, slide references and mock selection verified")

video_page = (root / "solution-videos.html").read_text(encoding="utf-8")
episodes = load_video_guides(root / "content" / "solution-videos.md", root / "content" / "solution-transcripts.json",
                             slides, questions, render_markdown)
assert all(episode_section(episode) in video_page for episode in episodes)
assert all(episode_outline(episode) in video_page for episode in episodes)
segments = [chapter for episode in episodes for chapter in episode["chapters"]]
assert video_page.count('class="replay-transcript"') == len(segments)
assert video_page.count('class="replay-board"') == len(segments)
assert video_page.count('class="replay-problem"') == len(episodes)
assert 'href="solution-videos.html" target="_blank" rel="noopener"' in exam
for episode, part_count in zip(episodes, (4, 3, 3, 5, 5), strict=True):
    number = episode["number"]
    problem_id = f"v{number}-problem"
    assert re.findall(r"<strong>\(([a-e])\)</strong>", episode["problem"]) == list("abcde"[:part_count])
    assert video_page.index(f'id="{problem_id}"') < video_page.index(f'id="v{number}-t0000"')
    assert video_page.count(f'href="#{problem_id}"') == 2
    assert f'href="solution-videos.html#v{number}" target="_blank" rel="noopener"' in exam
    assert f'id="q-f{number}"' in exam
assert not re.search(r"<(?:video|audio|source)\b|type=[\"']file|\b(?:href|src)=[\"'][^\"']+\.(?:pdf|mp4|mp3|webm)", video_page, re.I)
assert "MATHPLACEHOLDER" not in video_page and "\ufffd" not in video_page
print(f"{len(episodes)} example problems and their {len(segments)} replay sections verified")

assert not list(root.rglob("*_original.txt"))
assert not list(path for path in root.rglob("*.pdf") if "_build" not in path.parts and "_site" not in path.parts)
assert not (root / "guide.tex").exists()
assert not (root / "slides").exists()
assert not (root / "scripts").exists()
assert not (root / "notes").exists()
assert not (root / "assignments").exists()
assert not (root / "exams").exists()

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
omega_w_6 = [sum(row[j] * weight for j, weight in enumerate((.555, .275, .170))) for row in omega_5]
sigma_6 = math.sqrt(sum(weight * covariance for weight, covariance in zip((.555, .275, .170), omega_w_6)))
delta_6 = .4789 / sigma_6
pi_6 = [.05 + delta_6 * covariance for covariance in omega_w_6]
assert math.isclose(sigma_6, .1204917777, abs_tol=1e-9)
assert all(math.isclose(actual, expected, abs_tol=1e-7) for actual, expected in zip(pi_6, (.11999015, .10002561, .08001139)))
gain_6 = (.004 * omega_5[0][0]) / (.004 * omega_5[0][0] + .02**2)
assert math.isclose(pi_6[0] + gain_6 * (.14 - pi_6[0]), .12406859, abs_tol=1e-7)
assert math.isclose(81000 / 3841, 21.09, abs_tol=.01)
assert math.isclose(58994 / 165751, .356, abs_tol=.001)
assert round(3.93 * 64118, -2) == 252000
assert round(21.09 * (11.04 / 17.03) * 6561, -2) == 89700
assert round(2.07 * (3.93 / 1.66) * 64118, -2) == 314200
book_value, roe, cost, growth = 100, .15, .10, .06
price = book_value * (roe - growth) / (cost - growth)
assets_in_place = book_value * roe / cost
pvgo = book_value * growth * (roe - cost) / (cost * (cost - growth))
assert math.isclose(price, 225) and math.isclose(assets_in_place, 150) and math.isclose(pvgo, 75)
assert math.isclose(price, assets_in_place + pvgo)
no_growth_price = book_value * roe / cost
assert no_growth_price / book_value > 1 and math.isclose(no_growth_price - assets_in_place, 0)
print(f"{expected_total} slide mappings, selected expansions, image dimensions, publication exclusions and calculations passed")
