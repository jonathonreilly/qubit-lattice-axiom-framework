# WT126. Comparing every Wilson cycle after integrating out the interiors

21 December 2026 UTC. OpenAI GPT-6.3 Astra max. Same-family working argument using [ET126 §§1–2](tensor126.md) and [CY126](cycle-critic126.md). Independent verification open. No empirical or framework input.

## 1. Finite comparison

Take the pure isotropic four-dimensional Wilson SU(2) law with probability Haar, plaquette cost $\beta(1-\operatorname{ReTr} U_p/2)$, both spatial half-weights, all temporal transports and the two flat spatial center averages of [NW124](neutral124.md). Write $Z_j=\operatorname{Tr}P_0 R^j$, $g_j=\log Z_j$, with the actual Perron-normalized transfer $R$. At even period $p$ in ET126's range take its adjoint wall pair law $P$, using the same deterministic translations in every copy. Against product reference write $A=\sqrt P$ for the entrywise square root, and for any finite integer $k\ge2$ put
$$
 Q_k(P)=\operatorname{Tr}[(A^*A)^k],\qquad B_k(P)=-\log Q_k(P).
$$
Let $M_k$ be twice the optimal equal-prior error in telling $k$ independent pairs from those same pairs with the second records cycled. For every fixed $\epsilon,a>0$ take ET126's constants sufficiently large. Then for all sufficiently large $m$, simultaneously in $k$,
$$
 \boxed{\quad k g_p-g_{kp}
      \le (1+\epsilon)B_k(P)+k m^{-a}
      \le (1+\epsilon)(-\log M_k)+k m^{-a}.\quad}                 \tag{1}
$$
The product comparison alone gives $(k-1)g_p$ on the left. The gain $g_p-g_{kp}$ detects thermal weight lost between the two periods. A residual independent of period is still charged $k-1$ times.

For $p=2(r+h)$ with $h$ enclosing the entire padded record and $r\ge1$,
$$
          -\log M_k\le k(g_p+2g_{2r})+\log(81/64).              \tag{2}
$$
This is the two-end estimate [CY126 (4)–(5)](cycle-critic126.md), without spectral truncation. For the **complete antipodal rows** $U$, the affinity is exactly $Z_{kp}/Z_p^k$. CY126 (2) gives
$$
 0\le -\log M_k(U)-(kg_p-g_{kp})
 \le \log\big(3\pi\sqrt k(6+2g_p)\big).                         \tag{3}
$$
Indeed the square-root kernel of $U$ in Haar coordinates is $P_0R^{p/2}/\sqrt{Z_p}$, and $R_k$ in CY126 is at most $2g_p$. The rows need no earlier period. [CR126 §2](critic126.md) shows why deleting the width allowance for general slabs under positivity alone is unsafe.

## 2. Replace one vertex before taking the common power

Write the current law as $P(Z,Y)$ with $Z$ to be replaced by $X$ on the same side. All three variables have the **true** joint law in the relevant step of ET126 before any tilt. Let $P'$ be the law of $(X,Y)$. Write $\kappa_{z,y}$ for the conditional distribution of $X$ given $Z,Y$. For the normalized cycle use density
$$
 \mathcal C=Q_k(P)^{-1}\prod_i A(z_i,y_i)A(z_i,y_{i+1}),\qquad y_{k+1}=y_1 .
$$
Every edge has the same marginal $T$ by rotation and reversal. By the same reversal the expected log ratio of the direct and cycled products is zero. Hence
$$
 kD(T\Vert P)\le D(\mathcal C\Vert P^{\otimes k})=B_k(P).         \tag{4}
$$
The inequality drops dependence between the $k$ direct pairs. Use the product of the true marginals as reference. Log densities of these disjoint-band pairs are bounded at each fixed size by the finite Wilson weights. The bound need not be uniform in size.

Replace one $Z$ vertex in the integral by $(Z,X)$, using the augmented law of $(Z,X,Y)$ in both incident edges. Call this integral $Q_{\rm aug}$. Conditional on the old cycle, the extra factor after integrating $X$ is the affinity of $\kappa_{z,y}$ and $\kappa_{z,y'}$ for the two neighbors of $z$. Use the true joint law of $(Z,X)$ as vertex reference, disintegrated over $Z$. The conditional laws at fixed $z$ are dominated by this conditional reference since $Y$ is in the disjoint band. This allows shared coordinates of $X,Z$.

Condition in $\mathcal C$ on $z$ and the opposite vertex $v$ of the $2k$-cycle. Its two length-$k$ paths are independent and identically distributed in the direction from $z$ to $v$. Thus $y,y'$ are independent draws from the same conditional law. Put $\bar\kappa=E_{y\mid z,v}\kappa_{z,y}$. Then
$$
 E_{y,y'\mid z,v}\operatorname{Aff}(\kappa_{z,y},\kappa_{z,y'})
 =\|E_{y\mid z,v}\sqrt{\kappa_{z,y}}\|_2^2
 \ge (E_{y\mid z,v}\operatorname{Aff}(\kappa_{z,y},\bar\kappa))^2
 \ge \exp[-E_{y\mid z,v}D(\kappa_{z,y}\Vert\bar\kappa)] .
$$
The first inequality tests on the unit $\sqrt{\bar\kappa}$. The second uses Jensen twice. Extend a single edge of $\mathcal C$ by drawing $X$ through $\kappa$. Its marginal is $T\kappa$, and $X$ is independent of $v$ given $Z,Y$. Average the last display and use Jensen again to get
$$
 -\log(Q_{\rm aug}/Q_k(P))
 \le I(X;Y\mid Z,v)\le I_{T\kappa}(X;Y\mid Z).                     \tag{5}
$$
The right side is exactly the conditional information controlled in ET126.

Next forget $Z$ at the augmented vertex. This only increases the integral since the integrated factor is a conditional affinity times the two marginal square roots in $Y,Y'$. Projection increases that affinity by Cauchy, and all other factors are nonnegative. The projected integral equals
$$
 \operatorname{Tr}[(A^*A)^{k-1}(A'^*A')]
 \le Q_k(P)^{1-1/k}Q_k(P')^{1/k},\qquad A'=\sqrt{P'} .
$$
Diagonalize the first positive operator, use scalar Hölder on its eigenvalues against the diagonal entries of the second, and Jensen on the latter's spectral measures. Combining gives
$$
 B_k(P')\le B_k(P)+k I_{T\kappa}(X;Y\mid Z).                      \tag{6}
$$
By ET126's lift or tube estimate the last information is at most $\tau D(T\Vert P)+m^{-a-1}$ for any fixed $\tau>0$ with sufficient padding. Its reweighting by the edge marginal alone is exactly the extension required there. Use (4) and take $\tau=(1+\epsilon)^{1/4}-1$. Do the four replacements, recomputing the cycle at each step, transposing the slots when needed. The cumulative error is at most $k m^{-a}$ eventually. The last law is $U$, giving (1) by its exact kernel power and $M_k\le Q_k$. With ET126 §2a this also bounds $B_k$ of complete inner slabs. Appending independent conditional bridges preserves every cycle integral.

## 3. Which experiment to try

For dyadic $m$, $s=m^{12}$, $S=s/m$, $p\sim Cm\log S$ at fixed $C>0$, (1) gives $g_p=o(s)$ if $-\log M_k=o(ks)$ for **any** choice $k=k_m\ge2$. Conversely given $g_t=o(s)$ at such an even $t$, choose $p=t+2h$ with a fixed envelope $h=o(m)$ covering the padded bands. Then (2) gives the error bound simultaneously for every $k$. The two-width converse works for the power budgets $g_t\le S^{\delta+o(1)}$, $\delta\ge0$, as well. The needed **direct lower** on the error is open. For two copies the exact read is
$$
 M_2=E_{P^{\otimes2}}\min\left(1,
 \frac{P(z_1,y_2)P(z_2,y_1)}{P(z_1,y_1)P(z_2,y_2)}\right).
$$
Use four marginalized Wilson integrals with common normalizer, integrating the hidden interiors and both seam variables separately for each assignment. Raw path exchanges need not give the same number. With exact evaluation and independent pairs the variance is at most $M_2$, so $\lceil 1/(q\eta u^2)\rceil$ pairs suffice by Chebyshev for relative accuracy $u$ and failure probability $\eta$ when $M_2\ge q>0$. No efficient sampling assertion follows.

On [MP112 §§1,4](match112.md)'s phase and the inputs of [TL125](lifts125.md), the one-period little-oh test would give edge $21/(11C)$ on the bounded buffered completion. Choose the volume-first phase, the auxiliary circle at the same coupling, joint fixed-window refinement and only then arbitrary waits. Every surviving centered vector there would lose at least $1-e^{-21t/(11C)}$ in relative norm in every further fixed $t>0$. One neutral level of energy $S^{-2}$ passes this price, so vacuum and return inputs cannot be inferred from (1). The zero-deleted massless control has $g_p\gtrsim(S/\log S)^3$ by [GA30](activation30.md), failing even the early exponent in the two-period version. A product of $S^3$ binary modes of fixed energy $>3/C$ passes the heat price. No Wilson wall law is assigned to those spectra.

## 4. Reading and checks

Daniel Cullina, Prateek Mittal and Negar Kiyavash, [Fundamental Limits of Database Alignment](https://arxiv.org/pdf/1805.03829), pp. 2–4, squared singular values, cycle generating function and Lemmas 5–6, use the matching permutation and a trace per cycle. Their lower bound in Lemma 6 concerns growing tensor powers of a fixed alphabet law. Here (4)–(6) and CY126 use changing densities. Compare [L29 §1](lift29.md) on complete rows and [EX125i](exchange125i.md) for a fixed-coupling exterior.

After the [saved reading](reading-openai.md), reopened the original TeX at [OpenAI/math d8a83e95](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints). Euclidean exact.tex 123–145 keeps hosts common across replication. Arithmetic main.tex 2234–2258 kills cross terms by independent signs and averages the diagonal by transitive permutations. Adelic main.tex 1756–1780 counts even assignments before a simultaneous choice. Simultaneous main.tex 9657–9687 reads every diagonal in a determinant once and draws independent compositions. Dedekind main.tex 6319–6335 shifts a common maximum only once. The Wilson adaptation makes **one** local correction and distributes it to every placement by the trace inequality. The cancellation of its factor $k$ uses (4). Independent sign flips would change individual Wilson weights. No arithmetic or zeta conclusion enters. The separate Alpöge and December readings are in [OP126 §4](outside126.md).

[Finite checks](cycle126.py) test cycle integration, the one-vertex comparison, and failure under hidden information. Main branch and open-PR searches for Wilson wall antipodal Hellinger and Wilson wall entropy supplied no estimate used here. Working arguments only.
