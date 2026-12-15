# How far apart can the cubic tests be?

Working argument, 15 December 2026. This extends [scrutiny.md](scrutiny.md) to two sampling rules. It also tests the finite-rank proof on one cube. The applicability of the tests to large Wilson cubes remains open.

I use the [cube argument, §§708–712](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/db64d2c37fa8eccea74689296f248f39bc76d985/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md#L39674-L39938), attributed there to OpenAI gpt-6.3-astra. A search for thermal torus, reflection positivity and finite-size criteria located [preprint 202611.1282](https://www.preprints.org/manuscript/202611.1282). No result from that preprint is needed. Assume the ordinary matched-limit inputs, ordered variation and conventions in scrutiny.md, including $A(s)=s\beta(s^3)=O(s^2)$ and $G(s)=\log F(s;s^3)$. All sizes are fixed physical lengths before refinement. Set $y_i(s)=sE_i(s^3)$.

## Two conditional tests

At each sample $s$ require an integer $r_s\ge1$ with
$$
 y_{r_s}(s)\le d,\qquad
 \sum_{i>r_s}\exp[-c_s y_i(s)]\le d. \tag{1}
$$
There is no upper bound on $r_s$. Either rule below implies the gap conclusion of scrutiny.md under the same construction assumptions.

1. **Fixed aspect.** Take any fixed $0<c<1$, arbitrarily close to one, and $c_s=c$. Sample at $s=s_0 2^{j/N}$ for all integers $j\ge0$, with $N$ sufficiently large depending on $c$. Require $d>0$ sufficiently small depending on $c,N$.
2. **Equal or slightly longer time.** Take any increasing unbounded sequence $s_j$ with $s_{j+1}/s_j-1=o(s_j^{-2})$, for instance $s_j=s_0 j^{1/3}$, $j\ge1$. Use $c_s=1+o(s^{-2})$, possibly identically one. Require a sufficiently small absolute $d>0$.

Both can use only the three sums in (2567) at times $c_s s,2c_s s,3c_s s$ with the same tuning. Indeed for $x_i=e^{-c_s y_i}$, $m_j=\sum x_i^j$, $a=m_2/m_3$, the defect is $(m_1/m_2)\sum x_i(1-a x_i)^2$. If it is $\le e$, then $1\le a\le1+\sqrt e$, the weight for $x_i\le 1/2$ is at most $16e$ for $e\le1/4$, and the other $y_i$ are $O(\sqrt e/c_s)$. Choose $e$ sufficiently small. These implications change the geometry of the required tests, without evaluating them on the actual trajectory.

## Fixed aspect

Write $h=(\log 2)/N$. Constants in this section may depend on $c$ but are uniform for small $h,d$. Fix a large sample $s$ and put $P(s)=\sup_{s/2\le v\le2s} A(v)$. For every sample $s\le w<2s$ and $w\le u\le we^h$, (2569) gives
$$
 |y_i(u)-y_i(w)|\le Ch\,[y_i(w)+P(s)]. \tag{2}
$$
Indeed change the spatial lengths one at a time in (1017), using earlier length $w/2$. The multiplicative factor is $1+O(h)$. The additive $k$ of (2556) satisfies $w k(w/2)\le CP(s)$ by density monotonicity. Its change on $[w,u]$ is at most $ChP(s)/w$ by decrease and convexity. The estimates hold for ordered finite entries, with missing positions unchanged.

For adjacent samples in the range, every position joining or leaving the band has $y_i\le C(d+hP(s))$ at the sample where it is outside. Apply (2) in either direction, absorbing $Ch$ for sufficiently small $h$. By (1) their **number** is at most $C d\exp(ChP(s))$. Sum over at most $N$ intervals before taking logs. Since each rank is at least one, $1+x\exp z\le(1+x)\exp z$ for $x,z\ge0$ gives
$$
 |\log r_w-\log r_s|\le C N d+C h P(s). \tag{3}
$$
The absolute tail bound in (1) is used here.

By (2) every leading $y_i(u)$ is at most $D=C(d+hP(s))$ and all other terms satisfy $y_i(u)\ge c y_i(w)-ChP(s)$. Thus
$$
 r_w e^{-D}\le M(u;u^3)\le r_w+d\exp(ChP(s)).
$$
For the Gibbs mean $\mu(u)$ of $y_i(u)$ choose $B=C_c(d+hP(s))$ so large that $y_i(u)>B$ implies $i>r_w$, $c y_i(w)\le(1-\xi)y_i(u)$ with $\xi=(1-c)/2$, and $\xi B/2\ge D$. This is possible by (2) for small enough $h$ depending on $c$. Above $B$, use $y e^{-y}\le C_\xi e^{-\xi B/2} e^{-(1-\xi)y}$. Dividing the resulting tail sum by $M(u;u^3)$ costs at most $e^D$, absorbed by that exponential. Therefore
$$
 |G(u)-\log r_s-A(u)|+\mu(u)
     \le C_c(Nd+hP(s)),\qquad s\le u\le2s. \tag{4}
$$

Symmetry and differentiation of the fixed-section heat trace give $d G/d\log u=4(A-\mu)$. Integrate the derivative of $(G(u)-\log r_s)/u^4$ between $s$ and $2s$. By (4),
$$
 A(s)\le A(2s)/16+C_c(Nd+hP(s)).
$$
For any sample $S$ take the supremum $D_S$ of $w_S(s) A(s)$ on the samples, with $w_S(s)=\min((s/S)^3,(S/s)^3)$. It is finite by the area bound on $A$. The first term times $w_S(s)$ costs at most $D_S/2$. For $s\ge2s_0$, $w_S(s)P(s)\le 8e^{4h}D_S$ by using the preceding sample and monotonicity of $A(v)/v^4$. Choose $N$ large so the combined coefficient is below $3/4$. The weighted initial interval vanishes as $S\to\infty$. Hence $\limsup A\le C_c Nd$ on the samples and between them. The bound on the number of rank changes is now less than one eventually, so the rank is fixed. Applying (2) and (1) again gives uniformly on the tail
$$
 y_r(u)\le C_c N d,\quad e^{-y_{r+1}(u)}\le 2d,\quad
 \sum_{i>r}e^{-y_i(u)}\le 2d.
$$
This meets (S) in scrutiny.md, with a smaller choice of $d$ if needed.

## Equal or slightly longer time

In (2) use instead $w=s_j$, $u\in[s_j,s_{j+1}]$, $h=\log(s_{j+1}/s_j)$. The area bound gives $hP(w)=o(1)$, independent of the ranks. The preceding rank-change argument at adjacent samples gives at most $d\exp(Cd+o(1))<1$ changes, hence a fixed rank on the tail. Then $y_r(u)\le C d+o(1)$, and
$$
 \sum_{i>r}e^{-y_i(u)}
 \le \exp(o(1))\sum_{i>r}e^{-(1-Ch)y_i(w)}.
$$
If $c_w\le1-Ch$ the last sum is at most $d$. Otherwise use Hölder at $c_w$ and $1/2$ with mixing coefficient $\lambda=(c_w-1+Ch)/(c_w-1/2)=o(w^{-2})$ on the second sum. The result is at most $d^{1-\lambda} M(w/2;w^3)^\lambda$. Theorem 795, (1692), gives $\log M(w/2;w^3)=O(w^2)$, so the last factor tends to one. Equivalently apply the cube area bound to the smallest side and then density monotonicity. Thus (S) follows again.

**Failed extension.** For a fixed $c>1$, (1) alone gives no first moment estimate at time $s$ on an isolated heat list. Take a ground state and $2^n$ equal states of dimensionless energy $n\log 2$. Their total heat weight at $c$ is $2^{-n(c-1)}$, while their Gibbs energy contribution at time one is $n\log 2/2$. Their weight at an earlier time can overwhelm an arbitrarily small late-time defect. This is a counterexample only to the one-list estimate. It has no claimed crossing or Wilson realization.

## A discarded approach using high power sums

In the proposed single-cube route the reading at $s/K$ with $K>1$ already implies the two tests of Theorem 479 if its tail is sufficiently small depending on rank and aspect. Indeed $M(s/K)\le r+\delta$ and the first omitted weight at $s$ is $\le\delta^K$. That theorem is a prior non-effective implication. A distinct task is to obtain a controlled iteration, threshold or rate.

I tested inversion of consecutive high power sums against collisions, normalization and late rank drops. For the map of $r$ roots to the $2r$ powers $k+1,\ldots,k+2r$, equality over $\mathbb C$ determines the multiset. Subtract the lists, group the at most $2r$ distinct nonzero values and use the first available consecutive powers to invert a Vandermonde system. Pad with zeros. The Jacobian of the first $r$ powers with respect to elementary symmetric coefficients is a nonzero constant times the product of the roots to power $k$, by canceling the two Vandermonde factors before specializing. Hence collisions of **nonzero** roots do not invalidate this derivative argument. A Hankel determinant derivative, in contrast, vanishes there.

A vanishing root makes the Jacobian singular for $k>0$. A lower cutoff on the last retained weight is essential to a uniform Lipschitz inverse by this method. The [ordered-energy argument](one-box.md) avoids the inversion step.

## Verification

Run `python3 tests/cube.py`. Exact rational tests cover the isolated-list failure, interpolation, rank multiplicities and the collision distinction. They do not verify the Yang–Mills hypotheses.
