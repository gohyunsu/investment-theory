## 1. 시장균형에서 투자 견해와 성과평가로

시장 비중은 관측할 수 있지만 기대수익률은 추정해야 한다. Black–Litterman은 시장 비중과 일치하는 기대수익률에서 출발해, 투자 견해를 신뢰하는 만큼 전망을 조정한다. 운용이 끝난 뒤에는 총위험·시장 노출·벤치마크 대비 위험을 기준으로 성과를 평가한다.

## 2. Black–Litterman 모형의 출발점

**Prior**는 새 견해를 반영하기 전의 수익률 전망이다. Black–Litterman에서는 시장 비중이 최적이 되도록 기대수익률을 역산해 prior의 평균으로 삼는다.

A가 B보다 높게 오를 것이라는 근거가 약하면, 두 자산의 기대수익률 차이를 시장에서 구한 값에서 조금만 조정한다. 근거가 약한 견해일수록 오차분산을 크게 잡는다.

## 3. 네 단계의 계산 순서

[시장 비중에 맞는 평균을 역산](#s07)한 뒤, [$P\boldsymbol\mu\approx\mathbf Q$로 견해를 표현](#s10)한다. 전망의 불확실성을 반영한 [사후 평균](#s11)을 [비중 계산](#s13)에 사용한다.

## 4. 평균·분산 최적화가 평균 추정에 민감한 이유

공분산 $\Omega$가 양의 정부호이고 차입·공매도 제약이 없을 때 [위험자산 수요](#s07)는 $\mathbf z^*=\gamma^{-1}\Omega^{-1}(\boldsymbol\mu-r_f\mathbf1)$다. 위험회피계수 $\gamma$와 공분산을 고정하면 전망의 변화는 다음과 같이 비중에 반영된다.

$$
\Delta\mathbf z^*=\gamma^{-1}\Omega^{-1}\Delta\boldsymbol\mu.
$$

변동성이 비슷하고 상관이 높은 두 주식을 서로 반대 방향으로 담으면 공통 변동이 상쇄된다. 행렬로는 $\Omega\mathbf u=\lambda\mathbf u$인 단위 방향의 분산이 $\mathbf u^\top\Omega\mathbf u=\lambda$다. 그 방향의 전망을 $\varepsilon\mathbf u$만큼 바꾸면 $\Omega^{-1}\mathbf u=\mathbf u/\lambda$이므로 비중은 $\varepsilon\mathbf u/(\gamma\lambda)$만큼 바뀐다. 추정한 분산이 작을수록 같은 전망 오차가 더 큰 거래로 이어진다.

## 5. 시장 비중을 평균 추정의 기준점으로 삼기

[CAPM의 시장청산](05.html#s15)에서 공통 위험자산 비중은 시가총액 비중 $\mathbf w_M$와 일치했다. 여기서는 그 비중을 그대로 두고 기대수익률을 역으로 구한다. 이 비중에서 자산을 조금 더 담을 때 분산이 얼마나 늘어나는지에 따라, 그 자산을 보유하는 데 필요한 기대 초과수익을 구한다.

## 6. 수요에서 균형으로, 다시 새 수요로

시장 비중에서 역산한 평균 $\boldsymbol\pi$와 견해를 반영한 평균 $\boldsymbol\mu_{GS}$를 비교한다. 공분산과 위험회피계수를 고정하면 비중의 변화는 $\gamma^{-1}\Omega^{-1}(\boldsymbol\mu_{GS}-\boldsymbol\pi)$다. B와 C에 대한 상대 견해도 $\Omega^{-1}$을 거쳐 계좌 전체의 비중에 영향을 준다.

## 7. 균형 기대수익률과 위험회피계수 유도

위험자산에 $\mathbf z$, 무위험자산에 $1-\mathbf1^\top\mathbf z$를 배정한다. $\mathbf e=\boldsymbol\mu-r_f\mathbf1$라 하면 위험회피계수가 $\gamma>0$인 투자자는 $\mathbf z^\top\mathbf e-\gamma\mathbf z^\top\Omega\mathbf z/2$를 최대화한다. 공분산이 양의 정부호이고 거래 제약이 없으면 일계조건 $\mathbf e=\gamma\Omega\mathbf z$가 유일한 해를 준다. 시장을 대표하는 위험회피계수를 $\delta$로 놓고 수요가 시장 비중 $\mathbf w_M$과 일치하게 만드는 **균형 기대 총수익률**을 $\boldsymbol\pi$라 한다.

$$
\mathbf z^*=\gamma^{-1}\Omega^{-1}\mathbf e,
\qquad
\boldsymbol\pi=r_f\mathbf1+\delta\Omega\mathbf w_M.
$$

시장의 비중으로 두 번째 식을 가중하면 $\mathbf w_M^\top\mathbf1=1$이므로 $\mu_M-r_f=\delta\sigma_M^2$다. 시장의 양의 기대 프리미엄으로 $\delta=(\mu_M-r_f)/\sigma_M^2=S_M/\sigma_M$를 정한다. 이는 [CAPM에서 시장분산 한 단위에 붙는 보상](05.html#s16)과 같다. 개별 자산의 균형 초과수익률은 $\boldsymbol\pi-r_f\mathbf1$이다.

## 8. 역산한 평균으로 원래 시장 비중을 복원하기

균형 평균 $\boldsymbol\pi$를 같은 공분산의 수요식에 넣으면 $\Omega$가 역행렬과 상쇄된다.

$$
\mathbf z^*(\boldsymbol\pi)
=\gamma^{-1}\Omega^{-1}(\delta\Omega\mathbf w_M)
=\frac{\delta}{\gamma}\mathbf w_M.
$$

$\gamma=\delta$에서는 계좌 전체를 시장포트폴리오에 넣는다. $\gamma$가 달라지면 시장과 같은 구성으로 매수하되 위험자산 투자액만 바뀐다. 새 견해가 위험자산의 구성 자체를 어떻게 바꾸는지 비교할 때는 같은 공분산을 사용한다.

## 9. 세 자산의 균형 평균을 숫자로 검산하기

세 자산의 시장 비중은 $\mathbf w_M=(.555,.275,.170)^\top$, 무위험 수익률은 $r_f=.05$다. 시장 표준편차 $\sigma_M=\sqrt{\mathbf w_M^\top\Omega\mathbf w_M}\simeq.12049$와 설정한 $S_M=.4789$에서 $\delta\simeq3.9745$를 얻는다.

$$
\Omega=\begin{pmatrix}.0256&.0096&.00448\\.0096&.0225&.0063\\.00448&.0063&.0196\end{pmatrix}.
$$

$$
\boldsymbol\pi=.05\mathbf1+3.9745\Omega\mathbf w_M
\simeq\begin{pmatrix}.11999\\.10003\\.08001\end{pmatrix}.
$$

무위험 수익률 5%에 A·B·C의 위험프리미엄 약 7·5·3%포인트를 각각 더한 결과다. $[\Omega\mathbf w_M]_i=\operatorname{Cov}(R_i,R_M)$이므로 A에 가장 큰 프리미엄이 붙은 이유는 시장과의 공분산이 가장 크기 때문이다.

## 10. 절대 견해와 상대 견해를 행렬로 표현하기

자산이 $N$개이고 견해가 $J$개이면, $P$는 $J\times N$ 행렬이고 $\mathbf Q$는 길이가 $J$인 열벡터다. $P$의 각 행에 비교할 자산을 지정하고, $\mathbf Q$에 전망값을 적는다. 오차 $\boldsymbol\varepsilon\sim N(\mathbf0,\Sigma_v)$를 더해 $\mathbf Q=P\boldsymbol\mu+\boldsymbol\varepsilon$로 쓴다.

A의 기대수익률이 14%라는 절대 견해에는 행 $(1,0,0)$과 값 $.14$를 넣는다. 견해 오차의 표준편차가 2%포인트라면 분산은 $.02^2$다. A가 B보다 2%포인트, B가 C보다 1%포인트 높다는 상대 견해에는 빼는 자산에 $-1$을 쓴다.

$$
P=\begin{pmatrix}1&-1&0\\0&1&-1\end{pmatrix},
\qquad \mathbf Q=\begin{pmatrix}.02\\.01\end{pmatrix}.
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
&+\frac12(\mathbf Q-P\boldsymbol\mu)^\top
\Sigma_v^{-1}(\mathbf Q-P\boldsymbol\mu).
\end{aligned}
$$

이를 $\boldsymbol\mu$로 미분하면

$$
\begin{aligned}
\nabla\ell
={}&(\tau\Omega)^{-1}(\boldsymbol\mu-\boldsymbol\pi)\\
&-P^\top\Sigma_v^{-1}(\mathbf Q-P\boldsymbol\mu).
\end{aligned}
$$

각 차이에 곱하는 공분산의 역행렬을 **정밀도(precision)**라 한다. 예를 들어 견해 하나의 오차분산이 작으면 같은 크기의 전망 차이에도 $\ell$이 더 크게 증가한다. $\boldsymbol\mu$에 곱해진 항을 모으면

$$
\begin{aligned}
\Lambda&=(\tau\Omega)^{-1}+P^\top\Sigma_v^{-1}P,\\
\mathbf h&=(\tau\Omega)^{-1}\boldsymbol\pi+P^\top\Sigma_v^{-1}\mathbf Q.
\end{aligned}
$$

일계조건은 $\Lambda\boldsymbol\mu=\mathbf h$다. 양의 정부호인 prior 정밀도에 양의 준정부호인 견해 정밀도를 더했으므로 $\Lambda$는 양의 정부호다. 완전제곱하면 유일한 최빈점 $\Lambda^{-1}\mathbf h$을 중심으로 하는 정규밀도가 나온다. 따라서 그 점이 사후 평균이다.

$$
\boldsymbol\mu\mid\mathbf Q\sim N(\boldsymbol\mu_{GS},\Lambda^{-1}),
\qquad \boldsymbol\mu_{GS}=\Lambda^{-1}\mathbf h.
$$

조정행렬 $K=\tau\Omega P^\top(P\tau\Omega P^\top+\Sigma_v)^{-1}$를 쓰면 같은 사후 평균을 균형 평균에서 얼마나 이동했는지로 읽을 수 있다.

$$
\boldsymbol\mu_{GS}=\boldsymbol\pi+K(\mathbf Q-P\boldsymbol\pi).
$$

$\mathbf Q-P\boldsymbol\pi$는 기존 전망에서 얼마나 벗어난 견해인지, $K$는 그 차이 중 얼마를 각 자산의 평균에 반영할지를 나타낸다. 기존 전망과 견해가 같으면 평균은 그대로다. [견해 하나를 반영하는 경우](#s12)에는 견해 오차의 분산을 줄이면 해당 전망에 더 가까워진다.

## 12. 절대·상대 견해를 숫자로 반영하기

이 예는 $T=251$에서 $\tau=1/(T-1)=.004$를 사용한다. 같은 분포의 독립 관측치로 표본평균을 구하면 공분산은 $\Omega/T$다. 여기서는 그 크기를 참고해 prior의 불확실성을 정했다. A의 평균이 14%라는 견해는 prior의 A 평균 약 12%보다 2%포인트 높다. 단위벡터 $\mathbf u_A=(1,0,0)^\top$를 쓰면 조정계수와 사후 평균은

$$
\mathbf k_A=\frac{\tau\Omega\mathbf u_A}{\tau\Omega_{AA}+.02^2},
\qquad \boldsymbol\mu_{GS}=\boldsymbol\pi+\mathbf k_A(.14-\pi_A).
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

이하에서 $r_{p,t}$는 포트폴리오, $r_{b,t}$는 벤치마크, $r_{M,t}$는 시장의 기간 수익률이다. 사전에 예상한 $E[R]$와 이미 관측한 수익률의 표본평균 $\bar r$를 구분한다.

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

기간별로 무위험수익률을 빼서 $x_{p,t}=r_{p,t}-r_{f,t}$를 만든다. 표본 Sharpe ratio는 $\widehat S_p=\bar x_p/s_{x,p}$이며 $s_{x,p}>0$이어야 한다. $r_{f,t}$가 모든 기간에 같으면 같은 상수를 빼므로 분모는 총수익률의 표준편차 $s_p$와 같다.

같은 무위험금리로 조달하며 동일한 전략에 매기 고정 비중 $y>0$를 적용하면 $x_{c,t}=y x_{p,t}$다. 평균과 표준편차가 함께 $y$배가 되어 Sharpe ratio는 같다. 옵션을 포함한 전략에도 포지션 전체를 같은 배수로 늘리면 이 성질이 적용된다. 차입금리가 더 높거나 비중이 시기마다 바뀌면 초과수익을 같은 상수 $y$로 묶을 수 없다.

## 18. Jensen의 alpha: 시장위험을 감안한 초과수익

[시장 모형의 절편](05.html#s24)을 펀드의 실현 자료에 적용하면 Jensen의 alpha를 얻는다. 먼저 $x_{M,t}=r_{M,t}-r_{f,t}$와 $x_{p,t}=r_{p,t}-r_{f,t}$를 만들고 절편을 포함해 회귀한다.

$$
x_{p,t}=\alpha_p+\beta_p x_{M,t}+\varepsilon_t.
$$

$$
\widehat\alpha_p=\bar x_p-\widehat\beta_p\bar x_M.
$$

절편을 포함하면 표본 잔차의 평균이 0이다. 그래서 식을 기간에 걸쳐 평균하면 펀드의 초과수익에서 같은 beta를 가진 시장 노출의 보상만큼 뺀 값이 $\widehat\alpha_p$다. 시장과 펀드의 평균 초과수익이 각각 5%, 6%이고 beta가 1.2라면, 펀드가 시장보다 1%포인트 더 벌었어도 alpha는 0이다. 양의 추정치가 나오면 표본오차와 기준 시장의 적절성도 살핀다.

## 19. Information ratio: 벤치마크 대비 위험과 보상

벤치마크 대비 평균 수익률 $\bar a$를 [tracking error](#s16) $s_a>0$으로 나누면 표본 information ratio $\widehat{IR}=\bar a/s_a$다. 같은 양의 초과성과를 냈다면 벤치마크와의 차이가 더 안정적인 전략의 IR이 높다.

기초 비중을 고정한 펀드와 벤치마크가 같은 자산으로 구성되고 각각의 비중 합이 1이라 하자. 차이 $\mathbf d=\mathbf w_p-\mathbf w_b$의 합은 0이다. 더 담은 종목이 덜 담은 종목보다 높은 수익을 내면 액티브 수익률 $R_p-R_b=\mathbf d^\top\mathbf R$가 높아진다. 그 표준편차가 양수일 때 사전 IR은

$$
IR=\frac{\mathbf d^\top\boldsymbol\mu}
{\sqrt{\mathbf d^\top\Omega\mathbf d}}.
$$

Jensen의 alpha는 시장 beta로 설명한 수익을 먼저 뺀다. IR에서는 선택한 벤치마크와 비중이 다른 데서 생긴 수익을 차이의 변동성으로 평가한다. IR끼리 비교할 때도 벤치마크와 기간을 맞춘다.

## 20. Treynor–Mazuy: 수익률 곡선의 볼록성

시장과 포트폴리오의 한 기간 초과수익을 $X=R_M-r_f$, $Y=R_p-r_f$로 둔다. 시장 움직임별 평균 펀드 수익률이 이차식이라고 가정하면, $f(x)=E[Y\mid X=x]=\alpha+\beta x+\kappa x^2$이다. 관측한 두 수익률에서 이 식을 적합한다.

$$
f'(x)=\beta+2\kappa x,\qquad f''(x)=2\kappa.
$$

$\kappa>0$이면 시장 초과수익이 높은 상태에서 펀드의 기울기가 가팔라진다. 같은 $\alpha,\beta$를 가진 직선과는 $x=0$에서 만나고, 거기서 멀어질수록 $\kappa x^2$만큼 벌어진다. 이 패턴은 사전에 시장 노출을 조정한 운용과 옵션을 계속 보유한 운용에서 모두 나타날 수 있다. 시장과 펀드 수익률을 소수에서 % 숫자로 바꾸면 $100f(x/100)$이 새 식이 되어 $\kappa$의 값은 $1/100$로 줄어든다.

## 21. Henriksson–Merton: 상승·하락 구간의 두 beta

앞과 같은 시장·펀드 초과수익 $X,Y$를 쓰되, 조건부 평균을 $f(x)=\alpha+\beta x+\kappa\max(x,0)$로 놓는다. $x<0$에서는 추가 항이 0이고, $x>0$에서는 $\kappa x$가 더해진다.

$$
\beta_{\mathrm{down}}=\beta,\qquad
\beta_{\mathrm{up}}=\beta+\kappa,\qquad
\kappa=\beta_{\mathrm{up}}-\beta_{\mathrm{down}}.
$$

두 직선은 시장수익률이 무위험금리와 같은 $x=0$에서 만난다. 그때 펀드의 예측 초과수익률은 $\alpha$다. 그림처럼 $\kappa>0$이면 그 기준을 넘을 때 기울기가 더 커진다.

## 22. 다음 단계: 현금흐름 전망과 가치평가

요구수익률 $k$는 미래 현금을 오늘의 가격으로 바꾸는 데 쓰인다. 매년 일정한 비율 $g>-1$로 늘어나는 배당을 $k>g$로 할인하고, 먼 미래의 할인된 매각가격이 0에 수렴하면 $P_0=D_1/(k-g)$다. 동일한 배당 전망에서도 요구수익률이 높으면 오늘 가격은 내려간다. [배당과 주가의 유도](07.html#s35)에서 이익 유보가 성장률 $g$로 이어지는 조건까지 함께 확인한다.
