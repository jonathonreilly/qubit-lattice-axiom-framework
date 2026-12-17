# AX42. A line of undifferenced marks and the cost of extending it

17 December 2026 UTC. Working argument by critic42, OpenAI GPT-6.3 Astra max. Same family, no independent or formal check. Starting from [LS41](last41.md), [SP41](sparse41.md), [ET41](et41.md) and [GA30](activation30.md). The proposed line uses a smaller observation than a full packing but has a lower power threshold. The counterexample in §4 is a different process.

## 1. A two-point bound on an entire prefix

Use four-dimensional isotropic pure Wilson SU(2), probability Haar, action $\beta\sum_p(1-\operatorname{Re}U_p)$ with half trace. At even spatial side $n$ take infinite time first, $R=T/\|T\|$ at the actual Perron top, $H=-a^{-1}\log R$ on positive spectrum. Write $g=V(F)$ for the prediction of a centered real gauge-invariant future cylinder $|F|\le1$ on the initial slice. In axis 1 its support is in $[0,h]$. For an integer $b\ge1$ let
$$
 A_b(F)=\mathbb E[(\theta_{1,-b} F)F],
$$
with spatial site reflection through $-b$ including link reversal. Place translates in increasing order at spacing $s=h+2b+2$, with $N=\lfloor n/(4s)\rfloor\ge1$. Take the two strings of LS41, reflected behind time 0 and forward from time $u\ge1$, with fresh signs of conditional means half the readings. Write $p_i$ for the predictor of the $i$th sign from its own string prefix, the same function on either side. Then
$$
                        4\,\mathbb E p_i^2\le A_b(F).               \tag{1}
$$
In fact this holds for the predictor from **both** prefixes as well. The earlier supports are entirely in the opposite spatial half from the target at its translated reflection plane, for both time placements. Integrate predictor coins at fixed path to give a raw function $P_i$ there with $\mathbb E P_i^2\le\mathbb E p_i^2$. For the forward target, $2\mathbb E p_i^2=\mathbb E[F_i P_i]$. Reflection Cauchy bounds its square by $A_b(F)\mathbb E P_i^2$. The reflected target gives the same bound. For site positivity first work on a finite ordinary time circle. Conditioning on tangential links on the two opposite spatial cuts makes the interiors independent reflected copies by the plaquette action and Haar invariance. Pass each fixed cylinder pairing to infinite time. This proves (1) without a hypothesis on higher correlations.

## 2. Keeping the coefficient one on the stationary part

Let $I$ denote mutual information of the two strings, in nats. For $E\ge0$,
$$
 \left(\|1_{[0,E]}(H)g\|-\sqrt{A_b(F)}\right)_+^2
                 \le 4e^{auE}\sqrt{2I/N}.                         \tag{2}
$$
Indeed, write $p_i^-,p_i^+$ for the two own-prefix predictions and $d_i=\mathbb E[\sigma_i\mid\sigma_{<i},\tau]-p_i^-$. The entropy chain rule and binary Pinsker give $\sum_i\mathbb E d_i^2\le2I$. Therefore
$$
 \frac1N\sum_i\mathbb E[(\sigma_i-p_i^-)(\tau_i-p_i^+)]
 =\frac1N\sum_i\mathbb E[d_i(\tau_i-p_i^+)]\le\sqrt{2I/N}.
$$
The left summands before division by $N$ are $\langle v_i,R^u v_i\rangle$, $v_i=V(F_i/2-P_i)$, by independent coins on the two sides and reflection. By (1) and contraction $\|V(P_i)\|\le\sqrt{A_b(F)}/2$. Restrict to $[0,E]$ and use the reverse triangle inequality there, with translation invariance of the projected norm. This proves (2). No exponential factor multiplies the predictor cost. The heat upper bound $I\le\log\operatorname{Tr}_0 R^{2u}$ of LS41 applies to contractible marks descending to the flat-neutral cut. One can use the full physical heat otherwise.

Take $a\downarrow0$, $L=na\to\infty$, $ah=O(1)$, $2au\sim C\log L$ with $C>0$. Assume matched positive-time Gram functions on a total family and, for each of its centered marks and arbitrarily large **fixed** physical $B$ with $ab\to B$,
$$
                    I\le L^{\delta+o(1)},\qquad 0\le\delta<1       \tag{3}
$$
with common $C,\delta$. Here $N\asymp_B L$. For $E'<E<(1-\delta)/C$, test the limiting spectral measure by a continuous cutoff equal to one on $[0,E']$, between zero and one and supported in $[0,E]$. Approximate by polynomials in $e^{-H}$ vanishing at infinite energy. Thus (2) bounds the limiting mass on $[0,E']$ by $\limsup A_b(F)$. Take $B\to\infty$ last.

* If these reflected two-point functions tend to zero, this excludes even a second vacuum on the tested centered span. No decay rate is needed.
* Suppose instead the marks come in finite orbits under interchange of time and axis 1, recentered and translated to start in the future in each orientation. Require (3) for the whole orbit and matching of $A_b(F)$ to the temporal reflected return of the next mark $F'$ at gap $2B$. This is a two-point symmetry premise on the limit. It does not follow from the asymmetric cutoff geometry alone. Now the bound is $\nu_F([0,E'])\le\nu_{F'}(\{0\})$, where $\nu$ is the limiting time spectral measure. Summing around the orbit excludes all **positive** energies below $(1-\delta)/C$, even for nonzero plateaus. The plateaus are equal on that orbit. One vanishing plateau per orbit suffices for simplicity on a total family.

Consequently the return ratio on the complement of the whole kernel over any fixed physical increment $t>0$, after every limiting wait, is at most $e^{-t(1-\delta)/C}$. This is a limiting assertion and does not bound normalized cutoff rays with disappearing weights. With a heat premise and the stronger reconstruction inputs GA30 already gives $3(1-\delta)/C$ above the kernel. Here just the line information can be used. Even $I\to0$ at the stated wait cannot alone give vacuum simplicity. A shared fair telegraph sign of energy $1/\sqrt{\log L}$ has simple cutoff top and log heat $\log(1+e^{-2au/\sqrt{\log L}})\to0$, yet its fixed-time limit is static.

## 3. A test for the opposite behavior

Use any placements and let $M_i=F_i/2$ denote the raw means in one string. If a finite description $D$ of the field, made independently of the sign coins, gives estimates $|m_i(D)|\le1/2$, then
$$
 \frac1N\sum_i (\mathbb E M_i^2-\mathbb E p_i^2)
 \le \frac{2\mathsf H(D)}N+
                   \frac8{3N}\sum_i\mathbb E(M_i-m_i(D))^2.       \tag{4}
$$
Here $\mathsf H$ is Shannon entropy in nats. This adapts Hong Jun Jeon and Benjamin Van Roy, [Information-Theoretic Foundations for Machine Learning, v5](https://arxiv.org/pdf/2407.12288#page=21), §§5.1–5.2, Theorem 15, Definition 16 and the upper-bound proof of Theorem 17, pp. 21–23. Their chain uses inputs carrying no extra parameter information given the preceding history, and an approximation conveying no extra next-output information given parameter and past. Here locations are fixed, the parameter is the field $X$ and coins are independent given $X$. The sequential bound is
$$
 \tfrac12\sum_i\mathbb E(M_i-p_i)^2\le I(X;\sigma)
 \le \mathsf H(D)+\sum_i\mathbb E D_{\rm KL}(P_{M_i}\Vert P_{m_i(D)}),
$$
with $P_m$ the binary law of mean $m$. The first inequality uses the entropy chain and Pinsker. For the second, split off $I(D;\sigma)$ and bound the residual by the cost against the specified conditional product law, subtracting a nonnegative marginal divergence. The last divergence per term is at most $(M_i-m_i)^2/(1-m_i^2)$ by $\log x\le x-1$. Projection gives (4). Thus a vanishing per-site code cost and vanishing mean square distortion force **large** prediction whenever the raw means have nonvanishing variance. In Wilson on the line, (1) and (4) together force $\mathsf H(D)/N\ge(\mathbb E F^2-A_b(F))/8$ for exact coding, with the indicated distortion penalty otherwise.

## 4. A gapless control at the threshold

This obstruction concerns an inference from axial RP, fixed local matching and clustering, and heat. It uses neither a Wilson action nor finite space-time interchange symmetry. The limiting field has hypercubic symmetry, without full Euclidean rotations.

Let $a=1/\log m$, $n=2\lfloor m\log m/2\rfloor$, $L=na\sim m$, $r=\lceil\log m\rceil$, $J=\lceil\log_2\log m\rceil$, for integers $m$ large. At scale $1\le j\le J$ set $\gamma_j=w_j=2^{-j}$. For each of $r$ independent copies at each scale, store three independent length-$n$ cyclic sign strings $S_d$, $1\le d\le3$, of law proportional to
$$
                  \prod_i (1+e^{-a\gamma_j} S_d(i) S_d(i+1)).
$$
In stationary time refresh each entire triple independently at Poisson rate $\gamma_j$, sampling at lattice times. Its physical-time transition is $e^{-t\gamma_j}I+(1-e^{-t\gamma_j})\Pi$, $\Pi$ the stationary mean. The tensor product has simple Perron top one and positive transfer. Spatial site RP holds for the observable below by conditioning on refresh schedules, the transverse strings and the two cut signs of each longitudinal string for each draw. The two interiors are reflected independent copies.

Observe only
$$
 X(t,x)=\sum_{j\le J}\sqrt{w_j/r}\sum_{k\le r}
                        \prod_{d=1}^3 S_{d,j,k}(t,x_d).
$$
For any fixed set of readings, independent centered summands bounded by $\sqrt{w_j/r}$ give a Gaussian limit by the triangular array CLT. The pair correlation of one spatial string at distance $d$ in steps is $(q^d+q^{n-d})/(1+q^n)$, $q=e^{-a\gamma_j}$, by expanding the edge product and keeping the two connecting paths. Time contributes the probability of no refresh. Thus the limiting covariance for physical displacement $z$ is
$$
                         \sum_{j\ge1}w_j e^{-\gamma_j\|z\|_1}.
$$
The summable tails justify the limit. Mean squared increments are $O(\|z\|_1)$ uniformly on lattice points by $1-q^d\le a\gamma_j d$. Fixed bounded continuous cylinders cluster even along diverging separations in the cutoff sequence, since the same CLT gives independent blocks as cross covariances vanish. This gives a simple vacuum on the generated reflected space by time clustering and density. For $F=\tanh X$ the linear Gaussian coefficient $\mathbb E[Z\tanh Z]$ for standard normal $Z$ is positive. Its temporal covariance contains every rate $\gamma_j$ with positive weight. Indeed the Hermite expansion gives a sum of nonnegative multiples of powers of the covariance, by expanding $\mathbb E e^{sZ-s^2/2}e^{tZ'-t^2/2}=e^{st\mathbb E ZZ'}$. Thus the limiting fixed-increment ratio tends to one at long waits by concentration of the tilted spectral measure near zero. Taking only one scale with weight one gives a gapped control, with gap $\gamma_1$ by the cutoff transfer bound and the same linear term.

Yet at $2au\sim C\log L$ the full log heat equals
$$
        r\sum_{j\le J}\log(1+(2^{3n}-1)e^{-2au\gamma_j})
                       \sim 3rnJ\log 2=L^{1+o(1)}.
$$
For **any** $N\ge L^{1+\epsilon}$ placements of $F$ at a common time, $\epsilon>0$, the stored signs are an exact code of entropy at most $3rnJ\log 2$. By (4) every order has average prediction square converging to $\mathbb E[\tanh^2 Z]/4>0$. This includes cubic meshes with diverging subpower spacing. The two-string information is at most the same code cost by conditioning on the first stored state. Thus neither fixed-word clustering nor a simple matched vacuum ensures small cubic marginal prediction. The strict exponent one in (3) cannot in general be extended to a heat or information exponent one on the basis of these symmetry and matching data. Wilson-specific control of collective correlations could change that conclusion.

**Scope and next test.** Targeted searches of the repository default branch and open PRs for “sparse reconstruction”, “one-string”, reflection positivity with prediction, and Jeon with Van Roy, plus the saved prior digest, gave no directly used new proof. [Diagnostic](critic42.py) exercises finite sign laws only. Next seek sublinear-power information on one line at a matched interacting scale, or test whether a sparse Wilson packing admits a description with the small cost and distortion in (4). Neither input nor an interacting construction is supplied here.

## Appendix. Combining lines and recovering joint sign predictions

In any public order write $r_i=\mathbb E[\sigma_i\mid\sigma_{<i},\tau_{<i}]$. Projection and the $d_i$ estimate in §2 give
$$
 0\le\sum_i\mathbb E[r_i^2-(p_i^-)^2]
      =\sum_i\mathbb E(r_i-p_i^-)^2\le 2I.
$$
The same is true on the other side. Thus the extra string costs little on average when $I=o(N)$. This only concerns preceding **signs**. An earlier raw patch can carry information erased by its coin.

Place $m=\lfloor n/(4s)\rfloor$ marks along each of $q_x q_y$ parallel lines as in §1, $N=m q_xq_y$. Read in increasing longitudinal order on each line, allowing interleaving. Let $D_1$ be the relative entropy of the forward string against the product of its actual line marginals. The entropy chain for this comparison uses the within-line prefix predictor as its denominator. By binary Pinsker it pays at least half the sum of squared differences between the full and within-line predictors in expectation. Orthogonality of the prediction increments and (1) therefore give
$$
 \frac1N\sum_i\mathbb E(p_i^+)^2\le A_b(F)/4+2D_1/N.
$$
Time reflection gives the same result on the other side. With $D_2$ the analogous divergence grouping **paired** lines one likewise has $N^{-1}\sum_i\mathbb E r_i^2\le A_b(F)/4+2D_2/N$, by taking the chain on pairs and projecting each conditional pair law onto one sign. Also $D_2=2D_1+I-\sum_{\rm lines} I_{\rm line}$ by entropy expansion. For (2) one can replace $A_b(F)$ by $A_b(F)+8D_1/N$ using the reverse triangle inequality in the averaged Hilbert direct sum.

For an application conditional on [TR42 (1)–(2)](tensor42.md), assume the marks have bounded physical time extent starting at their cuts and bounded physical transverse widths. Leave transverse cyclic gaps of at least $2u$ steps between marked slabs in each transverse axis, $q_x,q_y\asymp L/\log L$. Both strings fit in a time slab of width at most $n/2$ eventually. Split by $x$ slabs and then split each unconditional $x$ group by $y$ slabs as in TR42. For either $k=1,2$ this gives
$$
 D_k\le(q_x+q_xq_y)\log Z_{2u},\qquad Z_{2u}=\operatorname{Tr} R^{2u}.
$$
Thus $\log Z_{2u}\le L^{\delta+o(1)}$ for $0\le\delta<1$ makes both costs $o(N)$ and bounds $I$ by the same power. Since $N\asymp_B L^3/\log^2 L$, §2 now gives the edge $(3-\delta)/C$ above the whole kernel under its two-point interchange and orbit premises. The same argument uses just $D_1=o(N)$ and $I\le L^{\delta+o(1)}$ for any $0\le\delta<3$ if obtained directly on these placements. Vacuum simplicity still needs the vanishing plateau test or another input. The heat power one in §4 concerns (3) or the heat-only inference. Its compressed arrays need not satisfy the new $D_1$ premise.
