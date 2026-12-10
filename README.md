# 주식, 채권, 파생금융상품 1: 이론

투자와 금융자산에서 기업가치 평가까지 174개의 슬라이드 순서로 읽는 한국어 학습 사이트입니다. 각 슬라이드는 화면 자료와 해설을 나란히 제시하며, 수식은 가정에서 계산과 경제학적 해석까지 이어집니다.

## 읽는 순서

1. **투자의 구조** — 실물·금융자산, 주식·채권·파생상품, 투자관리 과정.
2. **불확실성의 측정** — 보유기간 수익률, 모멘트, 표본 추정, VaR, 공분산.
3. **분산과 최적화** — 자본배분선, 샤프비율, 최소분산과 접점 포트폴리오.
4. **여러 자산의 평균·분산 분석** — 공분산행렬, 효율적 프런티어, GMVP, two-fund separation, 접점 포트폴리오.
5. **시장균형과 가격결정** — 접점의 시장청산, CAPM, beta, 체계적 위험, CML과 SML.
6. **균형수익률과 성과평가** — Black–Litterman 평균 추정, 투자 견해, 추적오차와 성과지표.
7. **기업가치 평가** — 합병가액, 비교기업과 과거 거래의 배수, ROE 조정과 검증 가중치, Gordon 성장모형과 성장기회.

웹 가이드는 일곱 장에 걸쳐 슬라이드 이미지와 해설을 순서대로 제시합니다. 검색으로 개념을 찾고, 이미지를 확대하고, 상관계수를 바꾸며 포트폴리오의 위험을 탐색할 수 있습니다. 본문을 확장하는 유도와 사례만 선택적으로 펼쳐 읽습니다.

[기말고사 대비](https://gohyunsu.github.io/investment-theory/exam.html)에는 기출 유형 5문항, 과제 응용 10문항, 단원별 연습 30문항이 있습니다. 범위와 유형을 고를 수 있고, 100점 모의고사에는 8문항이 포함됩니다. 풀이의 관련 슬라이드에서 개념을 다시 확인할 수 있습니다.

[기출 풀이 다시보기](https://gohyunsu.github.io/investment-theory/solution-videos.html)는 기말고사 대비 페이지에서 별도 창으로 열립니다. 시간대별 발화 전사와 조판한 판서를 함께 읽고, 관련 강의와 기출 유형 연습으로 이동할 수 있습니다.

## 핵심 계산

- 보유기간 수익률: $R_t=(P_t-P_{t-1}+D_t)/P_{t-1}$.
- 두 자산 분산: $\sigma_p^2=w^2\sigma_1^2+(1-w)^2\sigma_2^2+2w(1-w)\sigma_{12}$.
- 최소분산 비중: $w_G=(\sigma_2^2-\sigma_{12})/(\sigma_1^2+\sigma_2^2-2\sigma_{12})$.
- 접점 비중: $\mathbf w_T=\Omega^{-1}(\boldsymbol\mu-r_f\mathbf1)/(\mathbf1^\top\Omega^{-1}(\boldsymbol\mu-r_f\mathbf1))$.
- CAPM: $E[R_i]=r_f+\beta_i(E[R_M]-r_f)$, $\beta_i=\operatorname{Cov}(R_i,R_M)/\operatorname{Var}(R_M)$.
- 균형 기대수익률: $\boldsymbol\pi=r_f\mathbf1+\delta\Omega\mathbf w_M$.
- 가격배수: $P/B=(P/E)\times(EPS/BPS)$.

## 프로젝트 구성

| 경로 | 역할 |
| --- | --- |
| `content/01-intro.md` 등 | 7개 장, 174개 슬라이드의 본문 |
| `content/deep-dives.md` | 핵심 유도·조건·직관을 보충하는 해설 |
| `content/questions-cases.md` | 개념을 적용하는 수치·상황 사례 |
| `content/supplements.md` | 필요한 곳의 심화 설명 |
| `content/final-practice.md` | 기말 연습문제·풀이·채점 기준 |
| `content/solution-videos.md`, `content/solution-transcripts.json` | 시간대별 판서·해설과 발화 전사 |
| `assets/slides/` | 장면별 웹 이미지 |
| `tools/build.py` | 단일 원고에서 사이트 데이터와 페이지 생성 |
| `index.html`, `lecture/` | 목차형 첫 화면과 7개 장별 학습 페이지 |
| `exam.html` | 문제은행과 모의고사 페이지 |
| `solution-videos.html`, `solution-replay.js` | 판서와 발화를 나란히 읽는 다시보기 |
| `app.js`, `style.css` | 검색·슬라이드 확대·반응형 화면 |
| `docs/` | 계산 검증과 편집 구조 |

`python tools/build.py`로 사이트 데이터와 페이지를 다시 생성할 수 있습니다. 새 슬라이드는 `python tools/render_slides.py <로컬 PDF 디렉터리> <장 slug>`로 웹 이미지로 변환합니다. 수업 자료 PDF는 저장소와 공개 패키지에 포함하지 않습니다. 사이트는 정적 파일이므로 로컬에서는 `python -m http.server 8123`으로 확인할 수 있습니다.

## 더 읽을 자료

- [SEC Investor.gov — 자산배분과 분산투자](https://www.investor.gov/introduction-investing/getting-started/asset-allocation)
- [SEC Investor.gov — 투자 위험](https://www.investor.gov/introduction-investing/investing-basics/what-risk)
- [미국 재무부 — 국채 가격과 금리](https://www.treasurydirect.gov/marketable-securities/understanding-pricing/)
- [미국 재무부 — 물가연동국채](https://www.treasurydirect.gov/marketable-securities/tips/)
- [SEC Investor.gov — 인덱스펀드의 비용과 추적오차](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-26)
- [FINRA — 증거금 거래](https://www.finra.org/investors/investing/investment-products/stocks)
- [한국거래소 — 코스피200 선물](https://global.krx.co.kr/contents/GLB/02/0201/0201040201/GLB0201040201.jsp)
- [Harry Markowitz, *Portfolio Selection* (1952)](https://doi.org/10.1111/j.1540-6261.1952.tb01525.x)
- [Robert C. Merton, *An Analytic Derivation of the Efficient Portfolio Frontier* (1972)](https://dspace.mit.edu/entities/publication/19e0da6f-0f19-4ec2-930d-8c53e8ddbb29)
- [미국 연방준비제도 — 위험 프리미엄](https://www.federalreserve.gov/publications/may-2021-asset-valuations.htm)
- [William F. Sharpe, *Capital Asset Prices* (1964)](https://doi.org/10.1111/j.1540-6261.1964.tb02865.x)
- [Eugene F. Fama and Kenneth R. French, *The Cross-Section of Expected Stock Returns* (1992)](https://doi.org/10.1111/j.1540-6261.1992.tb04398.x)
