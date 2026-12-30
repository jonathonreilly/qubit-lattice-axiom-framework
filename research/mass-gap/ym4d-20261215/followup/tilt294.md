# CT294. The exterior law seen by a surviving Wilson variance component

30 December 2026 UTC. Working argument on [RP294 §§2–3](attack294.md) and [TM138 (1)](tails138.md). [Finite checks](tilt294.py). Same family only. No empirical premise.

## 1. Erase even the rough spins

Use the stationary isotropic four-dimensional Wilson SU(2) path of RP294, probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive face, true vacuum conjugation and Perron divisor, both spatial halves and integrated time links. Keep temporal links on the path. Stationary time first at each spatial torus side $s\ge8$, $\beta$ sufficiently large. Let $P$ denote the normalized invariant row transfer. For an invariant $L^2$ row function $f$ put
$$
 f_t=f(X_t),\qquad e=\langle f,(1-P)f\rangle,\qquad
 g_h=h^{-1}\sum_{t=0}^{h-1}f_t,\qquad \ell=\lceil\log(2+\beta)\rceil .
$$
For a deterministic nonempty set $D$ of spatial links sharing no spatial plaquette, keep its whole exterior $W$ as in [AE293](adaptive293.md). Write $E_D$ for this conditional projection. In particular **every** spin of every column in $D$ is erased. For each spatial link $i$ let $f^{(i)}_0$ use one fresh conditional redraw of just that entire column given all other columns and temporal links. Set
$$
 I_p(D)=\frac12\sum_{i\in D}\|f_0-f^{(i)}_0\|_p^2,\qquad
 C_d=E\big[\overline{(1-E_D) f_0}\,(1-E_D) f_d\big].
$$
For fixed $2<p\le\infty$, $\alpha=1-2/p$,
$$
 \boxed{\quad h\|(1-E_D)g_h\|^2\le\sum_{d\in\mathbb Z}|C_d|
 \le C_p\big[e+\ell\, e^{-2\alpha\beta/5} I_p(D)\big].\quad}          \tag{1}
$$
Here and below $h\ge1$ is integral. Constants have no dependence on the number of columns, side, test or previous wait. The sum **outside** the norms matters. Deterministic bounds $L_i$ on changing a single link give $I_\infty\le\sum L_i^2/2$. Merely bounding a sum of squared sensitivities evaluated at one configuration need not bound this sum of essential suprema.

There is a second estimate without any $L^p$ assumption, which charges only **one** column per orthogonal component. Conditionally on $W$, the paths in $D$ are independent inhomogeneous chains by [IC106 §2](tensor106.md). Expand $f_t$ in their product Hilbert space, into summands $F_{t,S}$ centered in coordinates of $S\subseteq D$ and constant in the others. Apply identity minus averaging on $S$ and averaging elsewhere. Each summand uses only the selected spins at time $t$ given $W$. For each nonempty $S$ fix weights $w_{i,S}\ge0$ on $i\in S$ summing to one. With conditional norms put
$$
 a_{i,t}(W)=\sum_{S\ni i} w_{i,S}\|F_{t,S}\|_W^2,\qquad
 b_i=E a_{i,0},\quad H_D=\sum_{b_i>0}E\left[a_{i,0}\log\frac{a_{i,0}}{b_i}\right].
$$
Then $\sum b_i=C_0$. Terms at zero use $0\log0=0$. For $C_0>0$, $H_D/C_0$ is the relative entropy of the joint law $a_{i,0}(W)d\Pr(W)/C_0$ against the product of its index marginal and the **original** exterior law. Infinity is allowed. For every such allocation,
$$
 \boxed{\quad C_0\le C(e+H_D/\beta),\qquad
       \sum_{d\in\mathbb Z}|C_d|\le C(e+\ell H_D/\beta).\quad}          \tag{2}
$$
These estimates improve the cost on regular inputs but leave open how concentrated the relevant Wilson components actually are.

## 2. Fixed pins before mixing, then a common index

Use the rough flags in RP294 at field length $71/20$ and direction chord $6/5$. Take $r\ge2$ least so the right side of RP294 (5) at length $r$ is at most $1/1000$, and $B=2r+2=O(\ell)$. Call the bond $(t,t+1)$ good in a column if all sites strictly between $t-r$ and $t+1+r$ are unflagged. For its two central spins, any two choices of pins induce normalized density ratios between $a=e^{-2/1000}$ and $1/a$ by that mixed derivative estimate on the two arms. This holds against their mixture as well. Under fixed pins the centered norm is at most $\rho=\sqrt{19/20}$. If the joint density changes by a factor in $[a,1/a]$, the new norm is at most $1-a^2(1-\rho)$. Indeed
$$
 E|u(X)-v(Y)|^2\ \ge\ (1-\rho)(\operatorname{Var}u+\operatorname{Var}v)
$$
transfers by the lower density bound on the left and the upper on each variance using old means. Recenter and adjust the relative phase. Thus the conditional bond norm given $W$ alone is at most $\sigma=49/50$. This does not assert constant-length forgetting under arbitrary continuations, which [IC106 §5](tensor106.md) obstructs.

For $d\ge1$ let $J^\pm_{i,d}$ be the event that fewer than $d/2$ bonds are good in the $d$ steps forward or backward from zero. For all sufficiently large $\beta$,
$$
 \Pr(J^\pm_{i,d})\le
    \exp\left[-(2\beta/5)\max\{1,d/(2B)\}\right].                     \tag{3}
$$
Indeed greedily take disjoint site windows of $B$ consecutive sites from the failed bonds, scanning left to right. Each selected window discards at most $B$ candidate starts, giving at least $\max(1,d/(2B))$ windows. Inside each, one of at most $B$ pairs of successive sites witnesses total action at least $9\beta/20$ on its nine faces by RP294. The sites tested exclude the pins so all witnesses are internal to their windows. For $j$ chosen windows the faces are distinct and contain the spatial direction of the column. TM138 at $1-1/\beta$ gives probability at most $(B\beta^{18}e^{-9(\beta-1)/20})^j$ including witness choices. Take the ceiling of the required count and pay at most $2^d$ choices of starts. Since $d\le2Bj$ and $B=O(\log\beta)$ the stated bound follows. No independence of failures is assumed.

In the conditional product expansion the pairing between different $S$ vanishes. For the same nonempty $S$ it costs at most
$$
 \|F_{0,S}\|_W\|F_{d,S}\|_W
       \prod_{i\in S}\sigma^{G_i(d)},
$$
where $G_i(d)$ counts good bonds between zero and $d>0$. Multiply the centered conditional chain norms along time, then take their tensor product, first on finite sums of elementary products and then by density. In particular **any one** index $i\in S$ with at least half the bonds good suffices. Assign the same index to both endpoints with probabilities $w_{i,S}$. Using twice the product bounded by the sum of squares and shifting the final endpoint back to zero gives
$$
 |C_d|\le\sigma^{d/2} C_0+
 \tfrac12\sum_i E[a_{i,0}(\mathbf1_{J^+_{i,d}}+\mathbf1_{J^-_{i,d}})].
$$
At $d=1$, $\|(1-E_D)(f_0-f_1)\|^2=2(C_0-\operatorname{Re}C_1)\le2e$. Thus
$$
 (1-\sqrt\sigma)C_0\le e+
 \tfrac12\sum_i E[a_{i,0}(\mathbf1_{J^+_{i,1}}+\mathbf1_{J^-_{i,1}})]. \tag{4}
$$
The estimates use no orthogonality between distinct exterior values.

First use
$$
 a_{i,0}\le\sum_{S\ni i}\|F_{0,S}\|_W^2=
             \tfrac12 E[|f_0-f^{(i)}_0|^2\mid W].
$$
By Hölder the total exceptional cost per sign summed in $d\ge1$ is at most $C_p B e^{-2\alpha\beta/5} I_p(D)$ by (3). Sum the geometric part using (4) and $C_{-d}=\overline{C_d}$. The average has at most $h$ pairs per difference. This proves (1). One may replace $2/5$ by any fixed $\gamma<9/20$ with $\gamma>0$ here and in the exponent of (6), by increasing the threshold on $\beta$ in (3).

For (2), let $N_i^\pm=\sum_{d\ge1}\mathbf1_{J^\pm_{i,d}}$. By (3), with $t=\beta/(10B)$,
$$
 E e^{t N_i^\pm}\le1+\sum_{d\ge1}e^{td}\Pr(J^\pm_{i,d})
                 \le1+C B e^{-\beta/5}.
$$
For the first inequality use the largest failed lag, finite almost surely. For $b_i>0$, Jensen under the density $a_{i,0}/b_i$ bounds
$$
 t E[a_{i,0}N_i^\pm]
 \le E[a_{i,0}\log(a_{i,0}/b_i)]+b_i\log E e^{tN_i^\pm}.
$$
For just $J^\pm_{i,1}$ use $t=\beta/5$ with $\log E\exp(t\mathbf1_J)\le e^{-\beta/5}$. Sum this latter estimate over the indices in (4) and absorb $o(1) C_0$. Then use the $N_i^\pm$ estimate for all lags. This proves (2).

## 3. A necessary price of the shorter schedule on the actual model

Take $M/m\to A>0$, $\beta\to\infty$, $\ell=o(M)$, and a centered invariant unit $f$ with $e\le D_0/M$, $D_0$ fixed. The unit can be prepared after any wait. For instance take $f=P^M v/\sqrt q$, $q=\|P^M v\|^2$ bounded below, $v$ any centered unit, since $e\le(1-q)/(2Mq)$. A vanishing initial overlap still allows a fresh normalization before preparing $f$. It is the *subsequent* survival $q$ in this example that is assumed.

For a product $Q$ of $k$ compressed full-column operations of AE293 on the same segment of length $M$, including its finite records with at least one independent conditional sample per step, put $d_Q=1-\operatorname{Re}\langle f_0,Q f_0\rangle$. For any $1\le h\le M$,
$$
 \sqrt{d_Q}\le\sqrt{2he}+
       \sqrt{(4k/h)\sum_{j=1}^9 \sum_d |C_d(D_j)|}.                    \tag{5}
$$
Here the $D_j$ are the fixed colors of RP294, not selected by the sample. Use RP294 §1 before its pin decomposition, including form domination by the nine colors and the factor at most two for finite records. A list can be chosen for the input or averaged independently of the current path.

Suppose $k\le K M^2/\ell^2$, $K$ fixed, and even just the expected $d_Q$ is at least $\eta>0$. Take $h=\lfloor\delta M\rfloor$ for a fixed $0<\delta<1$ with $2\delta D_0\le\eta/4$. Then the double sum in (5) must be at least $c\ell^2/M$. Applying (1) and (2), for all sufficiently large cutoffs
$$
 \boxed{\quad
 \sum_j I_p(D_j)\ \ge\ c_p\,\ell\,e^{2\alpha\beta/5}/M,
 \qquad \sum_j H_{D_j}\ \ge\ c\,\beta\ell/M .\quad}                  \tag{6}
$$
Constants may depend on $K,D_0,\eta$. The second bound holds for **every** fixed allocation. By (2) the total entropy divided by $\sum_j C_0(D_j)$ is at least $c'\beta$ when finite. This is a necessity on the actual law, even if the physical energy is separated from zero. On [UV235](outside235.md) the displayed exponential in (6) is $m^{22\alpha/(15\pi^2)+o(1)}$. A single finite-energy packet with $\sum I_p\le m^{-1+o(1)}$ would therefore refute the proposed shorter universal lower. This regularity is not assumed.

Conversely, suppose $\sum H_{D_j}\le C\beta e/\ell$ on all the normalized $P^M v$ above with $q\ge1/2$, or use $\ell e^{-2\alpha\beta/5}\sum I_p(D_j)\le C e$ for one $p>2$. Then $k=O(M^2)$ is affordable on these inputs. With $h=M$, (5) gives $d_Q\le C'(1-q)$. A fixed positive lower there would bound $q$ away from one, including after arbitrarily long waits. All constants must hold on every sufficiently large side at each fine cutoff, then pass through the stationary spatial limit, then refinement. On a nontrivial total match with convergence of means and translated Grams at fixed physical times, $\|P^M v\|^2\le q_*<1$ on the centered units would give a simple vacuum and edge at least $-\log(q_*)/(2A)$ by density and the spectral theorem. Neither regularity, the redraw lower, nor this construction follows from (6).

## 4. Replication, adverse tests and choice of route

A single selected index can have a large cost. Take a uniform exterior label $J$ on $n$ choices, independent fair hidden signs $x_i$ and $f=x_J$. Only $S=\{J\}$ is active, $C_0=1$, and $H_D=\log n$. The event $i=J$ costs $1/n$ under the base law and occurs surely under the selected component. This control obeys conditional independence and boundedness. It need not obey the Wilson specification. Even a translation-symmetric law for the index is insufficient.

For $b$ independent paths, $f$ of unit second norm with finite $p$ norm, and the product test $f^{\otimes b}$, the single-column $p$ cost, labeling each copy separately, is exactly $b\|f\|_p^{2(b-1)} I_p(D)$ by independence. At $p=2$ this grows linearly. The joint centered residual norm squared is $1-(1-C_0)^b$ at one time. In the sign example assigning each component uniformly among its active indices chooses one of $b$ copies and its label, with entropy cost still $\log n$ against the original exterior. Observing the same label in every copy need not improve even a single probability. For instance the event of the first specified label in every copy has probability $n^{-b}$ for independent labels and $1/n$ for a shared label. Taking $b=\lceil\sqrt M\rceil$ changes none of these identities. Repeated conditional draws given a single exterior reduce the additional simulation variance of AE293 by $1/b$, leaving the selection bias in (2) in place.

For [CR294](critic294.md) with unit noise, a fixed gapped energy already defeats every shorter schedule. The longer fair schedule has uniform loss, and the lowest massless mode still defeats that schedule as the physical side grows. Its full independent Bose family with the indicated momentum cube fails [GA30.5](activation30.md#limits-and-discrimination). A static or arbitrarily rare slow sign repeated in every retained record defeats even the longer lower, with zero conditional residual regardless of (1)–(2). These controls test implications, not the Wilson measure.

**Decision.** Prioritize the $O(M^2)$ lower with [noisy flags](noisy294.md) where the upper comparison needs no entropy hypothesis. For complete erasure test the entropy in (6) first on one positive-wait matched candidate. Only pursue the shorter schedule if those exterior tilts are large enough. A different attempted comparison replaces two conditional copies by a single actual path using low-action swaps. A large action in the discarded outer part of one copy need not be paid by the other path after exchange. The uniform short coherent test fails in IC106 §5. No such replacement is used here. Retain the ordinary heat target of [IP292 §2](pins292.md).

## 5. Source steps used to design the test

Continued the [OpenAI reading](reading-openai.md) in the original LaTeX. [Euclidean 72–110](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L72-L110) compares common and independent wires and the cost of a copy on a segment. [Arithmetic 6991–7090](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6991-L7090) gives the finite abelian subgroup formula using the sizes of the two projections divided by the code size for the cut rank, then bounds copying by the increase in mean width. Here an orthogonal conditional component supplies a common subset at two times. Charging every member of that set separately would replace $\sum b_i=C_0$ by a degree-weighted sum. Neither the real weighted chain nor its product expansion is a uniform subgroup tensor.

[Adelic 416–467](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L416-L467) subtracts the product inequality from the norm contributions to bound the total expected local gaps by height. [Simultaneous 9211–9274](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L9211-L9274) projects powers to fixed total multidegrees. The cost per copy at fixed truncation $D$ is at most $ksW(S)\log(nD+1)/n$ before taking further limits. [Dedekind 6053–6119](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6053-L6119) fixes one sector and compares the minimizing clause after lowering with its maximizing facet before lowering, using compactness to localize the active choices. In (2) the same allocation works before and after the lag comparison. There is no arithmetic product inequality for the selected exterior. Jensen charges a real entropy that can be order $\beta$ even on one component by taking $n=\lceil e^\beta\rceil$ in §4. Optimizing an index for each realized path and subsequently using its unconditional marginal would omit that cost.

Separately, Levent Alpöge's [original outline](https://alpo.ge/remark.pdf#page=4), pp. 1, 3 n. 4 and 4 items 8–10, 12 and 14–16, proposes multiplicity through square-root length iterated theta lifts between definite unitary groups, paying norms and level and using a common Bessel period by seesaw across characters. No corresponding divisibility or orthogonality across Wilson repetitions is available. The independent and common label tests in §4 explicitly distinguish those costs.

For the December Alpöge–Anonymous–Claude work, continued [the saved record](reading-alpoge.md) using [the distribution list](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html), [Andrew Sutherland's report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) and the unofficial Deicyde mirror. [M40988 1–45](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M40988.lean#L1-L45) defines the integrated quartic profile, [M29208 1–66](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M29208.lean#L1-L66) the finite set and displaced truncated share bounds, including the nonnegative shares of total at most one. [M62381 1–94](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L1-L94) imports comparison estimates for a Galois number field and converts ranges at $\lceil\sqrt x\rceil$ with $\delta<1/2$. [M98999 82–141](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M98999.lean#L82-L141) uses positivity on subsets and bounds the displacement separately by dropping a share bounded by one. The distinction appears directly in (4). A partition into shares gives (2), while dropping each share separately gives (1) with its extra sum. No archive verification, Lean replay or number-theoretic implication is claimed.
