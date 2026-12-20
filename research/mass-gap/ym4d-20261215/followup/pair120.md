# PA120. A weak Wilson staple and a uniform comparison for entire sweeps

20 December 2026 UTC. Working arguments, same-lineage criticism only. No independent or formal check. Use the ordinary four-dimensional pure isotropic SU(2) Wilson path of [GD119](singular119.md), unit round quaternions, probability Haar, plaquette weight $\exp(\beta(\operatorname{ReTr} U_p/2-1))$, $\beta\ge2$, all sides at least four. This concerns the distribution on paths, with the actual time links still present. A sweep below is an artificial update on this distribution. Its time is distinct from physical time.

## 1. Two links, arbitrary exterior

Take two links sharing a plaquette. It is the only shared plaquette. Conditional on everything else the pair law is, after separate orthogonal changes of coordinates,
$$
 d\mu \propto e^{\beta\Phi}dx\,dy,\qquad
 \Phi=x\cdot y+h\cdot x+k\cdot y,\qquad |h|,|k|\le5.                 \tag{1}
$$
Indeed quaternion multiplication by a unit and inversion are orthogonal and the other five staples at each link are fixed. Write $P_y$ for projection onto $y^\perp$, $w=|P_y(x+k)|$, $f=U-E_\mu U$ and $\mathcal D=\int(|\nabla_x U|^2+|\nabla_y U|^2)d\mu$. With uniform constants, including at vanishing fields,
$$
 \int_{|h+y|\le\epsilon}(\beta+\beta^2 w^2)|f|^2d\mu\le C\mathcal D,
 \qquad
 \int\operatorname{Var}(U\mid y)d\mu\le C\mathcal D/\beta .           \tag{2}
$$
Here $\epsilon>0$ is an absolute constant. This pays for one extra moving link. With only $x$ moving and $h+y=0$ the conditional law is Haar at every coupling, so a uniform $C/\beta$ conditional variance bound using only that derivative would be false.

**Coarse estimate on the pair.** First $\int |f|^2d\mu\le C\beta^{16}\mathcal D$. All nonempty closed superlevel sets of $\Phi$ are connected. Over $y$ the fiber in $x$ is a closed cap, point or whole sphere, and the allowed $y$ satisfy $|y+h|+k\cdot y\ge l$ at height $l$. Project $y$ onto a two-plane containing $h,k$. In the unit disk this last test is a superlevel of the concave function $\sqrt{1+|h|^2+2h\cdot z}+k\cdot z$. Fibers of the projection are circles or points. In each lift, a separation of the compact total space would give a separation of the image by disjoint nonempty compact sets, by connectedness of every fiber.

Here are details of the coarse Poincaré estimate to keep its dependence on the pins explicit. Cover $(S^3)^2$ by open radius $r=c/\beta$ balls centered at a maximal $r/2$-separated net, $c$ small. There are at most $Cr^{-6}$ balls. The density relative to product volume varies by a bounded factor within ten radii since $\Phi$ has uniformly bounded gradient. From each center $z$ to a fixed maximizer, the balls meeting $\{\Phi\ge\Phi(z)\}$ have connected intersection graph by the preceding argument. Include a fixed ball containing the maximizer. A simple chain to it has at most $Cr^{-6}$ steps and on the fourfold balls along the chain the density is at least $c_1 p(z)$, with $p$ the normalized density. Consecutive unweighted ball means have squared difference at most $Cr^{2-6}\mathcal D/p(z)$ by the ordinary ball Poincaré inequality on an enclosing fourfold ball and the volume lower bound on each smaller ball. The ball inequality with constant $Cr^2$ follows in normal coordinates by comparison with Euclidean balls. Cauchy along the chain costs at most the square of its length times this bound. Multiply by the mass at the starting ball, at most $C p(z)r^6$, add its within-ball squared error and sum over starting balls. The resulting bound is at most $C r^{-16}\mathcal D$ for the squared distance to the fixed mean. This proves the coarse estimate.

**Instability and localization.** On $|h+y|\le1/32$ choose a unit $v$ perpendicular to $x,y$. Along the product geodesic of initial velocity $(v,v/6)$,
$$
 \Phi''(0)= -x\cdot(y+h) +1/3-y\cdot(x+k)/36
       \ \ge\ 1/6-1/32>0 .
$$
This uses the mixed term of the true shared plaquette. It survives even if a transverse first derivative is large. By product normal coordinates, continuity and compactness of this set including the pins, there is a finite cover with a fixed coordinate direction per chart in which $\partial^2\Phi\ge c_2>0$. Cutoffs in these charts can be taken with uniformly bounded derivatives, on the joint space of pins and variables. The volume Jacobian $J$ has bounded log second derivatives on the supports. For $g$ compactly supported there, with $A=\beta\Phi+\log J$, square completion in that direction gives
$$
 \int |\partial g|^2e^A
 =\int |\partial(ge^{A/2})|^2+
          \int\left(\tfrac14|\partial A|^2+\tfrac12\partial^2 A\right)|g|^2e^A .
$$
All integrals here use coordinate volume. For sufficiently large $\beta$ the right side dominates $c_3\beta\int |g|^2e^A$. Take fixed $0<r_0<r_1<1/32$ and cut off $f$ to $|h+y|\le r_1$, identically on $|h+y|\le r_0$, with the chart partition. Summing gives
$$
 \int_{|h+y|\le r_0} f^2d\mu\le
 C_{r_0,r_1}\beta^{-1}\left(\mathcal D+\int_{|h+y|\le r_1} f^2d\mu\right).
$$
Iterate through 18 fixed nested cutoffs with innermost radius $2\epsilon$ and use the polynomial estimate on the last integral. This gives $C\mathcal D/\beta$ on $|h+y|\le2\epsilon$. For bounded $\beta\ge2$ enlarge the constant by the coarse estimate. To obtain the $w$ term integrate $\operatorname{div}_y(e^{\beta\Phi}g^2\beta\nabla_y\Phi)$ for $g$ equal to $f$ with one more cutoff between $\epsilon$ and $2\epsilon$. Since $|\Delta_y\Phi|\le18$, Cauchy gives
$$
 \int \beta^2 w^2 g^2d\mu\le 36\beta\int g^2d\mu+4\int|\nabla_y g|^2d\mu .
$$
This proves the first assertion of (2). On the weak set the conditional variance is bounded using the fixed pair mean. Elsewhere the one-sphere gap in [SC119 §1](singular119star.md) is at least $\beta\epsilon/2$. This proves (2) for scalar functions, and by summation for Hilbert targets.

## 2. Arbitrary orders and the physical window

Write $\Pi_i$ for true conditional averaging over link $i$. Let $\mathcal E$ sum all squared link gradients in expectation. For each updated link choose one moving partner as in (1). Each link has at most 18 neighbors. Thus (2) gives
$$
 \sum_i\|(1-\Pi_i)U\|^2 \le C\mathcal E(U)/\beta .                    \tag{3}
$$
Here each updated link occurs once. The same estimate applies under arbitrary external conditioning that leaves both links of each chosen pair with specification (1). For a stationary interval extend the path one step on both sides before updating, so no updated link or partner touches a Perron factor. Keep actual stationary endpoint weights on the extension. For [WW119](window119.md) update the window, using partners in it or away from the revealed opposite bond, with every prefix law intact. For [the neutral variant](sources119-slow.md) condition also on the discrete flips, which can be absorbed in the rotations in (1). This last statement makes no estimate of the cost of updating a flip.

Let $M$ perform conditional averages in any order with repeats, and $U_j=\Pi_{i_j} U_{j-1}$, $U_0=U$. Set $a=\sum_j\|(1-\Pi_{i_j})U\|^2$ using the original function in every term, and $d=\sum_j\|U_{j-1}-U_j\|^2=\|U\|^2-\|MU\|^2$. Orthogonality gives
$$
 \|U-MU\|^2+d=2\operatorname{Re}\sum_j\langle (1-\Pi_{i_j})U,U_{j-1}-U_j\rangle
 \le 2\sqrt{ad}.
$$
Thus $\|U-MU\|^2\le a$ and $d\le4a$. This is the projection bound of Gao, compare [O'Donnell and Venkateswaran, Theorem 1.1 and §3](https://arxiv.org/pdf/2103.07827). For at most $k$ visits per link we pay $Ck\mathcal E(U)/\beta$, with no cost exponential in the number of color changes.

In particular, for the stationary prediction after **any** prior wait in [GD119 (7)](singular119.md), $q=\|P^b f\|^2$, we obtain
$$
              q-\|MU\|^2\le Ck(1-q)/b^2.                               \tag{4}
$$
For all the predictions in WW119 the corresponding summed deficit obeys
$$
 D_M:=\sum_F P(F)\big(\|U_F\|_F^2-\|M_F U_F\|_F^2\big)
             \le C k (G_{L-2b}-G_L)/b^2 .                             \tag{5}
$$
The updating schedules may depend on the prefix and are fixed given that prefix. These estimates exclude a cutoff loss from arbitrarily small staples and repeated visits through order $b^2$. They do not show that these updates substantially change a survivor. If at $k\asymp b^2$ the remaining sum of squared norms in (5) is at most $(1-\eta)V+A_L$ for fixed $\eta>0$, then $V\le (A_L+CH)/\eta$, $H=G_{L-2b}-G_L$. Insert in WW119 (1) and charge the additive error by [round 119 §1](sources119-slow.md) with the resulting constants. For (4) a bound $\|MU\|^2\le(1-\eta)\|U\|^2$ directly yields $q\le(1+Ck/(\eta b^2))^{-1}Ck/(\eta b^2)$ using $q\le\|U\|^2$. These contraction hypotheses are open.

## 3. Both directions at every update length on the ordinary circle

Here use the **whole ordinary law** without prefix, on scalar functions. Let $\mathcal L=\sum_i\mathcal L_i$ be the positive weighted gradient operator, $\mathcal L_i=-\Delta_i-\nabla_i\log p\cdot\nabla_i$, $p$ the Wilson density. Set $\mathcal H=\sum_i(1-\Pi_i)$. On smooth functions $g$,
$$
 \sum_i\|\mathcal L_i g\|^2\le\|\mathcal L g\|^2+18\beta\mathcal E(g).
$$
Indeed for $i\ne j$, integrating twice gives $\langle\mathcal L_i g,\mathcal L_j g\rangle$ equal to the integral of $|\nabla_i\nabla_jg|^2-\nabla_i\nabla_j\log p(\nabla_i g,\nabla_j g)$, taking real parts as needed. Only plaquette neighbors contribute to the second term, with mixed operator norm at most $\beta$ by the bilinear representation in (1). Use the degree bound on the ordered sum. For any $U\in L^2$,
$$
 |\langle U,\mathcal Lg\rangle|^2
 \le \langle U,\mathcal H U\rangle\sum_i\|\mathcal L_i g\|^2
$$
since $\Pi_i\mathcal L_i g=0$. Test on finite spectral sums with $g=(\mathcal L+18\beta)^{-1}U$ and pass to the limit by the smooth elliptic basis on the compact product. Thus
$$
       \frac{\mathcal L}{\mathcal L+18\beta}\ \preceq\ \mathcal H\
                         \preceq\ C\mathcal L/\beta .                  \tag{6}
$$

Let $M$ average each link once, in a bounded number $J$ of independent color layers, for instance a greedy coloring with at most 19 colors. Write $T=M^* M$, $Q=1-T$. The following comparison is uniform in the number of sweeps $n\ge1$:
$$
        c\,(1-e^{-n\mathcal L/\beta})\ \preceq\ 1-T^n\
                        \preceq\ C\,(1-e^{-n\mathcal L/\beta}).        \tag{7}
$$
To prove the lower at one sweep, apply the argument of [Anshu, Arad and Vidick, Lemma 2, pp. 3–4](https://arxiv.org/pdf/1602.01210#page=3). Once $i$ has been averaged its residual $(1-\Pi_i)$ is zero. Each later commuting projection cannot increase that residual norm. Each noncommuting one increases it by at most the norm lost in that step, meaning $\|U_j-U_{j-1}\|$. By Cauchy and degree 18 in both directions,
$\langle MU,\mathcal H MU\rangle\le18^2\langle U,Q U\rangle$.
Also $\|U-MU\|^2\le J\langle U,Q U\rangle$ by telescoping over orthogonal color projections. Since $R_0=\mathcal L/(\beta+\mathcal L)\preceq I,18\mathcal H$ by (6), splitting $U=MU+(U-MU)$ yields $R_0\preceq C Q$. Conversely $Q\preceq I,4\mathcal H$ by §2. Split the argument into $\mathcal L$-frequencies through $\beta$ and above, applying $Q\preceq C\mathcal L/\beta$ and $Q\preceq I$ respectively, to obtain $Q\preceq C R_0$.

The map $A\mapsto n A/(1+n A)$ preserves positive operator order by inversion, and fixed scalar factors cost only fixed factors. On $0\le x\le1$, $1-(1-x)^n$ lies between $nx/(1+nx)$ and twice this quantity. Applied to $R_0$ the rational map gives $n\mathcal L/(\beta+(n+1)\mathcal L)$, comparable within absolute factors to $1-e^{-n\mathcal L/\beta}$. This proves (7) without assuming $T$ commutes with $\mathcal L$. The same proof works on invariant functions since all projections and the full gradient operator preserve them. No mixed derivative bound for general prefix log densities is used or claimed.

**Conditional extension.** Apply (6)–(7) on any subset of continuous links with the ordinary Wilson conditional law and partners chosen inside the subset. Hold everything else fixed, including flips. This uses the smooth compact product on that fiber only. All the constants and degree bounds are unchanged. Integrate the forms over the untouched variables. In particular use the $b$ bonds and their $b+1$ spatial rows in WW119, with every parallel partner obtained by translating one step in a transverse spatial direction. The prefix is off this region. On the extended stationary segment in §2 the two Perron factors are also off the region. The operator in each exponential now differentiates only the updated links. Its kernel can include every function of the exterior. The comparison cannot force decorrelation of a bit stored there.

**Decision.** The weak-staple exception in the loss estimate of SC119 is removed. Even the full color derivative admits [a separate estimate](derivative120.md). The best remaining target is a lower on actual update losses of the predictions over $O(m^2)$ visits at $b=m$, possibly with the discounted error of round 119. A gradient *upper* or fast mixing of high frequencies alone cannot give this. On the Gaussian comparison of GD119 with physical mass $h$, the least gradient rate divided by $\beta$ is $2(\cosh(h/m)-1)$ on the ordinary circle. At $n=m^2$ the heat deficit tends to $1-e^{-h^2}$, vanishing as $h\downarrow0$. For a zero-deleted massless field take the first nonzero spatial frequency $2\pi/S$ in physical units, with the same vanishing result. These are comparisons for the diffusion side, not assertions about a Wilson mass. The actual Wilson lower, matching, unique vacuum and group generality remain open.

[Python 3 controls](pair120.py) test the Hessian constants, projection inequalities, noncommuting comparisons and scalar limits. Searches for Wilson gradient transfer entropy on main and Wilson spectral gradient in open PRs returned no match. The comparison uses no claimed published weak-coupling gap result. The related source records for single spheres and Wilson derivatives are in SC119 and GD119.
