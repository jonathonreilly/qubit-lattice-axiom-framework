# CE264. Complementary exchanges after integrating both Wilson arcs

29 December 2026 UTC. Working argument with [checks](exchange264.py). Use [ST227 (2)](tilt227.md), the open-box Gaussian comparison [LL247 §§3–4](local247.md) and the pressure argument [EQ227 §2](equilibrium227.md). No assumed physical spectrum, empirical input or phase selection.

## 1. Relative estimate

Use [UF264 §1](fold264.md)'s isotropic four-dimensional pure SU(2) Wilson law on periodic spatial side $s$, time $M$, multiples of eight. Probability Haar, action $H_p=\beta(1-\operatorname{Tr}U_p/2)$ per face. Include both spatial half weights and integrate the time links in $T$. Let $R=T/\|T\|$, $Q_j=\operatorname{Tr}T^j$, $\rho=T^M/Q_M$ and $P=\operatorname{Tr}\rho^2=\operatorname{Tr}R^{2M}/(\operatorname{Tr}R^M)^2$. Regard $\rho$ as a density matrix on the full tensor product of link spaces, zero off the physical space. For a set $S$ of spatial links put
$$
          A_S=\operatorname{Tr}[(\operatorname{Tr}_{S^c}\rho)^2].
$$
A partial exchange uses raw links and need not preserve the gauge-invariant subspace.

Take $\beta\to\infty$, $s,M\ge\beta^4$. With $B=\lfloor\beta^{1/40}\rfloor$ choose $k=o(\log\beta)$ spatial links with tails pairwise at cyclic maximum distance at least $4B$. Then uniformly in locations, directions and periods, with $c_*>0$ in (5),
$$
 \boxed{\quad A_S=(c_*\beta^{-3/2})^k(1+o(1)),\qquad
      A_{S^c}=P(c_*\beta^{-3/2})^k(1+o(1)).\quad}                       \tag{1}
$$
The errors are relative **even for arbitrarily small purity**. In particular $A_{S^c}/A_S=P(1+o(1))$. This quantifies the loss at these partial assignments. It does not lower bound the full signal.

## 2. Which stars change

Let $K=T^{M/2}$. Draw two independent opposite pairs $(x_i,y_i)$ of ordinary circles with densities $K(x_i,y_i)^2/Q_M$. Let $y'_1,y'_2$ exchange just $S$ between the $y$ rows. The affinity against applying that involution to the two-pair law equals $A_S$. Indeed integrate
$$
 Q_M^{-2}\prod_{i=1}^2 K(x_i,y_i)K(y'_i,x_i)
$$
over all four rows. Integrating $x_i$ first gives the two kernels of $\rho$ and the partial trace square. Equivalently this is the swap expectation on two copies by expansion in product bases.

Retain the fields inside each arc to evaluate this product. Start with $S=\varnothing$ and change just the starting links on the two arcs from $y_i$ back to $x_i$. Write $H$ for the sum over the two outgoing half stars at every selected edge. Each star contains one temporal face of full weight and four incident spatial faces of weight $1/2$ on that row. Write $H'$ for the same sum after exchanging the selected starting links. No time link changes. Thus
$$
        A_S=E_{M,M}e^{H-H'},\qquad A_{S^c}/P=E_{2M}e^{H-H'}.          \tag{2}
$$
For the second equality start with the full exchange. The circle runs $x_1,y_1,x_2,y_2,x_1$ at equal spacings, with weight $Q_{2M}$ before division by $Q_M^2$. Undo the exchange of the selected starting links on the two outgoing arcs at $y_1,y_2$. The two stars now lie at separation $M$, **both outgoing**. No stationary replacement is made.

## 3. Average relative frames before comparing laws

For a selected edge $U$ write its five face products $D_p=U C_p$ by starting the word at this link, reversing the face if needed. Write $w_p=1$ on the outgoing temporal face, $1/2$ otherwise. For a pair of stars put
$$
 a=\sum_{i,p}w_p\operatorname{Re}D_{ip},\qquad
 b_i=\sum_p w_p\operatorname{Im}D_{ip},\qquad h=\beta(6-a).
$$
The sum of $h$ over pairs is $H$. Apply independent Haar gauges at the two tails and two heads of this pair in the ordinary law. Each $D_{ip}$ is conjugated by its tail gauge. Given these gauges the transformed links are independent Haar by the head gauges. Their relative product $r$ is Haar. In the exchanged stars the face words are multiplied on the left by $r,r^{-1}$ respectively. The relative tail conjugation is independent of $r$. Writing $g$ for that relative gauge and
$$
          d=\sqrt{a^2+|b_1-\operatorname{Ad}_g b_2|^2},\qquad
          I(t)=\int_{SU(2)} e^{-t(1-\operatorname{Re}u)}\,du ,
$$
the averaged factor is
$$
                        W=\int e^{\beta(d-a)} I(\beta d)\,dg .         \tag{3}
$$
Indeed the transformed exponent is a linear functional on the unit three-sphere minus $\beta a$. Its coefficient has length $\beta d$. The gauges are disjoint over pairs and (2) now uses the product of their $W$'s. This also works on the single joined circle, without independence of the original stars.

We need uniform integrability because a full temporal face was removed. Choose a unit three-cube containing that face using one transverse spatial direction. Its chord is bounded by the sum of the five other chords, by filling its boundary with the other five faces, transporting to a common base and using the group triangle inequality. Thus its cost is bounded by five times the sum of the other costs. The chosen cubes at distinct stars are disjoint. Charge $1/32$ of every full temporal cost to the other five. Spatial faces in the star have coefficient only $1/2$. Hence $(1+1/100)H$ is bounded by a sum on $O(k)$ distinct faces with coefficients uniformly below one, giving $E e^{(1+1/100)H}\le C^k$ in either geometry by ST227 (2). Also $d\le6$ by the triangle inequality in four coordinates. For $a\ge3$, $d\ge3$ and $I(\beta d)\le C\beta^{-3/2}$. For $a<3$ one has $h>3\beta$. Thus
$$
                   \beta^{3/2}W\le C e^{(1+1/400)h}.                  \tag{4}
$$
There is a fixed positive moment margin for the entire scaled product.

## 4. The coefficient on both geometries

Let $P_\infty$ be the one-color orthogonal projection on square-summable faces onto the closure of finite curls on the infinite unit lattice. In the standard positive face convention let $l_p$ be $w_p$ times the signed incidence of the chosen edge on that face, zero off the five faces. Put
$$
      v=\|P_\infty l\|^2\le\|l\|^2=2,\qquad
      c_*=\frac{1}{2\sqrt\pi\,(3-v)^{3/2}} .                          \tag{5}
$$
All spatial directions give the same number. We detail the approximation since the second reading uses one circle.

**Finite ordinary input.** On each torus the mean of $F_c=\tfrac14\sum_{p\subset c}H_p$ over the 24 faces of a unit four-cube is at most $9/2+O(\beta^{-1/100})$. Tile into rectangles with sides $L_i\in[B,2B]$ as in [SJ262 (7)](signed262.md). For $W_0$ vertices the tree-fixed dimension is $3(3W_0+1-\sum_i W_0/L_i)$. In both pressure bounds of EQ227 §2 the chart error is $O(W_0\beta^{-.11})$, the crossing and determinant errors $O(W_0 B^{-1}\log\beta)$. The path length and boundary counts only need bounded side ratios. Thus changing $\beta$ to $(1-u)\beta$ changes log partition per site by $-(9/2)\log(1-u)+O(B^{-1}\log\beta)$ for $0\le u\le1/2$. The upper secant at $u=\beta^{-1/100}$ bounds the derivative at zero by convexity. That derivative equals $E F_c$ by translation.

Center disjoint side-$B$ four-boxes on the $2k$ stars using local lifts, with margin at least $B/4$. Condition on the exterior including tangential boundary links. The interiors are conditionally independent. In local tree frames couple the oriented vectors $\sqrt\beta\,\operatorname{Im}D_{ip}$ to the corresponding signed face coordinates of **independent** infinite Gaussian curls, three independent colors per box. The following details specialize LL247 §§3–4 to this geometry.

* By ST227 the face costs in a box are at most $C_0\log\beta$ except with probability $O(\beta^{-30})$ per box. Thus scaled positive-real chart coordinates on the box trees and remaining links are bounded by $L=C B^2\sqrt{\log\beta}$ by loop fillings. On the tenfold chart the conditional log integrand agrees with the Gaussian quadratic exponent plus constant up to $O(B^{10}(\log\beta)^{3/2}/\sqrt\beta)=O(\beta^{-1/5})$ as in LL247 (4). The scaled face differs from the oriented linear curl by $O(L^2/\sqrt\beta)$.
* Use exteriors with the boundary in range and conditional small-chart probability at least half, losing $O(\beta^{-30})$. The Gaussian mean of every free coordinate is bounded by $3L$ by the translation argument after LL247 (4). Indeed each standard deviation is $O(B^2)$. Translating the small box toward an excessive mean by $C_1\sqrt{\log\beta}$ standard deviations in the covariance-column direction stays in the enlarged box and raises the density by a factor exceeding four for sufficiently large $C$. The Gaussian misses the enlarged chart with probability $O(\beta^{-24})$. Inside that chart the normalized density ratio is $e^{O(\beta^{-1/5})}$. The mean missing true probability is $O(\beta^{-30})$. Thus coupling to the conditional Gaussian costs $O(\beta^{-1/5})$ failure per box.
* These conditional Gaussian curls equal minimizing means plus independent projections of white noise by $P_D$ for zero-boundary variations. At central faces $(P_\infty-P_D)_{pp}\le C B^{-4}$ by LL247 (5), a geometric estimate from harmonicity in the interior. The conditional mean $h_p$ has $E[1_{\rm good}|h_p|^2]\le C\beta^{-1/100}$ here. Indeed on a central cell the Gaussian expected quadratic cost is at least $9/2-C B^{-4}+|h_p|^2/8$, using the infinite projection diagonal $1/2$ and three colors. Restrict to the enlarged chart and compare as in LL247 §4. The missing Gaussian second moments cost $O(\beta^{-8})$ by the tail and $O(L)$ means. The true enlarged chart probability is at least half on good exteriors, and has mean $1-O(\beta^{-30})$ counting zero elsewhere. Comparing with the ordinary upper on $E F_c$ proves the claim. Couple the centered projections to the infinite ones with common white noise in each box. The mean square error is bounded by the diagonal difference by nesting. Independent conditional Gaussian noises have a product law even after the common exterior is integrated out.

Thus except on a set of probability $O(k\beta^{-1/200})$, all oriented vector errors are at most $C\beta^{-1/500}$ by Markov and a union bound. The same exceptional budget allows imposing $H_p\le C_0\log\beta$ at the stars and squared Gaussian magnitudes $O(\log\beta)$. Independent changes of the local tree frames are allowed by the conjugation integral in (3). No stationary tilted estimate has been assumed on a periodic circle.

**Evaluation.** On this event $\sqrt\beta b_i$ is within $C\beta^{-1/500}$ of a three-normal $Z_i$ of covariance $vI_3$, with different boxes independent in the reference law. Uniformly in $g$,
$$
 \beta(d-a)=\frac{|Z_1-\operatorname{Ad}_g Z_2|^2}{12}
       +O(\beta^{-1/500}\sqrt{\log\beta}+\beta^{-1}\log^2\beta),
 \qquad d=6+O(\beta^{-1}\log\beta).
$$
This uses $d-a=|b_1-\operatorname{Ad}_g b_2|^2/(d+a)$. The cap integral has $I(t)=\sqrt{2/\pi}\,t^{-3/2}(1+O(t^{-1}))$ by integrating $(2/\pi)e^{-tu}\sqrt{u(2-u)}$ over $0\le u\le2$. Consequently each $\beta^{3/2}W$ agrees to the stated relative order with
$$
      \sqrt{2/\pi}\,6^{-3/2}
      \int \exp(|Z_1-\operatorname{Ad}_g Z_2|^2/12)\,dg .
$$
Its expectation in the Gaussian model is $c_*$, by the variance $2v$ at every fixed $g$. Its $1+\eta$ moment is bounded by Jensen for small fixed $\eta>0$ since $v\le2$. The product has moment at most $C^k$, as does the scaled true product by (4) after decreasing $\eta$. Hölder bounds the two expectations lost on the exceptional event by $C^k(k\beta^{-1/200})^{\eta/(1+\eta)}=o(c_*^k)$. The relative errors on the good event sum to $o(1)$. Insert in (2) to get (1).

## 5. What a full set of block swaps can hide

For a different partition take blocks of side $b\mid s$ with $s/b\ge3$, assigning each positive link by its tail. Let $N=(s/b)^3$. On two copies of $\rho$ the $N$ commuting block transpositions have a joint distribution of signs $z$. For $J$ a subset of blocks write $A_J$ for the purity of the union of its links. Expanding the projectors $(1\pm{\rm swap})/2$ gives
$$
 \Pr(z)=2^{-N}\sum_J A_J\prod_{i\in J}z_i .
$$
For each nonempty proper $J$ with $j$ crossing bonds in the spatial block torus, we have
$$
            A_J\le e^{-c b^2 j\log\beta},\qquad
 \epsilon:=\sum_{\varnothing\ne J\ne [N]}\sqrt{A_J}
    \le 2[(1+e^{-c b^2\log\beta/2})^{3N}-1].                           \tag{6}
$$
Take each of the $b^2j$ positive fine bonds between differently assigned blocks. Use the spatial plaquette based there in its direction and the next cyclic spatial direction. They are distinct and mixed since two parallel transverse edges have different labels. Select at least a fraction $1/48$ vertex-disjoint by greedy thinning. On the two-pair density $f$ and its partially exchanged density $f\circ S_J$ use the sum $H$ of the selected true actions on the first output row. Cauchy as in UF264 (2) and involution give $A_J\le E_f\exp((H-H\circ S_J)/2)$. The mixed corner integration of UF264 (3) and ST227 (2) prove the first bound. Each cut bond set determines at most two colorings by connectedness, giving the second.

In fact writing $\chi=\prod_i z_i$ one has the multiplicative estimate
$$
           \Pr(z)=2^{-N}(1+P\chi)(1+\delta_z),\qquad
                        |\delta_z|\le\epsilon .                        \tag{7}
$$
For even sign use (6) directly. For odd sign pair complementary masks. Write $\rho=p|u\rangle\langle u|+(1-p)\sigma$ using the largest eigenvalue $p\ge P$. The two reductions of $|u\rangle\langle u|$ have equal Hilbert–Schmidt norm $h$ by Schmidt decomposition. Each of $\sqrt{A_J},\sqrt{A_{J^c}}$ lies in $[ph,ph+1-p]$ by positivity and the triangle inequality. Thus $|A_J-A_{J^c}|\le(1-P)(\sqrt{A_J}+\sqrt{A_{J^c}})$. This proves (7) even for a tiny odd probability. A pure state has no odd outcomes.

For $b^2\log\beta\gg\log N$ with ratio tending to infinity, $\epsilon\to0$. In a single joint draw any adaptive transcript of product queries whose masks at that leaf do not span the full mask over $\mathbb F_2$ has equal numbers of possible words of each parity. Under either parity of positive probability its probability is within relative $\epsilon$ of uniform, even for an arbitrarily rare such leaf. The observation odds for the parities therefore change by a factor at most $(1+\epsilon)/(1-\epsilon)$. For independent repetitions with such a restriction on every draw the factors multiply. This does **not** apply to two complementary products on the same draw. Their product already gives $\chi$.

On actual Wilson fields these bounds permit nearly identical proper sign transcripts in two very different time regimes. At $M=8$ and $s\asymp m$, $\beta\asymp\log m$, [JP262 (8)](parity262.md) makes the eight spatial half-translation probabilities approach $1/8$, so the purity is at most the largest such probability. At the same fixed finite $s,\beta$ the ordinary Perron limit $M\to\infty$ gives purity tending to one. Estimate (6) uses no lower on $M$ beyond divisibility by eight. Thus the sign-transcript obstruction is uniform through very long waits. This comparison does not decide the intermediate physical time.

## 6. Physical test, sampling and limits

Take $s=2M$, $M/m\to A_0\in(0,\infty)$ on the [UV235](outside235.md) coupling sequence. By (1), for any one admissible choice of $S$ it suffices that
$$
                \liminf_{m\to\infty} A_{S^c}/A_S > 41/50.                \tag{8}
$$
The strict margin absorbs the relative error. Under (8), [OR263 (1)](orbit263.md) gives $\|R_l^h f\|\le e^{-ch/M}\|f\|$ on the entire centered subspace of every integer spatial cube $l\ge2M$. This includes the normalized survivor after any prior wait with nonzero output. Take stationary time first, then spatial volume at each cutoff. On a total match with constants, convergent means and translated positive-time Grams, use $h=\lfloor m T_{\rm phys}\rfloor$ at each fixed positive duration to pass the centered inequality, hence simplicity and lower edge $c/A_0$. Neither (8) nor the total interacting match is proved. This comparison has no implication for other gauge groups without further work.

* Under the full test, a single state with $M(-\log r)\to0$ forces $\limsup P\le1/2$ by the largest thermal weight, regardless of its stationary visibility. For a gapless comparison append the zero-mode-deleted even massless oscillator field of OR263 §5 as an independent factor in $S^c$. Its $Z_M$ is uniformly above $10/9$ by a fixed amount from the first five shells. Thus its purity is uniformly below $41/50$ by the two upper bounds in UF264 §4. It multiplies both $P$ and the ratio in (8), forcing (8) to fail. This is a tensor control, with no claim that the oscillator's own raw link cuts satisfy (1). A fixed finite collection of positive physical energies in the complement has factor tending to one as $A_0$ increases. A static two-state factor in $S^c$ halves the ratio. Putting it **in** $S$ instead doubles the ratio while halving $P$, demonstrating why (1) needs the actual Wilson local calculation.
* For $r$ independent copies with the same prescribed exchange, both $A$'s and $P$ become their $r$th powers. Errors of size $o(1)$ per copy may not be ignored at growing $r$. For a single partial assignment with involution $U$ and pair density $f$, the bounded score $2\sqrt{f(f\circ U)}/(f+f\circ U)$ has mean $A$ and variance at most $A(1-A)$ under $f$. This follows by averaging over the two labels first. For two prescribed means at least $a>0$, $\lceil2/(a\epsilon_0^2\zeta)\rceil$ fresh independent two-pair trials per mean suffice for simultaneous relative tolerance $\epsilon_0$ except with probability $\zeta$ by Chebyshev. Near an order-one $P$, the factor $1/a$ in that sufficient budget can be taken of order $(\beta^{3/2}/c_*)^k$. This excludes exact field sampling and arc evaluation. It does not equate a physical row draw to a simultaneous projective measurement of the signs in §5. A shared pair record gives a moment of its conditional score instead of the power of its mean.

**Decision.** Keep the signed complementary ratio at a fixed physical time. The short-distance cost cancels in (1) even for very small overlaps. Measuring independent partial masks to bounded absolute accuracy cannot exploit that cancellation. Equation (7) excludes inferring the global parity from sign transcripts restricted as there, even at rare postselections. The remaining comparison is global. First bound the long exchanged amplitude against the single-link amplitude with the same two short stars retained, or show that every fixed physical choice fails along the running. See [the source and replication record](sources264.md). All arguments are same-family and await independent verification.
