## 1. 여러 위험자산으로 넓히는 평균·분산 분석

두 위험자산에서는 첫 자산의 비중 $w$를 정하면 둘째 비중은 $1-w$로 정해졌다. 자산이 $n$개면 합계가 1이라는 조건 아래 $n-1$개 비중을 고를 수 있다. 위험을 계산할 때도 자산쌍마다 공분산을 고려해야 한다.

비중과 기대수익률은 벡터로, 자산쌍의 공분산은 행렬로 묶어 적는다. 그러면 두 자산에서 배운 최적화 원리를 자산이 많아져도 같은 형태로 쓸 수 있다.

## 2. 평균·분산 선택의 질문을 먼저 고정하기

평균·분산 분석에서는 목표 기대수익률을 정하고, 그 수익률을 달성하는 비중 중 **분산이 가장 작은 조합**을 찾는다. 목표를 바꾸며 얻은 점들이 최소분산 경계를 이룬다. 그중 최소분산점보다 기대수익률이 높은 위쪽 가지가 효율적 프런티어다. 아래쪽 가지의 점에는 같은 위험으로 더 높은 평균을 주는 조합이 있다.

우선 기대수익률 벡터와 공분산행렬이 주어지고 공매도가 가능하다고 가정한다. 뒤에서 무위험자산을 추가하며, 거래 제약이나 추정 오차를 반영할 때는 허용 비중과 입력값을 다시 지정한다.

## 3. 네 단계로 읽는 계산 지도

앞으로 구할 해는 세 가지다. 목표수익률 $m$에 대한 최소분산 해는 **평균을 고정하고** 위험을 최소화한다. 글로벌 최소분산 포트폴리오(GMVP)는 **평균 목표 없이** 위험 자체를 최소화한다. 접점 포트폴리오는 무위험자산을 허용할 때 **샤프비율**을 최대화한다.

세 문제는 무엇을 최적화하고 어떤 조건을 지키는지가 다르므로, 답으로 얻는 비중도 달라질 수 있다. 먼저 비중·평균·공분산을 행렬로 표현하고, 목표수익률별 최소분산 경계를 구한다. 그 경계에서 GMVP를 찾은 뒤 무위험자산을 추가해 접점을 구한다.

## 4. 벡터·전치·내적을 수익률에 연결하기

$n$개 자산의 기대수익률을 열벡터 $\boldsymbol\mu=(\mu_1,\ldots,\mu_n)^\top$, 비중을 $\mathbf w=(w_1,\ldots,w_n)^\top$로 쓴다. 전치 $\mathbf w^\top$는 비중을 행벡터로 바꾼다. 이를 기대수익률 열벡터와 곱하면 각 자산의 비중과 평균을 곱해 더한 값이 된다.

$$
\mu_p=\mathbf w^\top\boldsymbol\mu=\sum_{i=1}^n w_i\mu_i.
$$

$$
\mathbf 1^\top\mathbf w=\sum_{i=1}^n w_i=1.
$$

예를 들어 $\mathbf w=(.5,.3,.2)^\top$, $\boldsymbol\mu=(.08,.12,.16)^\top$이면 $\mu_p=.5(.08)+.3(.12)+.2(.16)=.108$이다. $\mathbf w^\top\boldsymbol\mu$는 $(1\times n)(n\times1)$의 곱이므로 결과는 숫자 하나다. 비중별 편미분을 모으면 $\nabla_{\mathbf w}(\mathbf w^\top\boldsymbol\mu)=\boldsymbol\mu$다. 각 편미분 $\mu_i$는 다른 비중을 고정하고 $w_i$만 늘릴 때의 한계효과를 뜻한다.

다만 $\mathbf1^\top\mathbf w=1$을 유지하려면 한 비중을 늘릴 때 다른 비중을 줄여야 한다. $\mathbf e_i$를 $i$번째 성분만 1인 표준기저벡터라 하자. 자산 $j$에서 $i$로 $\varepsilon$만큼 옮기는 변화 $\Delta\mathbf w=\varepsilon(\mathbf e_i-\mathbf e_j)$는 합계가 0이고, 평균 변화는 정확히 $\Delta\mu_p=\varepsilon(\mu_i-\mu_j)$다. 개별 편미분 $\mu_i$와 **예산을 지키는 교체 거래의 효과**를 구분한다.

## 5. 공분산행렬과 이차형식의 뜻

공분산행렬 $\Omega$의 대각 원소는 각 자산의 분산 $\sigma_i^2$, 비대각 원소는 $\sigma_{ij}=\operatorname{Cov}(R_i,R_j)$이다. 공분산은 순서를 바꾸어도 같으므로 $\Omega$는 대칭행렬이다. 세 자산의 분산식은 다음과 같이 전개된다.

$$
\sigma_p^2=\mathbf w^\top\Omega\mathbf w.
$$

$$
\begin{aligned}
\sigma_p^2&=\sum_{i=1}^3w_i^2\sigma_i^2+2w_1w_2\sigma_{12}\\
&\quad+2w_1w_3\sigma_{13}+2w_2w_3\sigma_{23}.
\end{aligned}
$$

공분산 항 앞에 2가 붙는 이유는 $(w_1X_1+w_2X_2+w_3X_3)^2$에서 $X_iX_j$와 $X_jX_i$가 각각 한 번씩 나오기 때문이다. $\Omega\mathbf w$의 $i$번째 성분은 $\sum_jw_j\operatorname{Cov}(R_i,R_j)=\operatorname{Cov}(R_i,R_p)$다. 즉 자산 $i$가 포트폴리오 전체와 얼마나 함께 움직이는지를 나타낸다. 대칭행렬의 이차형식을 미분하면 $\nabla_{\mathbf w}(\mathbf w^\top\Omega\mathbf w)=(\Omega+\Omega^\top)\mathbf w=2\Omega\mathbf w$다. 최적화에서는 $\tfrac12\mathbf w^\top\Omega\mathbf w$를 쓰면 미분 결과가 $\Omega\mathbf w$로 간결해진다.

공분산행렬은 분산을 음수로 만들 수 없다는 성질도 갖는다. 수익률 벡터를 $\mathbf R=(R_1,\ldots,R_n)^\top$, 평균을 $\boldsymbol\mu=E[\mathbf R]$라 하면 정의상 $\Omega=E[(\mathbf R-\boldsymbol\mu)(\mathbf R-\boldsymbol\mu)^\top]$이다. 이를 대입하면 임의의 $\mathbf a$에 대해 $\mathbf a^\top\Omega\mathbf a=E[(\mathbf a^\top(\mathbf R-\boldsymbol\mu))^2]\ge0$이다. 오른쪽이 제곱의 기대값이기 때문이다.

모든 $\mathbf a\ne0$에서 이 값이 엄격히 양수이면 양의 **정부호**라고 한다. 이 경우에는 역행렬이 존재한다. 뒤에서 최적 비중을 공식으로 구할 때는 이 더 강한 조건을 사용한다.

## 6. 세 위험자산의 평균과 분산을 직접 계산하기

세 자산을 비중 $(.5,.3,.2)$로 담고 기대수익률이 $(.08,.12,.16)$이면 기대수익률은 앞에서 계산한 10.8%다. 표준편차가 각각 10%, 15%, 20%이고 공분산이 $\sigma_{12}=.003$, $\sigma_{13}=.002$, $\sigma_{23}=.009$라면 분산은 다음과 같다.

$$
\begin{aligned}
\sigma_p^2={}&(.5)^2(.10)^2+(.3)^2(.15)^2\\
&+(.2)^2(.20)^2\\
&+2(.5)(.3)(.003)+2(.5)(.2)(.002)\\
&+2(.3)(.2)(.009)\\
={}&.008505,\qquad \sigma_p\simeq9.22\%.
\end{aligned}
$$

세 자산 중 표준편차가 가장 낮은 자산도 10%인데 조합의 표준편차는 그보다 낮다. 개별 자산의 평균과 분산만으로는 이 결과를 예측할 수 없고 **서로 함께 움직이는 정도**를 알아야 한다. 비중의 합이 1인지, 공분산행렬이 대칭인지, 분산이 음수가 아닌지도 계산마다 검산한다.

## 7. 자산이 늘면 투자기회집합이 어떻게 달라지나

두 위험자산의 모든 조합은 비중 하나로 움직이는 곡선이다. 셋 이상이면 비중을 둘 이상 독립적으로 바꿀 수 있어 평균·표준편차 평면에 더 많은 조합이 생긴다. 그러나 그중 효율적인 **바깥쪽 경계**만 투자자의 평균·분산 선택에 남는다. 그림에서 개별 자산 A·B·C보다 더 높은 평균과 더 낮은 위험을 함께 주는 혼합 비중이 있을 수 있다.

분산투자의 이익은 각 자산의 평균뿐 아니라 서로의 공분산에 달려 있다. 따라서 개별 자산이 효율적 경계에 놓이는지도 평균과 공분산을 함께 봐야 알 수 있다. 공매도를 금지하면 선택할 수 있는 비중이 줄어 개별 자산이 제한된 경계의 끝점이 될 수도 있다.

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

자산 $j$의 비중을 $\varepsilon$만큼 줄이고 그만큼 $i$를 더 사면, 기대수익은 $\varepsilon(\mu_i-\mu_j)$만큼 변한다. 분산의 절반이 변하는 양은 일차 근사에서 왼쪽 공분산 차이에 $\varepsilon$을 곱한 값이다. 효율적 가지에서는 $\gamma\ge0$이며, 이 승수는 **기대수익을 조금 더 얻는 데 필요한 한계 위험비용**을 나타낸다. 다음의 경계식에서는 목표수익률을 높일수록 이 비용이 어떻게 달라지는지 확인한다.

## 9. 평균·분산 경계의 방정식을 끝까지 유도하기

앞에서 구한 $\mathbf w$에 $\Omega$를 곱하면 $\Omega\mathbf w=\gamma\boldsymbol\mu+\lambda\mathbf1$이다. 왼쪽에 $\mathbf w^\top$를 곱하면 분산이 $\sigma_p^2=\gamma\mathbf w^\top\boldsymbol\mu+\lambda\mathbf w^\top\mathbf1=\gamma m+\lambda$가 된다. 승수 값을 대입해 정리하면

$$
\begin{aligned}
\sigma_p^2(m)&=\frac{Am^2-2Bm+C}{\Delta}\\
&=\frac1A+\frac{A}{\Delta}\left(m-\frac BA\right)^2.
\end{aligned}
$$

두 번째 등식은 분자를 $Am^2-2Bm+C=A(m-B/A)^2+(AC-B^2)/A$로 완전제곱해서 얻는다. 마지막 항을 $\Delta=AC-B^2$로 나누면 상수항이 $1/A$가 된다.

최솟값은 $m=B/A$에서 나타난다. 이때의 평균과 분산을 $\mu_G=B/A$, $\sigma_G^2=1/A$라 쓰자. 분산을 가로축에 놓으면 경계는 **옆으로 열린 포물선**이고, 표준편차를 가로축에 놓으면 같은 식을

$$
\frac{\sigma_p^2}{\sigma_G^2}
-\frac{(m-\mu_G)^2}{\Delta/A^2}=1
$$

로 써서 쌍곡선의 두 가지로 읽는다. $m=\mu_G+d$와 $m=\mu_G-d$는 위험이 같고, 평균이 높은 쪽이 다른 쪽을 지배한다. 따라서 효율적 프런티어는 $m\ge\mu_G$인 **위쪽 가지**다. $\Delta=0$이면 서로 다른 목표 평균으로 경계를 그리는 이 방식이 성립하지 않는다.

## 10. 글로벌 최소분산 포트폴리오를 찾기

앞의 완전제곱식에서 분산은 $m=B/A$일 때 가장 작다. 따라서 GMVP의 기대수익률은 $\mu_G=B/A$, 분산은 $\sigma_G^2=1/A$다. 이 평균을 승수식에 넣으면 $\gamma=0$, $\lambda=1/A$가 되고 비중도 구할 수 있다.

$$
\mathbf w_G=\frac{\Omega^{-1}\mathbf1}{\mathbf1^\top\Omega^{-1}\mathbf1},
\qquad \mathbf1^\top\mathbf w_G=1.
$$

GMVP 비중은 주어진 공분산행렬만으로 결정된다. 기대수익률 벡터 $\boldsymbol\mu$는 이 포트폴리오의 평균 $B/A$를 평가하고 효율적 가지의 다른 점을 선택할 때 필요하다. 공매도 금지 제약이 있다면 음의 비중이 나온 경우 제약을 포함해 다시 최적화한다.

목표 평균을 거치지 않고도 같은 해를 증명할 수 있다. $\tfrac12\mathbf w^\top\Omega\mathbf w+\lambda(1-\mathbf1^\top\mathbf w)$를 미분하면 $\Omega\mathbf w=\lambda\mathbf1$이고, 합계 조건으로 $\lambda=1/A$다. 총비중만 1인 임의의 다른 비중을 $\mathbf w_G+\mathbf u$로 쓰면 $\mathbf1^\top\mathbf u=0$이고

$$
\begin{aligned}
(\mathbf w_G+\mathbf u)^\top\Omega(\mathbf w_G+\mathbf u)
&=\frac1A+\mathbf u^\top\Omega\mathbf u\\
&\ge\frac1A.
\end{aligned}
$$

교차항은 $\Omega\mathbf w_G=\mathbf1/A$와 $\mathbf1^\top\mathbf u=0$ 때문에 사라진다. 남은 $\mathbf u^\top\Omega\mathbf u$는 음수가 될 수 없으므로, 어떤 허용 비중으로 바꾸어도 GMVP보다 분산을 낮출 수 없다.

## 11. 두 포트폴리오로 경계 전체를 만드는 이유

슬라이드 8의 승수를 비중식에 넣고 $m$에 관한 항을 모으면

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

$\mathbf h$는 일부 자산을 판 금액으로 다른 자산을 사는 **순투자금 0의 재배분**이다. 목표 평균을 $d$만큼 높이면 총비중은 유지한 채 비중이 $d\mathbf h$만큼 바뀌고 평균은 정확히 $d$만큼 오른다. 이 선형 관계 덕분에 서로 다른 목표수익률 $m_a,m_b$의 경계 포트폴리오 두 개로 다른 목표의 비중도 표현할 수 있다.

$$
\begin{aligned}
\mathbf w(m)&=t\mathbf w(m_a)+(1-t)\mathbf w(m_b),\\
t&=\frac{m_b-m}{m_b-m_a}.
\end{aligned}
$$

$t m_a+(1-t)m_b=m$이므로 이 결합은 비중 합계 1과 목표 평균 $m$을 모두 만족한다. 또한 $\mathbf w(m)$이 $m$의 일차함수이므로 결합한 비중 자체가 최소분산 해다. 서로 다른 두 **경계 포트폴리오**로 경계의 나머지 점을 만드는 성질을 **two-fund separation**이라고 한다. $m$이 두 기준 평균의 범위를 벗어나면 계수 하나가 음수가 되어 해당 기준 포트폴리오를 공매도해야 한다.

## 12. 무위험자산을 넣으면 생기는 접선

앞 장에서는 위험자산 조합 $P$에 자금의 $y\ge0$를 배분하고 나머지를 무위험자산에 넣었다. 그때 얻은 $\mu_c=r_f+y(\mu_P-r_f)$, $\sigma_c=y\sigma_P$는 평균·표준편차 평면의 직선을 나타낸다. 자산이 많아져도 원리는 같다. 위험자산 조합 $P$를 바꾸면서 직선의 기울기 $S_P=(\mu_P-r_f)/\sigma_P$가 가장 커지는 조합을 찾는다.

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

이 계산은 목표수익률을 조금 더 높일 때 위험이 얼마나 늘어나는지 비교한 것이다. 접점 조건 $2v=(m-r_f)v'$는 $d\sigma/dm=\sigma/(m-r_f)$와 같다. 왼쪽은 목표 평균 한 단위 증가에 대한 표준편차의 한계 증가율이고, 오른쪽은 현재 초과수익 한 단위당 부담하는 표준편차다. 접점에서는 두 값이 같다. 그 이후에는 추가 수익을 얻는 데 더 많은 위험이 필요해 샤프비율이 낮아진다. 다음에는 이 접점의 평균을 달성하는 자산별 비중을 구한다.

## 13. 접점을 찾는 첫 단계: 초과수익의 위험 최소화

각 위험자산의 초과 기대수익률을 $\mathbf e=\boldsymbol\mu-r_f\mathbf1$이라 하자. 위험자산 비중 $\mathbf w_c$로 목표 초과수익률 $e_c=\mathbf e^\top\mathbf w_c$를 만들면서 분산을 최소화한다. 이 단계에서는 **위험자산 비중의 합을 1로 고정하지 않는다**. 위험자산에 투자하지 않은 나머지 금액은 무위험자산에 들어간다.

$$
L=\tfrac12\mathbf w_c^\top\Omega\mathbf w_c
+\theta(e_c-\mathbf e^\top\mathbf w_c).
$$

$$
\nabla_{\mathbf w_c}L=\Omega\mathbf w_c-\theta\mathbf e=\mathbf0.
$$

따라서 $\mathbf w_c=\theta\Omega^{-1}\mathbf e$다. 제약식 $\mathbf e^\top\mathbf w_c=e_c$에 대입하면 $\theta=e_c/(\mathbf e^\top\Omega^{-1}\mathbf e)$를 얻는다. 분모는 $\Omega$가 양의 정부호이고 $\mathbf e\ne\mathbf0$일 때 양수다. 목표 초과수익 $e_c$는 전체 크기만 바꾸고 위험자산 **서로 간의 비율**은 $\Omega^{-1}\mathbf e$가 정한다.

구한 비중을 분산식에 다시 넣으면 $\sigma_c^2=\theta^2\mathbf e^\top\Omega^{-1}\mathbf e=e_c^2/(\mathbf e^\top\Omega^{-1}\mathbf e)$다. $e_c>0$이면 샤프비율 $e_c/\sigma_c=\sqrt{\mathbf e^\top\Omega^{-1}\mathbf e}$는 목표 초과수익의 크기에 좌우되지 않는다. 목표를 높이면 같은 위험자산 조합을 더 많이 보유할 뿐이기 때문이다. 목적함수가 엄격히 볼록하므로 이 해는 해당 목표의 유일한 최소분산 해다.

## 14. 둘째 단계: 위험자산 내부 비중을 1로 정규화하기

접점 포트폴리오 $P$는 위험자산만으로 이루어진 **내부 조합**이므로 $\mathbf1^\top\mathbf w_P=1$이어야 한다. 앞의 방향 벡터 $\Omega^{-1}\mathbf e$를 합계가 1이 되도록 나누면

$$
\mathbf w_P=\frac{\Omega^{-1}(\boldsymbol\mu-r_f\mathbf1)}
{\mathbf1^\top\Omega^{-1}(\boldsymbol\mu-r_f\mathbf1)}
=\frac{\Omega^{-1}(\boldsymbol\mu-r_f\mathbf1)}{B-Ar_f}.
$$

$B-Ar_f>0$이면 정규화한 조합의 초과 기대수익이 양수이고 샤프비율은 $\sqrt{\mathbf e^\top\Omega^{-1}\mathbf e}$다. $B-Ar_f=0$이면 방향벡터의 비중 합이 0이므로 유한한 합계 1 포트폴리오로 만들 수 없다. 내부 조합 $\mathbf w_P$가 정해지면 전체 계좌에서 위험자산에 $y\mathbf w_P$, 무위험자산에 $1-y$를 배분한다.

$B-Ar_f<0$이면 분모로 나누는 순간 $\Omega^{-1}\mathbf e$의 방향이 뒤집힌다. 그 결과 위 식은 합계 1인 위험자산 조합이지만 **양의 초과수익을 주는 최대 샤프비율 접점**은 아니다. 따라서 접점 공식은 역행렬과 분모의 존재만 확인해서 끝내지 않고, $\mathbf e\ne0$, 분모의 부호, 허용된 공매도·차입 범위를 함께 확인해야 한다.

## 15. 두 위험자산 공식과 같은 답인지 검산하기

두 자산이면 $\mathbf e=(e_1,e_2)^\top$이고 $\Omega=\begin{pmatrix}\sigma_1^2&\sigma_{12}\\\sigma_{12}&\sigma_2^2\end{pmatrix}$이다. 역행렬에 $\mathbf e$를 곱하면 공통 분모를 제외한 두 성분은

$$
q_1=\sigma_2^2e_1-\sigma_{12}e_2.
$$

$$
q_2=\sigma_1^2e_2-\sigma_{12}e_1.
$$

두 성분을 합계로 나누면 위험자산 내부의 접점 비중이 된다.

$$
w_{P,1}=\frac{q_1}{q_1+q_2},\qquad
w_{P,2}=\frac{q_2}{q_1+q_2}.
$$

예를 들어 $\mu=(.10,.14)$, $r_f=.05$, $\sigma_1=.15$, $\sigma_2=.20$, $\rho=.20$이면 $\sigma_{12}=.006$이고 $e_1=.05,e_2=.09$다. $q_1=.04(.05)-.006(.09)=.00146$, $q_1+q_2=.034(.05)+.0165(.09)=.003185$이므로 $w_{P,1}\simeq45.84\%$, $w_{P,2}\simeq54.16\%$다. 두 자산에서 직접 미분해 얻은 비중과 일치한다. 역행렬 식의 공통 분모 $\sigma_1^2\sigma_2^2-\sigma_{12}^2$는 정규화 과정에서 약분된다.

## 16. 두 프런티어를 한 그림에서 비교하기

무위험자산이 없으면 평균·분산 경계의 위쪽 가지에서 효율적인 조합을 고른다. 양의 초과수익을 주는 접점 $P$가 존재하고 무위험자산도 허용하면, $r_f$에서 $P$를 지나는 직선이 새로운 효율적 선택선이 된다.

$$
\mu_c=r_f+\frac{\mu_P-r_f}{\sigma_P}\,\sigma_c
\quad(y\ge0).
$$

$$
\frac{\mu_c-r_f}{\sigma_c}=\frac{\mu_P-r_f}{\sigma_P}.
$$

이를 부등식으로도 확인할 수 있다. 슬라이드 13에서 $S_T=\sqrt{\mathbf e^\top\Omega^{-1}\mathbf e}$였으므로 임의의 위험자산 조합 $Q$에는 $\mu_Q-r_f\le S_T\sigma_Q$가 성립한다. $Q$에 전체 자금의 $y\ge0$을 배분하면 같은 위험 $\sigma_c=y\sigma_Q$에서

$$
\mu_c=r_f+y(\mu_Q-r_f)\le r_f+S_T\sigma_c.
$$

접점 조합에서는 등호가 성립한다. 이 부등식이 접점 직선보다 위에 실현 가능한 점이 없다는 수학적 이유다. $y>1$ 구간은 같은 $r_f$로 차입할 수 있을 때 직선으로 이어진다.

## 17. 평균·분산 선택에서 CAPM으로 넘어가기

지금까지 기대수익률 $\boldsymbol\mu$와 공분산 $\Omega$를 주고 최적 비중을 구했다. 시장 전체에서는 투자자가 원하는 위험자산의 수량과 발행된 주식의 공급량도 일치해야 한다. 모든 투자자가 같은 접점 조합을 위험자산 부분으로 보유한다면, 그 조합의 내부 비중은 시장의 시가총액 비중이 된다.

이 **시장청산** 조건을 쓰면 접점 공식의 계산 방향을 뒤집을 수 있다. 여기까지는 기대수익률을 입력해 투자자가 원하는 비중을 구했다. 다음 장에서는 시장에서 실제로 관찰되는 비중과 공분산을 이용해 균형 기대수익률을 구한다.
