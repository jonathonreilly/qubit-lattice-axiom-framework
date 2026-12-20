# BD117. A signed estimate from two one-row forecasts

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, working argument, same lineage, independent and formal verification open. Use [TC116 (1)–(3)](blocks116.md), [AC116 §§2–3](affine116.md) and [SE116 §§1–3](external116.md) at 209669c93 with their Wilson, geometry, single-face and circle hypotheses. No framework or empirical premise. The upper below needs no two-row posterior in its test. The physical bounds on the test remain open.

## 1. Product measure at the common display

Write $Y$ for the same realized forest and sufficient Brownian displays as in TC116. Keep all earlier observations. Under $P$ use the true law of $(Y,A,C')$. Under $Q$ draw $Y$ from its true law and, given that display, the two rows **independently from their separate true posteriors**. Put $r=dP/dQ$, $t=1/n$, $\alpha=1-t$, $W(h)=n(1-E_Q r^\alpha)$. In this note $x,y,z$ include the factors $\sqrt{\lambda'_i}$ and $X=x\cdot y$. In particular $E_Q[X\mid Y,A]=0$. With
$$
 D_i=\sqrt{\lambda'_i}\nabla_{Y_i},\qquad
 \delta_Q v=q^{-1}\sum_i D_i\cdot(qv_i),
$$
$q$ is the density of $Q$ against Lebesgue on active displays and fixed reference measures on the remaining variables. Work in the open interval $l<h<H$. For a smooth display vector field $v(Y,A,C')$ compactly supported in the display, or with polynomial growth of it and its first derivatives at fixed geometry, set
$$
 X_v=X+\delta_Qv+\tfrac{\alpha}{2}|v|^2,\quad
 R_v=\tfrac{\alpha}{2}E_Q r^\alpha |z-v|^2 .
$$
For each $h$, differentiation of the four normalized display likelihoods gives $D\log r=z$ and
$D_i\log q=\sqrt{\lambda'_i}(\mu_i-Y_i/\lambda_i)+x_i+y_i$ with $\mu_i=E[Q_i\mid Y]$ using the signals of TC116 (1). The factor $-\lambda_i|Q_i|^2/2$ stays in every likelihood. Gaussian decay at fixed geometry permits integration by parts. Consequently
$$
 -W'(h)+R_v=E_Q r^\alpha X_v .                                      \tag{1}
$$
Indeed $E_Q r^\alpha\delta_Q v=-\alpha E_Q r^\alpha z\cdot v$ cancels the mixed term of the square. Choosing $v=0$ retains the full original negative square. A field need not know the joint posterior. In particular the divergence in (1) uses only one-row and empty forecasts.

For measurable $k=k(h)>0$ put
$$
 G_v=E_{Y,A}\left[\log E_{C'\mid Y}\exp(k X_v)\right]_+ .
$$
Then on any band $[a,b]\subseteq[l,H]$, with $\Gamma(h)=\int_a^h k^{-1}$,
$$
 W(a)+\int_a^b e^{\Gamma(h)} R_v(h)\,dh
 \le e^{\Gamma(b)} W(b)+\int_a^b e^{\Gamma(h)}G_v(h)\,dh/k(h).       \tag{2}
$$
Use finite right sides and endpoint limits. For the proof, with $f(s)=n(\alpha s+t-s^\alpha)$,
$$
 \sup_{s\ge0}(s^\alpha u-f(s))=(1+u/n)_+^n-1\le e^u-1.
$$
The maximizer is $(1+u/n)_+^n$. At each $Y,A$ take $u=k X_v-g$, $g=[\log E_{C'\mid Y}e^{kX_v}]_+$. Its exponential has conditional mean at most one. Returning $g$ costs at most $g$ since $E_Q[r\mid Y,A]=1$. As $E_Q f(r)=W$, this gives $-W'+R_v\le(W+G_v)/k$, hence (2). One can swap the roles of the rows. This places the logarithm **inside** the outer average. No exponential moment of the random conditional cost is required.

With $v=0$, the positive part is redundant and
$$
 G_0=k^2 E_{Y,A}\int_0^1(1-s)\operatorname{Var}_{s}(x\cdot y)\,ds,     \tag{3}
$$
where the single $C'$ law at fixed $Y,A$ is tilted by $\exp(sk x\cdot y)$ and normalized anew. This is the Taylor integral for the logarithm, with zero first derivative at zero. Neither a separate tilt on each site nor independent displays in the two slots gives (3).

For $n=2$, let $\theta=\arccos(1-W/2)$ and
$$
 K=E_Q X^2=E_Y\operatorname{tr}\big(\operatorname{Cov}(x\mid Y)
                                        \operatorname{Cov}(y\mid Y)\big).
$$
Center $\sqrt r$ against the unit constant in $L^2(Q)$. Its centered norm is $\sin\theta$, so (1) at $v=0$ gives
$$
 2\theta(a)+\int_a^b R_0(h)/\sin\theta(h)\,dh
       \le 2\theta(b)+\int_a^b\sqrt{K(h)}\,dh .                       \tag{4}
$$
At zeros take the increasing limit of $R_0/\sqrt{\sin^2\theta+\epsilon}$ as $\epsilon\downarrow0$. Dividing the differential inequality by the regularized denominator and integrating the primitive in $W$ justifies this also for a nonmonotone deficit. The covariance matrices are those of the separate forecasts over true one-row posteriors. All temporal and spatial off-diagonal terms are included.

## 2. A whole band with absolute suppression for Wilson

With the constants of TC116 chosen sufficiently large for any given $B>0$, uniformly for $H/2\le h\le H$ on the **same** strip and the **same** blocks,
$$
 W(h)+E_P\left[r^{-t}\left(\sum_i |x_i||y_i|+|z|^2\right)\right]
             + K(h)=O_B(m^{-B}).                                    \tag{5}
$$
Here $K$ denotes the product second moment regardless of cap. This assertion on absolute contributions is stronger than a small signed difference at the band endpoints.

In fact every precision is between $H/3$ and $H$ eventually. Divide the displays by their own precisions and $\sqrt{|I|}$. The Gaussian good event, caps and extension of TC116 work with fixed enlarged constants. The mean square in the display Hessian now pays $H/3$ and its negative error is still $O(H\delta)$. Together with the temporal square and $HL^2\le\beta$ on nonsingletons this pays $cH$ for a smaller constant. Use $\gamma=c_1\min(1,\sqrt{H/\beta})$ with smaller $c_1$ in the same weighted Neumann argument. The joint rejection probability and the accepted exterior log cross ratio are $O(m^{-D_*})$ for any required fixed $D_*$ by first enlarging the good-event constants and $J$, then $K$ in TC116. No simultaneous event over a continuum of precisions is used. The accepted exterior distribution has density $1+O(m^{-D_*})$ relative to the product of its own two marginals, by integrating the cross ratio. TC116's averaged acceptance bound gives the assertion for $W$.

In each strip orient time from the exterior containing $A$ toward the one containing $C'$. Assign blocks wholly to the nearer half, breaking the middle singleton tie arbitrarily. For a right-half coordinate the conditional accepted mean at fixed capped end layers has oscillation in the left end at most
$$
 C\beta\sqrt V\,H^{-1} \exp[-\gamma(w-5)/2] .
$$
Indeed its derivative along the left-end segment is the covariance with the boundary derivative. Its own free gradient has norm at most $C$ by $|I|^{-1/2}$ normalization and is supported at distance at least $(w-5)/2$ from the free boundary gradient. Use AC116 §3. For a fixed right end coordinate the oscillation is zero. The reversed bound holds in the left half. Increase $J$ to make the displayed bound $O(m^{-D_*})$. Thus, up to this error, the accepted right mean given **both exteriors** depends on the right exterior alone. The uniform product comparison passes through conditioning on either or both rows by integrating and dividing, with relative error $O(m^{-D_*})$. Hence the right mean given both rows agrees with that given $C'$ alone and the right mean given $A$ agrees with the unconditional mean, each to $O(\sqrt{|I|}m^{-D_*})$. The left half gives the reversed conclusions.

These assertions transfer in averaged first norm to the original four forecasts. For any conditioning list $F$ let $p_F$ be the conditional acceptance probability given $Y,F$. The original mean differs from the accepted one by at most $2\sqrt{|I|}(1-p_F)$, also with arbitrary bounded extension where $p_F=0$. The expectation of $1-p_F$ is the full rejection probability. Failures of the support of the accepted comparison under the original pair cost at most that same probability. Thus the original right $x$, left $y$ and all $z$ have arbitrarily small polynomial first moments after the constants are fixed for the desired power. These bounds on $x,y$ also hold under $Q$ by marginal equality. All amplitudes, ranks and $H$ are polynomial by RL111 (1). Cauchy with $E_P r^{-2t}\le1$ now gives (5), taking $D_*$ large enough before choosing constants. This uses no accepted density on the unpaid bands.

## 3. Physical test and controls

Start with $l=0$, $b=H/2$ in (2) and (4), using (5) above it. The early target in [round 116 (1)](sources116-slow.md) follows if at $u=d$, $n=S^3$ one has $\int_0^b k^{-1}=O(1)$ and $\int_0^b G_v/k\le S^{\rho+o(1)}$ for some $\rho<3$. Sublogarithmic $\int k^{-1}=o(\log S)$ also works. The late target follows if $\limsup\int_0^b\sqrt K<\pi/2$ at $u=T/2$, since $\theta=\pi/4$ at $W=2-\sqrt2$. Both tests are open. The resulting bounded-completion edge uses [CR116](critic116.md) with all its other inputs. These are full-row comparisons at physical lag. They do not by themselves give a log-heat upper as in [GA30](activation30.md).

* For $P(A=a,C'=c)=(1+\rho ac)/4$ on signs and signal $(A+C')/(1+\rho)$, $0<\rho<1$, at zero precision $x=A,y=C'$. Then $\sqrt r$ is an affine function of $X=AC'$ with positive slope. Equality holds in the centered Cauchy step of (4). The square still costs $z^2=\rho^2(A+C')^2/(1+\rho)^2$. For independent signs with parity signal $x=y=0$, $z=AC'$ initially. The derivative of the deficit is positive, as (1) requires. Two disjoint independent channels can have arbitrarily large separate forecast energies but $K=G_0=0$ by orthogonality, even after a common orthogonal mixing of their coordinates.
* In an independent Gaussian control use $U_j$ standard normal, $A_j,C'_j$ each $\sqrt{a_j}U_j$ plus independent normal errors of variance $1-a_j$, $0\le a_j<1$. Observe $hU+B_h$ through $h=\infty$. Given $Y$, the residual variance of $U_j$ is $1/(1+h)$, giving identical diagonal forecast covariance entries $a_j/[(1+h)(1+(1-a_j)h)]$ under the conditional product. Thus $G_0=k^2 K/2$ exactly. Taking $k=(1+h)^2$ gives $\int k^{-1}=1$ and $\int G_0/k=\frac12\sum_j a_j^2/(1-a_j)$. These identities follow by elementary finite Gaussian integration. The terminal deficit vanishes since the conditional correlations tend to zero at fixed finite mode count.
* Take the oscillator correlations $a_j=(e^{-u\omega_j/m}+e^{-(T-u)\omega_j/m})/(1+e^{-T\omega_j/m})$, $\omega_j=\sqrt{M^2+|2\pi j/S|^2}$, $j\in\mathbb Z^3$ in a finite cutoff containing the low shell. At $M>0$ the early sum is at most $S^{3-C M+o(1)}$ by $\omega_j\ge(1-\epsilon) M+\epsilon |2\pi j/S|$, summing the geometric tails then sending $\epsilon$ down to zero. At the late lag $\int\sqrt K\le(\sum_j a_j^2/(1-a_j)^2)^{1/2}=o(1)$ by the same estimate. At $M=0$ omit zero. Already a shell $|j|\asymp S/\log S$ contributes at least $c(S/\log S)^3$ to the early cost. This distinguishes the physical power and tests the upper itself. These Gaussian displays are control laws, not substitutions for Wilson.

**Next.** Seek a bound for the tilted variance in (3) on the remaining bands or a field $v$ reducing their log moments by the divergence in (1). A comparison for the untilted covariance alone does not bound (3). A violation of this sufficient test alone would not refute the signed target. Searches for Wilson Gaussian separator posteriors in main and open PRs returned no main hit and the distinct inherited gauge-history work in #10114. The targeted literature search on Rényi information, Gaussian derivatives and stochastic localization returned the Guo–Shamai–Verdú channel precedent already cited in SE116. The dual, angle and boundary estimates above are derived directly. No priority or physical gap is claimed.
