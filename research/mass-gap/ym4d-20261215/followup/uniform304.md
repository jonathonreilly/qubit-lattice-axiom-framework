# UL304. Every raw square-integrable reading on sparse plaquettes

30 December 2026 UTC. Working extension of [WH304 (1)–(9)](wilson304.md) using the **full joint upper** of [PR176i (1)](perimeter176i.md), including uniformity in the number of disjoint thickened rectangles. Same-family reading of the tilted-moment and crossing steps. [Controls](uniform304.py). No independent verification.

## 1. A uniform late prediction estimate

Use exactly the stationary isotropic four-dimensional pure Wilson SU(2) transfer $P$ of WH304, probability Haar, cost $\beta(1-\operatorname{Tr} U_p/2)$ per positive face, time links integrated, spatial halves and actual Perron divisor. Let $\beta\to\infty$, $R=\lfloor\beta^{3/20}\rfloor$, $L=\lceil R^{4/3}\rceil$, $s\ge c_0 L$ on the periodic spatial cube with $c_0$ sufficiently large. Take integer $M$ growing faster than every fixed power of $\beta$. In particular take $\beta\asymp\log m$, $M/m\to A>0$ at inverse spacing $m$. On $K\le\beta^2$ spatial plaquettes with basepoints at mutual maximum-coordinate torus distances at least $12R$, take **any** real function $F$ of the $K$ traces with stationary mean zero and second norm one. Then
$$
 \boxed{\qquad \|P^M F\|_2^2\le C K\beta^{-6/5}.\qquad}              \tag{1}
$$
No higher moments, boundedness or minimum event probabilities enter. Thus for $K=o(\beta^{6/5})$ a centered raw unit in this entire space loses its projection on every fixed bounded physical energy range, by spectral calculus. This is simultaneous over the unit sphere and hence applies also to pairings with the most adverse normalized survivor after any wait.

## 2. Which local law survives a square tilt?

Tilt the full stationary path by $F_0^2$, with subscript denoting time. Let $S$ be the at most $4K$ row links in the reading. On their complement the tilted density relative to the original law is at most $\exp(C\beta K)$. Indeed, given all other links the conditional product-Haar density on $S$ has oscillation ratio at most this by bounded face incidence. Compare both conditional and marginal to Haar, increasing $C$ to cover both comparisons. Integrating $F_0^2$ gives the claim even for unbounded readings. The same comparison of the two densities gives the bound on the exterior under any prescribed values on $S$.

Choose $n\asymp M/L$ times $t_a$ in $[M,2M]$ spaced by $\lceil C_0 L\rceil$, with $C_0$ sufficiently large. Mix the tilted path laws translated to put each $t_a$ at zero with equal weights. In any one chart of WH304 centered at that observation time, every fixed moment estimate on a single rectangle used there holds under this **mixture** uniformly in the tilt.

Indeed for the same relative rectangle in each chart, with long side $\ell\le C L$, put
$$
 Y_a=(|1-U(\mathcal R_a)|/\sqrt{\ell/\beta})^q,\qquad
 0\le Y_a\le B_q=2^q\beta^{q/2}
$$
for any fixed $q\ge1$. The thickened rectangles in PR176i are disjoint by time spacing, embed at the indicated side and miss $S$. For any subset $I$ we have $E\prod_{a\in I}Y_a\le C_q^{|I|}$ under the **untilted** law. Apply first on a sufficiently long time circle then take the stationary limit at fixed parameters. Expand the product using $e^{y/B_q}\le1+(e-1)y/B_q$ on $[0,B_q]$. Thus
$$
 E\exp(\textstyle\sum_a Y_a/B_q)\le \exp((e-1)C_q n/B_q),
 \qquad
 n^{-1}E[F_0^2\textstyle\sum_a Y_a]\le (e-1)C_q+C\beta K B_q/n .
$$
The second estimate is Jensen after the exterior comparison. The last term vanishes for every fixed $q$. The same proof works with a fixed pin in place of the tilt. There is no pointwise-in-time assertion.

## 3. Use the distant square on the error

The mixture has the original conditional Gibbs kernel inside the entire enlarged chart since every shifted tilt is exterior to it. Hence WH304 (3) holds in expectation under the mixture. To check the interface, its rooted-link bounds follow from the preceding rectangle moments by the same deterministic path sorting. Its Hessian bounds, averaged path comparison (6) and coefficient derivative bounds (7) use Hölder and these moments on a single chart. Both integrations by parts for the outer and inner residuals have support in that chart and differentiate no tilt. The radial integrations use the original small-box conditional kernel, including for a prescribed exterior. Finally the negative trace branch costs $O(\beta^{-2})$ by the fourth chord moment. These are the only law inputs to that conditional Hellinger estimate. The proof uses the same path-averaging weights in each translated chart.

Write $\nu$ for the actual untilted joint trace marginal on the $K$ faces. Let $\mu_t$ be the conditional trace law given the exterior of the union of their radius-$4R$ interiors at time $t$ and $H_t=H(\mu_t,\nu)$ in WH304's convention. Each kernel depends only on the adjacent boundary links. Conditional independence holds inside the disjoint small interiors. No independence of the enlarged charts is needed. By adding squared marginal Hellinger costs to the common product reference as in WH304 §5, and comparing $\nu$ to the same reference by convexity of squared Hellinger, we obtain
$$
 n^{-1}\sum_a E[(1+F_0^2) H_{t_a}^2]\le C K R^{-8}.                \tag{2}
$$
The estimate with $0,t_a$ interchanged follows by stationarity and reflection, or by using negative times.

For each $t=t_a$, condition jointly on the exterior $\mathcal E$ of both sets of small interiors at $0,t$. The two trace laws remain $\mu_0,\mu_t$ and are conditionally independent. Since $\nu F=0$, $\nu F^2=1$, square-root Cauchy gives
$$
       |\mu_i F|\le H_i\sqrt{2(1+E[F_i^2\mid\mathcal E])}.
$$
Pair each error with the **opposite** squared norm when using Cauchy on the product. By exterior measurability,
$$
 0\le\langle F,P^t F\rangle
     \le 2\sqrt{E[H_0^2(1+F_t^2)]\,E[H_t^2(1+F_0^2)]}.
$$
Average, apply Cauchy again and use (2). The positive semidefinite transfer makes every left side at least $\langle F,P^{2M}F\rangle$. This proves (1).

**Decision.** This removes the moment restriction of WH304 for these sparse traces at long lags, at the price of the joint rectangle estimate. The same proof shows that a fixed pin on $O(K)$ source links cannot sustain an average discrepancy of the specified distant trace laws over these times. It does not allow choosing a new pin for each lag. An independent sign, gapped or collapsing, still survives outside this subspace. Next test joint orientations and densely adjacent faces, and the physical loss on the normalized residual after waiting. No full centered interval margin, interacting total match or unselected vacuum follows.

**Comparison.** [IR299 §2](interior299.md) pays a whole-row pin cost by dilution in the middle third. Here only the support of the squared signal is paid for and PR176i supplies products at the perimeter scale. [WH304 §5](wilson304.md) instead uses higher moments of the measured function under the untilted law. The change of law in (2) is essential for the raw second-norm statement.
