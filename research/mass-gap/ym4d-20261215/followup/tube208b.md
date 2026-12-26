# TB208b. Tube estimate for the two Wilson forecasts on the actual display law

26 December 2026 UTC. Working argument conditional on [GT176i (1)](gauss176i.md) in the geometry of [PR176i §1](perimeter176i.md). Use the ordinary four-dimensional isotropic Wilson SU(2) integral, Haar probability, cost $\beta|1-U_p|^2/2$ on each face, including both spatial half weights and all temporal integrations, with the actual Perron divisor in [PC207](poisson207.md). No chart or uniform-in-wall estimate is assumed.

## 1. A bound independent of the spatial volume

Take the closed spatial cube $Q=\{0,\ldots,r+1\}^3$, interior $Q^o=\{1,\ldots,r\}^3$, $r\ge2$, $s,B>4(r+2)$, $\beta\ge C_0r\log(2r)$. Links wholly in the spatial boundary of the cube and temporal links based there are the wall. In a time interval the private variables are spatial links with at least one endpoint in $Q^o$ and temporal links based there. A layer contains the temporal links starting there. No face containing a private variable meets a spatial link outside the closed cube.

Put the chosen PC207 crossing in a central band and condition on the records $Z$ of both crossings as in [SC207](offset207.md), at any deterministic exposure schedule including the shifts. The choice of schedule is independent of the field. Reveal the wall $W$ in a padded interval around this band. On each side there are $n\ge1$ available adjacent-layer interfaces in the padded interval strictly away from observed crossings. Require the wall throughout both endpoint layers of these interfaces and the entire interval between them. Only the central crossing meets this interval. Use no interface splitting either crossing or any tested mark. At the central crossing include all auxiliary starting-frame variables based on the wall in $W$. Let $F$ be bounded by one, supported on private and wall data in the central band, including these frame variables. Let $\mathcal O$ be all the raw and auxiliary variables beyond the padded interval, allowing also all spatially exterior data disjoint from private links in that interval. Keep a spare layer at each inner and outer end so no temporal link transformed below or its inverse coordinate formula meets $\mathcal O$. Then
$$
 E\left| E[F\mid Z,W,\mathcal O]-E[F\mid Z,W]\right|^2
 \le C\exp(-c n e^{-C r^3}).                                      \tag{1}
$$
The same upper holds for $E|\operatorname{Cov}(F,H\mid Z,W)|$ for bounded $|H|\le1$ on the exterior, or other functions of $(Z,W,\mathcal O)$ with that bound. These estimates are averaged over the actual Wilson displays and wall. A choice of $F$ depending additionally on $(Z,W)$ is allowed. Any enlargement of $(Z,W)$ by a subrecord of $\mathcal O$ costs at most the same mean squared prediction change, by orthogonal projection. For $F,H$ defined before the extra wall observation,
$$
 \operatorname{Cov}(F,H\mid Z)=
 E[\operatorname{Cov}(F,H\mid Z,W)\mid Z]+
 \operatorname{Cov}(E[F\mid Z,W],E[H\mid Z,W]\mid Z).              \tag{2}
$$
The first term has mean square bounded by a constant times (1). This estimates a part of the covariance *before* squaring. It makes no independence claim for the second term.

## 2. A row frame with bounded mean squared cost per link

All gauges on the boundary are identity. Work separately at each spatial row in the interval. For a fixed interior vertex $x$ choose a path $P_x$ from the boundary vertex $o=(0,1,1)$ through $a=(1,1,1)$ to $x$, using a common shifted hierarchy for all interior vertices. For $D$ a power of two with $r\le D<2r$ use one offset uniform in $\{0,\ldots,D-1\}^3$. Intersect shifted dyadic boxes at each side $d=1,2,\ldots,D$ (powers of two) with $Q^o$, deleting empty boxes and adding $Q^o$ as a common top box. Representatives are lower corners. Join the representative of each parent to that of its child by the coordinate-ordered monotone path. Concatenate down to $x$. Repeated boxes and zero segments present no problem. The offset average $\mathcal M$ below is exactly a finite sum, independent of all other randomizations.

Set $A_x=\mathcal M U(P_x)$ and $g_x=A_x/|A_x|$, choosing identity if the denominator is zero. Write $V_e=g_xU_e g_y^{-1}$ for a spatial edge from $x$ to $y$. In the next estimates $D_R$ denotes the chord $|1-U(R)|$ of a coordinate rectangle with longer side $b_R$. For nonnegative coefficients $c_R$ use the price $P=\sum_R c_R\sqrt{b_R}$ for $\sum_R c_R D_R$. All rectangles lie in the closed spatial cube. Their prices are deterministic.

* The chord between a path down from a level-$d$ representative and the direct coordinate-ordered path with the same endpoints is bounded by a positive sum of rectangle chords of price $C\sqrt d$. Starting at the bottom, replace the child path by its direct path and sort the two consecutive coordinate runs into one coordinate-ordered path. At most three interchanges suffice at each level, each a rectangle of side at most that level. The prices sum geometrically. Unit quaternion multiplication preserves the norm, including on inversions.
* Consequently $|A_x-U(P_x^0)|$ has such a majorant of price $C\sqrt r$ with $P_x^0$ the direct path via $a$. For an interior edge $e=(x,y)$, cancel the common prefix of the routes down to the first common ancestor. At ancestor size $d$, compare both routes to direct ones as above and sort the final unit step. This costs $C\sqrt d$ or $C\sqrt r$ at the common top. The probability over offsets of being separated at side $d$ is at most $1/d$ for neighbors. The sum over dyadic levels of $C\sqrt{2d}/d$ is bounded. Therefore $|A_xU_e-A_y|$ has a majorant of **absolute constant price**. On a row where all $|A_x|\ge1/2$ it follows that $|V_e-1|$ has one also, since normalization is Lipschitz there.
* For $e=(x,y)$ from the interior to the boundary use the fixed product $U(P_y^\partial)$ of a boundary path from $o$ to $y$ with a bounded number of straight runs (go first to a corner and along the boundary to the target face). Comparing $P_x e$ to this path costs $C\sqrt r$ by the first argument and sorting finitely many additional runs. An interchange stays in the cube since the partial displacements in each axis retain their order. Thus $|V_e-U(P_y^\partial)|$ has a majorant of price $C\sqrt r$ on the same good rows. Invert for the other orientation. Both replicas have the same comparison value, determined by the wall.

These bounds are deterministic. In particular the choice of frame is independent of the display clocks.

## 3. The switch and its conditional law

Take two independent posterior completions given $(Z,W)$. In each, keep **raw** spatial links as variables. Conditional on them change each private temporal variable to $g_{t,x}U^0_{t,x}g_{t+1,x}^{-1}$, extending the gauges by identity outside the framed band. This is Haar preserving. In the central crossing one can leave the auxiliary Haar variables raw and use the inverse change there. In particular both the count factors and the entire no-mark exponential are local in the central block. Equivalently use a single independent starting Haar per vertex and recover the other crossing frame from the relative temporal transport. On the boundary no temporal coordinate changes. Gauge-invariance of each temporal plaquette allows its computation from transformed temporal variables and the two $V$ rows.

For each of the $2n$ candidate interfaces just before row $t$, retain the temporal links based at $t-1$ with the earlier block. Split the circle into blocks at those interfaces. Treat all exterior variables (including spatially exterior data during the interval) as a single outer block. The common wall is fixed, so no other factor joins different blocks. In particular a face with both spatial endpoints on the boundary and no private variable is immaterial. The products of the two likelihoods at the central crossing are unchanged by exchanging its entire central block. This remains so for rim displays since their nonprivate frame variables there are fixed in $W$. If desired put all central frame variables based outside the cube into the outer block. A display on a link entirely outside the interior then contains no private variable.

Conditional on the unordered pair of values in each block, give its two possible assignments a sign. Product Haar and the paired likelihood give exactly a zero-field Ising law on this cycle of blocks, with possibly signed couplings
$$
 K_t=\tfrac12\log(\text{product of the two aligned interface weights}/
                         \text{product of the two crossed interface weights}).
$$
Indeed the two equal-sign choices have equal mass and likewise the two unequal choices. One can equivalently average over all swaps against product reference measure before conditioning, handling ties by fair labels. Although the sign of $K_t$ depends on the reference ordering, its magnitude does not. Compute it in the actual orientation. If $d_{t,e}^{(l)}$ are the plaquette chords at this interface in the actual replicas $l=1,2$, the triangle inequality at the later spatial edge gives
$$
 |K_t|\le C\beta\sum_{e\text{ private}}\left[
       \sum_{l=1}^2(d_{t,e}^{(l)})^2+
                         |V_{t,e}^{(1)}-V_{t,e}^{(2)}|^2\right].       \tag{3}
$$
No temporal variable away from the interface occurs in this estimate.

Write $p_1,p_2$ for the signed products of $\tanh K_t$ along the two arcs between central and outer block. Expanding $e^{K\sigma\sigma'}=\cosh K(1+\sigma\sigma'\tanh K)$ and summing each sign gives conditional correlation $(p_1+p_2)/(1+p_1p_2)$, with magnitude at most $|p_1|+|p_2|$ even for opposite signs (in that case it is at most their maximum). This also holds for two parallel edges. In the two-replica formula for the covariance the product $(F_1-F_2)(H_1-H_2)$ changes by precisely the product of the two block signs. Hence the mean absolute conditional covariance costs at most $2E(|p_1|+|p_2|)$. For (1) take $H=E[F\mid Z,W,\mathcal O]$ and use the variance identity.

## 4. Pricing the switches on the original law

Averaged over $(Z,W)$ each replica has exactly the ordinary Wilson marginal. Only this marginal is used for [GT176i (1)](gauss176i.md). No conditional independence across times or replicas is used here.

On either arc color the $n$ times into $q\le C\sqrt r$ classes with cyclic spacing greater than $2\lceil\sqrt{r+1}\rceil+2$ (greedy coloring of the cyclic proximity graph). For any specified spatial rectangles in those rows or the respective preceding temporal plaquettes, **one per time**, their thickened boxes within one color are vertex-disjoint with the required period margins. Write $X_{t,R}=\beta D_R^2/b_R$. The joint exponential moment of the sum within a color at a small absolute $c$ is at most $C$ to the number of terms. This still holds for any convex average of such choices at each slot by Jensen, or for choices among both replicas by Cauchy with a reduced $c$.

For a nonzero chord majorant with price $P$, Cauchy gives
$$
 \beta(\sum_R c_R D_R)^2\le P^2\sum_R(c_R\sqrt{b_R}/P) X_{t,R}.
$$
On a row good in both replicas, (3) is therefore bounded by $Cr^3$ times such a convex average. There are $O(r^3)$ interior edges of squared price $O(1)$ and $O(r^2)$ final edges of squared price $O(r)$. Extend this positive majorant to all rows, charging $|K_t|$ only on good ones. Hölder over the colors gives a moment at $c/q$ bounded by $C^{n/q}$ for the sum of the normalized majorants. Except with probability $e^{-cn/q}$ their sum is at most $C'n$.

For a specified bad vertex in one replica the first path comparison has chord majorant at least $1/2$. Thus in a single color the probability of any $k$ specified bad row witnesses, with vertices and replicas nominated, is at most $C^k e^{-c k\beta/r}$ by the same moment estimate. Use the union over $2r^3$ witnesses per row *within a color*. For the bad-row count $M_l$ in a color of size $n_l$, expanding the product of $1+(e-1)1_{\mathrm{bad}}$ gives
$$
 E e^{M_l}\le (1+C r^3 e^{-c\beta/r})^{n_l}\le e^{n_l/16}.
$$
The last bound uses the lower bound on $\beta$. Hölder over colors and Markov therefore give probability at most $e^{-c n/q}$ for $n/4$ or more bad rows.

Off the two exceptional events at least $n/2$ interfaces have $|K_t|\le C''r^3$. Since $1-|\tanh x|\ge e^{-2|x|}$, their product costs at most $\exp[-c n e^{-C r^3}]$. Both exceptional probabilities fit this same bound. Apply to both arcs to prove (1).

## 5. Application and controls

For $J_4$ center the cube at the first link, with $n$ a fixed small fraction of $B$ in the two buffers and the other observed crossing outside. Condition on the central wall and its auxiliary frame values as above. Because $(1+\operatorname{dist}_\infty)^{-4}$ is summable in three dimensions, the integral of the squared first term of (2), with the same weights, activity, $\beta^2/N$ and clocks as SC207, is at most
$$
                 C\beta^2\exp[-c B e^{-C r^3}].                  \tag{4}
$$
The variables $D_i,D'_j$ have magnitude at most $9/4$ and the clock lengths are at most two. This holds also for deterministic times before the integrations. It immediately bounds the error in the square root of the weighted test by the square root of (4), by the triangle inequality in that very measure.

For $\beta(m)\asymp\log m$, choose $r=\lfloor(c_0\log m)^{1/3}\rfloor$ with $c_0$ small enough. Then (4) is at most $C\beta^2 e^{-c B/\sqrt m}$ for all sufficiently large $m$, uniformly as the spatial side grows first. In a comparison model a fair static sign copied onto both ends and the wall has zero first term and second term one for the corresponding sign readings. On the separate massless Wilson power diagonal of SC207 with fixed spread, (4) is negligible compared to the stated power lower under those same comparison inputs. Hence the second term there must retain at least that lower scale up to a constant. No physical bound on this second term, or on all normalized states after waits, follows. In particular (4) is an annealed estimate under the ordinary law, and should not be used after an arbitrary tilt without a moment estimate on its density.

## 6. Conditional maximal correlation at all amplitudes

Here is an extension that also accommodates other gauges. The only estimate on the switches now required is
$$
 E \exp\left({c\over Q_* r^3}\sum_{t\in\text{one arc}}|K_t|\right)
                 \le \exp(C n/Q_*),\qquad 1\le Q_*\le C r^{3/2}.   \tag{5}
$$
It holds for the shifted gauge above. Indeed on good rows use the established moment at $c/(q r^3)$ and Jensen with weight $1/r$. At arbitrary rows $|K_t|\le C\beta r^3$ by action range. Replacing $e$ in the bad-row generating function above by $\exp(c'\beta/r)$ with small $c'$ gives
$$
 E\exp(c'\beta M_l/r)
 \le (1+C r^3 e^{-c''\beta/r})^{n_l}\le\exp(Cn_l/r)
$$
since $\beta\ge C_0r\log(2r)$. Use Hölder between the colors, then Cauchy between good and bad charges, giving (5) with $Q_*=qr$. For another choice of gauges one may simply start at (5), with the same two sign arcs. A frame for one row may be chosen jointly and symmetrically from the unordered pair of its raw spatial rows, with a common value at every boundary vertex. Conditional on the two raw spatial configurations this still changes only private temporal Haar variables by translation. The transformed wall temporal variables are then common fixed functions of the unordered rows and the given wall, invariant under block exchanges. Keep the raw wall observable throughout. For fixed auxiliary seeds independent of the fields, the same proof works before averaging the bounded estimates and moments in those seeds.

Write $D=(Z,W)$ and $\rho(D)$ for the supremum over nonconstant conditionally square-integrable central and exterior functions of the absolute conditional correlation (zero if a side is trivial). This is measurable using rational simple functions on countable generating algebras, by density. Uniformly over such functions,
$$
                      E\rho(D)^2\le C e^{-cn e^{-Cr^3}}.             \tag{6}
$$
Here the supremum is **inside** expectation. It permits choosing functions by the observed records, with no bound on their amplitudes.

Indeed let $\theta=(p_1+p_2)/(1+p_1p_2)$ and let $\Delta F=F_1-F_2$, $\Delta H=H_1-H_2$. The squares of the differences are fixed given the unordered blocks. In the two possible relative assignments of the end pairs, the four ordered assignments have probabilities $(1\pm\theta)/4$. Hence
$$
 E[(1-|\theta|)(\Delta F\Delta H)^2\mid D]
       \le 16 E[F_1^2H_2^2\mid D]=16 E[F^2\mid D] E[H^2\mid D].
$$
To see the constant, $E[F_1^2H_2^2\mid D,\text{unordered}]$ dominates $(1-|\theta|)(F_1^2+F_2^2)(H_1^2+H_2^2)/4$. Center and normalize conditionally, use the covariance formula with its factor $1/2$, and apply Cauchy with the displayed weight. Thus $\rho(D)^2\le4 E[\theta^2/(1-|\theta|)\mid D]$.

For $S_l=\sum_{t\in\text{arc }l}|K_t|$, (5) gives
$\Pr(\max S_l>A n r^3)\le 2e^{-cn/Q_*}$ at fixed sufficiently large $A$. On its complement $|\theta|\le2e^{-cn e^{-Cr^3}}$, by the same product bound. Always
$$
 (1-|\theta|)^{-1}\le
 \exp(2\min_{t\in1}|K_t|+2\min_{t\in2}|K_t|)
 \le\exp(2(S_1+S_2)/n).
$$
Indeed $\operatorname{arctanh}|p_l|\le\min_{t\in l}|K_t|$ and the two signed hyperbolic angles add. If $n\ge C' Q_* r^3$, Jensen and (5) bound the second moment of this reciprocal by $e^{C''r^3}$, using Cauchy between arcs. On the exceptional event Cauchy now costs $C\exp(C''r^3-cn/Q_*)$, absorbed by increasing $C'$. On the complement the same moment can be avoided when $2e^{-cn e^{-Cr^3}}\le1/2$. In all shorter regimes (6) follows from $\rho\le1$ by enlarging its absolute prefactor and, if needed, the constant in $e^{-Cr^3}$. This proves (6).

## 7. A raw local unit and an arbitrary exterior unit

An averaged conditional coefficient does not directly bound a direction concentrated on rare wall records. There is a separate estimate for ordinary, globally normalized local inputs. Use $M$ spatial boxes with disjoint private variables, separated by shared wall planes so every face touches at most one private region. Include the walls and boundary starting frames for all these boxes in $W$. Require the same time buffers and crossings. One can use a sparse collection of disjoint closed cubes, or a tiling with common faces. With a tiling choose side $r+1$ dividing $s$. Cubes not under test can be assigned to the exterior. Assume each box obeys (5) for the two-replica law given the joint $D$. The above shifted-gauge proof does, since it uses only one-replica marginals.

Suppose $F$ uses $k$ specified raw link variables in the central blocks or their shared walls, none in rows of the candidate switches or the adjacent layers used to compute them. No display dependence is allowed for $F$ here. Take $H$ on $(D,\mathcal O)$ without any support restriction. Then
$$
 E|\operatorname{Cov}(F,H\mid D)|
 \le C\|F\|_2\|H\|_2\left(\sqrt M e^{-cn e^{-Cr^3}}
                +M^{1/4}\exp(C\beta k-cn/Q_*)\right).                \tag{7}
$$
The norms are ordinary unconditional second norms. For one box the proof only needs the sign calculation above. For several boxes, conditional on the unordered blocks the $M$ cycles share just the single exterior sign. Given that sign, the central signs are independent with respective means $\pm\theta_i$, by summing the other signs. Let $P_+,P_-$ be their two product laws, $P=(P_++P_-)/2$. The conditional prediction $h=(P_+-P_-)/(P_++P_-)$ of the exterior sign satisfies
$$
 E_P h^2\le\sum(\sqrt{P_+}-\sqrt{P_-})^2
  =2(1-\prod_i\sqrt{1-\theta_i^2})\le 2\sum_i\theta_i^2.
$$
Here $\Delta F$ is a function of the central signs and $\Delta H$ is a fixed magnitude times the exterior sign, possibly with an overall minus. Use Cauchy in these signs and then in the remaining law. Off the union $A$ of the arc exceptions from (6), the first term of (7) follows since $E(\Delta F)^2\le4\|F\|_2^2$ and similarly for $H$. The event $A$ is invariant under all block exchanges.

To price $A$ for an unbounded $F$, write the density of the paired completions in raw coordinates as
$$
 {p(w,x,z)p(w,x',z)\over\int p(w,y,z)\,dy}
$$
against the indicated raw product Haar and common display reference. Here $p$ is the single augmented density, $w$ the shared wall with any shared frame variables and $x,x'$ all remaining raw and auxiliary variables. The denominator uses the same fixed $w,z$. Change the $k$ chosen raw coordinates of the first replica, including any among the shared $w$. With all remaining coordinates fixed the density ratio is bounded by $e^{C\beta k}9^{C K}$, where $K$ counts observed marks on the $O(k)$ types touching these coordinates. Indeed each affected face has bounded oscillation, each retained bounded factor costs at most nine and its survival exponential costs $e^{C\beta}$ per type. For the denominator the same pointwise comparison survives integration. The ordinary single-replica marginal on these $k$ coordinates dominates $e^{-C\beta k}$ times Haar by the unobserved action alone. Thus conditional integration over the chosen coordinates, which do not enter $A$, gives
$$
 E[1_A F_1^2]\le e^{C\beta k}\|F\|_2^2 E[1_A 9^{C K}]
     \le e^{C'\beta k}\|F\|_2^2 \Pr(A)^{1/2}.
$$
The last inequality uses the ordinary marginal of the clocks, dominated conditionally by Poisson counts of total mean $C\beta k$. Apply also to the other replica. Cauchy with $\Delta H$ and the union bound $\Pr(A)\le 2M e^{-cn/Q_*}$ proves (7), first for bounded truncations and then in second norm.

In (7) one can choose $H=E[F\mid D,\mathcal O]-E[F\mid D]$. This bounds its second norm by the right side divided by $\|H\|_2$, with the zero case immediate. At a fixed cutoff, $k$ and the central time band can cover an arbitrarily large fixed local preparation, followed by any fixed finite waiting interval before growing $B$. With $r^3\le c_0\log m$ and the logarithmic periods of SC207, $M\le s^3$ is harmless in the first term for sufficiently large $m$, and also in the second for fixed $k$ at that cutoff. This is a local raw-norm estimate. Normalizing after a wait by a reflected norm arbitrarily smaller than the raw norm, or allowing $k$ to grow without the displayed budget, does not follow from (7). Nor does any of this control the covariance of the wall forecasts in (2).

## 8. The entire conditional law of the central row

The joint square-density error admits a bound without a support or amplitude cutoff. Keep the array of §7, using a grid of mesh $r+1$ dividing $s$, with $s>4(r+2)$. Use any $M$ of those cubes, including all $M=(s/(r+1))^3$ if desired. Keep the central and outer raw records at least one layer from the nearest switch so their raw temporal links involve coordinate changes within their own blocks only. Denote by $X$ all central private data in the selected cubes in this band, by $Y$ all exterior data as in §1. Include all wall links and boundary frames as above in $D$. For the full grid this covers a complete central row since its remaining coordinates are given in $D$. Use
$$
 \mathcal X_D=\chi^2(P_{XY\mid D}\Vert P_{X\mid D}P_{Y\mid D}),
 \qquad \chi^2(P\Vert Q)=\int(dP/dQ-1)^2\,dQ.
$$
For absolute constants and $n\ge C_1\exp(C_1 r^3)$,
$$
 \boxed{\quad E\mathcal X_D\le
        \exp\{C M\exp[-cn\exp(-Cr^3)]\}-1.\quad}                    \tag{8}
$$
In particular this controls the averaged conditional mutual information (use $\log u\le u-1$), and the average squared conditional maximal correlation for the **whole** central row. The latter follows by testing the density difference against a product of two centered unit functions and applying Cauchy under the conditional product. These directions may be chosen separately for each record, with normalized conditional second norms. An unrestricted normalization outside the conditional expectation is a different assertion, see (7).

**Joint switch estimate.** For this step we need the joint version of (5). For any subset $I$ of boxes and $S_i$ the sum of $|K_t|$ on both arcs of box $i$, it is
$$
 E\exp\left({c\over Q_*r^3}\sum_{i\in I}S_i\right)
                   \le\exp(Cn|I|/Q_*).                            \tag{9}
$$
Here is a verification for the shifted gauge, with the same $Q_*=qr$ up to absolute factors. In addition to the time colors of §4, color the spatial grid periodically so no pair in the same color has indices at cyclic sup distance at most two. Greedy coloring costs at most $5^3$ colors even on an odd quotient. Distinct boxes in one color have a coordinate separation at least $2(r+1)$ in lattice steps before thickening. Every box enlarged by the thickening of PR176i remains disjoint from the others of its color. Its spatial diameter along an axis is at most $r+1+\sqrt{r+1}$, below the half-period bound. Thus [GT176i (1)](gauss176i.md) applies simultaneously to one chosen rectangle per slot $(i,t)$ inside any joint color. Jensen over the deterministic chord prices and Cauchy between replicas work unchanged for the whole list. So does the sum over $2r^3$ witnesses per bad slot, followed by the product expansion in §6. Apply Hölder over the joint colors and over arcs to get (9). The two-replica measure need not factor over the slots. More generally (8) uses (9) and the sign representation, so any other gauge construction must justify the **joint** estimate as well.

**Orientation comparison.** Conditional on $D$ and all unordered block pairs, let $\tau$ denote the outer sign and $\sigma_i$ the central signs. The two conditional laws of $\sigma$ given $\tau=\pm1$ are the product laws $P_\pm$ of §7. The actual central and outer records in replica one are functions of $(\sigma,\tau)$ and the unordered data. Their conditional product given $D$ is realized by taking the same central data and the exterior of **replica two**. This corresponds to $(\sigma,-\tau)$ with unchanged unordered data. The mapping back to raw links is common to both comparisons. Thus the divergence does not increase upon forgetting unordered data and the signs, by conditional Jensen applied to the likelihood ratio. Since $\tau$ is fair, the two directions of the product comparison give the same answer,
$$
 \mathcal X_D\le E\left[\prod_{i=1}^M(1+V_i)-1\mid D\right],
               \qquad V_i={4\theta_i^2\over 1-\theta_i^2}.          \tag{10}
$$
Indeed a two-point law of mean $\theta$ against one of mean $-\theta$ has squared likelihood integral $1+4\theta^2/(1-\theta^2)$. For finite parameters the strictly positive interface weights ensure $|\theta_i|<1$. The simple comparison above uses only the product of the **conditional sign laws**. The actual endpoint measures and the unordered data have no assumed product structure across boxes.

**The products of exceptional prices.** Call box $i$ bad when $S_i>A n r^3$. By (9) the probability that all boxes in a specified $I$ are bad is at most $\exp(-c n|I|/Q_*)$ for sufficiently large $A$. On a good box $|\theta_i|\le2\exp(-cn e^{-Cr^3})\le1/2$ for the stated lower bound on $n$, so $V_i\le C\exp(-cn e^{-Cr^3})$. Always $V_i\le4\exp(2 S_i/n)$ by the reciprocal estimate in §6. Consequently Cauchy, (9) and Jensen with power $4Q_* r^3/(cn)\le1$ give
$$
 E\prod_{i\in I} V_i 1_{\{i\text{ bad}\}}
 \le 4^{|I|}\exp(Cr^3 |I|-cn|I|/Q_*)\le\exp(-c' n |I|/Q_*).
$$
Here and in this display the indicator is inside the product. Expanding according to the bad subset in a specified product of $V_i$ gives
$E\prod_{i\in I}V_i\le(C\exp(-cn e^{-Cr^3}))^{|I|}$, adjusting constants. Expand (10) over subsets once more to obtain (8).

For the dyadic sides $s=mL$ of SC207 choose $r+1$ the largest power of two at most $(c_0\log m)^{1/3}$, with $c_0$ sufficiently small. At $\beta(m)\asymp\log m$ the shifted-gauge requirement holds eventually. For $n\ge c B$, $B\sim C_*m\log L$ at fixed sufficiently large $m$, one has $n\ge C_1\exp(C_1r^3)$ eventually and $CM e^{-cn e^{-Cr^3}}\le C s^3 e^{-c' B/\sqrt m}$. Since $\log s/(B/\sqrt m)\to1/(C_*\sqrt m)$, (8) is at most $C e^{-c''B/\sqrt m}$ after increasing the lower threshold for $m$. It is crucial that the exterior forecast term in (2) survives this estimate. The wall throughout the buffers can contain more data than the whole central row.

The exact [finite tests](tube208b.py) sum signed cycles including a two-edge circle, compare the product of likelihood integrals with an erroneous sum, check the paired orientation comparison after mixing and exhibit a normalized rare-wall obstruction. They do not verify the rectangle input or the physical estimate for the wall forecasts.

## 9. Removing the coupling restriction on dyadic cubes

Write $R=r+1$ and take $R$ dyadic. All the estimates in §§5–8 hold at every $\beta>0$ with $Q_*\le C R^{3/2}$, on [AG208b (1)–(6)](gauge208b.md). Here and in §1 put a spare layer at the inner ends too, so the central raw observables have both rows of any inverse temporal change in the central block. The proof uses the same sign calculation with the following gauges.

For each pair of spatial rows in a given box use $g=q^{-1}$ from AG208b §2. Choose a common seed whose paired cost is at most twice the sum of the two integrated costs $H$. One measurable symmetric choice takes the first successful candidate in a fresh independent sequence of Gaussian seeds, leaving the sequence fixed under all swaps. Success probability is at least one half by Markov, including the case of zero integrated cost by direct inspection. Almost sure existence suffices since there are finitely many swaps at fixed size. No acceptance probability is inserted into a path weight. This is a coordinate choice on the two temporal copies given the two raw spatial rows, not a change of the posterior.

The common value at a boundary vertex may differ between boxes. Evaluate each private face of one box in its own gauge, calculating the transformed wall time links from the **fixed raw** wall variables. Faces wholly on a wall are evaluated in raw coordinates. The transformed boundary values in a box are invariant under every row swap because both selection and boundary data are symmetric. Thus all interface couplings still have the form of (3). In the middle of a block the coordinate change commutes with exchanging that whole block. This retains the same endpoint maps needed in (10). The selection uses the unordered pair at the single row only, so the exceptional events for (7) still avoid the indicated central links.

In (3) bound the squared difference at each later edge by twice the sum of its squared distances to one. Thus the row costs are bounded by $C(H(x)+H(x'))$ plus the actual time-face costs. Apply AG208b §4 at each fixed relative link position over the colored space-time slots of §8, with spacing $C\sqrt D$ in time for $D$ of AG208b, and the same bounded spatial coloring. Formula (6) there is valid for a subset of any one color of slots by the same thickened-box condition. Its bad-vertex generating function and Hölder then prove (9) with $Q_*\le C D^{3/2}$, using Cauchy between the two replicas. For $\beta<4$ the actions are bounded by a constant per link directly. This proves the extension. It does not turn a statement averaged over the common records into a statement at each record.

## Sources and scope

[WS124 §§1–3](walls124.md) exchanges paired segments using common mass and convex-window estimates. Here the signs of all switches are retained, and disagreement costs use a normalized average of short dyadic routes. Michael Aizenman, Matan Harel and Ron Peled, [Proposition 3.2, pp. 7–8](https://arxiv.org/pdf/1907.06459#page=7), prove invariance by exchanging paired configurations on an isolated component. Their agreement boundary is replaced here by the exact two-by-two conditional sign law, proved above. [SC207](offset207.md) supplies the summable test. No positivity of an arbitrary posterior transfer is assumed. The conditional projection at a wall is a new conditioning, so even an exact proof of (4) alone would not give that whole test.
