# SL44. Growing interior records under arbitrary endpoint vectors

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, criticslow44. Same-family working argument. Input [RA37 (1)–(2)](angle37.md) on [FK36](fock36.md). This gives a quantitative alternative to [RC44 §§1–3](rotationcheck44.md), using the whole cycle matrix in the Gaussian comparison of [T17](match17.md).

## 1. Estimate and scope

Use the stationary cylinder of ordinary isotropic four-dimensional Wilson SU(2) at spatial period $n$, probability Haar and action $S=\lambda^2\sum_p(1-\operatorname{Re}U_p)$ with half trace, $\lambda=\sqrt\beta$. Take infinite time first at each cutoff. Restore gauge links. In a slab of length $t$ put $W=\overline{g(X_0)}h(X_t)$ for arbitrary gauge-invariant endpoint functions of norm at most one under the stationary slice law $\pi$. Write $\mathbb E$ for the unweighted path expectation.

Take dyadic integers $R,b$ with $R$ sufficiently large, $2\le b\le\sqrt R$, $R\le\sqrt\lambda$, $n\ge64R$. Let $I$ be all raw links internal to a spacetime cube of $b$ sites per side at distance $\ge32R$ from the two ends. Let $O$ consist of all slab links with both ends outside the sup-norm ball of radius $20R$ about the lower corner of this cube. Let $\mu_I$ be the ordinary unweighted marginal. Uniformly over the endpoint vectors and all jointly measurable $|\Phi|\le1$,
$$
 \left|\mathbb E[W\Phi(O,I)]-
      \mathbb E\!\left[W\int\Phi(O,u)\,\mu_I(du)\right]\right|
 \le C b^2\log(2R)/R .                                           \tag{1}
$$
Thus even an arbitrary exterior-dependent test is allowed. No assertion conditional on each exterior or relative to an arbitrarily small endpoint mass is made.

For the actual Perron-normalized transfer $T$ on the physical space and any gauge-invariant spatial mark $|M|\le1$ on a cube of $b$ sites per side, use a slab of length $2s$ centered at the mark, $s\ge64R$. Omitting $O$ gives
$$
 \|T^s(M-\pi M)T^s\|\le Cb^2\log(2R)/R .
$$
On $P_a=1_{[1-a,1]}(T)$, $0\le a\le1/2$, inversion on the band multiplies this bound by at most $(1-a)^{-2s}$. Taking $s=64R$ with $R$ dyadic comparable to a small constant times $\min(n,1/a,\sqrt\lambda)$ therefore gives the same bound up to a constant for $\|P_a(M-\pi M)P_a\|$. Use $1/0=\infty$ and round the cell up to a dyadic cube when needed. This controls every normalized vector in the band for $b^2\log(2R)=o(R)$. The special case of a spatial mark uses only the central slice of $I$. No band dimension, physical gap, or estimate at a full matched macroscopic cell follows.

## 2. Frames and weighted norms

Take the observed lower corner as zero. For estimates use the positive measure $d\nu=(1+|W|)d\mathbb P$ of mass at most two by Cauchy–Schwarz. RA37 yields in this measure, for $p=2,4$ and interior coordinate rectangles of lengths $l,w\le16R$,
$$
 \|1-U_{\partial(l,w)}\|_{L^p(\nu)}\le C\sqrt{lw}/\lambda .          \tag{2}
$$
For spatial rectangles the two half transfers next to the mark use RA37 (1), leaving contractions to $|g|$ and $|h|$. Temporal rectangles use the product of the tilted crossing operators of RA37 §1 between these same distinct vectors and then the four Gaussian coefficients. Thus the common-vector formulation of RA37 (2) causes no restriction. Gauge restoration is legitimate because the endpoint vectors and rectangle chords are gauge invariant. In the restored slab the density in the interior fibers is the Wilson weight times a factor depending only on the endpoint slices, including the Perron factors and any endpoint half-action adjustment.

Use the monotone dyadic tree of [W11.2](signed11.md) on a cube of $16R$ sites per side, with lower coordinate $-kb$ in each direction, $k=\sum_{j\ge0,\ 4^j<16R/b}4^j$. The observed cube $B$ is a node. For each dyadic $q$ between 2 and $16R/b$, the residue of $k$ modulo $q$ is between $q/4$ and $2q/3$ by summing a geometric series. In particular the outer cube contains the radius-$3R$ ball. At each scale go to the child lower corner in increasing axis order. A prefix of a path is the path to its endpoint, since a partial last run just resolves the remaining bits on that axis. All paths to $B$ share the prefix to its lower corner.

Write $G_x$ for transport from the outer root, $V_e=G_xU_eG_y^{-1}$ for a positive edge $e=xy$, $A_e=\lambda\operatorname{Im}V_e$, $F_p=\lambda\operatorname{Im}(G_x U_p G_x^{-1})$ for a face based at $x$. Put $s_x$ equal to the maximum of 1 and the minimum common dyadic cell sides of edges within a fixed number of steps of $x$, covering the adjacent faces. For $b\le r\le 3R$, within the radius-$r$ ball (using only edges in the tree cube),
$$
 \max s_x\le Cr,\qquad
 \sum s_x\le Cr^4\log(2r),\qquad
 \sum s_x^j\le C r^{4+j-1}\quad(j=2,4).                           \tag{3}
$$
Indeed a seam of spacing $u\ge2b$ has distance at least $u/4$ from zero. At scale $u$ the number within a fixed distance of a seam is at most $C(r^4/u+r^3)$. A common side $2u$ requires such a seam of spacing $u$. Sum over dyadic spacings.

The two paths for a rooted edge after common-prefix cancellation are monotone in a common cell of side at most $s_x$, including the final edge on the first path. Each list has a bounded number of straight runs per scale of the corresponding lengths, so the sum of square roots of run lengths is $\le C\sqrt{s_x}$. Sort both lists by axis, interchanging each inverted run pair at most once. An interchange costs the chord of its rectangle by bi-invariance. Hence (2), the triangle inequality and comparison with the common sorted path give
$$
 \|1-V_e\|_{L^p(\nu)}\le Cs_x/\lambda,\qquad
 \|F_p-(dA)_p\|_{L^2(\nu)}\le Cs_x^2/\lambda .                      \tag{4}
$$
The second estimate uses the product of four rooted links, subtracting its constant and linear parts, with error bounded by $C\sum_{e\in\partial p}|1-V_e|^2$ before scaling. Here $d$ denotes the lattice exterior derivative.

## 3. The cycle variables and their Green fields

Write $C_B$ for the matrix whose rows are the fundamental oriented cycles for the non-tree links of $B$, with color identity, extended by zero to edges of $\mathbb Z^4$. Each row uses the path to the tail, the edge, and the inverse path from the head, with the common prefix canceled. On non-tree columns this is the identity. Tree links have $V_e=1$, so the tuple of scaled imaginary parts on the non-tree links is exactly $X=C_B A$ with no linearization error. Let $G=\Delta^{-1}$ be the infinite-lattice componentwise Green kernel, $\Delta=d^*d+dd^*$. Put
$$
 \Sigma=C_B G C_B^*,\quad L=\Sigma^{-1/2},\quad
 Z=L X,\quad j_v=C_B^*Lv,\quad h_v=G j_v .
$$
The Fourier symbol of $\Delta$ lies in $[0,16]$, its inverse locally integrable. Thus $\Sigma\ge I/16$, $\|L\|\le4$. For real unit $v$, $j_v$ is supported inside $B$, has $d^*j_v=0$ and zero sum per direction and color. Fourier transformation gives
$$
 d^*d h_v=j_v,\qquad \|\nabla h_v\|_2^2=\langle j_v,Gj_v\rangle=1,
 \qquad |\langle j_v,f\rangle|\le\|\nabla f\|_2                       \tag{5}
$$
for compactly supported $f$, with all component first differences in $\nabla$ and counting norms.

Kernel differences of order $i\le3$ are bounded by $C_i(1+|x|)^{-2-i}$, as in [SH40 §2](shield40.md). Indeed a smooth dyadic Fourier annulus of radius $u\le1$ contributes at most $C_Nu^{2+i}(1+u|x|)^{-N}$ by rescaling and integrating by parts, with the remaining smooth part rapidly decaying. Summation suffices. Consequently, uniformly in the unit vector,
$$
 |h_v(x)|\le C,\quad \|h_v\|_{\ell^2(|x|\le 8b)}\le Cb,\quad
 |\nabla^i h_v(x)|\le C b^2 |x|^{-3-i}\quad (|x|\ge 8b,\ 0\le i\le2). \tag{6}
$$
The first two follow by testing against $\delta_x$ or a unit vector supported in the ball, using Cauchy–Schwarz for $G$ and absolute row sums $O(b^2)$ on the ball. For the last, subtract the constant value at zero from the kernel as a function of the source point, then cut to twice the cell radius with first differences $O(1/b)$. This leaves the pairing unchanged. Its test gradient has pointwise size $C |x|^{-3-i}$ on $O(b^4)$ sites, giving (6) by (5). We use the sup norm for distances.

Choose a smooth cutoff $\chi$ at radii $R,2R$ equal to one inside and zero outside, and put $H_v=\chi h_v$. Then $d^*dH_v=j_v+q_v$ where $q_v$ is supported on the cutoff annulus up to a fixed margin and $|q_v|\le C b^2 R^{-5}$ by (6). All these fields depend linearly on $v$.

## 4. Two errors for integration by parts

Vary each positive link at its tail by the left generator $\operatorname{Ad}_{G_x^{-1}}H_v(e)$ and call this vector field $D_v$. The tail path never uses the positive outgoing edge. Hence Haar divergence is zero term by term, even though other generators depend on this link. The prefix property gives
$$
 D_v V_e=(B_x+H_v(e))V_e-V_e B_y,\qquad
 B_z=\sum_{e'\in{\rm path}(z)}H_v(e') .
$$
Only strictly interior links vary. The endpoints and $O$ are fixed, so for any bounded test $u(O,Z)$ smooth in $Z$ with bounded first derivatives,
$$
 \mathbb E[W u D_v S/\lambda]=\mathbb E[W D_v u/\lambda].             \tag{7}
$$
One can truncate the endpoint functions first. At every fixed cutoff all coefficients and derivatives in (7) are bounded and $W$ integrable.

Define $a$ by $v\cdot a=D_vS/\lambda-Z\cdot v$. We claim
$$
 \mathbb E_\nu |a|\le C\{ b^{7/2}/\lambda+
                    b^2\log(2R)(R^{-1}+R/\lambda)\}.              \tag{8}
$$
Here $\mathbb E_\nu$ denotes integration, without normalization. To see the score discrepancy, move each generator around its plaquette to its rooted base. A reversed edge has a minus sign and its inverse included in the prefix. The derivative of minus the half trace is its positive dot product with the imaginary part. Thus $D_vS/\lambda-\langle dH_v,F\rangle$ is bounded in absolute value by $\sum_e |H_v(e)|D_e$, where $D_e$ is bounded by a fixed sum of $|1-V_{e'}|\,|F_p|$ for incident faces and their links. In particular $\|D_e\|_{L^2(\nu)}\le C s_x/\lambda$ by (2),(4). Next replace $F$ by $dA$ at pointwise cost $\sum_p |(dH_v)_p|\,|F_p-(dA)_p|$. The resulting pairing is $v\cdot Z+\langle q_v,A\rangle$.

Take the supremum over unit $v$ **before** integrating. Within $8b$ the first cost by Cauchy–Schwarz is bounded in mean by $Cb(\sum s_x^2)^{1/2}/\lambda$ and the second by $C(\sum s_x^4)^{1/2}/\lambda$, using (5),(6). Both are $O(b^{7/2}/\lambda)$. On an exterior dyadic shell of radius $r$, (6) bounds $|H_v|$ by $Cb^2r^{-3}$ and $|dH_v|$ by $Cb^2r^{-4}$. By (3) the two mean costs together are at most $Cb^2r\log(2r)/\lambda$. Finally the annular remainder costs $Cb^2 R^{-5}\sum_{|x|\le3R}s_x$ by (4). This proves (8).

Define the matrix $Jv=D_vZ/\lambda$. Then
$$
             \mathbb E_\nu\|J-I\|_{\rm HS}\le C b^{7/2}/\lambda.    \tag{9}
$$
Indeed replacing $V_e$ by 1 in the differentiated non-tree list gives $C_B H_v$, so the principal part after $L$ is $L C_B H_v=v$. For $x$ in $B$, $|B_x|\le Cb$ uniformly in unit $v$. In the near ball a monotone path has length $O(b)$, and on each farther shell its contribution is at most $Cr b^2r^{-3}$ by (6). Thus each scalar error row before multiplying by $L$ has Euclidean norm at most $Cb|1-V_e|$ by duality. Square and sum, use (3),(4) and $\|L\|\le4$, and take the square root. In particular no factor equal to the number of columns is paid.

## 5. Variation for all the links

First work on the tuple of rooted non-tree links in $B$. Retain the positive real hemisphere with smooth cutoff per link equal to one for $|X_e|\le\lambda/4$ and zero for $|X_e|\ge\lambda/2$, extended by zero on the other hemisphere. The discarded variation under $\nu$ is $O(b^5/\lambda^2)$ by (3),(4), including the lower hemisphere. Every retained test can be written as $f(O,Z)$ of modulus at most one, extended measurably by zero off the chart.

For clarity, replacing this extended test by $f_\sigma(O,Z)=\mathbb E_N f(O,Z+\sigma N)$ with standard normal $N$ costs at most
$$
                   C(b^5/\lambda^2+b^5\sigma)                     \tag{10}
$$
in the original weighted integral, counting the two cutoff removals. Freeze all links except the internal non-tree ones. Their tree frames, $W$ and $O$ are fixed. In the $X$ coordinates the truncated density has integrated absolute derivative at most $C$ per scalar coordinate, including the absolute endpoint weight. Indeed the chart Jacobian per link is proportional to $\lambda^{-3}(1-|X_e|^2/\lambda^2)^{-1/2}$, so its logarithmic derivative and the cutoff derivative cost $O(1/\lambda)$. The Wilson derivative is bounded by $C\lambda\sum_{p\ni e}|\operatorname{Im} U_p|$, integrable by (2). These bounds integrate the original density over all frozen links. No conditional bound is used. Translation in $Z$ corresponds to $\sigma\Sigma^{1/2}N$ in $X$, with expected absolute displacement per coordinate at most $C\sigma b$ since a cycle has length $O(b)$ and the Green kernel is bounded. Sum over $O(b^4)$ coordinates. This proves (10) also for signed weights. The smoothed test after cutoff removal uses $Z$ on the entire manifold.

For each $O$ solve the standard Gaussian Stein equation
$$
 \operatorname{tr}\nabla^2 u-z\cdot\nabla u=f_\sigma(O,z)-\mathbb E_N f_\sigma(O,N)
$$
by the negative integral from 0 to infinity of the centered Ornstein–Uhlenbeck semigroup. Explicitly the semigroup at time $t$ averages $f(O,e^{-t}z+\sqrt{1-e^{-2t}+\sigma^2}N)$. The centered integral converges pointwise by coupling and smoothing and gives the equation by differentiating in $t$. Uniformly in $O$ and dimension,
$$
      \|\nabla u\|_\infty\le C,\qquad
      \sup_z\|\nabla^2u\|_{\rm HS}\le C\log(2/\sigma)
       \qquad (0<\sigma\le1).
$$
Indeed a unit directional derivative costs $e^{-t}/\sqrt{1-e^{-2t}+\sigma^2}$ by Gaussian integration by parts. Pairing the Hessian with a unit Hilbert–Schmidt matrix $D$ costs at most $\sqrt2 e^{-2t}/(1-e^{-2t}+\sigma^2)$ because $N^* D N-\operatorname{tr}D$ has variance at most two. Integrate in time. Apply (7) to each $\partial_i u$ with $v$ the corresponding basis vector and sum. By (8),(9) the comparison with an independent Gaussian, keeping the same weighted exterior, costs at most
$$
        C\{b^2\log(2R)(R^{-1}+R/\lambda)+b^{7/2}\log(2/\sigma)/\lambda\}.
$$
Use $\sigma=R^{-8}$. With (10) this is bounded by the right side of (1). The same comparison with weight one and any fixed exterior argument compares the ordinary rooted marginal to the identical Gaussian reference. Integrating that comparison against the weighted exterior costs at most the same bound since $\mathbb E|W|\le1$.

Finally average a raw-link test over independent Haar gauge rotations at the vertices of $B$. This preserves the weighted joint law and the ordinary marginal and leaves $O$ fixed. The averaged test is a function of $O$ and the rooted non-tree list, because restriction of the tree gauge to $B$ is an allowed vertex rotation. This proves (1).

## 6. A simultaneous comparison

For $k$ such cubes $I_i$ with the same $R,b$, require pairwise sup-norm distances between lower corners at least $48R$, with periodic spatial distances. Exclude the radius-$20R$ ball of each from $O$ as in §1. Then
$$
 \sup_{|\Phi|\le1}
 \left|\mathbb E[W\Phi(O,(I_i)_i)]-
      \mathbb E\!\left[W\int\Phi(O,(u_i)_i)\prod_i\mu_{I_i}(du_i)\right]\right|
 \le C\sqrt{k}\, b^2\log(2R)/R .                                  \tag{11}
$$
The same estimate holds after band compression for an arbitrary jointly bounded gauge-invariant reading of the corresponding separated spatial array on one slice, centered by its true joint mean. Indeed take $O$ unused in (11), apply it also with weight one, subtract, then invert on the band as in §1.

To verify (11), assume $k\le R^2/b^4$, since otherwise the bound is trivial. Each right side in (8),(9) also bounds the $L^2(\nu)$ norm of the indicated random norm. For the near terms the pointwise Cauchy–Schwarz bounds use the square sums of $D_e$ and of $F_p-(dA)_p$, whose integrated squares are already bounded in (4),(8). The shell and annular sums use the triangle inequality with these same second norms and that of $A$. For (9) the estimate used the integrated sum of squared row norms.

Concatenate the $Z$ lists. Their fields vary disjoint outer cubes, so $J$ is block diagonal. The squared Euclidean score error and squared Hilbert–Schmidt error each sum across the blocks before integrating under the single common $\nu$. The comparison to one standard Gaussian on the concatenated list thus costs $\sqrt{k}$ times the bound of §5, except (10), which costs $Ck(b^5/\lambda^2+b^5 R^{-8})$. This is absorbed using the upper bound on $k$ and $\lambda\ge R^2$. All derivatives in the Stein equation act on the **joint** test. For the product term, fix the exterior argument and take one independent ordinary stationary slab per $I_i$ with endpoint weights one. The identical calculation with the sum of their actions gives the same $\sqrt{k}$ bound to the same Gaussian, since each field differentiates only its own factor. Integrate against the weighted exterior and restore the vertex rotations as in §5. The independent copies occur only in the comparison term. Thus the test can use $k=o(R^2/(b^4\log^2(2R)))$ separated readings on one history. No such bound on a dense array is asserted.

## 7. Adverse reading and references

I found no failing step in RC44 §§1–3 given RA37. For a tree whose tail path uses the outgoing edge inversely last, $G_x=G_yU_e^{-1}$ converts the left insertion into the right insertion with generator independent of that edge. The weight needs no derivatives, and total mass is never divided out. Compact chart truncation before taking first derivatives is essential. If the marked cell touched an endpoint, a unit endpoint vector could be supported on a rare value of its mark and this argument would fail. A tensor factor invisible to all local readings also passes (1) regardless of its slow spectrum.

Used the [prior handoff](sources43.md), RA37, FK36, RC44, RO44, W11, T17 and SH40. A targeted GitHub main search for Wilson Stein endpoints and an open PR search for Wilson Stein returned no match. A targeted literature search for Wilson local variation and multivariate Stein bounds led to Elizabeth Meckes, [On Stein's method for multivariate normal approximation](https://case.edu/artsci/math/esmeckes/IMSCOLL511.pdf), Lemmas 1–2, especially (10), for the Gaussian derivative comparison. The smoothed Hilbert–Schmidt bound and the Wilson estimates are derived here. [Finite diagnostics](criticslow44.py) test the geometry, cycle normalization and one failure mode. No independent verification, priority or change of standing.
