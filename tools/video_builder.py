"""Render the annotated replay of the final-exam solutions."""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Callable

from site_builder import e, footer, layout


VIDEO_RE = re.compile(r"^## (\d{2}) \| (\d{2}:[0-5]\d) \| ([\d/,]+) \| (.+)$", re.M)
SEGMENT_RE = re.compile(r"^### (\d{2}:[0-5]\d) \| (.+)$", re.M)


def seconds(stamp: str) -> int:
    minutes, remaining = map(int, stamp.split(":"))
    return 60 * minutes + remaining


def load_video_guides(path: Path, transcript_path: Path, slides: list[dict], questions: list[dict],
                      render: Callable[[str], str]) -> list[dict]:
    source = path.read_text(encoding="utf-8")
    speech = json.loads(transcript_path.read_text(encoding="utf-8"))
    headings = list(VIDEO_RE.finditer(source))
    expected_ids = [q["id"][1:] for q in questions if q["id"].startswith("F")]
    if not headings or [h[1] for h in headings] != expected_ids or len(headings) != len(re.findall(r"^## ", source, re.M)):
        raise ValueError("Each past-exam question must have a matching video guide")
    if set(speech) != set(expected_ids):
        raise ValueError("Each video guide must have a matching transcript")

    slide_titles = {(s["chapter"][:2], s["page"]): s["title"] for s in slides}
    episodes = []
    for i, heading in enumerate(headings):
        number, duration, refs, title = heading.groups()
        duration_seconds = seconds(duration)
        end = headings[i+1].start() if i+1 < len(headings) else len(source)
        body = source[heading.end():end]
        segments = list(SEGMENT_RE.finditer(body))
        if not segments or len(segments) + 1 != len(re.findall(r"^### ", body, re.M)):
            raise ValueError(f"Missing or invalid timestamps in video {number}")
        times = [seconds(segment[1]) for segment in segments]
        intro, problem_heading, problem = body[:segments[0].start()].partition("\n### 문제\n")
        intro, problem = intro.strip(), problem.strip()
        if not problem_heading or not problem:
            raise ValueError(f"Missing problem in video {number}")
        if not intro or times[0] != 0 or times != sorted(set(times)) or times[-1] >= duration_seconds:
            raise ValueError(f"Video {number} must have an introduction and ordered timestamps inside its duration")
        transcript = speech[number]
        transcript_times = [at for at, _ in transcript]
        if (not transcript or transcript_times != sorted(set(transcript_times))
                or any(not isinstance(at, int) or not 0 <= at < duration_seconds or not text.strip()
                       for at, text in transcript)):
            raise ValueError(f"Missing or invalid transcript cues for video {number}")

        links = []
        for ref in refs.split(","):
            chapter, page = ref.split("/")
            slide_title = slide_titles.get((chapter, int(page)))
            if not slide_title:
                raise ValueError(f"Unknown slide {ref} for video {number}")
            links.append((f"lecture/{chapter}.html#s{int(page):02}", slide_title))

        chapters = []
        for j, segment in enumerate(segments):
            end = segments[j+1].start() if j+1 < len(segments) else len(body)
            section = body[segment.end():end].strip()
            if not section:
                raise ValueError(f"Missing explanation for video {number} at {segment[1]}")
            next_time = times[j+1] if j+1 < len(times) else duration_seconds
            cues = [(at, text) for at, text in transcript if times[j] <= at < next_time]
            if not cues:
                raise ValueError(f"No transcript for video {number} at {segment[1]}")
            chapters.append({
                "stamp": segment[1], "id": f"v{number}-t{times[j]:04}", "title": segment[2],
                "board": render(section), "speech": cues,
            })

        episodes.append({
            "number": number, "duration": duration, "title": title, "intro": render(intro),
            "problem": render(problem), "chapters": chapters, "links": links,
        })
    return episodes


def transcript_cue(at: int, text: str) -> str:
    label = f"{at // 60:02}:{at % 60:02}"
    return f'<li><time datetime="PT{at}S">{label}</time><p>{e(text)}</p></li>'


def segment_section(chapter: dict, problem_id: str | None = None) -> str:
    segment_id = chapter["id"]
    transcript = "".join(transcript_cue(at, text) for at, text in chapter["speech"])
    problem_link = f'<a class="replay-problem-link" href="#{problem_id}">문제 보기 ↑</a>' if problem_id else ""
    return f'''<li class="replay-segment" id="{segment_id}">
  <header class="replay-segment-head"><a href="#{segment_id}" class="replay-time">{chapter["stamp"]}</a><h3>{e(chapter["title"])}</h3>{problem_link}</header>
  <div class="replay-pair">
    <section class="replay-board" aria-labelledby="{segment_id}-board"><h4 id="{segment_id}-board">판서와 해설</h4><div class="explanation">{chapter["board"]}</div></section>
    <section class="replay-transcript" aria-labelledby="{segment_id}-speech"><h4 id="{segment_id}-speech">발화 전사</h4><ol tabindex="0" aria-labelledby="{segment_id}-speech">{transcript}</ol></section>
  </div>
</li>'''


def episode_outline(episode: dict) -> str:
    number = episode["number"]
    links = "".join(
        f'<li><a href="#{chapter["id"]}"><span>{chapter["stamp"]}</span>{e(chapter["title"])}</a></li>'
        for chapter in episode["chapters"]
    )
    return (f'<nav class="replay-outline" data-replay-outline="v{number}" aria-label="{int(number)}번 문제와 풀이 구간">'
            f'<ol><li><a href="#v{number}-problem">문제 보기</a></li>{links}</ol></nav>')


def episode_section(episode: dict) -> str:
    number = episode["number"]
    links = "".join(f'<li><a href="{url}">{e(title)}</a></li>' for url, title in episode["links"])
    problem_id = f"v{number}-problem"
    segments = "".join(segment_section(chapter, problem_id if i == 0 else None)
                       for i, chapter in enumerate(episode["chapters"]))
    return f'''<section class="replay-guide" id="v{number}" data-replay-guide aria-labelledby="video-title-{number}">
  <header><h2 id="video-title-{number}">{e(episode["title"])}</h2><div class="explanation">{episode["intro"]}</div></header>
  <section class="replay-problem" id="{problem_id}" aria-labelledby="{problem_id}-title">
    <h3 id="{problem_id}-title">문제 {int(number)}</h3><div class="explanation">{episode["problem"]}</div>
  </section>
  <ol class="replay-segments">{segments}</ol>
  <nav class="replay-reading" aria-label="연결되는 강의와 연습문제">
    <h3>관련 강의</h3><ul>{links}</ul>
    <a href="exam.html#q-f{number}">기출 유형 연습 F{number} →</a>
  </nav>
</section>'''


def build_video_page(path: Path, episodes: list[dict]) -> None:
    choices = "".join(
        f'<a href="#v{ep["number"]}"><span>{int(ep["number"])}편. {e(ep["title"])}</span><time datetime="PT{seconds(ep["duration"])}S">{ep["duration"]}</time></a>'
        for ep in episodes
    )
    content = f'''<main class="replay-main" id="main" data-replay>
  <header class="replay-intro">
    <a class="replay-back" href="exam.html">← 기말고사 대비</a>
    <h1>기출 풀이 다시보기</h1>
    <p>문제의 조건과 소문항을 먼저 읽고, 시간대별 판서와 발화로 풀이를 따라가세요.</p>
  </header>
  <div class="replay-layout">
    <aside class="replay-sidebar" aria-label="풀이 탐색">
      <nav class="replay-episodes" aria-label="풀이 목록">{choices}</nav>
      {''.join(episode_outline(ep) for ep in episodes)}
    </aside>
    <div class="replay-guides">{''.join(episode_section(ep) for ep in episodes)}</div>
  </div>
  {footer('')}
</main>
<script src="solution-replay.js"></script>'''
    page = layout("", "기출 풀이 다시보기", "기말고사 예시 문제 5개와 시간대별 판서, 전사, 해설.",
                  content, stylesheet="style.css?v=replay-questions")
    path.write_text(page, encoding="utf-8")
