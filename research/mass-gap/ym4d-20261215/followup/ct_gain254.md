# CT254b. A common Wilson law through the conditional curvature scale

28 December 2026 UTC. Same Wilson SU(2) law, inputs, units, stationary limit, logarithmic running, cylinder and notation as [CT254](ct254.md). Use also [DS254](critic254.md) and [ST227 (2)](tilt227.md) with the marked-transfer argument of [AC245](aggregate245.md). No empirical input.

## 1. Bound

For $L\to\infty$, $L\le c_0\beta^{1/8}$ with a sufficiently small fixed $c_0>0$, $1\le r\le L/100$, $1\le T\le\beta^2$, the **same construction** as in CT254 gives
$$
 D(\sigma\Vert\mu_f)
 \le C_a\left\{\frac{(T+r)r^3}{L^4}
               +\frac{(T+L)L^7}{\beta}\right\}.                     \tag{1}
$$
Take the tilt a bounded multiple of $L$ steps before the outer cylinder, with the other limits and the joint version as in CT254. In particular for $L\le\beta^{1/12}$ the second term is absorbed by the first for **every** $T,r$, since $(T+L)/(T+r)\le L$. At $L=\lfloor c_0\beta^{1/8}\rfloor$ the connected cube of side $\lfloor L/100\rfloor$ costs $O_a(1+T/L)$. For fixed $r$ and $T\asymp\beta$, use $L=\lfloor\beta^{1/11}\rfloor$ to obtain $O_a(T\beta^{-4/11})$.

## 2. The exceptional links and the mean at every depth

As in CT254 let $n=(T+r)r^3$, $N=(T+L)L^3$, $\epsilon=\beta^{-1/2}$. Write $H=L(\log(2L))^{5/4}$. DS254 (1) gives fourth norms $O_a(H)$ for scaled chords, hence for coordinates, including the boundary edges of our bounded-run tree. For **both spatial endpoints strictly spatially interior** the ordered strips and time ribbons of CT254 §2 have $O(L)$ faces, even at a cap. On these edges the fourth norm is $O_a(L)$ directly by the triangle inequality. Only $O(N/L)$ exceptional edges remain. In particular
$$
              \sum_e E(|z_e|^4+|u_e|^4)\le C_a NL^4,                 \tag{2}
$$
since $H^4/L=O(L^4)$. The same holds for the shifted and rotated coordinates in CT254, as the only copied entries $b_t$ are spatially interior.

The chart radius can still be taken as $M=C L^2\sqrt{\log\beta}$ as before. When $L\ge\log\beta$ use instead $M=C L^2$ by §4 below. The enlarged chart is small since $M/\sqrt\beta=o(1)$. For the $O(n)$ affected faces of CT254 (3) the small-box mean of DS254 (2) costs $C_a L^{-4}$ in averaged square. The change of frame costs $O_a(H^2/\beta)$ by Hölder with the face fourth moment. Indeed the difference of the two paths from a common boundary vertex uses only boundedly many runs, so DS254 (1) applies. Restricting to the enlarged chart costs $O_a(\beta^{-20})$ and linearizing the face costs $O_a(L^4/\beta)$ in averaged square by the interior fourth norm. Hence CT254 (3) holds with the same right side and local fourth norms $O_a(L)$.

For the whole cylinder we will use
$$
                      \sum_p E|(du)_p|^2\le C_a N/L .                \tag{3}
$$
At distance $j$ from the boundary use a local four-box of side comparable to $j$ at each face and apply DS254 (2), giving $C_a(1+j)^{-4}$ in averaged square for the framed conditional mean. Use just the cell moment at bounded $j$. To compare with the long tree, take the same time slice as the base. From the long root at $x=0$ follow that outer face to the transverse coordinates of the base and enter along $x$ until reaching the local boundary. This path and the preceding root column are exterior to the small box. The residual loop comparing the new and old transports has boundedly many runs of size $O(L)$. The averaged squared price is $O_a(H^2/\beta)$ as above. Apply conditional Jensen to the long exterior, then the same restriction and linearization, this time with $O_a(H^4/\beta)$ worst case. Each layer has at most $C N/L$ faces and $H^4/\beta=O(1/L)$. Summing proves (3).

All the $NH^4/\beta$ terms of CT254 outside the transport step now cost $O_a(NL^4/\beta)$ by (2) and bounded incidence. The deterministic local cubic costs $O_a(n\epsilon)$, absorbed by $C_a n L^{-4}$. It remains to remove the $L^4 H^2$ term inside CT254 (8).

## 3. Use the whole Gaussian covariance

Write $K=(d^*d)^{-1}$ on free tree-fixed variations, extended by zero on fixed slots. Then
$$
                 \|K\|\le C L^4,\qquad K_{ee}\le C L.                \tag{4}
$$
The first bound is CT254 (2). Lift a prescribed curl first to $v^0$ perpendicular to relative gradients before tree fixing. Its cochain energy is the squared curl norm, with the coordinate decomposition of DS254 §3, also for a rectangular cylinder. Along a line parallel to a component the sum of that component's squares is at most a constant times this energy. On each transverse slice extend by zero on the three transverse axes, where the endpoint values vanish. Fourier inversion and Cauchy bound any one value squared by a constant times the first-difference energy because
$\int_{[-\pi,\pi]^3}(\sum_i|1-e^{i k_i}|^2)^{-1}dk<\infty$.
Sum along the line. A free coordinate is the circulation of $v^0$ along boundedly many such runs of total length $O(L)$, since the path closes at the root with zero tangential boundary variation and the gradient sums to zero. Cauchy gives (4) by duality.

Take the coupling of CT254 (7) and write $y=u+w$, $\delta=z-y$, $D=E D_0$. Here $w$ has the full Gaussian law, independent of the exterior. In CT254 §4 the term $(d\delta)_p\cdot B_p(z)$ summed with factor $\epsilon$ costs at most $D/8+C_a NL^4/\beta$ by (2). Expand $B_p(z)-B_p(y)$ in powers of $\delta$. For the linear terms paired with $dy$, write the total as $\delta^t A$ with boundedly many types of signed incidences of $(dy)_p y_i$. Drop the deterministic conditional part, since $E(\delta\mid{\rm exterior})=0$. Cauchy in the curl norm bounds the absolute expectation by $(2D E[A^t K A])^{1/2}$. In fact
$$
                          E[A^t K A]\le C_a NL^4 .                    \tag{5}
$$
Split by the signed slots and colors of each product, a bounded number of choices. For each choice let $R$ pick the incident edge of $\delta$ for each face. Use $R^t$ to sum over faces.

* For $(dw)_p u_i$ the covariance of $dw$ is a contraction. Taking the trace against the matrix $\operatorname{diag}(u_i)R K R^t\operatorname{diag}(u_i)$ costs at most $CL\sum E|u_i|^2\le C_a NL^3$ by (2),(4).
* For $(du)_p w_i$ use $\|K\|\le CL^4$, bounded multiplicity, $E|w_i|^2\le CL$ per color and (3). This costs $C_a NL^4$.
* The two colors in $(dw)_p w_i$ are distinct by the alternating triple product. Condition on the entire color of $w_i$ and apply the first estimate with $w_i$ replacing $u_i$, at cost $C NL^2$.

No independence between $\delta$ and $w$ was used. After multiplication by $\epsilon$ this costs $D/8+C_a NL^4/\beta$. The quadratic term $B_p(\delta)$ needs a different estimate.

## 4. Absorb the quadratic term without a logarithmic loss

For any fixed set of $k$ spatial faces on a slice or temporal faces on a bond, under our common tilt,
$$
 \Pr(\textstyle\sum_{p\in S}H_p>v)
                 \le \exp(Ck-v/4)+O_a(\beta/\sqrt m).               \tag{6}
$$
Mark the crossing kernel on the invariant space by $\exp(\sum_S H_p/2)$ on temporal faces, or by $\exp(\sum_S(H_p(X)+H_p(Y))/4)$ for spatial faces at the two ends. These symmetric kernels have norm at most $\exp(Ck)$ by taking even trace roots at fixed cutoff and using ST227 (2) on the resulting distinct $k$ faces per slice. Both spatial halves at each row then add. Bound the event first under $|f(X)f(Y)|$ by exponential Markov for temporal faces. For a single-end spatial event the symmetric mark is at least $e^{v/4}$ there, since the other end has nonnegative action. The density replacement by $f(X)^2$ costs at most $\sqrt{2a/m}$ in first norm, followed by the shift of $O(\beta^2)$ rows as in LL247 §2.

Assume first $L\ge\log\beta$. Each spatial edge loop in the chosen tree has a filling of at most $C L^2$ spatial faces of bounded multiplicity on one slice. The time ribbons use only temporal faces on one bond. By (6), Cauchy and a polynomial union bound every scaled chord is at most $C L^2$, except at probability smaller than any fixed inverse power of $\beta$. This proves the chart claim of §2, with the Gaussian tail even smaller by (4). On the enlarged chart
$|(dz)_p|\le \sqrt{2H_p}+C\epsilon M^2\le\sqrt{2H_p}+C$.

Use the following lists of faces for each layer. For spatial variation edges on one slice take all incident faces, including temporal faces at either side. For temporal variation edges of one bond use its temporal faces. Also use just the faces incident to spatial edges meeting the spatial boundary on that slice. The full lists have size at most $CL^3$, the boundary list at most $CL^2$. For a list of the indicated size $O(J)$ with $J=L^3$ or $L^2$, one has
$$
                         \sum_{\rm list}|(dy)_p|\le C J              \tag{7}
$$
except at probability $O_a(\beta^{-60})$ for all these lists together. Indeed split into the bounded number of orientations of time layers and apply (6) with $v=C'J$ to the true law, using Cauchy to get the bound for $dz$. The change to good exteriors and chart restriction costs bounded factors in probability. Apply conditional Jensen to the positive part above the threshold and Markov at twice the threshold for $du$. The first moment of the excess before conditioning is still smaller than any inverse power by the polynomial bound on the chart. For $dw$, the Gaussian projection covariance bounds the exponential moment of the squared norm on the list at exponent $1/4$ by $2^{3\#\mathrm{list}/2}$. This proves (7).

On a spatial slice let $E_j$ denote the sum of $|(d\delta)_p|^2$ on its spatial faces. By CT254 §2 the squared value on any spatially interior edge is at most $CL E_j$, and on an edge incident to spatial boundary at most $CL^2 E_j$. For temporal edges use $CL E_j$ with $E_j$ the temporal curl energy on their bond. Hence by (7), bounded incidence, and $|B_p(\delta)|\le C\sum_{e\subset p}|\delta_e|^2$,
$$
 \epsilon\sum_p|(dy)_p\cdot B_p(\delta)|
                   \le C\epsilon L^4\|d\delta\|^2 .
$$
On the exceptional set use Cauchy or Hölder with the fourth moments from §2 and the Gaussian bounds. More explicitly $E[|dy_p||\delta_e|^2\mathbf1_{\rm bad}]\le\|dy_p\|_4\|\delta_e\|_4^2\Pr({\rm bad})^{1/4}$, negligible even after summation. For $L<\log\beta$, the same conclusion with an extra $\sqrt{\log\beta}$ follows from the single face tail of LL247 §2, the original chart, conditional Jensen on the excess and the Gaussian curl variance, taking a union bound. Then $\epsilon L^4\sqrt{\log\beta}=o(1)$. In the first range choose $c_0$ so small that $2C\epsilon L^4\le1/4$. CT254 (7) pays at most $D/4$ in either range, apart from a negligible term. This leaves at least half of $D$ on the left of CT254 (4). Equations (2)–(5) and the same entropy chain rule prove (1).

## 5. Which splits are left

Use CT254 (9) with the new right side cost and the same rule for independent sampling. For $T\asymp\beta$ and $L=\lfloor c_0\beta^{1/8}\rfloor$, even $o(L)$ disjoint padded cubes of side $\lfloor L/100\rfloor$ fail to give nodal error $O(m^{-c})$ for any fixed $c>0$. The conclusion applies to the enlarged inputs after the specified FP251 deletions under the LC253 §5 hypotheses. For fixed $r$ and $L=\lfloor\beta^{1/12}\rfloor$, $T=o(\beta^{1/3})$ gives variation $o(1)$ uniformly over tilts. On the pressure hypotheses of LC253 §5 this gives the smaller root at most $1/2+o(1)$ for splits on those residual readings.

This still permits the fully observed cycle control of DS254 §4 whenever the combined readings on each row miss at least one coordinate per cycle. It also permits the massless grid in CT254 §5, which fails [GA30.5](activation30.md#limits-and-discrimination). Independent repetitions pay (1) every time. Drawing conditional outputs on the same path does not test the product experiment.

**Decision.** The absolute cylinder cost is removed throughout AX253's radius range on these inputs, and for full-size patches the next barrier is the tilted cell precision and the quadratic term in §4. For $L\asymp\beta^{1/8}$ test whether two neighboring cylinders can share a reference on their entire common boundary without resetting that boundary. The test must include the complete cycles created by their union. DS254 shows that marginal comparisons on proper subsets need not control their joint law. Keep the global signed heat comparison and nontrivial continuum match separate. No physical gap on all splits or unselected uniqueness follows. Same-family work, using the source record of CT254 and DS254. [Finite checks](ct_gain254.py) test the mixed-color contraction, transverse trace, strip geometry and the false step of using only one layer average. No independent or formal standing.
