# VT44. Spreading a center twist in two normal directions

17 December 2026 UTC. Lead44, OpenAI GPT-6.3 Astra max. Working argument on the ordinary four-dimensional isotropic pure SU(2) Wilson law, probability Haar, plaquette action $\beta(1-\operatorname{Re}P)$ with half trace. This uses [FK36 (3)](fock36.md), [RA37](angle37.md), [TW37](twist37.md), [YS43](yshift43.md) and the interpolation in [NT43](neutral43.md). The changes below let the axes depend on links being moved. Freezing those links incorrectly, even on an exceptional set, need not preserve Haar measure.

## 1. Statement

On an even spatial cube $n^3$ take the actual stationary physical Perron transfer $R$. Write $\omega_B$ for the minimum, over the three single flat flips, of the probability overlap of the stationary two-endpoint law on gauge orbits at lag $B$ and its flip on just the second endpoint. At $\beta\ge2$, $n\ge 4$, put
$$
       H=\min(n,\sqrt\beta),\qquad
       D=(\beta n^2/H^2)\log(2H).
$$
There is an integer $B\asymp H$ such that, for absolute $c,C>0$,
$$
  1-\|R^B|_{\rm charged}\|\ge c e^{-CD},\qquad
  \omega_B\ge c e^{-CD},\qquad
  W_{xt}(n^4)/W(n^4)\ge c e^{-CD}.                              \tag{1}
$$
The last ratio is the ordinary one-twist partition ratio of [LC43](liftcheck43.md). Any coordinate pair can be used. The charged space is the sum of the seven nonzero flat electric characters. In particular at $n\ge\sqrt\beta$ the exponent is $O(n^2\log(2\beta))$, versus $O(n^2\sqrt\beta)$ in TW37. At every lag $k$ and after every wait the return ratio on that space is at most $(1-ce^{-CD})^{k/B}$. This still allows extremely slow charged states. It gives no uniform physical loss on the neutral space.

Here is the main geometric issue. To place nearly Abelian flux in a plane perpendicular to a twist, one needs nearby rotation axes to agree after transport to squared accuracy $O(1/\beta)$. Transporting each axis along a single long tree needlessly spends a length factor. Interpolation controls the axes but might destroy the change of variables. We reserve distinct routes for the transport of each contributing direction and rotate their links about the direction actually being transported. This costs more on the reserved links but there are few of them. The price is paid in an average over their positions.

## 2. A rectangle estimate under an arbitrary endpoint weight

Use either the ordinary $n^4$ torus or the stationary slab of length $B$ with endpoint weight $|f(U_0)f(U_B)|$ normalized by its mass at least $1/2$, $f$ any real gauge-invariant unit vector. Write $Q$ for either law. Restore the unfixed link gauges on the slab. For any fixed $p\ge2$ and any coordinate rectangle of both sides at most $b\le\min(\sqrt\beta,n/8)$, lying strictly inside the slab in the second case,
$$
                   \|1-P_{\rm rect}\|_{p,Q}
                         \le C_p b^{3/4}/\sqrt\beta .              \tag{2}
$$
The rectangle need not be at a distinguished point. We only use fixed moments, including $p=16$.

Let the displaced side be a spatial segment of length $m\le b$, and let the displacement $l\le b$ be spatial or temporal. On the two end slices replace that segment by the unnormalized average $Y$ of the paths that first go up a height uniform in $0,\ldots,h-1$ on a third, spatial, axis, traverse the segment at that height and descend. Take $h=\lfloor\sqrt b\rfloor$. This makes sense also for short $m$. The error on either slice has $p$-norm at most $C_p\sqrt{mh/\beta}$ by the area bound of RA37 (2), Jensen and bi-invariance. That area bound also holds on the ordinary cube by RA37 (6) with just one path, $w\le n$, and integration against a Gaussian. Thus it suffices to move $Y$ with straight rails joining the endpoints.

For clarity we give the details that remove the endpoint and logarithmic losses. Fix a real unit coordinate $F$ of $Y$. The paths are simple, of length at most $3b$, and the sum of squared link inclusion probabilities is at most $2h+m/h\le C\sqrt b$. For constants $0<c_0<1$ sufficiently small, put
$$
                  t=c_0\sqrt\beta/b^{3/4}.
$$
Use the crossing in the displacement direction, with kernel $T=MKM$ in temporal gauge. For $t\le |v|\le e^2t$ there are real features $U_\pm$ with crossed pairing at least $T(X,Y')\exp(v(F(Y')-F(X))-d)$ and equal-sign pairings bounded in absolute value by $T(X,Y')e^d$, where
$$
                       d=C(t^2\sqrt b/\beta+\beta^{-12}).
$$
Here $Y'$ denotes a slice configuration. Indeed $t\ge c_0\beta^{1/8}$, so at large $\beta$ the Taylor degree $J=\lceil A(|v|+\log(2\beta))\rceil$ in YS43 (3) is $O(|v|)$, with absolute implied constant for large enough $\beta$. Use the frozen polynomials there with signs $\pm$ and argument $v(F(z)-F(X))/2$. An ordered derivative of $F$ costs at most the probability that one path contains the indicated links, with zero for repeated links. In the differentiated Taylor polynomial the assignments to $j$ classes cost at most $\binom{k}{j}j^{k-j}(C|v|)^j$ at order $k$, summed to at most $(C J)^k$. Use independent path samples per class and across the two sides. In the absolute contraction sum the first coordinate has mean at most $C\sqrt b$ choices by the squared inclusion sum. Bound each further choice by $12b$ even when a path reappears. Thus the nonempty price relative to the exact exponential is at most
$$
            C J^2\sqrt b\,\beta^{-1}\exp(C J^2 b/\beta)
             \le C'c_0^2/b .
$$
The empty term has relative error $O(\beta^{-12})$ by YS43 (3). Choose $c_0$ small so the total error is below $1/2$. This gives the stated comparisons by the polarized Gram identity. They multiply for different original-time translates on a spatial cut, because the derivatives use disjoint link sets. These auxiliary path choices do not make the Wilson translates independent.

On a temporal cut, operator Cauchy–Schwarz for the two features bounds the norm of the tilted crossing by $e^{2d}\|T\|$. Concatenation gives an exponential moment at most $2e^{2ld}\le C$ under the endpoint weight for either sign, by contraction on the unmarked portions. On the ordinary torus and for spatial rectangles under the endpoint weight, use the smoothing in RA37 §2. Here are the details for the latter, including the return normalization.

On an ordinary $n^3\times N$ torus use **all** $N$ original-time translates on the cut of length $n$, choosing a coordinate and a sign separately per translate. For the ordinary cube estimate use just one translate instead. Write $J_0$ for their count. On the path endpoints at crossing $k$ apply the simultaneous rotations of RA37 (5) with successive independent Poisson multipliers $r=e^{-1/l}$, starting at identity. Each component's mean multiplier is $r^{2(k-1)}$ by endpoint covariance. Jensen with coefficient $t r^{-2(k-1)}$ restores the original tilt. On changing variables, one smoothing is inserted between consecutive crossings, and the half smoothings on the exterior are absorbed by the projected return. The remaining vertex projection commutes with the marks. As in RA37 (5)–(6), Schatten Hölder with exponent $n$ on each marked step and $n/(n-l)$ on the return gives a ratio at most
$$
 e^{2J_0 l d}
 \left(\frac{\operatorname{Tr} T^n P_* S^n}
             {\operatorname{Tr} T^n P}\right)^{l/n}
                 \le \exp(C J_0).
$$
Here $P$ is the full gauge projection, $P_*$ omits only the $2J_0$ endpoint gauges and $S$ is their Poisson average. In the numerator $r^n\le e^{-1}$ bounds each missing gauge density by an absolute constant against Haar. Each crossed feature costs two equal-sign norms by Cauchy–Schwarz. The equal-sign kernel bound passes to the trace of the integer power by positive smoothing and pointwise domination in absolute value. This is why no projection may be dropped for free.

Average over independent signs and coordinates. For any quaternion $z$, $\tfrac14\sum_i\cosh(tz_i)\ge \cosh(t|z|/2)$ by convexity in the square. For the $N$ translates this gives the $N$-fold product of the gauge-invariant marks $\cosh(t|Y_l-Y_0|/2)$ in the gauge with straight rails. Take $N$th roots and let $N$ tend to infinity at fixed $n,\beta$. The spectral radius argument in RA37 (7) bounds the norm of this single mark between physical normalized half powers by $C$. It therefore bounds its expectation under the slab weight at any interior time by $2C$. The one-translate estimate gives the same bound directly on the ordinary cube. This proves (2) by taking moments and restoring the two original segments. Bounded initial values of $\beta$ are covered by the diameter.


## 3. An interpolation whose controlling transports survive the move

Let $S$ be the largest power of two at most $H/256$ and take $B=16S+2$. Assume $S\ge s_0=1024$ for the moment. Work on the slab interior $1,\ldots,B-1$ including all spatial sites, or the full four-cube. Name the two normal axes $x,t$ and the remaining axes $y,z$. Only positive links in directions $x,t$ will change. On the slab only edges with both endpoints in the interior may change.

Make a product grid of mesh between $S$ and $2S$ in all directions, including the two time ends of the interior on the slab. For a period or interval length $m$ use $\lfloor m/S\rfloor$ parts with integer lengths differing by at most one. Halve each interval at a rounded midpoint until the nominal mesh $s$ reaches $s_0$, then refine directly to unit lengths. On level $s$ all lengths lie in $[s,2s]$. Use lifted coordinates in individual cells. The last ratio $2s_0$ is an absolute constant.

At each coarsest vertex take an independent standard three-dimensional Gaussian vector. On a refinement set $H_v$ at each new vertex to the multilinear interpolant of the preceding corner vectors transported to $v$ in the adjoint representation, using the paths specified below. Keep all old vectors. Coefficients on a face use just the same face on both cells. A positive link $U_{vw}$ transports a color at $w$ to $v$ by $\operatorname{Ad}_{U_{vw}}$, with the inverse for travel from $v$ to $w$.

For a level-$s$ parent $a$ reserve one pair of transverse coordinates $(y_a',z_a')$, independent of the field.

* Choose $y_a'$ in the forward half-open $y$ grid interval from $a$, congruent to $s/2$ modulo $s$ in representatives $0,\ldots,n-1$. Start the periodic partitions at zero. Each interval has length at least $s$. These sets of slots are disjoint across levels, and across distinct $y$ intervals at fixed level.
* Color the $(x,t)$ grid so that two different grid points of coordinate distances at most $4s$ in both directions have different colors. At most $100$ colors suffice by greedy coloring since grid spacings are at least $s$. Choose $z_a'$ by adding the color numbered from zero in the forward $z$ interval from $a$, of length at least $s_0$. Thus all parents sharing a slot have disjoint normal neighborhoods of radius $2s$ in the maximum norm.

For each nontrivial contribution from $a$ to a new vertex, travel from $a$ to the slot in $y,z$ order, then to the target normal coordinates in $x,t$ order, then to the target in $y,z$ order. Use the local lifts, including for negative runs, with no alternative long wrap. At fixed parent the normal runs lie on a tree consisting of an $x$ line and $t$ branches. The route depends only on the two vertices. All paths have a bounded number of runs, of length $O(s)$. Tangential links are untouched and may be shared arbitrarily.

For any prescribed real edge angles $\phi_e$ in the two normal directions set
$$
                U'_e=\exp(\phi_e A_e)U_e.                          \tag{3}
$$
On a reserved normal tree edge take $A_e$ at its **positive tail** to be the unit direction of the parent vector transported by the slot route to that tail. In a negative tree traversal this includes crossing the edge itself. Equivalently right multiply that link by the exponential about the already determined axis at its head. Use a fixed unit vector at the parent if its vector vanishes. On all other normal edges use the direction of the final $H_v$ at the positive tail $v$, with the same fallback.

For each Gaussian draw this is a bijective Haar-preserving map. Process the levels from coarse to fine and each tree in outward order. Its source direction uses only earlier edges and the unchanged ones. On the current link there is a left or right translation with a fixed axis conditional on earlier variables. The transported parent direction remains exactly unchanged because the rotation fixes it. By induction all interpolation vectors stay unchanged, even at a cancellation. The remaining links, which are never read by any path, can therefore be translated last. This proves the triangular assertion and gives the inverse by negating the angles. No model of independent Wilson links is used. In particular, (3) does not require the current axis at the positive tail to be independent of the current link when written as a left multiplication.

## 4. The cost of the reserved routes

Use $\|\cdot\|_p$ for a norm in the link law $Q$ and take the Gaussian second norm first, denoted by $\|\cdot\|_G$. For fixed links each $H_v$ is centered Gaussian with $\|H_v\|_G\le\sqrt3$ by convexity and isometry. On every level, for every pair $v,w$ adjacent on that grid at distance $d$ with straight transport $P$ from $w$ to $v$,
$$
             \left\|\|H_v-\operatorname{Ad}_P H_w\|_G\right\|_p
                  \le C_p d/\sqrt\beta\quad (H=\sqrt\beta).       \tag{4}
$$
For general $H$ replace $1/\sqrt\beta$ in this bound by $1/H$. Indeed the initial bound divided by length is $O(1/S)$. As in NT43 (8), couple the corner weights identically in the three perpendicular coordinates and monotonically along the refined edge. The probability of changing parent corners is $d/h$ for parent edge length $h$. That comparison costs at most the previous maximum per length times $d$. With either outcome the path discrepancy is a bounded number of rectangle swaps of side lengths at most $16s$ by rearranging the coordinate runs into a fixed order, canceling backtracking. Equation (2) bounds its contribution by $C_p s^{3/4}/\sqrt\beta$ before division by $d$. Since $s/d\le 2s_0$, the sum of errors per length is bounded by $C_p\sum_s s^{-1/4}/\sqrt\beta\le C_p'/\sqrt\beta$. This proves (4). Only the coarsest term needs $1/H$ in place of $1/\sqrt\beta$.

Normalizing does not cost a power of the mesh. At any one vertex expand the convex interpolation into paths from its at most sixteen coarsest corners. The total weight per corner is the usual multilinear weight by reproduction on nested grids. Replace each composed transport by the same fixed coordinate-ordered path for that corner and vertex. At each scale a bounded number of rectangle swaps reduce the path from the fine vertex to its ancestor to coordinate order, by appending the next coarser route and sorting the resulting bounded list of runs. The lengths involved are at most $16s$ since partial displacements stay in the ancestor cell and slot deviations are at most $2s$ per coordinate. The $L^p(Q)$ norm of the Gaussian second norm of this replacement error is at most
$$
                  C_p\sum_s s^{3/4}/\sqrt\beta
                       \le C_p\beta^{-1/8}.                       \tag{5}
$$
This uses deterministic weights and Minkowski, without a union over all paths or the volume. The replaced vector has conditional covariance at least $I/16$ by independence of the starting Gaussians. With $p=16$ in (5), except with probability $O(\beta^{-2})$ the original covariance is at least $I/64$, by testing each unit projection and using the common bound for the error. No common good event on the entire lattice is necessary.

Put $J_v=H_v/|H_v|$ with the stated fallback. Conditional on good covariance at $v$, for any other centered Gaussian vector $K$ linear in the same Gaussians, normalization gives
$$
     \mathbb E_G|J_v-\widehat K|^2
             \le 4\mathbb E_G(|H_v-K|^2/|H_v|^2)
             \le C\,\mathbb E_G|H_v-K|^2 .
$$
Use Hölder with exponent $5/4$ on the inverse square, integrable in dimension three, and the fixed tenth Gaussian moment for the difference. Use the diameter otherwise. Thus the mean squared covariant difference of $J$ on any unit edge is $O(H^{-2})$. For a reserved edge at level $s$ the mean squared discrepancy $\mathbb E|A_e-J_v|^2$ is at most $C s^2/H^2$: connect the parent to its tail by the slot route, telescope the unit-edge comparison, and use the transported parent. The norm estimates include the independent Gaussians.

To count how often this larger price is paid, randomly translate the **angle profile** over an interior square of order $S^2$ in $x,t$. At any level, each $O(s)$ by $O(s)$ parent neighborhood contains $O(s)$ normal edges from one such tree: there are at most $(2s_0+1)^2$ possible child normal coordinates per cell including the last refinement. Hence in a normal window of side $O(S)$ there are at most $C(S/s)^2(n/s)^2 s$ reserved edges at that level. For each fixed edge the mean of its squared angle under a uniform profile translation is at most $C S^{-2}\sum_{x,t,i}\phi_i(x,t)^2$, where $i=x,t$ and the sum is in one normal plane. In combination,
$$
 \mathbb E\sum_e\phi_e^2|A_e-J_{\mathrm{tail}(e)}|^2
       \le C n^2 H^{-2}\sum_{x,t,i}\phi_i(x,t)^2
                    \sum_s s^{-1}
       \le C' n^2 H^{-2}\sum_{x,t,i}\phi_i(x,t)^2.                 \tag{6}
$$
A fixed edgewise worst-case estimate on the reserved set would be insufficient.


## 5. A two-dimensional flux and the sign of the comparison

Build a fixed edge form in an $x,t$ square of side $S+3$. On the dual lattice start at a face $p_*$, choose the endpoint distance $k$ uniformly from $S/2,\ldots,S$ and $u$ uniformly on $[0,1)$. At step $j\le k$ the dual site relative to the start is $(\lfloor uj\rfloor,j-\lfloor uj\rfloor)$. Average the unit path current over both choices, rotate it to a primal edge form with the orientation giving curl equal to divergence, and multiply by $\pi$. Extend the same form $\phi$ to every transverse pair, zero in the transverse directions. For $\mu$ the endpoint distribution,
$$
 d\phi=\pi(\mathbf1_{p_*}-\mu),\qquad
   \sum_p\mu(p)^2\le C/S^2,\qquad
   \sum_{x,t,i}\phi_i(x,t)^2\le C\log(2S).                       \tag{7}
$$
Indeed the total flow at each step is at most one, each edge at step $j+1$ carries at most $1/j$ for $j>0$, and every final atom has probability $O(S^{-2})$. The sums in (7) are on one plane. Translate the square by a uniform independent shift over $S$ choices along each axis, keeping its support with at least a two-link margin in the slab interior. All these choices fit. The placement of the twisted stack can change in this average.

Let $\chi_p=-1$ on the stack of $p_*$, $+1$ elsewhere. Use (3) with both signs of $\phi$ and the same axes. For a face with original product $P$ transport its four inserted axes to the initial corner using the **original** prefixes. For an inverse edge the prefix includes that inverse, and the angle has negative orientation. Put $a_i$ for the signed angles, $Z_i$ for the transported axes with nonzero angles, $Z$ for $J$ at the corner, $M=\sum |a_i|$, $E=\sum |a_i||Z_i-Z|$. The new products are $V_\pm P$ with $V_\pm=\prod_i\exp(\pm a_i Z_i)$. For $\rho_p=\pi\mu(p)$ in normal planes and zero otherwise,
$$
 |V_\pm-\chi_p|\le E+\rho_p,\qquad
 |\operatorname{Im}(V_++V_-)|\le C M E .
$$
For the first bound telescope to the common axis and use (7). For the second expand each exponential as scalar cosine plus signed axis times sine. In the sum only even subsets survive. The empty subset is real, and for each subset of size at least two its value on the common axis is also real. Replacing one axis at a time therefore costs $C M E$. In particular the controlled quantity is the **sum** of the two action changes. Using $1-\chi_p\operatorname{Re}V_\pm=|V_\pm-\chi_p|^2/2$ gives
$$
 2\operatorname{Re}P-\chi_p\operatorname{Re}((V_++V_-)P)
       \le C\big(\rho_p^2+E^2+M^2|1-P|^2\big).                   \tag{8}
$$
The linear change against the imaginary part of $P$ must be canceled before applying this estimate.

Telescope the comparison of each $Z_i$ with $Z$ along the at most four unit edges, using (4) after normalization and (6) for the discrepancy of its actual axis. Each edge occurs in boundedly many faces. The estimate (2) at unit size applies to $P$ since all affected faces are interior. Summing (8), with $S\asymp H$, gives
$$
 \mathbb E\,[\mathcal S_\chi(U'_+)+\mathcal S_\chi(U'_-)
                         -2\mathcal S(U)]
 \le C \beta n^2 \left(S^{-2}+H^{-2}\log(2S)\right)
 \le C' D .                                                       \tag{9}
$$

On the periodic cube for each fixed auxiliary choice, product Haar preservation and Jensen give
$$
       \frac{W_{xt}}{W}
          =\mathbb E_Q e^{\mathcal S-\mathcal S_\chi\circ U'_\pm}
          \ge\exp\left(-\mathbb E_Q[\mathcal S_\chi\circ U'_\pm-\mathcal S]\right).
$$
The left side does not depend on the location of the stack by a link sign change. Choose a placement, Gaussian draw and sign with the cost in (9). This proves the partition assertion.

## 6. Charged energies, including states with small support

Take $f$ in a single nontrivial character and $x$ such that it is odd under a flat $x$ flip. If $d=1-\langle f,R^B f\rangle<1/2$, the slab mass $Z_f=\langle |f|,R^B|f|\rangle$ is at least $1-d$. The ordinary path density relative to product Haar contains boundary Perron factors, spatial half weights and $|f_0 f_B|$. All are invariant under a flat flip at either boundary. The path density with the stack sign inserted has **the same mass** because flipping the $x$ seam on every slice after the twisted crossing changes it to the original density. Write $Q_\chi$ for this normalized twisted law. The map (3) fixes both endpoints. Consequently for each auxiliary choice
$$
 D_{\rm KL}((U'_\pm)_*Q\,\|\,Q_\chi)
          =\mathbb E_Q[\mathcal S_\chi\circ U'_\pm-\mathcal S] .
$$
The endpoint factors cancel even for an unbounded $f$, since both laws are supported where they are positive. The event $f_0 f_B<0$ has probability $\epsilon=(1-(1-d)/Z_f)/2\le d/2$ on the image, and $1-\epsilon$ under $Q_\chi$. Zeros have zero weighted mass. By the binary entropy inequality as in TW37 §4 and (9),
$$
              (1-2\epsilon)\log((1-\epsilon)/\epsilon)\le CD
$$
for one auxiliary choice. This proves (1) for every real $f$ and hence by reality and character orthogonality for the whole charged space. For the overlap set $f=1$ and project both laws to the endpoint orbits. The first has the stationary joint law and the second has its output flipped. Data processing, the affinity lower bound $\exp(-D_{\rm KL}/2)$ by Jensen and the squared-affinity upper bound twice the overlap by Cauchy prove (1) for $\omega_B$. For bounded $H$ take $B=1$, count the $n^2$ negative faces at cost $2\beta$ each and use the same comparisons without a change of variables, increasing absolute constants. The physical-time statement uses positivity and the spectral theorem on the stationary process, infinite time first at fixed cutoff, with no matching premise.

## 7. Reversal test and limitations

[TH44](theta44.md) would require a twist ratio at most $\exp[-c(n/s)^2]$ on larger cubes if a projected seed passed at $s$. The lower bound here has the same area power with a much larger price at large coupling and so does **not** contradict that requirement. For the prescribed profile the full-law comparison already has a matching logarithmic cost on large boxes by [OT44 §5](outside44.md). Integrating out interior links before measuring the discrepancy could decrease it. A lower bound on a fully observed divergence need not hold on the endpoint marginal. Try a coupling that estimates the marginalized endpoint law or a map without a positive fraction of unread planes. The extension by an independent near-static neutral bit in OT44 leaves every twist ratio unchanged and the charged norm bound valid, but can destroy any physical edge.

The calculation uses an exact average of the auxiliary paths at fixed cutoff. It uses no independent Wilson samples, no observation and no imported phase. For independent replicas relative entropies add. A shared auxiliary draw inside each construction is fixed before evaluating a density ratio. The [finite diagnostic](vortex44.py) tests flux divergence, a negative traversal, interpolation, the paired cancellation and a perturbation of the rotation rule. See [output](VORTEX44.txt). Searches in the round digest and on magnetic vortex free energy and spreading used the references of TW37 and TH44. No weak-coupling expansion from that literature enters. This is a working argument and its transfer inputs have no independent or formal certification here.

