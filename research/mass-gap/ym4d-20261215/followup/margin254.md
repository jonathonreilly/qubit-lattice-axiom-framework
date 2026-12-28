# DM254. A positive distance between slow Wilson signs after spatial erasures

28 December 2026 UTC. Working estimate on [ST227 (2)](tilt227.md), the deterministic [CF155i (1)](fold155i.md) with its cubical input, and [GH250 (3)](gauge250.md) with its posterior. We use different mechanisms for large changes on a small region and small changes over a whole spatial torus. The result applies to the actual slow nodal tilts of [LC253 §5](cylinder253.md). Neither a lower bound on the probability of a sign nor a heat upper of the physical size is assumed.

## 1. What can be removed or changed

Use isotropic pure SU(2), probability Haar, $H_p=\beta |1-U_p|^2/2$ per elementary face, $8\mid s$ for the spatial side, $N=3s^3$. Take stationary time first, with both spatial half weights, the true Perron normalization and the unprojected temporal-gauge Markov transition $P$. Let $\pi$ be its row law, $m\to\infty$, $\beta\asymp\log m$, $s/m\to\infty$, $s\le m^{b_0}$ for fixed $b_0$. Suppose a real centered invariant eigenfunction has eigenvalue $q\ge e^{-a/m}$ for fixed $a$. Normalize its positive and negative parts **separately** to units $u_\pm$. Positivity gives $P^j u_\pm\ge q^j u_\pm$ at every nonnegative integer $j$. The sign measures are the stationary experiment weighted by $u_\pm(X_0)^2$.

A mask $H$ removes every spatial link contained in each of finitely many closed spatial cubes of integer radii $h_i\ge1$ about specified sites. Require only that the concentric cubes of radii $4h_i$ be embedded and vertex-disjoint. Let $J_H$ be the retained links. Use a finite collection $\mathcal F$ of masks, including the empty one, with
$$
           \max_{H\in\mathcal F}\sum_{i\in H} h_i^4\le c_0\beta,
             \qquad \log|\mathcal F|\le c_0\beta .                  \tag{1}
$$
Here $i\in H$ indexes the cubes. Distinct masks may overlap arbitrarily. There is no observation gap between the deleted and retained links. The enlargement limits simultaneous placements only.

On $[-R,R]$ attach the directions $U=(U_{ti})$ by the normalized GH250 posterior given the true rows, independently over rows. On one row the conditional measure is the mixture integrand in GH250 (3) divided by its middle density $\rho(x)$ against Haar. Use $K$ fixed large so $\theta=6/(K-2)<1$, $\varepsilon=C N e^{-c\beta K^{4/3}}=o(1/m)$. Require $R=O(\log m)$ and $N\theta^{2R}=o(1)$ here. For any $J$ of spatial links set
$$
 d_J(U,V)^2=\sum_{i\in J}
       \left(\sum_{t=-R}^R\theta^{|t|}|U_{ti}-V_{ti}|\right)^2 .       \tag{2}
$$
Use ordinary quaternion chord. Let $\mathcal G$ act by a time-constant spatial vertex gauge, and allow also reversal of the whole time interval.

For sufficiently small fixed $c_0>0$ there are compact direction sets $B_+,B_-$, invariant under these operations, with constants $c,\delta>0$ independent of volume, cutoff, sign norms and choice of eigenfunction, such that
$$
 \boxed{\quad
 E[u_\pm(X_0)^2\,1_{\{U\notin B_\pm\}}]\le e^{-c\beta},\qquad
 \min_{H\in\mathcal F}\ \min_{U\in B_+,V\in B_-}
                             d_{J_H}(U,V)\ge\delta .\quad}           \tag{3}
$$
All costs use sums rather than averages over sites. The constants can depend on running bounds, $K,b_0,a$. In particular a single slow state, however rare, would force two sets separated also **after** neglecting any mask in (1). Section 5 puts this into both restricted cycles with their original divisors.

## 2. Large changes. Compare two completions at the same row exterior

First remove the entire mask on row zero. For a single nonempty $H$ let $A=\sum h_i^4$, $D=4\max h_i+1$. Restore the temporal links of the stationary segment $[-D,D]$ starting from row zero, leaving $X_0=x$ unchanged. Write $\mathbb P_x$ for this conditional path. The density before division by $\pi(x)$ is the ordinary product of Wilson weights with the spatial half weights at the two ends, the two true Haar Perron functions and the divisor $\lambda^{2D}$. This follows by successive vertex gauge changes on the open arms. Endpoint sign events are unchanged. In particular its normalizer at fixed $x$ is exactly the stationary density at $x$. All conditional integrals below use the same coordinates for the common variables.

Call $G$ the event that the sum of $H_p$ over the full four-cubes of radii $4h_i$ centered at time zero is at most $z$, for $z\ge C_1 A$. For each sign
$$
          \int \mathbb P_x(G^c) u_\pm(x)^2\,d\pi(x)
                    \le e^{C A-c_1 z}+C\sqrt{D(1-q)} .            \tag{4}
$$
To verify the first term shift to the positive product of $u_\pm$ on the two endpoints. The change costs at most $2\sqrt{2D(1-q)}$ by Cauchy and the eigenfunction inequality. Mark the listed faces at a fixed fraction, say $1/4$. For the norm of the marked segment, multiply it by its adjoint and take trace powers with period divisible by eight. In these ordinary traces the faces are strictly between the joins and occur once per copy. By ST227 (2) the log ratio to the ordinary trace is at most $C A$ per copy. Take roots at fixed cutoff, so the normalized unmarked root tends to one. This proves the needed exponential moment between endpoint units and then (4). No translation average or prescription of the second completion under the first endpoint tilt is involved.

**A comparison of future sign probabilities.** Suppose $x,x'$ agree on $J_H$, $\mathbb P_x(G),\mathbb P_{x'}(G)\ge1/2$ and $\pi(x)\ge\pi(x')$ in Haar densities. For any measurable endpoint event $E$ on row $D$ in the restored coordinates,
$$
                \mathbb P_{x'}(E)\ge
                    e^{-C_2(z+A)}\,\mathbb P_x(E\cap G).           \tag{5}
$$
We prove this using the entire fixed row in each comparison. The orientation in (5) matters.

Fix one path $B$ from $x'$ in $G$. For every path $F$ from $x$ in $G$ choose integers $2h_i<l_i\le4h_i$ so that, writing $Y_l$ for the **scaled** action on the tangential faces of the four-cube surface,
$$
               \sum_i l_i [Y_{l_i}(F)+Y_{l_i}(B)]\le C z .
$$
Indeed average at each center over disjoint surfaces. The bound includes faces at the equator. The two central disks agree on each rim. CF155i (1) supplies fillings at these radii with **all** of the central disk of $B$ and the surface of $F$, at total scaled cost $\le C z$. In that input one reflects the upper hemisphere of the disk witness onto the lower hemisphere of an auxiliary cube, fills against the given upper surface at surface cost times radius, then folds together with the original upper half. It is important that only a feasible field is produced. No Jacobian for the folding map is used.

Fix the vector of radii first and integrate just the interiors off the disk. The remaining exterior variables and all unaffected weights are identical for the two starting rows. Use all faces of each closed four-cube in its integral, including fixed faces. Given the disk and boundary, gauge the strictly interior vertices off the disk to the disk along their time columns. The forest disappears at unit Haar cost. If $k$ free links remain in total, the integral for $x$ is at most $(C\beta^{-3/2})^k$ by the triangular argument of [RC155i §2](replica155i.md). Specifically in each half take for each free spatial link the temporal square immediately toward zero. Process these outward from zero. For the last temporal links take the temporal square toward the preceding spatial neighbor in direction one, in increasing first coordinate. Each square introduces one fresh Haar variable and costs at most $C\beta^{-3/2}$ by radial integration. Drop other weights for this upper.

Whenever the surface comparison applies, the integral for $x'$ is at least
$$
                 (c\beta^{-3/2})^k\exp[-C(z+A)] .
$$
Use the same forest and radius $\beta^{-1/2}$ chord caps about the trial off-disk coordinates. Bounded face length and the squared triangle inequality at most double the trial cost plus $C$ per face. Here $k\le C A$. There is **no integration over the disk in either integral**, so the ratio incurs no term of order $\sum h_i^3\log\beta$. For fixed radii restrict the exterior of the first integral by the displayed surface test, measurable on it with $B$ fixed. Bound by the second integral, retaining $E$ but dropping that surface restriction. Sum over at most $\prod_i (2h_i)$ choices whose log count is $O(A)$. This proves the unnormalized comparison, and division in the indicated order gives (5).

Let $E_+$ be the positive sign of the eigenfunction at $D$, $E_-$ its complement. Define compact sets of rows by
$$
 \mathbb P_x(G)\ge1/2,\qquad
 \mathbb P_x(E_\pm^c)\le \tfrac18 e^{-C_2(z+A)} .
$$
Indeed the first probability is upper semicontinuous by the compact integral of a closed-event indicator with continuous density. The second is continuous by domination with a fixed endpoint event. The sets are gauge invariant. Their projections $S_{\pm,H}$ on $J_H$ are disjoint by (5), taking the more probable starting row first and using its correct event. Under $u_\pm^2\pi$ the excluded mass is at most
$$
 C e^{C A-c_1 z}+C\sqrt{D(1-q)}
                      + C e^{C_2(z+A)}D(1-q).                     \tag{6}
$$
For the last term integrate $\mathbb P_x(E_\pm^c)$ against the squared tilt. Since the corresponding unit vanishes on the wrong event, the integral is at most $2D(1-q)$ by spectral displacement. For the empty mask take the corresponding two exact signs on row zero, or compact invariant subsets of each losing at most $m^{-1}$ by continuity of the eigenfunction and vanishing of its parts at zero.

Take $z=\zeta\beta$ with $\zeta>0$ small relative to $\liminf(\log m)/\beta$ and $C_2$, then take $c_0$ sufficiently small. We get an excluded mass $\le e^{-c_3\beta}$ per mask, with $c_3>0$ still uniform on decreasing $c_0$. We can therefore impose all row tests at once with exponentially small loss.

This is a two-sign estimate. [SD157i (1)–(2)](solid157i.md) predicts arbitrary slow units on its widely separated or grid placements with a cost using $p<4$. The above argument reaches a fourth-power sum for the sign test with variable radii and only local separation. It gives no second-moment prediction of every unit from this exterior. For fixed holes on a grid [HX156i (2)](halves156i.md) allows a larger count with a different error.

## 3. Small changes. A quadratic bound on the actual conditional link chain

Fix all directions and the two rows at $\pm(R+1)$. Replace the internal spatial weights by $\rho$. The capped conditional of row zero is now a product over links of the central laws of open chains with fields $K\beta U_{ti}$, successive coupling $\beta x_t\cdot x_{t+1}$ and the two fixed end neighbors. Write $\Gamma_J(U,y)$ for its marginal on $J$, with $y$ denoting the two fixed rows. No change of the direction prior is made in this conditional. For arbitrary $U,V,y,y'$ we claim
$$
 D(\Gamma_J(U,y)\Vert\Gamma_J(V,y'))+
 D(\Gamma_J(V,y')\Vert\Gamma_J(U,y))
         \le C_K\beta\{d_J(U,V)^2+|J|\theta^{2R}\}.                 \tag{7}
$$

Here is the proof on one link, suppressing $i$. Let $p,p'$ be the two central densities, $\Delta_t=|U_t-V_t|$ and $b=\sum_t\theta^{|t|}\Delta_t+\theta^R$. We will use both
$$
 \sup_{\operatorname{Lip} f\le1}|E_p f-E_{p'} f|\le C_K b,\qquad
                  \operatorname{Lip}\log(p/p')\le C_K\beta b .    \tag{8}
$$
The Lipschitz seminorm uses chord. In a single-site update the effect of changing one neighbor is at most $3/(K-2)$ times its chord, in expectation against such a test. As in GH250 §3, at field length $L$ every directional derivative of the expectation costs at most $1-|EX|^2\le 3/L$ by independent duplication and covariance Cauchy. The last inequality follows by weighting the gamma law of shape $3/2$, rate $L$ for the deficit along the field by the decreasing factor $\sqrt{(2-y)_+}$. Changing the direction at a site costs $C_K\Delta_t$. If $\Delta_t\le1$, interpolate linearly with field length at least $(K/2-2)\beta$. Otherwise use the oscillation bound two. All neighbor statements also allow end values in the closed unit ball.

For clarity, take the matrix $C_*$ with the above neighbor coefficient, zero otherwise. If the one-site discrepancies at unchanged neighbors are $v_t$, the difference of a test of site $j$ is bounded by $[(I-C_*)^{-1}v]_j$. Update a uniformly chosen site in both systems. The vector of site Lipschitz bounds after averaging the update applied to a function with vector $w$ is bounded by $[(1-1/l)I+C_*/l]w$, where $l$ is the interval size. The one-update change of kernels on that function costs at most $v\cdot w/l$. Telescope using stationarity of each system, summing the geometric series since the oscillation tends to zero. The resolvent entry is at most $\theta^{|i-j|}/(1-\theta)$ by the path length and row sum. Use $v_t\le C_K\Delta_t$ plus bounded discrepancies at the two ends to obtain the first bound of (8).

Extend the log density as a function of the central value $x$ to the whole unit ball by keeping the same linear field and integrating out the two sides. Its gradient is
$$
                    K\beta U_0+\beta(E_x X_{-1}+E_x X_1)
$$
with each expectation in the appropriate half chain ending at the same $x$. Subtract the two gradients there. On either half the resolvent estimate at the nearest site gives a change at most
$C_K(\sum_{t\ne0}\theta^{|t|-1}\Delta_t+\theta^{R-1})$.
This is at most $C'_K b$. Integrate the gradient along the chord, giving the second bound of (8). The sum of the two entropies on a link equals exactly
$(E_p-E_{p'})\log(p/p')$.
Apply **both** bounds of (8) and sum by the conditional product law. This proves (7). A supremum bound on the log ratio alone would cost a first power of every small change.

## 4. Transport the actual signs to the directions

At fixed $U,y$ the posterior attached to the **true** Wilson process has row law differing from this capped conditional by a factor between $e^{-T\varepsilon}$ and $e^{T\varepsilon}$, $T=2R+1$. Indeed before normalization the ratio inside the interval is $\prod_{t=-R}^R e^{-W(X_t)}/\rho(X_t)$ by GH250 (3), where $W$ is the spatial action. The exterior and Perron factors cancel in this conditioning. The same comparison holds on marginalizing to $J$. This does not assert a comparison of stationary Perron eigenfunctions.

For each sign shift its squared tilt to the earlier exterior row at $-(R+1)$. The shift costs at most $2\sqrt{2(R+1)(1-q)}$ in first norm. Under the shifted tilt the conditional just described is unchanged. Hence, with $(U,y)$ distributed by this shifted experiment, the expected sum of the failures
$$
             \sum_{H\in\mathcal F}
                    \Gamma_{J_H}(U,y)(S_{\pm,H}^c)
$$
is bounded by $e^{T\varepsilon}$ times $e^{-c_3\beta}|\mathcal F|$ plus the corresponding displacement cost times $e^{T\varepsilon}|\mathcal F|$. Decrease $c_0$ again if necessary so this is at most $e^{-2c_4\beta}$ with $c_4>0$. Let $B_\pm$ be the set of directions admitting **some one pair** of exterior rows for which this sum is at most $e^{-c_4\beta}$. These are compact since the kernels depend continuously in variation on directions and ends at fixed cutoff. The product laws transform by the corresponding vertex isometries, and reverse on exchanging the ends. The row sets are invariant, so $B_\pm$ have the asserted symmetries irrespective of any choice of a version of the posterior. Markov's inequality and a shift back prove the mass statement in (3).

For $U\in B_+$ and $V\in B_-$ choose the two witness pairs of ends. For each $H$ the first product assigns at least $1-e^{-c_4\beta}$ to $S_{+,H}$, the second at most $e^{-c_4\beta}$ by disjointness. The binary entropy lower is at least $(1-e^{-c_4\beta})c_4\beta-\log2$. Compare with (7) and use $N\theta^{2R}=o(1)$. This proves the positive lower distance in (3). In particular the estimate controls comparisons even when the two exterior rows paired with the observations are unrelated.

## 5. The restricted cycle test on a coarser grid

Use the polynomial sides, $K$, even $b\sim m$, interaction range $R_*$ and even $k$ of [CW251 §5](crit251.md) with $k/s^3\to\infty$, $b\varepsilon+\eta=o(1)$, $\eta=C bN\beta\theta^{R_*}$. In (3) we can read a shorter interval $R\le R_*$, for example
$$
 R=\left\lceil\frac{\log N+2\log\log N}{2\log(1/\theta)}\right\rceil .
$$
Keep the full $R_*$ in the integrand of **both** cycles. Only the tested observations change.

Fix any mask from (1). For each $t$ partition the sphere into Borel cells on the retained coordinates of diameter at most
$$
            h_t=\min\{2,\ c_5 N^{-1/2}\theta^{-|t|}/(1+|t|)^2\}.
$$
Use the same partition at opposite times, with at most $C h_t^{-3}$ cells per coordinate by a separated net. Use one cell when $h_t=2$. The $d_{J_H}$ diameter of a product cell is at most $c_5\sum_{t\in\mathbb Z}(1+|t|)^{-2}<\delta/8$ for small fixed $c_5$. Test whether the cell is within distance $\delta/4$ of the retained projection of $B_+$, using the infimum distance. The test is reversal invariant. Every point within $\delta/8$ of the corresponding sign set gives the correct result for either sign. Equivalently a real score given by distance to the positive set clipped at $\delta$ is 1-Lipschitz in (2), is gauge and reversal invariant, and has values zero and $\delta$ on the respective sets. Binning need not preserve the continuous gauge symmetry.

There is also a version for concealed changes. Choose an allowed list of corruption masks such that **every pairwise union** is covered by a member of $\mathcal F$. Include the empty corruption. Form the two sets of full records obtained by changing arbitrary entries on one such mask throughout the time window in $B_+$ or $B_-$. The sets are compact, reversal invariant and remain at distance at least $\delta$ in the full metric. Indeed compare on the complement of the covering mask. Apply the same cell test on all coordinates with these sets. It works also with an additional distance $\delta/8$ error. For example, take $J$ possible disjoint enlarged boxes of the same radius parameter $h$ for the holes, with up to $l$ corruptions. For $1\le 2l\le J$, it suffices that $2l h^4\le c_0\beta$ and $2l\log(eJ/(2l))\le c_0\beta$ by the binomial sum through $2l$. The mask may be chosen after seeing the data. The projection claim does not allow a free union over all locations in arbitrary growing volumes.

For either uncorrupted probability calculation take the maximum $H'_k$ of the smaller restricted root over the corresponding coarse reversal-invariant tests. In the concealed case one may even require existence of two reversal-invariant compact sets on whose entire indicated neighborhoods the test gives opposite answers, as above, allowing empty sets. Then
$$
                    q_2^b-o(1)\le H'_k\le (1+q_2^b)/2+o(1),          \tag{9}
$$
where $q_2$ is the second true invariant level. These are the same roots as in CW251 with the modified class of tests. The upper uses CW251 §§3–5 directly, since a test is a reversal-invariant event of the larger continuous block. The proof there uses no grid size for this direction.

Here are the normalization details for the lower. Work first where $q=q_2\ge e^{-1/m}$. In the true stationary chain mark the test and its complement separately on $[-R,R]$ between endpoints $-b/2,b/2$. Let $A_\pm$ denote the correct event for the sign. By positivity on the outside legs and the squared triangle inequality for displacement to either end of the observed block,
$$
 E[1_{A_\pm}u_\pm(X_{-b/2})u_\pm(X_{b/2})]
       \ge q^{b-2R}\left[q^{2R}-C(e^{-c\beta}+R(1-q))\right].
$$
Indeed the unrestricted middle product is at least $q^{2R}$, and the discarded product is bounded by half the discarded squares. Use (3) at the middle. In Haar coordinates the true unit on each end is the product of its $u_\pm$ with the true Haar Perron unit. The capped open kernel with the **same normalized direction posterior** dominates $e^{-b\varepsilon}$ times the true one on nonnegative inputs in these coordinates, by the two endpoint half weights and the $b-1$ full weights. Its Perron divisor only decreases. Both capped marked norms are therefore at least $q^b-o(1)$ with no identification of Perron vectors. CW251 §4 raises each to the even power, uses the true capped closed normalizer with log charge at most $B$ and then changes to the range-$R_*$ direction integral at cost $\eta$ after roots. Here $B/k=o(1)$ by CW251 §5. This gives the lower on the stated range.

For a formulation of (9) on **all** sequences use (3) with the weaker threshold $1-q\le m^{-1/2}$ instead. In (4), (6) and §4 the only change is to replace the available exponential rate $\liminf(\log m)/\beta$ by half of it. The constants, including the grid and mask constants, can be chosen once for that threshold. In the complementary range $q_2^b=o(1)$, so no lower test is needed. This proves (9). No upper bounded away from one has been inferred from the coarsening itself.

## 6. A common obstruction to the three estimates

It is insufficient to iterate the single test by first replacing all masked entries, then moving to a neighboring mask using the new test. The positive separation is guaranteed for the listed masks on the original sets. Two successive unknown changes require control after deleting their **union**. A telescoping use of (6) on conditional predictors would require them to be slow enough at each new step and would multiply the factor $e^{C_2(z+A)}$.

Here is a comparison where even the direction of the entropy bound, the exceptional exterior and the distance conclusion can all be checked. Use a binary row of $2n$ entries in pairs, $n$ odd and of order $m^3$. The two members of each pair may be spatially far apart. Let $F$ be the sign of the sum of the $n$ pair products, no ties. To refresh a row at sign $s=\pm1$, first use independent pairs with fair first bit, product of mean $s\alpha$, $\alpha=\beta^{-1/4}$, independent of that bit. Condition the whole draw on $F=s$. Take stationary masses $1/2,1/2$, move the sign by the symmetric binary transition of second eigenvalue $r=e^{-1/m^2}$ and refresh independently at that sign. The transition uses the **observed function $F$** of its input. Every row has positive probability. The kernel has density $1+r F(x)F(y)$ against stationarity and spectrum $1,r,0$ by orthogonality. Its physical retention is $r^{\lfloor m\rfloor}\to1$ after any wait on $F$. Use the bits themselves as the readings, with chord two for opposite values.

For any prescribed polynomial in $\beta$ number of readings inside the temporal window, the following statements hold uniformly at the scales of [SC254 (1)](slice254.md) and [EX254 (1)](exception254.md).

* On a single refreshed row with $d$ selected bits the law before conditioning on $F=s$ pays at most $-\tfrac12 d\log(1-\alpha^2)$ in reverse entropy from fair product, by integrating out absent partners. Even fixing every selected pair adversarially, the remaining product sum has the required sign with slack except with probability $\le e^{-c n\alpha^2}$. Indeed the independent centered products have log moment generating function at most $t^2/2$ each by integrating the variance bound one under tilt, and $d=o(n\alpha)$. Thus conditioning adds at most $2e^{-c n\alpha^2}$ to the reverse entropy. Mix over all intervening signs after any initial squared tilt. The total price on subsequent readings is $O(\beta^{-1/2})$ per bit by independence at fixed signs and convexity in the second argument. If no pair is completed on a row the marginal is exactly fair.
* Given the entire exterior of the selected bits on each interior row, discard records on which the already fixed products at any such row have sum of magnitude at most the number of pairs touched. Their mass, even against two nonnegative unit endpoint weights, is at most the number of rows times $C e^{-c n\alpha^2}$. Condition on the endpoint rows and intervening signs, apply the same bound on each refreshed interior row, then use that total endpoint mass is at most one. Off that event no way of filling the holes changes any sign. Each touched pair thus has its ordinary biased conditional, also when one bit is fixed. The reverse entropy from fair product is again at most $C\beta^{-1/2}$ per free bit, even for all patches together. These prices fit both displayed entropy allowances with the corresponding bit counts. This verifies the estimates for raw bit experiments, without assuming factorization at arbitrary exterior values.
* Except on a set of sign probability $\le C e^{-c n\alpha^2}$ the signed central sum is at least $n\alpha/2$. Opposite such sets require changes on at least $n\alpha/2$ pairs. Any masks deleting $O(\beta)$ bits preserve diverging distance already at time zero. On a circle the smaller root for the central sign tends to one since its value is $(1+r^b)/[2(1+r^{kb})^{1/k}]$. Choosing instead $r=e^{-1/m}$ gives a positive physical edge with the same comparison bounds.

One can make the distance test gauge invariant by representing each bit as the central holonomy $\pm1$ on its own vertex-disjoint plaquette and taking arbitrary vertex frames. On a changed plaquette the sum of the four edge chords is at least two in **every** relative frame by telescoping, so the sum of their squares is at least one. This last representation concerns the distance test only. The binary refresh changes the dynamics and the spatial law. In particular it uses a nonlocal transition in the pair products. It supplies no counterexample to the Wilson gap or to the conditional-chain proof.

## 7. Sources and next decision

* [CF155i §§1–3](fold155i.md) uses [BG107 §2](bulk107.md) for the auxiliary cube, with both the geometry of its discrete pullback and the gauge on the cubical surface remaining review inputs. [RC155i §2](replica155i.md) counts variables with the disk fixed. [AC245](aggregate245.md) compares normalized single crossings with a success indicator. We use (5) on two whole arms with a fixed central row, in the direction selected by the **stationary densities**. No replica tail is inferred at a pin on the other replica.
* For (8) compare Patrick Rebeschini and Ramon van Handel, [Corollary 2.6](https://arxiv.org/pdf/1308.4117#page=8), on the influence resolvent. The chord proof here uses the elementary update calculation of [GH250 §3](gauge250.md) twice. In the log density derivative the central site is **pinned** and the comparison is on each half. The kernel proof after (9) uses [CW251 §§3–5](crit251.md) with [GH250 §§1–3](gauge250.md) and the supplied spatial mixture input. Independent verification of those inputs is open.
* Targeted searches on main de138ed5e845d9bce916d6c91d4e20b413fc55f6 for “Wilson complementary deletion”, “Wilson nodal overlap”, “Wilson posterior grid” and “Wilson direction robustness” gave no matches. Open PR searches “Wilson nodal cap” and “Wilson nodal stability” returned none. “Wilson growing hole” and “Wilson direction grid” returned the October recovery #10172 or chirality #10131. No argument is imported from them. [Finite controls](margin254.py) test the cost orientation, the central likelihood comparison and the observed sign obstruction. Same-family argument, no independent or formal verification.

**Next estimate.** For the true GH250 direction integral one must still suppress at least one of the two complementary restrictions at a common positive exponential rate in $k$. It now suffices to do this for the coarse tests of §5 even after preassigning holes as in (1). In particular require one estimate for all such tests on the **same** remaining links. A comparison of individual tubes under both endpoint tilts and even protection against the displayed corruptions does not give that estimate. The interaction between distant pieces of a single observed sign remains decisive. No heat bound at the GA30.5 period, unselected vacuum uniqueness, total nontrivial interacting match, continuum mass gap or general-group construction follows.
