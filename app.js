const prefix = document.body.dataset.prefix || '';
const chapterNumbers = {'01-intro':'01','02-risk-return':'02','03-two-assets':'03','04-mean-variance':'04','05-capm':'05','06-goldman-sachs':'06','07-fundamental-valuation':'07'};
const escapeHtml = value => String(value).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

// Preserve bookmarks from the earlier slide-at-a-time site.
if (!prefix && location.hash) {
  const old = /^#(01-intro|02-risk-return|03-two-assets|04-mean-variance)\/(\d+)$/.exec(decodeURIComponent(location.hash));
  if (old) location.replace(`lecture/${chapterNumbers[old[1]]}.html#s${old[2].padStart(2, '0')}`);
}

const searchDialog = document.getElementById('search-dialog');
const searchInput = document.getElementById('search-input');
const searchResults = document.getElementById('search-results');
let slideData;
let loading;
function getSlides() {
  if (!loading) loading = fetch(`${prefix}data.json`).then(response => {
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    return response.json();
  }).then(data => {
    const parser = document.createElement('div');
    slideData = data.map(slide => {
      parser.innerHTML = slide.html + (slide.deep?.html || '') + (slide.case?.html || '') + (slide.supplement?.html || '');
      return {...slide, text: parser.textContent.replace(/\s+/g, ' ')};
    });
    return slideData;
  });
  return loading;
}
function renderSearch(query) {
  const words = query.trim().toLocaleLowerCase('ko').split(/\s+/).filter(Boolean);
  if (!words.length) { searchResults.innerHTML = '<p>찾고 싶은 개념이나 사례를 입력하세요.</p>'; return; }
  const found = (slideData || []).filter(slide => words.every(word => `${slide.title} ${slide.chapterName} ${slide.text}`.toLocaleLowerCase('ko').includes(word))).slice(0, 20);
  searchResults.innerHTML = found.length ? found.map(slide => {
    const n = chapterNumbers[slide.chapter];
    return `<a href="${prefix}lecture/${n}.html#s${String(slide.page).padStart(2, '0')}"><small>${n}장 · 슬라이드 ${String(slide.page).padStart(2, '0')}</small><strong>${escapeHtml(slide.title)}</strong><span>${escapeHtml(slide.text.slice(0, 130))}…</span></a>`;
  }).join('') : '<p>일치하는 슬라이드가 없습니다.</p>';
}
async function openSearch() {
  if (!searchDialog.open) searchDialog.showModal();
  searchInput.focus();
  searchResults.innerHTML = '<p>검색 내용을 준비하는 중입니다.</p>';
  try { await getSlides(); renderSearch(searchInput.value); }
  catch { searchResults.innerHTML = '<p>검색 내용을 불러오지 못했습니다.</p>'; }
}
document.querySelectorAll('[data-search-trigger]').forEach(button => button.addEventListener('click', openSearch));
document.querySelectorAll('[data-search-close]').forEach(button => button.addEventListener('click', () => searchDialog.close()));
searchInput.addEventListener('input', () => renderSearch(searchInput.value));
searchResults.addEventListener('click', event => { if (event.target.closest('a')) searchDialog.close(); });
searchDialog.addEventListener('click', event => { if (event.target === searchDialog) searchDialog.close(); });
document.addEventListener('keydown', event => {
  if (event.key === '/' && !event.ctrlKey && !event.metaKey && !event.altKey && !['INPUT','TEXTAREA'].includes(document.activeElement.tagName)) { event.preventDefault(); openSearch(); }
});

const slideDialog = document.getElementById('slide-dialog');
document.querySelectorAll('[data-zoom-src]').forEach(button => button.addEventListener('click', () => {
  const img = slideDialog.querySelector('img');
  img.src = button.dataset.zoomSrc;
  img.alt = button.dataset.zoomLabel;
  slideDialog.querySelector('p').textContent = button.dataset.zoomLabel;
  slideDialog.showModal();
}));
document.querySelectorAll('[data-dialog-close]').forEach(button => button.addEventListener('click', () => slideDialog.close()));
slideDialog.addEventListener('click', event => { if (event.target === slideDialog) slideDialog.close(); });

const sections = [...document.querySelectorAll('.slide')];
const slideLinks = [...document.querySelectorAll('[data-slide-link]')];
if (sections.length && slideLinks.length) {
  const observer = new IntersectionObserver(entries => {
    const visible = entries.filter(entry => entry.isIntersecting).sort((a, b) => a.boundingClientRect.top - b.boundingClientRect.top);
    if (visible.length) slideLinks.forEach(link => link.classList.toggle('is-active', link.dataset.slideLink === visible[0].target.dataset.slide));
  }, {rootMargin:'-90px 0px -65% 0px'});
  sections.forEach(section => observer.observe(section));
}
const progress = document.querySelector('.reading-progress');
function updateProgress() {
  const maximum = document.documentElement.scrollHeight - innerHeight;
  progress.style.width = `${maximum > 0 ? Math.max(0, Math.min(100, scrollY / maximum * 100)) : 0}%`;
}
addEventListener('scroll', updateProgress, {passive:true});
addEventListener('resize', updateProgress);
updateProgress();

// Math typesetting changes section heights; settle direct slide links afterwards.
if (/^#(?:s\d{2}|q-[faq]\d{2})$/.test(location.hash)) {
  const target = document.getElementById(location.hash.slice(1));
  const alignTarget = () => requestAnimationFrame(() => target?.scrollIntoView({block:'start', behavior:'instant'}));
  addEventListener('load', alignTarget, {once:true});
  if (window.MathJax?.startup?.promise) MathJax.startup.promise.then(alignTarget).catch(() => {});
}

const exam = document.querySelector('[data-exam]');
if (exam) {
  const controls = exam.querySelector('[data-exam-controls]');
  const filters = exam.querySelector('[data-exam-filters]');
  const scope = exam.querySelector('[data-filter="scope"]');
  const kind = exam.querySelector('[data-filter="kind"]');
  const modes = [...exam.querySelectorAll('[data-exam-mode]')];
  const groups = [...exam.querySelectorAll('[data-exam-group]')];
  const status = exam.querySelector('[data-exam-status]');
  const empty = exam.querySelector('[data-exam-empty]');
  const mockInfo = exam.querySelector('[data-exam-mock]');
  let mock = new URLSearchParams(location.search).get('mode') === 'mock';

  function showQuestions() {
    let total = 0;
    for (const group of groups) {
      let shown = 0;
      for (const question of group.querySelectorAll('.exam-question')) {
        const inScope = ['all', group.dataset.examGroup, question.dataset.chapter].includes(scope.value);
        const sameKind = kind.value === 'all' || kind.value === question.dataset.kind;
        const visible = mock ? question.dataset.mock === 'true' : inScope && sameKind;
        question.hidden = !visible;
        if (visible) shown += 1;
      }
      group.hidden = shown === 0;
      total += shown;
    }
    filters.hidden = mock;
    mockInfo.hidden = !mock;
    empty.hidden = total !== 0;
    status.textContent = mock ? '' : `${total}문항`;
    modes.forEach(button => button.setAttribute('aria-pressed', String(mock === (button.dataset.examMode === 'mock'))));
  }

  modes.forEach(button => button.addEventListener('click', () => {
    const nextMock = button.dataset.examMode === 'mock';
    if (mock === nextMock) return;
    mock = nextMock;
    if (mock) exam.querySelectorAll('details[open]').forEach(details => { details.open = false; });
    const url = new URL(location.href);
    if (mock) url.searchParams.set('mode', 'mock');
    else url.searchParams.delete('mode');
    url.hash = '';
    history.replaceState(null, '', url);
    showQuestions();
  }));
  filters.addEventListener('change', showQuestions);
  controls.hidden = false;
  showQuestions();
}

function portfolioLab() {
  return `<section class="lab" aria-labelledby="portfolio-lab-title">
    <h3 id="portfolio-lab-title">상관계수와 분산효과</h3>
    <p>두 자산의 기대수익률은 10%와 14%, 표준편차는 15%와 20%다. 공매도 없이 비중을 고른다. 두 자산을 섞은 채 상관계수를 낮추면 선택한 점은 왼쪽으로 움직인다. 기대수익률은 그대로이고 위험만 줄어들기 때문이다.</p>
    <div class="lab-controls">
      <label>상관계수 <strong id="rho-value"></strong><input id="rho" type="range" min="-100" max="100" value="20" aria-label="상관계수"></label>
      <label>자산 1 비중 <strong id="weight-value"></strong><input id="weight" type="range" min="0" max="100" value="60" aria-label="자산 1 비중"></label>
    </div>
    <svg id="portfolio-plot" viewBox="0 0 464 255" role="img" aria-label="가로축은 표준편차, 세로축은 기대수익률. 실선은 효율적 프런티어, 점선은 비효율적 조합을 표시한다."></svg>
    <ul class="lab-legend" aria-label="그래프 범례">
      <li class="lab-legend-efficient">효율적 프런티어</li>
      <li class="lab-legend-dominated">비효율적 조합</li>
      <li class="lab-legend-current">선택한 비중</li>
      <li class="lab-legend-minimum">최소분산점</li>
    </ul>
    <div class="lab-metrics" aria-live="polite"><span id="lab-mean"></span><span id="lab-risk"></span><span id="lab-gmv"></span></div>
  </section>`;
}
const labSlot = document.getElementById('portfolio-lab');
if (labSlot) {
  labSlot.innerHTML = portfolioLab();
  const get = id => labSlot.querySelector(`#${id}`);
  const correlationInput = get('rho');
  const weightInput = get('weight');
  const plot = get('portfolio-plot');
  const sigma1 = .15, sigma2 = .20;
  const percent = (value, decimals = 0) => `${(value * 100).toFixed(decimals)}%`;
  const xCoord = value => 48 + (value / .25) * 390;
  const yCoord = value => 211 - ((value - .08) / .08) * 175;
  const ticks = [0, .05, .10, .15, .20, .25].map(value => {
    const x = xCoord(value);
    return `<text x="${x}" y="231" text-anchor="middle">${percent(value)}</text>`;
  }).concat([.08, .10, .12, .14, .16].map(value => {
    const y = yCoord(value);
    return `<path d="M48 ${y}H438" stroke="#e5edec"/><text x="40" y="${y+4}" text-anchor="end">${percent(value)}</text>`;
  })).join('');

  function drawLab() {
    const rho = Number(correlationInput.value) / 100;
    const weight = Number(weightInput.value) / 100;
    const covariance = rho * sigma1 * sigma2;
    const risk = w => {
      const variance = (w * sigma1) ** 2 + ((1-w) * sigma2) ** 2 + 2*w*(1-w)*covariance;
      return Math.sqrt(Math.max(0, variance));
    };
    const mean = w => .10*w + .14*(1-w);
    const path = (start, end) => Array.from({length: 101}, (_, index) => {
      const w = start + (end-start) * index / 100;
      return `${index ? 'L' : 'M'}${xCoord(risk(w)).toFixed(1)} ${yCoord(mean(w)).toFixed(1)}`;
    }).join(' ');
    const spreadVariance = sigma1**2 + sigma2**2 - 2*covariance;
    const gmv = Math.max(0, Math.min(1, (sigma2**2 - covariance) / spreadVariance));
    // Asset 1 has the lower mean, so increasing its weight past the GMV point is inefficient.
    const riskNow = risk(weight);
    get('rho-value').textContent = rho.toFixed(2);
    get('weight-value').textContent = percent(weight);
    correlationInput.setAttribute('aria-valuetext', rho.toFixed(2));
    weightInput.setAttribute('aria-valuetext', percent(weight));
    get('lab-mean').textContent = `선택 기대수익률 ${percent(mean(weight), 2)}`;
    get('lab-risk').textContent = `선택 표준편차 ${percent(riskNow, 2)}`;
    get('lab-gmv').textContent = `최소 표준편차 ${percent(risk(gmv), 2)} · 자산 1 ${percent(gmv, 1)}`;
    plot.innerHTML = `<g fill="#475e63" font-size="13">${ticks}<text x="48" y="22">기대수익률</text><text x="438" y="249" text-anchor="end">표준편차</text></g>
      <path d="M48 36V211H438" fill="none" stroke="#a9bcbc" stroke-width="1.5"/>
      <path data-branch="efficient" d="${path(0, gmv)}" fill="none" stroke="#146d70" stroke-width="3"/>
      <path data-branch="dominated" d="${gmv === 1 ? '' : path(gmv, 1)}" fill="none" stroke="#72848a" stroke-width="2" stroke-dasharray="5 5"/>
      <circle data-point="minimum" cx="${xCoord(risk(gmv))}" cy="${yCoord(mean(gmv))}" r="5" fill="#17243a"/>
      <circle data-point="selected" cx="${xCoord(riskNow)}" cy="${yCoord(mean(weight))}" r="8" fill="none" stroke="#a75b20" stroke-width="2.5"/>`;
  }
  correlationInput.addEventListener('input', drawLab);
  weightInput.addEventListener('input', drawLab);
  drawLab();
}
