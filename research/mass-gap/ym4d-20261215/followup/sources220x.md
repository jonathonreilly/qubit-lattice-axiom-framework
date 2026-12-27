# LI220x. Discarding atypical individual rows before the logarithmic-time test

27 December 2026 UTC. Working argument on the true stationary isotropic four-dimensional Wilson SU(2) cylinder of [VL220x](lag220x.md). Keep its action, limits, stationary law $\mu$, spatial volume $V=s^3$ and positive transition $P$ at fixed cutoff. Write
$$
 Q(dx,dy)=\mu(dx)P^u(x,dy),\qquad
 \ell=dQ/d(\mu\otimes\mu),\qquad
 B_s(w)=1+ E_Q\, w(x)w(y)\min\{\sqrt V,\sqrt{(\log\ell)_+}\}.
$$
Here $u$ is a positive integer and $0\le w\le1$ is any measurable function of one physical row. No spatial symmetry of $w$ is required. The density includes **both** Perron factors in the denominator of the normalized kernel against the stationary measure. The masks at the two ends are the same function. They do not alter the transfer.

## 1. A weaker sufficient upper and a Wilson inequality

Let $J=H-UH^*$ be any fixed exact time-normal skew mark as in [SA219p §2](skew219p.md), shifted into the future if needed. Write $f_i=[J_i]$ for the conditional row representatives at its $V$ spatial locations. For $E\ge0$, $L_E=\mathbf1_{[e^{-E},1]}(P)$,
$$
 \|L_E f_0\|^2
 \le C_H\left(\|1-w\|_{L^2(\mu)}^2+
                      e^{uE} B_s(w)/\sqrt V\right).                  \tag{1}
$$
The first cost **does not** carry $e^{uE}$.

To prove this take the two reflected arrays $X_i,Y_i$ at the two ends of the interval as in SA219p (7). Conditional on boundary rows their exterior extensions are independent. Under independent rows with the same extensions, denoted by $R$, let
$Z=|\sum_i X_iY_i|/\sqrt V$.
Conditioning on the second array, SA219p (6) yields $R\{Z>z\}\le 2e^{-c_H z^2}$ by optimization, and $Z\le C_H\sqrt V$. The joint experiment has density $\ell$ against $R$. On $\log\ell\le c_H Z^2/2$ the weighted contribution to $E_Q[w(x)w(y)Z]$ is at most
$E_R[Z e^{c_H Z^2/2}]\le C_H$,
where $Q$ now includes the extensions. On the complementary set use the two bounds on $Z$ in the definition of $B_s$. Consequently
$$
 0\le V^{-1}\sum_i\langle w f_i,P^u w f_i\rangle
                \le C_H B_s(w)/\sqrt V .                             \tag{2}
$$
Use $L_E\le e^{uE}P^u$ on each masked vector. The squared projection norm for the **unmasked** vectors is independent of $i$. Average the squared triangle inequality and use $\|f_i\|_\infty\le\|J\|_\infty$ on the difference. This proves (1). An asymmetric pair deletion would not give the same positive quadratic form.

In particular suppose there exist masks with $\|1-w_s\|_2=o(1)$ and
$$
         2u\sim C\log s,\qquad B_s(w_s)\le s^{\delta/2+o(1)},
                        \qquad 0\le\delta<3.                         \tag{3}
$$
Then (1) vanishes for every $E<(3-\delta)/C$. Weak convergence from fixed-time moments, using a slightly larger $E$ first, excludes the band for the skew marks in the local limit. The $1\pm P$ multipliers, last-bond approximation and disintegration in VL220x §4 therefore give (12) there for every supported phase, with (3) replacing the information assumption. This controls the entire centered space after any wait in the chosen phase. The physical conclusion at $2u\sim C_*m\log(s/m)$ is unchanged subject to the **same** total matching, continuity and nontriviality obligations. No statement about vanishing-mass finite-side levels is inferred.

With $w=1$, Jensen gives $B_s(1)\le1+\sqrt{I(Y_0;Y_u)+1/e}$ because $\ell\log(1/\ell)\le1/e$ on $\ell<1$. This recovers the information and hence neutral heat sufficient tests. The new estimate permits deleting individual row sets with **arbitrarily slowly** vanishing mass and allows a first moment of a clipped square root on the rest. The construction concerns actual likelihoods, without access to a preferred basis of slow vectors.

## 2. What survives conditioning and multiplication

Partition the row space into finitely many cells $A_i$ of masses $p_i>0$, set $q_{ij}=Q(A_i\times A_j)$, and let $I_{ij}$ be the mutual information under that joint conditional law. Then
$$
 \sum_{i,j:q_{ij}>0}\frac{q_{ij}^2}{p_ip_j}\exp I_{ij}
 \le\sum_{i,j}\int_{A_i\times A_j}\ell^2\,d(\mu\otimes\mu)
 =\operatorname{Tr}K^{2u}\le V\operatorname{Tr}\Pi K^{2u}.             \tag{4}
$$
Indeed the density of each conditional pair against the product of the two singly conditioned original marginals is $\ell p_i p_j/q_{ij}$ on that rectangle. Relative entropy against this product equals $I_{ij}$ plus two nonnegative marginal divergences. Apply Jensen under the conditional pair. Squaring the reversible kernel gives the first equality, and translated heat traces are nonnegative by direct integration. In particular for a cell with survival $r=q_{ii}/p_i$ the upper on $I_{ii}$ is $\log\operatorname{Tr}K^{2u}-2\log r$, independent of how small $p_i$ itself is. This does **not** give a free skew exponential moment under a single conditioned marginal. That moment was used in (2) in the original product measure.

For $n$ independent histories, the sum on the left of (4) is raised to the $n$th power under the product partition. Probabilities multiply and conditional informations add. Shared copies need not obey this multiplication. Rejection sampling a specified surviving cell pair independently $n$ times uses $n/q_{ii}$ ordinary histories in expectation. A single hidden bit shown repeatedly has information at most $\log 2$, whereas independent identical fair pairs have $n\log 2$. In (8) of VL220x at logarithmic lag one has $q_{ii}/p_i\to1$ for the selected event by the uniform path estimate.

## 3. Failure tests

* Let one row consist of a flag of probability $p=1/\log s$ and $V$ independent fair bits. The cells are the entire ordinary block and one singleton per flagged word. Take $P=(1-1/V)E_{\rm cell}+V^{-1}E_{\rm all}$, with stationary conditional averaging on this partition and unconditional averaging. It is strictly positive as a kernel and positive semidefinite. At $u\sim C\log s/2$ write $r=(1-1/V)^u$. The likelihood is $1-r$ plus $r$ divided by the common cell mass when the cells agree. Thus $B_s(1)\gtrsim p\sqrt V$ and information is at least $c pV-O(1)$ from diagonal flagged pairs. Both fail every fixed power saving. The ordinary block mask instead has $B_s(w)=O(1)$ and squared error $p\to0$. Ordinary local bits become fresh in the limit. Flagged modes persist in the finite-side spectrum. This strict separation tests the likelihood hypotheses, without assuming this auxiliary chain has all Wilson insertion properties.
* A deletion of arbitrary atypical **pairs** fails even for a translation-invariant refresh chain. Use $V$ fair bits and $P=e^{-M}I+(1-e^{-M})E_{\rm all}$ with $0<M<3/C$. At $u\sim C\log s/2$ the equality event has probability $e^{-Mu}+O(2^{-V})=o(1)$. Dropping it leaves $\ell<1$ everywhere else, but the local energy is exactly $M$. Any admissible single-row mask retains the diagonal contribution $\gtrsim e^{-Mu}\sqrt V$ since $E_\mu w^2\to1$. This gives precisely the exponent $\delta=3-CM$ in (3). Taking the one-step energy to be $1/\sqrt{\log s}$ gives a static local limit and still permits erroneous pair deletion.
* For the massless free oscillator control of VL220x §5 the failure persists under **all** admissible masks. With the zero oscillator removed, the log likelihood for real independent stationary Gaussian coordinates with ratios $r_j$ has mean $I=\sum_j -\tfrac12\log(1-r_j^2)$ and variance $\sum_j r_j^2\le2I$ under the pair law. Indeed diagonalize each standardized bivariate covariance in its sum and difference coordinates. The centered log density is $r_j(Z_+^2-Z_-^2)/2$ with independent standard real normals. At fixed cutoff the low frequency cube gives $I\gtrsim (s/\log s)^3$ by the same modes as the neutral opposite-pair test. Thus $\log\ell\ge I/2$ with probability tending to one by Chebyshev. Both masks exceed $1/2$ with probability tending to one by their marginal condition. This violates (3) for all $\delta<3$. No zero-energy degeneracy was needed.

## 4. Primary reading and decisions

This extends the [OpenAI](reading-openai.md), [Alpöge](reading-alpoge.md) and [219p](sources219p.md) reading records. The comparisons below motivated the tests, without importing arithmetic conclusions. Locations are the portions checked for this argument.

* In the [OpenAI primary repository](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints), Euclidean build/intro.tex 51–96 separates the cost of a common label from independent edge variables. Arithmetic build/main.tex 451–511 uses disjoint entries of identity blocks, squared errors and a surviving minor. An entrywise deletion on the positive Wilson density does not preserve the spectral test. Here the restriction is the same individual-row factor at both ends in (2). In (4) there really are disjoint rectangles for the squared norm. No identity blocks, integrality or divisibility of Wilson minors are known. [Two positive boundaries](tensor220x.md) prices a real exterior minor separately.
* Adelic build/main.tex 413–458 combines local norm losses at different places through height. Simultaneous build/main.tex 737–780 uses compatibility of restrictions when passing to larger systems. There is no number-field height argument for these rows. One common spatial average of the masked quadratic forms and one choice of masks suffice in (1), while the inverse on the compact coordinate image in VL220x §3 keeps the selected local law consistent. Dedekind zeta build/main.tex 5813–5860 fixes sensors before the pressure limits and charges possible positions of activation. In (2) the product-law estimate holds for each fixed second array, before selecting either endpoint. Optimizing against the actual partner first would invalidate that use.
* Separately, [Alpöge's original remark](https://alpo.ge/remark.pdf), pp. 1, 3 n. 4 and 4 items 8–10, 12, 14–16, outlines iterated square-root-length lifts, multiplicity costs, the common Bessel period and averaging over integral structures. In the [November mirror](https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src), Formalism/ThetaLiftIndependence/ThetaOrbitSums/ChainScalar.lean 1–45 reverses adjoints and stays in invariant spaces. Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean 81–150 uses decay and common support across the two normalizations. In (4) the two orientations of the same transition are adjoints against **one** stationary measure. Changing to separately conditioned weights requires the factors $q_{ij}^2/(p_ip_j)$ even before taking products. The exact row return uses the original transfer and its positive exterior laws. There is no arithmetic multiplicity theorem on these real sectors.
* The December Alpöge–Anonymous–Claude [source](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) are a separate record. Read the Lean text via [the unofficial December mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P), M40988 8–34 (truncated smoothing), M29208 15–62 (nonnegative shares summing to at most one and finite exceptions), M56340 288–335 (weighted terms at individual indices), M62381 21–61 (rounding below the square-root exponent with strict slack), M98999 55–102 (scale displacement and tail comparisons), M71675 81–110 and M13249 24–54 (arithmetic hypotheses and assembly). These motivate keeping both the removed mass and the retained weighted cost. The strict slack $E<(3-\delta)/C$ is taken only after (1). No prime distribution, finite-field comparison, release-to-mirror identity or formal replay is asserted.

**Decision.** Seek an upper on the actual truncated likelihood in (3) after removing rare **rows**. This permits removing even polynomially large conditional information carried by a slowly vanishing sector. The equality-event example forces retention of rare pairings spread across ordinary rows. A sufficient intermediate test is to bound the integral over $0\le z\le\sqrt V$ of $Q\{x,y\in D_s,\ \ell>e^{z^2}\}$ for a single row set $\mu(D_s)\to1$. This is the layer formula for the nonconstant term of (3). The needed strict power saving at logarithmic running is open. [Rational tests](sources220x.py) address the rectangular weights, tensor square and sign failure only.
