"""Build the slide-by-slide study site from structured content."""
from __future__ import annotations

import html
import json
from pathlib import Path


CHAPTERS = [
    {
        "slug": "01-intro", "number": "01", "title": "투자와 금융자산",
        "tagline": "실물·금융자산과 투자관리",
        "intro": "미래의 어느 시점에, 어떤 상황에서 돈을 받을 수 있는지에 따라 오늘의 가치가 달라진다. 주식·채권·파생상품의 지급 구조에서 투자 선택의 기준을 찾는다.",
    },
    {
        "slug": "02-risk-return", "number": "02", "title": "수익률과 위험",
        "tagline": "보유기간 수익률·분포·손실",
        "intro": "수익률의 평균이 같아도 큰 손실이 일어날 가능성은 다르다. 보유기간 수익률을 계산하고, 관측 자료에서 평균·변동성·손실 위험·공분산을 읽는다.",
    },
    {
        "slug": "03-two-assets", "number": "03", "title": "두 자산 포트폴리오",
        "tagline": "분산투자·효율적 집합·접점",
        "intro": "자산을 둘로 나누면 기대수익은 비중의 가중평균이지만 위험은 공분산에 따라 달라진다. 이 차이에서 분산투자의 이익을 유도하고, 최소분산점과 효율적 프런티어를 거쳐 무위험자산을 포함한 최적 조합을 구한다.",
    },
    {
        "slug": "04-mean-variance", "number": "04", "title": "여러 자산의 평균·분산 분석",
        "tagline": "행렬·GMVP·접점 포트폴리오",
        "intro": "자산이 많아져도 목표는 같다. 공분산행렬로 주어진 수익률을 가장 낮은 위험으로 달성하는 비중을 찾고, 두 펀드로 경계를 만들 수 있는 이유를 확인한다.",
    },
    {
        "slug": "05-capm", "number": "05", "title": "자본자산가격결정모형",
        "tagline": "시장균형·beta·CML과 SML",
        "intro": "시장과 함께 움직이는 위험에는 얼마의 보상이 붙을까? 세 자산의 시장균형에서 CAPM을 유도하고, 개별 자산의 beta와 포트폴리오의 총위험을 구분한다.",
    },
    {
        "slug": "06-goldman-sachs", "number": "06", "title": "Black–Litterman과 성과평가",
        "tagline": "균형수익률·투자 견해·운용성과",
        "intro": "시장 비중에서 균형 기대수익률을 역산하고, 투자 견해의 불확실성을 반영해 새 기대수익률과 접점 비중을 구한다. 이어서 추적오차, Sharpe ratio, Jensen의 alpha, information ratio와 시장 시점 선택 지표를 수식으로 구분한다.",
    },
    {
        "slug": "07-fundamental-valuation", "number": "07", "title": "기업가치 평가",
        "tagline": "비교기업·가격배수·성장기회",
        "intro": "같은 기업을 평가해도 비교기업과 배수에 따라 추정 주가가 달라진다. 실제 기업의 사례에서 차이를 계산하고, ROE와 성장투자가 그 차이를 어떻게 설명하는지 읽는다.",
    },
]

REFERENCES = [
    ("미국 SEC · 자산배분과 분산투자", "https://www.investor.gov/introduction-investing/getting-started/asset-allocation"),
    ("미국 SEC · 분산투자의 한계", "https://www.investor.gov/introduction-investing/investing-basics/save-and-invest/diversify-your-investments"),
    ("미국 SEC · 투자 위험", "https://www.investor.gov/introduction-investing/investing-basics/what-risk"),
    ("미국 재무부 · 국채 가격과 금리", "https://www.treasurydirect.gov/marketable-securities/understanding-pricing/"),
    ("FINRA · 주식 투자", "https://www.finra.org/investors/investing/investment-products/stocks"),
    ("FINRA · 채권과 듀레이션", "https://www.finra.org/investors/investing/investment-products/bonds"),
    ("미국 SEC · 인덱스펀드의 비용과 추적오차", "https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-26"),
    ("미국 재무부 · 물가연동국채(TIPS)", "https://www.treasurydirect.gov/marketable-securities/tips/"),
    ("한국거래소 · 코스피200 선물", "https://global.krx.co.kr/contents/GLB/02/0201/0201040201/GLB0201040201.jsp"),
    ("Markowitz (1952) · Portfolio Selection", "https://doi.org/10.1111/j.1540-6261.1952.tb01525.x"),
    ("Merton (1972) · An Analytic Derivation of the Efficient Portfolio Frontier", "https://dspace.mit.edu/entities/publication/19e0da6f-0f19-4ec2-930d-8c53e8ddbb29"),
    ("미국 연방준비제도 · 위험 프리미엄", "https://www.federalreserve.gov/publications/may-2021-asset-valuations.htm"),
    ("Sharpe (1964) · Capital Asset Prices", "https://doi.org/10.1111/j.1540-6261.1964.tb02865.x"),
    ("Fama and French (1992) · The Cross-Section of Expected Stock Returns", "https://doi.org/10.1111/j.1540-6261.1992.tb04398.x"),
    ("Black and Litterman (1992) · Global Portfolio Optimization", "https://rpc.cfainstitute.org/research/financial-analysts-journal/1992/faj-v48-n5-28"),
    ("Damodaran · Relative Valuation: First Principles", "https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/multiples.pdf"),
    ("IFRS · IAS 38 Intangible Assets", "https://www.ifrs.org/issued-standards/list-of-standards/ias-38-intangible-assets/"),
]


def e(value: str) -> str:
    return html.escape(str(value), quote=True)


def layout(prefix: str, title: str, description: str, content: str) -> str:
    exam_current = ' aria-current="page"' if title == '기말고사 대비' else ''
    return f'''<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{e(description)}"><title>{e(title)} · 주식, 채권, 파생금융상품 1: 이론</title>
<link rel="stylesheet" href="{prefix}style.css"><link rel="icon" href="{prefix}favicon.svg" type="image/svg+xml">
<script>window.MathJax={{tex:{{inlineMath:[['$','$']],displayMath:[['$$','$$']]}},options:{{skipHtmlTags:['script','noscript','style','textarea','pre','code']}}}};</script>
<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"></script>
<script defer src="{prefix}app.js"></script></head>
<body data-prefix="{prefix}"><a class="skip" href="#main">본문으로 이동</a><div class="reading-progress" aria-hidden="true"></div>
<header class="site-header"><a class="brand" href="{prefix}index.html"><span class="brand-mark">∑</span><span>주식, 채권, 파생금융상품 1: 이론</span></a><span class="header-divider"></span><span class="header-subtitle">슬라이드별 학습 가이드</span><a class="header-exam" href="{prefix}exam.html"{exam_current}>기말고사 대비</a><button type="button" class="search-trigger" data-search-trigger aria-label="전체 검색 열기"><span>⌕</span> 검색 <kbd>/</kbd></button></header>
{content}
<dialog id="slide-dialog" class="slide-dialog"><button type="button" class="dialog-close" data-dialog-close aria-label="이미지 닫기">×</button><img alt="확대한 슬라이드"><p></p></dialog>
<dialog id="search-dialog" class="search-dialog"><div class="search-panel"><div class="search-input-row"><span>⌕</span><input type="search" id="search-input" placeholder="개념, 사례, 수식 검색" aria-label="전체 내용 검색"><button type="button" data-search-close aria-label="검색 닫기">×</button></div><div id="search-results" class="search-results"></div><p class="search-hint">슬라이드 제목과 설명을 함께 검색합니다. Esc로 닫기</p></div></dialog>
</body></html>'''


def footer(prefix: str) -> str:
    return '<footer class="site-footer">주식, 채권, 파생금융상품 1: 이론 · 2026-2</footer>'


def home(slides: list[dict]) -> str:
    cards = []
    for i, chapter in enumerate(CHAPTERS):
        count = sum(s["chapter"] == chapter["slug"] for s in slides)
        cards.append(f'''<a class="overview-card card-{('blue','teal','amber','purple','rose','teal','amber')[i]}" href="lecture/{chapter['number']}.html"><div class="overview-card-top"><span>{chapter['number']}</span><span>{count}개 슬라이드</span></div><h3>{e(chapter['title'])}</h3><p>{e(chapter['tagline'])}</p><div class="card-arrow">학습하기 <span>↗</span></div></a>''')
    refs = ''.join(f'<li><a href="{e(url)}" target="_blank" rel="noopener noreferrer">{e(label)}</a></li>' for label, url in REFERENCES)
    content = f'''<main id="main" class="home-main"><section class="home-hero"><div class="eyebrow">주식, 채권, 파생금융상품 1: 이론</div><h1>투자의 원리부터<br><em>기업가치까지</em></h1><p>자산의 현금흐름을 수익률과 위험으로 비교하고, 최적 선택을 시장균형·운용성과·기업가치 평가로 연결한다. 각 슬라이드와 해설을 같은 자리에서 읽을 수 있다.</p><div class="hero-actions"><a class="primary-button" href="lecture/01.html">처음부터 읽기 <span>→</span></a><span>{len(CHAPTERS)}개 장 · {len(slides)}개 슬라이드</span></div><div class="hero-formula" aria-label="포트폴리오 분산">$$\\sigma_p^2=\\mathbf{{w}}^\\top\\Sigma\\mathbf{{w}}$$</div></section>
<section class="learning-path"><div class="section-kicker">학습 경로</div><h2>선택에서 가치평가까지</h2><div class="path-line"><span>현금흐름</span><b>→</b><span>수익률과 위험</span><b>→</b><span>포트폴리오 선택</span><b>→</b><span>시장균형</span><b>→</b><span>견해와 성과</span><b>→</b><span>기업가치</span></div><div class="overview-grid">{''.join(cards)}</div></section>
<section class="home-note"><h2>읽는 방법</h2><p>슬라이드와 해설을 함께 읽고, 표나 그래프는 이미지를 눌러 확대하세요. 긴 증명과 보충 사례는 필요한 곳에서 펼쳐 볼 수 있습니다.</p><details class="further-reading"><summary>더 읽을 자료</summary><ul>{refs}</ul></details></section>{footer('')}</main>'''
    return layout('', '전체 목차', f'투자와 금융자산, 수익률과 위험, 포트폴리오 선택을 {len(slides)}개 슬라이드에 따라 배우는 학습 가이드.', content)


def lecture(chapter: dict, slides: list[dict], chapter_index: int) -> str:
    number = chapter['number']
    chapter_links = []
    for other in CHAPTERS:
        count = sum(s['chapter'] == other['slug'] for s in slides)
        current = ' is-current' if other['slug'] == chapter['slug'] else ''
        chapter_links.append(f'''<a class="chapter-link{current}" href="{other['number']}.html"><span class="chapter-num">{other['number']}</span><span><strong>{e(other['title'])}</strong><small>{e(other['tagline'])}</small></span><span class="chapter-count">{count}</span></a>''')
    own = [s for s in slides if s['chapter'] == chapter['slug']]
    slide_links = ''.join(f'<a href="#s{s["page"]:02}" data-slide-link="{s["page"]:02}"><span>{s["page"]:02}</span>{e(s["title"])}</a>' for s in own)
    sections = []
    for s in own:
        slide_number = f'{s["page"]:02}'
        src = '../' + s['image']
        deep = s.get('deep')
        deep_html = f'<details class="deep-note"><summary>{e(deep["title"])}</summary>{deep["html"]}</details>' if deep else ''
        case = s.get('case')
        case_html = f'<details class="case-note"><summary>{e(case["title"])}</summary>{case["html"]}</details>' if case else ''
        supplement = s.get('supplement')
        supplement_html = f'<details><summary>{e(supplement["title"])}</summary>{supplement["html"]}</details>' if supplement else ''
        width, height = s.get("imageWidth", 1600), s.get("imageHeight", 1200)
        lab = '<div id="portfolio-lab"></div>' if s['id'] == '03-two-assets/18' else ''
        sections.append(f'''<section class="slide" id="s{slide_number}" data-slide="{slide_number}"><div class="slide-heading"><span class="slide-index">{number} / {slide_number}</span><h2>{e(s['title'])}</h2></div><div class="slide-grid"><figure class="slide-figure"><button type="button" class="slide-image-button" data-zoom-src="{e(src)}" data-zoom-label="{e(chapter['title'])} · 슬라이드 {slide_number}" aria-label="슬라이드 {slide_number} 이미지 확대"><img src="{e(src)}" alt="{e(chapter['title'])} 슬라이드 {slide_number}: {e(s['title'])}" width="{width}" height="{height}" loading="lazy" decoding="async"><span class="zoom-hint">확대해서 보기 ↗</span></button><figcaption>슬라이드 {slide_number}</figcaption></figure><div class="explanation">{s['html']}{deep_html}{case_html}{supplement_html}{lab}</div></div></section>''')
    prev = CHAPTERS[chapter_index - 1] if chapter_index else None
    next_ = CHAPTERS[chapter_index + 1] if chapter_index + 1 < len(CHAPTERS) else None
    pager = f'<a href="{prev["number"]}.html"><small>이전 장</small><strong>← {e(prev["title"])}</strong></a>' if prev else '<span></span>'
    pager += f'<a href="{next_["number"]}.html"><small>다음 장</small><strong>{e(next_["title"])} →</strong></a>' if next_ else '<span></span>'
    content = f'''<div class="layout"><aside class="sidebar"><a class="sidebar-home" href="../index.html">← 전체 목차</a><div class="sidebar-label">강의</div><nav aria-label="강의 목록" class="chapter-nav">{''.join(chapter_links)}</nav><div class="sidebar-label sidebar-label-slides">이 장의 슬라이드</div><nav aria-label="슬라이드 목차" class="slide-nav">{slide_links}</nav></aside><main id="main" class="lecture-main"><section class="lecture-hero"><div class="eyebrow">CHAPTER {number} · {len(own)} SLIDES</div><h1>{e(chapter['title'])}</h1><div class="lecture-intro"><p>{e(chapter['intro'])}</p></div><div class="lecture-start"><a href="#s01">첫 슬라이드로 내려가기 ↓</a><span>{chapter_index + 1} / {len(CHAPTERS)}</span></div></section>{''.join(sections)}<nav class="chapter-pager" aria-label="이전·다음 장">{pager}</nav>{footer('../')}</main></div>'''
    return layout('../', chapter['title'], f'{chapter["title"]}: {chapter["intro"]}', content)


def build_site(root: Path, slides: list[dict]) -> None:
    data = []
    for slide in slides:
        item = {k: (v.replace(r'\boldsymbol', r'\mathbf') if k == 'html' else v)
                for k, v in slide.items() if k not in ('raw', 'deep', 'case', 'supplement')}
        for key in ('deep', 'case', 'supplement'):
            note = slide.get(key)
            if note:
                item[key] = {'title': note['title'], 'html': note['html'].replace(r'\boldsymbol', r'\mathbf')}
        data.append(item)
    (root / 'data.json').write_text(json.dumps(data, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    (root / 'index.html').write_text(home(data), encoding='utf-8')
    lecture_dir = root / 'lecture'
    lecture_dir.mkdir(exist_ok=True)
    for i, chapter in enumerate(CHAPTERS):
        (lecture_dir / f'{chapter["number"]}.html').write_text(lecture(chapter, data, i), encoding='utf-8')
