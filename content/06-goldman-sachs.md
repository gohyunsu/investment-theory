## 1. 시장균형에서 투자 견해와 성과평가로

투자자는 미래 수익률을 관측할 수 없어서 전망을 바탕으로 비중을 정한다. 전망에 조금만 오차가 있어도 비중이 크게 달라진다면 어디서 출발해야 할까? Black–Litterman은 시장이 보유한 비중에서 기준 전망을 구한다. 이어 운용이 끝난 뒤에는 총위험, 시장 노출, 벤치마크 대비 변동 중 무엇을 기준으로 성과를 평가할지 살펴본다.

## 2. Black–Litterman 모형의 출발점

Black–Litterman 모형은 **시장 비중을 합리적인 기준점으로 삼아** 기대수익률을 추정한다. 먼저 투자자가 그 비중을 보유하려면 각 자산에 얼마의 기대수익률이 필요할지 역산한다. 이렇게 구한 균형 기대수익률을 새로운 정보를 반영하기 전의 전망인 prior로 삼고, 여기에 투자 견해(views)를 반영한다.

예를 들어 A가 B보다 더 오를 것이라는 전망의 근거가 약하면, 시장에서 출발한 A와 B의 기대수익률 차이를 조금만 바꾼다. 전망을 얼마나 반영할지는 뒤에서 견해 오차의 분산으로 표현한다.

## 3. 네 단계의 계산 순서

먼저 시장 비중으로부터 균형 평균 $\boldsymbol\pi$를 역산하고, 투자 견해를 $P\boldsymbol\mu\approx Q$로 표현한다. 이어 prior와 견해의 불확실성을 비교해 새 평균 $\boldsymbol\mu_{GS}$를 구한다. 마지막으로 그 평균을 사용해 접점 포트폴리오를 다시 계산한다. **평균을 추정하는 단계와 비중을 최적화하는 단계**를 구분하면 각 식의 역할을 이해하기 쉽다.

## 4. 평균·분산 최적화가 평균 추정에 민감한 이유

무위험자산을 포함한 평균·분산 문제의 위험자산 수요는 $\mathbf w^*=\delta^{-1}\Omega^{-1}(\boldsymbol\mu-r_f\mathbf1)$이다. 공분산과 $\delta$를 고정한 채 평균 전망을 $\Delta\boldsymbol\mu$만큼 바꾸면

$$
\Delta\mathbf w^*=\delta^{-1}\Omega^{-1}\Delta\boldsymbol\mu.
$$

$\Omega$의 작은 고유값은 해당 자산 조합의 분산이 작다는 뜻이다. 그 방향에서 역행렬은 작은 기대수익률 차이를 크게 확대한다. 예를 들어 두 주식이 거의 같이 움직이면 하나를 사고 다른 하나를 같은 금액만큼 공매도했을 때 공통 변동이 상쇄된다. 모형은 이 거래의 위험을 낮게 보기 때문에, 예상 수익률 차이가 조금만 생겨도 큰 롱·숏 비중을 요구할 수 있다.

## 5. 시장 비중을 평균 추정의 기준점으로 삼기

시장 시가총액에서 얻은 비중을 $\mathbf w_{eq}$라 하자. 이 비중을 현재 균형에서 투자자들이 보유하려는 위험자산 조합으로 해석한다. 공분산 $\Omega$는 자산끼리 함께 움직이는 방식, $r_f$는 무위험 수익률을 나타낸다. 위험회피계수는 $\delta>0$이며, 클수록 같은 위험에 더 큰 보상을 요구한다. 이제 투자자의 최적 수요가 $\mathbf w_{eq}$가 되게 하는 평균 $\boldsymbol\pi$를 찾는다.

## 6. 수요에서 균형으로, 다시 새 수요로

먼저 시장 비중을 정당화하는 평균 $\boldsymbol\pi$를 찾는다. 이 평균을 수요식에 넣으면 $\mathbf w^*(\boldsymbol\pi)=\mathbf w_{eq}$가 된다. 이어 $\boldsymbol\pi$에 투자 견해를 반영해 $\boldsymbol\mu_{GS}$를 구하고 새 비중 $\mathbf w^*(\boldsymbol\mu_{GS})$를 선택한다. **시장 비중을 설명하는 단계**와 **견해에 따라 비중을 바꾸는 단계**를 나누어 보면, 새 포트폴리오가 시장에서 얼마나 벗어났는지 해석하기 쉽다.

## 7. 균형 기대수익률과 위험회피계수 유도

위험자산의 계좌 비중 $\mathbf w$는 합계가 1일 필요가 없다. 나머지 $1-\mathbf1^\top\mathbf w$가 무위험자산에 들어간다. $\boldsymbol\mu_e=\boldsymbol\mu-r_f\mathbf1$라 두고 평균·분산 효용 $\mathbf w^\top\boldsymbol\mu_e-\frac{\delta}{2}\mathbf w^\top\Omega\mathbf w$를 최대화하면 일계조건은 $\boldsymbol\mu_e-\delta\Omega\mathbf w=0$이다. $\Omega$가 양의 정부호이면 목적함수는 엄격히 오목하므로 이 해가 유일하다.

$$
\mathbf w^*=\delta^{-1}\Omega^{-1}\boldsymbol\mu_e,
\qquad
\boldsymbol\pi=r_f\mathbf1+\delta\Omega\mathbf w_{eq}.
$$

시장 평균을 $\mu_M=\mathbf w_{eq}^\top\boldsymbol\pi$, 분산을 $\sigma_M^2=\mathbf w_{eq}^\top\Omega\mathbf w_{eq}$라 하자. 두 번째 식에 $\mathbf w_{eq}^\top$를 곱하면 $\mu_M-r_f=\delta\sigma_M^2$다. 따라서 시장 Sharpe ratio $SR_M=(\mu_M-r_f)/\sigma_M$를 입력으로 택하면 $\delta=SR_M/\sigma_M$다. **위험회피계수를 높이면** 같은 공분산과 공급 비중을 지탱하기 위해 더 큰 균형 위험프리미엄이 필요하다.

## 8. 역산한 평균으로 원래 시장 비중을 복원하기

역산식에서 $\boldsymbol\pi-r_f\mathbf1=\delta\Omega\mathbf w_{eq}$이므로 이를 최적 수요식에 다시 넣으면

$$
\mathbf w^*(\boldsymbol\pi)
=\delta^{-1}\Omega^{-1}(\boldsymbol\pi-r_f\mathbf1)
=\mathbf w_{eq}.
$$

기준 모형에서는 시장 비중을 그대로 보유하는 포트폴리오가 최적해다. 이는 균형 평균을 시장 비중에서 역산했기 때문에 성립하는 **모형 내부의 항등식**이다. 실제 시장 비중이 언제나 모든 투자자에게 최적이라는 뜻은 아니다.

## 9. 세 자산의 균형 평균을 숫자로 검산하기

앞 장과 같은 세 자산의 공분산행렬을 쓰고, 시장 비중을 $\mathbf w_{eq}=(.555,.275,.170)^\top$, 무위험 수익률을 $r_f=.05$로 둔다. $\sigma_M=\sqrt{\mathbf w_{eq}^\top\Omega\mathbf w_{eq}}\simeq.12049$이고 선택한 $SR_M=.4789$이므로 $\delta\simeq3.9745$다.

$$
\Omega=\begin{pmatrix}.0256&.0096&.00448\\.0096&.0225&.0063\\.00448&.0063&.0196\end{pmatrix}.
$$

$$
\boldsymbol\pi=.05\mathbf1+3.9745\Omega\mathbf w_{eq}
\simeq\begin{pmatrix}.11999\\.10003\\.08001\end{pmatrix}.
$$

반올림하면 A·B·C의 균형 기대수익률은 12%·10%·8%다. $[\Omega\mathbf w_{eq}]_i=\operatorname{Cov}(R_i,R_M)$이므로 **시장과의 공분산**이 큰 자산일수록 같은 $\delta$ 아래에서 더 높은 균형 위험프리미엄이 필요하다. 이는 앞 장의 CAPM을 수요식으로 다시 읽은 결과다.

## 10. 절대 견해와 상대 견해를 행렬로 표현하기

견해가 $K$개, 자산이 $N$개라면 $P$는 $K\times N$ 행렬, $Q$는 $K\times1$ 벡터다. 견해 오차 $\boldsymbol\varepsilon\sim N(\mathbf0,\Sigma_v)$를 두고 $Q=P\boldsymbol\mu+\boldsymbol\varepsilon$로 모형화한다. 행렬 $P$의 각 행이 **어떤 평균의 조합을 전망하는지** 정하고, $\Sigma_v$의 대각 성분은 견해의 오차분산을 나타낸다.

예를 들어 A의 평균이 14%라는 절대 견해는 $P=(1,0,0)$, $Q=.14$, 표준오차 2%이면 $\Sigma_v=(.02)^2$다. A가 B보다 2%포인트, B가 C보다 1%포인트 높다는 상대 견해는

$$
P=\begin{pmatrix}1&-1&0\\0&1&-1\end{pmatrix},
\qquad Q=\begin{pmatrix}.02\\.01\end{pmatrix}.
$$

$$
\Sigma_v=\begin{pmatrix}.005^2&0\\0&.003^2\end{pmatrix}.
$$

견해 간 오차가 상관되어 있다면 $\Sigma_v$의 비대각 성분도 지정해야 한다. 작은 표준오차는 그 견해에 **높은 신뢰도**를 부여한다.

## 11. 베이지안 결합식의 유도

기대수익률은 직접 관측할 수 없으므로, 그 벡터에 정규 prior $\boldsymbol\mu\sim N(\boldsymbol\pi,\tau\Omega)$를 둔다. $\tau>0$의 크기는 **평균 추정에 얼마나 불확실성이 있다고 보는지**를 조절한다. 실현 수익률의 공분산 $\Omega$와 평균에 대한 prior 공분산 $\tau\Omega$는 역할이 다르다.

이 유도에서는 $\Omega$와 견해 오차 공분산 $\Sigma_v$가 양의 정부호이고, 견해 오차가 prior와 독립이라고 가정한다. 베이즈 정리에 따라 사후밀도는 prior 밀도와 견해의 조건부 밀도를 곱한 것에 비례한다. 음의 로그를 취하면 이 곱이 두 항의 합으로 바뀐다. 정규밀도의 식을 대입하고 $\boldsymbol\mu$와 무관한 상수를 제외하면

$$
\begin{aligned}
\ell(\boldsymbol\mu)
={}&\frac12(\boldsymbol\mu-\boldsymbol\pi)^\top
(\tau\Omega)^{-1}(\boldsymbol\mu-\boldsymbol\pi)\\
&+\frac12(Q-P\boldsymbol\mu)^\top
\Sigma_v^{-1}(Q-P\boldsymbol\mu).
\end{aligned}
$$

이를 $\boldsymbol\mu$로 미분하면

$$
\begin{aligned}
\nabla\ell
={}&(\tau\Omega)^{-1}(\boldsymbol\mu-\boldsymbol\pi)\\
&-P^\top\Sigma_v^{-1}(Q-P\boldsymbol\mu).
\end{aligned}
$$

이 도함수는 균형 평균과의 차이, 투자 견해와의 차이를 각각 반영한다. 각 차이를 **공분산의 역행렬로 가중**하므로 더 확신하는 정보가 조정 방향에 더 큰 영향을 준다. 이처럼 불확실성의 역수를 나타내는 양을 정밀도(precision)라 한다. 같은 항을 묶어

$$
\Lambda=(\tau\Omega)^{-1}+P^\top\Sigma_v^{-1}P,
$$

$$
\mathbf h=(\tau\Omega)^{-1}\boldsymbol\pi+P^\top\Sigma_v^{-1}Q
$$

라 쓰면 일계조건은 $\Lambda\boldsymbol\mu=\mathbf h$다. $\Lambda$는 양의 정부호인 prior 정밀도와 양의 준정부호인 견해 정밀도의 합이므로 양의 정부호다. 따라서 음의 로그밀도를 최소화하는 점은 유일하며 $\widehat{\boldsymbol\mu}=\Lambda^{-1}\mathbf h$다.

이 점이 사후 **평균**이기도 한 이유는 밀도를 완전제곱하면 보인다. $c_0,c_1$을 $\boldsymbol\mu$와 무관한 상수라 쓰면

$$
\ell(\boldsymbol\mu)
=\tfrac12\boldsymbol\mu^\top\Lambda\boldsymbol\mu
-\mathbf h^\top\boldsymbol\mu+c_0.
$$

$\mathbf h=\Lambda\widehat{\boldsymbol\mu}$와 대칭성 $\Lambda^\top=\Lambda$를 이용해 가운데 항을 묶으면

$$
\ell(\boldsymbol\mu)
=\tfrac12(\boldsymbol\mu-\widehat{\boldsymbol\mu})^\top
\Lambda(\boldsymbol\mu-\widehat{\boldsymbol\mu})+c_1.
$$

사후밀도는 $\exp[-\ell(\boldsymbol\mu)]$에 비례하므로, 이는 평균 $\widehat{\boldsymbol\mu}$와 공분산 $\Lambda^{-1}$인 정규밀도다. 따라서

$$
\boldsymbol\mu\mid Q\sim N(\boldsymbol\mu_{GS},\Lambda^{-1}),
\qquad \boldsymbol\mu_{GS}=\Lambda^{-1}\mathbf h.
$$

정밀도 행렬은 사후평균 주변에서 음의 로그밀도가 얼마나 가파르게 커지는지 정한다. 같은 크기만큼 전망을 바꾸더라도 정밀도가 큰 방향일수록 사후밀도가 더 빠르게 감소한다. 견해가 추가하는 $P^\top\Sigma_v^{-1}P$는 **어떤 자산 조합에 대해 얼마나 더 확신하게 되었는지**를 나타낸다.

같은 결과를 균형 평균에서 출발하는 형태로도 쓸 수 있다. 조정행렬을 $K=\tau\Omega P^\top(P\tau\Omega P^\top+\Sigma_v)^{-1}$로 정의하면

$$
\boldsymbol\mu_{GS}=\boldsymbol\pi+K(Q-P\boldsymbol\pi).
$$

즉 **새 전망 = 균형 평균 + 견해와 기준점의 차이에 대한 조정**이다. $\tau$가 작을수록 prior가 강하고, $\Sigma_v$가 작을수록 견해의 영향이 커진다.

## 12. 두 견해를 반영한 사후 평균의 계산

이 예에서는 $T=251$로 놓고 $\tau=1/(T-1)=.004$를 사용한다. 관측기간이 길수록 평균 추정의 불확실성을 작게 두려는 선택이며, 모형에서 반드시 이 값을 써야 하는 것은 아니다. A의 평균이 14%라는 견해는 prior의 A 평균 약 12%보다 2%포인트 높다. $\mathbf e_A=(1,0,0)^\top$라 두면 이 견해에 따른 조정계수 벡터와 사후 평균은

$$
\mathbf k_A=\frac{\tau\Omega\mathbf e_A}{\tau\Omega_{AA}+.02^2}.
$$

$$
\boldsymbol\mu_{GS}=\boldsymbol\pi+\mathbf k_A(.14-\pi_A).
$$

분모는 **A 평균의 prior 분산과 견해 오차분산의 합**이다. A 자신의 조정계수만 계산하면

$$
k_{A,A}=\frac{.004(.0256)}{.004(.0256)+.02^2}
\simeq .20382.
$$

따라서 $\mu_{GS,A}=(1-.20382)\pi_A+.20382(.14)\simeq.12407$이다. prior 평균 약 12%에서 출발해, 두 전망 사이 간격의 약 20.4%만큼 견해 14% 쪽으로 움직인다. 견해의 오차분산이 0에 가까워지면 이 계수는 1에, 매우 커지면 0에 가까워진다. 두 전망 중 더 신뢰하는 쪽에 더 큰 가중치를 주는 것이다.

A와 함께 움직이는 B·C의 평균도 prior 공분산 $\tau\Omega_{BA}$, $\tau\Omega_{CA}$를 통해 조정된다. A에 대한 견해만 반영한 전체 평균은 약 $(.1241,.1016,.0807)^\top$이다. 두 상대 견해를 함께 반영하면 약 $(.1164,.0957,.0849)^\top$이다. 후자의 경우 B와 C의 prior 격차 약 2%포인트가 견해에서 제시한 1%포인트에 가까워진다.

## 13. 새 평균에서 접점 비중을 다시 구하기

사후 평균을 얻은 뒤에는 앞 장의 접점 문제로 돌아간다. 여기서는 **평균 전망을 갱신하고 수익률 공분산 $\Omega$는 유지**하는 선택 규칙을 쓴다. 평균 자체의 추정 불확실성을 나타내는 $\Lambda^{-1}$과 실현 수익률의 위험을 나타내는 $\Omega$를 혼동하지 않아야 한다.

$\mathbf e_{GS}=\boldsymbol\mu_{GS}-r_f\mathbf1$라 하면, 정규화 분모가 양수일 때 위험자산 내부의 접점 비중은

$$
\mathbf w_{GS}=
\frac{\Omega^{-1}\mathbf e_{GS}}{\mathbf1^\top\Omega^{-1}\mathbf e_{GS}},
\qquad \mathbf1^\top\mathbf w_{GS}=1.
$$

A에 대한 견해를 반영하면 비중은 대략 $(.572,.264,.163)^\top$이고, 두 상대 견해를 반영하면 $(.527,.214,.259)^\top$이다. 첫 경우 A의 비중은 시장 기준 55.5%보다 높아진다. 둘째 경우 C의 비중도 높아지는데, **모든 자산의 공분산을 함께 고려해** 최적화했기 때문이다. 계좌 전체에서 위험자산에 얼마를 넣을지는 별도의 위험회피 정도로 결정한다.

## 14. 성과평가에서는 비교 기준을 먼저 정한다

같은 실현수익률이라도 총변동성, 시장 beta, 기준지수와의 차이 중 어느 위험을 부담했는지에 따라 평가가 달라진다. 여기서 $r_{p,t}$는 포트폴리오, $r_{b,t}$는 벤치마크, $r_{m,t}$는 시장 수익률이다. 사전에 예상한 $E[R]$와 실제 표본에서 계산한 평균 $\bar r$도 구분한다. 이후의 지표는 **과거 성과를 요약**하며 그 값만으로 운용 능력이 미래에도 지속된다고 결론낼 수 없다.

## 15. 수동 운용과 능동 운용의 비교 대상

수동 운용은 선택한 지수를 합리적인 비용으로 따라가는 것이 목표다. 능동 운용은 종목·업종 선택이나 시장 노출 시점의 변경으로 벤치마크보다 나은 성과를 추구한다. 전자는 **지수와 얼마나 비슷하게 움직였는지**, 후자는 **어떤 위험을 부담해 얼마의 초과수익을 냈는지**를 따져야 한다. 지수의 구성, 배당 재투자, 수수료, 환헤지 기준이 다르면 같은 이름의 지수를 비교해도 결과가 달라질 수 있다.

## 16. 추적오차와 회귀 설명력은 다른 양이다

벤치마크 대비 수익률(active return)을 $a_t=r_{p,t}-r_{b,t}$라 하면 통상 **tracking error**는 $TE=\operatorname{sd}(a_t)$다. 분산의 전개식에서

$$
TE^2=\sigma_p^2+\sigma_b^2-2\operatorname{Cov}(R_p,R_b).
$$

지수를 설명변수로 한 단순회귀의 $R^2=\rho_{pb}^2$도 지수와의 동조성을 보여 주지만, 추적오차와 동일하지 않다. $R_p=2R_b$라면 $R^2=1$인데 $TE=\sigma_b$다. 복제의 정확성을 평가할 때는 벤치마크 대비 평균 수익률, $TE$, $R^2$를 함께 살펴야 한다. 첫 값은 비용 등으로 생기는 지속적인 수익률 차이를, 나머지 두 값은 서로 다른 측면의 동조성을 보여 준다. 운용 제약이나 비용도 지수와의 차이를 만든다.

## 17. Sharpe ratio: 총위험 대비 보상

같은 기간의 실현 자료로 $\widehat{SR}_p=(\bar r_p-\bar r_f)/s_p$를 계산한다. 분모 $s_p$는 **총수익률의 표준편차**다. 앞 장의 CML에서는 효율적 계좌가 주어진 총위험에서 가장 높은 기대수익을 제공하므로, 같은 기준의 계좌와 기간을 비교할 때 Sharpe ratio가 유용하다.

다만 큰 Sharpe ratio만으로 종목 선택 능력을 확인할 수는 없다. 차입이나 옵션의 비선형 손익 구조도 평균과 표준편차를 바꾼다. 자산 가격을 드물게 평가해 기록상 변동이 작게 나타나면 분모가 낮아져 비율이 높아 보일 수도 있다. 표본이 짧거나 수익률에 자기상관이 있으면 추정 불확실성도 함께 고려한다.

## 18. Jensen의 alpha: 시장위험을 감안한 초과수익

CAPM의 SML은 $E[R_p]-r_f=\beta_p(E[R_M]-r_f)$다. 실현 표본에서 시장 초과수익을 $x_{m,t}=r_{m,t}-r_{f,t}$, 포트폴리오 초과수익을 $x_{p,t}=r_{p,t}-r_{f,t}$라 하고 절편을 포함해 회귀하면

$$
x_{p,t}=\alpha_p+\beta_p x_{m,t}+\varepsilon_t.
$$

$$
\widehat\alpha_p=\bar x_p-\widehat\beta_p\bar x_m.
$$

회귀의 정규방정식에서 잔차 평균이 0이므로 두 번째 식이 나온다. $\widehat\alpha_p>0$은 **그 표본의 시장 beta로 설명한 평균을 웃돌았다**는 뜻이다. 그림에서 SML 위의 A와 아래의 B는 이러한 비교를 나타낸다. 유의한 능력인지 판단하려면 추정오차, 선택한 시장지수, 위험요인의 누락도 검토해야 한다.

## 19. Information ratio: 벤치마크 대비 위험과 보상

같은 벤치마크 $b$를 기준으로 $a_t=r_{p,t}-r_{b,t}$라 정의하면 $\widehat{IR}=\bar a/s_a$다. 포트폴리오와 지수의 비중 차이를 $\mathbf d=\mathbf w_p-\mathbf w_b$라 하고 같은 자산집합의 수익률을 사용하면 $R_p-R_b=\mathbf d^\top\mathbf R$이므로

$$
IR=\frac{\mathbf d^\top\boldsymbol\mu}
{\sqrt{\mathbf d^\top\Omega\mathbf d}}
\quad\text{(사전 기대값 기준)}.
$$

분자는 **벤치마크 대비 기대 초과수익**, 분모는 **그 초과수익의 표준편차**다. Jensen의 alpha는 시장 beta를 조정한 회귀 절편이고, information ratio의 분자는 벤치마크와의 수익률 차이이므로 일반적으로 같지 않다. 두 운용의 IR을 비교하려면 벤치마크와 측정 기간을 같게 맞춰야 한다.

## 20. Treynor–Mazuy: 수익률 곡선의 볼록성

시장 초과수익을 $x_t=r_{m,t}-r_{f,t}$라 하면 이 모형은 포트폴리오 초과수익을 $r_{p,t}-r_{f,t}=\alpha+\beta x_t+\gamma x_t^2+\varepsilon_t$로 회귀한다. 아래에서는 $E[\varepsilon_t\mid x_t]=0$을 가정한다. 시장 초과수익이 어떤 값이든 그때의 평균 오차가 0이라는 뜻이다. 이 가정이 있어야 회귀곡선을 시장수익률별 조건부 평균으로 읽을 수 있다. 이차항을 넣어 OLS로 추정한 것만으로 이 조건이 보장되지는 않는다. 이 가정 아래 시장 민감도는

$$
\frac{\partial E[r_{p,t}-r_{f,t}\mid x_t]}{\partial x_t}
=\beta+2\gamma x_t.
$$

$$
\frac{\partial^2 E[r_{p,t}-r_{f,t}\mid x_t]}{\partial x_t^2}=2\gamma.
$$

$\gamma>0$이면 시장수익률이 높을수록 기울기가 커지는 **볼록한 수익률 관계**다. 상승 전에 시장 노출을 키우고 하락 전에 줄이는 운용과 일치할 수 있다. 그러나 옵션 보유 같은 정적인 비선형 노출도 볼록성을 만들 수 있으므로 회귀계수만으로 시점 선택 능력을 확정할 수 없다.

## 21. Henriksson–Merton: 상승·하락 구간의 두 beta

같은 $x_t$에 대해 $r_{p,t}-r_{f,t}=\alpha+\beta x_t+\gamma\max(x_t,0)+\varepsilon_t$라 놓는다. 앞과 같이 $E[\varepsilon_t\mid x_t]=0$을 가정하면 오른쪽의 꺾인 직선이 조건부 평균이다. $x_t<0$에서는 $\max(x_t,0)=0$이므로 예측수익의 기울기는 $\beta$다. $x_t>0$에서는 $(\beta+\gamma)x_t$가 되므로 기울기는 $\beta+\gamma$다.

$$
\beta_{\mathrm{down}}=\beta,\qquad
\beta_{\mathrm{up}}=\beta+\gamma.
$$

$$
\gamma=\beta_{\mathrm{up}}-\beta_{\mathrm{down}}.
$$

$\gamma>0$이면 시장 초과수익이 양수인 구간에서 beta가 더 크다. 절단점 $x=0$은 **시장수익률이 무위험 수익률과 같아지는 지점**이며, 단순히 달력상 상승장·하락장을 나누는 기준과 같지 않을 수 있다. 검정에는 표본 크기와 비선형 상품 노출을 함께 고려한다.

## 22. 다음 단계: 현금흐름 전망과 가치평가

여기까지는 미래 수익률의 평균과 공분산을 입력으로 포트폴리오를 선택했다. 기업 분석에서는 **미래에 얼마가 지급되는지**와 **그 지급액에 어떤 할인율을 적용하는지**를 따로 추정한다. 일정 성장 배당의 단순한 예에서 $D_t=D_1(1+g)^{t-1}$, 요구수익률 $r>g$라면 등비급수로

$$
P_0=\sum_{t=1}^{\infty}\frac{D_1(1+g)^{t-1}}{(1+r)^t}
=\frac{D_1}{r-g}.
$$

분모의 $r$을 CAPM 같은 요구수익률 모형과 연결할 수 있지만, 가격은 배당 전망 $D_1,g$에도 민감하다. 수익률 모형과 기업의 현금흐름 분석이 만나는 지점이다.
