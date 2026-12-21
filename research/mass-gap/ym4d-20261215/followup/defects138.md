# Removing exceptional data from the Wilson strip forecasts

21 December 2026 UTC. Working argument, independent verification open. This addresses [CG137 §5](period137.md) and the final question in [RR137](records137.md) by **marginalizing** the exceptional data. Individual exceptional assignments need not have small influence. No empirical premise.

**Concurrent work.** After deriving the two-copy proof we found [FR138 §§3–5](finite138.md) and [CN138](critic138.md) on the live branch, already integrating defects for two finite records centered on the two projected rows. There is substantial overlap of mechanisms. Here the strips lie **between** the two targets, the test retains the actual dense histories under either law, and the sign extension uses individual face potentials. Section 6 also removes one full coarse spanning tree of readings from each strip and gives a finite option under the same conditioning. This pass provides no independent check of the other argument.

## 1. What can be discarded

Take isotropic four-dimensional pure Wilson SU(2), probability Haar, face weight $\exp[-\beta(1-\operatorname{ReTr}U_p/2)]$, spatial torus of even side $s$, $V=s^3$, time period $8\mid M$. The full gauge-invariant transfer $R$ uses both spatial half weights, temporal integrations and its actual Perron divisor. Write $K=R^{M/2}$, $P_0$ for the eight-sign spatial flat projection. For rows $X,Y$ at distance $M/2$ use either law of [NP137 §1](project137.md),
$$
 A(x,y)=\frac{\sum_a K(S_a x,y)^2}{8\operatorname{Tr}R^M},
 \qquad P(x,y)=\frac{(P_0K)(x,y)^2}{\operatorname{Tr}P_0R^M}.
$$
For $A$ add the independent uniform flip at $X$ after drawing the ordinary circle. For $P$ place the two averaging seams outside the central half around $Y$, one on either side of $X$. Integrate their labels with their weights. All posteriors below use the chosen law $F$, including this extension to the field.

Use two time strips, of $w$ consecutive vertex layers each, strictly inside that central half, one per open arc, separated from the marked rows and the ends of the half by at least two steps. Use the four-dimensional grid of CG137 §§2,4,5 on each strip, with vertex boxes of sides in $[h,2h)$ and at least three boxes in each periodic direction. **Retain only $B$, the straight coarse products between box roots, including those in time.** There are $O(Vw/h^4)$ quaternions. No flag, cap label, exceptional link or acceptance coin is in $B$.

Take $M/m\to A_*>0$, $s/m\to D_*\in(0,\infty)$ and $c_0\log m\le\beta\le m^{C_0}$ for some fixed positive $c_0,C_0$ as in [MP112 (2)](match112.md). Take integer
$$
 2\le h\le c_1\min\{(\beta/\log(2\beta))^{1/8},m^{1/5}\},
 \qquad w=\lceil C_1 h^2\log m\rceil .
$$
With the inputs of [ST125 (1)](strip125.md), [AC116 §§2–3](affine116.md) and [CG137 (6)–(9)](period137.md), for any prescribed $p>0$, choosing $c_1$ small and $C_1$ large gives
$$
 \epsilon=E_B\operatorname{TV}\big(F_{XY\mid B},F_{X\mid B}\otimes F_{Y\mid B}\big)
 \le m^{-p}.                                                        \tag{1}
$$
TV is half the $L^1$ distance. This is an **average over the common record**. The stronger uniform log bound CG137 (10) retains the exceptional data. The proof cannot simply delete their low-density set. At logarithmic running its expected count need not vanish and even the regular record can exceed a whole row.

## 2. Conditional copies and the boundary of a defect

Draw $B$ once and two conditionally independent full fields with this same $B$. Each copy has its original unconditional law. Given $B$, (1) compares the laws of $(X_1,Y_1)$ and $(X_1,Y_2)$. We construct extra variables under which a switch of the two $Y$ exteriors preserves the weight except when connected to the $X$ exterior. The comparison is for the raw rows, so it also controls any of their partial readings.

On each strip fix the rooted axial forests of CG137 §5 to identity, leaving the box roots unrotated. The retained corner crossings in these frames are exactly the common $B$. The forest variables factor as independent Haar by the vertex changes, rotating incident exterior links too. Neither marked row is changed. With this fixing, the reference centers in both copies are identical, namely identity inside boxes and the corresponding corner product along each seam. This uses no flatness around a coarse square.

In the proof only, apply the local flags of CG137 §5 to each copy. Use
$$
 t=K_0\sqrt{\log(2\beta)/\beta},\qquad \delta=C h^2t
$$
and its angular caps. A cap failure pins the failed value and triggers the box and seam pins of that construction. At each internal face integrate the independent acceptance uniform, keeping just its binary outcome. An accepted face then has weight $e^{-\beta\Phi}$ for AC116 (3), with affine expansion in the cap charts leaving the first-stage pins fixed. A rejection has the nonnegative difference of the original and accepted weights and pins every argument. Keeping the uniform itself would impose extra inequalities on free links.

Call each cap failure or rejection in **either** copy a defect. It has a witness plaquette with chord $>t$ in a fixed $O(h)$ neighborhood, by the path and affine errors in CG137 §5. Include in a frozen set in **both** copies the following variables.

* Freeze all strip links in a radius $C_2 h$ neighborhood of each defect, with $C_2$ sufficiently large to contain all first-stage changes of chart or pin status, every argument of every rejected face, their local determining data and at least one more full face-neighbor shell.
* Freeze both exteriors and end layers, including a shell at the two boundaries of each strip. Each exterior joins the corresponding ends of the two strips. Leave ordinary chart centers unchanged when freezing extra variables.

Here and below distances are lattice distances within each strip, periodic in space. The first-stage rules use only a box and its incident seams or one seam. A radius larger than ten box diameters plus ten lattice units suffices for their influence and the additional face shell. Merge frozen neighborhoods meeting or touching a common face, and merge if a flag rule uses data from both. Include only actual failures and rejections when taking these neighborhoods. Successful cap constraints outside are separate one-link ball constraints. Decisions on first-stage pinning are fixed by the cap failure set, so there is no further long-range test.

Condition on the two frozen configurations **up to simultaneous interchange on each connected patch**, including all its flag outcomes. The positions of the union of the defects are invariant under these interchanges. More formally, first sum over the two finite flag patterns, partition into orbits of the resulting pairs of patterns and frozen values under patch permutations, and integrate on each orbit with the original product Haar reference on frozen links. Permutations preserve that reference. Constraints on failed links and rejections, face factors entirely frozen and chart Jacobians on frozen links go with their patch. Their products over the two copies do not depend on the interchange. Equal configurations can be counted twice by adding a fair redundant sign. There is no conditioning on the equality of two independent continuous samples.

Each remaining integral has a common product of balls. Every face meeting a free variable is accepted twice and sees no first-stage change. Any extra frozen argument of such a face belongs to both ordinary caps. The cut through this halo is essential. It ensures that the two ordinary affine expansions use the **same** center differential before the nearby frozen coordinates are substituted. The exterior signs, including latent flips or seam labels, are part of their corresponding patches. If the exteriors have already merged, count a connection immediately.

## 3. A positive expansion for the remaining interaction

For every accepted face $i$ meeting both a free and an extra frozen argument, allow a separate sign $\sigma_i$. All its frozen arguments use the same choice of the two assignments in the first integral and the opposite choice in the second. Impose equality of these signs within a patch **after** extending to arbitrary sign assignments. Write $H$ for the sum of the two log integrals. Copy interchange gives $H(-\sigma)=H(\sigma)$. Before imposing the equalities we have
$$
 |\Delta_i\Delta_j H|\le C\beta h^4 \exp[-c\,d(i,j)/h^2]\quad(i\ne j),          \tag{2}
$$
where differences switch a sign and faces in different strips have zero interaction.

Indeed interpolate the two choices of each face by convex combinations of its costs. At all settings and interpolation parameters the Hessian on the free product of balls lies between $c\beta h^{-4} I$ and $C\beta I$. For the lower bound each accepted face keeps at least half its **common** squared center differential, minus $C(t+\delta^2)$ per incident block in unscaled units, by AC116 §2. Omitted faces see zero free variation. Use CG137 (6) with all frozen variations zero. The ordinary internal and seam centers on the rectangles required there have not changed. The logarithmic Haar correction costs $O(1)$ per block. Choose $K_0$ first and then $c_1$ small so $h^4(t+\delta^2)$ is sufficiently small. The norm bound and locality hold also when signs belonging to the same patch are artificially separated.

The mixed derivative of a log integral is a covariance of two local cost differences. Each has gradient of norm at most $C\beta$ by the capped affine formula, supported on its face. In AC116 §3 take weights $\exp[c\,\operatorname{dist}(e,i)/h^2]$ on link blocks $e$. Distances differ by $O(1)$ on any face, so symmetrizing costs $O(c^2\beta h^{-4})$ per block, absorbed by the lower bound. The weighted Neumann estimate gives (2) upon integrating the two parameters. This step has no volume prefactor and requires the common domains of §2.

Partition each strip into cells of side lengths in $[L,2L)$, $L=\lceil K_1 h^2\log(2\beta)\rceil$. Use a large constant $K_1$ and then take $C_1$ large enough for many time cells. Assign face indices to cells at their bases. Order the indices. Starting with all signs fixed to $+$, telescope $H$ by inserting actual signs in order. In the $i$th increment first use only earlier signs at cell distance at most one from $i$, leaving all others at $+$. Then increase this radius one shell at a time. Each shell difference at radius $k\ge2$ is bounded in absolute value by the sum of (2) over earlier indices in that shell, by switching them one at a time. Replace **each** local term $U$ by $(U(\sigma)+U(-\sigma))/2$. This preserves their sum, up to the original constant, and makes every term even on its own support. It does not enlarge the oscillations.

Short terms always join their supports. For every longer term expand
$$
 e^U=e^{\min U}+(e^U-e^{\min U}).
$$
The second, nonnegative choice opens a connection among the signs in its ball. Given the signs these choices are independent, with open probability at most $1-e^{-\operatorname{osc}U}\le\operatorname{osc}U$. For each cell and $k\ge2$ the sum of these bounds over centers in the cell is at most
$$
 C L^8(k+1)^4\beta h^4 e^{-c(k-1)L/h^2}\le\beta^{-a k}                         \tag{3}
$$
for any fixed large $a$ by choosing $K_1$ large. Cell distance uses the maximum of the cyclic spatial and ordinary time index distances. Use that $h^2\le\beta^{1/4}$ and absorb the polynomial. The proof only needs a fixed $a$. Distinct cell-radius pairs involve disjoint coins.

Join the compulsory patch equalities as well. For fixed expansion choices a simultaneous flip of all the signs of any connected component preserves the weight. If the two exteriors are disconnected, flip the component containing $Y$ and leave $X$ fixed. Include an unconstrained sign for a patch without boundary incidences. Thus arbitrary bounded indicator tests of the full joint pair depending measurably on $B$ have the same integral on the disconnected event for the two assignments in §2. The TV error is bounded by the probability of connection. The coupling and expansion are proof devices, with no sampling assertion about the posterior of their signs.

## 4. Pricing a crossing without a volume loss at each defect

For any $l$ specified distinct cells, the probability that every cell contains a defect is at most $\beta^{-a l}$ after increasing $K_0$. Indeed select at least a fixed fraction with pairwise disjoint witness neighborhoods by greedy deletion of boundedly many neighbors. In at least half of these the witness is in one common replica. Union bound the choices of replica, subset and witness locations, at most $(C L^4)^{O(l)}$. In that replica each event concerns distinct plaquettes. Apply ST125 (1) with one-link paths and threshold $t$, retaining a largest group with the same crossing axis. Each distinct plaquette in this group uses a different row link within its step. This gives $\exp[l(C-c K_0^2\log(2\beta))]$ before the polynomial loss. For $P$ the whole group is in one ordinary half so NP137 (3) and Cauchy cost a factor $\sqrt8$ and half the exponent. The use of one replica invokes only its **unconditional marginal**. No such bound at prescribed $B$ is needed. Constants can be chosen in order, since the power in the polynomial cost of $L$ is fixed independently of $K_1$ and all constants are fixed before refinement.

Enlarge the graph to occupied balls of cells. Each defect cell and the two end walls occupy a fixed-radius neighborhood covering all deterministic short terms and patch joins. This suffices because every free/frozen face is within $O(h)$ of a defect or an end. A long open term occupies a ball of radius $C(k+1)$ at its center cell. Distinct long labels cost the product of (3) conditional on signs and patch data. Average this bound before using the preceding joint defect estimate. This prices a list of distinct defect cells and distinct long labels even if their regions overlap.

A connection needs a chain in at least one strip between its two end walls. Take a simple path of overlapping balls, indexing a defect by $k=1$. The sum $b$ of its indices is at least $c w/L$ once $w/L$ is large. For given indices the initial wall position costs at most $CV$ and choices of centers cost at most $\prod C(k+1)^8$. Indeed each successive displacement is bounded by a constant times the sum of neighboring radii in dimension four. Count compositions of $b$ by $2^b$. The total is bounded by
$$
 CV\sum_{b\ge c w/L}(C'\beta^{-a})^b\le CV e^{-c' w/h^2}.
$$
The wall-to-first displacement is included in the count. Shortest paths do not revisit an end wall. This proves (1) by increasing $C_1$. Bounding the worst cluster by a small Dobrushin row sum would have no justification.

## 5. Consequence for all dense histories

Use the actual strict prefix $z$ at gate $i$ in any fixed order of $Y$. Set
$$
 H_b(du)=F(U_i\in du\mid b,z),\qquad f_i^*=\int H_b\,dF(b\mid x,z),
 \qquad h_i=\int H_b\,dF(b\mid z).
$$
Here $b$ denotes a value of $B$. The last is the true conditional without $x$. Let $f_i$ be the true conditional with $x$. Integrating (1) through the prefix and applying the triangle inequality to replace the prefix law of the product by the true one gives
$$
 E_{x,z}\operatorname{TV}(f_i,f_i^*)\le 2\epsilon .
$$
Indeed first include $B$ in the histories. The joint TV costs $\epsilon$ and the difference of their marginals costs at most $\epsilon$. Then marginalize $B$ with the true posterior. With $D(f,h)=\int(f-h)^2/[2(f+h)]$, the absolute derivative of its integrand in $f$ is at most $3/2$. Thus for **any** sublist $J$,
$$
 \left| E_F[1\wedge\textstyle\sum_J D(f_i,h_i)]-
 E_F[1\wedge\textstyle\sum_J D(f_i^*,h_i)]\right|\le6|J|\epsilon.              \tag{4}
$$
The total error is $o(1)$ at $p>3$. All earlier pins remain, including in [SH137](shell137.md) and [FP136](prefix136.md). In fact $\sum_i E\,{\rm KL}(f_i\Vert f_i^*)\le I(X;Y\mid B)$ by convexity and the chain rule. This is $\le C\beta V\epsilon$ by symmetrizing KL, since conditional densities of either target row given any remote data are bounded between $\exp(\pm C\beta V)$ relative to Haar by counting incident faces. This last estimate uses the locations of $B$, away from the targets.

For sampling, draw a new $B$ at the indicated pins and then a new field at $(B,z)$ without $x$. A signed square takes two independent such pairs of experiments at the same outer history. Include fresh relative flip posteriors for $A$ and both weighted seam labels for $P$. In rooted coordinates $B$ pins individual crossings. With all other links proposed by product Haar, and uniform prior labels, exact rejection at these or the original pins takes at most $\exp(12\beta MV)$ trials in mean by the range of all $6MV$ face costs. The flag-pattern reciprocal in CG137 §7 disappears. This remains an expensive oracle.

The remaining signed integral of $H_b$ against $F(db\mid x,z)-F(db\mid z)$ can be large. A common coarse bit can encode an arbitrarily slow neutral excitation even if (1) has zero error. An omitted common bit with conditional probability $p_B$ of one costs at least $2 E[p_B(1-p_B)]$ in (1). A positive lower bound violates (1), whereas a superpolynomially rare bit can escape this TV argument. The subsequent transfer-to-trace bound is essential. **Next** bound the sum on the right in (4) for the pin-dependent ordinary products, before applying a square to any separate assignment. The requested $1/3000$ for the LC135 approximations still needs a margin for $o(1)$. This argument does not show it, nor establish a gap or a matched theory.

## 6. Coarse cycles suffice, including with a finite channel

In each strip take a deterministic spanning tree of its graph of box roots. Fix its corner crossings to identity by rotating each box as a whole, keeping the tree root unchanged. Rotate all incident exterior links as well. Under product Haar in the first forest frame, the tree products are independent Haar coordinates and the new off-tree crossings are the original coarse edges conjugated at their two ends by the tree transports. This follows by successive integration from leaves to root and left and right invariance on every other link. Gauge invariance leaves every face weight unchanged, and neither marked row nor flip is touched. Thus the removed coordinates are independent of the transformed field, including $(X,Y)$. Given the full coarse products, the conditional joint row law depends only on the transformed chords. Statements (1) and (4) hold identically with just those chords. For $k$ boxes and $k_s$ spatial boxes per time layer there are $4k-k_s$ coarse edges and $3k-k_s+1$ chords. One may erase **all** temporal edges and a spatial tree at the first layer this way.

Alternatively report on each transformed chord only the independent symbol of [CN138 (1)](critic138.md) at precision $\gamma=\beta/h$. This is a new channel applied **after** gauge fixing, not deletion of noisy symbols from the original channel. Each alphabet has size $O((\beta/h)^{3/2})$. Here is the change to the proof of (1).

* Condition on these symbols. The coarse tree crossings remain fixed at identity. Every other crossing of a given seam has as center the reported node of its corner, or identity for a tree seam. At chord corners retain the symbol likelihood on the **moving** corner. On tree seams the corner error is zero. First-stage caps now include moving corners. The path bound uses also the corner error, which exceeds $\sqrt h\,t$ with probability at most $C\exp(-c\beta t^2)$ by CN138 (2). A defect therefore has either that witness or a plaquette witness. In §4 select a common witness type as well as a common copy, losing a fixed factor. Distinct symbol errors in that copy multiply conditionally on the field before conditioning on the symbols. Its unconditional law is the true field with this channel.
* On the free set CN138 (4) bounds the velocity norm squared by $Ch^4$ times the face differential squares plus $Ch^3$ times the moving corner squares. Set the tree variations to zero. CN138 (3) supplies the latter curvature at precision $\beta/h$ after multiplying the inequality by $c\beta h^{-4}$. For faces wholly frozen, use formal centers with zero variation. Boundary faces still see the identical capped center assignment in both copies. Frozen symbol likelihoods have invariant products under swaps. Free symbol terms are single-link, add no mixed interactions and are common to all signs. This establishes the same Hessian estimate for every artificially separated sign assignment, so (2)–(4) follow unchanged.
* At pinned symbols, take Haar tilted by the normalized symbol likelihood on each moving corner before the Wilson rejection step of §5, counting such a one-link draw as a primitive. There is no rare-pattern reciprocal. Exact transformed chords and noisy transformed chords are distinct tests. No conditional independence of the links follows from either channel.

This reduces the observed variables in the dense posterior formula without requiring a cheaper sampler for the physical field. A single conclusion about one period still requires cancellation between the two posteriors. In particular, a shared finite symbol can carry the slow bit. The projected sufficient test of NP137 (6) uses $1/48$ at $M\le\eta s$, and the same ordinary forecasts admit $1/1700$ at $10M\le\eta s$. These are distinct from the requested $1/3000$.

The two-copy mechanism was motivated by J. van den Berg and C. Maes, [Disagreement percolation in the study of Markov fields, pp. 749–750](https://doi.org/10.1214/aop/1176988728). Their setting is background. The expansion, joint tails and conditional geometry used here are as above. [Finite checks](defects138.py) exercise the sign expansion and posterior projection. Same-lineage criticism prompted the common halo, the separate face assignments and the use of averaged TV.

## 7. An error relative to the loss after arbitrary waits

Here is a separate stationary comparison. It uses **all** of [CG137 §6](period137.md)'s record $\mathcal B$, including the exact exceptions and random temporal offset. It does not use the averaged deletion of §§1–6, which need not respect relative errors on rare states. Work at fixed cutoff and finite spatial side in the ordinary stationary cylinder, with Perron Markov operator $P$ and gauge-invariant row functions. Take $f=P^j g$ for any $L^2$ centered neutral $g$ and integer $j\ge0$. Put $J_i f=E[f(X_i)\mid\mathcal B]$, $C_n=\operatorname{Re}\langle J_0 f,J_n f\rangle$ and $c_n=\langle f,P^n f\rangle$. For $n\ge1$, $a=(c/C)h^{-4}\in(0,1)$ from CG137 (9),
$$
 |c_n-C_n|\le \rho_n(\|f\|^2-C_n),\qquad
 \rho_n=\operatorname{sech}(2n\operatorname{artanh}\sqrt a)
           \le 2e^{-2n\sqrt a}.                                      \tag{5}
$$
Thus the **loss** $1-c_n/\|f\|^2$ for a nonzero waited state is between $1\pm\rho_n$ times the analogous record loss, even for an arbitrarily small loss. This applies at $n/m\to A>0$ if $h^2=o(m)$. Two independent completions given the *same* entire record realize $C_n$. A common completion gives $c_n$.

**Proof.** First freeze the exterior of a finite band as in CG137 §6. In its product of free balls let $d\nu=e^{-U}dx/Z$. On vector fields $v$ in $H^1$ tangent on each face (only block $e$ tangent on its own sphere), set
$$
 D(v,w)=\int(\partial v:\partial w+C\beta v\cdot w)\,d\nu+
 \sum_e\int_{\partial_e}v_e\cdot w_e\,d\nu_\partial/r_e ,
$$
where $r_e$ is the ball radius and the surface density uses the same weight and divisor. Work first over the reals. In the volume term replace $C\beta I$ by $U''$ to obtain $A(v,w)=D(Mv,w)$. Then $aI\le M\le I$ in $D$. For smooth $F$ let $x_F$ be the $D$ representative of $w\mapsto\int\nabla F\cdot w\,d\nu$. One has
$$
                 \operatorname{Cov}_\nu(F,G)=D(x_F,M^{-1}x_G).
$$
Indeed solve $Lu=G-\nu G$ with zero normal derivative for $L=-\Delta+\nabla U\cdot\nabla$. Integration by parts gives $A(\nabla u,w)=\int Lu(-\operatorname{div}w+\nabla U\cdot w)\,d\nu$. On face $e$, differentiating the Neumann condition tangentially gives $\partial_{\mathbf n}\nabla u\cdot w=-\nabla_e u\cdot w_e/r_e$. All other blocks have zero normal derivative there. To justify the formula at corners, use the product Neumann Laplacian basis on balls. The weak solution belongs to the unweighted Neumann graph domain since $\nabla U$ is bounded at this fixed geometry. Finite spectral sums converge in that graph norm and in $H^2$ by the unweighted version of the same integration identity on smooth sums with $w=\nabla u$ and nonnegative boundary term. Traces then converge too. Thus $M\nabla u=x_G$, yielding the identity.

The form $D$ is diagonal in the **vector index** even though fields depend on every coordinate. Hence $x_F$ is supported on the derivative indices of $F$. Applying $M$ extends that support by at most one plaquette step by locality of $U''$. For two rows $n$ apart in the tree frame, no polynomial of degree $n-1$ in $M$ can pair the representatives. Gauge invariance lets one use the same transformed row links. With $T_n$ the first-kind Chebyshev polynomial use
$$
 r(x)=T_n((1+a-2x)/(1-a))/T_n((1+a)/(1-a)).
$$
Subtract $(1-r(x))/x$ from $1/x$. The remaining pairing is bounded by $\rho_n\sqrt{\operatorname{Var}_\nu F\operatorname{Var}_\nu G}$ by applying Cauchy to $M^{-1/2}x_F,M^{-1/2}x_G$. Complexification gives the same result. Pass to the whole record at fixed side and cutoff by the vanishing boundary oscillation of CG137 §6 on smooth marks, then by $L^2$ approximation. Offset stationarity gives equal expected conditional variances $\|f\|^2-\|J_0f\|^2$ at both times. Cauchy first on those variances and then on the two record means proves (5).

**Checks.** The Gaussian path precision with diagonal $17,34,\ldots,34,17$ and neighbors $-15$ has spectrum relative to $32\operatorname{diag}(1,2,\ldots,2,1)$ in $[1/16,1]$ by edge squares. Its corner correlation equals $\rho_n$ at $a=1/16$ by tridiagonal cofactors, checked in the companion code. Compare [Johnsen (1.2)](https://arxiv.org/pdf/1703.10011#page=1), [Le Peutrec (1.13)](https://www.math.sciences.univ-nantes.fr/~lepeutrec/fr/Recherche_files/Brascamp-Lieb-Bdy-2.pdf#page=5) for smooth boundaries, and [Benzi, Boito and Razouk §9](https://people.cs.dm.unipi.it/boito/bbr13.pdf#page=45) for inverse decay. The product-face and relative-loss argument above is same-lineage work. No lower bound on the record loss has been obtained. A gapless extra bit explicitly retained in the record would obey (5) with equality of the two correlations. Neither (5) nor this test controls a trace by summing over an unbounded multiplicity.
