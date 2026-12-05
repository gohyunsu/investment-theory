"""Render the final practice bank and its mock-exam selection."""
from __future__ import annotations

import re
from pathlib import Path
from typing import Callable

from site_builder import CHAPTERS, e, footer, layout


TYPES = {"calc": "계산형", "tf": "정오형", "essay": "서술형"}
MOCK_IDS = {"A01", "A02", "A05", "Q03", "Q07", "Q17", "Q22", "Q27"}
HEADER = re.compile(r"^## ([AQ]\d{2}) \| (0[1-7]) \| (calc|tf|essay) \| ([1-9]\d*) \| ([\d/,]+) \| (.+)$", re.M)


def load_questions(path: Path, slides: list[dict], render: Callable[[str], str]) -> list[dict]:
    source = path.read_text(encoding="utf-8")
    matches = list(HEADER.finditer(source))
    if len(matches) != len(re.findall(r"^## ", source, re.M)):
        raise ValueError(f"Malformed question heading in {path}")

    slide_titles = {(s["chapter"][:2], s["page"]): s["title"] for s in slides}
    questions = []
    seen = set()
    for i, match in enumerate(matches):
        key, chapter, kind, points, references, title = match.groups()
        body = source[match.end():matches[i+1].start() if i+1 < len(matches) else len(source)]
        prompt, _, solution = body.partition("\n### 풀이\n")
        answer, _, rubric = solution.partition("\n### 채점 기준\n")
        point_parts = re.findall(r"(?m)^- \*\*(\d+)점\*\* ", rubric)
        if key in seen or not all(part.strip() for part in (prompt, answer, rubric)):
            raise ValueError(f"Duplicate id or incomplete question: {key}")
        if sum(map(int, point_parts)) != int(points) or len(point_parts) != len(re.findall(r"(?m)^- ", rubric)):
            raise ValueError(f"Rubric points do not match the question total: {key}")
        refs = []
        for reference in references.split(","):
            chapter_no, page = reference.split("/")
            target = (chapter_no, int(page))
            if target not in slide_titles:
                raise ValueError(f"Unknown slide {reference} on question {key}")
            refs.append((f"lecture/{chapter_no}.html#s{int(page):02}", slide_titles[target]))
        seen.add(key)
        questions.append({
            "id": key, "chapter": chapter, "kind": kind, "points": int(points),
            "refs": refs, "title": title, "prompt": render(prompt),
            "answer": render(answer), "rubric": render(rubric),
        })

    mock = [q for q in questions if q["id"] in MOCK_IDS]
    if (not MOCK_IDS <= seen or sum(q["points"] for q in mock) != 100
            or {q["kind"] for q in mock} != TYPES.keys()
            or not any(q["id"].startswith("A") for q in mock)):
        raise ValueError("The mock must contain all selected questions, all question types, and total 100 points")
    for chapter in CHAPTERS:
        if {q["kind"] for q in questions if q["id"].startswith("Q") and q["chapter"] == chapter["number"]} != TYPES.keys():
            raise ValueError(f"Missing a question type for chapter {chapter['number']}")
    return questions


def question_card(question: dict) -> str:
    key = question['id']
    refs = ''.join(f'<li><a href="{e(url)}">{e(label)}</a></li>' for url, label in question['refs'])
    mock = 'true' if key in MOCK_IDS else 'false'
    return f'''<article id="q-{key.lower()}" class="exam-question" data-kind="{question['kind']}" data-chapter="{question['chapter']}" data-mock="{mock}">
  <div class="exam-question-meta"><span class="exam-id">{key}</span><span>{int(question['chapter'])}장</span><span>{TYPES[question['kind']]}</span><span>{question['points']}점</span></div>
  <h3>{e(question['title'])}</h3>
  <div class="explanation exam-prompt">{question['prompt']}</div>
  <details class="exam-solution"><summary>풀이와 채점 기준</summary><div class="explanation exam-answer">{question['answer']}
    <h4>채점 기준</h4>{question['rubric']}
    <h4>관련 슬라이드</h4><ul>{refs}</ul>
  </div></details>
</article>'''


def build_exam(path: Path, questions: list[dict]) -> None:
    chapter_options = ''.join(f'<option value="{c["number"]}">{i}장. {e(c["title"])}</option>' for i, c in enumerate(CHAPTERS, 1))
    kind_options = ''.join(f'<option value="{kind}">{label}</option>' for kind, label in TYPES.items())
    groups = []
    for key, title in (("A", "과제 응용"), ("Q", "단원별 연습")):
        cards = ''.join(question_card(q) for q in questions if q['id'].startswith(key))
        groups.append(f'<section class="exam-group" data-exam-group="{key}" aria-labelledby="exam-group-{key}"><h2 id="exam-group-{key}">{title}</h2>{cards}</section>')
    content = f'''<main class="exam-main" id="main" data-exam>
  <header class="exam-intro"><h1>기말고사 대비</h1><p>과제에서 구한 접점과 프런티어를 다른 조건에 적용해 보고, 계산형·정오형·서술형 문제로 7개 장을 복습하세요. 각 문항의 풀이와 부분점수 기준은 직접 풀어 본 뒤 펼칠 수 있습니다.</p></header>
  <div class="exam-controls" data-exam-controls hidden>
    <div class="exam-modes" role="group" aria-label="연습 방식"><button type="button" data-exam-mode="practice" aria-pressed="true">문제은행</button><button type="button" data-exam-mode="mock" aria-pressed="false">모의고사</button></div>
    <div class="exam-filters" data-exam-filters>
      <label>범위 <select data-filter="scope"><option value="all">전체 범위</option><option value="A">과제 응용</option>{chapter_options}</select></label>
      <label>유형 <select data-filter="kind"><option value="all">모든 유형</option>{kind_options}</select></label>
    </div>
    <p class="exam-mock-info" data-exam-mock hidden>{len(MOCK_IDS)}문항 · 100점 · 권장 90분. 다 푼 뒤 풀이를 열고 부분점수를 합산하세요.</p>
    <p class="exam-status" role="status" data-exam-status></p>
  </div>
  {''.join(groups)}
  <p data-exam-empty hidden>이 조건에 해당하는 문항이 없습니다. 범위나 유형을 바꿔 보세요.</p>
  {footer('')}
</main>'''
    path.write_text(layout('', '기말고사 대비', '과제 응용과 7개 장의 계산형·정오형·서술형 연습문제, 풀이와 채점 기준, 100점 모의고사.', content), encoding='utf-8')
