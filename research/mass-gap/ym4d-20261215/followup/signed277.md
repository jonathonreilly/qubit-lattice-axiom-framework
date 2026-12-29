# RS277. A signed one-field test that short Wilson sweeps cannot erase

29 December 2026 UTC. Same-lineage working argument from c7882ac1. Uses [LM276 §§1,6](local276.md), [UV235 §§1–3](outside235.md) on the volume-first [MT200 §§1–4](match200.md) inputs and [HM273 §1](match273.md) for one fixed test. [Finite checks](signed277.py). No phase or empirical assumption. The law used to find a rare start and the law sampled by the updates will be different.

## 1. Statement

Use [WS275 (1)](adaptive275.md) on the ordinary isotropic four-dimensional Wilson SU(2) torus with probability Haar, cost $x_N(1-\operatorname{Tr}U_p/2)$ per positive face, $m=m_N$, $s=8\lceil m^5/8\rceil$, $V=s^4$. Start at an exact torus sample from $h$ independent inputs, independent of all the update tapes. Apply any field-independent mixture of ordered lists of at most $n\ge1$ layers of LM276, block diameters $<b$, $b\ge1$. There is **one fixed** bounded HM273 reading $Q$, a finite sum of products on a *single* field, such that, whenever
$$
                        n^3 b^4=o(m^4),
$$
the total $S=\sum_z Q_z$ obeys
$$
                     E_0 e+\sqrt{h B}\ \ge cV                       \tag{1}
$$
eventually, with $c>0$ independent of the lists, their mixture and the realization on tapes. In particular this excludes $E_0e=o(V), B=o(sV/x_N)$ for $h=O(x_NV/s)$, including one shared start and $O(m^{5/4})$ ordered sweeps. It does not lower bound the discrepancy between two Gibbs laws.

## 2. Localizing the conditional expectation

Average the update kernel over conjugation by torus shifts and the 16 axis sign changes. Denote the averaged operator by $K_s$. For a total $S$ invariant under these transformations, a rise of $cV$ in $K_s S$ above its ordinary mean on a set of positive torus probability suffices for (1). Indeed some conjugated initial law, absolutely continuous with respect to the ordinary one, yields that rise for the original sampler. Lift its density to the start inputs and keep all tapes the same, coupling the two sets of starts independently. Both input points lie in the required common set of full measure. Charge only the start coordinates in WS275 (1) and apply Cauchy at the reference point. No likelihood factor enters.

Lift the symmetrized lists periodically to the infinite lattice. At these sizes $nb=o(s)$, so each block has a unique lift up to period translations, and distinct lifted blocks in a layer still share no face. The resulting operator $K$ commutes with translations and axis reflections. Work under the unselected infinite law $\mu$ at this cutoff in MT200, with stationary time, both spatial half weights, temporal links integrated and each spatial cylinder's own Perron divisor before the spatial limit. On local functions every layer is a conditional projection. Indeed the DLR kernels on any finite selection of updated blocks factor given the complement and depend only on links outside the layer. Periodic lifting here repeats **block positions**, never the redraws. In a box away from the torus seams the local conditional expectations agree as functions of the start, provided their full backward neighborhoods fit. Use $B_0=4b$ as a bound on propagation per layer including reflected link bases.

For $|f|\le1$ supported on the links of a cube, let $f[d]$ be $E_\mu[Kf\mid\text{links in the cube enlarged by }d]$. Then
$$
 \|Kf-f[d]\|_2\le C\exp[-c_0 d^2/(nB_0^2)]                       \tag{2}
$$
and the error vanishes for $d\ge nB_0$. To see this, pair against any unit $g$ orthogonal to the enlarged cube. In the proof of [LM276 (5)](local276.md) every sublist of length at most $\lfloor d/B_0\rfloor$ has zero pairing with $g$ by support. This gives the same vanishing derivatives at one, including order zero. Apply its polynomial bound, using contraction when $d^2\le CnB_0^2$, then take the supremum. The proof for the infinite law uses the same projections and only finitely many active blocks on each sublist applied to $f$. This is localization in second norm under $\mu$, without a pointwise coupling. For a gauge-invariant $f$, $Kf$ is gauge invariant by covariance of each redraw. One may always take a gauge-invariant version of $f[d]$ by averaging over the vertex gauges of its cube, since $\mu$ is gauge invariant.

## 3. Finding a local bias on the same trajectory

Fix a sufficiently late stage $j$, $a=k_jm/m_{i_j}$ and the time-even $[0,1]$ conditional mark $F$ of UV235 at that level. Use the limiting fixed output coefficient on the HM273 subsequence as in LM276 §2. Choose $j$ with $2a+d_jm/m_{i_j}<m/8$. Put
$$
              D=F-\tau_{2ae_0}F,\qquad g=\tau_{-ae_0}F.
$$
By UV235 §§1–2 the separated covariance difference $\mu(Dg)=C_a-C_{3a}$ is bounded below by a fixed positive constant. For every $|z|_\infty\le\eta m$ with sufficiently small **fixed** $\eta>0$, this remains true with $D$ replaced by $D_z$. Indeed the buffered displacement estimate in UV235 §3 applies across each of the two fixed positive physical gaps. In the joint spectral representation its cost is bounded by $C|z|_\infty\sup_{0\le x\le1}x^{\lfloor\delta m\rfloor}(1-x)$ with $\delta>0$ fixed, using the MT200 cone and taking the earlier placement for backward shifts. Choose $\eta$ also small enough to keep separation from $g$ at least $\delta m$ and all $D_z$ inside the cube of radius $m/4$. This uses no cone on a finite torus.

Write $U$ for this centered window of shifts, $f=|U|^{-1}\sum_{z\in U}D_z$. By LM276 (5) for $g$ separated from $f$, $\mu((Kf)g)\ge4\alpha>0$ eventually for some fixed $\alpha$, since $nB_0^2=o(m^2)$. As $0\le g\le1$, the probability $\mu(Kf\ge2\alpha)$ is at least $2\alpha$.

## 4. Doubling before paying for the larger neighborhood

Let the cell side be $P=2m$ and let $0<\varepsilon<1/16$ be a small constant to be fixed. Take $J\ge0$ least with $\varepsilon P 2^J\ge nB_0$, and use
$$
 d_l=\lceil\varepsilon P 4^l/2^J\rceil,\quad 0\le l\le J,\qquad
 R=\frac{\varepsilon^2 P^2}{4^J n B_0^2}\longrightarrow\infty .     \tag{3}
$$
Indeed for $J>0$ the last quantity is at least $\varepsilon^4 P^4/(4 n^3 B_0^4)$, and for $J=0$ use $nB_0^2=o(m^2)$. By (2) the error at stage $l$ is $\le C\exp(-c_0 R16^l)$. The last reading is exact.

In $[0,P2^l]^4$ use the $16^l$ cells of side $P$. At center $P(u+\mathbf1/2)$ use the translate of $f[d_l]$ with axes reflected according to the parities of the four indices $u$. Here the conditioning cube before enlargement has radius $\lfloor m/4\rfloor$. Set a term to zero if its enlarged cube is not strictly inside the big box. Call the average, with the zeros, $A_l$. The fraction omitted is at most $C d_l/(P2^l)$. Indeed no term is omitted until the extra distance reaches a fixed fraction of $P$, after which counting the bordering cell layers gives the bound. Thus the sum of omitted fractions through $J$ is $O(\varepsilon+P^{-1})$.

We claim $\mu(A_J\ge\alpha/2)>0$. At stage zero the probability at threshold $\alpha$ is at least $\alpha$ eventually by (2)–(3). Given probability $p_l$ at the current threshold, reflect the event successively across the four far faces to double the side. After each reflection the intersection of an event with its reflected image has probability at least the square of its original probability, by axial reflection positivity applied to the centered indicator. The original support lies on one side. Thus all 16 copies satisfy the old threshold with probability at least $p_l^{16}$. Their orientations agree with the parity convention since reflection sends $u_i$ to $2^{l+1}-1-u_i$ in the reflected direction. The law and $K$ respect these symmetries.

Replace the 16 averages by $A_{l+1}$. For changed omissions pay the sum of the two omitted fractions deterministically. On common retained cells the mean absolute replacement error, **unconditional** under $\mu$, is at most $2C\exp(-c_0R16^l)$ by (2), since the two terms approximate the same $Kf$ in the correct orientation. Lower the threshold additionally by $\alpha 2^{-l-4}$. Markov's inequality gives
$$
              p_{l+1}\ge p_l^{16}-C_\alpha 2^l e^{-c_0R16^l}.        \tag{4}
$$
Choose $\varepsilon$ so total losses are $<\alpha/2$ eventually. For $R$ large, $p_l\ge\exp[-L16^l]$ at all stages, with $L=\log(1/\alpha)+1$. In fact under this lower bound the subtracted term is $\le p_l^{16}/2$ uniformly in $l$. Iteration of the resulting negative log recursion after division by $16^l$ costs at most $(\log 2)/15$. This proves the claim. A single application of (2) to an event already copied out to radius $nB_0$ would instead compare $m^2/(nB_0^2)$ with $(nB_0/m)^4$, which loses the stated range.

Continue doubling the event with no more replacements until the side $P2^t$ is between $s/8$ and $s/4$, possible since $P2^J=o(s)$. Place this box well inside the torus. Missing cells in the repeated pattern of stage $J$ cost at most $C(\varepsilon+1/P)$ when all their exact terms are restored. Decrease $\varepsilon$ at the outset to make this below $\alpha/4$. On a positive probability event the cell average of the exact oriented $Kf$ is then at least $\alpha/4$. All neighborhoods used now lie inside the torus away from its seams. Its initial law assigns positive probability to this same event because at fixed cutoff both finite marginals are equivalent to product Haar by the bounded Wilson density and the DLR specification. This alone suffices here. Section 6 also prices the transfer of the event.

## 5. A single-field signed sum

For $\sigma\in\{\pm1\}^4$ let $D^\sigma$ be the corresponding reflection of $D$ about the origin. Fix a large integer $H$ independent of the cutoff and take
$$
 Q_z=\frac1{16}\sum_\sigma
       \left(\frac1H\sum_{h'=0}^{H-1}D^\sigma_{z+2P h'e_0}\right)^2 .       \tag{5}
$$
Products use independent conditional histories on the **same** field, including coincident terms. All offsets are fixed physical rationals with exact mesh placement. One common shift puts the word in the positive half. Its total is unchanged by all torus translations and axis reflections, including reversal of the progression by reindexing.

Under the ordinary torus law $W$, $WQ_z\le 1/H$. Indeed for two distinct terms of the progression the product mean is $2C_t-C_{t+2a}-C_{t-2a}\le0$, $t$ their positive separation. For each orientation use its own time-even $F$. At all these disjoint lags the positive time transfer with both spatial half weights and integrated time links gives the two-mark trace as a nonnegative sum of exponentials in $t$ by the self-adjoint insertion formula of LM276 §3. Thus it is convex, and subtracting the mean square does not affect convexity. The diagonal terms are at most one.

Use the uniform probability on pairs $(z,\sigma)$ and write $w(z,\sigma)$ for the indicator of the windows of §4, each with its assigned orientation. Their mass $q$ is bounded below by $q_0>0$ since $|U|\asymp_\eta m^4$ and the big box has side at least $s/8$. On the event found there,
$$
          \langle w,K_s D^\sigma_z\rangle\ge q\alpha/4 .
$$
A shift of $w$ by $2Ph'e_0$ costs $O(HP/s)$ in first norm since the interior pattern repeats. Hence pairing with the average in (5) after $K_s$ gives at least $q\alpha/8$ eventually. By conditional Jensen and Cauchy with $\|w\|_2^2=q$,
$$
                       V^{-1}K_s S\ge q_0\alpha^2/64 .
$$
Fix $H>128/(q_0\alpha^2)$. This proves the positive rise used in §2, and (1). One may subtract $1/H$ in (5) for a signed reading with nonpositive ordinary expectation. The comparison and rise are unchanged.

In fact $n^3b^4\le c_*m^4$ works for a sufficiently small fixed $c_*>0$. Fix the seed constants first with slack in the separated covariance, then $\varepsilon$, then $c_*$. Now $nB_0^2/m^2\le16\sqrt{c_*}$, so LM276 (5) still gives §3 by taking $c_*$ small. The only need for divergence in (3) was to exceed a constant in the initial comparison and (4). For $J>0$ the lower bound there is $\gtrsim\varepsilon^4/c_*$ and for $J=0$ it is $\gtrsim\varepsilon^2/\sqrt{c_*}$. Also $nB_0=O(m^{4/3})=o(s)$ in this larger range.

## 6. A cost for every exact sampler

The probability in §4 is at least $\exp(-L16^t)$ under $\mu$, since each further doubling takes at worst a sixteenth power. Thus the same event for the initial torus field has probability at least
$$
             \exp[-C V/m^4-Cx_N s^3]\ge\exp[-C' V/m^4].
$$
Indeed use the interior box as part of an $s$-cube of links based at lattice sites. Condition $\mu$ on the exterior. Its density on the cube and that of $W$ differ in the unnormalized action only at $O(s^3)$ faces, each of bounded cost $2x_N$. The ratio of normalizers satisfies the same exponential bound. Integrate over exteriors and use $x_N\asymp\log m$, $s\asymp m^5$. This is a lower bound on the probability of the event, with no assertion of typicality.

Take the identity list in the argument for the same $Q$. We obtain
$$
 W\{S-WS\ge cV\}\ge\exp[-C V/m^4].                                \tag{6}
$$
For **any** exact realization of $W$ on independent inputs, even a nonlocal one, tilt by this event. The entropy of the lifted law is at most $C V/m^4$. The coupling in WS275 §1 now gives
$$
                       E_0e+C'\sqrt{B V/m^4}\ge c V .
$$
Thus a subvolume defect requires $B\gtrsim m^4 V$. Likewise [WM275 (2)](match275.md) applied to the lifted law gives $c\le\overline w+C'\sqrt{k/m^4}$ by comparing conditional upper endpoints to their reference means, so vanishing mean width needs occurrence $k\gtrsim m^4$. This restriction survives arbitrary decompositions of the input randomness. It leaves a factor of order $m/\log m$ below the sufficient budget in WS275 (2). The stronger (1) uses the shared structure of the initial inputs.

The same cost restricts the choice of tilt in [GP274 §4](match274.md). Write $J_m(u)$ for its four-field quantity with any $u>0$. Then
$$
                     J_m(u)\ge c_1-C_1/(u m^4).                     \tag{7}
$$
Indeed average the conditional law in (6) over all translations, obtaining a law $\nu$ with the same rise in $S$ and no more entropy. Approximate the bounded continuous output test for (5), shifted to positive time, within $c/4$ by a fixed finite linear combination of GP274 tests on that list. Conditional averaging preserves this error. For some $c_1>0$, weighted Cauchy therefore gives $\sum_i p_i^2(\nu F_i-W F_i)^2\ge c_1$ on the included list eventually, since all the finitely many weights are positive. Use $\nu\otimes W\otimes\nu\otimes W$ in the entropy variational lower bound for the exponential mean. Its entropy cost is at most $2CV/m^4$ and the four-field mean is the sum of squares at every site. This proves (7). It excludes $u m^4\to\infty$ for vanishing pressure. It leaves the proposed $u=m^{-9/2}$ untouched.

## 7. Controls, prior work and choice

The [finite controls](signed277.py) enumerate a positive twelve-site ring with edge weights three for equal signs and one otherwise. For a two-step difference of the bit and progression of pitch four and length three, averaging over one parity redraw gives score $7/12$ at a repeating $++--$ start. Its ordinary mean is below $1/4$. Three alternating layers test the projection residual and its failure to vanish one step early. The script also checks reflection with a wrong-sign control, the scale comparison and hidden stationary weights. It is no simulation of the Wilson scaling limit.

Without squaring, the sum of the translated $D$ is identically zero on every configuration. With an independent complete redraw, $K_s S$ is constant, so this proof by changing starts alone fails for unrestricted nonlocal layers. That says nothing about the charge for the new tapes. The ordinary autocorrelation test used in §3 sees a gapped stationary fair bit with decay $e^{-t}$ and also the same bit augmented by independent bits with rates $1/l$, $l\ge1$. Finite products are total and their rates add. Thus the latter process has simple vacuum and no positive edge. An unobserved static bit of any fixed mass $p\in(0,1)$ adds another invariant even for arbitrarily small $p$. Neither addition changes the observed test. These controls concern inference only. No estimate of the full physical slow spectrum follows from the sampler obstruction.

Compared J.-R. Chazottes, S. Gallo and D. Y. Takahashi, [Finitary coding and Gaussian concentration for random fields, v2, §3.3, Proposition 3.3, proof pp. 15–16](https://arxiv.org/pdf/2602.14618#page=15). A nonnegative summable convolution on a normalized growing box indicator asymptotically attains its mass, by counting translated box intersections. In §5 the repeating orientation mask replaces the box indicator. Its boundary error is in first norm against a bounded **signed** prediction. Unlike a lower on one choice of overlap coefficients, (6) charges every admissible comparison through the actual probability of a translated score. For repeated reflection compare Marek Biskup and Roman Kotecký, [Theorem 2.4, (2.10), p. 6](https://arxiv.org/pdf/math-ph/0505011#page=6). Their finite-torus chessboard inequality is a comparison only. We prove the required one-event bound at each step by centered reflection positivity and allow the event to change between doublings. No outside theorem is needed. Compared WS275, WM275 and LM276. Default-branch and open-PR searches on Wilson tilted blocks, signed Wilson sampler, Gibbs locality ordered layers, Wilson chessboard event, Wilson reflection resampling and Chazottes concentration gave no matching hit. No novelty inference. Earlier work used the coding upper. Its sharpness argument addresses the overlap coefficients. The event estimate here is needed to test arbitrary choices of the coefficients.

**Decision.** Retire the shared-start method for a uniform signed one-field comparison in the range of (1). Keeping just the unsquared difference, or comparing a single tilted event after all doublings, misses this result. For the static comparison test a nonlocal sampler, or a decomposition with many initial inputs, on the scale $m^4 V\lesssim B=o(sV/x_N)$ at subvolume defect. In particular, test whether coarse conditional output means can be coupled at cost of order $m^4V$ after retaining entire physical blocks of inputs. This lower bound does not show such a coupling exists. Total interacting identification, unselected simplicity and a uniform physical edge remain open.
