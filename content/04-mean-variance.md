## 1. 여러 위험자산으로 넓히는 평균·분산 분석

두 자산에서는 첫째 비중 $w$를 정하면 둘째가 $1-w$로 정해졌다. 같은 예산 제약에서 자산이 $n$개면 독립적으로 정할 수 있는 비중은 $n-1$개다.

[두 자산의 분산식](03.html#s09)에 있던 공분산 교차항은 자산이 늘수록 많아진다. 각 쌍의 공분산을 행렬에 담으면, 한 자산의 비중을 바꿨을 때 나머지 자산과 함께 움직이는 효과까지 한꺼번에 계산할 수 있다.

## 2. 평균·분산 선택의 질문을 먼저 고정하기

기대수익률과 공분산이 주어지고 공매도가 가능하다고 가정한다. 목표 기대수익률을 하나 정한 뒤 그 목표를 만족하는 조합 가운데 분산이 가장 작은 것을 찾는다. 목표를 바꾸면서 이 계산을 반복하면 **최소분산 경계**가 된다.

같은 위험에서 두 조합을 고를 수 있다면 기대수익률이 높은 조합이 유리하다. 그래서 최소분산점을 기준으로 위쪽 가지가 효율적이다.

## 3. 네 단계로 읽는 계산 지도

먼저 목표수익률 $m$마다 위험이 가장 작은 비중을 구한다. 목표를 하나씩 바꿔 그린 경계에서 **위험만 최소화**하면 글로벌 최소분산 포트폴리오(GMVP)를 얻는다.

무위험자산까지 쓸 수 있다면 질문이 바뀐다. 이제는 경계의 어느 조합이 **위험 한 단위당 가장 큰 기대 초과수익**을 주는지 비교한다. 그 답이 접점 포트폴리오다.

## 4. 벡터·전치·내적을 수익률에 연결하기

기대수익률 $\boldsymbol\mu=(\mu_1,\ldots,\mu_n)^\top$와 비중 $\mathbf w=(w_1,\ldots,w_n)^\top$을 열벡터로 적는다. 비중 벡터를 전치한 $\mathbf w^\top$는 행이므로, 열벡터와 곱하면 각 비중과 수익률을 곱해 더한 숫자 하나가 나온다.

$$
\mu_p=\mathbf w^\top\boldsymbol\mu=\sum_{i=1}^n w_i\mu_i.
$$

$$
\mathbf 1^\top\mathbf w=\sum_{i=1}^n w_i=1.
$$

예를 들어 $\mathbf w=(.5,.3,.2)^\top$와 $\boldsymbol\mu=(.08,.12,.16)^\top$이면 $\mu_p=.5(.08)+.3(.12)+.2(.16)=.108$이다. 다른 비중을 고정할 때의 편미분을 모으면 $\nabla_{\mathbf w}(\mathbf w^\top\boldsymbol\mu)=\boldsymbol\mu$다.

예산을 유지하려면 한 자산을 더 담는 만큼 다른 자산을 줄인다. $i$번째 성분만 1인 벡터를 $\mathbf e_i$라 하면, 자산 $j$에서 $i$로 $\varepsilon$만큼 옮기는 변화는 $\Delta\mathbf w=\varepsilon(\mathbf e_i-\mathbf e_j)$다. 기대수익의 변화는 정확히 $\Delta\mu_p=\varepsilon(\mu_i-\mu_j)$다.

## 5. 공분산행렬과 이차형식의 뜻

앞 장에서 $\Sigma$로 쓴 공분산행렬을 여기서는 $\Omega$로 쓴다. 대각 원소에는 각 자산의 분산 $\sigma_i^2$, 그 밖에는 두 자산 사이의 공분산 $\sigma_{ij}=\operatorname{Cov}(R_i,R_j)$가 들어간다. $\sigma_{ij}=\sigma_{ji}$이므로 행렬은 대칭이다. 세 자산 포트폴리오의 분산을 행렬로 쓰고 성분별로 펼치면 다음과 같다.

$$
\sigma_p^2=\mathbf w^\top\Omega\mathbf w.
$$

$$
\begin{aligned}
\sigma_p^2&=\sum_{i=1}^3w_i^2\sigma_i^2+2w_1w_2\sigma_{12}\\
&\quad+2w_1w_3\sigma_{13}+2w_2w_3\sigma_{23}.
\end{aligned}
$$

수익률 편차를 $X_i=R_i-\mu_i$라 두면, 공분산 항은 $(w_1X_1+w_2X_2+w_3X_3)^2$를 펼칠 때 $X_iX_j$와 $X_jX_i$로 두 번 나온다. $\Omega\mathbf w$의 $i$번째 성분은 $\sum_jw_j\operatorname{Cov}(R_i,R_j)=\operatorname{Cov}(R_i,R_p)$다. 즉 자산 $i$가 포트폴리오 전체와 얼마나 함께 움직이는지를 나타낸다. 대칭행렬의 이차형식을 미분하면 $\nabla_{\mathbf w}(\mathbf w^\top\Omega\mathbf w)=(\Omega+\Omega^\top)\mathbf w=2\Omega\mathbf w$다. 최적화에서는 $\tfrac12\mathbf w^\top\Omega\mathbf w$를 쓰면 미분 결과가 $\Omega\mathbf w$로 간결해진다.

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

목표 기대수익률을 $m$이라고 하자. 총비중 $\mathbf 1^\top\mathbf w=1$과 평균 $\boldsymbol\mu^\top\mathbf w=m$을 동시에 만족하면서 $\tfrac12\mathbf w^\top\Omega\mathbf w$를 최소화한다. 두 제약의 승수 $\lambda,\gamma$를 둔 라그랑지안은 다음과 같다.

$$
\begin{aligned}
L&=\tfrac12\mathbf w^\top\Omega\mathbf w
+\gamma(m-\boldsymbol\mu^\top\mathbf w)\\
&\quad+\lambda(1-\mathbf 1^\top\mathbf w).
\end{aligned}
$$

비중에 대한 일계조건은 $\Omega\mathbf w-\gamma\boldsymbol\mu-\lambda\mathbf1=0$이다. $\Omega$가 역행렬을 가지면 $\mathbf w=\Omega^{-1}(\gamma\boldsymbol\mu+\lambda\mathbf1)$을 얻는다. 아직 승수 $\gamma,\lambda$를 모르므로, 이 비중을 평균과 합계의 **두 제약식**에 다시 대입한다. 계산을 간결하게 쓰기 위해 $A=\mathbf1^\top\Omega^{-1}\mathbf1$, $B=\boldsymbol\mu^\top\Omega^{-1}\mathbf1$, $C=\boldsymbol\mu^\top\Omega^{-1}\boldsymbol\mu$라 두면

$$
\begin{pmatrix}C&B\\B&A\end{pmatrix}
\begin{pmatrix}\gamma\\\lambda\end{pmatrix}
=\begin{pmatrix}m\\1\end{pmatrix}.
$$

첫째 식에 $A$, 둘째 식에 $B$를 곱해 빼면 $(AC-B^2)\gamma=Am-B$다. 둘째 식에 $C$, 첫째 식에 $B$를 곱해 빼면 $(AC-B^2)\lambda=C-Bm$이다. 따라서

$$
\Delta=AC-B^2,\qquad
\gamma=\frac{Am-B}{\Delta}.
$$

$$
\lambda=\frac{C-Bm}{\Delta}
$$

를 얻는다. $A,B,C$는 행렬 곱의 결과를 세 숫자로 줄여 적은 것이다. 공분산행렬이 양의 정부호이고 자산들의 기대수익률이 모두 같지 않으면 $\Delta>0$이다. 따라서 평균 목표와 비중 합계라는 두 제약은 서로 독립적이다.

이로써 $\mathbf w(m)=\Omega^{-1}(\gamma\boldsymbol\mu+\lambda\mathbf1)$의 모든 계수가 정해졌다. $\Omega$가 양의 정부호이므로 목적함수는 엄격히 볼록하고, 두 제약을 만족하는 이 해가 **유일한 전역 최소해**다. 일계조건에서 이 결론이 왜 따르는지는 아래에서 비중의 변화를 직접 대입해 확인한다.

일계조건의 $i$번째 성분은 $\operatorname{Cov}(R_i,R_p)=\gamma\mu_i+\lambda$다. 두 자산의 식을 빼면 예산 제약의 공통 승수 $\lambda$가 사라진다.

$$
\operatorname{Cov}(R_i,R_p)-\operatorname{Cov}(R_j,R_p)
=\gamma(\mu_i-\mu_j).
$$

자산 $j$의 비중을 $\varepsilon$만큼 줄여 $i$로 옮기면 기대수익은 $\varepsilon(\mu_i-\mu_j)$만큼 변한다. 분산의 절반은 일차 근사에서 왼쪽의 공분산 차이에 $\varepsilon$을 곱한 만큼 변한다. 두 자산의 기대수익률이 다를 때, 위험 변화량을 수익률 변화량으로 나누면 $\gamma$다. 이 승수는 목표수익률을 높이는 데 드는 **한계 위험비용**이다. 효율적 가지에서는 $\gamma\ge0$이다.

## 9. 평균·분산 경계의 방정식을 끝까지 유도하기

목표 평균 $m$과 예산 제약을 만족하는 최적 비중에서는 $\Omega\mathbf w=\gamma\boldsymbol\mu+\lambda\mathbf1$이다. 양변에 $\mathbf w^\top$를 곱하면 $\sigma_p^2=\gamma\mathbf w^\top\boldsymbol\mu+\lambda\mathbf w^\top\mathbf1=\gamma m+\lambda$다. 승수를 넣고, $\Delta=AC-B^2>0$에서 평균에 관한 항을 완전제곱한다.

$$
\begin{aligned}
\sigma_p^2(m)&=\frac{Am^2-2Bm+C}{\Delta}\\
&=\frac1A+\frac{A}{\Delta}\left(m-\frac BA\right)^2.
\end{aligned}
$$

분자의 완전제곱은 $A(m-B/A)^2+(AC-B^2)/A$다. 상수항을 $\Delta$로 나누면 $1/A$가 남는다. 최저 분산은 $\sigma_G^2=1/A$, 그때 평균은 $\mu_G=B/A$다. 따라서 목표 평균을 최소분산점에서 멀리 잡을수록 필요한 분산이 거리의 제곱으로 늘어난다.

$$
\frac{\sigma_p^2}{\sigma_G^2}
-\frac{(m-\mu_G)^2}{\Delta/A^2}=1
$$

분산을 가로축에 놓으면 포물선, 표준편차를 가로축에 놓으면 쌍곡선 형태다. $m=\mu_G+d$와 $m=\mu_G-d$는 위험이 같으므로 효율적 가지는 $m\ge\mu_G$이다. 모든 자산의 기대수익률이 같아 $\Delta=0$이면 다른 목표 평균을 선택할 수 없다.

## 10. 글로벌 최소분산 포트폴리오를 찾기

앞의 완전제곱식에서 분산은 $m=B/A$일 때 가장 작다. 따라서 GMVP의 기대수익률은 $\mu_G=B/A$, 분산은 $\sigma_G^2=1/A$다. 이 평균을 승수식에 넣으면 $\gamma=0$, $\lambda=1/A$가 되고 비중도 구할 수 있다.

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

## 12. 무위험자산을 넣으면 생기는 접선

[자본배분선](03.html#s19)의 기울기 $S_P=(\mu_P-r_f)/\sigma_P$를 가장 크게 하는 위험자산 조합을 찾는다. 양의 기대 초과수익을 목표로 한다면 같은 평균에서 분산이 작은 조합일수록 기울기가 크다. 따라서 여러 위험자산의 후보를 [최소분산 경계](#s09)로 좁혀 접점을 찾을 수 있다.

위험자산의 경계를 분산 함수 $v(m)=(Am^2-2Bm+C)/\Delta$로 나타내면 $S(m)=(m-r_f)/\sqrt{v(m)}$다. 미분하면

$$
S'(m)=\frac{v(m)-\tfrac12(m-r_f)v'(m)}{v(m)^{3/2}}.
$$

내부 접점에서는 분자가 0이다. $v'(m)=2(Am-B)/\Delta$를 대입하고 양변에 $\Delta$를 곱하면

$$
Am^2-2Bm+C=(m-r_f)(Am-B).
$$

오른쪽을 전개하면 $Am^2-Bm-Ar_fm+Br_f$다. 양쪽의 $Am^2$를 없애고 $m$을 모으면 $(B-Ar_f)m=C-Br_f$이므로

$$
m_T=\frac{C-Br_f}{B-Ar_f}\qquad(B-Ar_f>0)
$$

를 얻는다. $B-Ar_f>0$은 $r_f<\mu_G=B/A$와 같다. 이 조건에서 도함수는

$$
S'(m)=\frac{C-Br_f-(B-Ar_f)m}{\Delta\,v(m)^{3/2}}
$$

이므로 $m_T$보다 낮은 평균에서는 양수, 높은 평균에서는 음수다. 샤프비율이 이 점까지 증가했다가 감소하므로 **최대점**임을 확인할 수 있다. 또한 $m_T-\mu_G=\Delta/[A(B-Ar_f)]>0$이므로 접점은 최소분산점보다 평균이 높은 효율적 가지에 있다.

접점 조건 $2v=(m-r_f)v'$를 $d\sigma/dm=\sigma/(m-r_f)$로 쓰면 의미가 드러난다. **초과수익을 한 단위 더 얻는 데 필요한 위험**과 **지금까지 초과수익 한 단위에 쓴 위험**이 같다. 접점을 넘으면 추가 수익에 드는 위험이 이 평균보다 커져 샤프비율이 낮아진다.

## 13. 접점을 찾는 첫 단계: 초과수익의 위험 최소화

무위험 수익률 $r_f$와 공분산 $\Omega$를 주고 차입·공매도를 허용하자. 위험자산의 초과 기대수익은 $\mathbf e=\boldsymbol\mu-r_f\mathbf1$이다. 위험자산 비중 $\mathbf w_c$로 목표 $e_c=\mathbf e^\top\mathbf w_c$를 달성하면서 분산을 최소화한다. 위험자산에 쓰고 남은 돈은 무위험자산에 들어가므로 $\mathbf w_c$의 합을 1로 묶지 않는다.

$$
L=\tfrac12\mathbf w_c^\top\Omega\mathbf w_c
+\theta(e_c-\mathbf e^\top\mathbf w_c).
$$

$$
\nabla_{\mathbf w_c}L=\Omega\mathbf w_c-\theta\mathbf e=\mathbf0.
$$

따라서 $\mathbf w_c=\theta\Omega^{-1}\mathbf e$다. 목표에 대입하면 $\theta=e_c/(\mathbf e^\top\Omega^{-1}\mathbf e)$이다. $\Omega$가 양의 정부호이고 $\mathbf e\ne\mathbf0$이면 분모가 양수이며 목적함수가 엄격히 볼록해 해가 유일하다.

이 비중을 분산식에 대입하면 $\sigma_c^2=\theta^2\mathbf e^\top\Omega^{-1}\mathbf e=e_c^2/(\mathbf e^\top\Omega^{-1}\mathbf e)$다. 양의 목표 $e_c$를 두 배로 높이면 **위험자산 내부 비율은 같고 전체 보유량과 표준편차만 두 배**가 된다. 그래서 이 최적선의 샤프비율은 $\sqrt{\mathbf e^\top\Omega^{-1}\mathbf e}$로 일정하다.

## 14. 둘째 단계: 위험자산 내부 비중을 1로 정규화하기

앞의 $\Omega^{-1}\mathbf e$는 위험자산을 어떤 상대 비율로 담을지 알려 준다. 위험자산끼리만 놓고 비중 합을 1로 맞추려면 $\mathbf1^\top\mathbf w_P=1$이 되도록 벡터를 성분 합으로 나눈다.

$$
\mathbf w_P=\frac{\Omega^{-1}(\boldsymbol\mu-r_f\mathbf1)}
{\mathbf1^\top\Omega^{-1}(\boldsymbol\mu-r_f\mathbf1)}
=\frac{\Omega^{-1}(\boldsymbol\mu-r_f\mathbf1)}{B-Ar_f}.
$$

$B-Ar_f>0$이면 초과 기대수익이 양수고, 샤프비율 $\sqrt{\mathbf e^\top\Omega^{-1}\mathbf e}$를 달성하는 접점이다. 계좌에서 위험자산에 $y$를 배분하면 각 위험자산의 비중은 $y\mathbf w_P$, 무위험자산은 $1-y$다.

분모가 0이면 매수와 공매도 금액이 상쇄되어 비중 합을 1로 맞출 수 없다. 분모가 음수이면 정규화할 때 방향이 뒤집혀 $\mathbf w_P$의 기대 초과수익도 음수가 된다. 이때 [직전의 양의 목표 초과수익 문제](#s13)는 여전히 풀 수 있다. 다만 그 해에서는 위험자산 비중의 합이 음수라 무위험자산에 자기자본보다 많은 금액을 둔다. 공매도나 차입에 한도가 있다면 허용되는 조합에서 최적 비중을 다시 구한다.

## 15. 두 위험자산 공식과 같은 답인지 검산하기

두 자산에서 $\mathbf e=(e_1,e_2)^\top$, $\Omega=\begin{pmatrix}\sigma_1^2&\sigma_{12}\\\sigma_{12}&\sigma_2^2\end{pmatrix}$다. 역행렬을 곱하면 두 성분에 공통으로 행렬식 $\sigma_1^2\sigma_2^2-\sigma_{12}^2$의 역수가 붙는다. 공통분모를 빼고 적은 성분은 다음과 같다.

$$
q_1=\sigma_2^2e_1-\sigma_{12}e_2.
$$

$$
q_2=\sigma_1^2e_2-\sigma_{12}e_1.
$$

합계로 다시 나눌 때 공통분모가 약분된다.

$$
w_{P,1}=\frac{q_1}{q_1+q_2},\qquad
w_{P,2}=\frac{q_2}{q_1+q_2}.
$$

평균 $(.10,.14)$, $r_f=.05$, 표준편차 $.15,.20$, 상관 $.20$이면 공분산 $.006$, 초과수익 $.05,.09$가 들어간다. $q_1=.00146$, $q_1+q_2=.003185$이므로 비중은 약 45.84%와 54.16%다. 같은 조건에서 [두 자산의 샤프비율을 직접 미분한 답](03.html#s21)과 일치한다.

## 16. 두 프런티어를 한 그림에서 비교하기

분홍 곡선은 위험자산만으로 만든 효율적 프런티어이며, $G$는 그중 위험이 가장 작은 점이다. 노란 직선은 무위험자산에서 출발해 접점 $P$를 지난다. 같은 금리로 저축하고 빌릴 수 있고 $P$의 기대 초과수익이 양수라면, 이 직선의 기울기는 $P$의 샤프비율이다.

$$
\mu_c=r_f+\frac{\mu_P-r_f}{\sigma_P}\,\sigma_c
\quad(y\ge0).
$$

표준편차가 양수인 점에서는 다음 비율이 일정하다.

$$
\frac{\mu_c-r_f}{\sigma_c}=\frac{\mu_P-r_f}{\sigma_P}.
$$

다른 위험자산 조합 $Q$의 샤프비율은 접점의 $S_T$ 이하이므로 $\mu_Q-r_f\le S_T\sigma_Q$다. 계좌의 $y\ge0$를 $Q$에 배분한 뒤 전체 위험을 $\sigma_c=y\sigma_Q$로 맞추면 다음과 같다.

$$
\mu_c=r_f+y(\mu_Q-r_f)\le r_f+S_T\sigma_c.
$$

그래프에서 표준편차를 고정하고 세로로 비교하면 노란 직선에서 기대수익률이 가장 높다. 반대로 목표 기대수익률을 고정하고 가로로 비교하면 직선에서 필요한 표준편차가 가장 낮다. $P$의 오른쪽 직선은 위험자산에 자기자본보다 더 투자하는 구간이다. 같은 금리로 차입할 수 없다면 그 구간을 다시 계산해야 한다.

## 17. 평균·분산 선택에서 CAPM으로 넘어가기

개별 투자자는 기대수익률 $\boldsymbol\mu$와 공분산 $\Omega$를 주어진 값으로 보고 비중을 고른다. [시장균형](05.html#s15)에서는 이렇게 정한 수요를 합쳐 발행 주식 전체를 사들일 수 있어야 한다. 이 조건을 더하면 관측한 시가총액 비중에서 출발해 **그 보유량을 뒷받침하는 기대수익률**을 구할 수 있다.
