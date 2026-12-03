## 1. 시장균형에서 투자 견해와 성과평가로

시장 비중은 관측할 수 있지만 기대수익률은 추정해야 한다. Black–Litterman은 시장 비중과 일치하는 기대수익률에서 출발해, 투자 견해를 신뢰하는 만큼 전망을 조정한다. 운용이 끝난 뒤에는 총위험·시장 노출·벤치마크 대비 위험을 기준으로 성과를 평가한다.

## 2. Black–Litterman 모형의 출발점

**Prior**는 새 견해를 반영하기 전의 수익률 전망이다. Black–Litterman에서는 시장 비중이 최적이 되도록 기대수익률을 역산해 prior의 평균으로 삼는다.

A가 B보다 높게 오를 것이라는 근거가 약하면, 두 자산의 기대수익률 차이를 시장에서 구한 값에서 조금만 조정한다. 근거가 약한 견해일수록 오차분산을 크게 잡는다.

## 3. 네 단계의 계산 순서

[시장 비중에 맞는 평균을 역산](#s07)한 뒤, [$P\boldsymbol\mu\approx Q$로 견해를 표현](#s10)한다. 각 전망의 불확실성을 반영해 [사후 평균을 구하고](#s11), 그 평균을 넣어 [위험자산 비중을 다시 계산](#s13)한다.

## 4. 평균·분산 최적화가 평균 추정에 민감한 이유

공분산 $\Omega$가 양의 정부호이고 차입·공매도 제약이 없을 때 위험자산 수요는 $\mathbf w^*=\delta^{-1}\Omega^{-1}(\boldsymbol\mu-r_f\mathbf1)$이다. 양의 위험회피계수 $\delta$와 공분산을 그대로 두고 기대수익률을 $\Delta\boldsymbol\mu$만큼 바꾸면 비중 변화는 다음과 같다.

$$
\Delta\mathbf w^*=\delta^{-1}\Omega^{-1}\Delta\boldsymbol\mu.
$$

두 주식이 거의 같이 움직이면 하나를 사고 다른 하나를 같은 금액만큼 공매도할 때 공통 변동이 상쇄된다. 이처럼 분산이 작은 방향에서는 공분산행렬의 고유값은 작고 역행렬의 고유값은 크다. 결과적으로 두 기대수익률의 차이를 조금만 잘못 추정해도 차이 거래의 규모가 크게 바뀔 수 있다.

## 5. 시장 비중을 평균 추정의 기준점으로 삼기

[CAPM의 시장청산](05.html#s15)에서 공통 위험자산 비중은 시가총액 비중 $\mathbf w_{eq}$와 일치했다. 여기서는 그 비중을 그대로 두고 기대수익률을 역으로 구한다. 이 비중에서 자산을 조금 더 담을 때 분산이 얼마나 늘어나는지에 따라, 그 자산을 보유하는 데 필요한 기대 초과수익을 구한다.

## 6. 수요에서 균형으로, 다시 새 수요로

시장 비중에서 역산한 균형 평균을 $\boldsymbol\pi$라 하면 $\mathbf w^*(\boldsymbol\pi)=\mathbf w_{eq}$가 성립한다. 투자 견해를 반영한 뒤에는 새 평균 $\boldsymbol\mu_{GS}$로 비중 $\mathbf w^*(\boldsymbol\mu_{GS})$를 구한다. 두 비중의 차이가 견해를 반영하기 위해 시장보다 어느 자산을 더 담거나 덜 담는지를 보여 준다.

## 7. 균형 기대수익률과 위험회피계수 유도

위험자산 비중을 $\mathbf w$로 두고 나머지 $1-\mathbf1^\top\mathbf w$는 무위험자산에 둔다. $\boldsymbol\mu_e=\boldsymbol\mu-r_f\mathbf1$라 하면 최대화할 값은 $\mathbf w^\top\boldsymbol\mu_e-\frac{\delta}{2}\mathbf w^\top\Omega\mathbf w$이다. $\delta>0$, $\Omega$가 양의 정부호이고 차입·공매도 제약이 없으면 목적함수가 엄격히 오목해 일계조건 $\boldsymbol\mu_e-\delta\Omega\mathbf w=0$이 유일한 최대를 준다. 먼저 최적 비중을 풀고, 그 비중을 시장 비중과 같게 놓아 평균을 역산한다.

$$
\mathbf w^*=\delta^{-1}\Omega^{-1}\boldsymbol\mu_e,
\qquad
\boldsymbol\pi=r_f\mathbf1+\delta\Omega\mathbf w_{eq}.
$$

두 번째 식에 시장 비중 $\mathbf w_{eq}^\top$를 곱한다. 비중 합이 1이고 $\mu_M=\mathbf w_{eq}^\top\boldsymbol\pi$, $\sigma_M^2=\mathbf w_{eq}^\top\Omega\mathbf w_{eq}$이므로 $\mu_M-r_f=\delta\sigma_M^2$다. 따라서 $\delta=(\mu_M-r_f)/\sigma_M^2=SR_M/\sigma_M$이다. 여기서 $SR_M=(\mu_M-r_f)/\sigma_M$이다. [CAPM의 균형식](05.html#s16)과 마찬가지로 이 $\delta$는 시장분산 한 단위당 요구하는 위험프리미엄이다. 이 장의 $\boldsymbol\pi$에는 무위험 수익률이 포함되므로, 균형 **초과**수익률을 읽으려면 $r_f\mathbf1$을 뺀다.

## 8. 역산한 평균으로 원래 시장 비중을 복원하기

역산할 때 $\boldsymbol\pi-r_f\mathbf1=\delta\Omega\mathbf w_{eq}$가 되도록 평균을 골랐다. 이 평균을 **같은 공분산과 위험회피계수**로 최적 수요식에 넣으면 두 값이 각각 역행렬과 역수로 상쇄된다.

$$
\mathbf w^*(\boldsymbol\pi)
=\delta^{-1}\Omega^{-1}(\boldsymbol\pi-r_f\mathbf1)
=\mathbf w_{eq}.
$$

이 검산이 맞아야 시장 비중에서 벗어나는 정도를 견해의 효과로 읽을 수 있다. 기준 전망과 투자 결정에 서로 다른 공분산이나 위험회피계수를 쓰면, 견해가 없어도 계좌 전체에서 각 위험자산이 차지하는 비중이 달라질 수 있다.

## 9. 세 자산의 균형 평균을 숫자로 검산하기

세 자산의 시장 비중은 $\mathbf w_{eq}=(.555,.275,.170)^\top$, 무위험 수익률은 $r_f=.05$다. 시장 표준편차 $\sigma_M=\sqrt{\mathbf w_{eq}^\top\Omega\mathbf w_{eq}}\simeq.12049$와 설정한 $SR_M=.4789$에서 $\delta\simeq3.9745$를 얻는다.

$$
\Omega=\begin{pmatrix}.0256&.0096&.00448\\.0096&.0225&.0063\\.00448&.0063&.0196\end{pmatrix}.
$$

$$
\boldsymbol\pi=.05\mathbf1+3.9745\Omega\mathbf w_{eq}
\simeq\begin{pmatrix}.11999\\.10003\\.08001\end{pmatrix}.
$$

무위험 수익률 5%에 A·B·C의 위험프리미엄 약 7·5·3%포인트를 각각 더한 결과다. $[\Omega\mathbf w_{eq}]_i=\operatorname{Cov}(R_i,R_M)$이므로 A에 가장 큰 프리미엄이 붙은 이유는 시장과의 공분산이 가장 크기 때문이다.

## 10. 절대 견해와 상대 견해를 행렬로 표현하기

자산이 $N$개이고 견해가 $J$개이면, $P$는 $J\times N$ 행렬이고 $Q$는 길이가 $J$인 열벡터다. $P$의 각 행에는 기대수익률을 뽑거나 비교하는 방법을, $Q$의 같은 위치에는 그 비교의 전망값을 적는다. 오차 $\boldsymbol\varepsilon\sim N(\mathbf0,\Sigma_v)$를 더해 $Q=P\boldsymbol\mu+\boldsymbol\varepsilon$로 쓴다.

A의 기대수익률이 14%라는 절대 견해는 $P=(1,0,0)$, $Q=.14$다. 오차의 표준편차가 2%포인트라면 $\Sigma_v=(.02)^2$다. A가 B보다 2%포인트, B가 C보다 1%포인트 높다는 상대 견해에는 빼는 자산에 $-1$을 쓴다.

$$
P=\begin{pmatrix}1&-1&0\\0&1&-1\end{pmatrix},
\qquad Q=\begin{pmatrix}.02\\.01\end{pmatrix}.
$$

$$
\Sigma_v=\begin{pmatrix}.005^2&0\\0&.003^2\end{pmatrix}.
$$

이 공분산행렬은 견해 오차의 표준편차가 0.5·0.3%포인트이고 서로 무상관인 경우다. 같은 자료에 기대는 견해의 오차가 함께 움직인다면 비대각 원소에도 그 공분산을 넣는다.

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

$Q-P\boldsymbol\pi$는 기존 전망을 바꿀 근거가 얼마나 큰지, $K$는 그 차이를 자산별 전망에 얼마나 반영하는지 나타낸다. [견해가 하나인 예](#s12)에서는 견해의 오차분산이 줄어들수록 해당 견해에 더 가까워진다. 다른 자산의 평균도 견해 대상과의 공분산에 따라 움직인다.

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

사후 평균을 [접점 비중식](04.html#s14)에 넣는다. 이 예에서는 **평균 전망만 갱신하고 미래 수익률의 공분산 $\Omega$는 고정**한다. 견해가 얼마나 정확한지는 사후 공분산 $\Lambda^{-1}$에 반영된다. 미래 수익률 자체의 변동에 평균 추정오차까지 포함하는 방법은 아래 해설에서 다룬다.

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

같은 기간의 펀드와 벤치마크 수익률을 빼면 액티브 수익률 $a_t=r_{p,t}-r_{b,t}$를 얻는다. 표본에서 이 차이의 표준편차 $s_a$가 추정한 **tracking error**다. 모형의 tracking error $TE$는 [포트폴리오 분산식](02.html#s21)에 계수 $1,-1$을 넣어 구한다.

$$
TE^2=\sigma_p^2+\sigma_b^2-2\operatorname{Cov}(R_p,R_b).
$$

지수 수익률의 정확히 두 배를 내는 $R_p=2R_b$에서는 두 수익률이 늘 같은 방향에서 움직여, 절편을 포함한 단순회귀의 $R^2=\rho_{pb}^2$는 1이다. 하지만 차이는 매번 지수 수익률만큼 나므로 $TE=\sigma_b$다. 반대로 지수보다 매 기간 수수료만큼 낮은 펀드는 평균 차이가 음수여도 그 차이가 일정하면 tracking error가 0이다. 지수 추종 성과를 볼 때 평균 차이와 변동성을 함께 확인한다.

## 17. Sharpe ratio: 총위험 대비 보상

기간별로 무위험 수익률을 빼서 $x_{p,t}=r_{p,t}-r_{f,t}$를 만든다. 표본 Sharpe ratio는 이 **초과수익률**의 평균 $\bar x_p$를 표준편차 $s_x>0$으로 나눈 값이다. 모든 기간에 $r_{f,t}=r_f$라면 수익률에서 같은 상수를 빼는 셈이어서 산포는 그대로다. 이 경우에는 총수익률의 표준편차 $s_p$를 써서 $\widehat{SR}_p=(\bar r_p-r_f)/s_p$로 계산해도 된다.

다만 큰 Sharpe ratio만으로 종목 선택 능력을 확인할 수는 없다. 차입이나 옵션의 비선형 손익 구조도 평균과 표준편차를 바꾼다. 자산 가격을 드물게 평가해 기록상 변동이 작게 나타나면 분모가 낮아져 비율이 높아 보일 수도 있다. 표본이 짧거나 수익률에 자기상관이 있으면 추정 불확실성도 함께 고려한다.

## 18. Jensen의 alpha: 시장위험을 감안한 초과수익

[시장 모형의 절편](05.html#s24)을 펀드의 실현 자료에 적용하면 Jensen의 alpha를 얻는다. 먼저 $x_{m,t}=r_{m,t}-r_{f,t}$와 $x_{p,t}=r_{p,t}-r_{f,t}$를 만들고 절편을 포함해 회귀한다.

$$
x_{p,t}=\alpha_p+\beta_p x_{m,t}+\varepsilon_t.
$$

$$
\widehat\alpha_p=\bar x_p-\widehat\beta_p\bar x_m.
$$

절편을 포함하면 표본 잔차의 평균이 0이므로 평균 초과수익에서 시장으로 설명한 부분을 빼면 $\widehat\alpha_p$가 된다. 예를 들어 시장과 펀드가 각각 평균 5%포인트와 6%포인트의 초과수익을 얻었어도 beta가 1.2라면 alpha는 0이다. 양의 추정치가 나오면 표본오차와 기준 시장의 적절성도 살핀다.

## 19. Information ratio: 벤치마크 대비 위험과 보상

벤치마크 대비 평균 수익률 $\bar a$를 [tracking error](#s16) $s_a>0$으로 나누면 표본 information ratio $\widehat{IR}=\bar a/s_a$가 된다. 두 전략이 벤치마크를 평균적으로 같은 폭만큼 앞섰다면, 매 기간의 격차가 더 일정한 전략의 IR이 높다.

같은 자산 집합에서 기초 비중을 고정하고 $\mathbf d=\mathbf w_p-\mathbf w_b$라 두자. 양의 $d_i$는 벤치마크보다 더 담은 자산, 음의 $d_i$는 덜 담은 자산을 뜻한다. 액티브 수익률 $R_p-R_b=\mathbf d^\top\mathbf R$의 기대값과 표준편차로 사전 IR을 구한다.

$$
IR=\frac{\mathbf d^\top\boldsymbol\mu}
{\sqrt{\mathbf d^\top\Omega\mathbf d}}
\quad\text{(사전 기대값 기준)}.
$$

Jensen의 alpha는 시장 beta로 설명한 수익을 먼저 뺀다. IR에서는 선택한 벤치마크와 비중이 다른 데서 생긴 수익을 차이의 변동성으로 평가한다. IR끼리 비교할 때도 벤치마크와 기간을 맞춘다.

## 20. Treynor–Mazuy: 수익률 곡선의 볼록성

시장 초과수익을 $x_t=r_{m,t}-r_{f,t}$라 하면 이 모형은 포트폴리오 초과수익을 $r_{p,t}-r_{f,t}=\alpha+\beta x_t+\gamma x_t^2+\varepsilon_t$로 회귀한다. 시장 초과수익을 고정했을 때 평균 오차가 0이라는 $E[\varepsilon_t\mid x_t]=0$을 가정한다. 이 가정 아래 이차식이 시장수익률별 조건부 평균이고, 기울기와 그 변화율은 다음과 같다.

$$
\frac{\partial E[r_{p,t}-r_{f,t}\mid x_t]}{\partial x_t}
=\beta+2\gamma x_t.
$$

$$
\frac{\partial^2 E[r_{p,t}-r_{f,t}\mid x_t]}{\partial x_t^2}=2\gamma.
$$

$\gamma>0$이면 시장수익률이 높을수록 기울기가 커지는 **볼록한 수익률 관계**다. 상승 전에 시장 노출을 키우고 하락 전에 줄이는 운용과 일치할 수 있다. 옵션을 계속 보유해도 비슷한 곡선이 나올 수 있으므로 실제로 시장 노출을 조정했는지 확인한다. 시장과 포트폴리오 초과수익률을 둘 다 소수에서 % 숫자로 바꾸면 $\beta$는 같고 $\gamma$의 수치는 $1/100$로 줄어든다. 두 펀드의 $\gamma$를 비교할 때 수익률 단위를 맞추는 이유다.

## 21. Henriksson–Merton: 상승·하락 구간의 두 beta

시장 초과수익률을 $x_t$라 두고 $r_{p,t}-r_{f,t}=\alpha+\beta x_t+\gamma\max(x_t,0)+\varepsilon_t$로 표현한다. $E[\varepsilon_t\mid x_t]=0$이면 오차를 뺀 식이 조건부 평균이다. $x_t<0$에서는 추가 항이 0이고, $x_t>0$에서는 $\gamma x_t$가 더해진다.

$$
\beta_{\mathrm{down}}=\beta,\qquad
\beta_{\mathrm{up}}=\beta+\gamma.
$$

$$
\gamma=\beta_{\mathrm{up}}-\beta_{\mathrm{down}}.
$$

$\gamma>0$이면 시장수익률이 무위험 수익률을 웃도는 구간에서 펀드가 시장 변화에 더 크게 반응한다. 꺾이는 점 $x_t=0$은 시장 수익률이 무위험 수익률과 같을 때다. 옵션처럼 시장 방향에 따라 손익이 달라지는 자산도 기울기의 차이를 만들 수 있다.

## 22. 다음 단계: 현금흐름 전망과 가치평가

투자자가 요구하는 수익률을 구한 다음에는 기업이 주주에게 지급할 현금흐름을 추정한다. 배당이 매년 $g>-1$의 비율로 변해 $D_t=D_1(1+g)^{t-1}$이고 일정한 요구수익률 $r$이 $g$보다 높다면, 배당의 현재가치는 다음과 같다.

$$
P_0=\sum_{t=1}^{\infty}\frac{D_1(1+g)^{t-1}}{(1+r)^t}
=\frac{D_1}{r-g}.
$$

할인한 배당의 공비는 $(1+g)/(1+r)$다. 요구수익률이 성장률보다 높아 공비가 1보다 작을 때 먼 미래 배당의 현재가치가 작아져 합이 수렴한다. [기업가치 평가](07.html#s35)에서는 여기서 $r$로 쓴 주주의 요구수익률을 $k$로 적고, 배당의 성장률 $g$는 이익 유보와 재투자 수익률에서 도출한다.
