# WB43. Local resampling controls the second moment of the quadratic curl

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, bccheck43. Same-family exploratory argument. Inputs at [f89ff520](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/f89ff5208fa59e9c1c2b69f177b1ba5aa1aa710d) and [BC43](cross43.md) draft with SHA-256 0a847c1210abe0cbc0a93606d9898537c36b3a30850ffe89a55d684b2439dadb. No independent or formal review. This uses [AF41](averagedframe41.md) including its use of [TB41](tree41.md), [SH40](shield40.md), [OA40 §1](annulus40.md), [RL40 §1](relative40.md), their indicated inputs, [BC43 §2](cross43.md) and the rectangle reflection in [XR42 §1](cross42.md). The argument below replaces BC43 §§1,3. It does not use QC41.

Use ordinary isotropic four-dimensional Wilson SU(2), probability Haar, action $\lambda^2\sum_p(1-\operatorname{Re}U_p)$ with half trace. Retain BC43's embedded lifts on even tori and its stationary Perron order, with the shortest period divided by $m$ tending to infinity. Subject to those inputs, both the signed coexact estimate and the two-tree comparison of BC43 hold on
$$
        \lambda^{9/10}\le m\le\lambda^{37/36-\delta}               \tag{1}
$$
for each fixed small $\delta>0$. In particular the conclusion is in first norm for deterministic tests with the support, pointwise bounds, derivatives and corner paths there. It asserts neither tightness of the other tests nor a statement about the location or spectrum of the first crossing.

Fix $0<\kappa<\min(\delta/2,1/120)$ and dyadic $M\asymp\lambda^{5/6-\kappa}$ with any fixed multiplier. Suppress fixed log powers by $\lesssim$. For the open chart of side $M$ use precisely AF41's regime (4), including its cutoffs $\mathcal M<M^{1.05}$, inner $M^{1.025}$ and the reference maximum threshold $M^{.01}$. Indeed $M^{6/5+\epsilon_0}\le\lambda\le M^{10}$ eventually for some fixed $\epsilon_0>0$. Write $A,Y,Q(A)=dA-Y$ for the chart field, scaled faces and curl error, $V$ for the symmetric full-space reference on the **same** open cube, and $E$ for the open one-form energy. Work under normalized restriction to chart success, restoring the unconditional law at negligible cost. In particular all such estimates on $A$ are under the actual marginal, including the exterior weighting. Use the same negligible tails and Lipschitz cutoff convention as SH40. They permit polynomial losses.

## 1. A finite quantity to absorb

Put
$$
 N=\sup_{b,w}\|\langle w,Q(A)\rangle\|_{L^2},
$$
using deterministic face weights of size at most $b^{-2}$ on any ball of radius $1\le b\le M$ intersected with the internal faces. Use the maximum norm for distances, and allow a fixed number of orientations and components. $N$ is finite by the chart restriction. The assertion needed below is
$$
             N\lesssim M/\lambda.                                 \tag{2}
$$
First, for every deterministic one-form $f$ supported in a radius-$r$ ball, $|f|\le r^{-3}$, $1\le r\le M$,
$$
  \|\langle f,A\rangle\|_2+\|\langle f,V\rangle\|_2\le C(1+N).      \tag{3}
$$
For $A$ use SH40 §2 inversion on $(Y+Q(A),\eta)$, where $\eta$ is the projected normal. The transposed kernel applied to $f$ costs $Cr^{-2}$ at distance at most $2r$ and $Cr t^{-3}$ on shells of radius $t>2r$, from the bound $Ck_3$ there. The $Y$ term uses AF41 (3)–(4), the $Q(A)$ term uses $N$, and the normal uses its square sum before restriction and division by the success probability. The bounds $C(r/t)(1+N)$ for distant shells sum geometrically. For $V$, energy Poincaré and the inverse bound $C k_2$ of SH40 give (3) even without $N$, since the squared dual cost is at most $C r^{-6}r^4r^2$. Both marginals have at most polynomial moments at fixed order, and maximum amplitudes bounded up to logs outside negligible events. For the reference use BC43 §2's iteration of Poincaré.

We also need, with no tree, the reference bound
$$
        \|\langle w,Q(V)\rangle\|_2\lesssim \lambda^{-1}\|w\|_{\ell^2}. \tag{4}
$$
For clarity, in the smooth extension of BC43 §2 the local second derivative of $Q$ costs $C/\lambda$. Its first derivative vanishes at zero, and the mean of this derivative at $V$ costs $C/\lambda^2$ coefficientwise by Taylor expansion with local third derivatives bounded by $C/\lambda^2$, the vanishing mean of $V$ and its bounded coordinate second moments. The mean gradient therefore costs $CM\|w\|_{\ell^2}/\lambda^2$ in energy dual. The squared Hilbert–Schmidt norm of the Hessian in energy coordinates is bounded by
$C\lambda^{-2}\sum_{x,y}|w_x w_y|k_2(x-y)^2\lesssim\lambda^{-2}\|w\|_{\ell^2}^2$,
by two inverse kernels and the logarithmic row sum. Apply Poincaré to the gradient in an energy basis and then to the centered observable. Its mean vanishes by common color symmetry. This proves (4) without any estimate on $A$.

## 2. A localized version of the annulus estimate

Consider a resampling cube $J$ of side comparable with $r$, separated from the boundary of the original chart by $cr$, and a surrounding cube $J^+$ with margin $cr$. Keep the corner anchor of the original chart. On the segment between any two successful global fields of polylogarithmic maximum amplitude, the second derivative of the anchored determinant satisfies
$$
 |V_d''[v,w]|\le C_c(r\lambda^2)^{-1}\|v\|_{\ell^2}\|w\|_{\ell^2} \tag{5}
$$
when $v$ is supported in $J$ and $w$ on links with both endpoints at distance $\ge cr$ from $J$. Only such segments are needed in the resampling argument. One can use the global bound SH40 (11) on other segments inside the chart, paying the negligible tails of the two marginals.

Here is the change in OA40 §1 that avoids a factor $M/r$. In its notation take $f$ of unit second counting norm on $J$, $K=G_0d^*$, $z=-(1-KP_A)^{-1}Kf$. Then $\|z\|_{\ell^2}\le CM$ by the row and column sums of $K$ and $\|P_A\|_{2\to2}\lesssim1/\lambda$ on this segment. In particular $\|P_A z\|_{\ell^2}\lesssim M/\lambda=o(1)$. For $H(t)=\sup_{\operatorname{dist}(y,J)\ge t}|z(y)|$ the equation $z=-Kf+KP_Az$ yields
$$
 H(t)\le C(1+\|P_Az\|_{\ell^2})/t+\rho H(t/3),\qquad
 \rho\lesssim M/\lambda,
$$
for $t$ larger than an absolute constant. Use the **square sum of the tail** of $k_3$ both for $f$ and for $P_Az$ near $J$, and the absolute full row bound on the other part. Here $\rho$ may be taken at most $M^{-1/10}$ eventually. Also $\|z\|_\infty\le C$ by the full square sum. Iteration 24 times, stopping at bounded $t$ if necessary, gives $H(cr)\le C_c/r$, since $r\le M$. The root is also at distance at least $cr$, so restoring the anchor by OA40 (3) gives the same restricted row bound for $S=(d^*T_A)^{-1}d^*$. The disjoint-support trace in OA40 §1 now gives (5). Using the full cube in the near-source estimate $t^{-3}\|A\|_2\|z\|_2/\lambda$ could lose powers here.

## 3. Resample inside the original chart, down to the boundary layer

For every cube of side $r$ whose sufficiently large fixed enlargement lies strictly inside the chart, we can couple the two original marginals so that on this cube and a layer of neighbors,
$$
 \Big\|\|\nabla W\|_{\ell^2}+r^{-1}\|W\|_{\ell^2}\Big\|_2
                  \lesssim 1+N,\qquad W=A-V.                      \tag{6}
$$
The innermost norms are counting norms. The outer norm is in probability. This is a separate coupling for each cube. Fixed bounded $r$ needs only the coordinate moments. We detail the uniformity in growing $r$.

Run SH40 §§5–6 with RL40's second marginal, varying links only in interior triples $J^-\subset J\subset J^+$ with sides comparable with $r$ and proportional margins. Each update retains both exteriors with their old joint law and resamples the two conditional interiors by the common-noise coupling there. The first global conditional draw is restored to its chart restriction. The second needs no restoration. As in SH40 §5 the probability of failure averaged over the first exterior is negligible by the cutoff variance bound. This is uniform in the triples since the cutoff is the same global one, the energy Poincaré inequality holds on every interior subspace and the conditional moments cost at most fixed powers of $M$. The stationarity estimates thus also hold at each diffusion time, including for the maximum amplitudes needed in (5), with negligible exceptions. There is no conditioning on a chosen favorable exterior.

Write $B_r(W,J^+)$ for the expression inside the probability norm in (6) on $J^+$. Let $h$ be the componentwise harmonic extension into $J$ of the exterior discrepancy. Cutoff and projection give $B_r(h,J^+)\le C B_r(W,J^+)$. With $W'$ the restored discrepancy of the new pair, the damped difference equation of SH40 (18) gives
$$
 \|E(W'-h)\|_2\le C M^{-1/10}\|B_r(W,J^+)\|_2+
                         C M^2/\lambda^2+O(M^{-\infty}).           \tag{7}
$$
In fact the near drift tested on unit energy variations supported in $J$ uses the cutoff of the time-dependent discrepancy there, with derivative cost $C/r$. The local Hessian bound is AF41's $O(M^{-1/10})$. In SH40 (11) the two counting norms cost $Cr$ each after localization, so $Cr^2/\lambda^2$ is absorbed. In (5) the testing norm costs only $Cr$ by SH40 (4), leaving $C\lambda^{-2}\|W_t\|_{\ell^2(Q)}$, with probability second norm $O(M^2/\lambda^2)$ by stationarity and the coordinate bounds. The near error multiplying the evolving remainder is absorbed in the damping. Use Minkowski on the damped integral, run to time $M$, and restore. The exceptional terms are negligible in second norm by polynomial higher moments, without a simultaneous-in-time success requirement.

SH40 (19) on scale $r$ gives
$$
 \|r\|h\|_{\infty,J^-}+r^2\|\nabla h\|_{\infty,J^-}\|_2
      \lesssim 1+N+\|E(W'-h)\|_2 .
$$
Indeed the first harmonic averaging uses coefficients bounded by $Cr^{-4}$ on a ball of radius $O(r)$, so (3) on the restored $W'$ costs $C(1+N)/r$. The remainder costs $CE(W'-h)/r$ by the ball energy bound. Apply the second harmonic averaging with absolute kernels on the intermediate cube only after taking these pointwise probability norms. Thus the new interior $B_r$ in second norm costs at most $C(1+N)+C M^{-1/10}\|B_r(W,J^+)\|_2$. Start with independent draws costing $O(M^2)$ and use 24 nested triples with fixed fractional margins. Since $M^2(C M^{-1/10})^{24}=o(1)$, this proves (6). The constants can be fixed once for all $r$ larger than a fixed threshold.

For weights of size $r^{-2}$ supported in this cube, bounded maxima of $A,V$ and the local quadratic Taylor bound give
$$
  \|\langle w,Q(A)-Q(V)\rangle\|_2
        \lesssim \lambda^{-1}\big\|\|W\|_{\ell^2(\text{cube enlarged by one})}\big\|_2
                  + O(M^{-\infty})\lesssim r(1+N)/\lambda .
$$
Use (4) for the reference term. To pass to any ball of radius $b$, partition its face bases by depth from the boundary of the original chart. At depth comparable with $r$ dyadic, $1\le r\le b$, use cubes of a small fixed fraction of $r$ so their enlarged cubes fit. Combine all depths at least $b$ at the top scale. Depth within a fixed constant of the boundary uses unit sites and the direct $O_{\log}(1/\lambda)$ face estimate in second norm. At each scale at most $C(b/r)^3$ pieces suffice. Indeed each boundary strip of width $O(r)$ in the ball fits in a box with three sides $O(b)$ and one $O(r)$, and there are eight sides. The weights rescale by $C(r/b)^2$. Hence the total at each depth is at most $C_{\log} b(1+N)/\lambda$. Summing depths and then taking the supremum gives
$$
                  N\lesssim (M/\lambda)(1+N).
$$
Absorb since $M/\lambda$ has strict power slack. This proves (2). The marginal of $A$ has not changed with the scale. In particular the Gaussian divergence in (3) was used once on the original law, without imposing any new boundary condition on the smaller cubes.

## 4. Central paths, ordered derivatives and a larger initial rectangle

Take a central tree of side comparable with $M$, using a sufficiently large chart multiplier. By (6) and (2) there is a cutoff $\widetilde W$ equal to $W$ throughout the tree and its adjacent faces with
$$
 B=E(\widetilde W),\qquad \|B\|_2\lesssim1 .
$$
One may apply (6) on a fixed small fraction of the chart side. We retain the same symbols for scales differing by fixed multipliers. Along any prescribed path of $O(\log M)$ signed runs in this central region, lying in a side-$s$ box, $1\le s\le CM$,
$$
                  \sum_{y\text{ on path}}|W_y|\lesssim\sqrt s B.   \tag{8}
$$
Indeed the path has $O(s\log M)$ occurrences, and the absolute row sum of the energy inverse over them is logarithmic by line summability, including repeated visits. Apply energy duality with signs chosen per occurrence.

For the SU(2) path product in $V$ the gradient in energy dual costs $\lesssim\sqrt s/\lambda$ by the same reasoning. Poincaré gives that cost in second norm about its mean. Common color invariance makes the mean real, and it is positive by direct telescoping with cost $\lesssim s/\lambda=o(1)$ in first norm. Since the product has unit norm, its second-norm distance to the identity is therefore $\lesssim\sqrt s/\lambda$. This reasoning controls the quaternion, including its sign. By (8) and the smooth extension this remains true for the product in $A$. For a closed loop this is the raw Wilson chord, since the gauge conjugates the product. Thus each prescribed rectangle of sides at most $M$ costs $\lesssim\sqrt s/\lambda$, using a chart centered on it. The same bound holds for a fixed connector of size $M$ in an existing central chart.

Now double as in XR42 §1, starting at side $M$. For a rectangle of larger side $s$ up to $O(m)$,
$$
            \|1-U_{\rm rectangle}\|_2
                  \lesssim(\sqrt s+s/\sqrt M)/\lambda.             \tag{9}
$$
The reflection identity applies to the actual law after removal of the negligible restriction, at every length. It gives a factor $\sqrt2$ per doubling of a single axis, and binary concatenation costs the geometric sum. Sorting logarithmically many signed runs preserves (9) up to logs, since adjacent swaps charge rectangle chords in the same coordinate ranges. In particular (9) does not presume the existence of a chart above side $M$.

For the nonlinear transport take $|w_x|\le M^{-2}$ on any subset of the central tree and use $R_x,S,P,S_y$ of BC43 §2. Then
$$
                 \mathbb E|P(A)|\lesssim\sqrt M/\lambda.           \tag{10}
$$
The reference estimates BC43 (5)–(6) apply because $M/\lambda$ has power slack. In using BC43 (6), the quantity differentiated is the whole path product times the face, with the plain differential subtracted. In its twice-differentiated path part each ordered pair is indexed by its later occurrence $y$ and an element of the unique prefix through $y$. The coefficient after the later insertion is the **whole** descendant sum rotated back by its common prefix, so its norm is $|S_y|$. Two earlier prefixes have double kernel sum $O_{\log}(M)$ by line summability, and the other two indices cost $O_{\log}(M^2)\|w\|_{\ell^2}^2$ by BC43 (4) and (5). This gives $O_{\log}(M^{3/2}/\lambda^2)$ after the square root. On reversed runs the factor is differentiated with its own sign. Pairing geometric links first without retaining the occurrence would drop the common-prefix argument.

For the actual difference expand the entire product about $V$, with linear term $DP(V)[\widetilde W]$. Cauchy and BC43 (6) give $\lesssim\sqrt M/\lambda$ in first norm for this term and for $P(V)$. The Taylor remainder of $Y$ costs $C M^{-2}\|\widetilde W\|_{\ell^2}^2/\lambda\le C B^2/\lambda$. For $(R(A)-R(V))DY(V)\widetilde W$ the path difference costs $\lesssim\sqrt M B/\lambda$ by (8), and the weighted absolute face derivative sum costs $\lesssim B$ by $\|d\widetilde W\|_{\ell^2}\le B$ and $\|\widetilde W\|_{\ell^2}\le C M B$ on the usual good event. Finally telescope $R(A)-R(V)$ against $Y(V)$ in path order, with the earlier factors at $A$ and later factors at $V$. After subtracting the linear insertion at $V$ the earlier prefix change and the Taylor remainder at that occurrence cost in total
$$
 \lesssim \frac{\sqrt M B}{\lambda^2}\sum_y |W_y|\,|S_y(V)|
          \lesssim \frac{M^{3/2} B^2}{\lambda^2}.
$$
Indeed (8) bounds both a prefix change before division and a single $|W_y|$. Each suffix is still at $V$, so the simultaneous BC43 (5) bound and BC43 (4) at unit scale apply to the sum by duality. Logarithmic moments give negligible exceptions, which cost negligibly even after the polynomial moment losses. This proves (10) directly without a split or a second moment on the nonlinear remainder.

## 5. Use the actual tree cells before the linear replacement

Use BC43 §4's partition at spacing comparable with $M$ and the same chart for all cells intersecting a patch. For a cell root $c$, the rotation outside the local chart packet is $\operatorname{Ad}_{T_cG_c^{-1}}$. Comparing two such rotations by a connector inside the chart costs (9) with $s$ their first common cell side, or $s=O(m)$ for two trees including the actual trunks. This uses the path estimate for the chart connector and the raw loop estimate for the two prefixes with that connector. At this step use the original **true** second moment by TB41 in each cell, with the prefix removed from the norm. For reversed tree axes use [HT42 §1](chartcheck42.md) on the original positive face bases. Only then replace the chart packet by its linear differential using (10). Every use of the coupling is for one prescribed patch or path. There is no change to the raw joint law in any comparison of dependent rotations.

For $d^*l$ the patch coefficients $d^*(\chi_i l)$ cost $O(1/(mM))$. Include all incident face bases, including any canceled in $d^*l$ before differentiation of the hats. If necessary, extend the original dyadic tree by a fixed number of ancestor levels to contain the entire test support inside, making the old cube an interior subcell. After the old common trunk, append the reverse of the new tree path to the old corner, then use the new paths. This leaves the old readings exactly unchanged, since the old paths are suffixes. On each patch $\langle d^*(\chi_i l),dA\rangle=0$ exactly with the unified rotation. The number of patches where a first common side $s$ occurs is at most $C(m/M)^4 M/s$, since two adjacent covered cells must meet a coordinate cut of spacing $s/2$ within $O(M)$ of the patch. Thus the total first norm costs
$$
 \lesssim (m/M)^3\sqrt M/\lambda .
$$
For the difference of two trees with a common root and arbitrary deterministic face weights $O(m^{-2})$ on their overlap, the identical two linear terms cancel. The cost is
$$
 \lesssim (m/M)^2(\sqrt M+\sqrt m+m/\sqrt M)/\lambda
       \lesssim m^3/(\lambda M^{5/2}).
$$
Both bounds vanish in (1) since $3(37/36-\delta)-1-(5/2)(5/6-\kappa)=-3\delta+5\kappa/2<0$. Finite-window convergence at fixed cutoff gives the Perron order as in BC43. The endpoint with no slack is outside this proof.

**Adverse tests and scope.** Using the bulk count $(b/r)^4$ at the chart boundary would charge $M^2/\lambda$ at the smallest scale. Using the raw unanchored inverse at the rooted determinant would not satisfy its equation with the prescribed anchor. Starting the doubling at $\lambda^{4/5}$ still leaves a cost $(m/M)^3 M/\lambda^{7/5}$ for the coarse seams. The finite tests [bccheck43.py](bccheck43.py) and [log](BCCHECK43.txt) address these losses and the rooted inverse formula, without testing the asymptotic Wilson inputs. The proof still needs the earlier true-law ball estimate and the nontrivial reference derivative bound. A massive Gaussian curl passes the same coexact test, so the estimate does not decide the mass, vacuum, characteristic equation or matching at the first crossing.

**Search.** Limited searches of main and open PRs for “Wilson Whitney boundary” and “Wilson Bianchi coupling” gave no direct result. An arXiv search on Wilson Bianchi identities, weak coupling, Whitney decompositions and curl estimates returned no matching derivation in the results inspected. No external theorem is imported here. I used the local proof steps cited above. This is same-family evidence on the draft, without an audit of their entire dependency chain.
