# CT162i. Dense sums and exact integer counts under arbitrary distant Wilson pins

22 December 2026 UTC. OpenAI Codex. Working proof on [CA159i §3](curl159i.md) and [UP161i (1)](uniform161i.md). Keep their verification open. Use the infinite-volume reference Wilson law $P$ and changes $P'$ of [PF162i §1](parity162i.md). The fixed clearance there is $\lceil\beta^{1/3}\rceil+12$ in maximum distance. For a local record of fixed radius $b_0$ allow $2b_0+12$ in place of 12. The changed laws need the ordinary conditional fillings in these free regions. The changes may be singular on the remote boundary. No assumption on probabilities of remote events enters.

## 1. Arbitrary geometry

Fix $\epsilon>0$. At each coupling take $N\le\beta^{2/3-\epsilon}$ distinct elementary faces in **any** arrangement in the four-dimensional lattice. Partition them deterministically into a fixed number $k$ of groups of sizes $n_j\to\infty$. Use fixed $a>0$ and set
$$
       b_p=\mathbf1_{\{\sqrt\beta\,\theta_p<a\}},\qquad
       C_j=\sum_{p\in\text{group }j} b_p .
$$
Then for the **joint exact counts**,
$$
       \boxed{\displaystyle \sup_{P'}\|P'_C-P_C\|_{\rm TV}=o(1).}     \tag{1}
$$
In fact both laws are within $o(1)$ in total variation of the same Gaussian rounded to the integer lattice, with the mean and covariance of $C$ under $P$ before rounding. No positive lower bound on $n_j/N$ is needed. For bounded total size use [CL161i (1)](clusters161i.md) directly in place of a Gaussian.

Here is a separate real-valued conclusion. Take $N$ bounded real local marks $|f_i|\le1$ on records of radius $\le b_0$ about deterministic centers, at most a fixed number per site. The functions may change with the cutoff. For real coefficients with $\sum_i w_i^2\le1$ and $\max_i|w_i|\to0$ let
$$
              Y=\sum_i w_i(f_i-E_P f_i),\qquad v=E_P Y^2 .
$$
Then $v$ stays bounded and for every fixed positive integer $l$,
$$
                 E_{P'}Y^l=E[\mathcal N(0,v)^l]+o(1).                \tag{2}
$$
The variance can vanish. In particular a nondegenerate limiting linear statistic has the same Gaussian weak limit under all these changes. Total variation for arbitrary real marks would not follow. The count proof needs an extra independent source of unit steps.

In the geometry of [MA57](match57.md) at a growing last crossing the clearance from the opposite record is available by [LS160i §5](signal160i.md). As in PF §1, every event on the counts has conditional probability at most its unconditioned probability plus $o(1)$ under any observation of the opposite record and at every positive artificial lag. This excludes **all** rare decisions on these counts. In a free region in the middle of the two-ended [MA60 (3)](match60.md) law the same result holds with both ends tilted together. Unlike UP161i §6 the small records can be adjacent. The conclusion concerns their sums and counts, leaving general joint decisions open.

## 2. Centered predictions and simultaneous fillings

Choose $2<\alpha<4$ and $0<\gamma<1/12$ sufficiently close to their upper endpoints that $2\alpha\gamma>2/3-\epsilon$. Write $R=\lfloor\beta^\gamma\rfloor$. Let $f$ be any one fixed-radius mark with $|f|\le1$, $g=f-E_P f$, and let $g_r$ be its conditional mean given the tangential radius-$r$ surface under $P$. Use the continuous filling version in the pins, for $r>b_0+1$. For every fixed $q\ge2$ and $b_0+2\le r\le R$,
$$
                 \|g_r\|_{L^q(P')}\le C_{q,b_0} r^{-\alpha}.        \tag{3}
$$
First use only $P$. By CA (5) the centered conditional map from a radius-$j$ surface to the radius-$Dj$ surface has second norm $\le D^{-\alpha}$ for a sufficiently large **fixed** integer $D$ and all sufficiently large $j$ in this range. Indeed its norm is at most the square root of the squared likelihood excess by Cauchy, hence has upper limit $\le C^{1/2}D^{-4}$. Uniformity for $j\le R$ follows by taking a violating sequence $j\to\infty$, which lies strictly in the CA window. Start at a sufficiently large fixed integer $j_0$ and multiply by $D$ until the last power that fits. The remaining contraction has norm at most one. Nested conditional separation identifies these products with the desired conditional prediction. This gives the second norm bound on $P$, enlarging the constant for the bounded initial range.

Reserve a last fixed ratio $D_{2q}$ as in CA (4). In detail use the second norm estimate through $\lfloor r/D_{2q}\rfloor$ and then condition on the radius-$r$ surface. At fixed outer surface, Cauchy costs the second norm in the inner variable of the likelihood against the product marginals. Its $L^{2q}$ norm in the outer variable is bounded by CA (4) and Jensen. Thus $\|g_r\|_{L^{2q}(P)}\le C_{q,b_0} r^{-\alpha}$. The density on this last observed surface under $P'$ has bounded second norm against $P$ by UP (1), by first restricting to the whole radius-$R$ cube. Hölder gives (3). Fixed larger supports below can use the same argument for all sufficiently large $\beta$ because their centers are original centers and the growing inner radii are much smaller than the clearance.

For any ordered tuple of $l\ge2$ indices, including repeats, let $d_i$ in that tuple denote the distance to the nearest **other occurrence**. With $g_i=f_i-E_P f_i$,
$$
        |E_{P'}\prod_{i\ {\rm in\ tuple}}g_i|
              \le C_l\prod_{i\ {\rm in\ tuple}}
                           (1+\min(d_i,R))^{-\alpha}.               \tag{4}
$$
Use disjoint cubes of radii $\min(R,\lfloor d_i/4\rfloor)$ at the occurrences for which $d_i>8(b_0+2)$. Their interiors miss all other local marks. Given their exterior the fillings are independent and ordinary, so replace each such mark by its surface prediction. Use Hölder with (3) and bound the remaining factors by two. This proof does not take a joint density against the product of a growing number of marginals. For singletons unaccompanied by another tuple member, (3) at $R$ gives $|E_{P'}g_i|\le C R^{-\alpha}$.

## 3. Which tuples contribute

Write $a_i=|w_i|$, $d(i,j)$ for center distance and $K_{ij}=(1+\min(d(i,j),R))^{-\alpha}$, including $K_{ii}=1$. Uniformly,
$$
 \sup_i\sum_j K_{ij}^2\le C,\quad
 \lim_{T\to\infty}\limsup_{\beta\to\infty}\sup_i
              \sum_{d(i,j)>T}K_{ij}^2=0,\quad
                 \sigma:=\sup_i\sum_j K_{ij}a_j=o(1).              \tag{5}
$$
Indeed a shell of radius $d$ has $O((1+d)^3)$ sites and $N R^{-2\alpha}=o(1)$. Split the last sum at fixed $T$, using the maximum weight nearby and Cauchy on the tail. The first moment in (2) is $O(\sqrt N R^{-\alpha})=o(1)$. The pair bound (4) and $2a_i a_j\le a_i^2+a_j^2$ give $v\le C$.

For the higher moments assign each tuple occurrence an outgoing edge to a nearest other occurrence, breaking ties by order. There are only finitely many such graphs at each fixed order. For any graph, bound the sum of absolute weighted terms by (4) and then drop the nearest-neighbor restrictions. Each directed component consists of a cycle of length at least two and trees entering the cycle. Summing a tree leaf first costs $\le\sigma$ including its weight, so delete all trees. The cycle sum for length $h$ is $\operatorname{Tr} M^h$, $M_{ij}=\sqrt{a_i} K_{ij}\sqrt{a_j}$. On the support of the weights $\|M\|\le\sigma$ by the Schur bound with vector $(\sqrt{a_i})$, and $\|M\|_2^2=\sum_{ij} a_i a_j K_{ij}^2\le C$ by (5), with second norm Hilbert–Schmidt. Thus only disjoint two-cycles can contribute in the limit. Two-cycles longer in distance than $T$ have vanishing total in the iterated limit by the tail in (5).

For fixed $T$ consider pairs of diameter at most $T$. Contributions where two distinct pairs are within any fixed distance $S>2T$ of each other vanish. Four such indices lie in a bounded neighborhood, so their absolute weight sum is $O_{S,T}((\max_i a_i)^2\sum_i a_i^2)$ by bounding two weights by the maximum and summing the other two by the arithmetic mean of squares. Each other pair costs $O_T(1)$. On the separated tuples, replace each pair product by its **ordinary** expectation. Indeed telescope over pairs, treating the centered difference as a bounded mark of radius $T+b_0$. Condition on its exterior at radius $\lfloor S/3\rfloor$, taking $S$ sufficiently large compared with $T+b_0$. The other factors are exterior. Equation (3) bounds the error by $C_{l,T}S^{-\alpha}$ per tuple and the sum of the weights of these tuples is $O_{l,T}(1)$. Take $\beta\to\infty$, then $S\to\infty$ at fixed $T$. Finally take $T\to\infty$.

The same omissions in the sum over all Gaussian pairings have the same bounds by (4) for pairs on $P$. On separated pairs there is only one short pairing and it is exactly the nearest-neighbor assignment. Thus the surviving sum is the Gaussian moment with variance $v$ up to $o(1)$, proving (2). Along each sequence with converging variance this also gives weak convergence by moment determinacy of the Gaussian, including variance zero.

## 4. An independent unit step with every other bit frozen

A strengthened version of [PF §2](parity162i.md) is needed. Use its conflict graph, local data and goodness test with fixed $K$ large enough that the fraction of bad data in any growing deterministic list tends to be below $1/4$ with probability tending to one. This follows from PF §§3–4, or (3)–(5) on the centered local failures in the present size range. For one good selected pair, in the coordinates $x,y$ with target angle $\operatorname{dist}(x,y)$, there is a mixture component of fixed mass $\tau(a,K)>0$ in the conditional law of the touched bits where **only the target bit** varies and it is fair.

Here are details to exclude accidental changes on neighboring faces. The at most five other tests involving $x$ alone are balls of radius $a/\lambda$ with fixed centers on the sphere, as are the at most five for $y$, with $\lambda=\sqrt\beta$. Start $y$ uniform on a ball of radius $1/\lambda$ at the good witness $x_*$. Take $x$ at distance $a/\lambda$ from $y$ in a uniform direction. Both marginals have density at most $C\lambda^3$ against Haar, for the latter by invariance of Haar under the spherical averaging kernel. For $0<\delta<a/4$ a strip of width $\delta/\lambda$ on either side of any one threshold has volume at most $C_a\delta\lambda^{-3}$ by the radial area element. Choose $\delta$ sufficiently small so some pair avoids all these strips. With $y$ fixed, move $x$ along the same geodesic to distances $(a\pm\delta/2)/\lambda$. Use caps of radius $\delta/(10\lambda)$ at these two points and at $y$. The neighboring bits are constant across both products, and the target changes. All eleven touched angles stay $O_{a,K}(1/\lambda)$, so both products have conditional probability bounded below by the normalizer and volume argument of PF. This proves the assertion. To obtain a measurable mixture, among the finitely many neighboring bit patterns take the first with the common lower bound for the two target values, then subtract equal masses at those two outcomes.

Select an independent set in the conflict graph containing at least $c n_j$ targets in each group, for some absolute $c>0$. The random marks argument of PF §4 works by a union bound on the fixed number of groups, each growing. With probability $1-o(1)$ over the remaining links at least half of each group's selected data are good by the bad-fraction estimate applied to the selected lists. Given those remaining links use independent mixture choices on all good pairs. No measured face meets two selected pairs. With probability $1-o(1)$ at least $c' n_j$ independent fair steps survive per group by the elementary binomial variance estimate. Thus under either law, up to an exceptional mixture of mass $o(1)$, the count distribution is a mixture of translates of products of independent $\operatorname{Bin}(l_j,1/2)$ with $l_j\ge c'n_j$. All the other changes to neighboring bits have already been included in the translates.

## 5. From weak limits to arbitrary integer decisions

Let $D=\operatorname{diag}(\sqrt{n_j})$. The covariance of $D^{-1}C$ under $P$ is bounded above by (2)–(5), testing linear combinations with unit coefficient vector. It is bounded below by a fixed positive multiple of the identity by the conditional binomial variances in §4. Along any subsequence extract one with a limiting covariance. Equation (2) and the linear combination criterion give the same continuous nondegenerate Gaussian limit for $D^{-1}(C-E_P C)$ under both laws.

For an integer vector $v$, the total variation cost of shifting the count law by $v$ is at most
$$
                         o(1)+C\sum_j |v_j|/\sqrt{n_j}.              \tag{6}
$$
On each good mixture component use telescoping and unimodality of a binomial, whose unit-shift cost equals its largest mass $O(1/\sqrt{l_j})$. Charge the exceptional mass only once. The rounded Gaussian of §1 satisfies the same bound by translation before rounding and its covariance lower bound.

For clarity, add independent uniform jitter in the unit cell centered on each lattice point and then center and scale by $D^{-1}$. This preserves total variation between two count laws and preserves their weak limits. At fixed small real shift $y$ the new total variation cost is at most $o(1)+C\sum_j(|y_j|+1/\sqrt{n_j})$ by (6). Indeed the translated piecewise constant density integrates the absolute discrepancy on the common refinement of the two grids, a convex combination of the neighboring integer-shift discrepancies. Convolve each rescaled law with a continuous probability density supported in a ball of radius $t>0$. The cost is at most $O(t)+o(1)$. For fixed $t$ the resulting densities converge pointwise to the same convolved Gaussian density by weak convergence, hence in first norm by equal masses and integration of the pointwise minimum. Send $t$ down to zero. This proves the rounded comparison and (1) by subsequence contradiction, uniformly in the admissible changes of law.

**Limit.** At logarithmic running the permitted number of faces is still a power of the logarithm of the inverse mesh. A general decision on their full joint record, an extensive uncompressed count at physical side, and a lower for MA60 (5a) are all outside these results. See [the handoff](sources162i.md).
