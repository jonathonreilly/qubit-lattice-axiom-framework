# TC103. Pair correlations at a common Wilson configuration

20 December 2026 UTC. Same-family working proof. Independent and formal checks open. No framework or empirical input. Use the ordinary four-dimensional isotropic SU(2) Wilson action with exponent $\beta$ times each plaquette half trace, probability Haar and the **full** symmetric gauge-projected transfer $T$. The calculation uses [OD57 §§2–3](outside57.md) and the cycle argument in [HC72](cycles72.md). It extends the coupling interval of that argument. The decay constant obtained here is much smaller.

For some absolute $c,C>0$, for all sufficiently large even spatial sides $n$, every even period $p\ge64$, and $0\le\beta\le17/40$,
$$
 R=T/\|T\|,\qquad G_p=\log\operatorname{Tr}R^p,\qquad
 0\le G_p\le 2G_p-G_{2p}\le Cpn^3 e^{-cp}.                         \tag{1}
$$
Consequently every nonzero centered vector normalized again after **any** prior wait has return over another $j$ steps at most $e^{-cj}$. Indeed for any nonvacuum eigenvalue $x$ of $R$, $x^p\le e^{G_p}-1$ and we may take $p\to\infty$ at fixed $n,\beta$ first. Positivity and spectral calculus give the assertion. No physical running to weak coupling is covered.

## 1. Conditional pair estimate

For a smooth strictly positive law on a finite product of spheres let $P_x$ average out coordinate $x$, $h_x=I-P_x$, $H=\sum_x h_x$. For each ordered pair $x,y$ of distinct coordinates, **given the entire exterior of the pair**, suppose conditional expectation of a function of $x$ given $y$ multiplies its chord Lipschitz seminorm by at most $D_{xy}$. This number can depend on all the exterior values but on neither member of the pair. Put missing entries equal to zero. Then
$$
   \sup_{\omega,x}\sum_{y\ne x}D_{xy}(\omega)\le1-\gamma,\qquad
   \gamma>0
   \quad\Longrightarrow\quad H^2\succeq\gamma H.                   \tag{2}
$$
Thus $H$ has spectral gap at least $\gamma$ since its kernel consists of constants by equivalence with product Haar.

On that pair the maximal correlation $\rho$ satisfies $\rho^2\le D_{xy}D_{yx}$. Compose the two conditional expectations on one coordinate. The centered positive compact operator has norm $\rho^2$ and each eigenfunction of positive eigenvalue is smooth, so apply the two Lipschitz bounds to a maximizing eigenfunction. On the pair,
$$
 2\operatorname{Re}\langle h_x f,h_y f\rangle
 \ge -2\rho\|h_x f\|\|h_y f\|
 \ge -D_{xy}\|h_x f\|^2-D_{yx}\|h_y f\|^2.
$$
For the first step decompose the centered one-coordinate subspaces by singular vectors of the cross projection. For unit vectors of overlap $r$ in each paired plane the complementary lines also have absolute overlap $r\le\rho$. Unpaired orthogonal lines give zero. On the common complement both $h$'s are identity, giving a positive term. Equivalently this follows by diagonalizing the product of the projections on centered single-coordinate functions, compact by smoothness. Integrate and sum over unordered pairs to obtain (2). The point is that $D_{xy}$ multiplies $|h_x f|^2$ on the **original configuration**, so the row sum is taken before maximizing over the configuration.

## 2. Direct and indirect incidences

Use OD57's two disjoint line families, outgoing directions on parity $i$ given by the digits at $i,i\operatorname{xor}3$ of 0023312112133200, zero based, $i=\sum_{k=0}^3 2^k(x_k\bmod2)$. Prescribe every value on the first family, integrate the second and keep the other links. Each face has one link of each family. The integrated links are independent given the retained ones. An integrated link contributes $g(\beta S)$ to the log density, with $S$ the sum of its six unit staples, $g(h)=\log\int e^{h\cdot u}du=\phi(|h|^2)$ on unit quaternions. Any subset of the retained links can additionally be fixed arbitrarily.

For a free retained link $x$ each of its six terms is
$$
 \phi(s),\quad s=s_0+2\beta w\cdot x,\quad s_0=\beta^2+|h|^2,\quad
 w=O^\top h,\quad z=|h|/\beta\le5.
$$
Here $h$ is $\beta$ times the other five staples and $Ox$ is its own staple for this term. Take $\beta>0$, the zero case being immediate. One other retained coordinate occurs directly on that same face and ten occurrences are on the other five. A given $y$ appears at most once in a given term since two lattice links share at most one face. It may appear in several terms.

Set $b=17/40$, $q=2\phi'$, $U(s)=1/4-s/(96+6s)$,
$$
 L(s)=\frac{1+(1+s/8)^{-2}}{192}.
$$
Use OD57 (4), $0<q\le U$, $0\le q''\le1/768$. We improve $-q'(s)\le 1/96$ to $-q'(s)\le L(s)$. In OD57's finite continued fraction $q$ is approximated by $\frac14 E(1+st)^{-1}$ where $t$ is an eigenvalue of $C^\top C$ sampled in the first coordinate. The skew matrix $C$ has upper off-diagonal $1/\sqrt{j(j+2)}$, $j=4,6,\ldots$. Its positive singular values occur in pairs, so $t\le\sum_j1/[j(j+2)]=1/8$. For truncations through at least 8, $Et=1/24$ and $Et^2=1/384$ from the first two powers of $C^\top C$. Bound $(1+st)^{-2}$ above by the chord in $t$ on $[0,1/8]$, multiply by $t/4$ and average. Integrate the derivative bounds before passing to the limit.

Here are the changes needed in OD57 (5)–(6). Linearization at $s_0$ gives total tilt length at most $30b^2U(25b^2)<1.2$, since $rU(r^2)$ increases. The remainder factor $P$ has $0\le1-P\le -\log P\le\sum\beta^2(w\cdot x)^2/96\le W=.051$. Under the linear tilt of length $a$, $D=EP\ge1-W(1/4+a^2/16)>.982$. These statements hold also for interpolations with $|w|\le|h|$. For any chord 1-Lipschitz $f$ and unit linear readings $X,X'$ of $x$, under the perturbed law we still have
$$
 |\operatorname{Cov}(f,X)|\le v=.255,\qquad
 |\operatorname{Cov}(f,Y)|\le y_*=.26\quad (|Y|\le|XX'|).             \tag{3}
$$
Indeed OD57 (5) at $a\le1.2$ gives variance $\le1/2.7$ for $f$, fourth moments $\le.17$ for the linear readings and absolute first covariance $\le q(a^2)$ under the linear tilt. In the perturbed covariance the second bound follows by Cauchy with $\sqrt{.17/2.7}/D$. For the first, center both factors in the linear law, split $P$ at $1-W/2$ and bound the product of shifted means as in OD57. The result is at most
$$
 \frac{(1-W/2)(1/4-a^2/120)+.305W/2}{1-W(1/4+a^2/16)}
      +\frac{.305W^2}{4(.982)^2}<.255 .
$$
The fraction decreases in $a^2$.

Write $Q(z)=U(b^2(1+z^2))$. Direct and indirect bounds are respectively
$$
 A(z)=b^2z\big[vQ(z)+2y_*b^2zL(b^2(z-1)_+^2)\big],\qquad
 J(z)=b^2\big[vQ(z)+y_*(2b^2z/96+2b^4z^3/768)\big].                \tag{4}
$$
For a direct change interpolate $w$ along the chord with velocity at most $|h|$ times the change of $y$. The unit score is $\beta q(s)X$. Split at $q(s_0)$ and use $s,s_0\ge\beta^2(z-1)_+^2$, then (3). For an indirect change interpolate $h$ along its chord with velocity at most $\beta$ times the change of $y$. The unit score in direction $u$ is $q(s) u\cdot(h+\beta Ox)$. Up to a constant its linear part is $\beta u^\top(q(s_0)I+2q'(s_0)hh^\top)Ox$, with matrix norm at most $q(s_0)$ by positivity of the Hessian of $g$. The remaining terms are bounded by (3) using $|q'|\le1/96$ and $|q''|\le1/768$ as in OD57. This gives (4) with $\beta$ in place of $b$. Increasing $\beta$ at fixed $z$ is allowed since $sU(s)$ and $s^2 L(s)$ are increasing. Simultaneous interpolations in the other terms do not change (3).

To define $D_{xy}$, sum the direct charges and the suprema of indirect charges over the allowed chords for each affected term, keeping the actual pair exterior. For an indirect occurrence let $a_0$ be the sum of the four unaffected staples among the five. The allowed radii lie in $[(|a_0|-1)_+,5]$, so one may take the supremum over this interval. At any one full configuration its actual radius $z$ satisfies $|a_0|\ge z-1$. Therefore
$$
 \sum_{y\ne x}D_{xy}\le
  6\max_{0\le z\le5}\left[A(z)+10\sup_{(z-2)_+\le u\le5}J(u)\right]<.997.       \tag{5}
$$
The direct charge here uses the same $z$ as the ten restrictions in this integrated term. Taking separate maxima in this envelope gives a sum exceeding one, already $6(A(5)+10J(1))>1$. For an exact upper split $[0,5]$ into intervals of width $.001$, use left endpoints in $Q,L$ and right endpoints for all numerator powers. In cell $i$ use the maximum indirect upper from cell $\max(i-2000,0)$ onward. [Rational checks](theta103.py) give upper $.996080$ rounded up. Thus (2) holds uniformly with $\gamma=.003$ even with arbitrary pins.

## 3. Turning the pair inequality into local comparison

For clarity we give the propagation needed here. In the graph joining retained links in the same integrated term, degree is at most 66 and one step moves any midpoint coordinate by at most two. For any fixed prescriptions and further retained pins let $M_t=e^{-tH}$, which refreshes each free coordinate by its conditional law at independent unit-rate Poisson times. The refresh draws use fresh uniforms and the current common configuration. The measure is stationary and (2) gives exponential centered $L^2$ contraction at rate $.003$.

For bounded $f,g$ on disjoint sets of at most a fixed number of links, graph separation $m\ge1$,
$$
      |\operatorname{Cov}(f,g)|\le C\|f\|_\infty\|g\|_\infty e^{-c_0m}.    \tag{6}
$$
Indeed split at $T=m/(4e\cdot66)$, with $e$ the exponential base. The covariance of $M_T f,g$ has the spectral bound. For the difference integrate
$\sum_{x\in\operatorname{supp}g}\langle h_x M_t f,g\rangle$
from zero to $T$. The oscillation of $M_t f$ upon changing just $x$ is at most
$2\|f\|_\infty |\operatorname{supp} f| 66^m t^m/m!$.
Follow the dependencies of the final evaluations backwards. Reaching $x$ requires a walk with at least $m$ updates, so take its first $m$ transitions. For each walk the expected count of ordered clock tuples is $t^m/m!$, including returns to a clock by its factorial moments. Couple the two evolutions with identical clocks and draws. Where no walk exists the outputs agree. The bound is $O(4^{-m})$ up to $T$, sufficient after integration. Disconnected components factor. Thus (6) holds also with maximum cyclic coordinate separation in place of graph distance, reducing the exponent by two. Pins can delete edges without affecting this argument.

This gives [HC72 (4)](cycles72.md) with some absolute $K<\infty,q_0>1$ in place of its explicit numbers. In detail, surround either local mark there by a strip in its chosen coordinate of radius $D-3$, in the common lift of the compared regions. Here the prescribed first-family links and all incidences coincide to radius $D$, with $D$ no larger than half the shorter length. For $D>8$ condition on the remaining retained links outside the strip. The two conditional interiors have the same formula. They can differ only through exterior retained links within two steps in midpoint coordinates of its boundary. Use separate lifted copies at a wrap if necessary. For each such link interpolate its pin along a shortest path of speed at most $\pi$. The derivative of the mean of the mark is a covariance with the derivative of the integrated log density, a sum on at most six terms of absolute size at most $\pi\beta$ each. The mark itself has no direct dependence on that pin. The plaquette mark and the log derivative for changing one prescribed link are bounded by $1$ and $6\pi\beta$, with supports at most two units from their centers, exactly as in HC72 §1. Formula (6) bounds each covariance exponentially in maximum coordinate distance from the mark, uniformly through the interpolation. Summing costs only $O((1+l)^4)$ possible pins within distance $l$, also for short transverse circumferences. Thus the total is $K q_0^{-2D}$ after reducing the exponent, independently of the side. Integrate over the original two exterior distributions separately. At smaller $D$ use absolute bounds. This step is necessary because a global $L^2$ gap without a bound on propagation need not provide the strip comparison.

## 4. Restoring cycles and the original transfer

We detail the use of [HC72 §§2–3](cycles72.md) to specify exactly which constants may change. Temporarily put all temporal first-family links at identity. Integrate the spatial first-family cycles through their ordered products $u_i$ at times $t_i$, at most $n^2$ per time. Their joint law against product Haar has density proportional to the partition integral with one marker $u_i$ on each cycle. The cycles are vertex disjoint, so vertex gauges place the markers independently anywhere on their own cycles, leaving separate conjugation invariance. This holds also with a plaquette trace insertion.

With $d_p$ the cyclic distance, the change in conditional total variation for product $i$ on changing only product $j\ne i$ is at most
$$
 C_{ij}=K' q_0^{-\max(n,2d_p(t_i,t_j))},\qquad C_{ii}=0.                \tag{7}
$$
Indeed integrate the prescribed-link derivative comparison of §3 along a shortest path joining two possible values for $u_i$. This controls oscillation in $u_i$ of the log density change, which bounds variation by differentiating the normalized log interpolation. Use either time separation, or move marker $i$ to distance at least $n/2-1$ from marker $j$ along the axis of $i$, absorbing rounding into $K'$. The same bound applies to the change of a prescribed-product plaquette mean with its vertex time in place of $t_i$, moving marker $j$ and counting every cycle. For $1<r<q_0^2$ fixed, the sums after multiplying each entry by $r^{d_p}$ are bounded by
$$
 K' n^2 (r/q_0^2)^{n/2}\left(n+1+2r/(q_0^2-r)\right)<1/2
$$
for all sufficiently large even $n$, uniformly in $p$.

For periods $p,2p$ use the common strip $(-p/2,p/2)$ about either lift of the marked face vertex. Couple the two complete lists of products to minimize the expected number of mismatches inside the strip. This is attained by compactness and lower semicontinuity. At product $i$ inside, a maximal coupling update conditional on both remainders preserves both marginals, whence the mismatch probabilities satisfy
$$
 v_i\le\sum_{j\ {\rm inside}}C_{ij}v_j+K' q_0^{-2D_i},\qquad D_i=p/2-|t_i|.
$$
Indeed first match the other inside values by telescoping (7) on the short circle. Compare the remaining two conditional log oscillations by §3 on the common strip of radius $D_i$, uniformly over both sets of exterior values. Maximize $r^{D_i}v_i$ and use the weighted row bound, since $D_i$ is the short-circle distance to the seam. This gives $v_i\le2K'r^{-D_i}$. Applying the same argument to the face gives difference at most $2K'r^{-p/2}$ in its mean. Integrating the coupling derivative of twice the short log partition minus the long one costs $O(pn^3 r^{-p/2})$, since all scalar estimates hold from zero up to $b$ and the zero-coupling partitions equal one.

Finally restore all temporal products. For each such cycle put two markers at antipodes, keep every other prescription fixed and vary the markers on paths to $a,a^{-1}$ of speed at most $\pi$. The log integral depends only on the class of their product. Its mixed derivative is a covariance of two local scores on disjoint integrated terms, bounded by $C q_0^{-p}$ by (6) after reducing $q_0$ in advance. Integrating the parameter rectangle gives twice the difference of the values at identity and at $a$, since $a^{-1}$ and $a$ are conjugate. The cost for all cycles is $O(n^3q_0^{-p})$ uniformly before spatial averaging. This bound survives exponentiating, integrating and taking logs, and likewise for $2p$. The ordinary ratio $Z_p^2/Z_{2p}$ cancels the same Perron power on both sides, proving (1) with $c=(\log r)/2$. No eigenvalue of a fixed-holonomy integral was substituted for the original one.

### Two actual time caps on a finite circle

Use any even circle of length $B>2t$, raw spatial rows $C_t$ at times $-t,t$, all raw links of the central segment $X$ from row $-l$ through row $l$, $l\ge1$, and $k=t-l\ge64$. A list $M$ and a test $W$ may be any joint postprocessing of $X$ with randomness independent of the field, including the whole Gaussian seam mask and all retained readings. Then
$$
 I(W;C_t\mid M)\le I(X;C_t)\le 2G_k-G_B
 \le Ck n^3 e^{-ck}.                                                   \tag{8}
$$
For the last bound take the largest even integer at most $k$. For the first, the chain rule charges $I(M;C_t)$ only once and discards it. For the second, in the normalized transfer ring dominate each of the two unobserved arcs by $R^k(x,y)\le b_k(x)b_k(y)$ with $b_k(x)=\sqrt{R^k(x,x)}$, by positive operator Cauchy. The resulting product comparison on the central and outside segments has unnormalized mass
$\langle b_k,R^{2l}b_k\rangle\langle b_k,R^{B-2t}b_k\rangle\le e^{2G_k}$.
The true mass was $e^{G_B}$. Divergence to the normalized product bounds the information. The raw central segment can be included because its endpoint-conditional distribution is unchanged. This applies after arbitrarily many earlier omissions at these couplings. An arbitrary symbol in the infinite-volume relative tail need not be such a finite postprocessing with a uniform approximation error in the relevant entropy rate.

### Repeating the cut before passing to the infinite law

The fixed-height estimate below uses only the normalized thermal trace and a prism comparison. For the relative-tail limit, [CP103 (1)–(3)](caps103.md) obtains a sharper bound by retaining the information of a single row. At **any** fixed $\beta>0$ let $\mu$ be a translation-invariant infinite Wilson Gibbs law as in [RT102](tail102.md). Use even $k\ge64$, $l\ge1$, $t=l+k$, $C_t$ now the two entire rows, $Y_q$ the entire masked seam. Let $W$ be a finite symbol of $Y_q$ and the raw central segment from $-l$ to $l$, with $W_Q$ its spatial translates. Write $g_k=\limsup_{n\to\infty,\ n\text{ even}} G_k/n^3$. Then
$$
 \lim_{L\to\infty}\frac{I(W_{Q_L};C_t\mid Y_q)}{L^3}\le 2g_k,
 \qquad H_*(q)\le 2\lim_{k\to\infty,\ k\text{ even}} g_k .             \tag{9}
$$
The first limit exists by taking the difference of two finite-symbol entropy rates. The second assertion uses RT102 (4). In particular (1) gives zero for all the relative tail rates on the indicated coupling interval.

Indeed take $m\ge2$ copies of this geometry at spacing $2t$ **on the same field**, in a prism of even spatial side $n$ and temporal length $P=2mt$. The relative entropy of its positive links based there with respect to the periodic Wilson law is at most $C\beta(Pn^2+n^3)$. Condition on the exterior and compare densities on the same product Haar space. Only plaquettes crossing the prism boundary or replaced by a wrap differ, each of bounded log oscillation. Average by convexity. Place the central segments and the midpoint caps strictly inside the temporal range or at an endpoint row, with the first and last cap identified on the torus. Use all spatial links based in the cube, including the wrap positions.

Marginalize to the $m$ central segments and $m$ single cap rows, then replace the $2m$ half-gap kernels by the bound in (8) in the reference law. The normalized product comparison $Q$ has one factor per segment and per cap. The pointwise log ratio of the periodic marginal to $Q$ is at most $2mG_k-G_P$, since each factor before normalization has mass at most $e^{G_k}$. Thus the divergence of the prism marginal to $Q$ is at most
$$
 C\beta(Pn^2+n^3)+2mG_k-G_P .
$$
By the chain rule, conditioning first on the list of caps, this dominates the sum over central segments of their individual informations with **all** caps. Indeed relative entropy to a product dominates the sum of the individual relative entropies, also after conditioning. The unused divergence of the cap list to its own product is nonnegative. For each segment with both actual adjacent caps in the prism keep just those two. There are at least $m-1$ such segments. By stationarity this gives the same bound divided by $m-1$ on the information of one spatial cube of the central segment with the same cube of its two caps. No stationary temporal identification was imposed on the true field.

For precision on conditioning, first take a finite-window rule for $W$. On a cube trimmed by the fixed window radius, both its list of symbols and all mask readings with raw support in the cube form a common postprocessing of the central segment there. The joint randomization is independent of both caps given the segment. The conditional information with the restricted caps is bounded by the just obtained unconditioned upper by the chain rule. Upon dividing by $n^3$ the conditional entropy rates for these trimmed lists are the same as with the complete conditioning arrays. For each of the two entropies the full list gives a lower bound. For an upper tile by fixed smaller cubes, keep only the conditioning entries in a fixed enlargement of each, and pay the finite alphabet cost on the fringe. Send $n$ to infinity, the enlargement radius to infinity by martingale convergence, then the smaller side to infinity by subadditivity. Taking $m\to\infty$ last gives $2g_k$. Finite-window approximation in error probability extends this to $W$ as stated, since the entropy error per site is at most the sum of the two one-symbol conditional entropies between the symbols.

Finally approximate any finite relative-tail symbol in RT102 by one on a fixed central segment and $Y_q$, with arbitrarily small one-symbol entropy error. Keep that segment fixed as $k\to\infty$. By RT102 (4) its original entropy rate given $Y_q$ is recovered as the limiting conditional information with the two caps. This proves (9) without exchanging a decreasing intersection and the observation sigma field. At general coupling the residual on the right remains open.

## 5. Checks and scope

The calculation at $b=.425$ uses the correlated radii of an integrated term even though each pair comparison must hold under arbitrary boundary values. Treating distinct indirect occurrences as independent low-radius experiments breaks that saving. The independent clocks in §3 are a proof of a covariance inequality. For a direct numerical covariance test at fixed pins draw two independent configurations from the same prescribed law. Half the product of the two differences of real $f,g$ has mean their covariance and absolute bound $2\|f\|_\infty\|g\|_\infty$. With $m$ independent pairs the variance is at most $4\|f\|_\infty^2\|g\|_\infty^2/m$. A repeated identical configuration gives zero. This bound is additive and exact draws are an input. Independent repeated clocks started from one shared configuration are not two stationary draws. At period $p$, rejection from product Haar on the unintegrated links costs at most $\exp(12\beta pn^3)$ proposals in expectation by the total action range, also with arbitrary fixed link values. Thus the proof supplies no cheap relative estimator at late time.

The noncontracting private-link configurations of OD57 §5 concern worst-case chord coefficients. The estimate (5) itself cannot be continued indiscriminately. Even its direct-plus-indirect formula at $z=0$ charges $60 b^2 v U(b^2)$ before other maxima, already greater than one at $.6$. The small-tilt estimates also need their hypotheses. Failure of these bounds leaves actual large-coupling correlations undecided.

A centered line of physical energy $E$ has normalized return $e^{-ajE}$ after every wait and contributes $\log(1+e^{-apE})$ to log heat in a two-state model. Constant $E>0$ gives strict loss at fixed physical increment, whereas $E=L^{-2}$ gives limiting return one and still passes a bounded-log-heat test at $ap\sim C_*\log L$. The zero-mode-removed massless Bose gas has order $(L/\log L)^3$ modes of bounded energy times period there, violating [GA30 (5)](activation30.md). In (1) fixed small bare coupling would suppress every finite-energy centered signal on taking $a\to0$ with the indicated norm passage. A nontrivial matched construction requires a different regime. The problem of suppressing the conditional cap information of [RT102 (4)](tail102.md) at arbitrary coupling remains separate.

## 6. Source checks and limits of the analogy

* Rechecked [OD57](outside57.md), [PE56](period56.md), [HC72](cycles72.md), [TG102](theta102.md), [RT102](tail102.md) and the [earlier arithmetic reading](reading-alpoge.md). For the line construction see Deep Bhattacharjee, Ushashi Bhattacharya, James Montgomery Lockwood and Tristan Romanov [v7, pp. 1–2 and Lemma 9, p. 8](https://hexagonmath.org/pdf/2610.00341v7#page=8). Use their conventional $\beta_W$. The parity checks here are explicit. For the projection expansion compare Xiaoyu Chen and Kuikui Liu, [Lemma 3.1, Corollary 3.2 and proof of Theorem 1.2, pp. 6–7](https://arxiv.org/pdf/2609.19514#page=6). They pass to a global pair bound. In (2) the directed costs can instead depend on every value off the pair. Default-branch searches for conditional cap entropy and Wilson transfer entropy gave no results. The open Dobrushin PR search included [10133](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10133). No priority inference.
* Levent Alpöge with Claude, [original note](https://alpo.ge/remark.pdf#page=4), pp. 1, 3 n. 4 and 4 items 8–10, 12, 14–16. The timeline associates $m$ lifts between definite unitary groups with multiplicity at $m\asymp\sqrt X$, and separately discusses norms, divisibility, a character-independent period and averaging. In the [November mirror][nov] the conditional valuation proof in Formalism/SharpRestriction/GrowthBounds/MultisetValuation/YEPEComm.lean 131–185 splits a duplicate-free list by a stage-dependent predicate, commutes the complementary operators onto the previous input and accounts for a negative prime power through the intertwining hypothesis. This induction assumes integrality preservation.
* In that mirror under Development/AbelianVarietyTheory/Proofs, TwistedOperators/BesselPeriodAscentOfTowerRungs.lean 15–40 starts with the bottom rung, alternates the two nonvanishing implications, and uses even length at least two to transfer the last witness. In DecoratedLatticeProofs, IteratedThetaUnfoldingOfDoubleStepLastTwoSteps.lean 27–43 uses the terminal law after moving a right translate into a lift. The general step passes the new test function and the remaining regularity hypotheses to induction. SeesawTransportRelationsOfFamilyLaws.lean 25–37 assumes rapid decay, Harish-Chandra modules and family laws. The common object can be seen concretely in SeeSawDoubleStepLinearRelationsPeriods.lean 82–90, 124–149. The double-lift relation supplies one finitely supported coefficient list, then the proof exchanges the two finite sums and uses vanishing at every shifted argument. MainXOfStepXLastX.lean 16–41, 52–79, 87–114 accumulates $c_V c_K c_K$ per pair on one side and two $c_I$ factors on the other, applying the last-step relation separately. These are weighted transports of linear relations under hypotheses. The inspected passages alone do not prove equality of all unweighted periods.
* Separately, Levent Alpöge, an anonymous collaborator and Claude, [December distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's project-zeros verification report, ERH target](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). In the [December mirror][dec], M29208.lean 17–39 distinguishes normalized nonnegative shares, arbitrary finite prime sets and a displaced comparison. M56340 18–35 uses five inputs for the error $C\ell^{2c+8}/m$. M62381 21–47, 101–133 uses a further scale input and $m=\lceil\sqrt x\rceil$. The chosen displaced argument lies between $q(m^2-6m)$ and $q(m^2-4m)$, inside $[qx(1-x^{-\delta}),qx]$. The logarithm is absorbed using $\delta<1/2$. M98999 46–129 separately budgets a tail of $12\log(4)X/Z$ and displacement of $12\log(4)(X-x')/x'$, $X=qx$. M13249 24–36 composes the inputs and passes through this change of cutoff. No independent byte comparison to either archive or Lean replay.
* The transferred idea is to preserve **one common input** while summing many unequal costs. In (2)–(5) the common object is an exterior-dependent quadratic form, and the count of repeated coordinates is literal incidence multiplicity. In (7) marker independence is justified by a gauge substitution under one partition integral. Arithmetic divisibility and any assertion on zeta functions play no role in either bound.

[nov]: https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src
[dec]: https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P
