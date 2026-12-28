# RA252. A fourth inverse moment for rare Wilson readings of fixed physical thickness

28 December 2026 UTC. Same-family working argument. The inputs below concern the unselected isotropic pure SU(2) Wilson law. No compact heat estimate, phase selection or spectral gap is assumed. The full interacting match, simple vacuum and physical gap remain open.

## 1. The estimate

Use [MT200 §§1–2](match200.md), including axial and coordinate-swap invariance, reflection positivity and the cone in the **same** limiting law. At each coupling first take stationary time on periodic spatial sides divisible by eight, with probability Haar, both spatial half weights and the temporal link integral. For an unmarked step with kernel $T(x,dy)$ the stationary kernel is $T(x,dy)\psi(y)/(\lambda_0\psi(x))$ with its actual positive Perron function and eigenvalue. Then take a local spatial limit. Write $R$ for unit time transfer on the reflected space, $U_y$ for spatial translation, $Vg$ for the reflected vector of a future reading and $E=-m\log R$ in physical units, putting a null direction at infinity. Take $m\to\infty$ with $\beta\asymp\log m$.

Let $H_p=\beta(1-\operatorname{Tr}U_p/2)$ once per elementary square. Use the inputs of [AT251](alt251.md), [AT251b](alt251b.md) and [LL247 (2)](local247.md). Let $W$ comprise a fixed number of sums of $H_p$ from traceless four-cell labels as in AT251 §2. Orthonormalize the actual face rows $w$ after discarding dependencies. Arbitrary column sizes are allowed. At suitable couplings §5 also permits general diffuse rows including scalar readings.

For any centered $g=g(W)$ with $E_{\rm law}|g|^2\le1$, allow the whole support in
$$
 [0,T]\times\prod_{j=1}^3 [0,B_j],\qquad T/m\to\tau>0,\qquad B_j/m\to b_j>0 .
$$
Translations of the spatial box are harmless. The weights and measurable processing can vary with the cutoff, including normalization of vanishingly rare events. Write $d_0=T+2\lceil\beta\rceil+2$, $d_j=B_j+2\lceil\beta\rceil+2$, $dx=(d_jx_j)_{j=1}^3$. On **any fixed finite** $D\subset\{1,2,\ldots\}\times\mathbb Z^3$,
$$
 \limsup_m\sum_{(r,x)\in D}
  |\langle Vg,R^{rd_0}U_{dx}Vg\rangle|\le16 .                     \tag{1}
$$
Consequently every weak subsequential limit $\mu$ of the energy measures of $Vg$ on $[0,\infty]$ satisfies
$$
 \boxed{\displaystyle
   \int_{[0,1/\tau]} E^{-4}\,d\mu(E)
   \le (256 e/\pi^3)\,\tau b_1b_2b_3 .}                      \tag{2}
$$
In particular this family has no limiting zero-energy mass, including collapse from above. Within a given limit $\mu([0,q])=o(q^4)$ as $q\downarrow0$. The estimate is for the original raw norm. No return is divided by its value after a buffer.

## 2. A rare event between two arbitrary ends

Let $A=A(W)$ have ordinary probability tending to zero. Let $a,c$ be unit second-norm readings supported respectively to the left and right of the slab of $W$ along one coordinate, with at least $\lceil\beta\rceil$ empty steps each way. There is no restriction on transverse positions. For finite local readings,
$$
                    E_{\rm law}|a c|\mathbf1_A=o(1).              \tag{3}
$$

Rotate to time using the stated symmetry. At finite side predict the absolute values on rows just inside the two empty intervals, retaining at least $\lceil\beta\rceil-2$ padding steps. By the stationary Markov property the two factors become nonnegative row functions $f,h$ of norms at most one. In this formula use the kernel with the original normalization also on the marked bonds. We can allow arbitrary nonnegative such ends. Put $Z=E_{\rm law}f(X_L)h(X_R)\le1$. If $Z$ tends to zero there is nothing to prove. Otherwise, on a subsequence witnessing failure, $Z$ is bounded below. Tilt by $f(X_L)h(X_R)/Z$.

Under this tilt the second moments of the $W$ coordinates are uniformly bounded by [AT251 (2)](alt251.md) at fixed small positive and negative parameters, with the one extra divisor $Z$. No near-invariance of either end is used. All active finite Gibbs specifications between ends are unchanged. On each required cell the marked one-bond estimate [LL247 (2)](local247.md) at $1/2$, contraction of other bonds and $H_p\le4F_c$ give a uniform bound on the tilted mean of $\exp(H_p/8)$. Here $F_c$ sums its 24 face actions divided by four. Thus the local singular-value and smoothing argument of [CC249 (1), (8)](crit249.md) applies as explained in [CC249a §§2–3](crit249a.md). Its neighborhoods fit strictly within the padding. The use of equal slow ends in CC249a to estimate $Z$ and move a tilt is unnecessary here.

Consequently at fixed rank the tilted $W$ laws have further subsequences converging in variation to absolutely continuous laws. Indeed take a small fixed singular cutoff and then a much smaller Gaussian smoothing width in CC249 (8). Tightness follows from the moments. For fixed width, weak convergence gives pointwise convergence of the smoothed densities and hence first-norm convergence by integrating their minimum with the limiting density. Remove the smoothing with arbitrarily small variation cost. Under the ordinary law [CC248 (1)](crit248.md), [CC249 (2)](crit249.md) and [AT251b §2](alt251b.md) give further variation convergence to a density positive almost everywhere on all of the fixed output space. In particular the limiting tilted law is absolutely continuous with respect to the limiting ordinary law. This proves (3) even for varying $A$.

All these finite-side arguments use the spatial limit first. For precision, at fixed cutoff and a fixed finite union of supports the link marginals converge in variation along the chosen spatial limit. The conditional densities on these links relative to product Haar are uniformly bounded and equicontinuous at that cutoff by the finite Wilson specification, since only incident faces enter and links are compact. These bounds pass to the marginals. Compactness and uniqueness of their weak limit give uniform density convergence. They are also uniformly bounded below at that cutoff by a positive constant. Hence local second norms and the products used in (3) pass even for measurable readings, by truncation. Choose sides sufficiently large along any countersequence to make these errors and the fixed-parameter pressure errors vanish. The rotation is made on the infinite law before this approximation. No symmetry between short and long directions on a finite cylinder is required.

## 3. Why three ordered readings suffice

The joint comparison [CC248 (1)](crit248.md), [CC249 (2)](crit249.md) gives variation error $\epsilon_m=o(1)$ between $W$ and its own marginal independent of the exterior beyond $10\lfloor\beta^{1/10}\rfloor$ steps, absorbing a factor two. Choose $L_m\to\infty$ slowly with $L_m\sqrt{\epsilon_m}\to0$. Put $u=g\mathbf1_{|g|>L_m}$ and $A=\{|g|>L_m\}$. For two separated copies, including reflected ones, the correlation of the original centered readings differs from the uncentered tail pairing by $o(1)$. In fact the centered bounded remainder of either copy has conditional expectation on the exterior of first norm at most $C L_m\epsilon_m$ and supremum at most $2L_m$. Its second norm is therefore $o(1)$. Use Cauchy against the other raw reading or centered tail, and $|E_{\rm law}u|\le1/L_m$.

On the grid $z\in\{1,\ldots,n\}^4$ translate $u$ by $(d_0z_0,dz')$ and denote its absolute value by $v_z$. Use $N=n^4$ labels, with $n$ fixed. If $i,j,k$ have strictly increasing coordinates along **any one** axis then (3) gives
$$
                   E_{\rm law}v_i v_k\mathbf1_{A_j}=o(1).
$$
The same result holds on the separate grid obtained by translating the time reflection of $u$ about zero. The two grids need not be disjoint.

Fix $0<\eta<1$ and let $M=\max_z v_z$. Where $M>0$ retain the labels with $v_z\ge\eta M$. More than 16 retained labels force three different values on some axis, hence a triple as above. On this exceptional event $M^2$ is bounded by $\eta^{-2}$ times the sum of all the ordered triple products just displayed. Its restricted expectation is $o(1)$ at fixed $n,\eta$. Elsewhere Cauchy gives
$$
                 \sum_z v_z\le(4+N\eta)\left(\sum_z v_z^2\right)^{1/2}.
$$
Use $NM$ on the exceptional event and then send $\eta$ to zero. On either grid,
$$
                  \limsup_m E_{\rm law}(\sum_z v_z)^2\le16N .     \tag{4}
$$

Pair the two sums by Cauchy and retain just pairs where the forward anchor minus the reflected anchor in grid units is $(r,x)\in D$. Their absolute tail pairings dominate the moduli of the signed or complex pairings. By the preceding clipping argument and reflection the latter equal the summands of (1) up to $o(1)$. Reflection is about the anchor, so the lag is $rd_0$ with no subtraction of $T$. The number of pairs divided by $N$ is $\prod_{i=0}^3(1-|h_i|/n)_+$ for $h=(r,x)$. Take $m\to\infty$ first and $n\to\infty$ last. This proves (1).

## 4. From the signed spatial translates to an inverse moment

Use the joint spectrum of $E$ and principal physical spatial momenta $p_j=m q_j$ for $Vg$. The cone in MT200 gives $|\sin(q_j/2)|\le\sinh(E/(2m))$. On bounded energy intervals it makes the physical momenta tight, with $|p_j|\le E$ in the limit. Along any subsequence giving $\mu$, extract further joint convergence on finite energies by compact exhaustion. Terms with $r\ge1$ damp escaping energies uniformly. Thus the fixed-lag limits in (1) are the integrals of $e^{-r\tau E}\exp(i\sum b_jx_jp_j)$ against the finite-energy limit. The marginal there is $\mu$ restricted to finite energies.

For a fixed $r$ let $A_r$ denote the sum of the absolute limiting Fourier coefficients over all $x$. Thus $\sum_{r\ge1} A_r\le16$. Push the joint measure with weight $e^{-r\tau E}$ to the torus of $(b_j p_j\bmod 2\pi)_j$. Its density with respect to probability Haar is bounded by $A_r$, since the absolutely convergent Fourier series defines a measure with the same coefficients and trigonometric polynomials are dense. The cone sends $E\le1/(r\tau)$ into a set of Haar probability at most $\prod_j\min(1,b_j/(\pi r\tau))$. The exponential weight there is at least $1/e$. Hence
$$
    \sum_{r\ge1} \prod_j\max(1,\pi r\tau/b_j)\,
           \mu([0,1/(r\tau)]) \le 16 e.                            \tag{5}
$$
For $0<E\le1/\tau$ put $y=1/(\tau E)$ and $n=\lfloor y\rfloor$. Then $\sum_{r\le y} r^3=n^2(n+1)^2/4\ge y^4/16$ since $n\ge y/2$, $n+1\ge y$. The product in (5) is at least $(\pi r\tau)^3/(b_1 b_2 b_3)$. Integrate the sum and include zero by monotone convergence. This proves (2).

A separate finite-kernel argument recovers the same power without Fourier inversion. At $r\ge1$ set $K_j=1+\lfloor r\tau/b_j\rfloor$. Multiply each signed limit by $\prod_j(1-|x_j|/K_j)_+$ and sum over $x$. This gives the integral of $e^{-r\tau E}$ times three nonnegative Fejér kernels
$$
       F_K(y)=K^{-1}\left|\sum_{a=0}^{K-1}e^{iay}\right|^2 .
$$
For $E\le1/(r\tau)$ and $K_j\ge2$, $K_j b_j|p_j|\le2$, so the sine formula gives $F_{K_j}(b_jp_j)\ge4K_j/\pi^2$. For $K_j=1$ it is one. By (1) on arbitrary finite initial lists, followed by monotone convergence,
$$
     \sum_{r\ge1}\prod_j(1+\lfloor r\tau/b_j\rfloor)\,
             \mu([0,1/(r\tau)]) \le 16 e(\pi^2/4)^3 .
$$
Use the same sum of cubes to get a larger absolute constant in (2).

Enlarging a box whose width on one spatial axis is $o(m)$ to any fixed positive physical width there and sending that width down gives zero mass through $1/\tau$. In fact for such a thin spatial axis every bounded band vanishes. Use only $r=1$ in (1) with Fejér order $K$ on that axis, the others of order one. In the limit with that stride $o(m)$ the single kernel equals $K$ on all finite energies, so $K\int e^{-\tau E}d\mu\le16$ for arbitrary fixed $K$.

## 5. A scalar extension and scope

Allow instead **any** fixed number of real orthonormal face rows with $\max_p|w_{\cdot p}|\to0$. Use both the volume-first good-coupling bound of [CC249a §4](crit249a.md) with its exact centering and the all-array curvature hypothesis of [CC248 §1](crit248.md), with their inputs. These are additional premises, with no conclusion that the prescribed tuning satisfies them. Center each face at $c_\beta/6$, $c_\beta=-\beta p'(\beta)$ for the log pressure per site. Equations (1)–(5) still hold.

To verify the pressure step use the multipliers $M_A$ of AT251 §2, with $A$ now denoting orientation. For one face row put $u_A=\bar M_A w_A$ and $v=\sum_Au_A/6$. Split $w$ into
$$
       M(u-\mathbf1 v),\qquad M\mathbf1 v,\qquad (I-M\bar M)w.
$$
The first is traceless at cell level, the second a scalar cell sum with coefficient $v$, the third a sum of transverse differences by the product identity of AT251 §2. The fixed convolutions have bounded second and supremum norms. Use Hölder on positive paths with both ends, at a sufficiently small fixed parameter. The first and third costs are bounded by AT251 §2 and ST227 (1). The middle cost is bounded by the labeled cell estimate of CC249a §4, namely at most $C t^2\|v\|_2^2$ in log before the single division by $Z$. Padding absorbs every shift. Centering agrees by the pressure slope and the symmetry of the six orientations. This supplies the tilted moments in §2.

In the ordinary comparison, along subsequences the centered Gaussian-curl quadratic vector has a nonsingular normal limit. Indeed its covariance has uniform upper and positive lower bounds by [CC247 §2](critic247.md). In each fixed linear combination the quadratic matrix of independent normals has norm $o(1)$ by compression of the diagonal weights with the curl projection. Its squared eigenvalues have bounded sum. The logarithm of the centered characteristic function has Gaussian quadratic term and a remainder bounded at fixed argument by a constant times the largest absolute eigenvalue times that sum. Extract convergent covariances. The rank smoothing already used above upgrades convergence to variation. This gives the required positive limiting density in place of AT251b. At exceptional couplings the traceless result of §1 still uses no diffuse-column hypothesis.

## 6. Discrimination and source checks

The fourth inverse moment is stronger near zero than the inverse first power in [PB210b](bands210b.md), with different hypotheses. The latter covers general local high-rank path families on a compact heat premise. Here (3) comes from Wilson pressure and finite-rank smoothing. Its content is limited to a particular measurement algebra. For example at $\tau=b_j=1$ take energies $E_l=2^{-l}$ with weights $E_l^5/64$, $l\ge1$, and, given $E_l$, three independent momenta each the difference of two uniforms on $[0,E_l]$. Their characteristic functions on the grid are squared sinc functions with nonnegative values summing to $2\pi/E_l$ in one direction. This follows by the Fourier series of the triangular density at zero. Thus the sum in (1) is at most $(2\pi)^3\sum_l E_l/64<16$. Keeping just the first level gives a gapped example. All levels give a gapless one. Changing the fifth power to the fourth makes (2) diverge while the inverse first moment stays finite. These are joint spectral comparisons only. Independent invisible static sectors also escape this test. No totality or interacting continuum identification follows.

Direct comparison with Lluis Eriksson, [Site reflections and the parity chessboard estimate, v1](https://airr.science/papers/ARR-2026-1WB4SZRASM92JBWR/versions/v1/ARR-2026-1WB4SZRASM92JBWR-v1.pdf#page=7), Theorem 12 and proof, p. 7. A regularized product of alternating-pattern factors respects the two doubles because cell reflection changes parity. A maximizing ratio survives both doublings until the alternating word fills the cycle. AT251 §1 uses the positive two-sign instance for its pressure comparison. No claim about general rare slab probabilities is imported from that paper. Compared Arthur Jaffe and Bas Janssens, [Reflection Positive Doubles](https://pure.mpg.de/rest/items/item_3150378/component/file_3150379/content#page=44), IX.1–2, pp. 44–45. Their crossing decomposition pairs half-plaquette indices. Here positivity of the Wilson crossing uses the positive exponential of the quaternion dot product as in AT251. Neither comparison supplies (3) or the cone. Compared [GA30](activation30.md) for its use of one grid in all directions. The present count uses three occupied coordinate values and no power of a common thermal trace. Main and open PR searches for “Wilson rare inverse moments”, “rare Wilson transfer” and “Euclidean inverse fourth moment” returned no matches. [Finite checks](rare252.py) exercise the counting, transfer normalization and spectral thresholds. Same-family only, no independent verification or formal audit.

**Next test.** Bound the surviving pair of rare readings when it is the only pair on its coordinate grid. Estimate its signed pairing relative to the original rare marginal. The three-point argument does not supply this. Keep the full pressure loss, unselected vacuum and interacting match separate.
