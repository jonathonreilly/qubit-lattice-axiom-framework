# TP251. A repeated spatial edge can be removed at temporal separation of order $\beta$

28 December 2026 UTC. Keep [FP251 §§1–3](forest251.md)'s actual capped spatial prior and joint limit. The issue is an edge appearing in a block at multiple times. One common Haar frame alone does not remove it. Use time increments **at one vertex**, conditionally on the other vertices, before the spatial reductions. This gives a fixed fractional pressure loss even when a bounded number of time gaps are only of order $\beta$. No small-core comparison or large-$k$ hypothesis enters.

## 1. Deletions

Use the selected spatial multigraph with a time on every edge. Before applying FP251's deletions, repeat this additional operation in any fixed order.

* Select a vertex whose remaining incident entries occur at pairwise distinct times. Delete all its remaining edges. Record each consecutive difference $l$ between the ordered incident times. Zero or one incident entry incurs no charge.

Require the remaining graph to disappear by FP251 §1. Suppose for some fixed $\delta>0$ all recorded gaps satisfy $l\ge\delta\beta$. There are an absolute $c>0$ and $C_\delta<\infty$ such that, putting $J=\sum_l e^{-c l/\beta}$ over **all** charged gaps and $p$ equal to the independent Haar probability of the block event with its actual bins, we have
$$
 e^{-C_\delta J-o(1)}p\le D_k(A)^{1/k}
 \le e^{o(1)}[1-e^{-C_\delta J}(1-p)] .                            \tag{1}
$$
The errors are uniform in the event and every even $k\ge4$. The same holds with the complement. Thus $J\le J_0$ gives
$$
 \min\{D_k(A),D_k(A^c)\}^{1/k}\le
                  1-\tfrac12 e^{-C_\delta J_0}+o(1).
$$
This is a strict upper for a genuinely cyclic family of tests. It includes a bounded number of repeated edges separated by $\delta\beta$ with any disjoint spanning forest on the other vertices. One can choose the constant in $R=\lceil C'\log m\rceil$ to accommodate such a pair. For a large number of short repeats the bound degenerates. No hypothesis about the smallness of the event under the genuine Wilson law is needed.

## 2. A uniform lower on the vertex transition density

Work after the gap replacement of FP251 §3, in a single marked block. Fix all original rows. The initial gauge $g$ has product Haar law. The successive group increments $h_j$ are independent with the normalized densities $p_j$ of [GH250 §1](gauge250.md). Given the initial frames and increments at every other vertex, a chosen vertex still starts Haar, independently of its own increments. Each of its conditional increment densities is a quaternion exponential with field length at most $6\beta$, since only six incident spatial bonds contribute. The conditional increments remain independent over time.

The product over a gap of length $l$ has in dimension $j$ a scalar times a unitary as Fourier coefficient. By the single-vertex calculation of GH250 (2) its norm is at most $\exp[-c(j-1)l/\beta]$. The density therefore differs from one by at most $C e^{-cl/\beta}$ for $l\ge\beta$. For $l\ge\delta\beta$ we also claim a uniform strictly positive lower, for sufficiently large $\beta$. This matters when the last absolute error could exceed one.

Split the gap into two consecutive halves each of length at least $\delta\beta/3$. Along any sequence, pass to a subsequence for both halves so that their Fourier matrices converge entrywise in every dimension. The exponential bound gives uniform convergence of the densities by summing $j^2 e^{-c\delta(j-1)/3}$. Each limit is a nonnegative continuous density of integral one and has dense positive set. Indeed its restriction to any translated unit-speed great circle in $SU(2)$ is real analytic. Dimension $j$ on such a circle has frequencies bounded by $j-1$ (the symmetric power of the defining representation), so the series converges also on a fixed complex strip of sufficiently small width. Vanishing on an open ball would force vanishing along each great circle through its center. The convolution of the two limits is strictly positive everywhere since the two corresponding positive open dense sets intersect after any translation and inversion. Its minimum is positive by compactness. Uniform convergence of convolutions now contradicts any sequence with minima tending to zero.

Together these estimates give a pointwise lower $\exp[-C_\delta e^{-cl/\beta}]$ for each gap, enlarging $C_\delta$ on the bounded intermediate range. The constant is existential. The proof does not invoke a diffusion approximation.

## 3. Retain the conditional measure at every deletion

Condition on all direction entries as well as the original rows for now. Conditional on the other vertices, the selected frames at the chosen vertex have first marginal Haar and transition densities from §2. Their joint law dominates independent Haar times the product of the stated lower factors. Each selected frame appears in exactly one remaining entry at its time. Left or right translation and inversion preserve Haar, so the same comparison replaces these entries by independent Haar while leaving every other reading fixed.

After this replacement the integrand no longer sees that vertex's frames. Integrate against the **original** law of all frames including the latent vertex, retaining its dependence on the others. The same conditional comparison thus applies successively without any claim about independence of neighboring increments. The new Haar readings stay independent. For the remaining graph use FP251 §§2–3 after reinstating the posterior law of directions. This proves a lower $e^{-C_\delta J-o(1)}p$ on the one-block probability conditional on all original rows. Apply the same lower to the complement before multiplying over blocks, which are conditionally independent after gap replacement. Restoring the gap densities and the GH250 short windows costs $e^{o(1)}$ per root. This proves (1).

There is a genuine short-gap obstruction to this conditional argument. Fix every incident temporal bond in the conditional fields to favor the identity at strength $6\beta$ in total, as happens at identity rows and identity neighboring increments. The mean chord square of a single draw from identity is $O(1/\beta)$ by GH250 §3. For $l$ independent draws the mean chord square of their product is $2(1-a^l)=O(l/\beta)$, with $a$ the single real quaternion mean. At $l=o(\beta)$ the probability of the fixed opposite hemisphere tends to zero, precluding a uniform positive Haar lower. This is a failure of a **uniform conditional comparison**, with no assertion about the typical physical law. A time-independent latent sign could still live in a different short-cycle observable.

**Decision.** In the all-split pressure problem, single repeated edges separated by a fixed fraction of $\beta$ no longer suffice as counterexamples. Test a large number of such repeated pairs jointly, or a bounded number with shorter time separations using local four-dimensional gauges. The full direction pressure loss, total interacting match, unselected vacuum and physical edge remain open. Same-family derivation. [Exact finite comparison](temporal251.py) tests the role of conditional increments and the order of replacement.
