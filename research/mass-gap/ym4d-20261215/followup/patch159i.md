# PG159i. A periodic gauge beyond the small total curvature regime

22 December 2026 UTC. OpenAI Codex. Working argument. Use [CT158i (2)](torus158i.md) on the ordinary periodic four-dimensional SU(2) Wilson law, with $N$ the maximum side, aspect at most $J^b$, $J=\log\beta$, $\lambda=\sqrt\beta$. Fix $0<d<1/12$ and $b>0$. Consider
$$
                \beta^{1/4-d/8}\le N\le\beta^{1/3-d} .                \tag{1}
$$
Write $P_0$ for a polynomial in $1+J$ with fixed powers which may increase from line to line. Put $U_0=\lambda\beta^{-d}$. Up to a set of Wilson probability $o(1)$ the links belong, after a choice of the 16 wrap signs, to the chart
$$
 U_i(x)=g_x e^{W_i(x)/\lambda}q_i g_{x+i}^{-1},\quad
 q_i=e^{a_i/n_i},\quad g_0=1,\quad W\in S,\quad |a_i|<\pi/2+1/10,
 \qquad
 X=\|W\|_4<U_0,\quad T=\lambda\|F(q)\|_2<U_0.                         \tag{2}
$$
Here $S$ is the ordinary co-closed mean-zero space, $F$ the two-path face difference. Each signed map is injective there with nonsingular derivative. The smaller images with $|a_i|\le1$ for all $i$ are mutually disjoint across signs. This is a probability estimate for coverage. No suppression relative to an arbitrary rare conditioning is asserted.

## 1. Probability on smaller patches

Let $r=\lfloor\beta^{1/4-d/4}\rfloor$. On every free box of side $O(r)$ needed below there is a gauge in which the fourth norm of the link logs is at most $J^3 r/\lambda$, except at probability smaller than any inverse power of $\beta$. We justify this uniformly at each placement.

Use the geometry of [CV159i](change159i.md) with patch side a sufficiently large fixed multiple of $r$, $\eta=d/4$. Write $M_*=K\ell$ for its comparison side. Even the shortest original side is much larger than $M_*$. For each axis choose the largest dyadic $l_i$ with $l_i\ell\le n_i/2$, hence $l_i\ell> n_i/4$. Put one marked event $E$ in the center of a cell and replicate by site reflections to the $l_i$ counts as in [RP159i §2](return159i.md). The same lower on the joint probability holds on this torus. Indeed around a vertex plane, use the transfer along its normal. For marks within $h$ steps on one side and their reflection the two slab kernels are adjoints. The unfilled arc has kernel $T_0^{n_i-2h}$ for the positive ordinary transfer $T_0$. The reflected pairing is a Gram form by splitting this last operator by its nonnegative square root and taking the trace. This also works for odd side. All marked supports are strictly inside their half and the spatial half weights at the endpoints are unchanged. Positivity of $T_0$ follows from the Gaussian feature expansion of [TM138](tails138.md) with gauge projection. Reflection Cauchy against one gives the doubling bound.

For the upper on the marked integral use the slab inequality of [TP158i §3](tile158i.md) in each direction with its own blank length. The result in log per site is at most the marked log on the $M_*$-cube times $\alpha=\prod_i(l_i\ell/n_i)$ plus $1-\alpha$ times the ordinary log there. If any direction is blank all marks disappear. For the denominator use [AX158i §4](extend158i.md). Taking the root of degree $\prod l_i$ gives
$$
               \Pr(E)\le e^{C J/(\alpha K^4)}
                  \tau(E^{(K)})^{1/K^4},                             \tag{3}
$$
with $\alpha>4^{-4}$ and the fully marked comparison cube of CV. By CV (1) we can therefore use its independent free probability to power $1/2$ plus an error smaller than any inverse power of $\beta$, with bounded prefactor.

Apply (3) to failure of the local gauge bound, a gauge-invariant event. One can equivalently use the minimum over vertex gauges of the fourth norm of geodesic distances from identity, continuous by compactness. In the free comparison, failure requires at least one of $O(r^4)$ standard-scale Gaussian link components to exceed $cJ^3$ in absolute value. Their variances are bounded by the infinite scalar Green diagonal. This proves the assertion simultaneously on any polynomial number of prescribed boxes by a union bound.

## 2. Gluing on a free lift

Lift periodically as in [BG158i §§3–4](gauge158i.md) to $0\le y_i\le4n_i$. Let $H=\lceil N/r\rceil$. Use a rectangular grid of centers, including the two ends of every interval, at pitches between $r$ and $2r$ by distributing remainders. Use patches of radius $4r$ in maximum norm clipped at the boundary, with the gauges $g_v$ of §1. All these project injectively at the stated sizes. Write $e=P_0 r/\lambda$. On overlapping patches of neighboring centers the transition $g_v^{-1}g_w$ has link differences with fourth norm $\le C J^3 r/\lambda$ by the edge equation. By the free-box oscillation estimate BG (2) its distance from a constant $h_{vw}$ is at most $e$ everywhere on the overlap. Use the inverse constant in reverse. The overlaps have bounded aspect. The four patches of any unit square of centers have a common point, so the ordered product of these constants differs from identity by at most $4e$.

By multiplying the frames on the right by constants, make the transition constants on the coordinate tree of the center grid identity. Every neighboring transition constant then lies within $C H^2 e$ of identity. Indeed close the edge along the two coordinate paths to the first center, interchange coordinate steps through at most $C H^2$ squares and use bi-invariance of the chord distance. For all centers participating at one point in the averaging below, the frames now differ there by at most $C H^2 e$. Connect the centers by a coordinate path of bounded length between them. Every intermediate patch contains the point.

Average the frames in quaternion coordinates with a partition of unity supported at distance at most $3r$ from the centers and first differences $O(1/r)$. For instance normalize products of fixed smooth bumps in displacement divided by $r$, one up to 2, zero from 3. Every participating frame exists at both ends of a link for large $r$. The average has norm at least $1/2$ since
$H^2 e\le P_0 N^2/(r\lambda)=o(1)$.
Normalize it to unit norm. On an edge, comparing the average at the initial vertex with the forward one multiplied on the left by the link, the terms with unchanged weights cost the local link chords. The differences of weights sum to zero and cost $O(H^2 e/r)$ pointwise. The radial projection is Lipschitz here and commutes with the transport. Taking fourth norms by bounded overlap gives a gauge on the full lift with
$$
          \|\log U^{\rm lift,gauge}\|_4
             \le C H(e+H^2e)
             \le P_0 N^3/(r^2\lambda)\le P_0\beta^{-5d/2}.           \tag{4}
$$
The first term counts $O(H^4)$ local fourth powers. The second uses the fourth root of the number of edges, $O(N)$. There is no assumption on the total curvature of the lift.

## 3. The periodic chart

Use BG §4 starting with (4) in place of its free-box estimate. More explicitly, writing $u$ for the right side of (4), the translated frame ratios over periods have fourth-norm gradients $\le 2u$ on the overlaps. Their oscillations cost $P_0u$ and commuting the two period translations bounds their constant commutators by $P_0u$. Choose wrap signs by the real parts, take the inverse logs and form the ordered powers $Q_a$ of BG. The single-step commutator and averaging over the lifts give a periodic gauge with $\|\log(U q^{-1})\|_4\le P_0u$. The contraction in BG §4 gives $W\in S$ and changes angles by $\le P_0u$, preserving $|a_i|<\pi/2+1/10$. Since the original angles have pairwise cross products $\le P_0u$ by the sine bound, so do the changed ones. Thus $\|F(q)\|_2\le P_0u$ directly from the constant commutators. Both cutoffs of (2) hold eventually.

For uniqueness BG §5 needs only the fourth norm and the constant commutator bound, both at most $P_0\beta^{-d}$ in unscaled units throughout (2). In particular its lift comparison, removal of the mean vertex rotation and axis-average sign test are unchanged. In that argument the fourth norm of the frame derivatives controls the log inverse, with no use of a small $\|dW\|_2/\lambda$. The normalized differential estimate of [CW158i §2](cubic158i.md) likewise uses only $P_0 X/\lambda=o(1)$. This gives the asserted nonsingularity. The upper chart integral bounds the full partition times $1-o(1)$ from above, and the disjoint smaller images bound the full partition from below. These comparisons suffice for an additive $o(1)$ error in its logarithm.
