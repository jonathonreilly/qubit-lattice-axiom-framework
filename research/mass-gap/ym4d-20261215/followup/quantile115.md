# QT115. Rare large information on one Wilson circle

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Working proof on [CR115](critic115.md), [TT62 §§3–4](tensor62.md), [MA63](match63.md) and [FT112 §5](fourier112.md). No empirical or framework premise, independent or formal verification.

## 1. A weaker physical test

Use four-dimensional pure isotropic Wilson SU(2), probability Haar and $\beta(1-\operatorname{ReTr} U_p/2)$ per plaquette. Use the phase hypotheses named below only for the physical implication. Take dyadic inverse spacing $m\to\infty$, spatial side $s=m^{12}$, $S=s/m$, the original [CQ111 (5)](calibrate111.md) calibration with its moving bounded reading, and $2d/m\sim C\log S$, $0<C<\infty$. Use the same coupling throughout. The symmetric transfer $R$ includes the two magnetic halves, all temporal integrations and division by the actual Perron value. Write $Z_t=\operatorname{Tr}R^t$. On **one** ordinary circle of even circumference $4d\le T\le s/4$ let $Q_u$ be the pair of complete spatial rows at lag $u$, $1\le u\le T/2$, with common marginal $\eta$. Put
$$
 L_u=\log\frac{dQ_u}{d(\eta\otimes\eta)},\qquad
 A_n(u)=E_{Q_u}\min\{n,(L_u)_+\}.
$$
Use nats. The cap is applied **before** integration. Set $D=\lceil\log^2 S\rceil$, $a=\lfloor\sqrt{c mD}\rfloor$ for the sufficiently small fixed $c$ of TT62 with fixed amplitude, and take either $v=d$ or $v=\lfloor maD/2\rfloor\le T/2$.

On one refining subsequence seek
$$
 Z_T=O(1),\quad Z_{s/4}\to1,\qquad
 A_{mS}(v)=o(mS),\qquad
 A_{S^3}(d)\le S^{\rho+o(1)},\quad 0\le\rho<3.                   \tag{1}
$$
The two trace inputs follow from the strict [OM114 (3)](midpoint114.md) perimeter lower at one admissible window if $4\mid T,\ T=o(s)$. Keep its $H=\max(1,TD_{\rm mid}/36)$ using the **actual** midpoint conditional information. A capped cost cannot simply be substituted for $D_{\rm mid}$.

Given the MA54 ergodic Gibbs and reflection inputs to MA63 at each cutoff, (1) gives the unselected bounded buffered completion a simple vacuum, nonempty complement and edge at least $(3-\rho)/C$. The first information condition just says $(L_v)_+/(mS)\to0$ in probability. With $v=d$, ordinary information $I_d=o(mS)$ suffices for both costs with $\rho=12/11$, giving $21/(11C)$ in place of a requirement $I_d=o(S)$ for $2/C$. A fractional moment $E_{Q_d}(L_d)_+^p=o((mS)^p)$ for any fixed $0<p<1$ suffices for edge $21p/(11C)$ by $\min(n,x)\le n^{1-p}x^p$. The estimates in (1) remain open.

## 2. Finite estimate, including the price of a rare history

Let $P$ be the stationary Perron row pair at gap $u$ with marginal $\pi$, $Q=Q_u$. From opposite ends run arbitrary separate channels, outputting a string of $n$ signs and side data. In particular one may generate arbitrary stationary path records on the two exterior half lines, with fresh private coins. Under $P$ this gives their true joint stationary law. Use the **stationary** predictors throughout. For sign $j$ let $p_j,l_j$ be its conditional probabilities of plus, with and without side data, both retaining the earlier signs. Write $J=\sum_j(p_j-l_j)^2$ and $i$ for the output log likelihood against the product of the two output marginals. Then
$$
 \boxed{\quad
 E_P\sqrt{J/n}\ \le\
 \sqrt{Z_T A_n(u)/n}+\sqrt{(6+\log Z_T)/n} .\quad}                \tag{2}
$$
Also $E_P J/n\le\sqrt{Z_T A_n(u)/n}+(6+\log Z_T)/n$.

Indeed, at each history the conditional expectation of the inverse square root of the likelihood increment is the binary affinity, at most $\sqrt{1-(p_j-l_j)^2}$ by Cauchy on the sum and difference of the two square roots. Iterate to get $E_P\exp((J-i)/2)\le1$, hence $E_P(J-i)_+\le2$. The argument includes deterministic predictions by restricting to the support. Let $i_0=\log(dP/d\pi^2)$ on the input. Since the channels factor, $E_P\exp(i-i_0)=1$ by changing the input to $\pi^2$, hence $E_P(i-i_0)_+\le1$. Moreover
$$
 i_0=L_u+\log(dP/dQ)+\log(d\eta/d\pi)(X)+\log(d\eta/d\pi)(Y).
$$
The last two positive parts have expectation at most one each. The first correction costs at most $\log Z_T+1$ by [CR115 (1)](critic115.md), adding the negative part with expectation at most one. Therefore
$$
        J\le\min(n,(L_u)_+)+W,\qquad
        W\ge0,\qquad E_P W\le6+\log Z_T.
$$
Take the square root **on each history** before averaging. Cauchy with $E_Q(dP/dQ)^2\le Z_T$ gives (2). For the second assertion use $\min(n,x)^2\le n\min(n,x)$. Taking a square root of the latter assertion instead would lose half the exponential rate on the early time test.

## 3. Transverse blocks and a stationary reflection

Let $\mu$ be one volume-first ergodic MA54 law, taken at each fixed cutoff before refinement. The pressure folding of FT112 §5 costs at most $G_s+14G_{s/2}=o(1)$ in relative entropy against the ordinary $s^4$ law on a common inner half-side cell, where $G_j=\log Z_j$. In each axis separately the stationary law at this spatial volume agrees up to $o(1)$ in variation on a slab of width at most $s/4$ with the ordinary cube by the ground comparison of [TR114 §2](transfer114.md). Thus any of these laws can be compared on a whole inner quarter-cell, uniformly for bounded tests and any added common channels.

Center a real bounded buffered reading under $\mu$, rescale to $|F|\le1/2$ and fit it in a time slab $[0,mW]$ with fixed integer $W$. Use gauge invariant readings. Put
$$
 M=a\lfloor S/(128 Da)\rfloor,\qquad n=M^3=S^{3+o(1)} .
$$
Use $M$ positions on each spatial axis at pitch $mD$, leaving $a$ extra unused positions between consecutive chunks of length $a$ in each of $y,z$. Order first by $y$ chunk, then $z$ chunk, then inside this block lexicographically by $x,y,z$. Each block includes all $M$ longitudinal positions. Draw private signs with means the translated $F_i$ (the TT62 reading is $2F_i$ at $B=2$). The array fits strictly in the quarter-cell. The two transverse gaps allow $v$ in either choice.

Under $\mu$, the mean-square predictor using only earlier signs in the same block tends to zero uniformly in $i$. This is precisely the **local** calculation of TT62 §§3–4, before its entropy comparison. The two chronological returns there are $O_W(1/h)$ in norm at $h\ge\sqrt{\log S}$ by MA63 (2) for $F$ and its reversal. Inside a block the grid is unchanged. At the current longitudinal coordinate only $a^2\le cmD$ signs are expanded. The earlier longitudinal coordinates cost one bounded function. The three diagonal Cauchy steps and mesh interpolation of TT62 (6) therefore cost $\exp(O(1+a^2)-c_0m2^{-100}D)$ in error. Its simultaneous shrinking strips (7) retain the saving down to width of order $\sqrt{\log S}$, where the two chronological returns vanish. This use needs the swap reflections in the volume-first law. No diagonal reflection is assumed on the stationary finite cylinder.

In the $y$ axis apply the second assertion after (2) to the current $y$ chunk against all previous ones, then in the $z$ axis within a fixed $y$ chunk to the current block against its previous blocks. The respective string sizes are $M^2a,Ma^2$, both at least a constant times $mS$. Thus both averaged squared changes tend to zero by (1). In each case use the stationary law **in the splitting axis**, where the required independent outside channels follow by the two-sided path Markov property, including the transition links. Transfer these bounds to $\mu$ via the quarter-cell comparison. For each sign and either predictor the mean absolute change under a variation error $\epsilon$ is at most $4\epsilon$, by testing against the sign of the difference as a function of the prefix and changing both the joint and prefix law. Squared changes cost at most twice this. No number of sites multiplies the error in an average. By the two splits and the block bound, full predictors have vanishing average square. Transfer once more, to the stationary law in the **time** direction, using the same centered functions.

Let $X_i$ be the signs with means $F_i$, $p_i^*$ their full preceding **mean** predictors in this last law, $P_i^*$ the average of these predictors over coins at fixed field, $D_i=F_i-P_i^*$. With $V_\pi$ the stationary reflected map, $\sum_i\|V_\pi(P_i^*)\|^2/n=o(1)$ by Jensen and raw contraction. Reflect the whole array across a gap $d$, using the opposite field record as side data. Write $J$ for the probability changes of §2 at this split. Then
$$
 \frac1n\sum_i\langle V_\pi(D_i),R^d V_\pi(D_i)\rangle
 =\frac1n\sum_i E[(X_i-p_i^*)D_i^{\rm opp}]
 \le 4 E_P\sqrt{J/n}.                                             \tag{3}
$$
Condition on the earlier signs and the opposite record, use the factor two between mean and probability, $|D_i|\le2$, then Cauchy in the site index. For $H_\pi=-m\log R$, the direct-sum triangle inequality and (2) now give
$$
 \|\mathbf1_{[0,E]}(H_\pi)V_\pi(F)\|
 \le o(1)+ 2 e^{dE/(2m)}
 \left(\sqrt{Z_T A_n(d)/n}+\sqrt{(6+\log Z_T)/n}\right)^{1/2}.
$$
Use the stationary form of $R$, unitarily equivalent to the normalized symmetric transfer. Translation makes every untranslated norm the same. Thus this vanishes when $CE<3-\rho$. The errors of the transverse and volume comparisons are outside the exponential. The half-circle likelihood, including its reverse direction, replaced the final periodic reflection.

Transfer the resulting return bound at each fixed physical delay to the original cube and every stationary volume-first law. The same quarter-cell comparison covers whole bounded products. On a common subsequence for a prescribed countable system or a common free ultralimit for all bounded buffered families, time continuity follows by the buffer argument in MA63 §4. The centered generators have no spectrum below $(3-\rho)/C$, including at zero, by taking large physical delays **after** refinement. Include constants. Density and the spectral theorem give a simple vacuum and norm loss to at most $e^{-(3-\rho)t/C}$ over every further $t>0$ after any wait on the complement. [CQ111 (1)](calibrate111.md) supplies a nonzero member. Uniformly integrable raw squares can be clipped in the corresponding laws. This does not cover arbitrary non-uniform square tails, identify interacting fields, give a lower edge for discarded cutoff directions or address other groups.

## 4. The same coded histories suffice for the caps

Use [RP114 §2](period114.md) with **no erasures** on the two rows independently and mesh error one. Read the first noisy string in full. On the second string let $J_u^{\rm code}$ be the sum of squared changes of plus probabilities when that first string is added, keeping the actual earlier second-string bits. Then with absolute constants,
$$
 A_n(u)\le (16/3)E\min(n,J_u^{\rm code})+O(1),\qquad
 E\min(n,J_u^{\rm code})\le A_n(u)+O(1).                         \tag{4}
$$
Indeed, for coded information density $\widehat L$ the loss in mean is $O(1)$ by [TC114 (8)](tensor114.md), and $E\exp(\widehat L-L_u)=1$ on the input with these channels. Thus the expected absolute difference is $O(1)$. As in §2, $E(J_u^{\rm code}-\widehat L)_+\le2$. Conversely $E\exp(\widehat L-(16/3)J_u^{\rm code})\le1$ by the conditional Bernoulli second moment and the lower variance $3/16$. Apply the increasing one-Lipschitz cap. This charges neither a uniform code prior nor a change of circumference. The joint exterior in [TC114 (5)](tensor114.md) remains essential.

For a separate **late** alternative, at any one lag $u$ use the raw rows. For every $n>0$,
$$
 e^{-A_n(u)/2}\le E_{Q_u}e^{-\min(n,(L_u)_+)/2}
           \le Z_T^{-1/2}+e^{-n/2}.                               \tag{5}
$$
Indeed $E e^{-L_u/2}$ integrates $\sqrt{K_u K_{T-u}}\sqrt{\eta(x)\eta(y)}/\sqrt{Z_T}$ in row Haar with $K_j=R^j$ in symmetric coordinates. Pointwise square roots, then Cauchy and the unit operator norms prove the bound. Thus if $T=o(s)$, $\limsup A_{n_m}(T/2)<\log2$ for any $n_m\to\infty$ forces both trace inputs. Even a fixed cap and quantile can work if the left lower bound exceeds $2^{-1/2}+e^{-n/2}$ by a fixed margin. The additive constants in (4) must **not** be absorbed at this precision. One may instead estimate the actual coded likelihood with mesh error tending to zero, since the mean loss is $O(\epsilon)$ and the expected absolute log loss tends to zero. To see the latter, put $Y=\exp(\widehat L-L_u)$, so $EY=1$ and $E(Y-1-\log Y)=O(\epsilon)$. On $|\log Y|\le1$ this dominates a constant times $(\log Y)^2$, and outside it dominates a constant times $|\log Y|$.

**Cost.** For $b$ independent copies at half period the change from circle to stationary path has second moment exactly $Z_T^b$. Importance sampling a bounded stationary mean with unit cap by this product therefore costs at most $\lceil Z_T^b/(\xi^2\alpha)\rceil$ independent product draws for absolute error $\xi$, failure probability $\alpha$, given exact likelihoods. For (4) one need not multiply copies. A history has $M_0=O(s^3\log(\beta s^3))$ bits per row. For each difference take two independent averages of $k$ independent differences of Bernoulli outcomes at the actual history, as in RP114 §3. Form their product and sum over bits. Its expected absolute error given the history is at most $2M_0/\sqrt k$ by boundedness and the variance of the two means. Project that sum to $[0,n]$. This incurs at most the same bias, whereas squaring a single average would add variance before the cap. Choose $k\ge (4M_0/\xi)^2$. Averaging $\lceil4 n^2/(\alpha\xi^2)\rceil$ independent complete runs gives absolute error at most $\xi$ except with probability $\alpha$ by Chebyshev. This uses $4kM_0$ fresh exact conditional draws plus a history per run, with potentially exponential rejection as in TC114 §3. No efficient sampling is asserted.

## 5. Attempts to falsify the saving

* **Rare common reset.** On $N=s^3$ independent fair binary coordinates let $B$ be the symmetric two-symbol transition with nonconstant eigenvalue $2^{-1/d}$. Set $R=\alpha B^{\otimes N}+(1-\alpha)\Pi$, with $\Pi$ global uniform averaging, $\alpha^d=q=S^{-1/8}$ and $T\sim s/\log S$ even. This is a strictly positive symmetric positive definite transition. For $t=T-d$ the relative density of $(B^t)^{\otimes N}$ differs uniformly from one by at most $\exp(N2^{-t/d})-1$, smaller than every inverse power. The same holds at $T$, so $Z_T\to1$ and the pair law on the circle differs from the stationary pair by a multiplicative error smaller than every inverse power. Both marginals are uniform. At lag $d$ the stationary density against independent endpoints is $1-q+qf$, $f$ the product of the binary likelihoods at correlation $1/2$. Revealing whether a reset occurred changes information by at most binary entropy $h_2(q)$. Thus ordinary information is at least $q N c-h_2(q)-o(1)$ on the circle, where $c>0$ is the single-coordinate information. This is order $S^{277/88}$, larger even than $S^3$. Yet $A_n(d)\le q n+q+o(1)$ for both caps in (1), since $\log_+(1-q+q f)\le q f$ under the independent component. Even $v=d$ works with $\rho=23/8$. The common reset is essential. Independent resets of the individual coordinates have different joint likelihood. This is a separation of statistical requirements outside the four-axis Wilson hypotheses.
* **Massless Bose field.** On the oscillator comparison of [OM114 §3](midpoint114.md), delete the zero mode. There are $K\gtrsim (S/\log S)^3$ independent pairs at correlation at least $1/(2e)$ at lag $d$. For one bivariate Gaussian pair with correlation $r$, whitening the independent reference and diagonalizing the two eigenvalues $1\pm r$ gives affinity $(1-r^2)^{1/4}/\sqrt{1-r^2/4}$. Its supremum on $1/(2e)\le r<1$ is strictly below one. Therefore $E e^{-L_d/2}\le e^{-c K}$ and $Q_d(L_d<c K)\le e^{-c K/2}$, so the **capped** early bound with any $\rho<3$ fails. For the massive comparison with $\mu>3/C$ and $T\sim s/\log S$, $I_d=o(1)$ by OM114 and $A_n(d)\le I_d+1$. With one extra oscillator of energy $S^{-2}$ the early caps can still pass, but the trace diverges and (5) forbids the proposed late bound.
* **At the actual crossing.** Under the trace and MA inputs the movement (CQ111 (1)) and the proof of (3) force
$$
 A_{S^3}(d)\ \gtrsim\ (S/\log^2 S)^3 e^{-2dE/m}-O(1)
$$
whenever the transverse condition holds and $e^{-4E}<\delta/2$ in CQ111 (1). The stationary band mass is bounded below by the difference of the two fixed returns less $e^{-4E}$ for the upper tail, before fixed rescaling. This excludes a simultaneous choice of terms in (1) with $CE<3-\rho$ for any such $E$.

**Decision.** Use a capped history cost at two lags or the single fractional moment. The rare reset shows that pricing every transmitted bit even after a large loss can spend more than the entire array budget. The transverse cost now needs a probability estimate only. At early times attack the remaining joint-exterior responses before saturation and at the midpoint seek a fixed-probability lower on affinity or the separate area estimate. No assertion of a Wilson upper follows from these controls.

[Reproducible finite controls](quantile115.py) use exact probabilities with floating exponential and log tests. A four-sign conditional law fails the martingale bound if the inverse likelihood is omitted. Python 3 output was `martingale and common reset pass; raw 2.905697, capped 0.125000`. These are algebra checks only.
