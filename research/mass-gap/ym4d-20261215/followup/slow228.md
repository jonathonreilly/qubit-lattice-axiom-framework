# SL228. A Wilson transfer loss from successive link residuals

27 December 2026 UTC. Working argument under the fixed-cluster moment [MC225 (3)](mixed225.md) with the same proof for any fixed cluster. Use probability Haar and the pure four-dimensional isotropic Wilson SU(2) action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$, $\beta\ge2$. No cutoff, volume or late-time uniform spectral gap is assumed. No independent verification.

## 1. What the bound pays for

Take stationary time first on each spatial torus of side $n\ge C\beta$. Use [ND54 §1](new54.md)'s stationary triple $Y,X,Z$ in temporal gauge. Thus $P$ on $L^2(\pi)$ is the ground-state transform of $M e^{\beta x\cdot y}M$ with both spatial half weights and its own Perron divisor. The gauge-invariant restriction agrees with the transfer integrating temporal links. Given $Y,Z$, the density of $X$ is proportional to $M^2(x)e^{\beta x\cdot(Y+Z)}$. Face-action moments on any fixed neighborhood pass from the ordinary time torus to this chain. Indeed take the Perron limit on the complementary arc at fixed parameters and gauge fix the open segment with the invariant Perron endpoints. For the extended face list in §3 take the same stationary path through times $-2,\ldots,2$ with $X$ at zero. The outside rows add no dependence on $X_i$ once its other links and both neighbors are given. The triple identities below are unchanged.

Use [ST222 §1](staple222.md)'s order, tree then three wraps through the origin, then every remaining link with at least one known spatial staple. Put $\mathcal F_i=\sigma(X_{\le i})$ and let $d_i$ denote prefix martingale differences, also on the triple. Omit tree indices below. For each $i$ let $h_i$ be identity minus conditional expectation off $X_i$ given all other links of $X$ and both neighbors. On the $i$th innovation space define $A_i=d_i h_i$ restricted to that space. The [second comparison](spread228.md) improves the polynomial factor off the wraps and gives a different price for spread innovations. The first local estimate is
$$
 \langle u,A_i^{-1}u\rangle
 \le C\beta^6 e^{2.60\beta} E[M_i|u|^2],\qquad
 M_i\ge1,\quad M_i\in\mathcal F_{i-1},\quad EM_i\le C.             \tag{1}
$$
Use $M_i=1$ on wraps. This is a weighted bound, with no discarded exteriors. For comparison [PF54](prefix54.md) gives an unweighted gradient cost with exponential coefficient $3+12-2\sqrt{26}$ when only one spatial staple is known. That uses a different local inverse.

For centered gauge-invariant row $f$ solve successively
$$
 u_j=d_j f-\sum_{i<j}d_j S_i,\qquad S_i=h_i A_i^{-1}u_i.
$$
Indeed $E[S_i\mid\mathcal F_{i-1}]=0$, $d_i S_i=u_i$ and $\|S_i\|^2=\langle u_i,A_i^{-1}u_i\rangle$. Tree differences of $f$ vanish by invariance. Thus $E[\sum S_i\mid X]=f$ and $E[\sum S_i\mid Y,Z]=0$. Distinct terms $i<j$ are orthogonal unless they share a spatial face, since otherwise $S_i$ omits $X_j$. Degree at most twelve gives, for every row $g$,
$$
 |\langle f,g\rangle|^2\le
 13\sum_i\langle u_i,A_i^{-1}u_i\rangle\,E\operatorname{Var}(g(X)\mid Y,Z)
 \le C\beta^6 e^{2.60\beta}\sum_i E[M_i|u_i|^2]\,
                    (\|g\|^2-\|Pg\|^2).                          \tag{2}
$$
The last step predicts from $Y$ alone. This uses genuine conditional updates in place of the elliptic solve in ND54. The signed propagation is different and still open.

## 2. Local comparison given a known staple

Fix a prefix through $i-1$. The conditional density of $x=X_i$ is a mixture of $p_v(x)\propto e^{\beta v\cdot x}$, where $v$ is the sum of the six oriented unit staples under the actual marginal of everything but $x$. Write $U$ for the known one, $W$ for its opposite, and $U_k$, $1\le k\le4$, for the four remaining ones. Write $v=l y$, $|y|=1$ (take $y=U$ at zero), $c=U\cdot y$. Then
$$
 l\le L(c)=c+\sqrt{24+c^2}
$$
by $|v-U|\le5$. Conditional on this prefix the quadratic form of $A_i$ is exactly $E_v\operatorname{Var}_{p_v}(u)$.

Here are the two estimates proved below, with a deterministic nonnegative function $K$.
* For a fixed set of surrounding faces let $F$ be their total unscaled action. For $M_i=E[e^{.99\beta F}\mid\mathcal F_{i-1}]$ one has $E_v e^{.99\beta K(c)}\le C\beta^3 M_i$. The fixed-cluster input gives the mean bound in (1).
* For every two components one unit quaternion $s$ satisfies both
$$
 l(1-y\cdot s)\le 2.60+.99K(c'),\qquad
 l'(1-y'\cdot s)\le 2.60+.99K(c).                              \tag{3}
$$

Compare their two means via the Haar mean of $u$ on the same radius $1/\beta$ cap about $s$. The squared difference from the first mean is at most $C\beta^3 e^{\beta(2.60+.99K(c'))}\operatorname{Var}_{p_v}u$, by Jensen, cap volume and $p_v(x)\ge e^{-\beta l(1-y\cdot x)}$. The other bound interchanges the components. Integrating independent component draws, the exponential multiplies the variance of the **other** draw. Total variance gives (1) by fiberwise inversion. At fixed parameters all densities are positive with deterministic upper and lower bounds, so the inverses exist as bounded measurable operators, also by a geometric series since $0<A_i\le I$ with a positive floor.

## 3. A deterministic action charge

At $x=y$ the six incident faces cost $6-l$. Each cube joining $U,U_k$ contains four additional faces, whose total cost is at least
$$
 g(1-U\cdot U_k),\qquad g(t)=4(1-\cos(\arccos(1-t)/4)).
$$
Transport the staple around the cube across those four faces and use the round triangle inequality. Reduce angles to sum to the required angle at most $\pi$, then average pairs to equalize them, since for sum at most $\pi$ averaging lowers the two costs by the cosine addition formula. For each cube joining $W,U_k$ use the weaker chord bound $(1-W\cdot U_k)/4$. All 32 additional faces are distinct.

The first sixteen additional faces can be charged at $9/8$ of their cost. In coordinates let the active edge have direction 1 and $U$ go out in direction 2. For each signed transverse step $k$ the four faces are the $(1,2)$ square at $k$, the $(1,k)$ square at step 2, and the two $(2,k)$ squares at the two ends. Extend each one step farther out, respectively along $k$, along direction 2, and along minus or plus direction 1 at the two ends. Use the other five faces of each extension. These are off the original list, including the opposite cubes. The only repetitions are the $(1,2)$ squares just beyond the positive 2 side or either 1 end, each four times. Indeed the other faces contain the extra outward layer and identify $k$ by their direction or displacement. In each detour the original chord is at most the sum of five new chords. Weighted Cauchy with weight $1/4$ on the repeated square if present and one otherwise costs at most eight. Take $F$ over the union, without repetitions. [Enumeration of the faces](geometry228.py) gives 38 original and 71 additional faces.

For $p=h/100$ with $h$ in the list in [the integer check](slow228.py), let $b_p$ be the upper bound on $\max_{0\le t\le2}(pt-g(t))$ used there, $a=9p/8$, $B=9 b_p/2$ rounded upwards as in the check. Thus
$$
 F|_{x=y}\ \ge\ 6-l+a(5-lc)-B+5/4-
 \left|(a+1/4)U-l y/4\right|.
$$
Indeed sum the four affine lower bounds and the four chord bounds, substitute $\sum U_k=ly-U-W$, and minimize the remaining linear term in $W$. This right side decreases in $l$ since its upper derivative is at most $-1+a+1/4<0$. Define $K(c)$ by taking $l=L(c)$ and maximizing these bounds and zero. On the cap of radius $1/\beta$ around $y$, $F\ge K(c)-6/\beta$. Conditional on the full off-link field that cap has probability at least $c_0\beta^{-3}$ by the same density bound as in §2. This proves the first estimate. The cluster argument of MC225 (3) works with a fixed larger containing box since its reflected copies can be separated by a fixed margin.

**Finite certificate for (3).** In the computation put $Q=10^8$. With $z=\cos(\arccos(1-t)/4)\in[.7,1]$, bound $8pz^2(1-z^2)-4(1-z)$ by the maximum on the $1/20000$ grid plus $14/20000$ using the absolute derivative. The function named bounds returns $Qa,QB$ with the latter rounded up. On each of 500 intervals in $[-1,1]$, cells uses outward integer division and square roots to bound $L$ above and $K$ below. The product $Lc$ is enclosed by endpoint products of the enclosing intervals. For every pair of intervals let $a_1,a_2$ be the upper bounds clipped below at $-1$ for $1-(2.60+.99 K(c'))/L(c)$ and its interchange. The two caps intersect if $a_1+a_2\le0$. Otherwise it suffices that
$$
 y\cdot y'\ge a_1a_2-\sqrt{(1-a_1^2)(1-a_2^2)}
$$
by adding angular radii. The code bounds the left side below by interval arithmetic on $cc'-\sqrt{1-c^2}\sqrt{1-c'^2}$ and squares only a positive deficit. All pairs pass. Reducing 2.60 to 2.20 fails already for opposite centers $U,-U$ of lengths 6 and 4 with this reduced charge, since $K(1)=0$ and $K(-1)<5.86$. This is a limit of the comparison, not a Wilson slow state.

## 4. The three wraps

Each of the three based straight holonomies in ST222 uses its own wrap edge and tree edges. The tree variables are independent of these holonomies by changing vertex frames with the origin fixed. Thus, given the tree and earlier wraps, the next wrap law is an isometric image of the corresponding holonomy law given earlier holonomies.

In the stationary triple leave free the middle half of the links along just this straight circle, conditioning on everything else. None enters an earlier circle. These links are independent tilted Haar with fields of length at most $6\beta$ including the coupling. The product on each of two consecutive halves of the free run has total variation at most $C\sqrt{\beta/n}$ from Haar. Indeed for length $k$ make each partial product $P_j$ into $g^{j/k}P_j$ along a shortest logarithm of arbitrary $g$. Each factor undergoes a left rotation through at most $\pi/k$ depending only on prior factors. Conditional relative entropy to the original tilt costs at most $3\beta(\pi/k)^2$ by Taylor at zero (zero mean score and second derivative at most $6\beta$). Sum, project to the product, apply Pinsker and average over $g$. The convolution of the two product densities is pointwise at least one minus the sum of these variation distances, by truncating both densities at one. So the wrap density $w$ is at least $1/2$ for sufficiently large $n/\beta$ and at most $C\beta^{3/2}$ by the ordinary tilt normalization.

For $d(x,x')\le1/\beta$, $E_v p_v(x)p_v(x')\ge e^{-6}w(x)^2$ by Jensen. Hence $E_v\operatorname{Var}_{p_v}u\ge c\beta^{-5}\operatorname{Var}_{\rm Haar}u$. To see the power, express the Haar variance by squared increments $x\mapsto gx$ with independent Haar $x,g$. Split $g$ into $k=\lceil\pi\beta\rceil$ equal shortest roots and telescope at cost $k^2$ after Haar translation. The root density is bounded by $C k^3$ on that ball by the radial $\sin^2$ density. Comparing $w$ to Haar now costs in total $C\beta^{13/2}$, absorbed by (1).

## 5. Physical test and controls

Write $R(f)=\sum_i E[M_i|u_i|^2]$. The open sufficient bound is $R(f)\le C_0 m\beta^{-6}e^{-2.60\beta}\|f\|^2$ on the centered gauge-invariant subspace $1_{[e^{-1/m},1]}(P)$, volume first and uniform at all large inverse spacings $m$. At the illustrative slope $\beta/\log m\to11/(3\pi^2)$ its budget grows as $m^{1-2.60\cdot11/(3\pi^2)+o(1)}$. The slope is not established for a matched construction. Apply (2) with $f=g$ in that subspace. Its squared norm retention is at most $1-c/m$. On the rest of the centered sector retention is at most $e^{-2/m}$ by the spectral theorem. Thus with possibly smaller $c$ **every** centered invariant $g_0$ would have $\|P^{j+b}g_0\|^2/\|P^j g_0\|^2\le(1-c/m)^b$ for all integers $j,b\ge0$ with nonzero survivor. Take stationary time, spatial volume at each cutoff, then refinement. An identified strongly continuous total Gram match would transfer a common physical edge and exclude extra vacuum states. No such match, nontriviality, triangular bound or GA30 log heat upper follows here.

**Why restrict the test.** At that slope the same upper on $R$ over all centered vectors is false even in Wilson. For the final edge take a spatial face in $F$ disjoint from that edge, for instance the parallel face at a spatial transverse displacement. Put $B$ equal to the event that its unscaled action exceeds one. Then $M_i\ge e^{.99\beta}$ on this prefix event of positive probability. Let $f$ be its indicator times the last edge's plaquette half trace minus its prefix mean, with the subtraction inside the product. This is an invariant nonzero last innovation by positive density and equivariance of conditioning. All earlier $u_j$ vanish and $u_i=f$. Hence $R(f)\ge e^{.99\beta}\|f\|^2$, beyond the budget. This refutes extending that weighted test to all vectors. It says nothing about the actual loss of this particular reading or its location in the low spectrum.

As controls use one stationary Gaussian of variance one and correlation $r=e^{-E_m/m}$, with its two neighbors. On the linear innovation $A= (1-r^2)/(1+r^2)$ by conditioning, so the exact residual cost per squared norm is $\coth(E_m/m)$. It has order $m$ at $E_m=1$ and $m^2$ at $E_m=1/m$. In the latter case all fixed physical increments lose a vanishing fraction after every wait. An unseen such coordinate defeats tests on only the first factor. Neither comparison has Wilson staples. A bounded mean of $M_i$ does not pay for $R(f)$ when the propagated innovations concentrate on rare prefixes.

The mixture comparison adapts Hong-Bin Chen, Sinho Chewi and Jonathan Niles-Weed, [Dimension-free log-Sobolev inequalities for mixture distributions](https://arxiv.org/pdf/2102.11476#page=5), v2 §3 Theorem 1(1), (5) and proof pp. 5–6. Their uniform component Poincaré and pairwise chi-square moment of order $p>1$ enter a comparison in both directions with the mixture and a Young absorption. Here a third cap compares two component means and charges the opposite draw. No functional inequality from the paper is imported. Main and open PR searches for Wilson triangular heat bath, Wilson conditional Poincare and Wilson prefix gap returned no hits. Compare ND54, PF54, PX54, ST222, MC225, EC225. The initial ordered-derivative approach in SG34 and OA41 left a volume or absolute tail cost. This calculation changes the inverse and leaves its own signed propagation problem.
