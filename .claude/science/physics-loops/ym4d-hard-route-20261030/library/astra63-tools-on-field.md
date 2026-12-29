# What survives integration over the links? (row 2753, end)

*gpt-6.3-astra max, ended 29 December 2026, 18:13 UTC, at its limit of four sessions, with a next step named. Written by the author, NOT CHECKED by another model, Lean drafts not run. Summary, sections 8, 12, 18, 29, 35, 36, 39 to 46, checkpoint and sources. Whole file: library/astra63-tools-on-field-full.md.gz.*

## Current summary

**ARGUED.** Keep the Jaffe–Witten formulation including the ultraviolet identification and axioms. I would separate two questions hidden in “coupling of order one”. At fixed bare coupling, what do arbitrarily large blocks of the actual links reveal about a distant state? Under refinement, which part of that answer survives the normalization of a physical field? A bound uniform in bare coupling can still describe mostly local noise. No money, account or owner action was needed.

**PROVED on paper, at every $\beta\ge1$, including one.** In any ergodic translation-invariant SU(2) Wilson state, average the four $\beta(1-\frac12\operatorname{tr}U_p)$ touching a site in plane $ij$ to get $V_{ij}$. For $d\in\mathbb R^4$ with $\sum d_i=0$ read $\sum_{i<j}(d_i+d_j)V_{ij}$. Observe all three components, summed over the sites of a side-$N$ cube and divided by $N^2$. Given the **entire link half-space up to its starting face**, the mean total variation distance from a centered isotropic Gaussian is at most $C N^{-1/81920}$, (235). The variance is the actual infinite sum of covariances in a unit projection and lies in $[c,C]$. For $k$ cubes in an adjacent grid the corresponding distance to independent Gaussians is at most $C k^{8/3}N^{-1/204800}$, (238). The constants are numerical existence bounds. For mixtures use the component variance. Section 45 further bounds the mutual information of that array with the entire past by $C k^{5/3} N^{-1/819200}$ nats, (242), without losing the rare boundary data. Sections 41–43 use a moment induction on dimensions, reflection of a nonnegative truncated square, then the single-link law. There is no gap or Gaussian approximation among the premises.

**PROVED on paper, energy in all directions.** For almost every $\beta>0$, in every translation-invariant Wilson state, the absolute connected pairs of normalized elementary plaquette energies are summable over all displacements with bound $C(1+\beta^2p''(\beta))$, (198), where $p$ is bulk log partition per site. This has bounded mean on every $[B,2B]$. From $B^{1/4}$ to infinity the absolute tail has a common upper bound of mean $O(B^{-1/10})$, (215). A local motion of the links gives the variance floor (206) and the prediction bound (207) for arbitrary arrays of action blocks given all their walls, with finite torus versions in §38.3. At fixed regular coupling the law of the action sum given a touching half-space obeys (220). The pressure argument does not settle regularity at one. Equations (226), (235), (238) for differences avoid this restriction.

**PROVED on paper, separated pairs at every coupling.** In grid units of the reading size, the curl of an off-diagonal shear family has a full inverse eighth energy moment at low energies, (164)–(165). For the shear itself the inverse sixth moment is finite with weight $(1-|p|_2^2/u^2)^2$, (178). Equations (245)–(246) sum the squared prediction from an entire past half-space for spatially transverse polarizations, allowing a different momentum and a different past test at each scale. These close the angular problem left by §32. For any scalar reading of a box and for the full shear array, (186) identifies the only possible leading pair at powers two and six, respectively. It is a nonincreasing amplitude times $|x|^{-2}$ or its four indicated derivatives, with a summable error over doublings after rescaling. The key quantitative step is (179), continuing a position angle using the true sharp lattice carrier and matching two transfer formulas on integer points. These estimates take infinite volume first.

**Earlier results.** For finite tori see (88) on the exponential moments of rectangle deficits, (113) on local actions, (117) on their exterior prediction and (25) at the strong end. Equations (124)–(125) extend the short-distance estimates in periodic limits. The charged bounds do not control the neutral spectrum.

**FAILED / open.** No cold box, physical gap or estimate on the first surviving separated stress term in physical normalization. Sections 44–45 show that the observed energy of a massless field can pass both the adjacent-array and information bounds. The unscaled separated covariance can be much smaller than this total variation estimate. The new results are handwritten proofs using the cited lattice inputs. No Lean run or independent review. See the [checkpoint](#work-checkpoint) for the open step and the end of this file for the sources.

## 8. Through order-one wall strength, with the bulk coupling unrestricted

Here is a second result, for the neutral response. It does not use the walk count, and in particular does not stop at $17/20$. Use time periods $L\ge3$, any spatial periods $\ge4$ with minimum $N$, and arbitrary nonnegative strengths of the time steps, constant across each step. The spatial plaquettes have the original common coefficient $\beta>0$. A set of selected time steps is initially open, meaning zero mixed coefficients. This base measure is denoted by $\mu_0$. At any one selected step the links to be inserted are indexed by spatial sites.

**PROVED, mean square size in a gauge.** For the spatial field $A$ at *any* time there is a random choice of unit quaternions $g_x$, depending just on that slice and auxiliary randomness, such that for every spatial edge
\[
 \mathbb E_{\mu_0,g}|g_x-A_{xy}g_y|^2\le C\,\epsilon,\qquad
 \epsilon=\min\{1,\ N^{-2}+(1+\log(1+\beta))^4/\beta\}. \tag{20}
\]
The constant is absolute, including for the unmodified Wilson measure. Thus the assertion about the minimum of the sum over any weighted list of links follows by averaging, without any gauge-fixing determinant. No assertion about every gauge representative is meant.

**Step 1, the curvature estimate.** For every spatial $a\times b$ rectangle on a fixed slice, with sides shorter than the corresponding periods,
\[
 \mathbb E |1-A_{\partial(a\times b)}|^2\le 3ab/\beta. \tag{21}
\]
Take a spatial axis for transfer time. In this direction every transfer step is identical, since all the original time-step strengths are spatially homogeneous. The mixed coefficients for this new transfer may depend on which transverse link is used. The argument for (1) and (2) works verbatim, now with these edgewise reference strengths. Lowering just one spatial plaquette strength from $\beta$ and taking the left derivative gives $\mathbb E\operatorname{Re} A_p\ge z'(\beta)/z(\beta)$. The mean of $s=1-\operatorname{Re}u$ for this tilted single link is at most $3/(2\beta)$: the density is proportional to $s^{1/2}e^{-\beta s}$ multiplied by the decreasing function $\sqrt{(2-s)_+}$. The unmultiplied mean follows by integration by parts, and multiplying by a decreasing function lowers the mean by the sign of its covariance with $s$.

For one side fixed, the loop expectation as a function of the other integer length $t$ is convex. Indeed in that transfer direction it is
$\operatorname{Tr}(T^{P-t}V^*T_{xy}^t V)/\operatorname{Tr}T^P$ for period $P$ and the straight spatial transporter $V$. Both transfers are positive, including with varying transverse couplings, by (4) and its index rearrangement with a separate factor for each edge traversed. Expanding in both eigenbases gives a sum of geometric sequences with nonnegative weights. Zero eigenvalues give either zeros or nonnegative endpoint spikes, also convex. The value at zero is one. Thus the deficit at $t$ is at most $t$ times the deficit at one. Apply this in the two spatial directions in turn and use $|1-U|^2=2(1-\operatorname{Re}U)$. This proves (21). The same argument applies on all coordinate planes in the homogeneous four-dimensional problem.

**Step 2, interpolating parallel transports.** A direct spanning tree pays for a thin rectangle for each link, still growing with the length of the tree. Use all dyadic grids simultaneously. Lift the field periodically to $\mathbb Z^3$ temporarily. Write $R=2^K$ with $1\le R\le N/8$, treating bounded small $N$ by increasing $C$. On the $t$-grid, $t=R,R/2,\ldots,1$, use products along straight edges of length $t$. Call a $t$-square bad if its chord distance from 1 exceeds
$\delta=1/[1000(K+1)]$. For each specified square the probability of this event is at most $3t^2/(\beta\delta^2)$ by (21). No independence of bad squares will be needed.

A field $Y_t$ on the grid takes values in a direct sum of copies of the quaternions, acted on by the same transport in each coordinate. Give all $R$-grid vertices distinct orthogonal unit coordinates. From $2t$ to $t$, use multilinear interpolation in the enclosing cube. Thus at a fine vertex use the average of the corners with positive interpolation weight, transported to the vertex by $t$-edges in a fixed axis order. Coordinates already on the coarser grid do not move in that axis. Then at each $t$-vertex within sup distance $8t$ of any bad $t$-square add a new orthogonal unit coordinate, different for every vertex and scale. Use distance to the nearest point of the square. These additions do not erase old coordinates. At all levels the norm is at most $\sqrt{K+1}$ by convexity within each set of new coordinates.

There is also a **deterministic lower bound** $|Y_1(x)|\ge1/16$. For the given $x$, take the finest level $t$ with a bad square within $4t$ of $x$, or $R$ if none. All its ancestors at that level have a fresh unit coordinate there, since they are at most $t$ away. They lie among at most eight enclosing corners, so one receives at least $1/8$ of the interpolation weight. Compare any two interpolation paths from $x$ to this same ancestor. At each finer scale $s<t$, their $s$-ancestors can be joined inside the enclosing $s$-cube by at most three $s$-edges. Collapse a coordinate if $x$ already lies on that grid plane. The two joins at $s,2s$ and the two parent paths between them give a closed word of at most $3+6+3+3=15$ steps of size $s$ inside the enclosing $2s$-cube. All its elementary $s$-squares are good. Sorting the word by coordinate with adjacent interchanges, then cancelling inverse pairs on each axis, costs at most $15^2$ elementary squares. The interchange rectangle stays in the cube because the relative order on each axis is preserved. Each interchange costs at most $\delta$ in chord distance by unitarity. Summing along the ladder of joins, with the initial and final joins empty, gives a discrepancy at most $225K\delta<1/2$. The designated coordinate therefore has norm at least half its weight. This explains why the new coordinates are added locally even on very rare large curvatures.

For the upper energy bound put
\[
 D_t=\sup_{v,i}(\mathbb E |Y_t(v)-A_{v,v+te_i}Y_t(v+te_i)|^2)^{1/2}.
\]
Then
\[
 D_R\le2,\qquad D_t\le \tfrac12 D_{2t}+ C(K+1)t/\sqrt\beta . \tag{22}
\]
For two adjacent $t$-vertices couple the interpolation choices to agree on every transverse coordinate. In the edge direction one vertex is on a coarse plane, and the other chooses its plane or the next one equally. Thus half the averaged weight has the same parent, the other half has adjacent parents. Compare first with transports made consistent along the parent edge. The difference of the averages in $L^2$ costs at most **one half**, by the triangle inequality on the average before squaring. To restore the actual transports each discrepancy is a closed word of length at most $3+1+3+2$ in the common $2t$-cube. Sorting as before and using (21) in $L^2$ costs at most $C\sqrt{K+1}\,t/\sqrt\beta$, including the norm of the input. Finally the probability of adding a unit coordinate at either endpoint is at most $C(K+1)^2t^2/\beta$ by a union over a bounded number of squares. This proves (22). Hence $D_1\le 2/R+C(K+1)^2/\sqrt\beta$.

**Step 3, seams and normalization.** To make this construction periodic for arbitrary side lengths, use a separate orthogonal copy for every patch centred at $c$ on the torus, in the lift about $c$. Multiply it by $\phi_c(x)=(1-\operatorname{dist}_\infty(x,c)/R)_+$ and divide the whole direct sum by $(\sum_c\phi_c(x)^2)^{1/2}$. This denominator is constant by translation and between positive constants times $R^{3/2}$ by counting the half cube. Patches lift consistently across every edge where both weights are positive. On an edge the squared norm of the difference of the normalized weight vectors is at most $C/R^2$ by the Lipschitz bound and support count. The direct sum $Y$ has norm at least $1/16$ and mean squared edge error at most $C[D_1^2+(K+1)/R^2]$. In the last term one can avoid the extra $K+1$: at any fixed vertex, contributions from scale $s<R$ have squared norm at most one and are zero unless one of its at most eight ancestors at that scale received a new coordinate. Hence
\[
 \mathbb E |Y_1(v)|^2\le1+C\sum_{s<R,\ \mathrm{dyadic}} (K+1)^2s^2/\beta
 \le1+C(K+1)^2R^2/\beta .
\]
Use this bound on the term from differentiating the patch weights. The squared edge error is consequently at most $C[R^{-2}+(K+1)^4/\beta]$.

Finally multiply the components of $Y$ on the **right** by independent standard real four-dimensional Gaussian quaternions and sum, using the same Gaussian per component at every site. Normalize this single quaternion at each site to unit length. Conditional on $A$, each sum is isotropic with coordinate variance $|Y(x)|^2$ and the difference across an edge is isotropic with coordinate variance the squared vector error. For two sums $X,Z$ use
$|X/|X|-Z/|Z||\le2|X-Z|/|X|$. To take the squared expectation, regress $X-Z$ on $X$. The linear part has operator norm at most the ratio of their coordinate standard deviations by covariance Cauchy–Schwarz. The residual is independent Gaussian with no larger total variance than that of the difference, and $\mathbb E|X|^{-2}=1/(2|Y(x)|^2)$ by the radial integral in dimension four. This bounds the expected squared difference after normalization by an absolute multiple of the vector error squared. Take $R$ the largest dyadic at most $\min(N/8,\sqrt\beta)$, using the trivial bound when this is below one. This proves (20).


### 8.1 A comparison over the entire interval of strengths

**PROVED.** In any set of the open steps now put arbitrary nonnegative coefficients $b_{te}$, including coefficients varying from bond to bond. Denote the resulting partition function by $Z(\mathbf b)$ and let
\[
 Z_{\rm spin}(b_t)=\int\exp\Big(\sum_{e=xy}b_{te} u_x\cdot u_y\Big)\prod_x d u_x
\]
be the ordinary three-dimensional four-component unit-spin partition function on one spatial slice. Then with the same volume-independent convention on constants,
\[
 0\le\sum_t\log Z_{\rm spin}(b_t)
       -\log\frac{Z(\mathbf b)}{Z(\mathbf 0)}
 \le C\epsilon\sum_{t,e} b_{te} . \tag{23}
\]
There is no hypothesis on whether the spin system orders, nor a restriction to small $b$. Thus the error per spatial bond tends to zero uniformly up to $b=o(\epsilon^{-1})$. It measures the error of a flat-wall approximation to the Wilson free energy, with the field on both sides still integrated in four dimensions.

**Proof.** The upper bound on the partition function follows for each fixed pair of spatial fields from the loop expansion of §6.1: a loop trace is at most four in absolute value, with simultaneous equality at the flat pair. The open spins on different walls are independent before the insertions. For the reverse comparison choose the gauges of (20) on the two sides and change the wall variables by $u_x\mapsto g_x u_x h_x^{-1}$ with $h$ the upper gauge. In the comparison spin law $\mathbb E(u_y u_x^t)=m_e I/4$ by orthogonal invariance, $|m_e|\le1$. Thus the mean of the new mixed face is $m_e\operatorname{Re}(g_x^{-1}A_e g_y)\operatorname{Re}(h_x^{-1}B_e h_y)$ by the real trace identity. The deficit relative to $m_e$ is bounded above by half the sum of the two squared gauge errors, since $1-ab\le(1-a)+(1-b)$ for $a,b\in[-1,1]$. Jensen on the product of the open field, the gauge choice and the independent comparison spin laws gives (23).

**PROVED, relative error and the field itself.** Let $\Delta=C\epsilon\sum b_{te}$. The law of the exterior (all links except the inserted time links) has density at most $e^\Delta$ relative to its open law, by the pointwise upper bound and the lower bound in (23). For the full field, keep the auxiliary gauges, and express the formerly open links in their chosen frames. Let $P$ be the open exterior with these gauges and independent comparison spins, $Q'$ the actual inserted field in those frames, with the same conditional gauge choices. Then $D(P\|Q')\le\Delta$ by exactly the preceding mean-deficit calculation and the upper partition bound. Consequently $\|P-Q'\|_{\rm TV}\le\sqrt{\Delta/2}$. For completeness, projecting onto the event attaining total variation decreases entropy by Jensen on each part. Binary entropy relative to a fixed success probability has second derivative $1/[p(1-p)]\ge4$ in the first argument and vanishes to second order at equality, yielding the stated inequality. Forgetting the gauges and mapping back to raw links cannot enlarge this discrepancy. This controls the whole law for a patch or several patches of total strength $o(1/\epsilon)$, with no restriction on how large the rest of the lattice is.

**PROVED, actual time-like plaquette response.** Use a single spatially homogeneous wall $b$ with $M=3|\Lambda_{\rm space}|$ mixed faces. Write $f_L(b)=M^{-1}\log[Z_L(b)/Z_L(0)]$, $f_*(b)=M^{-1}\log Z_{\rm spin}(b)$ and $u_L(b)$ for the mean over these faces of $1-\operatorname{Re}U_p$. For every $B>0$,
\[
 \int_0^B |u_{2L}(b)-u_L(b)|\,db\ \le C B\sqrt{\epsilon}. \tag{24}
\]
Indeed $f'_L=1-u_L$ and both convex functions have slopes between $-1$ and 1. On $[0,B]$ their difference is at most $C B\epsilon$ by (23). At $s$ at least $h$ from the endpoints bound $f'_L(s)$ by the two secants of span $h$, change to $f_*$ with cost $2CB\epsilon/h$, and bracket by $f_*'(s\pm h)$. The integral of the gap of the brackets is at most $4h$ by translation and the slope bound. The ends cost at most $4h$. Choose $h=B\sqrt\epsilon$ for $\epsilon\le1/4$ and use the trivial bound otherwise. Apply this on both volumes. This bounds the **absolute** difference through the transition region, even if the two derivative curves are not ordered. In a spatial cube each face has the indicated mean by symmetry. The same argument compares two arbitrary exteriors allowed in (20).

**Scale of the loss, PROVED.** In the one-wall normalization $p_L(b)=2\log Z_L(b)-\log Z_{2L}(b,b)$ the double has two equally spaced modified walls. At zero it splits into two independent pieces so $p_L(0)=0$. In (23) the two copies of $\log Z_{\rm spin}$ cancel and $|p_L(b)|\le C M b\epsilon$. In (24) the same estimate on the integral of the absolute difference holds when $u_{2L}$ uses the two opposite walls, by dividing the double free energy by $2M$. Neither bound removes $M$. In particular for cubic spatial width $N$ and $\beta$ proportional to $\log N$, (24) goes to zero per face but the bound after multiplication by $M$ grows. This is the line where the conclusion about the pressure fails. A uniform per-face estimate of the same form could hold in the presence of a separate gapless sector.


## 12. Limits and checks against gapless alternatives

**FAILED at the isotropic coupling one.** There is a simple exact obstruction to using the *same prices* further. At $\beta=1$, $z<1.132$ by bounding its series as in §5.1, hence $z^3<1.5$ and $z^6<2.11$. In (9) keep the first three coefficients $1,3/4,17/64$ for $w_1$ and the first for $w_2$. This gives
\[
 w_1^2\ge\frac{1/4}{z^6}\left(\frac14+\frac{3/4}9+\frac{17/64}{16}\right)>.04,
 \qquad w_2\ge1/(24z^3)> .027.
\]
Every admissible $H$ in (10) is at least $w_1$, and $B\ge w_1+4Hw_2>.221$. Thus $\rho B>1$ with (13)'s $\rho$, even before a finite-time loss. The positive cost of repeated short excursions is already present in these terms. This does not show divergence of the exact operator sum or loss of confinement. A smaller constant in a final geometric tail estimate cannot repair this product.

**FAILED as a source of neutral decay.** Suppressing a large *individual* loop does not suppress transmission by products of small loops. The simplest failure of treating the expansion as a probability on multiple successive steps can be seen without a limit theorem. Take independent Haar $X,Y$, the ordinary fundamental characters $a=\operatorname{Tr}(XY)$, $b=\operatorname{Tr}(XY^{-1})$, $c=\operatorname{Tr}X\operatorname{Tr}Y$. Quaternion multiplication gives $c=a+b$. Each has second moment one by the coordinate variance $1/4$ and Haar invariance. Thus the cyclic product of overlaps is $(-1/2)(1/2)(1/2)=-1/8$. This is the sign example from the local 27 December scan, §11. It is why (6) and (32) use one marked operator or a trace power before taking norms. No assertion about a positive law of entire four-dimensional histories was used. At the other extreme (30) is a quantitative obstruction in the real Wilson measure with the exact exterior. Its loss persists after the time separation tends to infinity.

**ARGUED, items 82 and 83 of the brief.** The cell-sign construction in 2732 §4.9 hides an interaction from planar loops. Even without invoking the critical exponents asserted there, the algebraic reason is that the product of fair signs is invisible if a factor remains free in each block. A plane that misses one such cell in every block cannot see the reweighting. Thus the *conclusion* (25) is not a discriminator against such an extra sector. Our proof uses much more than its conclusion: the actual common one-step convolution in (1), conditional independence at alternating times in (6), and the four-link plaquette pairing in (18). A long-range product of cell signs does not have these conditional kernels. The scalar-improvement example in 2744 §14.1 concerns equality of stress two-point tables. There is no use of such a table here. In particular none of these bounds is a conclusion about a stress sign.

**PROVED, independent logical check.** Tensor the transfer matrix with an independent positive diagonal matrix with eigenvalues $1,e^{-1/N}$. This leaves normalized Wilson expectations and twist ratios unchanged. It multiplies both charged and vacuum operator norms by the same factor. But the normalized spectrum of the enlarged system contains $e^{-1/N}$ and its log trace reading acquires $2\log(1+e^{-L/N})-\log(1+e^{-2L/N})$. This is a gapless sequence at fixed lattice units. It is not a one-field Wilson counterexample. It confirms why neither a charged estimate nor a bound on a pressure *per spatial bond* establishes a neutral gap. In particular the rank-one property of a fully open step used in §10 does not pass to this tensor product.

**PROVED, the trace inequality used here.** For clarity, the trace Hölder step follows in finite dimension by taking exterior powers of a product: the product of its first $k$ singular values is at most the product of the corresponding first $k$ for each factor, by submultiplicativity of operator norm. Taking logs gives the partial-sum inequalities for decreasing lists. Consequently sums of $(x-c)_+$ obey the same order for every $c$ (maximize the initial sum minus $kc$). Integrating against $e^c\,dc$ gives the inequality for sums of exponentials, with zeros by continuity. This bounds the trace norm by the sum of the entrywise products of singular values. Apply ordinary Hölder to that sum and bound the absolute trace by the trace norm. Truncating singular decompositions passes the inequality to finite Schatten exponents by the resulting multilinear Cauchy bound, using the operator norm for bounded factors. These are the only trace product inequalities needed.

## 18. What the new estimates can distinguish

**PROVED, an independent control on the exponent in (66).** The full power $d$ can be attained in a family of positive transfers. Take a centered scalar Gaussian on a periodic grid with covariance
\[
             \prod_i c_{N_i}(x_i),\qquad
 c_P(j)=\frac{a^j+a^{P-j}}{1-a^P},\quad
                0\le j\le P,\qquad a=e^{-1/T},\ T\ge2 .
\]
This is positive definite by periodizing $a^{|j|}$, whose Fourier series is $(1-a^2)/(1-2a\cos p+a^2)$. For any one time direction the precision is the tensor product of the tridiagonal periodic inverse in that direction with the positive transverse inverse. Its transfer kernel has a positive cross term in the exponent, a constant times the transverse inverse pairing, and independent Gaussian multipliers at the ends. Positivity follows by expanding the exponential of the pairing in tensor powers. The diagonal is integrable since $1+a^2>2a$. Thus there is genuine transfer positivity in each axis.

Apply a forward difference in each axis of $I$ to the scalar and normalize to variance one. This is a cell reading odd in all the required axes. In each such axis the normalized covariance factor for $1\le j<P$ is
\[
          \frac{2c_P(j)-c_P(j-1)-c_P(j+1)}
                    {2(c_P(0)-c_P(1))}
       =-\frac{(1-a)(a^{j-1}+a^{P-j-1})}{2(1-a^{P-1})}.
\]
Take $T$ dyadic, all periods at least $4T$, all odd-axis separations $T$ and the others zero. The magnitude is at least $c_d T^{-d}$ by multiplication. The example can be truncated in $L^2$ if bounded readings are desired. Thus an extra power uniform over models cannot follow just from the separate power-sum profiles. The example is a scalar field, with no Wilson convolution. In particular it supplies no counterexample to a stronger estimate for Wilson's measure.

**PROVED, implications for the spatial volume.** On cubes $M=3N^3$, $L$ comparable to $N$, with $\beta$ of order $\log N$, (47) tends to zero for
\[
           b=o\big(N^{-3/4}\beta^{3/5}/\sqrt{\log(2+\beta)}\big).
\]
At fixed $0<b<2/3$ even an exact evaluation of the upper bound $\mathbb E D_*$ of (49) would give a number tending to infinity by (59). Inequality (36) is compatible with this failure. For example the elementary identity for unconditioned covariances adds $\operatorname{Cov}(\mathbb E[F\mid\mathcal B],\mathbb E[G\mid\mathcal B])$ to the averaged conditional covariance. There is no small prefactor on this omitted term. Reflection eliminates it in (37), where the allowed thickness is microscopic. Neither the $n$ of (62) nor the $h$ of (36) remains a positive physical length on that trajectory.

**ARGUED, against items 82 and 83.** The proof of (66) uses oddness and the exact local time step in *each* selected orientation. Cell-plane positivity alone can still give that argument on a subgrid. A bounded-density modification can substantially change (41) or introduce forces from far outside in (56). The estimates using the original Wilson derivatives cannot simply be inherited in those models. On the other hand, the local conclusions of (48) and (62) within slabs can be shared by a theory that changes the law of separated slabs jointly. The mixed fourth derivative in (60) is an interaction of the actual two boundary arrays. It can distinguish a weak local coupling but is present even when the true pressure vanishes in the long-time limit. The issue with two-point data in item 83 has not been resolved by a shear sign argument. None of these controls counts as evidence for a physical gap.

## 29. Three shears together, at every coupling and all energies

**PROVED on paper.** There is an all-distance gain in the original infinite-volume theory. It uses a full family of shears, with a common orientation convention. In particular take the site-centered $O^{ij}$ of §§17 and 21, summing over abutting cells. More generally take any real square-integrable family $O^{ij}=O^{ji}$, $0\le i<j\le3$, in the box of §21, permuted by the axes, with coordinate signs odd in $i,j$ and even in the other two. Translations and all mirror and carrier inputs are exactly as in §21. Use the grid of spacing $m$ there, with no restriction on the size of the reading. Define
\[
 G_{UV}(x)=\langle U\,\tau_{mx}V\rangle,\qquad
 P=\max_{U,j}|G_{UU}(e_j)|
\]
where $U$ ranges over the six shears. For **any** transfer direction, called 0 after relabeling, put
\[
 H^{UV}_n(p)=\epsilon_0(U)\sum_{w\in\mathbb Z^3}
             e^{ip\cdot w}G_{UV}(n,w),\qquad n\ge1.
\]
Here and below linear combinations with the same sign are allowed in a row. Each self entry is nonnegative, with joint measure $\nu_U$ as in (80), using the corresponding Fourier sign convention. We have
\[
 \boxed{\displaystyle
   \sup_p\sum_{n\ge1} n^2 H^{UU}_n(p)\le C P,\qquad
   \int_{|p|_\infty\le c(1-a)}
                  (1-a)^{-6}\,d\nu_U(a,p)\le C P .}             \tag{136}
\]
Both $c>0$ and $C$ are numerical. The first bound includes **even** time for a shear, for example $O^{12}$ in direction 0, which is outside (120). The second integrates energy bands at their own momentum widths. On this portion of the spectrum the upper bound of order $s^6$ per band from (85) can be summed after division by $s^6$. The estimate permits arbitrarily small energies. Its restricted angle matters.

### 29.1 Two signs of the same mixed moment

**PROVED.** Use $A=O^{01}, B=O^{02}, C_*=O^{12}$ and $W=A+B$. Here $C_*$ denotes a reading, and numerical constants below are written $C$. For $x\ne0$ we have $|G_{UV}(x)|\le C P |x|_\infty^{-6}$ by (79), with distance one covered by reflected Cauchy–Schwarz. Thus all the spatial sums above converge absolutely. The matrices $H_n(p)$ are positive semidefinite for every $p$, as are $(1-\mathsf T)^j H_n(p)$ for any integer $j\ge0$, where $\mathsf T$ advances $n$ by one. Indeed by (80) the spectral multiplier is $a^{n-1}(1-a)^j$ on the matrix of reflected vectors. The spatial transforms are continuous, so positivity extends from almost everywhere. For any odd time among the two indices of a shear,
\[
        \sup_p\sum_{n\ge1} n^2 H_n^{UU}(p)\le C P
\]
by (120), the geometric sum and continuity of partial sums.

Fix an integer $M\ge2$. Let $S$ be the sum at $p=0$ through $M$ for $C_*$ in time 0, and $b$ that for $A$ in time 0. By symmetry these are common to the even and odd placements, respectively. We know $0\le b\le C P$. Write
\[
 D=\tfrac12\sum_{0<|x|_\infty\le M} x_1 x_2 G_{AB}(x),
 \qquad h=w_1+w_2 .
\]
The following relations are uniform in $M$:
\[
 \begin{split}
  \tfrac12\sum_{n=1}^M\sum_w h^2 G_{WW}(n,w)&=S-b+2D+O(P),\\
  \sum_{n=1}^M n\sum_w h G_{W C_*}(n,w)&=2D+O(P),\\
  \sum_{n=1}^M\sum_w h^2 G_{C_* C_*}(n,w)&=-2b+O(P),\\
                           S-b+2D&\le C P.                      \tag{137}
 \end{split}
\]
For the first three identities replace the half slab by half the symmetric cube using reflection in 0. The plane at zero costs $O(P)$ since the quadratic weight times the sixth power is summable in three dimensions. The part $|w|_\infty>M$ omitted from the slab costs at most $C P M\sum_{l>M} l^{-2}$. Conversely a half cube moment in one coordinate can be replaced by the slab in that coordinate at the same cost. Therefore the half cube diagonal moments of $G_{AA}$ in directions 1 and 2 are $-b$ and $S$ to this accuracy, with the values exchanged for $B$. The two diagonal moments for $C_*$ are both $-b$. Coordinate signs kill the other self terms. The cross moment of $G_{BA}$ equals that of $G_{AB}$ by reversal. For $G_{A C_*}$ and $G_{B C_*}$ the surviving coordinate products are respectively $x_0 x_2$ and $x_0 x_1$. By permuting axes both half cube sums equal $D$. This proves the identities, including the sign of both cross terms. An antisymmetric two-form would not have that property.

For the inequality take the reflection with normal $e_1+e_2$. Its sign on $W$ is negative. At fixed even height $x_1+x_2=2l$, $l\ge1$, summing $G_{WW}$ over the three tangent coordinates gives a nonpositive number. Indeed separate the centers by $l(e_1+e_2)$ and take the zero transverse frequency of the reflected positive measure, as in (80), using absolute summability. Heights $-2l$ give the same sum. To replace the full cube sum of $(x_1+x_2)^2G_{WW}$ by the sum over $|x_1+x_2|\le 2M$ costs $O(P)$ by the same slab tail bound, or by counting at most $C M r^3$ sites at radii $[r,2r)$ for dyadic $r\ge M$. In this slab the odd heights can be paired to adjacent even heights toward zero, shifting by one in coordinate 1. The mismatch at either extreme costs $O(P)$, as do bounded radii. At large radius $r$ the pointwise cost of the change is $C P r^{-5}$ including the weight. Indeed a unit first difference of $G$ costs $C P r^{-7}$ by the transfer in a largest coordinate, as proved just below. This is summable over four dimensions. The height zero term has zero weight. It follows that the weighted cube sum is bounded above by $C P$. By the first identity it is $4(S-b+2D)+O(P)$. This proves (137).

### 29.2 Difference bounds and why a first Taylor estimate loses scales

**PROVED.** Put $\Delta=1-\mathsf T$ on the time variable of $G$. Uniformly for $j\ge0$, $n\ge1$ and $r=|w|_\infty$,
\[
  |\Delta^j G_{UV}(n,w)|
       \le C^{j+1} j! P (n+r+j)^{-6-j}.                         \tag{138}
\]
For $n\ge r,j$ use the normal transfer, saving half the steps to apply (79) to both self entries. The other half bounds $(1-a)^j a^{\lfloor(n-1)/2\rfloor}$ by $C^j j! n^{-j}$ by the exponential series, treating bounded $n$ directly. For $r\ge n,j$ use the transfer in a largest spatial direction. The multiplier in the transverse time angle $\eta$ has modulus $|1-e^{i\eta}|^j\le(-\log a/\kappa)^j$ by the carrier in grid units. Reserve half the transfer and proceed as before. For $j$ largest, expand the difference with total coefficient $2^j$ and use $j!\ge(j/e)^j$, increasing $C$ to cover polynomial factors. The argument for a single difference anywhere away from zero works with either orientation of the largest coordinate and with zero transverse offsets as well.

For $\ell\ge3$, put $j=\ell-3$. If $G(-n,w)=(-1)^\ell G(n,w)$ then
\[
       \sum_w |w|_\infty^\ell |\Delta^j G(n,w)|
                                  \le C^{\ell+1}\ell! P .       \tag{139}
\]
Up to $r\le 2(n+j)$ use (138) and count sites. Beyond it the crude sum would be logarithmic. Reflect the difference about time zero. The difference starting at $-n-j$ equals the negative of the one starting at $n$, since $(-1)^{\ell+j}=-1$. Telescope between them using $2n+j$ differences of order $j+1$, each bounded by $C^{j+2}(j+1)!P r^{-7-j}$ using the spatial transfer. This gives a summable tail bounded by the right side. The parity condition is automatic for nonzero Taylor contributions below, by simultaneous reversal of all axes. In particular it holds for even orders on self pairs and odd orders on $W,C_*$.

**FAILED short calculation.** Testing positivity on $W,C_*$ at spatial frequency $(u/n,u/n,0)$ with coefficients $(1/u,i)$ would produce the moments in (137) to second order. The constant term for $W$ has bounded time sum by the odd estimate, at cost $C P/u^2$. But Taylor remainders estimated using only the sixth power can cost $C P u$ on *each* octave after this division. Taking $u$ small at a fixed number of scales does not prove (136). We keep the same positivity with a high time difference. The order will grow, without changing the measured field or the constant in (136).

### 29.3 A positive average with uniform Taylor error

**PROVED.** For $k\ge32$ even set $L=k/2$. Choose a fixed nonnegative smooth probability density $\chi$ compactly supported in $(1,2)$ and write $\mathbb E_s$ for averaging $s=v/(kM)$ with $v$ of density $\chi$. For a vector $\xi\in\mathbb R^3$ define the matrix
\[
 \mathcal B(\xi)=\mathbb E_s\int_0^\infty
     \frac{t^{k+2} e^{-st}}{(k+2)!}\,
     e^{-t}\sum_{n\ge0}\frac{t^n}{n!}
           (\Delta^k H_{n+1})(k\xi/t)\,dt .                    \tag{140}
\]
Only the time sequence is differenced, before evaluating the frequency. The matrix is positive by §29.1. Its spectral multiplier at fixed momentum before the substitution is $(1-a)^k e^{-t(1-a)}$. No continuum time assumption is involved.

Here is the expansion needed for entries $U,V$, with $\epsilon=\epsilon_0(U)$:
\[
 \begin{split}
 \mathcal B^{UV}(\xi)={}&
 \epsilon\sum_{\ell=0}^2
    \frac{i^\ell k^\ell(k+2-\ell)!}{\ell!(k+2)!}
    \sum_{n=1}^M \frac{n^{2-\ell}}{(2-\ell)!}
                  \sum_w(\xi\cdot w)^\ell G_{UV}(n,w)
                    +O(P).                                    \tag{141}
 \end{split}
\]
It holds for $|\xi|_\infty\le u_*$ with a numerical $u_*>0$ and all sufficiently large even $k$ for each $M$. Both the error and $u_*$ are independent of $M,k$. In applying the formula one may use any fixed linear combinations of the entries indicated in §29.1. We prove it in detail.

**The remainder after $L-1$ terms.** In (138) average $n+1$ with the Poisson weights in (140). The resulting bound is $C^{k+1} k! P(t+r+k)^{-6-k}$. For $n\ge t/2$ this is immediate. Otherwise the total probability is at most $e^{-c t}$ by applying Markov's inequality to $e^{-n}$, and
$e^{-c t}(1+t/k)^{6+k}\le C^{k+1}$ by maximizing in $t/k$. Taylor's integral remainder for the phase is bounded by $(3k|\xi|_\infty r/t)^L/L!$. Summing the absolute spatial weights costs at most $C^{k+1} k!P(t+k)^{L-3-k}$ before the factor $(3k|\xi|_\infty/t)^L/L!$, by splitting at $r=t+k$ and counting shells. The time integral left after constants is at most
\[
    \int_0^\infty e^{-t/(kM)}
        \frac{t^{k+2-L}}{(t+k)^{k+3-L}}dt\le C(1+\log M).
\]
Since $k^L/L!\le (2e)^L$, the error is bounded by
$C P(C\sqrt{|\xi|_\infty})^k(1+\log M)$. Choose $u_*$ small and $k$ large as stated. The fixed lower orders are absolutely integrable at both ends by the same bound with the corresponding power.

**Computing one Taylor coefficient.** Put $z=1-\mathsf T$, $h_\ell=k+3-\ell$ and
\[
      g_\ell(z)=\mathbb E_s\left(\frac{z}{z+s}\right)^{h_\ell}.
\]
For $0\le\ell<L$, the $\ell$-th term of (140) equals
\[
 \frac{\epsilon i^\ell k^\ell(k+2-\ell)!}{\ell!(k+2)!}
        \sum_w (\xi\cdot w)^\ell
            [z^{\ell-3}g_\ell(z)G_{UV}(\cdot,w)](1).           \tag{142}
\]
Indeed integrate the Poisson expansion first for a fixed $w$, using
$\int_0^\infty t^d e^{-bt}dt=d!/b^{d+1}$. The power series of the operator is the one in $\mathsf T$ around zero. For each $s>0$ this computation gives $(1-\mathsf T)^k/(1+s-\mathsf T)^{h_\ell}$, analytic past the closed disk. Absolute convergence for each fixed $w$ follows by the exponential damping. Spatial summability of the resulting expressions will also follow from the next estimates.

**Bounds on the time weights.** Uniformly for $0\le\ell<L$ and $\operatorname{Re}z\ge0$, $z\ne0$,
\[
 \begin{split}
   |g_\ell(z)-1|&\le C\min(1,(M|z|)^{-1}),\\
   |z^d g_\ell^{(d)}(z)|&\le C\min(1,(M|z|)^6),
                                                \quad d=0,1,2 . \tag{143}
 \end{split}
\]
The first uses $|z/(z+s)|\le1$ and telescoping its power. For the second, $z\partial_z$ on the ratio power equals $-v\partial_v$. Integrate by parts in $v$ to move up to two such derivatives onto the fixed density and factors of $v$, with uniformly bounded resulting densities. This gives the bound by a constant. For the small-$z$ estimate use six more integrations by parts, writing the power as the sixth $v$ derivative of the power with exponent $h_\ell-6$ times
$(kMz)^6/\prod_{j=1}^6(h_\ell-j)$. This factor is bounded by $C(M|z|)^6$ since $h_\ell>k/2$. Compact support kills the boundary terms. This proves (143).

In the series $g_\ell(1-\mathsf T)=\sum_{n\ge0}c_n\mathsf T^n$ one has $\sum |c_n|\le C$. Indeed on the circle $\mathsf T=e^{i\omega}$ the first bound in (143) gives $\|g_\ell-1\|_2\le C/\sqrt M$. Use Parseval and Cauchy–Schwarz through $M$. Beyond $M$ integrate by parts twice. The integral of the absolute second angular derivative is $\le C M$ by (143), splitting the integral at $|\omega|=1/M$, so $|c_n|\le C M/n^2$ there. For $\ell\ge3$ we can therefore apply (139) after commuting $z^{\ell-3}$ with this series. The absolute contribution in (142) is at most $C P(C|\xi|_\infty)^\ell$, since $k^\ell(k+2-\ell)!/(k+2)!\le 2^\ell$. Incompatible parity terms vanish by spatial reversal. Decrease $u_*$ if necessary and sum these costs.

For $\ell\le2$ put $b'=3-\ell$ and let $b_n$ be the coefficients of $z^{-b'}g_\ell(z)$ in $\mathsf T$. For $0\le n<M$,
\[
   \left|b_n-\binom{n+b'-1}{b'-1}\right|
                         \le C (n+1)^{b'}/M .
\]
Use Cauchy's coefficient formula on $|\mathsf T|=e^{-1/(n+1)}$ and the first bound of (143). The angular integral of $|1-\mathsf T|^{-b'-1}$ is bounded by $C(n+1)^{b'}$ by comparison with $(1/(n+1)+|\omega|)^{-b'-1}$. For $n\ge M$ the same two angular integrations by parts as above give $|b_n|\le C M^{b'+1}/n^2$, using (143) with the extra power $z^{-b'}$. On the other hand
\[
   \sum_w |w|_\infty^\ell |G_{UV}(n+1,w)|
                                    \le C P(n+1)^{-b'}
\]
by the sixth power. Thus removing the tail, making the binomial replacement, and replacing that binomial by $(n+1)^{b'-1}/(b'-1)!$ cost $O(P)$ in all, using equality in the last replacement when $b'=1$. This proves (141). The smooth average over $s$ was used to keep the time weights bounded independently of the difference order.

### 29.4 Closing the even-direction estimate

**PROVED.** In (141) take $\xi=(u,u,0)$ with fixed $0<u\le u_*$. Use the two entries $W,C_*$ and set $c_1=k/(k+2)$, $c_2=k^2/((k+2)(k+1))$. By (137) and the odd estimate on $A,B$,
\[
 \begin{split}
   \mathcal B^{WW}(\xi)&\le c_2 u^2(S-b+2D)+O(P),\\
   \mathcal B^{W C_*}(\xi)&=-2i c_1 u D+O(P),\\
   \mathcal B^{C_* C_*}(\xi)&=S/2+O(P).
 \end{split}
\]
For the first constant term use $H^{WW}_n(0)\le 2H^{AA}_n(0)+2H^{BB}_n(0)$ by positivity. In the second term the sign is from the negative time reflection on $W$. The spatial quadratic term in the last entry is bounded since both axes are odd for $C_*$. Test the positive matrix on the column $(1/u,i)$. It follows that
\[
   0\le c_2(S-b+2D)+4c_1D+S/2+C_u P
                   \le (1/2-2c_1)S+C'_u P.
\]
Since $k\ge32$, this proves $S\le C P$ independently of $M$. This step used the cross terms of three different shears. The diagonal bound on $W$ alone would have allowed $D=-S/2$ with unbounded $S$.

For general $p$ write $\rho=|p|_\infty$. Through $n\le1/\rho$, the difference of $H_n^{C_* C_*}(p)$ from its value at zero costs at most $C P\rho^2/n$ by the spatial second moment of the absolute sixth-power bound and cosine symmetry. Summing with $n^2$ costs $C P$. Beyond that range, the carrier in (80) and the spatially summed sixth power give $H_n(p)\le C P n^{-3}e^{-c n\rho}$ by reserving half the steps, first almost everywhere, then everywhere by continuity. Bounded initial indices cost $C P$ as well. This proves the first estimate of (136). In particular the inverse third moment in (120) holds in every transfer direction for the shear family by summing the geometric series.

### 29.5 A finite inverse sixth moment in part of the spectrum

**PROVED.** For any of the six self entries, every half cube second moment in any one coordinate now costs $C P$ by the first estimate of (136) at zero and the slab comparison in (137). Mixed coordinate moments vanish by the coordinate signs. Thus (141) gives
\[
           0\le\mathcal B^{UU}(\xi)\le C P
                          \quad\text{for }|\xi|_\infty\le u_* .  \tag{144}
\]
Integrate in $\xi$ over this cube. Use unnormalized Lebesgue measure there and normalized spatial frequency measure for (80). The spectral measure disintegrates against the latter by §21.2. Keeping only the principal frequency branch of $p=k\xi/t$ gives a lower bound, by positivity, of a numerical constant times
\[
  \int d\nu_U(a,p)\ \mathbb E_s\int_0^\infty
     \frac{t^{k+5} (1-a)^k e^{-t(1-a+s)}}{k^3(k+2)!}
              \mathbf1_{\{|p|_\infty\le u_* k/t\}}\,dt .
\]
Here the three extra powers of $t/k$ are the Jacobian. Put $D_0=1-a$. For $D_0\ge M^{-1}$ and $|p|_\infty\le u_*D_0/2$ keep only $k/2\le tD_0\le2k$. Then $e^{-st}\ge e^{-4}$. After the substitution $y=tD_0$ the remaining integral is bounded below by $c D_0^{-6}$. Indeed $(k+5)!/[k^3(k+2)!]\ge1$ and a fixed fraction of the probability density $y^{k+5}e^{-y}/(k+5)!$ lies in that interval for all sufficiently large $k$, by its mean and variance $k+6$ and Chebyshev's inequality. We are free to increase $k$ for each $M$. Apply (144) and send $M$ to infinity by monotone convergence. There is no $D_0=0$ atom. This proves (136).

**PROVED, combining with the Wilson estimates.** In the original unit translation spectrum of the site-centered shear with support radius one, use the reflected vector shifted by one unit, with measure $d\mu_U(E,p)$ and time axis arbitrary. For even $m\ge2$ one obtains
\[
    \int_{\substack{0<E\le1/m\\ |p|_\infty\le c' E}}
                     E^{-6}\,d\mu_U(E,p)\le C m^6 P(m).         \tag{145}
\]
Indeed use the pushforward in (121) and $mE/2\le1-e^{-mE}\le mE$ in that interval, retaining only the principal branch. There is no Jacobian factor when integrating the measure itself. In infinite-volume periodic limits take $m$ of order $\sqrt R$ from §28, so the right side is $C_\alpha/R$. At bare coupling one take $m=2$. Both estimates sum over **all** lower energy bands within the stated angle. For example a spectral law giving each such band of size $s$ mass at least a fixed multiple of $s^6$ is ruled out. The same power without summability had allowed it.

**FAILED extension to the whole carrier.** The Taylor remainder after (141) has the factor $(C\sqrt{|\xi|_\infty})^k$. It permits a small fixed fraction of the energy in each transverse momentum. The Gaussian second-difference family of §21.5, taken with the two indicated differences for every $i,j$, obeys the shear hypotheses. Its small-momentum spectrum has $E/|p|_2\to1$. On annuli with two momenta comparable to $E$ its mass is of order $E^6$ per octave by the integral in §21.5. Consequently extending (145) to all directions of the carrier for the shear is false under these reflection assumptions. The curl of that family, with differences using the same stencil, vanishes. The treatment of a nonzero curl close to this cone remains open.

## 35. What can remain in position space

**PROVED on paper.** Use Euclidean radius in grid units. There are two versions.

* **Scalar.** Take any real $L^2$ reading $A$ on the links of the box of §21, invariant under signed permutations about its center. Subtract its invariant plateau, writing $F(x)=\langle A\tau_{mx} A\rangle-\|\mathbb E(A\mid\mathcal I)\|_2^2$, where $\mathcal I$ is the field of translation-invariant events. Put $P=\max_j F(e_j)$. Here $h=2$ and $Q(x)=|x|^{-2}$.
* **Shear.** Use the family and $P$ of §29. For $I=ij$, $J=kl$ let $F_{IJ}=G_{O^{ij}O^{kl}}$, $h=6$ and
\[
        Q_{IJ}(x)=\partial_i\partial_j\partial_k\partial_l |x|^{-2}
                                                               \tag{185}
\]
with ordinary derivatives. Use the maximum entry norm on arrays.

There is a **nonnegative nonincreasing** function $a(R)\le C P$, the same for all entries, such that
\[
 \boxed{\displaystyle
    \sum_{L=8,16,32,\ldots} L^h
       \sup_{\substack{x\in\mathbb Z^4\\L\le |x|\le 2L}}
                    |F(x)-a(L)Q(x)| \le C P .}                  \tag{186}
\]
Thus $a_\infty=\lim_{R\to\infty}a(R)$ exists and $F(x)=a_\infty Q(x)+o(|x|^{-h})$ uniformly in direction for each field. The summable error in (186) uses the **running** coefficient. We do not assert summability after replacing it by its limit. In particular a persistent response of borderline order has a specific angular shape even for gauge-invariant products of arbitrarily many links with the stated symmetries. No assumption of a scaling limit, isolated pole or general rotational covariance is needed.

### 35.1 The scalar estimate needed first

**PROVED.** Subtracting the plateau removes precisely the zero-energy projection by [PH1, Lemma 3](record/library/ph1.md#L152). The remaining positive transfer measure of the shifted vector has mass at most $P$. The proof of (82) applies directly. Its frequency filter vanishes at zero and has zero mean, and the nonzero transverse displacements are evaluated in another transfer with the same plateau removed. Thus $(1-\lambda)d\nu$ has momentum density bounded by $C P$. For $0<v\le1$, on $v/2<u=-\log\lambda\le v$ the carrier gives transverse volume at most $C v^3$ and the filter weight is at least $c v$. Summing the bands gives $\nu\{0<u\le v\}\le C P v^2$. Use the transfer in a largest coordinate to get (166) with $h=2$, $P_0=C P$. This is the argument of PH1 Lemmas 4–5 with the grid filter and the smaller norm. Ergodicity is unnecessary.

For $Z=\Delta_g A$,
\[
                   \sum_{n\ge5}n^5 D_{Z,j}(n)\le C P .          \tag{187}
\]
Indeed $D_Z$ obeys a preliminary sixth power from the four differences as in (177). Failure of (187) gives a nonzero homogeneous kernel of degree $-6$ by §33.2. It is invariant under signed permutations. The projection argument (181) with $r^2 F$ replaces the two factors of §34.2 by $-l(l+2)$ and $8-l(l+2)$. Thus degrees zero and two are absent. Inequality (179) holds with prefactor $R^2$ and mode four for the scalar. In the proof the real-axis measure costs $(R e^{-v})^{-2}$ by the band bound above, so the complex growth is $e^{2v}$ and the same $e^{-2T}$ remains. Compare the plateau-subtracted values on the grid. Hence mode four is absent in every coordinate plane by (181). Inverting as in §33.3 starts at $(s_+)^{1+l/2}$, so only degree four can survive, as a delta measure. An invariant quartic is a linear combination of $\sum z_i^4$ and $(\sum z_i^2)^2$. Testing at $(1,i_{\mathbb C},0,0)$ as in §34.4 kills the first coefficient. The second term cannot be a nonzero harmonic. This contradicts normalization and proves (187).

### 35.2 From the fourth differences to the surviving degrees

**PROVED.** Every fixed-order lattice difference of order $k$ of either pair at large distance $R$ costs $C_k P R^{-h-k}$. Indeed use a largest coordinate, start the normal shifts at the nearest end and use the carrier for each tangential multiplier. Keep a fixed fraction of the transfer for the axial bounds and use Cauchy–Schwarz for unequal readings. For $\Delta_g^2 F$, the pair of the $Z$'s, the same argument gives
\[
  \sum_{L\ {\rm dyadic},\ L\ge L_0}
         L^{h+4+k}\sup_{L\le|x|\le2L}
                   |\nabla_g^k\Delta_g^2 F(x)|\le C_k P ,       \tag{188}
\]
where $\nabla_g^k$ is any product of $k$ unit differences. Use $C_k L^{-k}$ times the largest signed axial self pair of the $Z$'s at $\lfloor L/8\rfloor$. Apply (177) or (187) and monotonicity on preceding intervals. Take a sufficiently large fixed $L_0$ for the finite orders used below. Smaller distances in (186) cost $C P$.

Extend the pairs smoothly to $\mathbb R^4$ by convolving their grid point masses with a tensor product of the same one-dimensional kernel. Use the convolution of 40 copies of $\mathbf1_{[-1/2,1/2]}$ and a smooth even nonnegative compactly supported function of integral one. Its integer translates sum to one by the corresponding almost-everywhere property of the interval. For derivatives through order 36, differentiate that many interval factors. Each gives two signed endpoint masses. Moving the differences onto the sequence gives bounded averages of lattice differences at nearby points. Thus the smooth extension $f$ obeys the corresponding estimates and differs at grid sites from $F$ by at most $C P R^{-h-1}$. One may first omit all pairs near zero symmetrically, with no effect in range. This extension commutes with the lattice symmetries. Consequently
\[
 \sum_L L^{h+4+k}\sup_{L\le|x|\le2L}
                 |\nabla^k\Delta^2 f(x)|\le C_k P
                         \qquad(0\le k\le 24).                 \tag{189}
\]
Indeed (188) applies to the smoothed $\Delta_g^2 F$, and Taylor replacement of the stencil by $\Delta^2$ costs at most $C_k P L^{-h-5-k}$.

Put $t=\log R$, $\omega=x/R$ and $B(t,\omega)=e^{ht} f(e^t\omega)$. Cut this to zero below a fixed initial $t$ with smooth transition of width one. Its derivatives through order 24 are bounded by $C P$. The forcing
\[
 W=\big[(D-h-2)(D-h)+\Delta_{S^3}\big]
        \big[(D-h)(D-h+2)+\Delta_{S^3}\big]B,\quad D=\partial_t,
                                                               \tag{190}
\]
has derivatives through order 18 summable in supremum norm on unit $t$ intervals with total $C P$. Use the radial formula for $e^{(h+4)t}\Delta^2 f$, (189) and the fixed transition. Unit intervals and dyadic log intervals have bounded overlap.

Project onto degree $l$ on the sphere. The four roots of (190) are
\[
                      h+l,\quad h-l-2,\quad h+2+l,\quad h-l .
\]
Write $\mathcal L_1$ for the norm $\sum_{n\in\mathbb Z}\sup_{n\le t\le n+1}\|\,\cdot\,\|$ using the indicated norm in other variables. For real $|b|\ge1$ a bounded solution of $(D-b)u=v$ is given by integration against a one-sided exponential of absolute integral $1/|b|$, using the future with a minus sign for $b>0$ and the past for $b<0$. Translation of the unit intervals costs at most a factor two. Hence $\|u\|_{\mathcal L_1}\le 2\|v\|_{\mathcal L_1}/|b|$, also for derivatives. In degree $l=h-2$ or $h$ one root is zero and the other three nonzero, so the first derivative of the coefficient and further derivatives through order five have $\mathcal L_1$ norm at most $C P$. Else all four roots are nonzero, and this holds also for the coefficient itself. Boundedness of intermediate derivatives for each projection follows from the smooth bounds.

The nonresonant estimates sum in $C^4$ in both variables. The $L^2(S^3)$ norm of degree $l$ of each of the first four time derivatives of $W$ in $\mathcal L_1$ is at most $C P(1+l)^{-12}$ by applying $(1-\Delta_{S^3})^6$. For a degree-$l$ harmonic the supremum is at most $C(1+l)^{3/2}$ times its $L^2$ norm, since the sum of squares of an orthonormal basis is constant by rotation and dimension is at most $\binom{l+3}{3}$. Each rotation derivative adds at most $C(1+l)$ in $L^2$ by §33.3. These generators span the tangents with smooth bounded local coefficients on a finite cover. The series converges. Consequently on $1\le |x|\le 2$
\[
     L^h f(Lx)=H_L(x)+E_L(x),\qquad
         H_L(x)=|x|^{-h}\big(Y_{h-2,L}(\omega)+Y_{h,L}(\omega)\big),
 \quad
 \sum_L\big(\|E_L\|_{C^4}+\|H_{2L}-H_L\|_{C^4}\big)\le C P .      \tag{191}
\]
Here $Y_{l,L}$ is the degree-$l$ projection at $\log L$. Freezing these few coefficients costs their first and higher derivatives as bounded above. The approximants have norm at most $C P$. The same estimate holds on any fixed larger annulus with its own constant. For the scalar, permutation and sign invariance excludes degree two since an invariant quadratic is radial. Hence $H_L=c_L Q$ already.

### 35.3 The shear has just one coefficient

**PROVED.** Let $\mathcal C$ be the array of first-order operators on shear columns, with components $\partial_k O^{ij}-\partial_i O^{kj}$ for distinct indices. Apply it to the rows or columns of the pair matrix, with the same variable $x$ in both cases. A superscript $t$ denotes the transposed array of operators. The sign incurred by moving a derivative from one field to the other will be immaterial. We have
\[
       \sum_L\big(\|\mathcal C H_L\mathcal C^t\|_\infty
                      +\|\mathcal C\Delta H_L\|_\infty\big)\le C P
                                                               \tag{192}
\]
on the unit annulus. Indeed the analogous grid operators on $F$ are the pairs of two curls and of a curl with a $Z$, up to signs. The first uses (164), the second reflected Cauchy–Schwarz and Cauchy–Schwarz in the dyadic sum with (164) and (177). Their weights are respectively $L^8$ and $L^9$. Each estimate uses an axis of largest separation, on which every curl and every $Z$ has definite parity. The finite smoothing of §35.2 preserves the estimates. Taylor replacement in these orders costs $O(P/L)$ after weighting, and the $C^4$ remainder in (191) suffices.

We determine the exact joint kernel of the two linear maps in (192) on the finite-dimensional array space of (191), retaining the shear symmetries. Write $H$ for an element in the kernel. It is a symmetric matrix by reversal and inversion of all axes. The equations hold off zero by homogeneity. First $\Delta H$ has degree $-8$ and only harmonic order six, since the order-four part of $H$ is harmonic and the other multiplier is $24-48$. Its transform in §33.3 is a nonzero constant times its harmonic numerator on the null cone multiplied by $\delta(s)$. This use of inversion for a signed array just differentiates the explicit radial formula. No positivity of $H$ is assumed. Use the Euclidean polynomial variables $z$ of §34.4. A derivative in position has multiplier $-z_i$ in these variables. Thus $\mathcal C\Delta H=0$ makes each column of the numerator on the cone proportional to the column $v$ with $v_{ij}=z_i z_j$ wherever all $z_i\ne0$. Indeed dividing by $z_i z_j$ makes all ratios equal by adjacent pairs. Symmetry makes the matrix proportional to $vv^t$. In particular the diagonal entries satisfy the quotient relation of (184) with degree **three** in the squares. They are even by the signs of the shears. The quotient after removing $X_i X_j$ must be symmetric linear, hence zero modulo $\sigma$. Therefore the whole matrix vanishes on the cone. A harmonic polynomial vanishing there is zero. For entries with odd parity in the time variable, factor out that variable before the division argument of §33.3, or use the two sheets by reflection. We conclude that $H$ has only harmonic order four.

Its transform as a degree $-6$ function with harmonic order four is again a constant times a polynomial matrix $B(z)$ on $\delta(s)$, now quartic. The other equation in (192) says
\[
                         \mathcal C(z) B(z)\mathcal C(z)^t=0 .
\]
For example the row comparing $ij$ and $kj$ gives
\[
     z_k^2 B_{ij,ij} + z_i^2 B_{kj,kj}=2 z_i z_k B_{ij,kj}.
\]
The mixed entry on the right is odd in $i,k$ and even in the others. Thus the right side is divisible by $X_i X_k$ in the squares. By the same relatively prime linear forms as in §34.4, $B_{ij,ij}$ is divisible by $X_i$ modulo $\sigma$. Interchanging $i,j$ gives also $X_j$, leaving a constant $b$ common by permutation. Subtract $bvv^t$. The remaining symmetric matrix has zero diagonal and vanishes as a bilinear form on $\{u:v^t u=0\}$, since this is the row span of $\mathcal C(z)$ when all coordinates are nonzero. Such a matrix has the form $vw^t+wv^t$. To see it, split the space into that hyperplane and one vector $u_0$ with $v^tu_0=1$ and match its row and diagonal in this basis. Zero diagonal in the original basis gives $2v_Iw_I=0$ for every $I$, so $w=0$. This computation works over the complex numbers without a norm for $v$. The identity extends to the whole cone by continuity.

The array $Q$ of (185) has exactly a nonzero multiple of $vv^t$ as numerator by the scalar transform in (176). It is harmonic off zero, homogeneous of degree $-6$ and has the required symmetries. Thus the kernel is precisely its span, by transform uniqueness or the harmonic division argument. On a fixed complement the norm of the two images in (192) bounds the original norm times a positive constant, by compactness of the unit sphere. Projecting onto the kernel in (191) now gives, in **both** settings,
\[
   |c_L|\le C P,\qquad \sum_L |c_{2L}-c_L|\le C P,\qquad
   \sum_L\|L^h f(L\,\cdot)-c_L Q\|_{C^4(1\le|x|\le2)}\le C P .
                                                               \tag{193}
\]
In particular the same uniform value estimate holds for the original grid values. For a scalar and for a self shear in a time direction outside its two indices, the axial kernel $Q(e_t)$ is strictly positive (respectively $1$ and $8$). Axial transfer positivity and (193) imply $\lim_L c_L\ge0$.

### 35.4 A decreasing scalar reading

**PROVED.** For a coordinate time, define
\[
       a(n)=\frac{1}{2\pi^2}\sum_{w\in\mathbb Z^3}
                        \big[F(n,w)-F(n+1,w)\big] .             \tag{194}
\]
Take $n\ge8$. At $|w|\ge 2(n+1)$ the summand is $O(P(n+1)|w|^{-4})$. Use evenness in time and telescope the first difference from its reflected negative, bounding second differences by the transfer in a largest spatial direction. Elsewhere the first difference is bounded by $C P n^{-3}$. Thus the series converges absolutely and costs $C P$. Both $a(n)$ and $a(n)-a(n+1)$ are nonnegative. Indeed averaging spatial translates on both sides over increasingly large cubes and dividing by their size gives the sums by absolute convergence. The transfer multipliers are $\lambda^{n-1}(1-\lambda)$ and $\lambda^{n-1}(1-\lambda)^2$.

We check that $\sum_L |a(L)-c_L|\le C P$. For the kernel $Q$ alone the integral over $\mathbb R^3$ of $Q(n,w)-Q(n+1,w)$ is $2\pi^2$. Integrate $2t/(t^2+|w|^2)^2$ in $w$ by radial integration, then $n\le t\le n+1$. Replacing the integral by the grid sum costs $O(1/n)$ by the bound $C(n+|w|)^{-4}$ on the spatial gradient of the difference, summed over unit cubes.

Apply (193) on enlarged annuli $1/4\le|x|\le 8$, by a finite overlap and the variation bound there. Denote the errors by $e_D$ at dyadic radius $D$, with $\sum e_D\le C P$. For $n=L$ and $|w|\le 2L$ the first-difference error using $c_L$ costs $C(e_L+P/L)$ after summation. The replacement of grid differences by differences of the smoothed extension here costs $C P/L$ by averaging neighboring first differences with error $O(P L^{-4})$. For $D\le|w|\le2D$, $D\ge 2L$, use the reflected telescope on the error to obtain the shell cost
\[
              C (L/D)(e_D+P/D+|c_D-c_L|).
\]
Indeed the second difference at any intermediate time costs at most $C D^{-4}$ times the parentheses. This uses the $C^2$ estimate for the smooth error and the $O(P D^{-5})$ cost of replacing a second difference by its smooth average. There are $O(D^3)$ sites and $O(L)$ time steps. Sum this bound in both $L,D$. Each jump of $c$ costs a bounded amount times its size since $\sum_{k\ge0}(k+1)2^{-k}<\infty$. This proves the assertion. Using (194) at dyadic $L$ and extending by steps proves (186) for scalars.

### 35.5 The decreasing shear reading comes from two kinds of slab

**PROVED.** Use one self entry $F=F_{ij,ij}$, and put $u=(e_i+e_j)/\sqrt2$. Fix a smooth even $0\le w\le1$ equal to one on $[-1,1]$, zero outside $[-2,2]$, nonincreasing on the positive axis. Write $g_R(s)=s^2 w(s/R)$ and
\[
 T(R)=\sum_{x\ne0}F(x)\Big[g_R(u\cdot x)
                        -\tfrac12g_R(x_i)-\tfrac12g_R(x_j)\Big].
                                                               \tag{195}
\]
Each slab sum is absolutely convergent for fixed $R$. The part $|x|\le R$ cancels exactly because the bracket is $x_i x_j$ and $F$ is even in each axis. A shell $D\le|x|\le 2D$ beyond $R$ costs $C P (R/D)^3$ by $O(RD^3)$ sites of weight $O(R^2)$. In particular $|T(R)|\le C P$ for $R\ge8$.

The continuum value of (195) on the kernel $Q_{ij,ij}$ is $-2\pi^2$, independent of $R$. To justify the origin, view the kernel as the distribution $\partial_i^2\partial_j^2 |x|^{-2}$ and cut off at the outside by a radial smooth cutoff equal to one through radius $B$ and zero after $2B$. On an inner ball the bracket times a radial cutoff pairs to zero by parity, so this gives the ordinary integral with symmetric inner omission. For any unit vector $v$, move the four derivatives onto $g_R(v\cdot x)$ and the cutoff. The terms hitting the cutoff vanish as $B\to\infty$. In detail use coordinates $s=v\cdot x,y\perp v$. For $k\ge1$ derivatives on the cutoff, the integral over $y$ of $|x|^{-2}$ times those cutoff derivatives has its $l$-th $s$ derivative bounded by $C_l B^{1-k-l}$ for bounded $s$, by scaling the outer shell. Integrate the remaining $4-k$ derivatives of $g_R$ by parts in $s$, giving $O_R(B^{-3})$. For the term with no cutoff derivatives the transverse integral differs from its value at $s=0$ by a quantity tending to $-2\pi^2|s|$. Indeed the uncut difference integrates to $-4\pi s^2\int_0^\infty (s^2+r^2)^{-1}dr$, with the change of the radial cutoff costing $O_R(1/B)$ by evenness. Its constant term integrates to zero against $g_R^{(4)}$. Thus the answer for this individual term is
\[
   -2\pi^2 v_i^2v_j^2\int |s| g_R^{(4)}(s)\,ds
              =-8\pi^2 v_i^2v_j^2 .
\]
Subtract the two axial terms to get the stated value. In comparing with a grid sum one may smoothly remove the part within $R/2$ by a radial cutoff transitioning to one by $R$, without cost by parity. On a remaining shell of radius $D\gtrsim R$ the gradient of the product has bound $C(R^2 D^{-7}+R D^{-6})$. Summing over even the whole shell gives total quadrature error $O(1/R)$. Hence by (193)
\[
                      \sum_L |T(L)+2\pi^2 c_L|\le C P .          \tag{196}
\]
Indeed for $D\ge L$ the error costs at most $C (L/D)^3(e_D+|c_D-c_L|)$ as in the slab count above. Use the same geometric series argument as for (194).

Only even heights in $x_i+x_j$ are needed for positivity. Let $T_+(R)$ be (195) with the diagonal term restricted to those heights and doubled, leaving the other terms unchanged. Then $T_+(R)\ge0$ and is nondecreasing. For a positive even height $2k$ the sum of $F$ there is nonnegative by reflection in the diagonal, using the separated centers $k(e_i+e_j)$ and averaging over the tangent lattice. The original box fits after shifting by $r(e_i+e_j)$ in original units. For each axial term the sign is negative and it has a minus coefficient. Negative heights give the same results. All averages use absolute convergence on each nonzero slice and zero heights have zero weight.

There is a constant $b_0$ of absolute size $O(P)$ with
\[
                        T_+(R)-T(R)=b_0+O(P/R).
\]
To see this, pair each even height site with its translate by $e_i$ in the alternating diagonal sum, assigning the zero-site weighted term value zero. At large radius $D$ the paired difference is at most $C P D^{-5}$ by the first difference estimate on $F$, $|g_R(s)|\le s^2$ and $|g_R'(s)|\le C|s|$. This holds also for $g_\infty(s)=s^2$. The two paired series agree within radius $R-2$, proving the claim by summing the tail. It follows that $T_+$ has a finite limit $T_+(\infty)$ bounded by $C P$. Set
\[
 a(R)=c_\infty+\frac{T_+(\infty)-T_+(R)}{2\pi^2},
               \qquad c_\infty=\lim_L c_L\ge0 .                \tag{197}
\]
By (196), $T_+(\infty)-b_0=-2\pi^2 c_\infty$ and $\sum_L|a(L)-c_L|\le C P$. This proves (186) for the full shear array. Equivalently $a(R)=(b_0-T_+(R))/(2\pi^2)$, so the coefficient uses only the measured pair. The sign of the continuum integral in (195) fixes the direction of monotonicity.

## 36. Absolute summability for the Wilson plaquette energies

**PROVED on paper.** The preceding result allows a long scalar tail. For the action of the theory itself we can beat that power. Define
\[
 \begin{split}
  p(\beta)&=\lim_{L\to\infty}L^{-4}\log\int
              \exp(-\beta\sum_p S_p)\,dU,\qquad S_p=1-\operatorname{Re} U_p,\\
  A_x&=\frac{\beta}{4}\sum_{p\subset x+[0,1]^4} S_p,\qquad
  B_{ij,x}=\beta S_{ij,x},\qquad \chi(\beta)=\beta^2 p''(\beta).
 \end{split}
\]
Only here and in the following sections $p(\beta)$ denotes the infinite-volume **bulk log partition function per site**, with periodic cubes, not the cold-box pressure. Each face occurs in four unit cells, so the $A$'s add to the normalized action. A regular coupling is one with a finite second-order Taylor expansion of $p$ at $\beta$. This holds for Lebesgue almost every $\beta>0$ by convexity. Indeed one-sided derivatives are monotone, differentiable with finite derivative almost everywhere, and integrating the first derivative gives the Taylor formula there.

For **every** translation-invariant Wilson Gibbs state at each regular coupling, with $\langle\,;\,\rangle$ denoting ordinary connected covariance, we have
\[
 \boxed{\displaystyle
 \sum_{L=1,2,4,\ldots} L^4
       \sup_{|x|_\infty\ge L} |\langle A_0;A_x\rangle|\le C\chi(\beta),\qquad
 \sum_{x\in\mathbb Z^4}\max_{i<j,\ k<l}
        |\langle B_{ij,0};B_{kl,x}\rangle|\le C(1+\chi(\beta)).
 }                                                               \tag{198}
\]
The second estimate also has the dyadic supremum form. Moreover
\[
                 B^{-1}\int_B^{2B}\chi(\beta)\,d\beta\le C
                                    \qquad(B>0).               \tag{199}
\]
Thus on every coupling octave, including $[1,2]$, a set of at least half its length has a common numerical bound for **all** the sizes, placements and states. The regularity restriction matters. This does not assert that the specific heat at a specified coupling, for example exactly one, is bounded by its integral. The estimates of §§33–35 hold also at such a prescribed coupling. Section 38 below will give a stronger small-tail statement for large $B$.

**CITED, comparison.** The coupling integral for a homogeneous action appears in [row 1222, (24)](record/library/gap-solve24-astra62.md#L399). There it is for the zero spatial mode on a vacuum cylinder. Here we first take a thermodynamic function that works simultaneously for all Gibbs states, then use every momentum and recover absolute values in position space. The argument does not require sign-definiteness of individual displaced energy pairs.

### 36.1 Local sources in every homogeneous Gibbs state

**PROVED.** For finite real $t_x$ of finite support, with $1-t_x>0$,
\[
 \log\left\langle e^{\sum_x t_x A_x}\right\rangle
          \le\sum_x \left[p(\beta(1-t_x))-p(\beta)\right].      \tag{200}
\]
The thermodynamic limit exists by tiling a large free cube by fixed smaller cubes of side $l$. Removing all faces crossing small-cube seams costs $O(\beta/l)$ per site, because $0\le S_p\le2$, with an additional $O(\beta l/L)$ from leftovers. One can use the bonds with both endpoints in each disjoint vertex cube, leaving the unused Haar factors normalized. Outer periodic identification likewise costs $O(\beta/L)$. Taking upper and lower limits then sending $l$ to infinity proves existence. The limit is convex and nonincreasing.

First work on an even periodic cube. For nonnegative cell profiles invariant under the reflections of the unit cell, the expectation of the product with profile $f_x$ at each cell is at most
\[
                  \prod_x \Big\langle\prod_y f_x(U|_{y+[0,1]^4})
                                           \Big\rangle_L^{1/L^4}.
\]
For strictly positive profiles this follows by the one-direction chessboard argument of [all-mirror positivity, §§3–4](record/library/am1-port.md#L42), successively in the four axes. In each direction regard the whole transverse layer as one profile. Reflected duplication reverses the order across the cut and carries each factor to its reflected cell. The normal site cuts meet no factor on both strict sides. Iterate in the remaining directions on the resulting arrays constant in the preceding directions. The estimate for zero values follows by approximation. Applied to $f_x=e^{t_x A_x}$ this yields (200) with finite pressures.

For the passage to arbitrary states a direct use of a torus limit would be insufficient. Let $H=e^{\sum t_x A_x}$, choose an integer period $D$ so its copies on $D\mathbb Z^4$ use disjoint sets of cells, and on a torus of side an even multiple of $D$ insert $\prod_v(1+\epsilon \tau_v H)$ over $m_L=(L/D)^4$ such copies, $\epsilon>0$. Expand over subsets. Each summand with $k$ copies has expectation at most $b_L^k$ by the preceding bound, with $b_L$ the exponential of the finite-pressure right side of (200). So the log expectation is at most $m_L\log(1+\epsilon b_L)$. The lower tangent estimate (4) of the same all-mirror note, applied to $\log(1+\epsilon H)$, bounds it below by $m_L\langle\log(1+\epsilon H)\rangle-O_{D,H,\epsilon,\beta}(L^3)$. Equivalently, condition on the exterior of a site transversal, use Jensen inside, and pay only the bounded seam terms and omitted copies touching the seam. Divide by $m_L$, take the volume limit, then divide by $\epsilon$ and send it down to zero. This gives (200).

At regular $\beta$ apply (200) to $t_x=t f_x$ for both signs of $t$. The linear coefficients must agree and then the quadratic inequality gives
\[
     \langle A_x\rangle=-\beta p'(\beta),\qquad
     \operatorname{Var}\Big(\sum_x f_x A_x\Big)
                                  \le\chi(\beta)\sum_x |f_x|^2.  \tag{201}
\]
Complex coefficients follow by splitting real and imaginary parts. The linear identity only requires differentiability. In particular there is no invariant plateau for the centered $A$, by averaging over large cubes. Its covariance has Fourier density $0\le F\le\chi$ with respect to normalized Haar. Indeed integrate the squares of trigonometric polynomials against the shift spectral measure and approximate square roots of nonnegative continuous tests.

We will also use $\langle \exp(c\beta S_p)\rangle\le C$ for every state, including at irregular couplings. In the finite-torus bound (2) with the deficit constant restored, weakening a given set of mixed faces by half costs at most $(2^{3/2})^{\#\text{faces}}$ by (28). For a set of arbitrary distinct faces, assign each to a coordinate axis it contains and use Hölder with four factors. This proves the exponential estimate with $c=1/8$ and the same type of product bound. To pass to arbitrary states use the expansion of $\prod_v(1+\epsilon \tau_v H)$ just proved, now with $H=\exp(c\beta S_p)$ and the product bound for separated copies. This gives all fixed moments of $B_{ij,x}$ with absolute bounds. The finite-volume bound in particular gives the analogue of $-\beta p'(\beta)\le C$ at every finite volume. By convexity the derivative variation of the bulk pressure on $[B,2B]$ is at most $C/B$ (or use the slope on $[B/2,B]$). The integral of the nonnegative second derivative is bounded by that variation. This proves (199).

### 36.2 Spending the susceptibility only once

**PROVED.** The centered cell action is even in every coordinate about the cell center. Thus for integer separation $n\ge1$ formula (80) holds with unit spacing. The reflecting plane for the initial pair is a site plane between cells. Shift the first cell to $[0,1]$ in the chosen direction and use its reflection in zero. The carrier is the same as in §21. Equation (81) applies to the covariance density $F$. In particular $F$ is decreasing separately in each absolute principal angle. The pointwise and disintegration arguments of §21.2 apply also to these cells, since the only requirements were the coordinate transfers from separation one, the carrier and absence of the zero-energy term. Equivalently all following comparisons can be taken almost everywhere, for countably many nonzero time frequencies using their continuous sections off the origin.

Fix a small numerical $v_0>0$ so that $K v_0<\pi$ with $K>1/\kappa$. In any transfer direction let $d\nu$ be the positive measure of the centered cell. By (81) and the carrier, for $v\le v_0$,
\[
 \begin{split}
  v^{-4}\nu\{v/2<u\le v\}
   &\le C\int_{[-K,K]^3}\big[F(v/2,vy)-F(v,vy)\big]\,dy\\
   &\le C\int_{[-K,K]^3}\big[F(v/2,vy/2)-F(v,vy)\big]\,dy .      \tag{202}
 \end{split}
\]
Indeed $D(v/2,e^{-u})-D(v,e^{-u})\ge c/v$ on the band by the derivative in (81), and $p=vy$ has Jacobian $v^3$. The second inequality moves all three remaining frequencies toward zero. **The slope $y$ stays fixed in the last difference.** Sum at $v=v_0, v_0/2,\ldots$. The last integrals telescope at each slope, with total bounded by $C\chi$. Hence
\[
               \int (1-e^{-u})^{-4}\,d\nu\le C\chi .            \tag{203}
\]
For the portion above $v_0$ use (201). This gives the $n^3$-weighted sum of the axial pairs by geometric summation. In a largest coordinate the same axial pair bounds the absolute value at any transverse displacement. Monotonicity as at the end of §33 proves the first part of (198). It also proves absolute summability over all four coordinates by counting shells. No cone close to zero spatial momentum is discarded in (202).

### 36.3 From cells back to individual plaquettes

**PROVED.** For a site $x$ let $V_{ij,x}$ be the average of the four $B_{ij}$'s touching $x$ in plane $ij$. Write $V_x=\sum_{i<j}V_{ij,x}$ and $W_x$ for the average of the 16 cell actions meeting $x$. Then
\[
 W=\sum_{i<j}\prod_{l\notin\{i,j\}}\frac{2+\tau_{e_l}+\tau_{-e_l}}4
                                    \, V_{ij}.                \tag{204}
\]
Indeed in either transverse axis the cell has two possible sides and the face two positions, giving the three weights $1,2,1$ divided by four. Each $V_{ij}$ is even in every coordinate and has bounded second moment. The plateau-subtracted self pairs have the second power by §35.1 (the proof of that preliminary power needs no exchange symmetry). Thus $V-W$ has self pairs of order $C(1+|x|)^{-6}$ because every term of the difference has at least two differences on each reading in the self pair. More explicitly expand (204) around the identity, move the differences onto the pairs and use the derivative bounds of §35.2 in a largest coordinate. One may use unit shifts there, taking the actual transfer at separation two with its unscaled energy and angle. The plateau drops out.

Each $V_{ij}-V/6$ is a fixed linear combination of differences of two $V$'s whose indices differ by replacing one axis. Use a path of at most two replacements between pairs. Each difference is even in all coordinates and odd under the exchange of the two changed axes. It thus has sixth-power self bound by §21.5, and zero mean and plateau. The reflection signs give the same rate for all mixed terms between these differences by Cauchy–Schwarz in a largest coordinate. It follows that $V_{ij}-W/6$ has zero plateau and the sixth-power self bound. The centered $W$ has no plateau by (201), and its axial pairs are bounded by the maximum of centered $A$ pairs within a fixed number of shifts. Hence the centered $V_{ij}$ has no plateau and its axial self bounds are at most a constant times the corresponding shifted supremum for $A$ plus $C(1+n)^{-6}$, by the positive reflected square inequality.

To undo the last averaging take a unit-axis transfer for a single centered $B_{ij}$, based at the cell face. In an axis in its plane use the starting separation one, as for $A$. In an axis perpendicular to the plane the face is in a site layer, so separation zero is available. In the $V_{ij}$ self pair at distance $n\ge 2$, the spatial multiplier of the average in each tangential constituent axis is $\cos^2(p_l/2)$, and a normal constituent gives $(2+e^u+e^{-u})/4$ relative to the original power. This follows by expanding the four translates. The product is bounded below by a positive constant for $u$ sufficiently small, by the carrier. Higher energies in the original pair are exponentially small for $n\ge 2$ by the bounded second moments. Averaging preserves the invariant projection. This proves the same axial bound for each original centered $B_{ij}$. For two different plaquettes separated in a largest coordinate, place them at equal integer distances on either side of a cut, up to losing at most two transfer steps for their different supports. More explicitly place each in $[0,1]$ with respect to that coordinate, using reflection for the left one. Its base layer under reflection moves by zero or one. The remaining translation is at least $n-1$ and the two transfer square norms at half the remaining exponent are the corresponding axial pairs at distances at least $n-1$. Transverse shifts are unitary. Cauchy–Schwarz and the axial estimates prove the second part of (198). In particular for $L_0\ge8$ the dyadic tail for all these pairs is at most
\[
 C L_0^{-2}+ C\sum_{L\ge L_0/4,\ {\rm dyadic}}L^4
                         \sup_{|x|_\infty\ge L}|\langle A_0;A_x\rangle|.
                                                               \tag{205}
\]

## 39. The law of a block sum given all the walls

**PROVED on paper.** Take $R,\beta,B$ as in (214) with $\beta$ regular. Center all $T_b$ by their actual means and use any finite real array with $\sum_b z_b^2=1$. Then
\[
 \mathbb E\left\|
    {\cal L}\Big(V^{-1/2}\sum_b z_b(T_b-E T_b)\ \Big|\ \mathcal W\Big)
                        -{\cal N}(0,9/2)\right\|_{\rm TV}
               \le C\big(\sqrt{\rho_B(\beta)}+B^{-1/10}\big).    \tag{219}
\]
This is for each array with the same bound, even a single block, a macroscopic sum or a contrast between two parts. In particular any union of these blocks with constant weights has the estimate after variance-size normalization. It also holds for the finite-volume version in §38.3 with its own $\rho_B$. The mean upper bound over the octave is $O(B^{-1/20})$ by Cauchy–Schwarz. There is no restriction to linear tests of the resulting one-dimensional variable. It is essential that the array be deterministic.

To prove it let $Z$ be the displayed centered variable, $D=V^{-1/2}\sum z_b X_b$ and $J=V^{-1/2}\sum z_b H_b$. Equation (209) holds with $D,J$ and conditional on $\mathcal W$. From orthogonality, (201), (210), (213) we get
\[
                       \|J-2Z\|_2^2\le 4\rho_B(\beta)
\]
after increasing $C_0$ in (214) if needed. Indeed the right side before collecting errors is $18+4\chi-4\cdot 9+O(R^{-1/2})$. Also $D Z=V^{-1}\sum z_b^2 X_b T_b$ and
\[
                  \|D Z-9\|_1\le C(R^{-1/2}+V^{-1/2}\sqrt\chi).
\]
Use (211) to replace each $X_b T_b$ by $2T_b$ in mean absolute value with cost $C V R^{-1/2}$, (206) for the mean and (201) for fluctuations.

For a smooth real $g$ bounded by one put $g_0=g-\mathcal N(0,v)(g)$ with $v=9/2$. The function
\[
           f(x)=v^{-1}e^{x^2/(2v)}
                      \int_{-\infty}^x g_0(s)e^{-s^2/(2v)}ds
\]
satisfies $vf'-xf=g_0$ and $|f|+|f'|\le C$. Use either tail of the integral by centering and the bound $\int_x^\infty e^{-s^2/(2v)}ds\le(v/x)e^{-x^2/(2v)}$ for $x>0$. Thus the conditional difference of expectations is at most
\[
 C\, E\big[|9-D Z|+|J-2Z|\mid\mathcal W\big]
\]
by replacing $E[J f(Z)\mid\mathcal W]$ with $E[(D Z)f'(Z)\mid\mathcal W]$. Take a countable determining family of smooth compactly supported tests bounded by one, dense on compact sets in the continuous compactly supported unit ball. Regularity of finite measures gives total variation and the common conditional bound is independent of $g$. Average, using $\sqrt\chi\le C+\sqrt{\rho_B}$. This proves (219).

**FAILED extrapolation by this step alone.** At a fixed intermediate bare coupling the right side need not go to zero as the observed block grows. The small quantity in (214) was a weak-coupling estimate. The next argument keeps the coupling fixed and lets the reading box grow instead.

## 40. A fixed-coupling estimate against the complete past

**PROVED on paper.** Here the bare coupling is fixed, with no smallness or largeness requirement. Take an ergodic translation-invariant SU(2) Wilson state at a regular $\beta>0$. Let $\Lambda_N=[0,N)^4\cap\mathbb Z^4$ index the unit cells, and let $\mathcal P$ contain **all links with both endpoints in $x_0\le0$**, including links in the touching face. Use
\[
 X_N=N^{-2}\sum_{x\in\Lambda_N}(A_x-\langle A_x\rangle),\qquad
 v_N=\langle X_N^2\rangle,\quad
 d_N=E\big\|{\cal L}(X_N\mid\mathcal P)-{\cal N}(0,v_N)\big\|_{\rm TV}.
\]
Then
\[
 \boxed{\displaystyle
       \sum_{N=8,16,32,\ldots} d_N^{384}\le C_\beta,\qquad
       v_N\ \longrightarrow\ \sum_x\langle A_0;A_x\rangle>0 .}  \tag{220}
\]
The exponent is only a convenient explicit one. In particular the complete preceding half-space loses the ability to distinguish the distribution of this scalar block fluctuation from a Gaussian. The sum is over probabilities measured in total variation, **without** first fixing a test of the past. The variance used in the summable bound is the true variance at that size. Convergence of $v_N$ need not be summable.

The constants can be taken common to all states at each such $\beta$ and **uniform on a subset of $[1,2]$ of length at least $1/2$**. Translations, choice of coordinate time and reflection of the box are immaterial. The result also gives convergence at general large integer sizes as explained below. The argument uses fourth moments of powers of the action in different cells. It is not a consequence of joint Gaussianity of the Wilson links.

### 40.1 Uniform moments and a scale budget

**PROVED.** Put $C(x)=\langle A_0;A_x\rangle$ in this section, using $C_*$ or implicit constants for estimates. At a regular coupling there is a finite $M_\beta\ge 1+\chi$ such that
\[
 p(\beta(1-t))-p(\beta)+\beta t p'(\beta)\le M_\beta t^2
                         \qquad (|t|\le1/4).
\]
Thus for every finite cell set $D$, $X(D)=N^{-2}\sum_{x\in D}(A_x-E A_x)$ satisfies
\[
                 \|X(D)\|_q\le C_q\sqrt{M_\beta}\, |D|^{1/2}/N^2
                                \quad(1\le q<\infty).           \tag{221}
\]
Apply (200) with either sign of $t=1/(4\sqrt{M_\beta |D|})$ on a nonempty set and bound moments by the two exponential moments. The same proof bounds sums with coefficients of modulus at most one. To see the uniformity claim, on $[1,2]$ the second derivative measure of the convex pressure on $[1/2,5/2]$ has total mass at most $12$ since slopes lie in $[-12,0]$. Except on a set of length at most $C_*/K$, each centered interval about $\beta$ of radius at most $1/2$ has mass at most $K$ times its length. Indeed enlarge violating intervals slightly if needed, allowing a slightly enlarged ambient interval inside $(0,\infty)$, use a finite subcover for any compact subset of the bad centers and greedily select disjoint intervals in decreasing order of length. Triples of those selected cover the family. The length bound follows by summing the disjoint masses, and inner regularity gives the claim. Integrate the bound for the variation of $p'$ to get the displayed Taylor inequality with common $M_\beta$ for large fixed $K$, discarding also the null set of irregular couplings. Elsewhere in §40 constants may depend on $M_\beta$ and on compact upper and positive lower bounds for $\beta$.

For $l\ge0$ set
\[
 b_l=2^{4l}\sup_{|x|_\infty\ge 2^l}|C(x)|,\qquad
       \alpha_N=N^{-1}+\sum_{l\ge0}2^{-|l-\log_2 N|}b_l .
\]
By (198), $\sum_{N\ {\rm dyadic}}\alpha_N\le C_*$. All estimates below need only
\[
 \sup_{|x|_\infty\ge c N/J}|C(x)|\le C_c N^{-4} J^5\alpha_N
                    \quad (1\le J\le N,\ c N/J\ge 1) .         \tag{222}
\]
Use the dyadic value just below $cN/J$ for fixed $0<c\le1$. We will prove $d_N\le C_*\alpha_N^{1/384}$. One may assume $\alpha_N$ smaller than a sufficiently small numerical constant since $d_N\le1$. In particular $N$ is large. Absolute summability gives the variance limit by counting overlaps. The floor proof of §38.3 applies at any fixed $\beta>0$ with a positive constant locally uniform in $\beta$ (use the lower and upper bounds for $\beta$ there). Applying it in a single cube gives $c_\beta\le v_N\le\chi$.

### 40.2 One separated factor, and what four factors can do

**PROVED.** First let $N$ be dyadic and $J$ a dyadic subdivision, $J\le N^{1/2}$, with fine cube side $m=N/J$. We will use only regions inside the union of the original cube and its reflections across coordinate cuts through the cube, so there are at most $C_*J^4$ possible fine cubes, on the same aligned grid. Write $U_Q=X(Q)$ for a fine cube of cells. Its link support is the closed geometric cube. We have $\|U_Q\|_q\le C_q' J^{-2}$ from (221).

Suppose one cube is separated from the rest by a gap at least $4m$ in a coordinate height or a signed sum of two coordinate heights, measured between the supports in this **unnormalized** height. Choose an allowed lattice mirror between the sets with distance in height at least $m$ from this cube. If $Y$ is any reading on the opposite side,
\[
        |E U_Q Y|\le C_* J^{-4}J^{5/2}\sqrt{\alpha_N}\,\|Y\|_2 .
                                                               \tag{223}
\]
Indeed reflected Cauchy–Schwarz bounds the square of the first factor by $E U_Q\,\theta U_Q$, and the second factor by the ordinary norm. The former pair has at most $m^8$ cell terms with prefactor $N^{-4}$ and sup distance at least a fixed multiple of $m$ after reflection. Use (222), noting that reflection transports cell actions to cell actions. This works even for a disconnected product on the other side. It does not use a Gaussian inference from two-point functions.

Let $D$ be a full spatial slab within the cube with boundaries at multiples of $m$, and $\theta$ the reflection in its starting time face. Put $D'=\theta D$ in terms of reflected cells. We claim
\[
 \begin{split}
    |E X(D) X(D')|&\le C_*(J^{-1}+J^9\sqrt{\alpha_N}),\\
    |\operatorname{Cov}(X(D)^2,X(D')^2)|
                          &\le C_*(J^{-1}+J^9\sqrt{\alpha_N}).
 \end{split}                                                   \tag{224}
\]
For the first line use (222) when two fine cubes are at least $10m$ apart in sup distance. With at most $C_*J^8$ pairs the cost is $C_*J^5\alpha_N$. Closer pairs are at most $C_*J^3$ because the time regions are on opposite sides and the other cube then has only boundedly many choices. Each costs $C_*J^{-4}$. These suffice.

For the second line label the cubes in $D$ by 1 and 2 and those in $D'$ by 3 and 4, allowing repetitions. For a tuple with an isolated factor as in (223), the four-product moment is bounded by $C_*J^{-8} J^{5/2}\sqrt{\alpha_N}$ by Hölder on the three other factors. The subtracted product of two pair moments has the same bound by using (223) on the pair containing that factor. The total costs at most $C_* J^{17/2}\sqrt{\alpha_N}$ over at most $C_* J^{16}$ tuples.

Here is the count for all other tuples. Use integer indices of the fine cubes. In each coordinate sort the four indices. The first two differ by at most 6 and the last two by at most 6 or a singleton separates in that coordinate. Thus each coordinate requires at most two free indices, the rest within a fixed distance of those, and a bounded choice of label permutation. If the middle gap in **any** coordinate is at most 40, that coordinate needs just one free index. This gives at most $C_* J^7$ tuples, costing $C_*/J$ by (221). Otherwise each coordinate partitions the labels into two separated pairs. If two such partitions differ, their two upper pairs have exactly one common label. In the sum of these two coordinate heights this label exceeds each other one by more than $40-6$ index units. Allowing two units for the extent of a cube still isolates the label. This is the use of diagonal positivity. Hence the partition is the same in all four coordinates, and the time coordinate forces it to be $\{1,2\},\{3,4\}$ since the two slabs are on opposite sides.

For this last family the product of cubes 1 and 2 is a local reading of support radius $O(m)$, with $L^2$ norm at most $C_*J^{-4}$, and likewise for 3 and 4. Apply the arbitrary-reading plateau estimate [PH1 Lemma 5, (13)](record/library/ph1.md#L278), in the ergodic state so that this is the actual covariance. If cubes 1 and 3 have index distance $l$ in sup norm, the bound is $C_* J^{-8}(1+l)^{-2}$, using ordinary Cauchy–Schwarz for bounded $l$. There are $O(J^4)$ choices for 1, $O((1+l)^3)$ for 3, and only boundedly many for their partners. Summing costs $O(J^{-2})$. This proves the second line. Estimating all the four-products separately without the covariance subtraction at this last step would allow an order-one remainder.

### 40.3 Passing the touching face one slab at a time

**PROVED.** With $K$ dyadic dividing $J$, divide the cube in time into $K$ equal slabs $D_i$. Let $\mathcal F_i$ contain all links on or before the ending plane of the $i$-th slab, with $\mathcal F_0=\mathcal P$. Put $Y_i=X(D_i)$ and $s_i^2=E Y_i^2$. For $Z=Y_i$ or $Y_i^2-s_i^2$,
\[
       \|E[Z\mid\mathcal F_{i-1}]\|_2^2\le E Z\,\theta Z .
\]
This is reflected Cauchy–Schwarz at the starting face as in (223), taking the supremum over unit tests of the past, including the shared wall. Approximation gives the inequality for the whole half-space. Thus by (224) both conditional errors in $L^1$ are at most $C_*(J^{-1/2}+J^{9/2}\alpha_N^{1/4})$.

The variance loss from replacing $v_N$ by $\sum s_i^2$ is bounded in absolute value by $C_* K\alpha_N$. At displacement $x$ the fraction of cells with the other endpoint inside the cube but beyond a time cut is bounded by $\min(1,K |x|_\infty/N)$ up to a constant. Sum against $|C(x)|$ over $|x|_\infty\le N$, using the definition of $\alpha_N$. By (221), $\sum_i E|Y_i|^3\le C_* K^{-1/2}$ and $\sum s_i^4\le C_*/K$.

For frequency $t\in\mathbb R$ replace the characteristic factors from the last slab backwards by $e^{-t^2 s_i^2/2}$. All factors already replaced are deterministic with modulus at most one. Those preceding the slab are $\mathcal F_{i-1}$ measurable. Taylor expansion through the second moment, with cubic absolute remainder for the random exponential and quadratic remainder in $t^2s_i^2$ for the real exponential, now gives
\[
 \begin{split}
 E\big|E[e^{it X_N}\mid\mathcal P]- e^{-t^2 v_N/2}\big|
 \le C_*(1+|t|^4)
       \big[K(J^{-1/2}+J^{9/2}\alpha_N^{1/4})
                         +K^{-1/2}+K\alpha_N\big] .
 \end{split}                                                   \tag{225}
\]
Choose $K$ the largest dyadic at most $\alpha_N^{-1/64}$ and $J=K^3$. These divide $N$ and $J\le N^{1/2}$ since $\alpha_N\ge N^{-1}$. The bracket is at most $C_*\alpha_N^{1/128}$, since $K J^{9/2}=K^{29/2}$. No mixing coefficient for general past and future events was assumed.

### 40.4 Removing smoothing using the true single-link law

**PROVED.** Choose at least $cN^4$ interior links as in §38.3, now spaced by at least six with all staple neighborhoods disjoint and avoiding the walls. The small-neighborhood events there give $|b|\ge3$ with probability at least $p_*>0$ conditional on every exterior of a neighborhood. With probability at least $1-C_* e^{-c_* N^4}$ a positive fraction of them are good. Indeed reveal these disjoint events in order. For each indicator $I$ the conditional expectation of $e^{-I}$ is at most $1-p_*(1-e^{-1})$ given earlier indicators, so exponential Markov yields the claim. Let $\mathcal G$ be that good-fraction event, measurable on the links other than the selected ones.

Given all those other links, the selected contributions to $X_N$ are independent, each of the form $-\beta |b|s/N^2$ plus constants, with $s$ having density proportional to $e^{\beta |b|s}\sqrt{1-s^2}$ on $[-1,1]$. On a good link let $\phi_b(u)$ be the characteristic function of $-\beta|b|s$. There are constants depending only on the compact coupling interval such that
\[
 |\phi_b(u)|\le
 \begin{cases}
 e^{-c_* u^2},&|u|\le u_0,\\
 1-c_*, &u_0\le |u|\le u_1,\\
 C_*/|u|,& |u|\ge u_1 ,
 \end{cases}
\]
where $u_1>2C_*$ can be chosen. For the first use the characteristic function squared in modulus, the cosine of the difference of independent copies, and the strictly positive uniform variance. For the second use continuity and compactness with $3\le|b|\le6$ and the strict inequality for an interval density. For the last integrate by parts, since the densities vanish at the endpoints and have uniformly integrable first derivatives.

Consequently the conditional subprobability $E[\mathbf1_{\mathcal G}\mathbf1_{\{X_N\in\cdot\}}\mid\mathcal P]$ has Fourier transform bounded by $C_*(1+|t|)^{-12}$ uniformly in the past for large $N$. Indeed put $u=t/N^2$. The first region gives $e^{-c_*t^2}$, the middle region gives $e^{-c_*N^4}$ on an interval of length $O(N^2)$, and in the last keep twelve factors of $C_*N^2/|t|$ and use the remaining exponentially many powers of $1/2$ to absorb $N^{24}$. Conditional averaging preserves this envelope. The centered Gaussian has the same bound by the variance floor.

The expected absolute difference of these transforms is also at most $C_*(1+|t|^4)\alpha_N^{1/128}$ by (225) and the discarded probability. Bound the minimum by the geometric mean. The integral of the resulting bound is at most $C_* \alpha_N^{1/256}$ since $(1+|t|)^2(1+|t|)^{-6}$ is integrable. Fourier inversion and Fubini give this bound on the expected supremum norm of the density difference. Integrate on $[-\alpha_N^{-1/768},\alpha_N^{-1/768}]$ and use the uniform second moments for both tails, then restore the discarded probability. The resulting $C_* \alpha_N^{1/384}$ proves (220).

For integer sizes not powers of two take the same $K,J$ and trim the cube to side $N'=J\lfloor N/J\rfloor$. In (221)–(225) keep normalization $N^{-2}$. All fine sizes are comparable to $N/J$ and the estimates are unchanged up to constants. The omitted part has $L^2$ norm at most $C_*\sqrt{J/N}$ by (201). This changes the conditional transform in expected absolute value by at most $C_*|t|\sqrt{J/N}$ and the variance by $C_*\sqrt{J/N}$. Since $J\le\alpha_N^{-3/64}$ and $\alpha_N\ge N^{-1}$ these costs fit in the bound after (225). The smoothing argument applies to the whole original cube. Hence the same estimate holds for all sufficiently large $N$. Since $\alpha_N\to0$, convergence is unrestricted in the integer side.

**PROVED, mixtures.** In a translation-invariant state without ergodicity use the decomposition of [PH1 Lemma 7](record/library/ph1.md#L362). Centering is common by (201). The invariant field is measurable in the completed past, since invariant variables can be approximated by local variables translated arbitrarily far into the past. With $v_N$ now the variance in the random component, (220) holds in the sense of expected total variation to this component Gaussian. Indeed disintegrate first over the invariant field and apply the component estimate. Jensen for the power $384$ and the uniform bound on its sum justify averaging. Without access to the component, an unconditional limit may be a variance mixture. Nothing here proves uniqueness of phase.

**FAILED as an estimate for arbitrary normalized functions of the future block.** The gain is for the full distribution of its one action sum. A test with access to all the separate links can read a face shared with the past, even when $N$ is arbitrarily large. Also (220) does not identify any surviving operator after subtracting the short-distance noise. That is why a positive fourth-moment argument here does not by itself settle the stress-product question in finding 83.

## 41. Removing the exceptional couplings for a diagonal stress reading

**PROVED on paper.** This time fix **any** $\beta>0$, including exactly $\beta=1$. Use the actual site reading of §36.3
\[
        D_x=V_{12,x}-V_{13,x},\qquad
        W_N=N^{-2}\sum_{x\in[0,N)^4\cap\mathbb Z^4}D_x .
\]
The reading has zero mean, is even under each coordinate reversal around the site and odd under interchange of 2 and 3. It is a difference of local Wilson actions with the indicated plane normals, without a continuum normalization claim. Write $\mathcal P$ for the entire link half-space of §40. In each ergodic translation-invariant state, put $v=\sum_x\langle D_0 D_x\rangle$. Then for $N\ge 8$
\[
 \boxed{\displaystyle
        c_\beta\le v\le C_\beta,\qquad
        E\big\|{\cal L}(W_N\mid\mathcal P)-{\cal N}(0,v)\big\|_{\rm TV}
                        \le C_\beta N^{-1/49152}.}               \tag{226}
\]
The constants are uniform on compact subintervals of $(0,\infty)$ and in the state. In a general translation-invariant state take the variance of the ergodic component, as after (225). The past may touch or include the first layer of sites in the reading. The power is small but entails a bound at every size with a common coefficient. The proof also works for the other permutations of this reading and any choice of coordinate time. The variance of $W_N$ converges to $v$ with error $O_\beta(N^{-1})$.

**FAILED direct reuse of §40.** The one-cell tilt in (200) changes the common coefficient of the Wilson action. A signed tilt of $D$ does not do so, and even for a common tilt we have no upper bound for $p''$ at an individually prescribed coupling. Also a moment only slightly above two for $W_N$ would not justify the four-product expansion in §40.2. We obtain such a moment directly and use reflection on a **nonnegative square with one side truncated**, in two stages.

### 41.1 A moment above two without pressure regularity

**PROVED.** For every rectangular array $I$ of sites with dyadic side lengths, allowing singleton directions,
\[
                    \left\||I|^{-1/2}\sum_{x\in I}D_x
                          \right\|_{8/3}\le C_\beta .           \tag{227}
\]
Only bounded local moments and the separated power six in (79) will be needed here. In fact the constants through (227) can be numerical even at large $\beta$ by §36.1. The sixth power implies for every finite array a variance bound $C\sum |z_x|^2$ on $\sum z_x D_x$ by absolute summation over displacements. By reflected Cauchy–Schwarz, if $I$ varies in $d$ directions, and lies at distance at least $L$ in one of those axes beyond a coordinate cutting plane, then
\[
 \left\| E\Big[|I|^{-1/2}\sum_{x\in I}D_x\
                       \Big|\ \text{links on the opposite side}\Big]\right\|_2
                        \le C L^{-(6-d)/2} .                   \tag{228}
\]
Indeed each site in the reflected square sees at most $C\sum_{j\ge c L}j^{d-1}j^{-6}$ from the reflected array, by shell counting in the varying directions. This uses the fact that a coordinate reflection preserves the fixed coordinates. For bounded $L$ use the variance bound. For two arbitrary coordinate or diagonal half-spaces used later, when the cube side is $l$ and the gap is $c l$ or larger, the same argument with $d=4$ gives $C_c/l$ in (228). A diagonal reflection can permute the readings. The cross bound (79) for the two reflected readings follows by the largest-coordinate Cauchy–Schwarz there.

For induction on $d=0,1,2,3,4$ take successively the exponents
\[
                            40,\quad 10,\quad 5,\quad 7/2,\quad 8/3 .
\]
The first bound follows from the elementary face moments. At step $d$ call the preceding exponent $p$ and the target $q$. For a subinterval $I'$ of length $L$ in the new direction starting at $s$, let $Y_{I'}$ be the normalized sum over that interval times all the fixed other sides. Let $\mathcal F_t$ denote the complete half-space up to integer $t$ in this direction. Write
\[
                         P_{I'}=E[Y_{I'}\mid\mathcal F_{s-L}].
\]
By triangle inequality over the $L$ slices and conditional contraction, $\|P_{I'}\|_p\le C\sqrt L$. Its second moment norm satisfies (228). Interpolation gives $\|P_{I'}\|_q\le C L^{-\eta_d}$ for some $\eta_d>0$. Indeed write $1/q=\theta/2+(1-\theta)/p$. The condition is $\theta>1/(7-d)$, that is $q<(7-d)/(1/2+(6-d)/p)$, which holds at every indicated step.

Here is the summation argument, including the nonlocality of the half-space projection. For martingale differences $M_i$ and $q\ge2$ we use
\[
                       \|\sum M_i\|_q\le C_q
                                       (\sum\|M_i\|_q^2)^{1/2}.
\]
For a proof, Taylor's formula bounds $|a+b|^q-|a|^q-q |a|^{q-2}ab$ by $C_q(|a|^{q-2} b^2+|b|^q)$. Sum with $a$ the preceding partial sum. The linear term averages to zero. Hölder bounds the rest by $C_q(U^{q-2}V^2+V^q)$ where $U$ is the largest partial-sum norm and $V^2=\sum\|M_i\|_q^2$. Stop at the deterministic index attaining $U$ to obtain the inequality.

On the dyadic partition of a full interval of length $n$, first replace each singleton $Y_{\{s\}}$ by $P_{\{s\}}$. The error is centered at $s-1$, measurable at $s+1$ since the support radius is one. Within each parity class these are martingale differences. Their sum divided by $\sqrt n$ costs $C$ in $L^q$. Now group length-$L$ children into length-$2L$ parents. For a parent starting at $s$ the difference
\[
              2^{-1/2}(P_{\rm left}+P_{\rm right})-P_{\rm parent}
\]
is centered conditionally at $s-2L$ by the tower property, and measurable at $s$. Thus these are martingale differences in successive parents. Their norms are at most $C L^{-\eta_d}$. The weight of each parent in the normalized full sum is $\sqrt{2L/n}$, giving cost $C L^{-\eta_d}$ for that level. Sum the dyadic series and add the last projection. This proves the claimed induction, and hence (227). No commutation of projections in different axes is used.

### 41.2 Variance prediction for one small cube

**PROVED.** Let $Q$ be a dyadic site cube of side $m$, at least $16m$ in time past a fixed site cut, and $Y_Q=m^{-2}\sum_{x\in Q}D_x$. Let $\mathcal F$ be all the links on or before the cut. For any bounded $B$ supported in the reflected closed cube enlarged by one (to include the links of the reflected reading),
\[
                     |\operatorname{Cov}(Y_Q^2,B)|
                         \le C_\beta \|B\|_\infty\, m^{-1/11}.   \tag{229}
\]
Subdivide $Q$ into $J^4$ cubes of side $l=m/J$, with $J$ dyadic. Write $Y_Q=J^{-2}\sum U_i$ with each $U_i$ normalized on its cube. A pair of small cubes whose index distance exceeds 12 has an isolated factor relative to the other cube and **the entire reflected $Q$**. If the time indices differ by more than 4, take the later time cube and a time cut. Otherwise take the signed spatial coordinate with largest separation and add time to its height, choosing the sign to favor the higher spatial index. The thickened cubes then have a gap at least a fixed multiple of $l$ for $l$ sufficiently large, and all of the reflected cube is much further behind, since its whole spatial extent is only $m+O(1)$. Use (228) with the other factor times $B$, and again with the other factor alone, to bound the covariance of the pair with $B$ by $C_\beta l^{-1}\|B\|_\infty$. The sum over such pairs with weight $J^{-4}$ costs $C_\beta J^5/m$ times the test norm.

For a nearby pair the product $U_i U_j$ has bounded $L^{4/3}$ norm by (227), support radius $C l$, and separation in time from the cut at least $16m-O(1)$. Clip this product at absolute height $T\ge1$. The discarded $L^1$ cost is at most $C_\beta T^{-1/3}$ and the retained $L^2$ norm at most $C_\beta T^{1/3}$. Its centered conditional expectation given $\mathcal F$ has $L^2$ norm at most $C_\beta J^{-1}T^{1/3}$ by reflected Cauchy–Schwarz and PH1 (13) on its reflected square, using ergodicity and the ordinary bound for small $J$. Taking $T=J^{3/2}$ gives total cost at most $C_\beta J^{-1/2}\|B\|_\infty$ after summing, since there are only $O(J^4)$ such pairs. Take the largest dyadic $J\le m^{2/11}$. This proves (229), with bounded sizes covered by (227).

The next implication will be used twice. Suppose $W\ge0$, $\|W\|_{4/3}\le C_\beta$ and
\[
                   |\operatorname{Cov}(W,B)|\le\epsilon\|B\|_\infty
\]
for bounded tests on its reflected support. If $0<\epsilon\le1$, then
\[
                      \|E[W\mid\mathcal F]-E W\|_1
                                     \le C_\beta \epsilon^{1/8}. \tag{230}
\]
Indeed set $W_H=\min(W,H)$, $H=\epsilon^{-3/4}$. Its centered conditional second moment norm **squared** is at most $\operatorname{Cov}(W_H,\theta W_H)$ by reflection. Since $\theta W_H\ge0$ and $W_H\le W$, this covariance is bounded above by
\[
            \operatorname{Cov}(W,\theta W_H)
                   + E[W-W_H]\,E W_H
                           \le H\epsilon+C_\beta H^{-1/3}.
\]
Take the square root, use $L^1\le L^2$ in norm, and restore the tail with $L^1$ cost at most $2C_\beta H^{-1/3}$. For $\epsilon>1$ adjust the constant. The upper sign here is important. With an arbitrary signed two-cube product the direct replacement would have incurred a factor of $H$ on the tail. From (229)–(230) we have
\[
                   \| E[Y_Q^2\mid\mathcal F]-E Y_Q^2\|_1
                                        \le C_\beta m^{-1/88}.  \tag{231}
\]

### 41.3 Two distant cubes, and then an entire wide slab

**PROVED.** For two such cubes $Q,Q'$ in the same aligned tiling of side $m$, even when far apart in space, we have
\[
       \| E[Y_QY_{Q'}\mid\mathcal F]-E Y_QY_{Q'}\|_1
                                      \le C_\beta m^{-1/704}.   \tag{232}
\]
For distances at most 12 in index sup norm one can use the proof of (229) on $Y_Q+Y_{Q'}$, followed by (230) and polarization. In detail the spatial extent along any axis is at most $13m$ and the time gap to the reflected union at least $32m-O(1)$. The same singletons separate, and the nearby-pair count only changes by a bounded factor. For larger index distance use the following argument. In the covariance of $(Y_Q+Y_{Q'})^2$ with a bounded test of the reflected union, the two squares cost $C_\beta m^{-1/88}$ times its norm by (231), which holds for the **whole** past. In the cross term one of the original two cubes separates from the other and both reflected cubes. For time-index difference greater than four use the later cube. Otherwise favor the larger signed spatial coordinate and add time, as before. In this height the selected spatial projection is already the larger for the two originals and the two reflections. The time gap beats the extent of both reflected cubes in that coordinate individually, regardless of the separation between them. Thus the cross term costs $C_\beta/m$ times the test norm by (228). Apply (230) with $\epsilon=C_\beta m^{-1/88}$ to the nonnegative square of the sum. Its $L^{4/3}$ norm is bounded by (227). Subtract the two separate estimates (231) and divide by two. This proves (232), including repetitions. This second application avoids multiplying a signed truncation error by an unbounded observable.

For large integer $N$ take $K$ the largest dyadic at most $N^{1/8192}$, and $m$ the largest dyadic at most $N/(64 K^2)$. Use side $N'=K m \lfloor N/(K m)\rfloor$, so $0\le N-N'<K m$. Divide the trimmed cube into $K$ slabs of equal time width and remove the first $20m$ site layers from each. Retain the normalization $N^{-2}$. The removed and trimmed sets together have at most $C N^4/K$ sites, so their total reading has norm $O_\beta(K^{-1/2})$ in $L^2$ by the variance bound. Let $Y_i$ be the retained reading of each slab. It has
\[
                           \|Y_i\|_{8/3}\le C_\beta K^{-1/2}.
\]
Indeed (227) extends to arbitrary integer rectangles by decomposing each side in binary and using the triangle inequality. The sum of the square roots of the dyadic lengths on one side is bounded by a constant times the square root of the side. The original untrimmed slab end is a valid filtration cut since a last retained site uses links only up to one layer later.

In each retained slab, $Y_i=(m/N)^2\sum_Q Y_Q$ with the cubes of (232). For the immediately preceding cut $\mathcal F_{i-1}$, (228) and (232) give
\[
 \sum_{i=1}^K\left(
      \|E[Y_i\mid\mathcal F_{i-1}]\|_1
       +\|E[Y_i^2\mid\mathcal F_{i-1}]-E Y_i^2\|_1\right)
          \le C_\beta (N/m)^4 m^{-1/704}
          \le C_\beta K^{-1/2}.                                \tag{233}
\]
For the first sum use all at most $(N/m)^4$ cubes and for the second at most $(N/m)^8$ ordered pairs, with the displayed weights. The last inequality uses $N/m\le128 K^2$ and $m\ge K^{8190}/128$. No estimate on a general test depending on a disjoint slab has been assumed.

### 41.4 The limit, its variance and total variation

**PROVED.** For the untrimmed cube absolute summation of the sixth power with one extra distance factor proves $|\operatorname{Var}(W_N)-v|\le C_\beta/N$. Indeed the fraction of base sites lost at displacement $x$ is at most $C\min(1,|x|_\infty/N)$. The same count with $K$ cuts and at most $C/K$ missing fraction proves $|\sum E Y_i^2-v|\le C_\beta(K/N+1/K)$. In the characteristic argument of (225) use (233) and the Taylor bound
\[
                 |e^{ix}-1-ix+x^2/2|\le C |x|^{8/3},
\]
by the cubic estimate below one and the quadratic estimate above. The sum of the $8/3$ moments costs $C_\beta K^{-1/3}$. The removed sites cost at most $C_\beta |t| K^{-1/2}$ in expected characteristic difference. Thus
\[
          E\big| E[e^{it W_N}\mid\mathcal P]-e^{-t^2 v/2}\big|
                    \le C_\beta(1+|t|^4) N^{-1/24576}.          \tag{234}
\]
The extra cost for the Gaussian Taylor factors is $O_\beta(t^4/K)$ by the second moment bounds.

Both the variance floor and the smoothing step use a modified part of §40.4. Choose interior links in direction 2. On each such link $q$ the sum of the $D$'s has dependence $-\beta b'\cdot q$ plus a constant, where $b'$ is the sum of the **two** staples in the 12 plane. Indeed each interior square receives its four quarter weights and direction 2 never occurs in the subtracted orientation 13. The density of $q$ given the other links is still proportional to $e^{\beta b\cdot q}$ with the six-staple $b$. On the same small-neighborhood event $|b'|\ge1$. Conditional variance of the unnormalized term is bounded below uniformly on compact positive coupling intervals by Haar domination. Summing over the separated interior links and averaging gives $\operatorname{Var}(W_N)\ge c_\beta$, hence $v\ge c_\beta$.

For Fourier decay the two vectors need not be parallel. In the coordinate $s$ along $b'$ the density is proportional to
\[
 \sqrt{1-s^2}\,e^{\beta b_\parallel s}
        \int_{S^2} \exp(\beta\sqrt{1-s^2}\,b_\perp\cdot \omega)\,d\omega .
\]
The multiplicative factors after the square root are bounded above and below. Their first derivatives are bounded by $C_\beta(1+(1-s^2)^{-1/2})$. Thus the density still vanishes at the endpoints and has uniformly integrable first derivative. The compactness and variance arguments of §40.4 give the same three bounds for the good-link transforms, now with $1\le|b'|\le2$. The chosen neighborhoods avoid the past and again a positive fraction is good outside an exponentially small event. Therefore the conditional subprobability on this event's complement has the same integrable envelope of order twelve. Take the geometric mean with (234) as there, to bound expected density error in supremum norm by $C_\beta N^{-1/49152}$. To avoid a further power loss in **total variation** use the following refinement of this interpolation. In place of the geometric mean take the smaller of the two bounds to power $3/4$ using (234) and to power $1/4$ using the envelope, multiplying the resulting factors. Keep 32 rather than twelve high-frequency link factors in §40.4, so the envelope has power 32. Then $(1+|t|)^3(1+|t|)^{-8}$ is integrable. The expected supremum error is at most $C_\beta N^{-1/32768}$. Integrate through $|x|\le N^{1/98304}$ and use the two second moments outside. Both costs are at most $C_\beta N^{-1/49152}$. Restore the discarded probability. This proves (226).

## 42. Uniformity all the way up the bare coupling axis

**PROVED on paper.** The dependence on an upper bound for $\beta$ in (226) can be eliminated. In fact we can observe the three independent diagonal differences together. Use the three-dimensional Euclidean space $D_*=\{d\in\mathbb R^4:\sum d_i=0\}$. Define the field $\mathsf D_x\in D_*$ by
\[
       d\cdot \mathsf D_x=\sum_{i<j}(d_i+d_j)V_{ij,x},\qquad
       \mathsf W_N=N^{-2}\sum_{x\in[0,N)^4}\mathsf D_x ,
\]
where sums of sites are over integers. For **all $\beta\ge1$**, all $N\ge8$, every ergodic translation-invariant state, and any coordinate time, there are numerical constants $c,C$ such that
\[
 \boxed{\displaystyle
    c\le v_*\le C,\qquad
    E\big\|{\cal L}(\mathsf W_N\mid\mathcal P)
                   -{\cal N}_{D_*}(0,v_* I)\big\|_{\rm TV}
                      \le C N^{-1/81920} .}                    \tag{235}
\]
Here $v_*$ is the infinite sum of covariances of the projection on **any** unit $d$, and can depend on the state and coupling. Also (226) itself holds with numerical constants throughout $\beta\ge1$. A single difference of two planes in (226) is not required to be a projection of the three-dimensional array. Use the component variance in a state mixture. For $0<\beta<1$ the same statements hold with constants allowed to depend on a positive lower bound for $\beta$. This is a distribution estimate for the **unmodified field** with its original local action terms. At any scale $N$ the tests on both sides may be chosen after specifying the coupling and box. There is no restriction to a bounded list of polynomial measurements of the sums.

### 42.1 A uniform Fourier estimate for the tilted sphere

**PROVED.** Suppose a selected link $q$ has density proportional to $e^{\beta b\cdot q}$ relative to probability Haar on the unit three-sphere, $|b|\le6$. For real $b'$ with $|b'|\ge c_0>0$, the scalar $\beta b'\cdot q$ has a unimodal density bounded above by $C_{c_0}$ uniformly for $\beta\ge1$. In particular the variance is bounded below and the characteristic modulus at $t$ is bounded above by
\[
                   \min\{e^{-c\min(t^2,1)},C/|t|\}.             \tag{236}
\]
There is no restriction on the angle between $b,b'$.

To prove it use the coordinate $s$ along $b'$, and set $a=\beta b_\parallel$, $c'=\beta |b_\perp|$, $\lambda=\beta |b|$, $r=(1-s^2)^{1/2}$. Integrating the uniform two-sphere in §41.4 along one coordinate, which is uniform on $[-1,1]$, gives unnormalized density
\[
                  e^{as}\frac{\sinh(c'r)}{c'}
\]
up to an absolute constant, with the continuous convention at $c'=0$. Its logarithm is concave since $\log\sinh$ is increasing and concave and $r$ concave, with $\log r$ in the limiting case. The normalizing integral is at least $c e^\lambda(1+\lambda)^{-3/2}$ by integrating the coordinate along $b$ in an interval of width comparable to $(1+\lambda)^{-1}$ below one, using the untilted density proportional to $\sqrt{1-s^2}$. For $\lambda\ge1$ the numerator is at most
\[
 C e^\lambda\min(r,1/c')\exp[-\lambda(r-c'/\lambda)^2/2].
\]
Use the squared chord of the unit vectors $(s,r)$ and $(a,c')/\lambda$ in the exponent. If $c'\ge\sqrt\lambda$ the prefactor after $C e^\lambda$ is at most $1/\sqrt\lambda$. Otherwise use $r\le \lambda^{-1/2}+|r-c'/\lambda|$ and the Gaussian. For $\lambda\le1$ all bounds are immediate with constants. Hence the normalized density in $s$ costs at most $C(1+\lambda)$, and division by $\beta |b'|$ proves the uniform density assertion.

A density with maximum $M$ puts at most $1/2$ its mass in any interval of radius $1/(4M)$, so the variance floor follows. Its total variation as a function is at most $2M$ by unimodality, giving the second Fourier bound by integration by parts. For the first, represent the density by its horizontal level sets, which are intervals. This is a probability mixture of uniform interval laws, with mixing weight the interval length times the level differential. Intervals of length below $1/(2M)$ have total weight at most $1/2$. On each of the others the uniform characteristic modulus $|\sin(t l/2)/(t l/2)|$ is at most $1-c_M\min(t^2,1)$ for length $l\ge 1/(2M)$, by Taylor at zero, strict inequality on compact subintervals away from zero and decay at infinity. This proves (236). The scale factor $\beta$ in the reading is essential to this argument.

### 42.2 A good event independent of the Fourier direction

**PROVED.** Choose disjoint sparse interior sets of links in **each** of the four orientations, with all their staple neighborhoods disjoint, each set of cardinality at least $c N^4$ for sufficiently large $N$. One can use a grid of step eight and cycle orientations along one coordinate. For a selected link of orientation $i$, let $b_{ij}$ denote the two-staple sum in plane $ij$, with the convention making the plaquette real parts linear in the selected link. Call the link good if all six staple quaternions lie within distance $\epsilon$ of one common unit quaternion, for a sufficiently small fixed $\epsilon>0$. This event uses only the other links. On it for a unit $d\in D_*$,
\[
                 b'_i=\sum_{j\ne i}(d_i+d_j)b_{ij}
\]
differs by at most $12\epsilon$ from $4d_i$ times that quaternion, since $\sum_{j\ne i}(d_i+d_j)=2d_i$. At least one $|d_i|$ is at least $1/2$. For such $i$ the good links have $|b'_i|\ge1$. For the single reading of (226) use direction 2 and just the two staples as before.

Outside an event of probability at most $C e^{-c N^4}$ a positive fraction in each orientation is good, uniformly in $\beta\ge1$. On bounded coupling intervals use the disjoint neighborhood argument of §40.4 with a smaller ball. At large coupling, if all six plaquette chords are at most $\epsilon$, the selected link itself is a common reference since $2 S_p$ is the squared distance from the selected link to the corresponding unit staple. Thus each bad link witnesses at least one neighboring $S_p\ge\epsilon^2/2$. These sets of faces are disjoint. For any $k$ specified bad links use the union over at most $6^k$ choices and the product exponential bound in §36.1 to get $(C e^{-c\beta})^k$. For clarity, in an arbitrary Gibbs state the product estimate follows by the same separated-copy expansion there with $H=\exp((\beta/8)\sum_{p\in D} S_p)$ for the whole specified finite set $D$, taking the period large enough that its copies share no face. It costs $C^{|D|}$. Summing over subsets of at least half of any selected orientation proves the high-coupling assertion above a fixed numerical threshold. These two cases give the common event. It does not condition on the selected links.

### 42.3 The vector law and iteration

**PROVED.** For each unit $d$ the projected reading is a bounded linear combination of the differences of §36.3, because the sum of its six coefficients is zero. Its absolute self bound of sixth power and all needed local moments have numerical constants. This follows from (79), the decomposition by single replacements and the last part of §36.1. Thus (227)–(234) are uniform in $d,\beta\ge1$. In (234) take $d=t/|t|$ and scalar frequency $|t|$ for a vector $t\in D_*$. The limiting covariance matrix commutes with all permutations by the absolutely convergent displacement sum and symmetry of the state. Extended by zero on constant vectors it has constant diagonal and constant off-diagonal entries, hence is $v_* I$ on $D_*$. It has a uniform lower bound by the conditional variance sum on the good links from §§42.1–2 and a uniform upper bound by absolute summation.

Restrict the conditional law to the good-fraction event. For **every** vector frequency use a suitable orientation as above, dropping the other characteristic factors by modulus at most one. Equation (236) on a fixed fraction of $N^4$ links at argument $|t|/N^2$ yields an integrable envelope $C(1+|t|)^{-64}$ by the proof of §40.4. The event itself was independent of $t$, as required for inverting one subprobability. For the expected absolute characteristic error combine this envelope to power $1/4$ with (234) to power $3/4$ and include the exponentially small discarded probability. The frequency bound is integrable in three dimensions and gives expected supremum density error at most $C N^{-1/32768}$. Integrating over a ball of radius $N^{1/163840}$ and using the uniform second moments outside gives $C N^{-1/81920}$. This proves (235), including bounded sizes by enlarging $C$. With a single direction-2 staple test the one-dimensional calculation of §41.4 gives the asserted uniformity in (226).

**PROVED, actual iteration.** Observe $k$ such cubes in increasing time order, with all the links used by each preceding reading in the past of the next cube. For example leave one extra time step between the last site of one cube and the first of the next, allowing for the face supports. Transverse placements can be arbitrary and the sides $N_i$ need not be the same. The joint law of the initial past and the $k$ readings differs in total variation from the law of that past times $k$ independent Gaussians of covariance $v_* I$ by at most
\[
                             C\sum_{i=1}^k N_i^{-1/81920}.       \tag{237}
\]
Replace the last reading by the Gaussian kernel, condition on its past and use (235), then proceed backwards. For a mixture use the common random component variance known to the initial past. In particular at equal sides $N$ the error vanishes even for $k=o(N^{1/81920})$ and on successive doublings one can sum through arbitrarily many observations at a cost $C' N_1^{-1/81920}$. These are estimates on nonlinear tests of joint readings and the whole initial past. They apply to any cutoff sequence with $\beta\ge1$, including boxes increasing like the inverse lattice spacing. No independence between different parts of the original field was assumed.

## 43. Simultaneous reading of an adjacent array

**PROVED on paper.** We can remove the ordering restriction in (237) for a grid. Let $\mathcal B$ be any $k\ge1$ cubes from the grid of side $N$ in the nonnegative time half, with the initial cut at time zero. Use disjoint half-open sets of sites, **no gaps**, and translate $\mathsf W_N$ to each. The link supports at common walls can overlap. In the same states as (235), with numerical constants for all $\beta\ge1$,
\[
 \boxed{\displaystyle
 E\left\|{\cal L}\big((\mathsf W_{N,b})_{b\in\mathcal B}\mid\mathcal P\big)
                  -\mathcal N_{D_*}(0,v_* I)^{\otimes k}\right\|_{\rm TV}
                 \le C k^{8/3} N^{-1/204800}.}                 \tag{238}
\]
The component convention for mixtures still applies. This estimates nonlinear tests of a four-dimensional grid with arbitrarily many cubes in the same time slab. The small power is a cost of the proof. For a useful asymptotic statement the right side must tend to zero. In particular any fixed power of $\log N$ cubes is allowed, or $k=\lfloor N^{1/600000}\rfloor$. No uniform lower bound on a physical mass is asserted.

### 43.1 Comparison on a smooth test in growing dimension

**PROVED.** Identify the $k$ copies with $\mathbb R^{3k}$ in orthonormal coordinates. Let $f$ be any measurable test bounded by one, allowed to depend also on the initial past. Convolve in the $3k$ coordinates with a centered independent normal of covariance $\delta^2 I$, $0<\delta<1$, calling the result $f_\delta$. Each coordinate derivative through order three costs at most $C_j\delta^{-j}$ uniformly in the dimension, by integrating the absolute derivatives of the one-dimensional normal kernels. The error in the quadratic Taylor formula with increment $y$ is at most
\[
                           C\delta^{-8/3}\|y\|_1^{8/3},
\]
using the third-order bound for $\|y\|_1\le\delta$ and the direct bounds for the function and polynomial otherwise. Here $\|y\|_1$ is the coordinate sum of absolute values. The same bounds hold after any further independent averaging by translation.

Take $K,m$ and the $K$ retained slabs per cube of §41.3. Use the same trimming within each cube, ordering slabs by their time and taking **all cubes at that time together**. The filtration includes every previous slab. If there is a gap, the conditional errors at the earlier cut cannot increase by the tower property. Equations (231) and (232) apply also to products of two different real unit projections from §42. Each one has (227) and (228). In the proof use the nonnegative square of their sum with the respective coefficients. The close-pair estimate uses Hölder and the two separate moment bounds. The separation estimate pairs the isolated projection with the other times the bounded reflected test. For cube positions offset by a noninteger multiple of $m$, the near proof uses a union of two translated meshes. Each small cube still has only a bounded number of neighbors within 12 small sides. The far proof uses distances between centers in units of $m$, so the same cut works when these distances are not integers (enlarge the thresholds 12 and 4 by one if needed, retaining a spatial extent below $16m$ in the near case). This also covers the offset caused by trimming when $N$ is not dyadic.

Write $Y_i$ for the vector of retained increments at a common time, zero in inactive coordinates. In the following bounds $a,b$ index real coordinates. Summing (233) over coordinates and pairs yields
\[
 \begin{split}
 \sum_{i,a} E|E[Y_{ia}\mid\mathcal F_{i-1}]|&\le C k K^{-1/2},\\
 \sum_{i,a,b} E|E[Y_{ia} Y_{ib}\mid\mathcal F_{i-1}]-E Y_{ia}Y_{ib}|
                                                   &\le C k^2 K^{-1/2},\\
                 \sum_i E\|Y_i\|_1^{8/3}&\le C k^{8/3} K^{-1/3}.
 \end{split}                                                   \tag{239}
\]
For the last line, a time row of $k'$ cubes has $K$ increments with at most $3k'$ active entries of norm $O(K^{-1/2})$, and the sum of $(k')^{8/3}$ is at most $k^{8/3}$. The same last line holds for independent centered Gaussian replacements with covariance $v_*/K$ on each active coordinate.

The sum of the **absolute entrywise** errors of the unconditional second moments relative to those replacements costs $C k^2(1/K+K/N)$. For entries in one cube, count overlaps as in §41.4, comparing each full slab with the fraction $1/K$ of the limiting displacement sum, then subtract missing sites. At displacement $x$ the total counting error divided by $N^4$ is at most $C(1/K+ K|x|_\infty/N)$. This also bounds the error for off-diagonal entries within one cube, whose full displacement sums are zero. For entries in different cubes, a displacement must leave the original cube, costing at most $C |x|_\infty/N$ after summing over the common slabs, since the starting sites belong to disjoint slabs. Use the absolute first spatial moment of the sixth power for all entries. This proof does not replace a sum of absolute errors by a signed variance difference.

Replace the increments from last to first. The argument of the Taylor coefficients before each replacement consists of earlier increments, initial data and independent later Gaussians. Conditioning and (239) bound the linear and quadratic terms by the corresponding derivative bounds times the errors just estimated. Restoring the discarded sites costs at most $C k\delta^{-1} K^{-1/2}$ by the variance bound. Since $K/N\le K^{-1}$, the resulting comparison for $f_\delta$ costs at most
\[
                        C k^{8/3}\delta^{-8/3} K^{-1/3}.        \tag{240}
\]

### 43.2 Removing the smoothing one cube at a time

**PROVED.** Choose the interior links of §42 in each cube, avoiding the other cubes' reading supports and the initial past. Condition on all remaining links. Then the random contributions from selected links to the different cubes are independent. This remains true when the original readings share wall links since those are fixed. In each cube on its good-fraction event the conditional density in three dimensions has gradient bounded by a numerical constant, by Fourier inversion with the envelope of §42.3, now conditioning on all unselected links. The location of this density may depend strongly on the observation. Its second moment **after averaging** is bounded by a numerical constant by the unconditioned variance.

Compare one such conditional distribution with its translate by an independent Gaussian of standard deviation $\delta$ in each component, averaged over that Gaussian. On a ball of radius $L$ the integrated density difference is at most $C L^3\delta$ by the gradient bound. Outside it the expected cost is at most $C/L^2$ by the second moments. The bad event costs $C e^{-c N^4}$. Take $L=\delta^{-1/5}$. Summing the one-cube changes in the conditional product costs $C k(\delta^{2/5}+e^{-c N^4})$ after averaging. The comparison Gaussians satisfy the same bound by the variance floor and ceiling. This argument did not require Fourier inversion in $3k$ variables with dimension-dependent constants.

Taking $\delta=K^{-1/10}$ in (240) gives $C k^{8/3} K^{-1/15}$. The smoothing loss costs $C k K^{-1/25}$ up to the exponential error. As $K$ is comparable to $N^{1/8192}$, these imply (238). Indeed the tests used here may be arbitrary jointly measurable functions of the past and the array. Their total variation supremum is the expected conditional total variation. To see the reverse inequality to the trivial upper bound, take nested finite partitions from a countable generating algebra on the array, choosing each sign measurably in the past on each partition, then refine and use approximation of measurable sets in finite measure. Small $K,N$ are covered by the trivial bound.

**PROVED, a limitation on detection by these readings.** In an ergodic state the total variation distance between the joint law of the initial past and the array and the product of their true marginals is at most twice the bound in (238). Marginalize the comparison and use the triangle inequality. Applying separate measurable postprocessings cannot increase the distance, by testing inverse images. In particular a sequence of tests based on this array, even with discontinuous changes of normalization and a bounded test of the whole past, cannot have a fixed nonzero excess joint probability over the product on the above size sequences. This is specific to what the array retains. It does not bound an unbounded renormalized moment merely by rescaling the observed values.

## 44. A massless check in the observed field

**PROVED counterexample to reading a gap off (235) or (238).** A tensor spectator would already invalidate a general spectral deduction. Here the fluctuating energy differences can be built from the massless field **itself**. Use the four-dimensional massless real lattice Gaussian of §21.5, covariance the inverse of the positive nearest-neighbor Laplacian. Instead of $\mathsf D$ take the three-component reading on the same $D_*$ given by
\[
        d\cdot \mathsf L_x=\sum_{j=0}^3 d_j
                 \sum_{\pm}(\phi_{x\pm e_j}-\phi_x)^2 .         \tag{241}
\]
It is mean zero. It obeys (235) and (238) for a fixed strictly positive variance constant of its own with past consisting of all vertices in the half-space. There is no positive energy gap.

Here are details of the transfer of the arguments and the one replacement needed. The reflections were proved in §21.5. The transfer construction, carrier and PH1 plateau bounds only need the mirror properties. Their proofs apply first to bounded functions in this probability space and then to these local polynomials by $L^2$ approximation, since the separated norms are bounded by the ordinary norms. Translation ergodicity follows since the covariance tends to zero by the integrable Fourier density. In detail joint characteristic functions of two finite arrays at growing separation tend to their product by the Gaussian formula, giving mixing first on finite spans of their exponentials, dense by Fourier uniqueness, then by approximation. Coordinate signs and differences under exchanges give the sixth power by §21.5 and decomposition into differences. All local moments used in (227) are finite. Thus the proofs through (234) and (239)–(240) apply. The one-site support enlargement in those proofs is still sufficient.

For the new density step select interior sites of spacing at least six. Conditional on all unselected sites their values are independent normals of variance $1/8$ and mean the neighbor average. This follows also by applying the discrete Laplacian at each such site to the covariance. The deviation from the neighbor average is orthogonal to every other site, and its variance is $1/8$ by the same identity. In the sum over a cube the dependence on each selected site is linear, because the quadratic term has coefficient $4\sum d_j=0$. The coefficient vector before normalization is
\[
         -4\,\operatorname{proj}_{D_*}
                   \big(\phi_{x+e_j}+\phi_{x-e_j}\big)_{j=0}^3 .
\]
With probability at least $1-Ce^{-cN^4}$ the sum of its outer products over the selected sites dominates $cN^4 I$ in that cube. To see this, partition selected centers into disjoint triples. Condition on all vertices **except** the eight neighbors of each selected center, this time including the centers among the conditioned sites. The free neighbors are pairwise nonadjacent, so by the same covariance argument their fluctuations are independent normals of variance $1/8$. In an orthonormal basis of $D_*$ the coefficient vectors are then independent isotropic normals with fixed nonzero variance and arbitrary means. For a triple consider the matrix with those three rows. Conditional on the other rows, the probability that one row lies within distance $a$ of their span is at most $C a$, using any unit normal to the span and the bounded one-dimensional Gaussian density. By the union bound, with conditional probability at least $1/2$ all three distances exceed a sufficiently small fixed $a$. On that event the inverse matrix has column norms at most $1/a$ by the defining equations for the columns, hence the matrix has smallest singular value at least $a/\sqrt3$. The triple events are conditionally independent. The exponential Markov calculation of §40.4 proves the stated probability uniformly in the means. The event about the outer products depends only on neighbors, so it is measurable in the original conditioning with the centers free.

On this event the conditional block normal has all covariance eigenvalues at least $c>0$, after the factor $N^{-2}$ on the reading. This gives the variance floor and the integrable Fourier and derivative bounds of §§42–43. The unconditional second moments give the same tail bounds as there. Thus the two total variation estimates follow. Meanwhile the linear field itself has a nonzero axial pair bounded below by $c n^{-2}$, by the spectral formula of §21.5 without the sine factors on the frequency cube $[1/n,2/n]^3$. Even the difference (241) sees massless correlations. Choose $d$ supported on two spatial axes with opposite weights and take a different axis for time. Gaussian pairing gives twice the sum of squared two-gradient covariances with the corresponding signed weights. At time $n$, same-axis gradients have leading magnitude $2/(4\pi^2 n^4)$ for either choice of signs, and different-axis ones are $O(n^{-5})$, by the second-difference calculation of §25.3 applied to the scalar Green kernel. Thus this pair has a strictly positive $n^{-8}$ leading term. Exponential decay on positive energies bounded away from zero cannot give either lower bound.

**FAILED physical inference.** For a four-dimensional block the variance normalization in (235) is $N^{-2}$ on the sum. A separated pair at one fixed multiple of the side from a field with bare pair $|x|^{-8}$ would contribute only $O(N^{-4})$ to the covariance of two such normalized sums. Indeed there are $O(N^8)$ pairs of sites and the two normalizations cost $N^{-4}$. The complete fluctuation law can therefore become Gaussian and independent in the sense proved here while the first separated term of physical interest is still there. This check also explains why a change of the charge or of high moments in a world such as findings 82–83 is not excluded by (238). The fixed-plaquette tilt, link equation and conditional densities in §§36–42 use the specific Wilson action. They do not assert that the record's modified weights have those identities.

**PROVED, size of its prediction on a wall.** In this Gaussian example take the time axis outside the two spatial indices of the difference in (241). Move a cube of side $N$ to start $N$ steps in front of a site mirror. For its sum divided by $N^2$, the variance of prediction from the **single wall** is comparable to $N^{-4}$. Indeed conditional on the wall the two Gaussian halves are independent. In spatial Fourier variables the covariance at time difference $n$ is $e^{-|n|\omega}/(2\sinh\omega)$ as in §21.5. The projection of a variable at time $n>0$ onto the linear wall space has multiplier $e^{-n\omega}$, since this gives exactly its covariance with the wall. Bounded multipliers here belong to the wall space by approximation in the finite spectral measure. The inner product of projections on opposite sides equals their original covariance, so their residuals are independent of each other and the wall by Gaussianity. Hence the prediction variance is the reflected pair of the normalized sums. It costs $O(N^{-4})$ by the absolute eighth power. Move the cube further out to distance $K N$ for a large fixed integer $K$. By the uniform angular expansion of the gradient pairs used above, continuity of their leading coefficients and strict positivity on the axis, all pair displacements now have connected covariance at least $c_K N^{-8}$ for large $N$. The reflected pair can only decrease on moving out by the positive time transfer. This proves the lower bound at the original distance. The corresponding upper bound from (79) in the Wilson case is $C N^{-2}$ by reflected Cauchy–Schwarz, leaving two powers in this variance.

## 45. Relative entropy of the measured array

**PROVED on paper.** Rare outcomes require additional control. A small probability of exceptional boundary data by itself would not control a likelihood ratio. In the setup of (238) let $Y$ denote the full array and $\gamma$ its product Gaussian comparison. In an ergodic state, writing relative entropy in nats,
\[
 \boxed{\displaystyle
     I(Y;\mathcal P)+D_{\rm KL}({\cal L}(Y)\,\|\,\gamma)
       = E\,D_{\rm KL}({\cal L}(Y\mid\mathcal P)\,\|\,\gamma)
                      \le C k^{5/3} N^{-1/819200}.}             \tag{242}
\]
Use $N$ above a fixed numerical size to fit the sparse sets below. This bounds the entire mutual information with the preceding half-space, including all its links, for the specified measured data. For a mixture take conditional information given the component and average the component entropy bound. The statement does not apply to all the links in a future box.

### 45.1 Conditional densities on the exceptional event

**PROVED.** Condition as in §43.2 on the unselected links, including the past. Let $f_b$ be the conditional density of one cube's vector. We show
\[
                 E(\log^+\|f_b\|_\infty)^2\le C                 \tag{243}
\]
uniformly. On the good-fraction event of §42.2 this follows from the Fourier envelope. We need a rougher bound involving a random condition number for the remaining links.

Use six disjoint groups of selected centers per cube, each with four links per orientation, all with the same disjoint staple neighborhoods as before. For each group $G$ put
\[
       r_G=\min_{d\in D_*,\,|d|=1}
                   \max_{e\in G}\left|\sum_{j\ne i(e)}
                                (d_{i(e)}+d_j)b_{i(e)j}(e)\right|.
\]
For sufficiently small numerical $r>0$,
\[
            \Pr\{r_G\le r\}\le C(1+\beta)^6 r^9,\qquad
            \Pr\{r_G\le r\}\le C e^{-c\beta}.                   \tag{244}
\]
For the first take a net of at most $C r^{-3}$ on the unit sphere of the three-dimensional space, using a maximal separated set and disjoint balls. The expressions are Lipschitz in $d$ with numerical constants. For each net point choose $i$ with $|d_i|\ge 1/2$, and then $j$ with $|d_i+d_j|\ge1/3$ since the sum over $j$ equals $2d_i$. In the corresponding plane of each of the four direction-$i$ links choose the opposite parallel edge of one staple. This edge appears in just that staple of the six. With all other links fixed its quaternion appears through multiplication by fixed unit quaternions and possibly inversion, hence by a Haar isometry. For the displayed combination to have length at most $C r$, the edge must lie in a Euclidean ball of radius $C' r$ after an isometry and translation. The Haar mass is at most $C''r^3$ by the area of a spherical cap, also for off-sphere centers by using any point of the intersection as center and doubling the radius. Its conditional density is bounded by $C(1+\beta)^{3/2}$ by the normalizer estimate of §42.1 applied to its own six-staple tilt. The four chosen edges belong to disjoint neighborhoods and cannot occur together in a plaquette. Multiply these four bounds and sum over the net. This argument estimates the unconditional probability of an event measurable on the unselected links, as needed. For the second bound in (244), if all links in the group are good, the calculation of §42.2 gives $r_G\ge1$. Use the one-bad-link bound of that section and a union bound over the fixed group.

Taking a geometric mean of the two bounds in (244) absorbs the polynomial in $\beta$. Thus $r_*=\min(1,\min_G r_G)$ is positive almost surely and $\log(1/r_*)$ has every fixed moment bounded uniformly. At each vector frequency one link in each group has $|b'|\ge r_*$. The density estimate before (236) with the explicit factor $1/|b'|$ and unimodality bound the conditional Fourier modulus for the whole cube by
\[
                   \min\big(1,C N^2/(r_* |t|)\big)^6 .
\]
This integrable bound proves existence of the density and $\|f_b\|_\infty\le C(N^2/r_*)^3$, even off the good-fraction event. On the latter exceptional set the logarithmic $N$ cost is harmless by its exponentially small probability. This proves (243).

### 45.2 From density bounds to information

**PROVED.** Let $p$ be the conditional density given the past and $g$ the Gaussian density. Given the additional unselected links the density is the product of the $f_b$ since only disjoint interiors remain random. Thus
\[
             E\int p(y)(\log^+p(y))^2\,dy\le C k^2
\]
by conditional Jensen on the convex function $x(\log^+x)^2$ and (243). Convexity follows by differentiation on $x>1$ and the zero right derivative at one. Also $\||Y|^2\|_{4/3}\le C k$ by (227) and the rectangle extension. By the variance bounds, $|\log g(y)|\le C(k+|y|^2)$. On $p>g$ the inequality $g\log(p/g)\le p-g$ gives
\[
   p\log(p/g)\le (p-g)(1+\log^+p+|\log g|).
\]
Drop the nonpositive part on $p\le g$. Hölder with respect to the joint probability of past and $Y$ bounds the resulting expectation by $C k$ times the fourth root of $E\int(p-g)_+\,dy$, since $(p-g)_+/p\le1$. Use (238) to obtain (242). The equality in (242) follows by adding and subtracting the logarithm of the marginal density. Convexity bounds its relative entropy by the finite conditional bound, and negative parts of integrals of likelihood times log likelihood are bounded by $1/e$ against the reference probability. This justifies the split.

**PROVED, repeated slabs.** For successive full grid rows of $k$ cubes each, the error measured as joint relative entropy to the product of the initial past law and the independent comparison Gaussians is at most $C n k^{5/3}N^{-1/819200}$ through $n$ rows. The last site's support in a row reaches only the cut for the next row. Use the log density chain rule, or the same logarithm splitting successively. Conditioning on the initial past and preceding observations costs no more on average than conditioning on the complete corresponding half-space by Jensen. This is a bound per observed row at unlimited length. The normalization by number of rows cannot be dropped from this consequence.

**FAILED as an estimate on the separated physical stress.** Equations (238) and (242) refer to the recorded sums. The exceptional-set proof uses the Wilson conditional law and the six staples. It cannot be applied to a sum after replacing it by its predictor from another slice, since its interior link density then disappears. Even for the original sums, the small relative entropy in (242) permits the algebraically smaller separated response computed in §44.

**PROVED, the massless check also passes (242).** In §44 retain one fixed triple of centers in the density argument. If its row matrix has smallest singular value below $r$, one of the three row distances to the span of the others is below $\sqrt3\, r$ by the inverse-column calculation there. Thus the probability is $O(r)$ uniformly in the conditional means used to test the neighbors. Singular matrices have probability zero by the same argument. Calling the smallest singular value capped at one $r_*$, the conditional Gaussian covariance of a cube given the unselected field dominates $c N^{-4} r_*^2 I$ from just this triple. Its density is at most $C N^6 r_*^{-3}$, with a uniform constant instead on the good-fraction event of §44. This proves (243) exactly as above, using the exponential tail of $\log(1/r_*)$. All moment and total variation bounds needed for §45.2 were proved in §44. Thus the loss of information holds even when these same quadratic fields have a strictly positive massless tail of order eight. This is an obstruction to inferring a spectral interval from the information estimate alone.

## 46. The part that can reach a wall at nonzero spatial momentum

**PROVED on paper.** Return now to a fully separated measurement, retaining the normalization by a **separated** pair. There is no variance at a coincident point in its bound. This addresses the nonconstant transverse direction suggested in [row 2752, §§37–38](drafts/push/2752.md#L257) for a family of additive future readings. The wall predictor is allowed to be an arbitrary function. We do not assume that deleting patches preserves its relative norm.

Use grid spacing $m$ and the shears of §29 at any coupling. Write $U_i=O^{0i}$, $i=1,2,3$ and
\[
            H_n(p)_{ij}=-\sum_{x\in\mathbb Z^3}
                     e^{ip\cdot x}G_{U_i U_j}(n,x) .
\]
Use principal grid frequencies $p$, $r=|p|_2$. Let $a$ be the amplitude in (197). Then
\[
 \boxed{\displaystyle
 \sum_{L=8,16,32,\ldots} L^3
     \sup_{L\le n\le 4L}\sup_{p}
       \big\|H_n(p)-2\pi^2 a(L)\, r\,p p^t e^{-nr}\big\|
                                                        \le C P .} \tag{245}
\]
In particular the possible nonsummable matrix has rank at most one and is **longitudinal** in the three spatial indices. The supremum precedes the sum. It permits a different momentum at each distance, including $p$ of size $1/L$ at every doubling, and no averaging over a line, plane or cone. This is stronger in the transverse sector than a separate uniform sum at each fixed $p$.

**Proof.** At $n$ in the indicated interval sum the error in (186) over spatial grid sites. A shell of Euclidean spacetime radius $D\ge L$ costs at most $C D^{-3}(e_D+|a(D)-a(L)|)$, where $e_D$ is its normalized supremum error. Indeed it has at most $C D^3$ spatial sites. After multiplication by $L^3$ these costs sum in both dyadic indices by the same geometric series with one jump of $a$ at a time as in (194). This works uniformly in $n,p$. The continuous spatial transform of $-\partial_n^2\partial_i\partial_j(n^2+|x|^2)^{-1}$ is $2\pi^2 r\,p_i p_j e^{-nr}$. For the scalar transform one can use (176) and its evaluation at $x=0$, which gives $2\pi/n^2$ before normalizing, together with the Fourier factor $(2\pi)^3$. The differentiated kernel and its transform are integrable. Periodize this transform at $p+2\pi k$ since these are the spatial samples. The sum has the prescribed grid Fourier coefficients by inversion. The terms with $k\ne0$ cost $C e^{-c n}$ uniformly for principal $p$. This proves (245).

**PROVED, a half-space estimate in operator norm.** Let $\mathcal P$ contain all links on or behind the time-zero plane. In grid units take deterministic vector coefficients $f_t(x)$ with
\[
  L\le t<2L,\quad
  \sum_{t,x}|f_t(x)|^2\le1,\qquad
         p^t\widehat f_t(p)=0 \quad\text{a.e. for each }t .
\]
Real coefficients suffice. Put $Z_f=\sum_{t,x,i} f_{t,i}(x)\tau_{m(t,x)}U_i$. For grid $\ell^2$ coefficients this is a well-defined $L^2$ limit by (79) and absolute summability, allowing the finite contact variance solely for its definition. The estimates are
\[
 \boxed{\displaystyle
    \sum_{L=8,16,\ldots} L^2
              \sup_{f}\|E[Z_f\mid\mathcal P]\|_2^2\le C P,\qquad
    \sum_{L=8,16,\ldots} L^3
              \sup_{\substack{f\\ \text{one time slice}}}
                   \|E[Z_f\mid\mathcal P]\|_2^2\le C P .}        \tag{246}
\]
Indeed reflection positivity bounds the variance by the reflected pair. Its matrix in spatial frequencies is $H_{s+t}(p)$ in the two time indices, with the minus sign from $U_i$. Plancherel and the transverse condition remove the leading term in (245). The error times $(\sum_t\|f_t\|_2)^2$ costs at most $L$ times the supremum error, or that error alone on a single slice. This proves (246). The same conclusion holds with the local difference condition $\sum_i\sin p_i\,\widehat f_{t,i}=0$, allowing compactly supported curls. Indeed the remaining dot against $p$ costs at most $C r^3|\widehat f_t|$, so the remaining multiplier is at most $C P r^7e^{-2Lr}\le C P L^{-7}$. Without either transverse condition one still has a single-scale bound $C P L^{-2}$ or $C P L^{-3}$ respectively, by the maximum of $r^3e^{-2Lr}$.

This controls in particular any test of retained wall patches with second moment one, before or after independent random deletion of any fraction, by conditioning and Cauchy–Schwarz. The whole wall is included. The gain over all scales is absolute. It is not a relative contraction bound on the surviving projection. Labeling $p$ itself “transverse to time” would be insufficient here. The extra cancellation in (246) requires a polarization perpendicular to the **spatial** momentum, not just nonzero spatial momentum.

**FAILED upgrade by normalizing the prediction.** A slowly changing state could have a tiny overlap with every one of these linear future probes. The quotient by its own predicted variance could then consume the entire bound in (246). In particular (246) is not a proof of fractional erasure in the setting of (140) of row 2752. Nor does it supply the size of the $N^{-4}$ signal in §44. It is a direct estimate of what the field transmits to the strongest allowed past test in these polarizations.

## Work checkpoint

* **Scope and revisions.** [Source hashes](work/source-revisions.sha256) identify the inputs. The [job snapshot](drafts/push/2753.md) stays as supplied. The first continuation added §§13–20, the second §§21–32. This one found 2,590 lines and resumed at §33. All Wilson estimates use probability Haar, unit quaternions, half the fundamental trace and lattice units. The wall parameter $b$ is $\beta t$ of row 2669. The findings list changed during this continuation. Its earlier SHA-256 was `71fe2e663cdb9b029fd7181ad5bf00f3ea17dc1b71d70a7acf3e296e60c760c3`. The manifest now records the version through finding 95. Items 82–83 were consulted for scope. Finding 95 was noticed during bookkeeping and motivated the choice of measurement in §46. It is not a proof premise.
* **PROVED on paper.** For (79), (87), (109), (119), (124)–(125) on local pairs and (135)–(163), use the fixed-spacing lattice inputs in §21. The estimates (88), (94), (99), (105), (108), (110)–(118) and the curvature part of §28 are finite-lattice results with the stated geometry. The band law (123) concerns a density in spatial momentum in the volume-first theory. Equations (136), (146), (154), (157) are successively the small-momentum sector relative to energy, transverse lines, the complementary line, and the transverse plane. The even-direction mixed moment estimate in §29.4 and the sign in the last line of (160) are important for the plane. The algebra of (156) also has an unrun Lean draft in [ShearSign.lean](work/ShearSign.lean). No new numerical proof step, kernel run, independent referee or comparison release replay.
* **FAILED or skipped.** The prices (10),(13) fail at isotropic one. The pressure estimates keep an extensive term. The degree-eight subtraction suggested after §20 was set aside because even degree four was uncontrolled on a physical wall. (111) now bounds that term but still has the spatial count. (88) does not give the sharp AREA-TG constant or a bound for arbitrary overlapping rectangles. The ordinary finite cube has no automatic diagonal positivity. Neither a physical gap nor a continuum stress identification follows. The earlier [WallPrices.lean](work/WallPrices.lean) covers finite comparisons in §§5–9 only and is unrun. Earlier [rational arithmetic](work/rationals.py) and [log](work/rationals.log) document those estimates. The [price](work/prices.py) and [row](work/row.py) scans were guides, with [prices.log](work/prices.log) and [row.log](work/row.log). The first price scan overflowed above the 1.5 entry. The guarded continuation reports search-interval exits at 2 and 2.3 in [prices-tail.log](work/prices-tail.log).
* **PROVED on paper, current continuation.** §33 closes the previous inverse eighth moment question using §32. §§34–35 bound the distance from the massless dispersion and determine the possible nonsummable scalar and shear contributions. §§36–40 give absolute sums, wall and distribution bounds with explicit regular-coupling qualifications. §§41–42 remove those qualifications for diagonal differences and give a uniform estimate for the three components. The fixed-spacing inputs are the all-mirror note and PH1. All new estimates are analytic. No release, kernel or independent review was run.
* **New continuation through §46.** (226) holds with constants independent of all $\beta\ge1$ by §§42.1–2. The wall result is §39. The adjacent-array comparison is (238), with the conditional relative entropy and mutual information in (242). The massless counterexample in §§44–45 concerns the readings themselves. [BlockRates.lean](work/BlockRates.lean) contains some polynomial and rational steps from §§33–43 as an unrun draft. No theorem depends on an asserted computation. The new proofs use no numerical process, independent review or replay of the release. The common constants are not certified usable finite-size numbers.
* **Open, next decision.** The next field to estimate is the prediction of a diagonal difference sum on a parallel wall one side away, **before** normalizing that prediction by its own variance. Equation (79) gives an upper bound of order $N^{-2}$ for the variance with the sum normalization of (226), whereas §44 proves order $N^{-4}$ for the massless energy example. For Wilson the first unproved step is control at the smaller scale on a physical block. For a start, compare the single-wall projection with the reflected pair after subtracting the common local noise. Equality for the Gaussian in §44 uses conditional independence given an infinite wall, not supplied for general Wilson states by the finite Markov property. In a finite time strip use the two bounding walls together for exact conditional independence and try to keep that projection in the volume limit. The link smoothing in §§42–45 applies before the projection only. The older short-distance comparison in §26 stops at a power of the bare coupling. No estimate on a normalized implementing stress or gap follows. The separated transverse estimate (246) has no contact term. Its sum allows the normalization of the target to vanish as the radius grows. For a relative deletion estimate as in row 2752 one must still control the variance in the denominator. Further work is warranted.

## Sources and scope of reading

**CITED, read directly.**

* Arthur Jaffe and Edward Witten, [Quantum Yang–Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf), §4, p. 6, definition of the gap and the problem paragraph. The opening judgment concerns that formulation.
* Sky Cao, Ron Nissim and Scott Sheffield, [Dynamical approach to area law for lattice Yang–Mills](https://arxiv.org/pdf/2509.04688), §2, Definition 2.1 and Theorem 2.3 with the conditioning argument on pp. 3–4. Credit for the layer viewpoint. Their uniform spin-correlation premise is not assumed here.
* The supplied [Wilson Yang–Mills comparators](_releases/OpenAI-YM-20261104/README.md), “What the comparators verify”, and the associated [verification notes](_releases/OpenAI-YM-20261104/NOTES.md). Read as statements of scope, without importing any existence, matching, or spectral result. No comparator was run.

**CITED, primary paper not read in full or not accessible.**

* Bergfinnur Durhuus and Jürg Fröhlich, [A connection between ν-dimensional Yang–Mills theory and (ν−1)-dimensional, non-linear σ-models](https://doi.org/10.1007/BF01222514), Theorems 1.2–1.3 via Cao–Nissim–Sheffield §2. Read the bibliographic abstract and the latter account. The proof above constructs its transfer directly.
* Kévin Rémondière, [Zenodo 25694870](https://doi.org/10.5281/zenodo.25694870), Theorem 1.1, §§3 and 6 as located by the supplied [27 December reading, §11]( _math-tools/coverage/scan-2026-12-27.md#L405 ) and [Equal-occupation detours for quaternion rotations](_math-tools/tools/equal-visits.md). The primary paper and its exact title were not retrievable here. “Equal-occupation detours” is the title of the library note. The reading raised the path cancellation issue and gave the negative cyclic example rederived in §12. No result about the one-period model, insertion probabilities or positive history expansions was imported.
* Zain Khan, [Reducing the Four-Dimensional SU(2) Yang–Mills Mass Gap to a Finite-Box Inequality](https://github.com/zainkhan20078-spec/yang-mills-mass-gap-attempt/blob/1d284b2a4f3fb6a4ffd0407a2b10fc3101ee3d98/Zain-Khan-Yang-Mills-paper.pdf), §3, Lemmas 3.1 and 3.3, via [Steklov comparison for a tilted sphere](_math-tools/tools/tilted-ball.md). The PDF was inaccessible. Section 10.2 here proves the single-site bound using the interior vector field from row 785. No Steklov result is used.

**CITED, supplied research notes read at the indicated places.** Links are to the local snapshot. Names or row numbers refer to the credits in that record, with no priority claim.

* [Findings 1–83](drafts/push/README.md), especially 1, 27, 28, 56, 82 and 83, and the opening of the [strong-endpoint yardstick](record/FINISH.md#L73), for orientation only. The old $0.816009490$ price concerns a different expansion and a different conclusion. This note does not claim to extend that neutral expansion.
* [Row 834](record/library/gap-arealaw2-opus.md#L150), §§3.3–4.4 on the conditional wall, and [row 1984](record/library/gap-dia-fable.md#L25), §§1–2 and the limits in §§3, 6, on losing relative phases. The path calculation in §§2–6 of this note uses the Wilson pairing on the whole operator.
* [Row 785](record/library/gap-vmf-lip.md#L57), Theorem V, §1 and §2 through Corollary V1, the explicit ball flux proof and the finite influence method attributed there to Dobrushin. The proof of the two needed estimates is included in §10.2.
* [Row 2669](drafts/push/2669.md#L457), §4.6, especially (4.9), for the one-wall reading and the proposed flat-spin picture. [Row 2732](drafts/push/2732.md#L268), §4.9, construction and invisible slabs. [Row 2744](drafts/push/2744.md#L39), §14.1, the two-point limitation. Only the questions and negative controls were taken from these passages. In particular there is no use of an asserted Ising critical exponent or continuum comparison.

**CITED, additional sources for §§13–18.** The local working papers are identified by the supplied job credits and section, without attributing personal authorship to anyone not named in them.

* Alexander Ross Cohen, [A spectral gap for the Langevin dynamics of anisotropic SU(2) lattice Yang–Mills theory in three and four dimensions](https://doi.org/10.5281/zenodo.25644014), §7, pp. 28–38, Theorem 7.1 and Lemmas 7.2–7.8. Primary text inaccessible. I read [the marking note](_math-tools/tools/marked-layer-gap.md), especially “Why it works”, [title record](_math-tools/coverage/2026-12-26.md#L2802) and [authorship record](drafts/arxiv-scan-2026-12-26.md#L338). The paired infimum split suggested the marking in §13.5, which is proved there. No planar gap, transport estimate or condition from that manuscript is assumed.
* [Row 2658, Wilson vacuum and the diffusion comparison](drafts/push/2658.md#L477), §§1154–1157, especially (2867), (2870)–(2873), and §§1168–1169, 1171, (2899)–(2901). Read directly on conditional erasure, free curl coordinates, and the problem of controlling an antisymmetric difference between two time slices. The pin sets in (36) differ from (2901), which remains open.
* [Row 2719, A bound on Wilson's measure that light fails, and the next plan](drafts/push/2719.md#L40), §2, (4)–(10) and §3.2, (14)–(15). Read directly on mixed finite differences on a drift cutoff and exponential weights in the link index. The energy and adjoint arguments here are in §§13.4 and 15.
* [Row 2677, What can a preparation bound tell us about a Yang–Mills vacuum?](drafts/push/2677.md#L656), the moving-frame calculation (26) and free curl projection. Read the indicated passage directly. The growing-support field equations, the free-face boundary condition and total variation argument here are in §§14 and 16.
* [Row 2691, What the three-dimensional proof gives for four dimensions](drafts/push/2691.md#L111), Theorem 48, the intact-wall limitation following (132) and §29, final growing-patch question. Read these passages directly for scope. Its physical buffer and worst-pin conclusion are different from the smaller buffer and averaged estimates here. No release bound was imported.
* [Row 2672, The price of sharing, many sites, and the Yang-Mills measure](drafts/push/2672.md#L6276), N2.1, (N2.1), Lemma N2a and [N2, (F2)](drafts/push/2672.md#L6376). Read directly for the corner signs and the reflection argument for rectangular sums. The spectral profile and frequency-band summation in §17 are derived here. I did not use the continuum claims or the outside papers cited by that note.

**CITED, sources for the continuation in §§21–32.** The preceding reading list belongs to the earlier installments. No external paper was needed as a new proof premise beyond the lattice results read in the following supplied derivations.

* Codex, [Four-dimensional port of all-mirror positivity](record/library/am1-port.md), §§2–8, especially the common period after (17) and the separation in §8. Read directly. Also read the diagonal geometry in Claude, [The price of sharing, many sites, and the Yang–Mills measure](drafts/push/2672.md#L5584), L.7 Lemma 1. The latter passage supplies the split-volume caveat. The full all-mirror input is from the former derivation.
* Codex, [PH1 — Phases, components and clustering](record/library/ph1.md), definitions, Theorem 1 and Lemmas 2–5, especially (2)–(4) and (8)–(12). Read directly. Only the lattice reflection, translation and transfer consequences are used. Also read Codex, [The spectral cube cone](record/library/cone-o6.md), §§2–4, for the two-reflection argument in continuous time before locating the discrete proof in PH1. No continuum cone is an input.
* Ethan Sussman and Levent Alpoge, with Claude and Codex credited for the text, [YM4 outline, pinned source](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2084-L2883), lines 2084–2883 and [lattice carrier and plateau argument](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L3195-L3751), lines 3195–3751. Also their [YM3, part I](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM3/YM3_I.tex#L78336-L78969), IV-29-15, IV-29-28, IV-29-36, IV-29-40 and IV-54-16/17 as identified in the all-mirror note, in particular lines 78336–78969 for the exchange and determination arguments. Known here through the supplied record, with the proofs used above read in the first two entries. The links identify upstream credit, not a claim to have verified the original manuscripts.
* Claude, [The integrated curvature bound (GD-T) after k block steps](record/library/gap-gdt-fable.md#L125), row 1955, §§4.1–4.3, 6.1–6.2 and 9.2–9.3. Read those passages directly for the Gaussian feature factorization, the mixed-path problem and the proposed sharp rectangle estimate. §22 uses a finite angular compression and a second transfer direction. No diffusion or martingale theorem from §9.2 is invoked.
* Claude, [The interacting return, (GD-T-1) part (b)](record/library/gap-return-fable.md#L59), row 1962, §3.1, the three properties and the scope of the rectangle question. Codex, [Row 1969, the time reserve on the bare Wilson torus](record/library/gap-conj-astra62.md#L394), (3a) and the all-layers argument leading to (3d), and Claude, [Check of row 1969](record/library/gap-conj-astra62-check-opus.md#L91), §§5–7. Read these pieces for the distinction between an estimate for sufficiently large even cubes and a size-uniform one. The trace ratio and its numerical reserve from that approach are not used as premises.
* Codex, [Attack on the neutral transfer spectrum](record/library/gap-solve26-astra62.md#L38), row 1231, “The spectrum seen by an elementary plaquette on the growing cube”, (3)–(6). Read directly for the use of bounded-interval moment convergence to resolve a spectral band. Section 27 uses a spatial Fourier density, a different field and its own estimates.
* Codex, [A gap seen in the angles of one stress pair](drafts/push/2730.md#L49), row 2730, §2 up to (6), and [One undifferenced stress pair on a lattice diagonal](drafts/push/diagonal-pair.md), row 2742, §§1–2 and §5 through the discussion of the shifted far wall after (7). Read directly for the placements and the distinction between a bare lattice difference and a matched implementing tensor. Neither angular criterion nor its continuum hypotheses enter the estimates.
* The search also inspected the library pointers [Two-mode isolation by a half-lattice polynomial](_math-tools/tools/reflection-modes.md) and [Periodize the linear Gaussian projection before summing errors](_math-tools/tools/linear-chaos-periodization.md). They were not used for their arguments or results. In (83) the two terms are the actual two preimages of a sublattice character. The profile in (81) comes directly from the transfer. The primary items behind those two pointers were not consulted.

**CITED, sources for §§33–46.** The argument in these sections uses the following places in addition to the numbered steps of this same job. Reading claims in the previous lists refer to the respective installments.

* Arthur Jaffe and Edward Witten, [Quantum Yang–Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf), §§3–4, pp. 5–6. Read the formulation directly again for the judgment in the summary.
* Codex, [Four-dimensional port of all-mirror positivity](record/library/am1-port.md), §§2–8, in particular the site-cut chessboard proof and lower tangent (4) in §4, and [PH1 — Phases, components and clustering](record/library/ph1.md), Lemmas 2–5 and 7, especially the first two sharp inequalities of (4), (6), (13) and the component disintegration. Read these lattice arguments directly. The upstream credit and pinned links are in the list for §§21–32. The use of the carrier here includes its cubic error on rescaling. No continuum theorem of the records is assumed.
* Codex, [RO1 — O(4) covariance](record/library/ro1.md), Lemma 4 statement and the angular extension and coefficient argument around (4.7)–(4.10), Theorem 6 through (6.4) and its conclusion. Read those passages directly. They supplied the related complex rotation and harmonic restriction ideas. Upstream credit in that note is to Ethan Sussman and Levent Alpoge with Claude and Codex for the text, [YM4 outline, angular method](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L28888-L29916), lines 28888–29916, and [two-point method](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L30268-L30502), lines 30268–30502, known through the record. The lattice comparison of four charts at growing imaginary angles is proved here in §34.1.
* Codex, [row 1222, The spatially homogeneous action and its low-energy spectral weight](record/library/gap-solve24-astra62.md#L399), opening through (24) and following measure selection. Read directly for the pressure-averaging idea and comparison of scope. The one-face bound needed here is derived in this job in §§1, 8 and 10.1.
* Supplied [findings, items 82–83](drafts/push/README.md#L184), read directly for the two negative controls. The fourth-order and counterexample calculations here use no claim about the modified Wilson laws in those findings. The remaining arguments, including the normal comparison, moment interpolation and the use of conditional Fourier smoothing, are given directly in the text. No external numerical data or unexamined library entry serves as a proof premise.
* Codex, [What to try next, a fresh look in four sessions](drafts/push/2752.md#L257), row 2752, current decision and §§37, 37.1 and 38, especially (137)–(140) and the question of fractional deletion. Read directly after [finding 95](drafts/push/README.md#L202) appeared. This prompted the choice in §46. No strip estimate, calibration assumption or erasure theorem from that report is used in (245)–(246).

