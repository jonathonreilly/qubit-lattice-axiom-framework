# TV306. Long histories in one spatial cube improve the scalar vacuum test

31 December 2026 UTC. Same-family working argument on [BP302](extension302.md), [NS110a §§2–3](neutral110full.md) and [VG264 §§1–2](vacuum264.md), with their inputs and [finite controls](votes306.py). No empirical premise, independent check or formal verification.

Use isotropic pure Wilson SU(2), probability Haar, cost $\beta(1-\operatorname{Tr} U_p/2)$ on each positive face with the same $0<\beta<\infty$ throughout. On an auxiliary even periodic spatial side $s\ge8$ use the time transfer $R$ with integrated temporal links, both spatial half actions and actual Perron divisor $\lambda_s$. In stationary row coordinates use $1=r_0>r_1\ge\cdots$ on the subspace fixed by vertex gauge, flat flips, spatial translations and signed spatial permutations. With $P_\infty$ the ordinary bulk log pressure put
$$
 d=\log\lambda_s-s^3P_\infty\ge0,\qquad
 M_*=1-\frac{2(1-e^{-d})}{1-r_{b-1}} .
$$
For any stationary infinite Wilson Gibbs law and $b\ge2$ real gauge-invariant readings $f_i$ of raw second norm at most one on a common even $w$-cube, let $\gamma$ be the smallest eigenvalue of the Gram of their joint translation invariant projections $\Pi f_i$. For $s\ge Cw$ with an absolute constant large enough for the seven boxes of BP302 and $M_*>0$,
$$
 \boxed{\displaystyle\sqrt{\gamma}\le C_b w\left(\frac{\sqrt{d/s}}{M_*}+\frac{d}{M_*^2}\right).} \tag{1}
$$
Use alongside BP302 (1). There is no heat hypothesis. For small $d$ one can let the time used in identifying the phase far exceed $s$.

## 1. The probability of many wrong votes

Use BP302 §2. Assume $\gamma>0$. For the vector $f$, there are $b$ conditioned stationary Gibbs laws $\nu_i$ with
$$
 |\Pi f-a_i|<\delta t_i/8,\qquad \Pi |f|^2\le 4t_i^2,\qquad
 |a_i-a_j|>\delta(t_i+t_j),\qquad \delta=\sqrt{\gamma/(18(b+1))}.
$$
The conditional second moment bound is pointwise since [RM302 §2](critic302.md) conditions on $(1+\Pi |f|^2)^{1/2}<2t_i$. The probabilities of the conditioning events can be arbitrarily small.

Fix a label $i$ and a single one of the seven spatial boxes of side $s/40$ in BP302. Set $a=w/\sqrt\gamma$ and $X=a+a^2/s$. Choose a duration $H$ a multiple of $w$. At times $jH$, let $L_j$ indicate that the average of $f$ at stride $w$ in all four directions in this spatial box over $[jH,(j+1)H]$ is at distance at least $\delta t_i/2$ from $a_i$. Use all $H/w$ successive time cells. In $\nu_i$, writing $R_0=\max(s,H)$,
$$
                \Pi L_j\le p=C_b a^2/(s R_0).
$$
Indeed for displacement $z$ in stride units the trace of the covariance after removing the invariant projection has absolute value at most $C t_i^2/(1+|z|_\infty)^2$ by VG264 §2 and reflected Cauchy in a maximally separated axis. This holds also after conditioning on any invariant event of positive probability, which preserves stationarity and the Gibbs specification by RM302 §2. For a fixed spatial offset $u$, summing the decay factor over the entire time axis costs $C/(1+|u|_\infty)$. Sum over spatial offsets up to $O(s/w)$ and divide by the number of samples to obtain variance at most $C t_i^2 w^2/(sH)$ when $H\ge s$. For $H=w$ the spatial sum instead gives $C t_i^2(w/s)^2$ as in BP302. Chebyshev proves the displayed bound in these two cases, including conditionally by applying it on the event of any violation.

Use $H=w$ when $a\le c_b s$ for a sufficiently small $c_b$. Otherwise take $H$ equal to $D_b a^2/s$ rounded up to a multiple of $w$, with $D_b$ large enough for $H\ge s$. Thus $p\le 1/8192$, $H\le C_b X$ and $\sqrt p R_0\le C_b X$ in both cases.

Let $q_N$ be the probability of at least $N/2$ bad votes in $N=8^k$ consecutive samples. We claim
$$
                         q_N\le C_b X^2/(NH)^2.                    \tag{2}
$$
Divide into 8 equal children for $k\ge1$. On this event some child has at least half bad. Outside this child and its immediate neighbors there are at least $N/8$ bad votes. For each fixed child let $A$ denote the event that at least half its votes are bad, of probability $q=q_{N/8}$ by stationarity. For each index $j$ outside this child and its neighbors,
$$
 E_{\nu_i}1_A L_j
 \le pq+C\sqrt q\sqrt p\min(1,R_0/(NH))
 \le pq+\frac{C_b X\sqrt q}{NH}.                              \tag{3}
$$
To see this, orient time with the child first and $L_j$ last, with gap at least $NH/8$. Use the reflected pairing across the two facing planes with the intervening transfer. The invariant contribution is $E[(\Pi1_A)(\Pi L_j)]\le pq$ by VG264 §2, including polarization and the identity of reflections on invariants. In the complement, the child costs just its raw norm $\sqrt q$. Apply the whole gap to the small mark $L_j$, of raw norm at most $\sqrt p$ and support inside an $O(R_0)$ cube. Its squared norm after that transfer with the atom removed is bounded by $Cp\min(1,(R_0/(NH))^2)$ by VG264 §2, or [MT200 (6a)](match200.md) at twice the gap. When $H<s$, enclose the small mark in the larger cube with its facing time plane kept fixed. The argument works in either time orientation. It applies on the conditioned infinite law, with no cone assumption on the finite cylinder extension.

Sum (3) over children and distant indices, multiplying by $8/N$. Thus $q_N\le C_0 p q+C_b X\sqrt q/(NH)$ with $C_0=8^2$. If $C_0 p\,8^2\le 1/2$, induction gives (2). Indeed $(NH/X)^2q_N$ is bounded by half the preceding scaled value plus $8C_b$ times its square root, starting at $(H/X)^2 q_1\le C_b$.

## 2. The two mixtures on the cylinder

On the full segment of duration $T=NH$ accept a label in one box if strictly more than half of its samples vote for that label. Accept it globally if at least four of the seven boxes accept. Distinct labels cannot both be accepted since the local balls are disjoint and the two majorities would meet. In the NS110a extension of $\nu_i$, for every displaced grid at least four boxes are safe. Each safe box reproduces the whole history of its own octant. Use (2) and a union bound before displacement averaging. The square root of the failure probability is at most $e=C_b X/T$ for every label. Neither independence of votes nor agreement across a seam is required.

Apply BP302 §§3–4 with this $T$ in place of the duration, without changing the spatial boxes. Only disjointness, the failure bounds and the extension entropy for arbitrary segment lengths are used there. For clarity, the odd zero gives scalar mixture roots $h_\pm$, positive weights $\sigma,\tau$ with $\sigma^2+\tau^2=1$, and $F=\sigma h_+-\tau h_-$ orthogonal to the first $b-1$ scalar levels. Write $y=2\sigma\tau\langle h_+,h_-\rangle$, $x=Td$, and $S=2x-\sigma^2\mathcal E_{2T}(h_+)-\tau^2\mathcal E_{2T}(h_-)$ with $\mathcal E_t(h)=\langle h,(I-R^t)h\rangle$. BP302 (3) at 1 and $2T$ gives $M_*\le y$ and $S\le4x^2+2xy$. Its reflected double failures give $y\le x+2e+2\sqrt S\le 9x+2e+y/2$, so $y\le18x+4e$. This gives
$$
               M_*\le18Td+C_b X/T.                     \tag{4}
$$
If $d>0$ use the largest $T=H8^k\le M_*/(36d)$. If none exists then $M_*^2\le M_*<36dH\le C_b d X$. Otherwise $T>M_*/(288d)$ and (4) again gives $M_*^2\le C_b d X$. At least one of the two terms of $X$ contributes half or more, proving (1). For $d=0$ send $k\to\infty$.

## 3. Discrimination and use

For $b=2$ put $D=w(\sqrt{d/s}/M_*+d/M_*^2)$. For any two stationary Wilson Gibbs laws $\mu,\nu$ at the same cutoff let $P,Q$ be their local laws on one $w$-cube and $L=(P+Q)/2$. Then
$$
          \int (dP/dL-1)^2\,dL\le C D^2.                             \tag{5}
$$
Use the infinite mixture with equal priors. For every gauge-invariant $L$-centered unit $f$, the invariant variance in the mixture is at least $|(P-Q)f/2|^2$. Indeed the same invariant projection is a version under both dominated laws, by convergence of common cubic translation averages in second norm in the mixture and hence under both laws. Apply (1) to $1,f$. The centered maximizing density is itself gauge invariant after averaging over the vertices of the cube since both laws are invariant under finite gauge changes by DLR. This proves (5) by duality. In particular every local event of mixture probability $p_0>0$ has relative discrepancy $|P(A)-Q(A)|/p_0\le C D/\sqrt{p_0}$. This only compares relative probabilities to vanishing error when $D=o(\sqrt{p_0})$. At any fixed coupling, a sequence $s\to\infty$ with $M_*>0$ and $d=o(M_*^2)$ implies equality of all stationary Gibbs laws by agreement on each fixed box.

Take the unselected stationary spatial limit at each cutoff, then the all-family buffered limit at inverse spacing $m$ of [SH229 §3](shell229.md) with BP302 §5's density and Gram hypotheses. On auxiliary even sides with $s/m\to\infty$, $M_*>0$ and $md=o(M_*^2)$, (1) gives $\dim\ker H<b$. Otherwise take $b$ independent projected real generators on one $w=O(m)$ box and use the uniform off-atom estimate in VG264 §2 to pass the invariant Gram, obtaining a positive lower bound for $\gamma$ on a set in the chosen ultrafilter (eventually for convergent Grams). At $b=2$ this gives simplicity. For hypothetical scales $m/s=\epsilon$, $md=\epsilon^4$, $M_*=\epsilon^{3/2}$, (1) forces $\sqrt\gamma=O(\epsilon)$ while BP302 (1) alone need not tend to zero after division. Conversely $m/s=md=\epsilon$, $M_*=\epsilon^{3/4}$ favors BP302. These are algebraic comparisons, not measured Wilson scales.

A frozen Bernoulli error of small unconditional probability has $q_N$ independent of $N$, showing why the conditional bound on $\Pi L_j$ matters. A slowly refreshed rare bit with probability $p$ and refresh probability $N^{-2}$ also has $q_N\ge p(1-N^{-2})^{N-1}$ at this $N$. It has constant invariant projection $p$ but violates the required uniform off-atom bound at fixed $s/w$ as $N$ grows. The renewal control [TR305 §4](thick305.md) still warns against decreasing the duration cost for a fixed decoder on entropy evidence alone. The scalar data $d=0,\ r_1=e^{-2\pi/s}$ pass the vacuum test while $-m\log r_1\to0$ as $s/m\to\infty$. A frozen scalar sign makes the required denominator zero. A hidden positive-energy state can escape any vacuum-only conclusion.

**Decision.** On the same logarithmic tuning test the scalar margin where $m/s$ is larger than that margin but $md$ is smaller than its square. No such Wilson estimate, nontrivial total interacting identification or physical lower edge has been established. In particular this does not control TR305's two arrivals on the same side of a rare thick record.

**Comparison.** Jérôme Dedecker, Sébastien Gouëzel and Florence Merlevède, [Large and moderate deviations for bounded functions of slowly mixing Markov chains, Definitions 1.1–1.2, Theorem 1.1(1) and §2](https://gouezel.pages.math.cnrs.fr/webpage/articles/Moderate-Deviations.pdf#page=3), obtain a quadratic probability decay at linear thresholds in the case of exponent three under a Banach algebra with polynomial $L^1$ convergence and uniform stability of its iterates. Their proof separates block sums from conditional averages and uses moment inequalities. No such uniform Markov hypothesis on local votes is used here. The recurrence instead pairs one potentially long event with a single separated mark. Default-branch and open-PR searches for Wilson temporal majority, reflection positivity decoding and Wilson phase decoding returned no matches. The open search for invariant Gram vacuum also returned a broader campaign recovery item. No priority claim.

## 4. Where any residual overlap must be

Fix the stationary extensions and the odd zero once for all durations. With $U=\sigma h_+$ and $V=\tau h_-$ put
$$
 A=\int\min(U^2,V^2)\,d\pi,\qquad
 y_{\rm skew}(\kappa)=2\int_{\{\max(U,V)>\kappa\min(U,V)\}}UV\,d\pi
                  \quad(\kappa\ge1).
$$
Then
$$
 A\le C_b(dX)^{2/3},\qquad
 M_*\le y_{\rm skew}(\kappa)+C_b\kappa(dX)^{2/3}.                       \tag{6}
$$
Indeed the optimal weighted one-row classification error is $A$. Start the ordinary path at density $h_i^2$ for each of the two mixtures. On duration $T$ the squared Hellinger distance from the extension to that law is at most $Td$ by the forward relative entropy before replacing the second endpoint in BP302 (2). Hence the failure probability under that ordinary law is at most $(e+\sqrt{Td})^2$ by the triangle inequality on the failure event. The two acceptance sets are disjoint. Integrating the smaller initial weighted density against the common continuation yields
$$
 A\le \sigma^2 E_P[h_+(X_0)^2 1_{A_+^c}]+\tau^2 E_P[h_-(X_0)^2 1_{A_-^c}]
   \le (C_b X/T+\sqrt{Td})^2 .
$$
For small positive $dX$ take $T=H8^k$ comparable to $(X^2/d)^{1/3}$, possible since $H\le C_b X$. Use $A\le1$ for larger $dX$, and send $T$ to infinity for $d=0$. Off the displayed ratio region $UV\le\kappa\min(U^2,V^2)$, giving (6).

Thus under $md=o(M_*^{3/2})$, $s/m\to\infty$, any $b$ independent limiting invariant directions force $y_{\rm skew}(\kappa)\ge M_*-o(M_*)$ on the corresponding set of cutoffs for each fixed $\kappa$. Indeed $X=O_b(m)$ there. Controlling that part could improve the scalar criterion. Oppositely biased binary laws $(1-\epsilon,\epsilon)$ and $(\epsilon,1-\epsilon)$ with equal weights have $A=\epsilon$ and $y=2\sqrt{\epsilon(1-\epsilon)}$, entirely in this ratio region for fixed $\kappa$ at sufficiently small $\epsilon$. Normalization alone does not supply such control.
