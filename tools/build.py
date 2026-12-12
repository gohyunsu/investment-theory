"""Build the GitHub Pages site from slide-by-slide Markdown."""
from __future__ import annotations

import html
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CHAPTERS = [
    ("01-intro", "1부 · 투자와 금융자산", "투자의 구조"),
    ("02-risk-return", "2부 · 수익률과 위험", "불확실성의 측정"),
    ("03-two-assets", "3부 · 두 자산 포트폴리오", "분산과 최적화"),
    ("04-mean-variance", "4부 · 여러 자산의 평균·분산 분석", "행렬과 효율적 프런티어"),
    ("05-capm", "5부 · 자본자산가격결정모형", "시장균형과 위험의 가격"),
    ("06-goldman-sachs", "6부 · Black–Litterman과 성과평가", "균형수익률과 운용성과"),
    ("07-fundamental-valuation", "7부 · 기업가치 평가", "비교기업과 성장기회"),
]
EXPECTED_PAGES = {
    "01-intro": 22, "02-risk-return": 22, "03-two-assets": 22,
    "04-mean-variance": 17, "05-capm": 31, "06-goldman-sachs": 22,
    "07-fundamental-valuation": 38,
}
SLIDE_RE = re.compile(r"^## (\d+)\. (.+)$", re.MULTILINE)
NOTE_RE = re.compile(r"^## ([\w-]+/\d+) \| (.+)$", re.MULTILINE)
MATH_RE = re.compile(r"(\$\$[\s\S]*?\$\$|\$[^$\n]+\$)")
LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^)]+)\)")
INTERNAL_LINK_RE = re.compile(r"\[([^\]]+)\]\(((?:(?:lecture/)?\d{2}\.html)?#s\d{2}|\.\./exam\.html#q-[faq]\d{2})\)")


def render_markdown(source: str) -> str:
    """Render the small Markdown vocabulary used by the course notes."""
    formulas: list[str] = []

    def protect(match: re.Match[str]) -> str:
        token = f"MATHPLACEHOLDER{len(formulas):04d}END"
        formulas.append(match.group(0))
        return token

    protected = MATH_RE.sub(protect, source.strip())

    def inline(value: str) -> str:
        escaped = html.escape(value, quote=True)
        escaped = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escaped)
        escaped = LINK_RE.sub(
            lambda match: f'<a href="{match.group(2)}" target="_blank" rel="noopener noreferrer">{match.group(1)}</a>',
            escaped,
        )
        escaped = INTERNAL_LINK_RE.sub(r'<a href="\2">\1</a>', escaped)
        for index, formula in enumerate(formulas):
            escaped = escaped.replace(f"MATHPLACEHOLDER{index:04d}END", html.escape(formula, quote=False))
        return escaped

    blocks = re.split(r"\n\s*\n", protected)
    output: list[str] = []
    for block in blocks:
        if block.startswith("### "):
            heading, _, body = block.partition("\n")
            output.append(f"<h3>{inline(heading[4:])}</h3>")
            if body.strip():
                output.append(f"<p>{inline(' '.join(body.splitlines()))}</p>")
        elif block.startswith("- "):
            items = [f"<li>{inline(line[2:])}</li>" for line in block.splitlines() if line.startswith("- ")]
            output.append("<ul>" + "".join(items) + "</ul>")
        elif block.startswith("| "):
            rows = [[cell.strip() for cell in line.strip("|").split("|")] for line in block.splitlines()]
            headers, divider, *body = rows
            if (not body or any(len(row) != len(headers) for row in rows)
                    or not all(re.fullmatch(r"-{3,}", cell) for cell in divider)):
                raise ValueError(f"Invalid Markdown table: {block}")
            head = "".join(f'<th scope="col">{inline(cell)}</th>' for cell in headers)
            body_rows = [
                f'<tr><th scope="row">{inline(label)}</th>'
                + "".join(f"<td>{inline(cell)}</td>" for cell in cells) + "</tr>"
                for label, *cells in body
            ]
            output.append(f"<table><thead><tr>{head}</tr></thead><tbody>{''.join(body_rows)}</tbody></table>")
        else:
            output.append(f"<p>{inline(' '.join(block.splitlines()))}</p>")
    return "\n".join(output)


def slides_from_markdown(path: Path, slug: str, chapter: str) -> list[dict]:
    source = path.read_text(encoding="utf-8")
    matches = list(SLIDE_RE.finditer(source))
    result = []
    for index, match in enumerate(matches):
        number = int(match.group(1))
        body = source[match.end():matches[index + 1].start() if index + 1 < len(matches) else len(source)].strip()
        result.append({
            "id": f"{slug}/{number}", "chapter": slug, "chapterName": chapter,
            "page": number, "title": match.group(2),
            "image": f"assets/slides/{slug}-{number:02}.webp",
            "html": render_markdown(body), "raw": body,
        })
    expected = EXPECTED_PAGES[slug]
    if len(result) != expected or [slide["page"] for slide in result] != list(range(1, expected + 1)):
        raise ValueError(f"{path}: expected exactly {expected} ordered slide sections")
    return result


def load_notes(filename: str) -> dict[str, dict]:
    source = (ROOT / "content" / filename).read_text(encoding="utf-8")
    matches = list(NOTE_RE.finditer(source))
    result = {}
    for index, match in enumerate(matches):
        key = match.group(1)
        if key in result:
            raise ValueError(f"Duplicate note: {key}")
        body = source[match.end():matches[index + 1].start() if index + 1 < len(matches) else len(source)].strip()
        if not body:
            raise ValueError(f"Empty note: {key}")
        result[key] = {"title": match.group(2), "raw": body, "html": render_markdown(body)}
    return result


def main() -> None:
    slides = [slide for slug, name, _ in CHAPTERS for slide in slides_from_markdown(ROOT / "content" / f"{slug}.md", slug, name)]
    slide_ids = {slide["id"] for slide in slides}
    for key, filename in (("deep", "deep-dives.md"), ("case", "questions-cases.md"), ("supplement", "supplements.md")):
        notes = load_notes(filename)
        if set(notes) - slide_ids:
            raise ValueError(f"{filename} points to a missing slide: {set(notes) - slide_ids}")
        for slide in slides:
            if slide["id"] in notes:
                slide[key] = notes[slide["id"]]
    manifest = json.loads((ROOT / "assets/slide-manifest.json").read_text(encoding="utf-8"))
    expected_total = sum(EXPECTED_PAGES.values())
    expected_images = [(slide["chapter"], slide["page"], slide["image"]) for slide in slides]
    manifest_images = [(item["chapter"], item["page"], item["path"]) for item in manifest]
    if len(slides) != expected_total or expected_images != manifest_images:
        raise ValueError(f"The guide and slide image manifest must align on all {expected_total} pages")
    for slide, item in zip(slides, manifest):
        if "width" in item and "height" in item:
            slide["imageWidth"], slide["imageHeight"] = item["width"], item["height"]
    from exam_builder import build_exam, load_questions
    from site_builder import build_site
    from video_builder import build_video_page, load_video_guides

    questions = load_questions(ROOT / "content" / "final-practice.md", slides, render_markdown)
    episodes = load_video_guides(ROOT / "content" / "solution-videos.md", ROOT / "content" / "solution-transcripts.json",
                                 slides, questions, render_markdown)
    build_site(ROOT, slides)
    build_exam(ROOT / "exam.html", questions)
    build_video_page(ROOT / "solution-videos.html", episodes)
    print(f"Built {len(slides)} slide sections, {len(questions)} practice questions and {len(episodes)} video guides")


if __name__ == "__main__":
    main()
