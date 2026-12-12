## 01-intro/5 | 현재가치 공식의 적용 범위

두 기간 뒤 확정 지급액 $CF_2$는 2기간 만기의 연복리 현물금리 $y_2$를 써서 $PV=CF_2/(1+y_2)^2$로 할인한다. 여러 지급일이 있으면 날짜마다 해당 만기의 할인계수를 적용한다. [채권 가격과 금리 민감도](#s11)

한 기간 뒤 가능한 상태가 $s=1,\ldots,S$이고, 상태 $s$에서만 1원을 주는 청구권의 오늘 가격이 $q_s$라고 하자. 모든 지급액을 이 청구권들로 복제할 수 있다면 무차익 가격은 $P_0=\sum_s q_sCF_s$다. 어느 상태에서든 1원을 주는 무위험 청구권의 가격은 $\sum_s q_s=1/(1+r_f)$다. **모든** 지급액에 $P_0=E[CF]/(1+r_f)$를 적용하려면 각 상태의 가격이 발생확률 $h(s)$에 비례해 $q_s=h(s)/(1+r_f)$여야 한다. 일반적으로는 $m_s=q_s/h(s)$를 정의해 $P_0=E[m_sCF_s]$로 쓴다. 여기서 $h(s)>0$인 상태만 고려한다. $E[m]=1/(1+r_f)$이므로 공분산을 전개하면 $P_0=E[CF]/(1+r_f)+\operatorname{Cov}(m,CF)$다. $m$이 큰 불황에 대체로 많이 지급하면 공분산 항이 양수여서 같은 기대 지급액에 더 높은 가격을 매긴다. [불황에 지급하는 계약의 가격](05.html#s21)에서 이 효과를 숫자로 볼 수 있다.

## 01-intro/8 | 청구권의 우선순위와 혼합증권

기업 자산을 처분해 80을 회수했는데 채권자에게 70을 지급해야 한다면, 단순한 청산 예에서 먼저 채권자에게 70을 지급하고 보통주 주주에게 10이 남는다. 회수액이 60이라면 보통주에는 0이 남고 채권자도 손실을 본다. 이 **지급 순위** 때문에 보통주를 잔여청구권이라 부른다. 실제 우선순위에는 담보권, 법적 비용, 여러 종류의 채무가 더해진다.

전환사채는 고정 지급 약속과 주식으로 바꿀 권리를 함께 가진다. 따라서 '채권'이라는 이름만으로 금리 위험만 판단할 수 없다. 기업 주가가 오르면 전환권의 가치가 커지고, 신용이 나빠지면 채권 부분의 가치가 떨어질 수 있다. 상품을 분류한 다음 **지급액을 구성 요소로 분해**하면 위험이 보인다.

## 01-intro/11 | 채권의 금리 민감도를 직접 미분하기

만기 $T$의 무이표채가 만기에 $F$를 지급하고 연복리 수익률이 $y$라면 $P(y)=F(1+y)^{-T}$다. 미분하면 $dP/dy=-TF(1+y)^{-T-1}=-TP/(1+y)$이므로, 가격에 대한 상대 민감도는 $-(1/P)dP/dy=T/(1+y)$다. 금리가 1%포인트 오를 때 가격의 대략적인 하락률은 이 값에 $.01$을 곱한 것이다. 만기가 길수록 같은 금리 변화에 더 민감한 이유가 수식에 드러난다.

쿠폰채는 여러 날짜의 지급액을 더한 것이므로 각 현금흐름에 같은 논리를 적용해 가중평균한다. 다만 듀레이션은 작은 금리 변화의 **일차 근사**다. 변화 폭이 커지면 가격 곡선의 굽음, 곧 컨벡시티를 고려해야 한다. 채권을 만기까지 보유할 계획이라도 중간에 팔거나 담보로 쓸 가능성이 있다면 시가 변동은 중요하다.

연복리 수익률이 모든 만기에 같고 현금흐름이 $CF_t\ge0$인 쿠폰채는 $P(y)=\sum_{t=1}^T CF_t(1+y)^{-t}$다. 각 항을 미분한 뒤 가격으로 나누면 다음의 수정듀레이션이 나온다.

$$
\omega_t=\frac{CF_t/(1+y)^t}{P(y)}.
$$

$$
-\frac{P'(y)}{P(y)}
=\frac{1}{1+y}\sum_{t=1}^T t\,\omega_t.
$$

$\omega_t$는 각 지급액의 현재가치가 채권가격에서 차지하는 몫이며 합이 1이다. 따라서 $D_{\mathrm{Mac}}=\sum_t t\omega_t$는 지급시점의 현재가치 가중평균이고, 수정듀레이션은 $D_{\mathrm{mod}}=D_{\mathrm{Mac}}/(1+y)$다. 테일러 전개로 $\Delta P/P\approx-D_{\mathrm{mod}}\Delta y+\tfrac12[P''(y)/P(y)](\Delta y)^2$다. 일차항은 가격 변화의 방향과 크기를, 이차항은 큰 금리 변화에서 직선 근사가 빗나가는 정도를 설명한다.

## 01-intro/13 | 콜옵션의 만기 손익과 복제 가격

행사가격 $K=100$, 프리미엄 $C_0=8$인 콜은 만기 주가가 120이면 20을 지급한다. 금리 효과를 생략하면 손익은 12이고 주가가 80이면 손익은 −8이다. 정확한 만기 시점의 손익에는 프리미엄의 기회비용도 포함된다. 한 기간 무위험수익률이 $r_f$라면 손익은 $\max(S_T-K,0)-(1+r_f)C_0$이고 손익분기 주가는 $K+(1+r_f)C_0$다.

옵션 가격은 같은 지급액을 만드는 포트폴리오의 비용으로 구할 수 있다. 오늘 주가가 $S_0$이고 만기에는 $S_u>S_d$인 두 값 중 하나가 나온다고 하자. 배당과 거래비용은 없으며, 같은 금리 $r_f>-1$로 차입과 대출을 할 수 있고 공매도도 가능하다고 가정한다. 콜의 지급액은 $C_u=\max(S_u-K,0)$, $C_d=\max(S_d-K,0)$이다. 주식 $\delta$주와 무위험자산 $B$원의 기말 지급을 두 상태에서 각각 맞추면

$$
\delta S_u+(1+r_f)B=C_u.
$$

$$
\delta S_d+(1+r_f)B=C_d.
$$

두 식을 빼서 $\delta=(C_u-C_d)/(S_u-S_d)$를 얻고, 이를 되넣으면 $B=(S_uC_d-S_dC_u)/[(1+r_f)(S_u-S_d)]$다. 두 상태에서 지급액이 콜과 같으므로 무차익 가격은 $C_0=\delta S_0+B$다. 이를 정리하면

$$
\pi^*=\frac{(1+r_f)S_0-S_d}{S_u-S_d},
$$

$$
C_0=\frac{\pi^*C_u+(1-\pi^*)C_d}{1+r_f}.
$$

두 상태 모두 발생할 가능성이 있다면 무차익 조건은 $S_d<(1+r_f)S_0<S_u$다. 만일 무위험 투자금의 기말 가치 $(1+r_f)S_0$가 $S_u$ 이상이면 주식을 공매도한 돈을 예금해 어느 상태에서도 손실 없이 한 상태에서 이익을 얻는다. 반대로 $(1+r_f)S_0\le S_d$이면 돈을 빌려 주식을 사는 거래가 같은 역할을 한다. 따라서 무차익 시장에서는 $0<\pi^*<1$이다.

$\pi^*$는 실제 상승 확률을 추정한 값이 아니라 **두 자산의 가격과 무차익 조건으로 계산한 가중치**다. 실제 확률이 달라도 동일한 지급액의 복제비용은 같아야 한다. 복제 포트폴리오와 옵션의 가격이 다르면 비싼 것을 팔고 싼 것을 사서, 만기 순지급액은 0인 채 오늘 차익을 얻을 수 있기 때문이다.

예를 들어 $S_0=100$, $(S_u,S_d)=(120,80)$, $K=100$, $r_f=5\%$이면 $(C_u,C_d)=(20,0)$, $\delta=.5$, $B=-38.095$다. 콜 한 개는 주식 반 주를 사고 약 38.095를 빌린 포지션과 두 상태에서 같은 지급액을 내므로 $C_0=50-38.095\simeq11.905$다. 같은 값이 $\pi^*=.625$를 써서 $[.625(20)+.375(0)]/1.05$로도 나온다.

## 01-intro/16 | 유통시장이 발행시장에 주는 간접 효과

기업이 신주 100만 주를 주당 1만원에 발행하면 발행시장에서 조달하는 총액은 비용을 무시할 때 100억원이다. 그다음 기존 주주가 다른 투자자에게 같은 주식을 판 대금은 기업이 다시 받는 돈이 아니다. 그러나 유통시장에서 쉽게 매도할 수 있다면 새 주식을 인수하는 투자자가 요구하는 유동성 보상이 작아질 수 있어 미래 발행 조건에 영향을 준다.

주가는 '기업이 보유한 현금'과도 다르다. 발행 뒤 주가가 오르면 보유 주주의 지분가치가 바뀌지만 기업 금고에 같은 액수의 현금이 자동으로 들어오지 않는다. 추가 발행, 자사주 매각, 담보 조달처럼 별도의 거래가 있어야 현금흐름이 바뀐다.

## 01-intro/17 | 통합 재무상태표의 계산

가계가 현금 100을 새 회사채에 투자하고 기업이 받은 100으로 기계를 구입했다고 하자. 가계에는 회사채 자산 100, 기업에는 기계 자산 100과 회사채 부채 100이 있다. 두 주체를 합치면 회사채 자산과 부채가 서로 지워지고 기계가 남는다. **금융자산 100과 기계 100을 모두 경제 전체의 순자산으로 더하면 100을 중복 계산**한다.

기업의 생산성이 올라 기계가 창출할 미래 현금흐름의 가치가 150으로 재평가될 수는 있다. 경제적 부의 변화는 예상 생산력이나 할인율의 변화에서 나온다. 회계상의 상쇄와 시장가치 변화의 경제적 효과를 함께 이해해야 한다.

## 01-intro/20 | 부채가 투자 전략을 바꾸는 예

보험사가 10년 뒤 확정적인 보험금 100을 지급해야 한다고 하자. 자산만 보아 장기채의 가격 변동이 커 보일 수 있지만, 금리가 하락할 때 보험금 부채의 현재가치도 커진다. 자산과 부채의 금리 민감도를 비슷하게 맞추면 순자산의 변동은 오히려 줄어들 수 있다. 주식 비중이 같은 두 기관이라도 지급 약속의 시점이 다르면 적절한 채권 만기가 달라진다.

은행은 예금자의 단기 인출 요구도 고려해야 하므로 기대수익이 높은 장기 비유동 자산을 무제한 보유할 수 없다. 평균-분산 그래프의 '효율적'이라는 표현은 먼저 정한 투자 가능 집합 안에서만 성립한다. 규제와 유동성 제약을 바꾸면 선택 가능한 점 자체가 달라진다.

## 02-risk-return/7 | 변동성 추정이 VaR를 바꾸는 크기

왼쪽 꼬리확률을 $\alpha$라 하면 정규모형의 수익률 분위수는 $q_\alpha=\mu+z_\alpha\sigma$이고, 손실비율 VaR는 $-q_\alpha$다. 평균을 고정하고 $\alpha<.5$로 두면 $\partial\operatorname{VaR}/\partial\sigma=-z_\alpha>0$이다. 예를 들어 97.5% 신뢰수준에서 변동성 전망이 15%에서 20%로 높아지면 VaR는 $1.96(.20)-.10=29.2\%$가 된다. **위험 추정치의 변화**가 보고하는 손실 경계에 직접 전달된다.

이 관계는 지정한 한 보유기간의 정규분포 가정 아래 성립한다. 월별 입력으로 계산한 값을 연간 손실 한도로 바꾸려면 기간별 수익률의 결합과 상관을 다시 모델링해야 한다.

## 02-risk-return/8 | VaR 바깥의 손실을 보는 방법

손실 $L=-R$이고 $R\sim N(\mu,\sigma^2)$라면 오른쪽 꼬리확률 $\alpha$에 대한 정규모형 ES는 $-\mu+\sigma\phi(z_{1-\alpha})/\alpha$다. 여기서 $\phi$는 표준정규 밀도다. $\mu=.10,\sigma=.15,\alpha=.025$이면 $\phi(1.96)\simeq.05844$이므로 ES는 $-.10+.15(.05844/.025)\simeq25.1\%$다.

이 식의 중간 단계도 확인할 수 있다. 표준정규 $Z$를 새로 잡아 $L=-\mu+\sigma Z$로 분포를 표시하고 $c=z_{1-\alpha}$라 놓으면 $P(Z\ge c)=\alpha$이고 $\phi'(z)=-z\phi(z)$다. 따라서

$$
\begin{aligned}
E[Z\mid Z\ge c]&=\frac{\int_c^\infty z\phi(z)\,dz}{\alpha}
=\frac{\phi(c)}{\alpha},\\
E[L\mid L\ge-\mu+\sigma c]&=-\mu+\sigma\frac{\phi(c)}{\alpha}.
\end{aligned}
$$

손실이 VaR 경계 $v$에 몰리는 이산모형에서는 **가장 나쁜 $\alpha$만큼**을 채워야 한다. $p=P(L>v)$라 하면 경계를 넘는 사건을 전부 넣고 $L=v$에서 $\alpha-p$만큼을 채운다. 예를 들어 손실이 0%, 10%, 20%일 확률이 각각 90%, 8%, 2%라면 95% VaR는 10%다. 95% ES에는 20% 손실의 확률 2%와 10% 손실의 확률 중 3%가 들어가므로 $[.02(.20)+.03(.10)]/.05=14\%$다.

## 02-risk-return/11 | 월간 숫자를 연간 숫자로 바꾸는 조건

월별 단순수익률이 같은 평균 $\mu_m$, 분산 $\sigma_m^2$을 갖고 서로 무상관이라면, 12개월 **합**의 평균은 $12\mu_m$, 표준편차는 $\sqrt{12}\sigma_m$이다. 예를 들어 월표준편차가 5%라면 합의 표준편차는 약 17.3%다. 실제 연간 단순수익률은 $\prod_{t=1}^{12}(1+R_t)-1$이고 합은 그 일차 근사다.

기간별 로그수익률 $\ell_t=\log(1+R_t)$은 정확히 더해진다. 정상 시계열에서 $k$개월 떨어진 두 수익률의 공분산을 $\gamma_k$라 하면, 그 간격을 가진 서로 다른 수익률 쌍은 $T-k$개다. 각 쌍의 교차항이 두 번씩 들어가므로 $L_T=\sum_{t=1}^T\ell_t$의 분산은 다음과 같다.

$$
\operatorname{Var}(L_T)=T\gamma_0+2\sum_{k=1}^{T-1}(T-k)\gamma_k.
$$

로그수익률의 자기공분산이 0이면 $\operatorname{SD}(L_T)=\sqrt T\operatorname{SD}(\ell_t)$다. 양의 자기공분산 항은 장기 변동성을 높인다. 분산만 시기별로 다르고 자기공분산이 0이라면 각 기간의 분산을 더하면 된다. 위기 때 변동성이 커지는 효과와 수익률 자체가 연달아 같은 방향으로 움직이는 효과가 각각 어느 항에 들어가는지 구분할 수 있다.

월별 단순수익률이 독립·동일분포라면 복리 수익률의 평균과 분산도 정확히 구할 수 있다. $a=1+\mu_m$라 하면 $E[1+R_t]=a$, $E[(1+R_t)^2]=a^2+\sigma_m^2$다. 독립성이 있으므로 총증가배율 $G=\prod_{t=1}^T(1+R_t)$의 평균은 $a^T$, 제곱의 평균은 $(a^2+\sigma_m^2)^T$다. 따라서 복리 수익률 $G-1$의 평균은 $a^T-1$, 분산은 $E[G^2]-E[G]^2=(a^2+\sigma_m^2)^T-a^{2T}$다.

## 02-risk-return/15 | 표본분산에서 자유도 하나가 줄어드는 이유

표본평균 주변의 제곱편차를 참평균 주변의 제곱편차로 바꾸어 계산한다. $R_t-\bar R=(R_t-\mu)-(\bar R-\mu)$를 제곱해 더하면 교차항에 $\sum_t(R_t-\mu)=T(\bar R-\mu)$가 들어간다. 따라서

$$
\sum_t(R_t-\bar R)^2
=\sum_t(R_t-\mu)^2-T(\bar R-\mu)^2.
$$

평균이 $\mu$, 유한한 분산이 $\sigma^2$인 독립·동일분포 관측치 $T>1$개에서는 $E[\bar R]=\mu$이고, 독립성 때문에 서로 다른 관측치의 공분산이 0이다. 그러므로

$$
\operatorname{Var}(\bar R)
=\frac{1}{T^2}\sum_t\operatorname{Var}(R_t)
=\frac{\sigma^2}{T}.
$$

제곱편차의 합으로 돌아가면, 실제 평균을 기준으로 계산한 항의 기대값은 $T\sigma^2$다. 여기서 빼는 평균 추정오차 항의 기대값은 $T E[(\bar R-\mu)^2]=T\operatorname{Var}(\bar R)=\sigma^2$다. 따라서

$$
E\!\left[\sum_t(R_t-\bar R)^2\right]=(T-1)\sigma^2,
\qquad E[s^2]=\sigma^2.
$$

$T-1$로 나누는 것은 표본을 반복할 때 생기는 평균적 오차를 보정한다. 수익률에 시계열 의존성이 있으면 $\operatorname{Var}(\bar R)$에 기간 사이의 공분산도 들어가므로 보정의 근거를 다시 확인해야 한다.

## 02-risk-return/18 | 회귀의 설명변동과 잔차변동

절편을 넣어 $y_t=\alpha+\beta x_t+u_t$를 적합한다. 잔차제곱합을 절편과 기울기로 각각 미분하면 $\sum_t\widehat u_t=0$, $\sum_t x_t\widehat u_t=0$이다. 첫 조건으로 $\widehat\alpha=\bar y-\widehat\beta\bar x$를 구하고, 둘째 조건에 대입한다.

$$
\widehat\beta=\frac{\sum_t(x_t-\bar x)(y_t-\bar y)}
{\sum_t(x_t-\bar x)^2}.
$$

따라서 예측값의 편차는 $\widehat y_t-\bar y=\widehat\beta(x_t-\bar x)$이며, 잔차와의 곱을 더하면 0이다. $y_t-\bar y=(\widehat y_t-\bar y)+\widehat u_t$를 제곱해 더할 때 이 교차항이 사라진다. 설명변동과 잔차변동의 합이 총변동이 되는 이유다. 설명변동의 비중 $R^2$는 이 표본에서 직선으로 요약한 변동의 비율이다. 인과효과나 다른 기간의 예측력은 따로 확인해야 한다.

## 02-risk-return/19 | 상관 0의 구체적 반례

$X$가 $-1,0,1$을 같은 확률로 갖고 $Y=X^2$라고 하자. $Y$는 $X$를 알면 완전히 결정되므로 둘은 독립이 아니다. 그러나 $E[X]=0$, $E[XY]=E[X^3]=0$이므로 $\operatorname{Cov}(X,Y)=0$이다. 상관 0은 **직선적인 공동 움직임이 없다**는 뜻이지 관계가 전혀 없다는 뜻이 아님을 보여준다.

금융시장에서도 평상시 수익률의 상관은 낮지만 두 자산이 큰 손실 상태에서 함께 하락할 수 있다. 평균 주변의 상관계수와 꼬리에서의 공동 손실은 다른 질문이다. 분산투자 효과를 평가할 때 산점도의 극단 영역을 함께 보는 이유다.

## 02-risk-return/20 | 상관행렬이 만족해야 하는 조건

상관행렬 $C$는 수익률별로 평균을 빼고 표준편차로 나눈 뒤 구한 공분산행렬이다. 대각선은 1이고, $C$는 대칭이다. 어떤 벡터 $\mathbf a$에 대해서도 $\mathbf a^\top C\mathbf a$는 표준화한 수익률을 $\mathbf a$로 가중해 합한 값의 분산이므로 0 이상이어야 한다. 두 자산에서는 $|\rho|\le1$이면 충분하지만, 자산이 셋 이상이면 쌍별로 범위를 확인하고 행렬 전체도 검사해야 한다.

구체적으로 세 자산의 모든 쌍에 상관 $-.9$를 적으면 각 숫자는 $[-1,1]$에 들어가지만, $\mathbf a=(1,1,1)^\top$에 대해 $\mathbf a^\top C\mathbf a=3+6(-.9)=-2.4$다. 이는 세 수익률을 합친 표준화 포트폴리오의 분산이 음수라는 불가능한 결론이다. **쌍별 범위 검사와 행렬 전체의 양의 준정부호 검사는 별개**다.

## 02-risk-return/21 | 독립 자산 두 개의 분산효과

비중이 각각 절반이고 두 자산의 분산이 같은 $\sigma^2$라면 $\sigma_p^2=.5\sigma^2+.5\operatorname{Cov}(R_1,R_2)$다. 두 자산이 독립이면 공분산이 0이어서 분산은 $\sigma^2/2$, 표준편차는 $\sigma/\sqrt2$가 된다. 두 자산이 완전히 같은 방향으로 움직이면 공분산이 $\sigma^2$여서 전체 분산도 $\sigma^2$다. 같은 자산 수를 보유해도 **공동 움직임**에 따라 분산효과가 달라진다.

## 03-two-assets/7 | 차입금리가 높아질 때 자본배분선

예금으로 운용할 때 7%를 받고 차입할 때 10%를 내는 경우를 보자. $y=1.5$, 위험자산 기대수익 15%라면 계좌의 기대수익은 $1.5(.15)-.5(.10)=17.5\%$다. 차입도 7%에 가능하다고 가정한 직선의 19%보다 1.5%포인트 낮다. **차입·대출 금리의 차이**가 자본배분선의 차입 구간을 꺾는다.

레버리지의 실행 가능성에는 담보도 들어간다. 가격 하락으로 추가 증거금을 내야 하면 만기 손익이 회복되더라도 중간에 강제 매도될 수 있다. 투자자의 유동성 제약은 기대수익·표준편차 두 숫자만으로 표현되지 않는다.

## 03-two-assets/13 | 공매도 제약과 분산이 일정한 경우

완전제곱식에서 분산을 $v>\sigma_G^2$로 고정하고 제곱근을 취하면 $w=w_G\pm\sqrt{(v-\sigma_G^2)/D}$다. 공매도를 금지하면 두 해 중 $[0,1]$에 들어오는 비중만 남는다.

$D=0$이면 $R_1-R_2$가 확정적이어서 비중을 바꿔도 분산이 그대로다. 이 차이가 0이 아니고 거래에 제약과 비용이 없다면, 수익률이 더 높은 자산을 매수하고 다른 자산을 같은 금액만큼 공매도해 초기 순투자금 없이 확정적 이익을 얻는다. $\mu_1=\mu_2$이면 비중에 따라 평균이 변하지 않아, 같은 평균에서 분산이 가장 작은 조합만 효율적이다.

## 03-two-assets/14 | 공분산 추정이 비중을 바꾸는 방향

개별 분산을 고정하고 공분산 $\sigma_{12}$만 조금 바꾼다면 $w_G=(\sigma_2^2-\sigma_{12})/(\sigma_1^2+\sigma_2^2-2\sigma_{12})$의 민감도는

$$
\frac{\partial w_G}{\partial\sigma_{12}}
=\frac{\sigma_2^2-\sigma_1^2}
{(\sigma_1^2+\sigma_2^2-2\sigma_{12})^2}.
$$

둘째 자산의 분산이 더 크면 공분산 전망이 높아질수록 첫째 자산의 최소분산 비중도 높아진다. 두 자산이 비슷하게 움직인다는 정보가 강해질수록 상대적으로 덜 흔들리는 자산에 기댄다는 해석이다. $D$가 작으면 분모가 작아져 비중이 입력 오차에 민감해진다.

## 03-two-assets/16 | 평균·분산 목적식과 기대효용의 연결

기말 부 $W_T=W_0(1+R_p)\sim N(m_W,s_W^2)$이고 투자자의 효용이 $u(W_T)=-\exp(-\gamma_W W_T)$, $\gamma_W>0$라고 하자. 정규분포의 지수적률 $E[e^{tW_T}]=e^{tm_W+t^2s_W^2/2}$에 $t=-\gamma_W$를 대입하면

$$
E[u(W_T)]=-\exp(-\gamma_W m_W+\tfrac12\gamma_W^2s_W^2).
$$

$m_W=W_0(1+\mu_p)$, $s_W^2=W_0^2\sigma_p^2$다. $W_0>0$에서 지수 안을 묶으면

$$
-\gamma_W W_0-\gamma_W W_0
\left(\mu_p-\frac{\gamma_W W_0}{2}\sigma_p^2\right).
$$

음의 지수함수 $-\exp(x)$는 $x$가 작을수록 커진다. 첫 항은 비중과 무관하고 둘째 항의 계수 $-\gamma_W W_0$는 음수이므로, 기대효용을 최대화하는 비중은 괄호 안을 최대화하는 비중과 같다. 따라서 본문의 위험회피계수는 $\gamma=\gamma_W W_0$다. 정규성과 지수효용 중 하나라도 없으면 일반적으로 이 정확한 등가는 성립하지 않는다.

위에서 쓴 정규분포의 지수적률도 완전제곱으로 얻을 수 있다. 표준정규변수 $Z$와 임의의 실수 $u$에 대해 $uz-z^2/2=-(z-u)^2/2+u^2/2$이므로

$$
E[e^{uZ}]
=e^{u^2/2}\int_{-\infty}^{\infty}
\frac{e^{-(z-u)^2/2}}{\sqrt{2\pi}}\,dz
=e^{u^2/2}.
$$

적분 안은 평균이 $u$, 분산이 1인 정규밀도여서 적분값이 1이다. $W_T=m_W+s_WZ$를 넣으면 $E[e^{tW_T}]=e^{tm_W}E[e^{ts_WZ}]=e^{tm_W+t^2s_W^2/2}$가 된다. 이 성질 덕분에 이 모형의 기대효용은 **평균의 보상과 분산의 비용** 두 항만으로 표현된다.

## 03-two-assets/21 | 샤프비율 도함수의 전개와 여러 자산으로의 확장

### 두 자산에서 이차항이 사라지는 과정

$d=e_1-e_2$, $h=\sigma_{12}-\sigma_2^2$라 놓으면 $e=e_2+dw$, $v=Dw^2+2hw+\sigma_2^2$, $v'/2=Dw+h$다. 샤프비율 도함수의 분자 $e'v-ev'/2$를 전개하면

$$
\begin{aligned}
e'v-\tfrac12 ev'
&=d(Dw^2+2hw+\sigma_2^2)\\
&\quad-(e_2+dw)(Dw+h)\\
&=d\sigma_2^2-e_2h+(dh-e_2D)w.
\end{aligned}
$$

$dDw^2$가 서로 상쇄되어 상수항 $q_1=d\sigma_2^2-e_2h$와 $w$의 계수 $-(q_1+q_2)=dh-e_2D$가 남는다. 공분산행렬이 양의 정부호라 분모는 양수이고, $q_1+q_2>0$일 때 분자가 한 번만 양수에서 음수로 바뀐다.

### 여러 자산에서 샤프비율의 상한

두 자산의 미분 결과는 자산이 늘어도 같은 원리로 확장된다. 공분산행렬 $\Omega$가 양의 정부호이고 초과수익 벡터 $\mathbf e=\boldsymbol\mu-r_f\mathbf1$이 0이 아니라고 하자. $\Omega^{1/2}$는 제곱하면 $\Omega$가 되는 대칭행렬이며, $\Omega^{-1/2}$는 그 역행렬이다. $\mathbf a=\Omega^{1/2}\mathbf w$, $\mathbf b=\Omega^{-1/2}\mathbf e$로 놓으면 $\mathbf a^\top\mathbf b=\mathbf w^\top\mathbf e$, $\|\mathbf a\|^2=\mathbf w^\top\Omega\mathbf w$다. 코시–슈바르츠 부등식에 따라

$$
\frac{\mathbf w^\top\mathbf e}{\sqrt{\mathbf w^\top\Omega\mathbf w}}
\le\sqrt{\mathbf e^\top\Omega^{-1}\mathbf e}.
$$

등호는 $\mathbf a$가 $\mathbf b$의 **양의 배수**일 때 성립한다. 즉 $\mathbf w=k\Omega^{-1}\mathbf e$, $k>0$이다. 위험자산 내부 비중의 합을 1로 맞추려면 $d_f=\mathbf1^\top\Omega^{-1}\mathbf e>0$에서 $k=1/d_f$를 택한다. 따라서

$$
\mathbf w_T=\frac{\Omega^{-1}\mathbf e}{d_f},
\qquad d_f=\mathbf1^\top\Omega^{-1}\mathbf e.
$$

$d_f\le0$이면 합계 1이라는 제약과 상한을 달성하는 양의 방향이 맞지 않는다. 이 경우 위의 정규화식을 접점 최대해로 읽을 수 없다. 두 자산 예에서는 $d_f>0$이며, 행렬 공식으로 계산한 비중은 본문의 $(.45840,.54160)$과 일치한다.

## 04-mean-variance/5 | 분산의 미분을 성분별로 검산하기

$\mathbf w^\top\Omega\mathbf w=\sum_i\sum_j w_i\sigma_{ij}w_j$를 $w_k$로 미분하면 $k$가 왼쪽에 있는 항에서 $\sum_j\sigma_{kj}w_j$, 오른쪽에 있는 항에서 $\sum_iw_i\sigma_{ik}$가 나온다. 대칭성 $\sigma_{ik}=\sigma_{ki}$ 때문에 두 합은 같아 $2(\Omega\mathbf w)_k$다. 그래서 벡터 전체의 gradient가 $2\Omega\mathbf w$다.

총비중을 1로 유지하면서 자산 $k$를 더 사려면 다른 자산 $j$를 그만큼 팔아야 한다. $w_k$를 $\varepsilon$만큼 늘리고 $w_j$를 줄일 때 분산의 일차 변화는 $2\varepsilon[(\Omega\mathbf w)_k-(\Omega\mathbf w)_j]$다. 따라서 제약을 무시한 한계위험 $2(\Omega\mathbf w)_k$와 **실제로 자산을 바꿔 담을 때의 한계위험**은 다르다. 최적화에서 예산 제약을 함께 다루는 이유다.

## 04-mean-variance/8 | $\Delta$와 최소해의 조건

$\Omega$가 양의 정부호이면 $\langle\mathbf x,\mathbf y\rangle=\mathbf x^\top\Omega^{-1}\mathbf y$가 내적을 정의한다. 이 내적에서 $A$와 $C$는 각각 $\mathbf1$과 $\boldsymbol\mu$의 길이 제곱, $B$는 둘 사이의 내적이다. 코시-슈바르츠 부등식은 $B^2\le AC$를 준다. 기대수익률 벡터가 모든 성분에서 같지 않으면 두 벡터가 비례하지 않아 $\Delta=AC-B^2>0$이다.

이를 분산 식에 직접 연결하면 $\Delta/A=(\boldsymbol\mu-\mu_G\mathbf1)^\top\Omega^{-1}(\boldsymbol\mu-\mu_G\mathbf1)$이다. 오른쪽은 모든 자산의 기대수익이 같은 값 $\mu_G$에서 벗어난 정도를 $\Omega^{-1}$로 측정한 제곱 길이다. 이것이 0이면 목표 평균을 바꾸는 독립적인 방향이 사라진다.

자산들의 예상 평균이 거의 같아 $\Delta$가 0에 가까우면 승수 $\eta=(Am-B)/\Delta$가 크게 변한다. 작은 평균 차이만으로 높은 목표수익을 만들려면 한 자산을 많이 사고 다른 자산을 많이 공매도해야 할 수 있다. 이때는 **계산 결과의 안정성**과 공매도 가능성을 함께 확인한다.

### 일계조건의 해가 전역 최소인 이유

본문의 해를 $\mathbf w_*$라 하고 같은 비중 합과 목표 평균을 만족하는 다른 비중을 $\mathbf w_*+\mathbf u$라 쓰자. 두 제약 때문에 $\mathbf1^\top\mathbf u=\boldsymbol\mu^\top\mathbf u=0$이다. 분산을 전개하면

$$
(\mathbf w_*+\mathbf u)^\top\Omega(\mathbf w_*+\mathbf u)
=\mathbf w_*^\top\Omega\mathbf w_*+\mathbf u^\top\Omega\mathbf u.
$$

교차항은 일계조건 $\Omega\mathbf w_*=\eta\boldsymbol\mu+\lambda\mathbf1$ 때문에 0이다. $\Omega$가 양의 정부호이면 $\mathbf u\ne0$에서 마지막 항이 양수이므로 다른 모든 허용 비중은 더 큰 분산을 낸다.

## 04-mean-variance/9 | 프런티어의 곡률을 결정하는 거래

[목표수익률에 따른 비중식](#s11)에서 $\mathbf w(m)=\mathbf w_G+(m-\mu_G)\mathbf h$로 쓴다. 방향 $\mathbf h$는 추가 투자금 없이 기대수익을 1만큼 높이므로 $\mathbf1^\top\mathbf h=0$, $\boldsymbol\mu^\top\mathbf h=1$이다. 최소분산 비중은 $\Omega\mathbf w_G=\mathbf1/A$를 만족하므로 교차항 $\mathbf h^\top\Omega\mathbf w_G$는 0이다.

$$
v(m)=v(\mu_G)+(m-\mu_G)^2\mathbf h^\top\Omega\mathbf h.
$$

$\Omega\mathbf h=(A\boldsymbol\mu-B\mathbf1)/\Delta$의 왼쪽에 $\mathbf h^\top$를 곱하면 $\mathbf h^\top\Omega\mathbf h=A/\Delta$다. 즉 $A/\Delta$는 목표수익을 높이는 거래 자체의 분산이다. 같은 1%포인트만큼 목표를 높여도 그 거래가 불안정한 시장에서는 프런티어가 더 가파르게 굽는다.

## 04-mean-variance/10 | 예산 제약만으로 최소분산 비중 증명하기

목표 평균을 거치지 않고도 같은 해를 증명할 수 있다. $\tfrac12\mathbf w^\top\Omega\mathbf w+\lambda(1-\mathbf1^\top\mathbf w)$를 미분하면 $\Omega\mathbf w=\lambda\mathbf1$이고, 합계 조건으로 $\lambda=1/A$다. 총비중만 1인 임의의 다른 비중을 $\mathbf w_G+\mathbf u$로 쓰면 $\mathbf1^\top\mathbf u=0$이고

$$
\begin{aligned}
(\mathbf w_G+\mathbf u)^\top\Omega(\mathbf w_G+\mathbf u)
&=\frac1A+\mathbf u^\top\Omega\mathbf u\\
&\ge\frac1A.
\end{aligned}
$$

교차항은 $\Omega\mathbf w_G=\mathbf1/A$와 $\mathbf1^\top\mathbf u=0$ 때문에 사라진다. 남은 $\mathbf u^\top\Omega\mathbf u$는 음수가 될 수 없으므로, 어떤 허용 비중으로 바꾸어도 GMVP보다 분산을 낮출 수 없다.

## 04-mean-variance/11 | 두 펀드 분리의 조건과 해석

기준 펀드의 기대수익률이 각각 8%, 12%이고 목표가 14%라면, 첫 펀드의 비중은 $t=(.12-.14)/(.12-.08)=-.5$다. 첫 펀드를 자기자본의 절반만큼 공매도하면 두 번째 펀드에 150%를 투자할 수 있다. 무위험자산을 추가하면 [두 기준 펀드의 구성이 바뀐다](05.html#s13).

## 05-capm/15 | 전망이 다를 때 시장이 반영하는 기대수익률

투자자가 모두 같은 양의 정부호 공분산행렬 $\Omega$를 사용하고, 무위험수익률 $r_f$에 차입·대출하며 공매도 제약은 없다고 하자. 투자자 $h$의 기대 초과수익 벡터는 $\mathbf e_h=\boldsymbol\mu_h-r_f\mathbf1$이다. 무위험 비중을 $1-\mathbf1^\top\mathbf z_h$로 두면, 위험자산 비중 $\mathbf z_h$에서 오는 기대 초과수익은 $\mathbf e_h^\top\mathbf z_h$다. 평균·분산 목적함수의 일계조건은 다음과 같다.

$$
\mathbf e_h=\gamma_h\Omega\mathbf z_h,\qquad
\mathbf z_h=\frac{1}{\gamma_h}\Omega^{-1}\mathbf e_h.
$$

위험회피계수 $\gamma_h>0$이므로 Hessian $-\gamma_h\Omega$는 음의 정부호다. 따라서 각 투자자의 전망에서 이 비중이 목적함수를 유일하게 최대화한다.

시장청산에서는 비중에 자산 규모 $W_h$를 곱해 금액을 합산한다. $\mathcal T=\sum_h W_h/\gamma_h$와 $\bar{\mathbf e}=\sum_h (W_h/\gamma_h)\mathbf e_h/\mathcal T$라 두면, 위험자산의 시가총액 벡터 $\mathbf q_M$은

$$
\mathbf q_M=\sum_h W_h\mathbf z_h=\mathcal T\,\Omega^{-1}\bar{\mathbf e}.
$$

같은 1%포인트의 전망 변화라도 자산이 많거나 위험회피도가 낮은 투자자가 더 큰 금액을 움직인다. 그래서 합의 전망의 가중치는 $W_h/\gamma_h$에 비례한다. 시장가치 합계 $V_M=\mathbf1^\top\mathbf q_M>0$로 나누면 $\mathbf w_M=\mathbf q_M/V_M$다. 무위험자산의 순공급이 0일 때는 $V_M=\sum_h W_h$다.

식에 $\Omega$를 곱해 정리하면 $\bar{\mathbf e}=(V_M/\mathcal T)\Omega\mathbf w_M$다. 양변에 $\mathbf w_M^\top$를 곱하면 시장의 합의 기대 초과수익 $\bar e_M=(V_M/\mathcal T)\sigma_M^2$가 나온다. 앞 식에 이 결과를 대입하면

$$
\bar e_i=\frac{\operatorname{Cov}(R_i,R_M)}{\sigma_M^2}\bar e_M
=\beta_i\bar e_M.
$$

시장포트폴리오는 합의 전망에서 최대 Sharpe 방향인 $\Omega^{-1}\bar{\mathbf e}$를 따른다. 개별 투자자가 보는 최대 Sharpe 방향은 $\Omega^{-1}\mathbf e_h$다. 두 방향이 양의 배수 관계일 때 그 투자자에게도 시장이 접점이 된다. [숫자로 확인하기](../exam.html#q-f01)

## 05-capm/16 | 시장의 위험 보상과 투자자의 위험감내도

모든 투자자가 시장포트폴리오를 위험자산 조합으로 선택한다면, [각자의 최적 투자 규모](#s13)는 $y_h=\delta/\gamma_h$다. 종목별 수요를 금액으로 합산하면 위험자산에 들어가는 총액은 $\sum_h W_h y_h$다. 시장청산에서는 이 금액이 위험자산의 총시가 $V_M$과 같으므로

$$
V_M=\delta\sum_h\frac{W_h}{\gamma_h}
\quad\Longrightarrow\quad
\delta=\frac{V_M}{\sum_h W_h/\gamma_h}.
$$

무위험자산의 순공급이 0이면 $V_M=\sum_hW_h$다. 이 경우 $1/\delta$는 개인의 위험감내도 $1/\gamma_h$를 재산으로 가중한 평균이다. 위험감내도가 높은 투자자가 더 많은 자금을 관리하면, 같은 시장분산을 떠안는 데 필요한 위험프리미엄이 낮아진다. 이 비교에서는 위험자산의 총시가와 시장분산을 고정한다.

## 05-capm/24 | 선형 투영의 beta와 잔차 직교성

$X=R_M-r_f$, $Y=R_i-r_f$라 두고 $E[(Y-a-bX)^2]$를 $a,b$에 대해 최소화한다. 유한한 이차적률과 $\operatorname{Var}(X)>0$을 가정한다. $a$에 대한 도함수는 $-2E[Y-a-bX]$이므로 $a=E[Y]-bE[X]$다. 즉 절편을 자유롭게 고르면 잔차의 평균이 0이 된다.

$b$에 대한 도함수는 $-2E[X(Y-a-bX)]$다. 앞의 절편을 넣고 $X$에서 평균을 빼도 잔차와의 곱의 기대값이 같다는 점을 쓰면

$$
\begin{aligned}
0&=E[(X-E[X])\{Y-E[Y]-b(X-E[X])\}]\\
&=\operatorname{Cov}(X,Y)-b\operatorname{Var}(X).
\end{aligned}
$$

따라서 $b=\operatorname{Cov}(X,Y)/\operatorname{Var}(X)=\beta_i$다. $\varepsilon_i=Y-a-\beta_iX$는 $E[\varepsilon_i]=0$, $\operatorname{Cov}(\varepsilon_i,X)=0$을 만족한다. 시장수익률을 선형으로 더 활용해 설명할 수 있는 부분은 모두 $\beta_iX$로 옮겼으므로, 남은 잔차에는 시장과의 선형 공변동이 남지 않는다. 잔차의 변동성은 시장이 급등하거나 급락하는 때에 달라질 수 있다.

이 직교성은 **선형 투영을 정의한 결과**다. CAPM의 균형 조건은 여기에 $a=0$이라는 추가 제약을 준다. 표본에서 추정한 회귀 절편이 0과 얼마나 다른지는 모형을 검토하는 하나의 방법이다.

## 05-capm/26 | 고유충격 사이의 상관과 분산투자

동일 비중으로 $n$개 종목을 보유하자. 잔차 분산은 모두 $\sigma_\varepsilon^2$, 종목 간 잔차 공분산은 모두 $c$라고 가정한다. 분산식에는 자기 자신의 분산 $n$개와 서로 다른 종목의 공분산 $n(n-1)$개가 들어간다. 각각에 비중의 곱 $1/n^2$을 곱하면

$$
\operatorname{Var}\!\left(\frac1n\sum_{i=1}^n\varepsilon_i\right)
=\frac{\sigma_\varepsilon^2}{n}+\frac{n-1}{n}c.
$$

$c=0$이면 잔차의 **분산이** $1/n$로, **표준편차가** $1/\sqrt n$로 줄어든다. 여러 기업이 공통 산업충격을 받아 $c>0$이면 종목을 늘려도 분산은 $c$에 가까워진다. 분산투자가 줄일 수 있는 것은 개별 종목에 분산된 충격이다.

## 05-capm/30 | 시계열과 횡단면에서 CAPM 검정

$x_{i,t}=r_{i,t}-r_{f,t}$를 자산 $i$의 기간별 초과수익이라 하자. 시계열 검정에서는 같은 자산을 여러 기간 관찰한다. $x_{i,t}=\alpha_i+\beta_i x_{M,t}+\varepsilon_{i,t}$에 대응하는 모집단 선형투영에서 잔차의 기댓값은 0이다. $r_f$가 일정하면 양변의 기댓값을 취해 $\mu_i-r_f=\alpha_i+\beta_i(\mu_M-r_f)$를 얻는다. 참 시장포트폴리오로 CAPM이 성립하면 $\alpha_i=0$이다.

횡단면 검정에서는 자산마다 하나의 평균 $\bar x_i$와 시계열에서 얻은 $\widehat\beta_i$를 사용한다.

$$
\bar x_i=\lambda_0+\lambda_1\widehat\beta_i+u_i.
$$

표본평균과 추정 beta에 대응하는 모집단 값이 $\mu_i-r_f$와 $\beta_i$라면, SML은 모집단 절편 $\lambda_0=0$과 기울기 $\lambda_1=\mu_M-r_f$을 예측한다. $\alpha_i$는 한 자산의 벤치마크 대비 기대 초과성과다. $\lambda_0$는 자산들을 가로질러 추정한 가격선에서 beta 0에 대응하는 초과수익이다.

검정 결과에는 추정오차와 선택한 시장 대용지수의 영향이 함께 나타난다. 제약에서 벗어났다는 사실만으로는 지수가 전체 시장을 잘 대변하지 못한 것인지, 시장 beta 이외의 위험에도 보상이 붙는 것인지 구분하기 어렵다. [계산으로 확인하기](../exam.html#q-f02)

## 06-goldman-sachs/11 | 사후밀도의 완전제곱과 두 평균식의 연결

### 밀도가 가장 높은 점과 평균이 같은 이유

본문에서 음의 로그밀도를 최소화한 점은 사후밀도의 **최빈점**이다. $c_0,c_1$을 $\boldsymbol\mu$와 무관한 상수라 쓰면

$$
\ell(\boldsymbol\mu)
=\tfrac12\boldsymbol\mu^\top\Lambda\boldsymbol\mu
-\mathbf h^\top\boldsymbol\mu+c_0.
$$

$\mathbf h=\Lambda\boldsymbol\mu_{GS}$와 대칭성 $\Lambda^\top=\Lambda$를 이용해 가운데 항을 묶으면

$$
\ell(\boldsymbol\mu)
=\tfrac12(\boldsymbol\mu-\boldsymbol\mu_{GS})^\top
\Lambda(\boldsymbol\mu-\boldsymbol\mu_{GS})+c_1.
$$

$\ell$에 마이너스를 붙여 지수로 올리면 사후밀도의 정규분포 꼴이 나온다. 중심은 $\boldsymbol\mu_{GS}$이고, 이차항의 행렬 $\Lambda$는 사후 공분산의 역행렬이다. 그래서 최빈점 $\boldsymbol\mu_{GS}$가 사후 평균과 같다.

### 균형 평균에 조정분을 더하는 식

본문의 두 사후 평균 식이 같은지 일계조건으로 확인할 수 있다. $H=\tau\Omega$, $V=PHP^\top+\Sigma_v$, $\mathbf d=\mathbf Q-P\boldsymbol\pi$라 두면 조정행렬은 $K=HP^\top V^{-1}$이다. 정밀도 행렬 $\Lambda=H^{-1}+P^\top\Sigma_v^{-1}P$에 $HP^\top$를 곱해 정리하면

$$
\Lambda HP^\top=P^\top\Sigma_v^{-1}V.
$$

따라서 $\Lambda K=P^\top\Sigma_v^{-1}$다. 한편 $\mathbf h=H^{-1}\boldsymbol\pi+P^\top\Sigma_v^{-1}\mathbf Q$이므로 $\Lambda\boldsymbol\pi-\mathbf h=-P^\top\Sigma_v^{-1}\mathbf d$다. 두 결과를 더하면

$$
\Lambda(\boldsymbol\pi+K\mathbf d)-\mathbf h=0.
$$

$\Lambda$가 양의 정부호여서 해는 유일하다. 결국 $\Lambda^{-1}\mathbf h=\boldsymbol\pi+K(\mathbf Q-P\boldsymbol\pi)$다.

## 06-goldman-sachs/13 | 평균의 불확실성까지 투자위험에 포함할 때

본문의 비중은 사후 평균을 점추정치로 넣고 공분산 $\Omega$를 유지한다. 평균 추정의 불확실성까지 투자자가 부담하는 위험으로 포함하려면 예측분포를 별도로 구해야 한다. 예를 들어 미래 수익률을 $\mathbf R=\boldsymbol\mu+\mathbf u$로 놓고, $\mathbf u$가 평균과 견해 오차에서 독립이며 $E[\mathbf u]=0$, $\operatorname{Cov}(\mathbf u)=\Omega$라고 가정하자. 그러면 $E[\mathbf R\mid\boldsymbol\mu,\mathbf Q]=\boldsymbol\mu$이고 $\operatorname{Cov}(\mathbf R\mid\boldsymbol\mu,\mathbf Q)=\Omega$다.

전체 공분산 법칙을 적용하면

$$
\begin{aligned}
\operatorname{Cov}(\mathbf R\mid \mathbf Q)
={}&E[\operatorname{Cov}(\mathbf R\mid\boldsymbol\mu,\mathbf Q)\mid \mathbf Q]\\
&+\operatorname{Cov}(E[\mathbf R\mid\boldsymbol\mu,\mathbf Q]\mid \mathbf Q)\\
={}&\Omega+\Lambda^{-1}.
\end{aligned}
$$

첫 항은 평균을 알아도 남는 미래 수익률의 변동이고, 둘째 항은 그 평균을 정확히 모르는 데서 오는 불확실성이다. 이 추가 모형에서 예측분포로 최적화한다면 $\Omega$ 대신 $\Omega+\Lambda^{-1}$을 써야 하므로 본문의 비중과 달라질 수 있다. **평균에 대한 사후분포와 미래 수익률의 예측분포를 구분**해야 두 계산을 일관되게 읽을 수 있다.

## 06-goldman-sachs/18 | Sharpe, Treynor, Jensen은 언제 유용한가

같은 기간의 초과수익과 같은 시장을 사용한다. 펀드가 계좌의 위험자산 전부라면 Sharpe ratio $\widehat S_p=\bar x_p/s_{x,p}$로 고유위험까지 포함한 총위험 대비 보상을 볼 수 있다. 이미 잘 분산된 계좌의 일부라면, beta가 큰 펀드가 단순히 시장위험을 더 부담한 결과인지 따져 보는 편이 유용하다. 이때 Treynor ratio는 beta 한 단위당 초과수익을, Jensen alpha는 실제 beta 수준에서 시장 보상을 초과한 수익을 보여 준다.

$$
T_p=\frac{\bar x_p}{\widehat\beta_p},\qquad
\widehat\alpha_p=\widehat\beta_p(T_p-\bar x_M)\quad(\widehat\beta_p>0).
$$

같은 시장에서 $T_p$가 높아도 $\widehat\beta_p$가 작으면 수익률로 계산한 $\widehat\alpha_p$는 더 작을 수 있다. beta가 0이면 Treynor ratio는 정의되지 않으며, 0에 가깝거나 음수인 경우에는 일반적인 순위 해석이 어렵다. 펀드를 실제로 편입했을 때 추가되는 위험은 기존 계좌와의 공분산에도 달려 있다. [세 지표로 직접 비교하기](../exam.html#q-f03)

## 07-fundamental-valuation/35 | 매각가격에서 배당 현재가치로 연결하기

주가 $P_t$는 $t$기 배당 $D_t$를 지급한 직후의 가격이다. 각 시점의 정보로 계산한 한 기간 요구수익률이 일정한 $k$라면 $P_{t-1}=E_{t-1}[D_t+P_t]/(1+k)$다. 기댓값을 오늘 정보로 한 번 더 취하면 $E_0[E_{t-1}[\cdot]]=E_0[\cdot]$가 되므로, 한 기간 가격식을 차례로 대입할 수 있다.

$$
\begin{aligned}
P_0&=\frac{E_0[D_1]}{1+k}+\frac{E_0[P_1]}{1+k}\\
&=\sum_{t=1}^{N}\frac{E_0[D_t]}{(1+k)^t}
+\frac{E_0[P_N]}{(1+k)^N}.
\end{aligned}
$$

각 단계는 중간 매수자가 지불할 가격을 그 이후의 배당과 재판매 가격으로 풀어 쓰는 과정이다. $N\to\infty$에서 마지막 항이 0으로 수렴한다는 **no-bubble 조건**을 추가하면 무한 배당의 현재가치만 남는다. 이 조건은 일기간 가격식만으로 자동 보장되지 않는 별도의 경계조건이다.

Gordon 모형에서는 오늘 예상한 배당을 일정한 비율로 성장시킨다. $-1<g<k$여서 공비가 1보다 작을 때 배당의 합이 수렴한다. $g\ge k$를 영구히 유지한다고 두면 양의 배당의 현재가치 합이 발산한다. 고성장이 몇 년 지속된 뒤 안정되는 모형으로 바꾸면, 각 구간의 현금흐름을 나누어 평가할 수 있다.

## 07-fundamental-valuation/36 | 장부가치와 경제적 이익을 더하는 방식

장부가치와 배당의 관계에서 주주의 기회비용 $k\,BPS_{t-1}$를 더했다가 빼면 배당을 두 부분으로 쓸 수 있다.

$$
D_t=\underbrace{(EPS_t-k\,BPS_{t-1})}_{\text{잔여이익}}
+(1+k)BPS_{t-1}-BPS_t.
$$

마지막 두 항을 $t$기부터 할인해 더하면 앞뒤 시점의 장부가치가 상쇄된다.

$$
\sum_{t=1}^T\frac{D_t}{(1+k)^t}
=BPS_0+\sum_{t=1}^T\frac{EPS_t-k\,BPS_{t-1}}{(1+k)^t}
-\frac{BPS_T}{(1+k)^T}.
$$

Gordon 모형에서는 $BPS_T=BPS_0(1+g)^T$이고 $k>g$여서 마지막 항이 0으로 수렴한다. 따라서 주가는 오늘의 장부가치와 미래 잔여이익의 현재가치를 더한 값이다. 잔여이익의 첫 값이 $(ROE-k)BPS_0$이고 매년 $g$로 자라므로, $P_0-BPS_0=(ROE-k)BPS_0/(k-g)$가 되어 [P/B 식](#s35)과 일치한다.

$P_0-BPS_0$는 장부의 자본을 기준으로 얼마나 더 가치가 있는지 보여 준다. $PVGO$의 기준은 앞으로 재투자하지 않고 기존 사업만 운영했을 때의 가치 $AIP$다. 새 투자가 없어도 기존 사업이 요구수익률보다 많이 벌면 주가는 장부가치를 웃돌 수 있다.
