# PC207. Exact Wilson heat from two random lists of bounded local factors

26 December 2026 UTC. Working argument for isotropic pure four-dimensional SU(2), probability Haar, plaquette cost $\beta(1-\operatorname{Tr}U_p/2)$, $\beta>0$, spatial torus of side $s\ge 4$, even period $B\ge4$. Both spatial halves and all temporal integrations enter $T$. Put $\Lambda=\|T\|$, $G_B=\log\operatorname{Tr}(T/\Lambda)^B$, $N=3s^3$. No empirical or framework premises.

The [earlier history test](paths206b.md) could use one bit at a time but fixed an entire continuous prefix. Here there are no fixed link values, doubled circles, fine angular cells, small conditional denominators in the tested observable or loss in angular degree. Each cut uses eight counters per spatial link. The estimates below have **absolute** comparison constants even on a moving power trajectory. The target is a squared conditional covariance of two bounded local functions under a random, positive change of the original Wilson measure. The spatial sum and the conditioning matter.

## 1. An exact common index

For a temporal crossing write the two spatial rows in the common crossing frame as $y=h x$ and $z=h'x'$ with independent vertex gauges acting at their endpoints. In the Wilson integral this replaces the temporal Haar links by their relative gauges. Simultaneous gauge rotation is redundant. For each spatial link $e$ and $j=(a,\sigma)$, $1\le a\le4$, $\sigma=\pm1$, write
$$
 l_j(y)=1+\sigma y_a/2,\qquad
 D_{ej}=l_j(y_e)l_j(z_e),\qquad \lambda_{ej}=2\beta D_{ej}.
$$
These are unit-quaternion coordinates. Then $1/4\le D\le9/4$ and $\sum_j\lambda_{ej}=16\beta+\beta y_e\cdot z_e$.

Conditional on the common framed field draw independent Poisson processes of rates $\lambda_{ej}$ on $[0,1]$. At each of two antipodal crossings of the **ordinary** circle, retain the resulting list. These processes are auxiliary and time in $[0,1]$ is observation time. For prefix duration $u$ the posterior multiplies the Wilson weight at that crossing by
$$
             \prod_{e,j} e^{-u\lambda_{ej}}D_{ej}^{n_{ej}},
                                                               \tag{1}
$$
up to data-only constants. Thus an unbroken temporal coupling $(1-u)\beta$ survives at that crossing and the two sides get separate factors $l_j$ for every mark. Dropping the no-mark factor gives the wrong law.

For the full count vector $n$ let $\rho$ be product Poisson of means $2\beta$. Define a map from count space to row space by the kernel
$$
 F(x,n)=e^{S(x)/2-\beta N/2}
       \int \prod_{e,j}l_j((hx)_e)^{n_{ej}}\,dh ,
$$
where $S$ is the negative spatial action. Then $FF^*=T$. Indeed the Poisson product expectation contributes $\exp\{\beta\sum_e y_e\cdot z_e\}$, exactly the temporal kernel before the constant and the two projections. The bounded bases have all required Poisson moments. Hence $L=F^*F/\Lambda$ on $L^2(\rho)$ has the same nonzero spectrum with multiplicity as $T/\Lambda$. This is a positive factorization of the type in [LG192](latent192.md), now discrete and exact. The opposite full counts $A,C$ have law
$$
 P(a,c)=e^{-G_B} L^{B/2}(a,c)^2\qquad\text{against }\rho\otimes\rho,
$$
by integrating each intervening arm. Times given counts are independent uniform order statistics. Both the positive kernel and the pointwise square are essential.

## 2. A heat comparison with no coupling-dependent constant

Write $H=P_A\otimes P_C$, $J=\log(dP/dH)$. Let $C$ be read first and then reveal $A$ continuously. At time $u$, with the past $A_{<u}$, let $\lambda_i^+$ and $\lambda_i^0$ denote the conditional means of $\lambda_i$ with and without $C$ respectively, $i=(e,j)$. Put
$$
 W=\int_0^1\sum_i(\lambda_i^+-\lambda_i^0)^2/\beta\,du .
$$
For either $Q=P$ or $H$,
$$
 \boxed{\qquad c G_B \le -\log E_Q e^{-W}\le C_0 G_B .\qquad}       \tag{2}
$$
The two forecasts are the same functions of the actual displayed lists under either law, with $C$ sampled independently only under $H$.

Here are details. Write $\nu$ for the count marginal density and $\psi$ for the positive unit Perron function of $L$. Then $\nu(a)=e^{-G_B}L^B(a,a)\ge e^{-G_B}\psi(a)^2$. The affinity
$$
 \mathcal A=e^{-G_B/2}\langle\sqrt\nu,L^{B/2}\sqrt\nu\rangle
       \in[e^{-3G_B/2},e^{-G_B/2}]
$$
uses positivity for the lower and the norm for the upper. For $Q=P$ let $p=\lambda^+,q=\lambda^0$, $J_Q=J$. For $Q=H$ reverse the intensities and the sign of $J$. Every rate lies in $[\beta/2,9\beta/2]$. For predictable positive bounded rates $r$ bounded away from zero, relative to $p$ the likelihood is
$$
 \mathcal L_r=\exp\left(\sum_i\int\log(r_i/p_i)\,dA_i-\int\sum_i(r_i-p_i)\,du\right).
$$
It has mean one, by multiplying the successive waiting time and type densities, including terminal survival. Bounded total rate precludes explosion. In particular $\mathcal L_q=e^{-J_Q}$. Substitution of $r=p^2/q$ and $r=\sqrt{pq}$ respectively gives
$$
 E_Q e^{J_Q-2W}\le1,\qquad
 E_Q e^{-J_Q/2+ W/36}\le1 .
$$
The respective corrections in the exact exponents are $-\int\sum (p-q)^2/q$ and $\frac12\int\sum(\sqrt p-\sqrt q)^2$. Hölder with weights $1/3,2/3$ in the first inequality and $E_Q e^{-J_Q/2}=\mathcal A$ gives $E_Q e^{-2W/3}\le\mathcal A^{2/3}$. Conversely use weights $1/38,36/38,1/38$ on $e^{-J_Q}$, $e^{-J_Q/2+W/36}$, $e^{-W}$. Their product with those powers is $e^{-J_Q/2}$. Thus (2) holds with $c=1/3,C_0=57$.

The probability formulation is literal. For $F_Q=-\log E_Q e^{-W}$, the event $W\le F_Q+\log 2$ has mass at least $e^{-F_Q}/2$. Conversely a mass at least $e^{-b}$ at $W\le a$ implies $F_Q\le a+b$. A separate favorable list for each forecast is insufficient.

## 3. A nonnegative two-site estimate on one law

For $u,v\in[0,1]$ write $\mathcal D_{uv}=(A_{<u},C_{<v})$, take $D_i,D'_j$ at the two crossings and put
$$
 U_B=\beta^2\int_0^1\!\int_0^1\sum_{i,j}
      E_P\big[\operatorname{Cov}(D_i,D'_j\mid\mathcal D_{uv})^2\big]\,du\,dv .
$$
Then, with absolute constants,
$$
      G_B\le I_P(A;C)\asymp U_B,\qquad
      I_P(A;C)\le 2G_{B/2}-G_B .                                  \tag{3}
$$
The lower follows from the affinity by Jensen. For the last inequality dominate the squared kernel by the product of the two $L^{B/2}$ diagonals, use these diagonals normalized by their trace as product reference, and minimize over products. The possible factor of two in time suffices to discriminate rates.

For the middle comparison the likelihood formula gives
$$
 I_P=\int\sum_i E_P[p_i\log(p_i/q_i)-p_i+q_i]\,du
             \in[E_P W/9,E_P W]
$$
by the curvature of $x\log x$. For fixed $u,i$, the posterior mean of $D_i$ as $C$ is disclosed is a bounded martingale. A type $j$ arrival changes it by $\operatorname{Cov}(D_i,D'_j\mid\mathcal D_{uv})/E[D'_j\mid\mathcal D_{uv}]$, with signed jump, at rate $2\beta E[D'_j\mid\mathcal D_{uv}]$. Between arrivals differentiation of (1) gives the negative sum of jump times rate. Differentiating the expected square cancels the linear terms, leaving rate times squared jump. Integrating gives
$$
 E_P W=8\beta^2\int\!\!\int\sum_{i,j}
 E_P\frac{\operatorname{Cov}(D_i,D'_j\mid\mathcal D_{uv})^2}
               {E[D'_j\mid\mathcal D_{uv}]}\,du\,dv .
$$
All rates and jumps are bounded at fixed size. No absolute covariance appears before the joint conditional expectation. Earlier [two-cut information](tensor114.md) and [heat on link pairs](heat192.md) needed different observations.

## 4. Controls, cost and open test

For $s=mL$, even $B\sim C_*m\log L$, a sufficient target at each large inverse spacing $m$ with fixed calibration $\beta(m)\asymp\log m$ and $L\to\infty$ first is
$$
           U_B/N\ \le\ \exp[-\gamma B/m+o(B/m)]                     \tag{4}
$$
with a common $\gamma>0$. The same target on $F_Q/N$ works without a factor of two in (2). The seam estimate and [FR62 (5)–(6)](force62.md) need their reflection, exterior and phase assumptions. They test each positive overlap before growing the exterior. The resulting rate capped by $1/C_*$ would pass through fixed-time Gram convergence on a total matched vacuum complement. Neither that match nor the exponential bound has been proved. A decoupled static label can have only bounded total log heat and evade a density test.

On the separate massless power diagonal [TA200 §4](thermal200.md) with its chart and pressure assumptions, $m^{2+\epsilon}\le\beta\le m^5$ and $\log L\sim(\log m)^2$, $G_B/N\ge c B^{-3}$ by the doubled difference. Thus neither (2) nor (4) can give physical exponential decay there. Independent two-state ferromagnetic transfers $T(x,y)=e^{\beta xy}$ have the same split using $l_\pm=1\pm x/2$ with Poisson means $2\beta$ each. Their nonconstant ratio is $\tanh\beta$. Taking $\tanh\beta=e^{-E/m}$ gives $G_B$ per site $\log(1+e^{-EB/m})$. This gapped control passes both tests. A rate collapsing to zero defeats a common rate even with tiny fixed positive overlap.

A cut costs between $15\beta N$ and $17\beta N$ expected marks, on the original field. For one uniformly sampled pair of indices and durations take **four** independent posterior fields at the same two lists. Multiply two independent values of $(D_i^{(1)}-D_i^{(2)})(D_j'^{(1)}-D_j'^{(2)})/2$. The result is bounded by four and unbiased for the squared covariance. Reusing a pair adds the conditional variance. The scale multiplier for $U_B/N$ is $64\beta^2N$, so $\lceil16(64\beta^2N)^2/(\epsilon^2\zeta)\rceil$ independent batches suffice for additive error $\epsilon$ and failure probability $\zeta$. With $K$ total observed marks, direct rejection against Haar costs at most $\exp(12\beta Bs^3+4\beta N)9^K$ expected trials per posterior. This uses the oscillation in (1) and includes all auxiliary gauges. The original field alone costs at most $\exp(12\beta Bs^3)$ by the same rule. These costs are large.

**Decision.** Keep (3), which involves only positive soft factors and true conditional probabilities. First bound the contribution of long spatial separations and of large mark counts, then control the retained conditional covariances without discarding the no-mark weight. [Finite checks](poisson207.py) concern the factorization, jump calculation and failure of an unconditioned substitute. The likelihood method is related to Rami Atar and Tsachy Weissman, [Theorem 4.4 and §§7.2–7.3](https://arxiv.org/pdf/1101.0302), with the bounded point-process identities proved here.
