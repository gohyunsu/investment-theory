## 1. 여러 위험자산으로 넓히는 평균·분산 분석

두 자산에서는 첫째 비중 $w$를 정하면 둘째가 $1-w$로 정해졌다. 같은 예산 제약에서 자산이 $n$개면 독립적으로 정할 수 있는 비중은 $n-1$개다.

[두 자산의 분산식](03.html#s09)에 있던 공분산 교차항은 자산이 늘수록 많아진다. 각 쌍의 공분산을 행렬에 담으면, 한 자산의 비중을 바꿨을 때 나머지 자산과 함께 움직이는 효과까지 한꺼번에 계산할 수 있다.

## 2. 평균·분산 선택의 질문을 먼저 고정하기

기대수익률과 공분산이 주어지고 공매도가 가능하다고 가정한다. 목표수익률마다 그 목표를 만족하는 조합 중 분산이 가장 작은 것을 고르면 **최소분산 경계**를 얻는다. 같은 위험을 지닌 두 경계점 중 기대수익률이 높은 점들을 모으면 **효율적 프런티어**가 된다.

## 3. 네 단계로 읽는 계산 지도

[목표별 최소분산 비중](#s08)을 모으면 [최소분산 경계](#s09)가 된다. 그중 가장 왼쪽에는 [글로벌 최소분산 포트폴리오](#s10)가 있다. 무위험자산을 추가하면 그 점보다 변동성이 크더라도 무위험금리 대비 보상이 큰 [접점](#s12)을 고를 수 있다.

## 4. 벡터·전치·내적을 수익률에 연결하기

기대수익률 $\boldsymbol\mu=(\mu_1,\ldots,\mu_n)^\top$와 비중 $\mathbf w=(w_1,\ldots,w_n)^\top$을 열벡터로 적는다. 비중 벡터를 전치한 $\mathbf w^\top$는 행이므로, 열벡터와 곱하면 각 비중과 수익률을 곱해 더한 숫자 하나가 나온다.

$$
\mu_p=\mathbf w^\top\boldsymbol\mu=\sum_{i=1}^n w_i\mu_i.
$$

$$
\mathbf 1^\top\mathbf w=\sum_{i=1}^n w_i=1.
$$

예를 들어 $\mathbf w=(.5,.3,.2)^\top$와 $\boldsymbol\mu=(.08,.12,.16)^\top$이면 $\mu_p=.5(.08)+.3(.12)+.2(.16)=.108$이다. 다른 비중을 고정할 때의 편미분을 모으면 $\nabla_{\mathbf w}(\mathbf w^\top\boldsymbol\mu)=\boldsymbol\mu$다.

예산을 유지하려면 한 자산을 더 담는 만큼 다른 자산을 줄인다. $i$번째 성분만 1인 단위벡터를 $\mathbf u_i$라 하면, 자산 $j$에서 $i$로 $\varepsilon$만큼 옮기는 변화는 $\Delta\mathbf w=\varepsilon(\mathbf u_i-\mathbf u_j)$다. 기대수익률은 정확히 $\varepsilon(\mu_i-\mu_j)$만큼 바뀐다.

## 5. 공분산행렬과 이차형식의 뜻

수익률 공분산행렬 $\Omega$의 대각에는 각 자산의 분산 $\sigma_i^2$, 나머지에는 $\sigma_{ij}=\operatorname{Cov}(R_i,R_j)$가 들어간다. 두 자산의 순서를 바꿔도 공분산이 같으므로 $\Omega$는 대칭이다. 세 자산의 분산을 행렬과 성분으로 각각 쓰면 다음과 같다.

$$
\sigma_p^2=\mathbf w^\top\Omega\mathbf w.
$$

$$
\begin{aligned}
\sigma_p^2&=\sum_{i=1}^3w_i^2\sigma_i^2+2w_1w_2\sigma_{12}\\
&\quad+2w_1w_3\sigma_{13}+2w_2w_3\sigma_{23}.
\end{aligned}
$$

비중을 $\Delta\mathbf w$만큼 바꿔 분산식을 전개하면 변화량은 $2\Delta\mathbf w^\top\Omega\mathbf w+\Delta\mathbf w^\top\Omega\Delta\mathbf w$다. 작은 변화에서 첫 항이 남으므로 분산의 기울기는 $2\Omega\mathbf w$다. 그 $i$번째 성분의 절반은 $\sum_jw_j\sigma_{ij}=\operatorname{Cov}(R_i,R_p)$다. 종목을 조금 더 담을 때 생기는 위험은 **이미 담은 자산과의 공변동**에 달려 있다.

공분산행렬은 분산을 음수로 만들 수 없다는 성질도 갖는다. 수익률 벡터를 $\mathbf R=(R_1,\ldots,R_n)^\top$, 평균을 $\boldsymbol\mu=E[\mathbf R]$라 하면 정의상 $\Omega=E[(\mathbf R-\boldsymbol\mu)(\mathbf R-\boldsymbol\mu)^\top]$이다. 이를 대입하면 임의의 $\mathbf a$에 대해 $\mathbf a^\top\Omega\mathbf a=E[(\mathbf a^\top(\mathbf R-\boldsymbol\mu))^2]\ge0$이다. 오른쪽이 제곱의 기대값이기 때문이다.

$\mathbf a\ne0$인 모든 조합에서 분산이 양수면 $\Omega$를 **양의 정부호**라고 한다. 두 주식의 수익률이 항상 같다면 하나를 사고 다른 하나를 같은 금액 공매도했을 때 분산이 0이므로 이 조건을 만족하지 않는다. 뒤에서 $\Omega^{-1}$를 사용해 최적 비중을 유도할 때는 양의 정부호를 가정한다.

## 6. 세 위험자산의 평균과 분산을 직접 계산하기

기대수익률이 $(.08,.12,.16)$인 세 자산을 $(.5,.3,.2)$로 보유하면 기대수익률은 10.8%다. 위험 쪽에는 각 표준편차 10%·15%·20%에 더해 공분산 $\sigma_{12}=.003$, $\sigma_{13}=.002$, $\sigma_{23}=.009$가 들어간다.

$$
\begin{aligned}
\sigma_p^2={}&(.5)^2(.10)^2+(.3)^2(.15)^2\\
&+(.2)^2(.20)^2\\
&+2(.5)(.3)(.003)+2(.5)(.2)(.002)\\
&+2(.3)(.2)(.009)\\
={}&.008505,\qquad \sigma_p\simeq9.22\%.
\end{aligned}
$$

변동성이 가장 작은 자산도 10%지만, 이 포트폴리오는 약 9.22%다. 공분산이 모두 양수여도 각 자산이 완전히 같은 비율로 움직이지 않으면, 변동성이 가장 낮은 단일 자산보다 덜 흔들리는 조합이 나올 수 있다.

## 7. 자산이 늘면 투자기회집합이 어떻게 달라지나

자산이 둘이면 비중 하나로 기회집합의 한 곡선을 따라 움직인다. 셋부터는 같은 목표수익률을 유지하면서도 자산 사이의 비중을 바꿀 수 있다. 그 가운데 포트폴리오의 표준편차가 가장 작은 조합이 목표별 경계가 된다.

새 자산의 비중을 0으로 둘 수 있으면 이전 조합도 여전히 가능하다. 따라서 같은 목표수익률에서 달성 가능한 최소 위험은 새 자산을 추가할 때 높아지지 않는다. 공매도 제약을 바꾸면 비교하는 기회집합도 달라진다.

## 8. 무위험자산이 없을 때 목표수익률별 최소분산 해

공매도가 가능하고 $\Omega$가 양의 정부호이며 기대수익률이 모두 같지는 않다고 하자. 총비중 $\mathbf1^\top\mathbf w=1$과 목표 평균 $\boldsymbol\mu^\top\mathbf w=m$을 만족하는 조합 중 $\tfrac12\mathbf w^\top\Omega\mathbf w$를 최소화한다. 평균 제약의 승수를 $\eta$, 예산 제약의 승수를 $\lambda$로 둔다.

$$
\begin{aligned}
L&=\tfrac12\mathbf w^\top\Omega\mathbf w
+\eta(m-\boldsymbol\mu^\top\mathbf w)\\
&\quad+\lambda(1-\mathbf 1^\top\mathbf w).
\end{aligned}
$$

비중에 대한 일계조건 $\Omega\mathbf w=\eta\boldsymbol\mu+\lambda\mathbf1$을 풀면 $\mathbf w=\Omega^{-1}(\eta\boldsymbol\mu+\lambda\mathbf1)$이다. 이 비중을 **두 제약식**에 대입하고 $A=\mathbf1^\top\Omega^{-1}\mathbf1$, $B=\boldsymbol\mu^\top\Omega^{-1}\mathbf1$, $C=\boldsymbol\mu^\top\Omega^{-1}\boldsymbol\mu$라 쓰면

$$
\begin{pmatrix}C&B\\B&A\end{pmatrix}
\begin{pmatrix}\eta\\\lambda\end{pmatrix}
=\begin{pmatrix}m\\1\end{pmatrix}.
$$

첫째 식의 $A$배에서 둘째 식의 $B$배를 빼면 $\lambda$가 사라진다. 둘째 식의 $C$배에서 첫째 식의 $B$배를 빼면 $\eta$가 사라진다.

$$
\Delta=AC-B^2,\quad
\eta=\frac{Am-B}{\Delta},\quad
\lambda=\frac{C-Bm}{\Delta}.
$$

앞의 가정에서 $\Delta>0$이므로 두 승수가 정해진다. 목적함수는 엄격히 볼록하고 제약식은 선형이라 이 비중이 유일한 전역 최소다. $\Delta>0$인 이유와 전역 최소의 직접 증명은 펼쳐 볼 수 있다.

일계조건의 $i$번째 성분은 $\operatorname{Cov}(R_i,R_p)=\eta\mu_i+\lambda$다. 두 자산의 식을 빼면 예산 제약의 공통 승수 $\lambda$가 사라진다.

$$
\operatorname{Cov}(R_i,R_p)-\operatorname{Cov}(R_j,R_p)
=\eta(\mu_i-\mu_j).
$$

자산 $j$에서 $i$로 조금 옮기면 기대수익은 $\mu_i-\mu_j$에, 분산의 절반은 두 공분산의 차이에 비례해 변한다. $\eta$는 기대수익률이 다른 두 종목을 고를 때 그 변화율의 비다. [경계의 분산](#s09)을 미분하면 이 값이 최적 목적함수의 한계변화 $d[\tfrac12v(m)]/dm$와 같음을 확인할 수 있다.

## 9. 평균·분산 경계의 방정식을 끝까지 유도하기

최적 조건 $\Omega\mathbf w=\eta\boldsymbol\mu+\lambda\mathbf1$에 왼쪽에서 $\mathbf w^\top$를 곱하면 분산 $v(m)=\eta m+\lambda$가 된다. 이때 $\mathbf w^\top\boldsymbol\mu=m$, $\mathbf w^\top\mathbf1=1$이다. 승수를 대입해 완전제곱한다.

$$
\begin{aligned}
v(m)&=\frac{Am^2-2Bm+C}{\Delta}\\
&=\frac1A+\frac{A}{\Delta}\left(m-\frac BA\right)^2.
\end{aligned}
$$

완전제곱에서 남은 상수항은 $(C-B^2/A)/\Delta=1/A$다. 따라서 가장 작은 분산은 $\sigma_G^2=1/A$이고 그때의 평균은 $\mu_G=B/A$다. 목표가 $\mu_G$에서 멀어지는 거리의 제곱에 비례해 분산이 늘어난다. $v'(m)=2A(m-\mu_G)/\Delta=2\eta$이므로 목표 평균 제약의 승수는 최소분산의 절반이 얼마나 빠르게 바뀌는지 나타낸다.

$$
\frac{\sigma_p^2}{\sigma_G^2}
-\frac{(m-\mu_G)^2}{\Delta/A^2}=1
$$

분산을 가로축에 놓으면 포물선, 표준편차를 가로축에 놓으면 쌍곡선 형태다. $m=\mu_G+d$와 $m=\mu_G-d$는 위험이 같으므로 효율적 가지는 $m\ge\mu_G$이다. 모든 자산의 기대수익률이 같아 $\Delta=0$이면 다른 목표 평균을 선택할 수 없다.

## 10. 글로벌 최소분산 포트폴리오를 찾기

앞의 완전제곱식에서 분산은 $m=B/A$일 때 가장 작다. 따라서 GMVP의 기대수익률은 $\mu_G=B/A$, 분산은 $\sigma_G^2=1/A$다. 이 평균을 승수식에 넣으면 $\eta=0$, $\lambda=1/A$가 되고 비중도 구할 수 있다.

$$
\mathbf w_G=\frac{\Omega^{-1}\mathbf1}{\mathbf1^\top\Omega^{-1}\mathbf1},
\qquad \mathbf1^\top\mathbf w_G=1.
$$

GMVP 비중은 주어진 공분산행렬만으로 결정된다. 기대수익률 벡터 $\boldsymbol\mu$는 이 포트폴리오의 평균 $B/A$를 평가하고 효율적 가지의 다른 점을 선택할 때 필요하다. 공매도 금지 제약이 있다면 음의 비중이 나온 경우 제약을 포함해 다시 최적화한다.

이 비중에서는 각 자산과 포트폴리오의 공분산이 모두 같다. 그래서 한 자산을 조금 팔고 다른 자산을 더 사도 분산을 1차적으로 줄일 수 없다. 아래 증명에서는 어떤 규모의 재배분에도 분산이 더 낮아지지 않음을 확인한다.

## 11. 두 포트폴리오로 경계 전체를 만드는 이유

[두 제약에서 구한 승수](#s08)를 비중식에 넣고 $m$에 관한 항을 모으면

$$
\mathbf w(m)=\frac{\Omega^{-1}}{\Delta}
\bigl[(A\boldsymbol\mu-B\mathbf1)m+C\mathbf1-B\boldsymbol\mu\bigr].
$$

비중식은 $m$의 일차함수다. $m=\mu_G$일 때 비중이 $\mathbf w_G$이므로, 이를 기준점으로 삼아 $\mathbf w(m)=\mathbf w_G+(m-\mu_G)\mathbf h$라 쓸 수 있다. 기울기 벡터 $\mathbf h=\Omega^{-1}(A\boldsymbol\mu-B\mathbf1)/\Delta$는 목표 평균을 높일 때 각 자산의 비중을 얼마나 바꿔야 하는지 알려 준다. 이 변화가 비중 합계와 기대수익에 미치는 영향을 계산하면

$$
\mathbf1^\top\mathbf h=\frac{AB-BA}{\Delta}=0,
\qquad
\boldsymbol\mu^\top\mathbf h=\frac{AC-B^2}{\Delta}=1.
$$

$\mathbf h$는 추가 자금 없이 일부 자산을 팔아 다른 자산을 사는 조정 방향이다. 비중을 $d\mathbf h$만큼 바꾸면 총투자액을 유지하면서 목표수익률이 $d$만큼 오른다. 이 선형 관계를 이용하면 목표수익률이 $m_a,m_b$인 경계 포트폴리오 두 개로 다른 목표도 만들 수 있다.

$$
\begin{aligned}
\mathbf w(m)&=t\mathbf w(m_a)+(1-t)\mathbf w(m_b),\\
t&=\frac{m_b-m}{m_b-m_a}.
\end{aligned}
$$

$t m_a+(1-t)m_b=m$이므로 이 결합은 비중 합계 1과 목표 평균 $m$을 모두 만족한다. 또한 $\mathbf w(m)$이 $m$의 일차함수이므로 결합한 비중 자체가 최소분산 해다. 서로 다른 두 **경계 포트폴리오**로 경계의 나머지 점을 만드는 성질을 **two-fund separation**이라고 한다. $m$이 두 기준 평균의 범위를 벗어나면 계수 하나가 음수가 되어 해당 기준 포트폴리오를 공매도해야 한다.

## 12. 접선이 생기는 조건

[자본배분선](03.html#s19)의 기울기 $S_P=(\mu_P-r_f)/\sigma_P$를 가장 크게 하는 위험자산 조합을 찾는다. 양의 기대 초과수익을 목표로 한다면 같은 평균에서 분산이 작은 조합일수록 기울기가 크다. 따라서 여러 위험자산의 후보를 [최소분산 경계](#s09)로 좁혀 접점을 찾을 수 있다.

위험자산 경계의 [분산 함수](#s09) $v(m)$를 사용하면 $S(m)=(m-r_f)/\sqrt{v(m)}$다. 미분하고 $v'(m)=2(Am-B)/\Delta$를 넣으면 분자의 $m^2$ 항이 소거된다.

$$
\begin{aligned}
S'(m)&=\frac{v(m)-\tfrac12(m-r_f)v'(m)}{v(m)^{3/2}}\\
&=\frac{C-Br_f-d_f m}{\Delta\,v(m)^{3/2}},\qquad d_f=B-Ar_f.
\end{aligned}
$$

두 번째 줄의 분자는 $(Am^2-2Bm+C)-(m-r_f)(Am-B)$를 정리한 값이다. $d_f>0$이면 분자가 $m$에 따라 감소하므로 아래 점에서 도함수가 양수에서 음수로 바뀐다.

$$
m_T=\frac{C-Br_f}{d_f},\qquad
m_T-\mu_G=\frac{\Delta}{A d_f}>0.
$$

$d_f>0$은 무위험금리가 GMVP의 평균보다 낮다는 뜻이다. 이 조건에서 접점은 효율적 가지 위에 있다. 그 점에서는 $2v=(m-r_f)v'$이므로 $d\sigma/dm=\sigma/(m-r_f)$다. 초과수익을 한 단위 더 얻는 데 필요한 위험과 지금까지 초과수익 한 단위당 부담한 위험이 같다. [금리가 더 높은 경우](#s14)에는 계좌의 위험자산 매수와 공매도를 직접 살펴야 한다.

## 13. 접점을 찾는 첫 단계: 초과수익의 위험 최소화

무위험 수익률 $r_f$와 공분산 $\Omega$를 주고 차입·공매도를 허용하자. 위험자산의 초과 기대수익은 $\mathbf e=\boldsymbol\mu-r_f\mathbf1$이다. 위험자산 비중 $\mathbf z$로 목표 $e_c=\mathbf e^\top\mathbf z$를 달성하면서 분산을 최소화한다. 위험자산에 쓰고 남은 돈은 무위험자산에 들어가므로 $\mathbf z$의 합을 1로 묶지 않는다.

$$
\begin{aligned}
L&=\tfrac12\mathbf z^\top\Omega\mathbf z
+\theta(e_c-\mathbf e^\top\mathbf z),\\
\nabla_{\mathbf z}L&=\Omega\mathbf z-\theta\mathbf e=\mathbf0.
\end{aligned}
$$

따라서 $\mathbf z=\theta\Omega^{-1}\mathbf e$다. 목표 제약에 대입해 $H=\mathbf e^\top\Omega^{-1}\mathbf e$라 쓰면 $\theta=e_c/H$를 얻는다. $\Omega$가 양의 정부호이고 $\mathbf e\ne\mathbf0$이면 $H>0$이며 목적함수가 엄격히 볼록해 해가 유일하다.

최적 비중 $\mathbf z^*(e_c)$를 분산식에 넣어, 같은 방향으로 투자 규모를 늘리는 효과를 확인할 수 있다.

$$
\begin{aligned}
\mathbf z^*(e_c)&=\frac{e_c}{H}\Omega^{-1}\mathbf e,\\
\sigma_{\min}^2(e_c)&=\left(\frac{e_c}{H}\right)^2
\mathbf e^\top\Omega^{-1}\mathbf e=\frac{e_c^2}{H}.
\end{aligned}
$$

양의 목표 $e_c$를 두 배로 높이면 종목별 비중과 표준편차가 함께 두 배가 된다. 초과수익을 표준편차로 나눈 값은 $\sqrt H$로 같다. 따라서 임의의 계좌에서 $e_c\le\sqrt H\,\sigma_c$다. 등호는 전액 무위험자산에 두거나 최적 방향으로 위험을 부담할 때 성립한다.

## 14. 둘째 단계: 위험자산 내부 비중을 1로 정규화하기

앞의 해는 전체 계좌 기준의 위험자산 비중이다. 위험자산 내부에서 합이 1인 비중으로 쓰려면, $\Omega^{-1}\mathbf e$를 성분의 합 $d_f=\mathbf1^\top\Omega^{-1}\mathbf e=B-Ar_f$로 나눈다.

$$
\mathbf w_T=\frac{\Omega^{-1}\mathbf e}{d_f}\qquad(d_f>0).
$$

$d_f>0$일 때는 양의 방향이 유지되어 $\mathbf w_T$가 접점이다. 계좌의 $y$를 접점에 넣으면 위험자산 비중은 $\mathbf z=y\mathbf w_T$, 무위험 비중은 $1-y$다.

$d_f=0$이면 최적 방향은 매수와 공매도 금액이 같은 거래다. $d_f<0$이면 양의 목표를 달성하는 계좌는 위험자산을 순공매도하고 그 대금까지 무위험자산에 넣는다. 두 경우 모두 [계좌의 해](#s13)는 있고, 최대 Sharpe 비율을 달성하는 방향을 순투자금 1인 접점으로 표현할 수 없을 뿐이다.

## 15. 두 위험자산 공식과 같은 답인지 검산하기

두 자산에서 $\mathbf e=(e_1,e_2)^\top$, $\Omega=\begin{pmatrix}\sigma_1^2&\sigma_{12}\\\sigma_{12}&\sigma_2^2\end{pmatrix}$다. 역행렬을 곱하면 두 성분에 공통으로 행렬식 $\sigma_1^2\sigma_2^2-\sigma_{12}^2$의 역수가 붙는다. 공통분모를 빼고 적은 성분은 다음과 같다.

$$
\begin{aligned}
q_1&=\sigma_2^2e_1-\sigma_{12}e_2,\\
q_2&=\sigma_1^2e_2-\sigma_{12}e_1.
\end{aligned}
$$

합계로 다시 나눌 때 공통분모가 약분된다.

$$
w_{T,1}=\frac{q_1}{q_1+q_2},\qquad
w_{T,2}=\frac{q_2}{q_1+q_2}.
$$

평균 $(.10,.14)$, $r_f=.05$, 표준편차 $.15,.20$, 상관 $.20$이면 공분산 $.006$, 초과수익 $.05,.09$가 들어간다. $q_1=.00146$, $q_1+q_2=.003185$이므로 비중은 약 45.84%와 54.16%다. 같은 조건에서 [두 자산의 샤프비율을 직접 미분한 답](03.html#s21)과 일치한다.

## 16. 두 프런티어를 한 그림에서 비교하기

분홍 곡선은 위험자산만으로 만든 프런티어다. 노란 선은 무위험점에서 접점 $T$(그림의 $P$)를 지난다. 이 그림은 접점이 존재하는 경우($r_f<\mu_G$)다. 같은 금리에 차입·대출할 수 있고 공매도 제약이 없으면, [계좌의 최소분산 해](#s13)가 임의의 위험자산 비중 $\mathbf z$에 대해 $\mathbf e^\top\mathbf z\le S_T\sqrt{\mathbf z^\top\Omega\mathbf z}$라는 상한을 준다.

$$
\mu_c=r_f+\mathbf e^\top\mathbf z\le r_f+S_T\sigma_c.
$$

$\mathbf z=y\mathbf w_T$, $y\ge0$에서 등호가 성립한다. 그래서 표준편차를 고정하고 세로로 비교하면 노란 선의 기대수익률이 가장 높다. 접점 오른쪽은 $y>1$인 차입 구간이다. 차입금리가 오르거나 한도가 생기면 도달할 수 있는 조합이 달라진다.

## 17. 평균·분산 선택에서 CAPM으로 넘어가기

개별 투자자는 기대수익률 $\boldsymbol\mu$와 공분산 $\Omega$를 주어진 값으로 보고 비중을 고른다. [시장균형](05.html#s15)에서는 이렇게 정한 수요를 합쳐 발행 주식 전체를 사들일 수 있어야 한다. 이 조건을 더하면 관측한 시가총액 비중에서 출발해 **그 보유량을 뒷받침하는 기대수익률**을 구할 수 있다.
