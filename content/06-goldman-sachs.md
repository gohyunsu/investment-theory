## 1. 시장균형에서 투자 견해와 성과평가로

투자자는 미래 수익률을 관측할 수 없어서 전망을 바탕으로 비중을 정한다. 전망에 조금만 오차가 있어도 비중이 크게 달라진다면 어디서 출발해야 할까? Black–Litterman은 시장이 보유한 비중에서 기준 전망을 구한다. 이어 운용이 끝난 뒤에는 총위험, 시장 노출, 벤치마크 대비 변동 중 무엇을 기준으로 성과를 평가할지 살펴본다.

## 2. Black–Litterman 모형의 출발점

Black–Litterman 모형은 **시장 비중을 합리적인 기준점으로 삼아** 기대수익률을 추정한다. 먼저 투자자가 그 비중을 보유하려면 각 자산에 얼마의 기대수익률이 필요할지 역산한다. 이렇게 구한 균형 기대수익률을 새로운 정보를 반영하기 전의 전망인 prior로 삼고, 여기에 투자 견해(views)를 반영한다.

예를 들어 A가 B보다 더 오를 것이라는 전망의 근거가 약하면, 시장에서 출발한 A와 B의 기대수익률 차이를 조금만 바꾼다. 전망을 얼마나 반영할지는 뒤에서 견해 오차의 분산으로 표현한다.

## 3. 네 단계의 계산 순서

균형 평균 $\boldsymbol\pi$는 **시장 비중을 재현하는 전망**이다. 투자자가 새로 얻은 견해는 $P\boldsymbol\mu\approx Q$로 나타낸다. 견해와 기준점이 다르면 각 정보의 불확실성을 비교해 사후 평균 $\boldsymbol\mu_{GS}$를 구한다. 이 새 평균을 최적화에 넣어 비중을 계산한다.

## 4. 평균·분산 최적화가 평균 추정에 민감한 이유

무위험자산을 포함한 평균·분산 문제의 위험자산 수요는 $\mathbf w^*=\delta^{-1}\Omega^{-1}(\boldsymbol\mu-r_f\mathbf1)$이다. 공분산과 $\delta$를 고정한 채 평균 전망을 $\Delta\boldsymbol\mu$만큼 바꾸면

$$
\Delta\mathbf w^*=\delta^{-1}\Omega^{-1}\Delta\boldsymbol\mu.
$$

$\Omega$의 작은 고유값은 해당 자산 조합의 분산이 작다는 뜻이다. 그 방향에서 역행렬은 작은 기대수익률 차이를 크게 확대한다. 예를 들어 두 주식이 거의 같이 움직이면 하나를 사고 다른 하나를 같은 금액만큼 공매도했을 때 공통 변동이 상쇄된다. 모형은 이 거래의 위험을 낮게 보기 때문에, 예상 수익률 차이가 조금만 생겨도 큰 롱·숏 비중을 요구할 수 있다.

## 5. 시장 비중을 평균 추정의 기준점으로 삼기

시장 시가총액에서 얻은 비중을 $\mathbf w_{eq}$라 하자. 이 비중을 현재 균형에서 투자자들이 보유하려는 위험자산 조합으로 해석한다. 공분산 $\Omega$는 자산끼리 함께 움직이는 방식, $r_f$는 무위험 수익률을 나타낸다. 위험회피계수는 $\delta>0$이며, 클수록 같은 위험에 더 큰 보상을 요구한다. 이제 투자자의 최적 수요가 $\mathbf w_{eq}$가 되게 하는 평균 $\boldsymbol\pi$를 찾는다.

## 6. 수요에서 균형으로, 다시 새 수요로

시장 비중에서 역산한 균형 평균을 $\boldsymbol\pi$라 하면 $\mathbf w^*(\boldsymbol\pi)=\mathbf w_{eq}$가 성립한다. 투자 견해를 반영한 뒤에는 새 평균 $\boldsymbol\mu_{GS}$로 비중 $\mathbf w^*(\boldsymbol\mu_{GS})$를 구한다. 두 비중의 차이가 견해를 반영하기 위해 시장보다 어느 자산을 더 담거나 덜 담는지를 보여 준다.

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

사후밀도는 이 점을 중심으로 대칭인 정규밀도다. 완전제곱으로 확인하는 과정은 아래에 있다.

$$
\boldsymbol\mu\mid Q\sim N(\boldsymbol\mu_{GS},\Lambda^{-1}),
\qquad \boldsymbol\mu_{GS}=\Lambda^{-1}\mathbf h.
$$

정밀도가 큰 방향에서는 평균을 조금만 바꿔도 사후밀도가 빠르게 줄어든다. 견해가 더하는 $P^\top\Sigma_v^{-1}P$는 각 방향에 새로 들어온 정보의 정밀도를 나타낸다.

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

따라서 $\mu_{GS,A}=(1-.20382)\pi_A+.20382(.14)\simeq.12407$이다. prior 평균 약 12%에서 출발해, 두 전망 사이 간격의 약 20.4%만큼 견해 14% 쪽으로 움직인다. 견해의 오차분산이 0에 가까워지면 이 계수는 1에, 매우 커지면 0에 가까워진다.

A와 함께 움직이는 B·C의 평균도 prior 공분산 $\tau\Omega_{BA}$, $\tau\Omega_{CA}$를 통해 조정된다. A에 대한 견해만 반영한 전체 평균은 약 $(.1241,.1016,.0807)^\top$이다. 두 상대 견해를 함께 반영하면 약 $(.1164,.0957,.0849)^\top$이다. 후자의 경우 B와 C의 prior 격차 약 2%포인트가 견해에서 제시한 1%포인트에 가까워진다.

## 13. 새 평균에서 접점 비중을 다시 구하기

사후 평균을 얻은 뒤에는 앞 장의 접점 문제로 돌아간다. 여기서는 **평균 전망을 갱신하고 수익률 공분산 $\Omega$는 유지**하는 선택 규칙을 쓴다. 평균 자체의 추정 불확실성을 나타내는 $\Lambda^{-1}$과 실현 수익률의 위험을 나타내는 $\Omega$를 혼동하지 않아야 한다.

$\mathbf e_{GS}=\boldsymbol\mu_{GS}-r_f\mathbf1$라 하면, 정규화 분모가 양수일 때 위험자산 내부의 접점 비중은

$$
\mathbf w_{GS}=
\frac{\Omega^{-1}\mathbf e_{GS}}{\mathbf1^\top\Omega^{-1}\mathbf e_{GS}},
\qquad \mathbf1^\top\mathbf w_{GS}=1.
$$

A에 대한 견해를 반영하면 비중은 대략 $(.572,.264,.163)^\top$이고, 두 상대 견해를 반영하면 $(.527,.214,.259)^\top$이다. 절대 견해를 반영하면 A의 비중은 시장 기준 55.5%를 웃돈다. 상대 견해를 반영하면 B와 C의 수익률 격차가 줄어들고 C의 기대수익률 추정치가 올라, 이 예에서는 C 비중이 17.0%에서 25.9%로 커진다. 비중의 변화는 세 자산의 새 전망과 공분산을 함께 적용한 결과다. 계좌 전체의 위험자산 투자액은 위험회피 정도에 따라 정한다.

## 14. 성과평가에서는 비교 기준을 먼저 정한다

두 펀드가 모두 10%를 벌어도 같은 성과로 평가할 필요는 없다. 한 펀드는 시장 노출이 높아 시장 상승의 혜택을 받았고, 다른 펀드는 시장 노출을 낮게 유지하면서 같은 수익을 냈을 수 있다. 평가할 때는 **총변동성**, **시장 beta**, **벤치마크와의 차이** 가운데 어떤 위험을 기준으로 삼는지 먼저 정한다.

이하에서 $r_{p,t}$는 포트폴리오, $r_{b,t}$는 벤치마크, $r_{m,t}$는 시장의 기간 수익률이다. 사전에 예상한 $E[R]$와 이미 관측한 수익률의 표본평균 $\bar r$를 구분한다.

## 15. 수동 운용과 능동 운용의 비교 대상

패시브 운용의 목표는 선택한 지수를 낮은 비용으로 따라가는 것이다. 액티브 운용은 종목·업종 비중이나 시장 노출을 바꾸어 같은 벤치마크보다 나은 성과를 노린다. 가령 지수가 8% 올랐을 때 두 펀드가 모두 7.8%를 벌었다면, 수수료를 감안한 지수 복제에는 합리적일 수 있지만 초과성과를 추구한 펀드는 그 기간 목표에 못 미쳤다.

비교할 때는 벤치마크의 배당 포함 여부와 통화·환헤지 기준을 펀드와 맞춘다. 같은 이름의 지수라도 이 기준에 따라 수익률이 달라진다.

## 16. 추적오차와 회귀 설명력은 다른 양이다

기간별 벤치마크 대비 수익률을 $a_t=r_{p,t}-r_{b,t}$라 하면 **tracking error**는 $TE=\operatorname{sd}(a_t)$다. 수익률 차이의 분산을 전개하면 다음과 같다.

$$
TE^2=\sigma_p^2+\sigma_b^2-2\operatorname{Cov}(R_p,R_b).
$$

지수 수익률의 정확히 두 배를 내는 $R_p=2R_b$에서는 두 수익률이 늘 같은 방향에서 움직여, 절편을 포함한 단순회귀의 $R^2=\rho_{pb}^2$는 1이다. 하지만 차이는 매번 지수 수익률만큼 나므로 $TE=\sigma_b$다. 반대로 지수보다 매 기간 수수료만큼 낮은 펀드는 평균 차이가 음수여도 그 차이가 일정하면 tracking error가 0이다. 지수 추종 성과를 볼 때 평균 차이와 변동성을 함께 확인한다.

## 17. Sharpe ratio: 총위험 대비 보상

같은 기간의 실현 자료로 $\widehat{SR}_p=(\bar r_p-\bar r_f)/s_p$를 계산한다. 분모 $s_p$는 **총수익률의 표준편차**다. 이 식은 같은 기간의 무위험 수익률이 일정한 경우 초과수익률의 표준편차를 써도 같다. 무위험 수익률이 기간별로 달라지고 초과수익률로 성과를 측정한다면 분모도 초과수익률의 표준편차로 계산한다.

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

시장 초과수익을 $x_t=r_{m,t}-r_{f,t}$라 하면 이 모형은 포트폴리오 초과수익을 $r_{p,t}-r_{f,t}=\alpha+\beta x_t+\gamma x_t^2+\varepsilon_t$로 회귀한다. 시장 초과수익을 고정했을 때 평균 오차가 0이라는 $E[\varepsilon_t\mid x_t]=0$을 가정한다. 이 가정 아래 이차식이 시장수익률별 조건부 평균이고, 기울기와 그 변화율은 다음과 같다.

$$
\frac{\partial E[r_{p,t}-r_{f,t}\mid x_t]}{\partial x_t}
=\beta+2\gamma x_t.
$$

$$
\frac{\partial^2 E[r_{p,t}-r_{f,t}\mid x_t]}{\partial x_t^2}=2\gamma.
$$

$\gamma>0$이면 시장수익률이 높을수록 기울기가 커지는 **볼록한 수익률 관계**다. 상승 전에 시장 노출을 키우고 하락 전에 줄이는 운용과 일치할 수 있다. 옵션처럼 계속 보유한 자산도 볼록한 손익을 만들 수 있으므로, 원인을 판단하려면 실제로 시장 노출을 조정했는지도 확인한다.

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

투자자가 요구하는 수익률을 구한 다음에는 기업이 주주에게 지급할 현금흐름을 추정한다. 매년 배당이 일정한 비율로 성장해 $D_t=D_1(1+g)^{t-1}$이고 요구수익률 $r>g$라면, 배당의 현재가치는 다음과 같다.

$$
P_0=\sum_{t=1}^{\infty}\frac{D_1(1+g)^{t-1}}{(1+r)^t}
=\frac{D_1}{r-g}.
$$

같은 기업도 배당 전망이 좋아지면 가격이 오를 수 있고, 위험이 커져 요구수익률이 올라가면 가격이 하락할 수 있다. 다음 장에서는 이 두 경로를 실제 기업의 주가배수와 연결한다.
