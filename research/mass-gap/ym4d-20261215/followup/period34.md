# P34. Wilson heat after conditioning on adjoining tiles

16 December 2026 UTC. Working argument, OpenAI GPT-6.3 Astra at max, same family as the lead. All local Wilson inputs below remain subject to independent review. No seed, matching or vacuum premise.

Use the ordinary isotropic SU(2) Wilson measure with probability Haar on the $n^3\times u$ torus, $\lambda=\sqrt\beta$, $R$ the dyadic ceiling of $\sqrt\lambda$, even $n,u\ge1024R$. Write $\lesssim$ for a bound up to constants and fixed powers of $\log(2\lambda)$. Use the elementary, rectangle, signed Ward and Stokes inputs of [P33](period33.md), its strip fourth moment, and the full-box energy and score arguments of [P33E](period33-ext.md). For $\mathcal R=T/\|T\|$ with the genuine Wilson transfer and $Z_u=\operatorname{Tr}\mathcal R^u$, the claims for sufficiently large $\lambda$ are

| Inputs | $\log Z_u$ at most, up to logs |
|---|---|
| Above | $n^3\lambda^{-3/4}=n^3\beta^{-3/8}$ |
| Also the one-point estimate [DA33.1](divergence33.md) on its larger periods, $n,u\ge1024\lceil\lambda^{5/8}\rceil_{\rm dyadic}$ | $n^3\lambda^{-15/16}=n^3\beta^{-15/32}$ |

The [AN34](scalar34.md) mean estimate, if granted on its stated periods, gives $\log Z_u\lesssim n^3\beta^{-1/2}$ there. Integrating the full expansion improves this to $n^3\beta^{-401/650}$ up to logs for $n,u\ge8192\lambda^{401/520}$, as shown in §5.

More generally, for integer $h$ between $\lfloor\lambda^{1/4}\rfloor$ and $\lfloor\lambda^{1/3}\rfloor$, assume the following upper estimate on the **same ordinary circle**, in each orientation.
$$
 \mathbb E\,\beta(1-\operatorname{Re}U_p)\le 3/4+C\log^C(2\lambda)h^{-4}.
 \tag{1}
$$
Then $\log Z_u\lesssim n^3/h^3$. The lower endpoint also follows without (1). All heat bounds apply separately to the commuting flat-neutral projection by positivity of the spectrum and preservation of the Perron top. No projected local Ward estimate is used.

## 1. Keep the earlier links

Use opposite raw spatial slices $X,Y$. The squared kernel of $\mathcal R^{u/2}$ divided by $Z_u$ is their joint density. Its affinity to the product of the marginals is at most $1/\sqrt{Z_u}$ by the operator norm, hence $\log Z_u\le I(X;Y)$ by Jensen.

Partition each spatial circle into contiguous vertex intervals of lengths $h$ to $2h$, distributing the remainder. Visit their product tiles in any deterministic order. Reveal each spatial edge when **both** endpoints have been visited. Write $U$ for the new edges at the current tile $B$. Let $D$ enlarge $B\times\{0\}$ by $\lfloor h/2\rfloor$ on each of the eight sides. Write $A$ for all earlier edges induced in $D$, $F$ for the rest of the earlier edges, $S$ for all tangential edges of its boundary facets except those already in $A$. Thus $A$ is induced on a subset of the 26 neighboring rectangular pieces at time zero, and $U,S$ have disjoint vertices. Conditional on $A,S$, interior edges are independent of $Y,F$ by plaquette factorization as in [SH30](shell30.md). The chain term obeys
$$
 I(U;Y\mid A,F)\le I(U;Y,F\mid A)\le I(U;S\mid A).
 \tag{2}
$$
Our estimate is $I(U;S\mid A)\lesssim1$, uniformly in the pattern of earlier tiles. Dropping $A$ into the second argument would pay for short correlations at every interface.

## 2. One tree for the three observations

Partition $D$ into a bounded number of rectangular cells by tile boundaries, by isolating each extreme coordinate as a singleton and by isolating time zero. Each cell is entirely in or out of each vertex set of the earlier tiles, $B$ and the wall. Start a spanning tree $\mathcal T$ with a coordinate-order tree in every cell. On the contracted cells proceed as follows.

1. Connect each component of $A$ by a tree, then extend to a spanning forest of $A\cup U$ using $U$ edges.
2. Attach the wall by a forest rooted separately at the components of $A$. Contract each such component as a separate source, adding wall edges to reach new cells only. Each earlier component meets the wall. If $A$ is empty, take a wall tree.
3. Complete the tree using edges outside $A,U,S$. Indeed each component containing earlier or new vertices has a time-zero vertex strictly inside the spatial box. It connects vertically to both open time half-boxes with strictly interior spatial coordinates. Those half-boxes are connected separately, and every remaining interior vertex at time zero also joins them. A free wall tree can join through the top facet.

Each tree path has a bounded number of straight segments since the contracted tree has bounded size. In particular $\mathcal T\cap(A\cup S)$ joins no two different components of $A$. For $J=A,U,S$ let $C_J$ be the signed fundamental cycle rows of its non-tree links. The rows $C_A$ span the cycle space on $A$. The $C_U$ rows use only $A\cup U$. Combinations $C_S^*a$ supported on $A\cup S$ have codimension $O(1)$ in the coefficient space. Indeed require zero current on the boundedly many inter-cell tree edges outside $A\cup S$. In every other cell outside the earlier vertices and wall the remaining current is divergence-free on a tree with no incoming current, so vanishes. All linear operators act separately on the three colors.

Root $\mathcal T$ at the lower corner of $D$ with the common outer dyadic prefix to that corner as in P33. Let $V$ be **all** rooted non-tree links in $D$, with tree links set to one, and let $C$ be the full cycle matrix. Put $Z=\lambda\log V$ in the principal chart, defined almost surely. Write $G=\Delta^{-1}$ for the infinite four-dimensional scalar Green kernel in each link component, with symbol of $\Delta$ equal to $4\sum_i\sin^2(k_i/2)$, and $\Sigma=CGC^*$. We prove below
$$
 D_{\rm KL}(\mathcal L(Z)\Vert\gamma)\lesssim1,\qquad
 \gamma=\mathcal N(0,\Sigma),\qquad
 I_\gamma(Z_U;Z_S\mid Z_A)\lesssim1 .                     \tag{3}
$$

To see why this suffices, recover the raw law by independent Haar vertex rotations $g_x V_e g_y^{-1}$, independent of $V$, by gauge invariance. Grant one $g$ at a root of each earlier component, a tuple $K$. Given raw $A,K$, all earlier rotations and $V_A$ are known and conversely. Consequently
$$
 I(U;S\mid A)\le I(S;K\mid A)+ I(Z_U;Z_S\mid Z_A).
 \tag{4}
$$
For the second term the remaining vertex rotations are private randomness on disjoint sets.

For the first term, the marginal density of any set of rooted chords has log Lipschitz constant $C\beta$ per chord. Condition on the raw links other than these chords. The tree and prefix are fixed, and the derivative of the exponent at any link involves at most six plaquettes. Integrating preserves the ratio bound. Conditional on $K$, expose the tree edges in $A\cup S$ first. They are independent Haar, since each tree component contains at most one specified root. They determine all its rotations given that root, with an independent Haar root for any free component. For the remaining chords use the preceding density, rotating its arguments and integrating any free roots. The likelihood of raw $A,S$ thus has log Lipschitz constant $C\beta h^4$ in $K$. Integrating over a ball of radius $(1+C\beta h^4)^{-1}$ about a maximum bounds the posterior density of $K$ by $(C+C\beta h^4)^{O(1)}$ relative to product Haar. Hence $I(S;K\mid A)\le I(S,A;K)=O(\log(2\lambda))$. The orientation matters. Exposing $U$ tree edges may reveal exact relative rotations.

For the second term in (4), let $Q$ be the Gaussian marginal in (3) on $A,U,S$, $Q_*$ its conditional product given $Z_A$, and $P$ the true marginal. Conditional Gaussian covariances are constant. The canonical-correlation calculation of [L30 §8](lift30.md), applied at each $Z_A$, gives $\log E_Q(dQ/dQ_*)^{1/2}\le(3/4)I_Q(Z_U;Z_S\mid Z_A)$. By the entropy variational inequality,
$$
 I_P(Z_U;Z_S\mid Z_A)\le D_{\rm KL}(P\Vert Q_*)\le
 3D_{\rm KL}(P\Vert Q)+(3/2)I_Q(Z_U;Z_S\mid Z_A).
$$
Thus (2)–(4) give the claims by summing $O(n^3/h^3)$ tiles.

## 3. Entropy estimate in exact coordinates

Choose the outer dyadic tree of side $64R$ offset as in [QW21](matching21.md) relative to the center of $D$. Then $D$ is in one subcell of side $O(h)$. Use a single smooth cutoff $\chi$ equal to one through radius $R$, vanishing beyond $2R$, centered there. Use P33's dyadic-rooted scaled imaginary faces $F_i$, score array $\omega$ representing $k\mapsto\lambda D_k H_W$ in the dyadic frame, and $B_i=(dG\chi\omega)_i$. We need
$$
 \|F_i-B_i\|_2\lesssim h^{-2}\qquad(i\text{ in }D).              \tag{5}
$$
At $h=\lfloor\lambda^{1/4}\rfloor$ this is P33 §2. Under (1), apply QW21.1 and QW21.8–10 summed over colors. The identity $\sum_{\rm colors}F_i^2\le2\beta(1-\operatorname{Re}U_i)$ uses the unnormalized quaternion chord. The deterministic loss is $O(R^{-4})$ since the cutoff annulus stays at distance comparable to $R$ from every mark. Within distance $r$ of a mark each dyadic link discrepancy has second norm $O((h+r)/\lambda)$ by the seam-avoiding offset and rectangle sorting. Thus the first norm of the Hessian discrepancy including the direct insertion costs at most
$$
 C\lambda^{-2}\big[h^2+\sum_{1\le r\le C R,\ r\ {\rm dyadic}}
 r^4 r^{-6}(h+r)^2\big]\lesssim h^2/\lambda^2\le h^{-4}.
$$
These are local same-color identities on the embedded patch. No permutation of unequal periods or pressure derivative occurs. This proves (5).

Use a smooth conjugation-equivariant odd chart $\ell$ equal to log near one and bounded globally. Put $X'=\lambda\ell(V)$, extended by zero on tree edges when taking curls. First use an auxiliary coordinate-order tree on **all** of $D$ with the same prefix, writing $X^0$ for those readings. For a coordinate-order link cycle the fourth norm of the scaled chord is $\lesssim\sqrt h$ by P33.6 and P33E, also for the internal links of individual cells (the chord ignores the conjugating path). Thus $\|(dX^0)_i-F_i\|_2\lesssim h/\lambda$ by single-face Taylor expansion and changing frame as in P33.7.

Every row $c$ of $C$ is a path of length $O(h)$ fillable by $O(h^2)$ faces inside $D$. Express its holonomy in the auxiliary tree as a product of $O(h)$ entries. The common root makes this an exact equality. Taylor expansion with global quadratic remainder, the preceding fourth norms and (5) give
$$
 \|X'_c-cG\chi\omega\|_2
 \lesssim h^3/\lambda+h^2(h/\lambda+h^{-2})\lesssim1.             \tag{6}
$$
Here $c X^0$ telescopes over the filling. The order-$p$ norm of $X'_c$ is at most $C h^2\sqrt p$ by elementary swaps. In the scalar Ward test against $(X'_c)^3$, the derivative coefficient $\lambda^{-1}D_{cG\chi}X'_c$ has absolute value $O(\sqrt{hR})$ by Green Cauchy on the bounded union of paths, P33.2. Indeed $cGc^*=O(h)$ and the differentiated path coefficients are bounded on $O(R)$ occurrences. The residual in (6) has a deterministic polynomial bound, so Hölder at $p=\log(2\lambda)$ and interpolation as in P33.6 give
$$
 \|X'_c\|_4^2\lesssim h^2+\sqrt{hR}\lesssim h^2,\qquad
 \|\lambda(1-V_e)\|_4\lesssim h.
 \tag{7}
$$
For the second assertion discard the complement of the chart using the elementary order-120 chord moment $C(h^2/\lambda)^{120}$ before scaling. This argument is related to [P33R](period33-rect.md) but handles an arbitrary tree row here.

Use $L=X'-CG\chi\omega$ in P33.3. For a face crossing $k=0,1,2$ cuts in the rectangular cell grid there are $O(h^{4-k})$ such faces. The error between $(dX')_i$ and the scaled imaginary part of its product in the tree frame has second norm at most, up to logs,
$$
 \lambda^{-1}\times
 \begin{cases} h&k=0,\\ h^{3/2}&k=1,\\ h^2&k=2.\end{cases}
$$
For zero or two cuts this is the quadratic bound. With one cut two opposite edges may be large. Denote the signed factors in cyclic order by $a,b,c,d$ with $b,d$ internal, $w=abcd$. Near identity the discrepancy between the sum of logs and the imaginary product vanishes when $b=d=w=1$ since $c=a^{-1}$. Its first differential at the all-identity point also vanishes. Substituting $c=b^{-1}a^{-1}wd^{-1}$ bounds it by $C(|1-a|+s)s$, $s=|1-b|+|1-d|+|1-w|$. The same argument works for any cyclic starting point, or an inverse orientation. Apply (7), the internal fourth norms and the elementary moment on $w$, discarding chart tails as above. Changing face frame costs $\lesssim h/\lambda$ in second norm by sorting boundedly many straight segments against a dyadic suffix in the common cell, and logarithmic interpolation against the face. Since $d(CG\chi\omega)=B$ on internal faces in tree coordinates, (5) and P33E.2 now give
$$
 E|\Sigma^{-1/2}L|^2\le C E\|dL\|^2\lesssim1+h^6/\lambda^2\lesssim1 . \tag{8}
$$
P33E.2 applies to this tree because removing a gradient preserves all its cycles and curl, and the rectangular side lengths are comparable.

For the Ward derivative matrix $D_1$ of P33.3, P33E.3 bounds $E\|\Sigma^{-1/2}D_1\Sigma^{-1/2}\|_{\rm HS}^2$ by $C\sum_i E\|w_i\|^2$, where $w_i$ is the edge row of $k\mapsto\lambda^{-1}D_k(dX')_i-(dk)_i$. On the long prefix to the corner of $D$ the whole $(dX')_i$ is conjugated simultaneously, so this costs $\lesssim R/\lambda^2$ per face by (8), the face bounds above and equivariance. On the remaining paths of length $O(h)$, differentiating the discrepancy between the log sum and imaginary product gives an operator of size at most $C\sum_{e\in\partial i}|1-V_e|$ by smoothness and vanishing first differential at identity. The product itself is a conjugated plaquette. Its frame commutator costs $O(h/\lambda^2)$ in squared row norm on these paths, and changing the four insertions to linear curl costs $O(h^2/\lambda^2)$ by sorting as before. When the dyadic prefix to the corner enters inside the common subcell, count that whole prefix only in the simultaneous conjugation. The estimates use P33.2 on a bounded number of monotone segments. In total,
$$
 \sum_i E\|w_i\|^2\lesssim
 \lambda^{-2}\left[h^4(R+h^2)+h^3 h^3\right]\lesssim1.           \tag{9}
$$
Indeed the differentiated discrepancy costs $O_{\log}(h^2/\lambda^2)$ per uncut face and $O_{\log}(h^3/\lambda^2)$ otherwise. Treating the long prefix separately for each edge could lose this bound.

Apply P33 §5 Gaussian interpolation to (8)–(9) at $s=\lambda^{-48}$,
$$
 Z_s=e^{-s}X'+\sqrt{1-e^{-2s}}\,\gamma_0,\qquad
 \gamma_0\sim\gamma\ \text{independent}.
$$
This gives $D_{\rm KL}(\mathcal L(Z_s)\Vert\gamma)\lesssim1$. To keep exact prior coordinates, let $p$ denote the Lebesgue density of $Z$, and use the same symbol $\gamma$ for its reference density. On the product principal chart $\log(p/\gamma)$ is bounded above by $C\lambda^5$. On a fixed smaller chart about one in every factor its absolute value and gradient are bounded by $C\lambda^5$. Indeed the rooted log density relative to Haar has oscillation $O(\beta h^4)$ by §2. Each exponential Jacobian in scaled coordinates is proportional to $\lambda^{-3}(\sin r/r)^2$, $r=|Z_e|/\lambda$. Also $\Sigma\ge I/16$ by private chord pivots, $\operatorname{Tr}\Sigma=O(h^5)$, and the dimension is $O(h^4)$. Take a smooth product cutoff $\eta$ in the smaller chart, one on a still smaller neighborhood where $\ell=\log$, with factor derivatives $O(1/\lambda)$, and set $\psi=\eta\log(p/\gamma)$, extended by zero. Its sup norm and Lipschitz constant are at most $C\lambda^6$.

The probability outside the innermost product chart is $O(h^4(h^2/\lambda)^{120})$. On it use the upper bound for the log ratio and both sup bounds on $\psi$. On the good event $Z=X'$ and $E|Z_s-X'|=O(\lambda^{-20})$. Since $\int e^\psi d\gamma\le2$ by $e^{\eta t}\le1+e^t$,
$$
 D_{\rm KL}(\mathcal L(Z)\Vert\gamma)
 \le E\psi(Z_s)+o(1)
 \le D_{\rm KL}(\mathcal L(Z_s)\Vert\gamma)+\log 2+o(1).
$$
This proves the first half of (3) before conditioning.

## 4. Conditional Gaussian information across the collar

We give the rank argument for one color. For a coefficient $a$ on wall chords put
$$
 j=C_S^*a-C_A^*b,\qquad
 C_A G j=0,\qquad y=Gj.
$$
This is ordinary Gaussian residualization. Empty sets are omitted. The conditional wall variance is $\langle j,Gj\rangle=\|\nabla y\|_2^2$ by the Fourier symbol. Moreover $C_Uy$ is its covariance with the new chords conditional on $A$. Here $\nabla$ takes all nearest-neighbor differences of each edge-base array. On earlier edges $y=d\phi$ since $C_A y=0$, with $\phi$ fixed linearly by one zero per component. Impose the $O(1)$ linear constraints from §2, so $\Delta y=j$ is supported on $A,S$.

Write $J=\log(2h)$. Inside $D$ take $m=\lceil 20\log_2 h\rceil$ nested reductions of the collar around $B$, from thickness $\lfloor h/3\rfloor$ down to $\lfloor h/6\rfloor$, with comparable steps $\delta\asymp h/J$ in space and time. Throughout this section constants in $O(\cdot)$ and $\le C$ are independent of $h$. Use the following two sets of constraints in the outer box $D_o$ of each step.

* Impose zero mean for each component of $y$ on a partition of its base array in $D_o$ into boxes of side comparable to $l=\lfloor h/J^8\rfloor$.
* Impose zero mean for $\phi$ on each occupied earlier rectangular piece in $D_o$ at time zero.

Here and below arrays of $y$ are indexed by their bases in the indicated box, including outgoing edges. There are $O(J^{33})$ constraints in all, since the four-dimensional means cost $O(J^{32})$ per step. Let $E_o$ be the Euclidean norm of the internal array differences of $y$ on $D_o$. Interval Poincaré on the small boxes, and averaging along time over $l$ consecutive sites and telescoping, give
$$
 \|y\|_{D_o}\le C l E_o,\qquad
 \|y(\cdot,0)\|_2\le C(l^{-1/2}\|y\|_{D_o}+l^{1/2}E_o)
 \le C\sqrt l E_o.                                                  \tag{10}
$$

**Extension on the slice.** There is an extension $\Phi$ of $\phi$ from earlier vertices to the spatial base box of $D_o$, with
$$
 \|\Phi\|_2\le C h\sqrt l E_o,\qquad \|\nabla\Phi\|_2\le C J\sqrt l E_o . \tag{11}
$$
Indeed the grid has at most $3^3$ cells, all side lengths comparable to $h$. The same estimates before extension, without $J$, follow from $d\phi=y$ and the imposed means. Across each face of an occupied cell into an empty neighbor reflect the data and taper. At tangential position $z$ let $d_z$ be one plus its minimum distance to a tangential end. In layers $n=0,1,\ldots$ of the empty neighbor from the interface, multiply the reflected value from layer $n$ of the occupied cell by $(1-(n+1)/(c d_z))_+$ for small fixed $c>0$. Use zero beyond the support and sum the contributions. The support fits in both cells. The $L^2$ bound follows by bounded multiplicity. Tapers from perpendicular faces vanish at the first layer on a given interface. Across two empty cells the facing values are zero. Across two occupied cells retain the original difference.

Besides reflected differences the squared cost is bounded by a constant times sums of
$$
 \sum_z\sum_{0\le n\le C d_z}|\phi(z,n)|^2/d_z^2
$$
inside occupied cells, including the first-layer jump. This follows by differencing the taper, whose neighboring widths are comparable. Assign the nearest tangential end, and fix the other tangential coordinate. In that two-dimensional rectangle the sum of the weights is $O(J)$, while
$$
 \sup |f|^2\le C J\big(\|\nabla f\|_2^2+h^{-2}\|f\|_2^2\big).
$$
For the latter reflect evenly to a periodic rectangle, then Fourier Cauchy. The mean of the reciprocal symbol $(h^{-2}+4\sum_i\sin^2(k_i/2))^{-1}$ is $O(J)$ by dyadic shells. Summing the slices proves (11), including patterns where occupied cells meet only diagonally.

**A cutoff compatible with the earlier cycles.** Extend $\Phi$ constantly in time in $D_o$. Choose a scalar cutoff $f$ equal to one on the next inner box $D_i$, vanishing at least three steps before the boundary of $D_o$, with first and second differences $O(\delta^{-1})$ and $O(\delta^{-2})$. Use the compact edge test on $e=(x,x+\mu)$
$$
 v_e=f(x)^2 y_e+q_e,\qquad q_e=\Phi(x+\mu)\big(f(x+\mu)^2-f(x)^2\big).
$$
On $A$ this is $d(f^2\phi)$ by the discrete product rule, extending by zero outside. It vanishes on $S$. In pairing with $C_S^*a$ one must also account for its parts on $A$. **These may end on the wall.** The entire current $j$ is divergence-free and supported on $A\cup S$, and $f^2\phi$ vanishes near the wall. Thus $\langle j,v\rangle=0$ by extending the scalar by zero at other vertices.

Using (11), time replication and the two cutoff differences gives
$$
 \|\nabla q\|_2\le C\sqrt h(\delta^{-1}J+\delta^{-2}h)\sqrt l E_o
 \le C J^{-2}E_o .
$$
Pair $\Delta y$ with $v$. In the $f^2 y$ term use
$(b-a)(s^2 b-r^2 a)=(s b-r a)^2-ab(s-r)^2$ on each component difference. By (10),
$$
 E_i^2\le C\delta^{-2}\|y\|_{D_o}^2+E_o\|\nabla q\|_2
 \le C(J^{-14}+J^{-2})E_o^2\le E_o^2/4
$$
for large $h$. A test just multiplying $y$ by a cutoff would leave an uncontrolled earlier-cycle term.

After the reductions the inner difference norm is at most $h^{-20}\|\nabla y\|_2$. To evaluate $C_U y$, replace each earlier path segment by one in this last box. The clipped neighboring cells have the same face adjacencies as in $D$, and the endpoints where a path enters $U$ are inside. The change integrates to zero since $y|_A=d\phi$. Each resulting cycle has length $O(h)$ by the cell construction, and has zero sum separately in every orientation. Subtract each component's box mean and use Poincaré to bound a row by $C h^2$ times the inner difference norm. There are $O(h^3)$ new chords, hence
$$
 |C_Uy|\le C h^{-16}\|\nabla y\|_2
$$
on a subspace of codimension $O(J^{33})$.

Whiten the two conditional covariances. They and their further Schur complements dominate $I/16$ by private pivots, and their largest eigenvalues are $O(h^4)$ by the row variances. By the variational characterization, all but $O(J^{33})$ conditional canonical correlations are $O(h^{-16})$. Every correlation obeys $1-\rho^2\ge c h^{-4}$ by the further Schur bound. Summing $-\tfrac12\log(1-\rho^2)$ costs $O(J^{34})$ including the three colors. This proves (3).

## 5. Integrate on the same spatial torus

Use here the additional [AN34](scalar34.md) hypothesis at every sufficiently large $\lambda$ and all even $n,w\ge4096\lambda^{5/8}$.
$$
 e_w=\frac{\beta\,\mathbb E H_W}{n^3 w}
 =9/2+d/\beta+O(\lambda^{-401/200})
 \tag{12}
$$
The coefficient $d$ is common. Just the upper bound $e_w\le9/2+O(\lambda^{-2})$ suffices to take $h=\lfloor\lambda^{1/3}\rfloor$ above. Indeed QW21.1 and QW21.8–10 centered separately at each mark give the lower bound $3/4-O_{\log}(\lambda^{-2})$ on each orientation, using the nonnegative squared residual and $R^{-4}\le\lambda^{-2}$. Subtract the other five from the total. This proves (1) on unequal periods.

For an even $v\le u$ and $\lambda'\ge\lambda$ with $\min(n,v)\ge4096(\lambda')^{5/8}$, integrate from $\lambda$ to $\lambda'$ at fixed spatial size. Write $\mathcal Z_w$ for the unnormalized Haar Wilson partition function $\operatorname{Tr}T^w$ with action $\beta H_W$. For every positive integer $q$,
$$
 \partial_{\log\beta}\left[\log\mathcal Z_v-q^{-1}\log\mathcal Z_{qv}\right]
 = n^3v(e_{qv}-e_v).
$$
Both explicit terms in (12) cancel. Integrate the remainder with $d\log\beta=2\,d\log\lambda$, then take $q\to\infty$ at both endpoints. At fixed lattice and coupling, $q^{-1}\log\mathcal Z_{qv}\to v\log\|T\|$ by finite heat and the Perron eigenvalue. Thus
$$
 \log Z_u(\lambda)\le\log Z_v(\lambda)
 \lesssim n^3\left[(\lambda')^{-1}+v\lambda^{-401/200}\right].
 \tag{13}
$$
Only positivity and normalized spectral monotonicity in the period enter the first inequality. Take $r=401/520$, $n,u\ge8192\lambda^r$, $v$ the even ceiling of $4096\lambda^r$ and $\lambda'=\lambda^{8r/5}$. The costs balance at $\lambda^{-401/325}=\beta^{-401/650}$. This calculation requires uniformity of (12) over the integration interval. It does not differentiate its remainder.

## 6. Price, controls and source scope

With $H_*=C n^3 h^{-3}\log^C(2\lambda)$ or the corresponding upper bound in (13), in either sector consistently, $p=Z_{2u}/Z_u^2\ge e^{-2H_*}$ and $\operatorname{rank}_{E_{\rm lat}\le E}\le e^{u E+H_*}$. The [L30 §6](lift30.md) estimator with exact marginalized arc ratios needs at most order $\epsilon^{-2}e^{H_*}$ independent full circles per constant-confidence batch for relative error $\epsilon$, and quadratically many pair evaluations. Shared indices cost a third trace bounded by $p^{3/2}$ for the density $\mathcal R^u/Z_u$. The proof of (2) uses a single common period and no independence of tiles. Independent replicas multiply the relative entropy in (3) by their count.

The nonzero massless scalar oscillators of P33 §6 pass this heat bound since $\log Z_u=O((n/u)^3)$, yet have $\log Z_u\gtrsim(L/\log L)^3$ at physical period $au=c\log L$ and side $L=an$. The present argument stops the conditioning at a local wall and still pays volume at fixed coupling. It leaves control through growing physical time, matching and uniqueness open. One next test is whether the conditioned wall bound can be iterated to larger collars in the Wilson law while keeping the relative entropy cost summable.

The local sources were read at the handoff ending 2073ecad5440bb07be53679f4ed8d9d603c2a385. Main and open-PR searches included Wilson conditional information, pressure, transfer and separator. I found no matching conditional tile bound in the results examined. The nested approximation method is related to work of [Markus Faustmann, Jens Markus Melenk and Dirk Praetorius](https://arxiv.org/abs/1308.0499) and [Faustmann, Melenk and Maryam Parvizi](https://arxiv.org/abs/2103.14981). The lattice correction for the conditioned cycles is proved above.

I reread Levent Alpöge's [November outline](https://alpo.ge/remark.pdf), pp. 1, 3–4, in particular items 8–10, 12 and 14–16 on p. 4. The theta chain supplying multiplicity, the Bessel period common across characters, the cost of lifting and the further average play separate roles there. The useful comparison here is to count the conditions consumed by each reduction **in one fixed space** before summing singular values. No theta or divisibility statement is assumed for Wilson fields. The [December source record](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) concern the separate Alpöge–Anonymous–Claude distribution received December 12. Following the saved [reading](reading-alpoge.md) and P33, I examined selected modules in the unofficial mirror pinned in the links.

* [M77734, lines 121–142](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M77734.lean#L121-L142) uses one indexed family for several estimates. Its dependency [M91848, lines 39–90, 97–131](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M91848.lean#L39-L131), blob a3e0642db446d2d1ea37574da50b933e409e3318, bounds the rounded count, charges the product-index entropy and checks three functions of the same data, including rescaling the last tolerance.
* [M30483, lines 51–69](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M30483.lean#L51-L69) sets simultaneous conditions. [M19182, lines 64–122](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M19182.lean#L64-L122) reindexes one family and bounds the mismatch for each label by a sum over the coordinate set. I did not verify archive identity, replay Lean or identify this calculation with the November chain.

[Finite diagnostic](period34.py) tests the conditioning, corrected cutoff, tree and cost algebra. Run `OPENBLAS_NUM_THREADS=1 python3 -E period34.py` here with NumPy. It supplies no Wilson samples or independent check.

The integrating lead read the tile, entropy, corrected cutoff and pressure arguments and reran the finite diagnostic. Same family, without independent or formal verification. The two explicit exponents in §5 use AN34 with its indicated hypotheses. The integration is independent of the analytic spike example there.
