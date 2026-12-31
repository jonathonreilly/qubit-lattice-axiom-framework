# IC310. A common integer tensor at physical time, and a test that its integral class fails

31 December 2026 UTC. Working argument on [PC310 §§3–5](count310.md). [Exact controls](integer310.py). Same-family work. No empirical premise, independent verification or formal replay.

## 1. Cost of representing all entries at once

Use the ordinary four-dimensional isotropic Wilson SU(2) torus of PC310, probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$, $N=3s^3$, $s\ge4$, $\beta\ge2$. Use the normalized transfer with both spatial half weights, integrated time links and its actual top. Take an even period $t\ge4$. We keep $\beta$ real on the matching path. To form a certificate choose any rational $b=u/v\ge2$, $u,v$ positive integers. Use PC310 (5) at $b$ with degree cap $B=\lceil40bN\rceil$, matrix $F$ and dimension $d=\binom{B+4N}{4N}$. Then
$$
 \begin{split}
 C&=(2v)^{3B}(B!)^3\,2^{10B}(20B)!,\qquad A=C F,\\
 A_{ij}&\in\mathbb Z,\qquad 1\le A_{ij}\le C\,e^{12bN}(4b)^B=:H.          \tag{1}
 \end{split}
$$
This is a single scalar for the entire positive array. In the notation of PC310 the two polynomial factors $b_n$ have coefficient denominators dividing $(2v)^B B!$ each, since $2vz$ is integral in the quaternion coordinates. The weight has denominator dividing $v^B B!$ by the multinomial formula. Before the gauge substitution each polynomial has total degree at most $5B$, after the substitution in one factor the product has degree at most $5B+15B$. For nonzero sphere moments let $a_s$ be half the degree at sphere $s$. The denominator divides $2^{\sum_s a_s}\prod_{a_s>0}(a_s+1)!$, which divides $2^{10B}(20B)!$ by $\sum_s a_s\le10B$. The upper follows from $z\le6bN$, $|1+x_i|\le2$ and $w_n\le b^B$. Thus $\log H=O(B\log(2Bv))$. The entries of $A^t$ are bounded by $d^{t-1}H^t$. In $k$ independent tensor copies both the denominator charge $\log C$ and the bound $\log H$ multiply by $k$. Larger powers or more copies have no free normalization.

## 2. Compare the actual coupling, with no change of matching

Define the dimensionless purity $p_t(\beta)=Z_{2t}(\beta)/Z_t(\beta)^2$ and use $p_A=\operatorname{Tr}(A^{2t})/(\operatorname{Tr}(A^t))^2$. Then
$$
 \boxed{\quad |\log p_t(\beta)-\log p_A|
 \le 8Nt|\beta-b|-12t\log(1-e^{-22bN}).\quad}                       \tag{2}
$$
Indeed the raw torus of period $t$ has $2Nt$ positive faces, each with cost before multiplication by $\beta$ in $[0,2]$. The derivative of its log partition is in $[-4Nt,0]$. Twice this derivative and the derivative at period $2t$ both lie in $[-8Nt,0]$. Their difference controls the true log purity, as the two Perron powers cancel. Apply PC310 (6) at $b$ to the two traces. The top of $A$ and all common factors in (1) cancel as well.

At $s=2t$, $t/m\to A_0>0$ and $\beta=O(\log m)$ take $v=\lceil Nt^2\rceil$, $u=\lceil v\beta\rceil$. The total log error tends to zero. Thus a uniform integer inequality
$$
       q\,\operatorname{Tr}(A^{2t})\ \ge\ p\,(\operatorname{Tr}A^t)^2,
             \qquad p/q>41/50                                      \tag{3}
$$
for one fixed rational margin would suffice by [OR263 (1)](orbit263.md) on this same tuning. A fixed strict true purity margin would also give (3) for some such rational. This precision is for log heat. It does not guarantee relative accuracy of every tiny spectral loss after changing the coupling. PC310 (6) itself compares those losses **at a common coupling**.

## 3. What integral equivalence misses

For integers $m\ge2$ take the two positive definite symmetric integral matrices
$$
 A_m=\begin{pmatrix}m^2+1&1\\1&m^2+1\end{pmatrix},\quad
 U=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
 B_m=U^t A_m U
$$
where the superscript on $U$ denotes transpose. They have identical determinantal ideals at every prime and admit constant integral maps in either direction, with zero high and low entry errors in the blocked comparison below. For each prescribed bounded seed partition just apply the tensor products of the one-copy maps inside each seed, with a finite list at fixed seed bound. This remains true under arbitrary tensor powers. Yet the nontrivial ratio in $A_m$ is $m^2/(m^2+2)$, giving physical energy $m\log(1+2/m^2)\to0$. For $B_m$ the lower right entry is $2m^2+4$, so the largest eigenvalue is at least this large and the smaller one is at most $m^2+1$ by the diagonal trial. Its ratio is below $1/2$. At $t/m\to A_0>0$ the purities tend to $1/2$ and $1$, respectively. The powers are taken after the actual top division in each experiment.

The missing information is the **metric used to contract a repeated leg**. A basis change at a shared state must transport its pairing as well. With the old contraction a congruence changes the transfer. The Euclidean operator norms of $U$ and its inverse are both $(1+\sqrt5)/2$ by the two singular values, so tensoring the changes $k$ times raises that norm to the $k$th power. This example defeats an inference from integral equivalence or cut ranks alone. It makes no assertion of Wilson realizability. For a control with infinitely many soft modes, the nonzero massless Bose grid in [GA30](activation30.md#limits-and-discrimination) has $\log Z_t\gtrsim(L/\log L)^3$ at the early period, and does not pass a sublinear log cost. A single collapsing sign can pass that early test.

## 4. Two distinct source comparisons

Continue the [OpenAI record](reading-openai.md) and [separate Alpöge record](reading-alpoge.md). These are targeted primary readings. No arithmetic theorem on zeros is used.

* OpenAI's [Euclidean introduction 65–130](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L65-L130) separates a common triangle index from three independent ones and tests the direct sum of two wires. [Arithmetic 2083–2165](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2083-L2165) repeats binary probes, includes the probe charges in the enlarged boundary flux and orders the modular recovery by direction. In FB310 the same observed label is used twice before switching the two copies. Giving each connector a separately optimized label would invalidate that switch. Here the multi-index cutoff, scale and coefficient bound are common to both periods.
* [Adelic 540–620](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L540-L620) prescribes seeds, bounded coarsenings, integral maps and two entry errors. The example in §3 passes those map tests exactly. [Simultaneous 933–1001](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L933-L1001) groups moving legs and reduces the off-diagonal weights using two bounds on the same normalized entries. [Dedekind 6069–6144](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6069-L6144) tracks the active clause after lowering, the earlier maximizing facet and the same characteristic-zero sector at all places. In (2) use a single matrix and cancel the common scale before estimating. Choosing separate bases with unrelated metrics at the two periods is refuted by §3. No bound on the signed difference in (3) follows from the integral heights.
* Levent Alpöge's [original outline p. 4, items 8–10, 12 and 14–16](https://alpo.ge/remark.pdf#page=4) proposes multiplicity from iterated definite unitary theta lifts, paying for norms and level, a common Bessel period by seesaw and additional averaging over characters. In (3) the common period is fixed before tensor replication. Independent copies give $p_A^k$, while duplicating one observation keeps its original law. The former costs $k$ times (2) in log and the latter gives no new trial. There is no verified Wilson divisibility gain or corresponding automorphic lift.
* Separately consulted the December Alpöge–Anonymous–Claude [distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [verification report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). Read code through the unofficial Deicyde mirror at e4d4ff2f, without archive comparison or Lean replay. [M29208, from line 50](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M29208.lean#L50) defines the excluded-prime convention and Frobenius share. [M56340, 140–219](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M56340.lean#L140-L219) cuts depths on a common prime window and keeps both pointwise upper estimates. [M62381, from 130](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L130) absorbs the log power against a strict positive exponent at square-root scale. The number-field and prime hypotheses have no role here. The Wilson cutoff in PC310 is justified instead by a pointwise count tail and the deliberately crude minimum one-step loss. No typical-count assumption is made.

Main and open PR searches for Wilson crossing Poisson nonnegative counts and Wilson kernel random features completely positive factorization returned no matching results. The discrete-feature source and Wilson calculation are in PC310 §2. No priority is claimed.

**Decision.** Retire the inference from bounded integral comparison maps without the contraction metric. Continue (3) only with actual weighted powers. Seek a common positive rank-one comparison after a fixed physical time on the finite matrix, including sets whose Perron mass tends to zero. Keep the subextensive alternative of [UC310 §7](short310.md) and [TC310](twocut310.md) on the unselected law. The sign of the required margin, nontrivial total interacting match, unique vacuum and physical lower edge remain open.
