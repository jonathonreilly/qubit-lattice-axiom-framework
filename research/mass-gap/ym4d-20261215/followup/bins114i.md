# BT114i. Arbitrarily rare action bins across a physical buffer

20 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working argument using [TL114i (1)–(3),(7)](tilt114i.md) f86188426, [AT114i §§2–3](action114i.md) f3cb9785f and [LR114i (1), §2](likelihood114i.md) 86a5664b4. Independent check open. Compare [NC20](matching20.md) on bounded continuous readouts assuming torus susceptibility saturation. Here both the size of a bin and the action values on it can vary without a cap.

## 1. Claims

In the stationary infinite-lattice Wilson SU(2) setup of TL114i let $\beta,n\to\infty$ with **no relation**, $V=n^4$. Take the centered action vector $X=S/\sqrt V$ there from a fixed finite list $f$ of real compactly supported smooth profiles. One can also use a finite rectangular partition with Lipschitz pieces, taking the whole vector at an interface from the closure of an adjacent piece including the zero piece outside. Remove linear dependencies in $L^2$, which also hold on the mesh under this convention. Write $d\ge1$ for the remaining dimension. Let $X'$ be the reflected copy, with the records separated in time by at least $b n$ empty steps, $b>0$. Use identical mesh lists after reflection, including the unit cell shift. The records have diameter at most $A n$ for fixed $A$.

For any fixed $1<p<\infty$ use first a sufficiently large fixed gap $T n$ (or larger), rounding up. Let $P$ be the joint law of $X,X'$ and $Q$ the product of their actual marginals, $Z=dP/dQ$. Then
$$
 \begin{array}{ll}
   V^{-1}\log\|Z\|_{L^p(Q)}\longrightarrow0
                                     &\text{at every running},\\
   \|Z-1\|_{L^p(Q)}\longrightarrow0   &\text{off }E_0 .
 \end{array}                                                        \tag{1}
$$
The exceptional set is the same one of finite logarithmic measure in TL114i. In particular for **any** fixed $b>0$ and every Borel $g=g_{\beta,n}$ with $E|g(X)|^2\le1$, the centered reflected return tends to zero uniformly in the following cases.

* Off $E_0$ on all such readings.
* At every running on readings supported where $|X|\ge\delta\sqrt V$, or supported on any event of $X$ with probability $\le e^{-\delta V}$, for any fixed $\delta>0$.

Thus off $E_0$ even the maximal correlation of this action record across the buffer tends to zero. At all couplings an arbitrarily thin bin inside a macroscopic deviation cannot restore the signal. The claims concern a fixed list, not all link functions. Centering and any deterministic rescaling of the coordinates can be undone by Borel readout. There is no raw amplitude hypothesis beyond the second norm.

## 2. Upper density after a real tilt

Write $y=X/\sqrt V$. Use the functions
$$
 K(t)=c\int[-t\cdot f-\log(1-t\cdot f)],\qquad
 I(y)=\sup_{\sup t\cdot f<1}(t\cdot y-K(t)),\qquad c=9/2.
$$
The supremum constraint on the profile is essential supremum, identical here to supremum. For a pair the functions add. Let $H=K''(0)=c\int ff^T>0$. Near zero the inverse function theorem gives $t=t(y)$ with $K'(t)=y$, so
$$
                I(y)=\tfrac12 y^T H^{-1}y+O(|y|^3).
$$
This tilt is optimal by convexity. In particular $I$ is strictly positive away from zero, with a positive lower bound outside every neighborhood of zero by testing small tilts.

Choose $d$ disjoint small open balls in the interiors of the continuity pieces on which the profile vectors are near a basis, using continuity there and linear independence. Select the stride-four links of AT114i in these balls, all in one orientation, at least $\gamma V$ per ball. Condition off them. Using AT114i notation $a=\sum_{j=1}^6 s_j$ for the unit staples of each link, let $\mathcal B$ be the event that in each ball at least half have $|a|\ge3$. It is determined by the unselected links. Use $\mathcal B'$ on the copy. The complement has probability at most $\exp(-c_1\beta V)$ in the untilted law by AT114i (4). Write $h(x)$ and $j(x,x')$ for the **unnormalized** densities restricted respectively to $\mathcal B$ and $\mathcal B\cap\mathcal B'$ in $X$ coordinates.

Under any tilt $\exp(t\cdot S)$ divided by its expectation, with parameters in a compact subset of the open domain, the corresponding good densities are continuous and bounded by a uniform constant. This includes separate tilts of the pair. Indeed at a chosen link the new staple vector in the conditional exponent is
$$
               a_t=(1-t\cdot f(z/n))a+O(1/n),
$$
where $z$ is the link base. For a unit Fourier direction $u$, the measured staple vector is $(u\cdot f(z/n))a+O(1/n)$. In one ball this scalar coefficient is bounded away from zero by the basis property. There $|a_t|$ and the absolute longitudinal projection of the measured vector along $a_t$ are bounded above and below on the good links. For a pair use the copy with larger Fourier component. The proof of AT114i (2)–(5) works with these fixed bounds in place of $3,6$, and gives an integrable majorant $(1+c_2|\xi|^2/V)^{-c_3 V}$ for the good characteristic function. Thus inversion gives the assertion, and off $E_0$ at zero tilt it gives uniform convergence of the good densities to the Gaussian and its product by TL114i (2) and the negligible complement.

For a single record, with $h_t$ the tilted good density,
$$
          h(x)=\exp\{V[M(t)-t\cdot y]\}h_t(x),\qquad y=x/\sqrt V.     \tag{2}
$$
Use continuous versions, so (2) holds everywhere. For the joint density use the **joint** log moment. This gives upper bounds without ever dividing a rare probability by a total variation error. The lower bounds need more work. In particular a maximizing positive tilt can reach the edge of the domain without prescribing an arbitrarily large mean.

## 3. Releasing independent uniform components

We give a density lower bound for the tilted law. Allow also a further type of tilt with exponent
$$
             T_w=\sum_z w(z/n)(\beta H_z-e)
$$
for a fixed piecewise constant $w$ on finitely many rectangles with $\sup w<1$, zero outside a fixed enclosing box. In either type the expected total scaled energy in that box with a margin is $O(V)$ by TL114i §3. Use only a single record here.

With probability at least $3/4$ under the tilt, in each of the $d$ balls at least half the selected links have
$$
                         \beta(6-|a|)\le C_1 .                       \tag{3}
$$
Indeed each failure costs more than $C_1$ in the disjoint incident face lists. Increase $C_1$ and use Markov. This good choice depends only on unselected links. It implies $\mathcal B$. On (3) all staples are within $O(\beta^{-1/2})$ of $a/|a|$ by summing squared distances. Group a fixed positive fraction of the chosen links into disjoint $d$-tuples, one from each ball, by a deterministic order on the eligible sites. Distinct tuples are independent given the unselected links.

For each tuple its contribution to $S$, up to a conditional translation, has a uniform component of fixed weight $\alpha>0$ on an axis-parallel cube $[-r,r]^d$, $r>0$. Moreover this component can be sampled with all incident scaled costs bounded by a constant. Here is a direct construction. At each link write $U=\exp(z/\sqrt\beta)a/|a|$ with $z\in\mathbb R^3$ in imaginary quaternion coordinates. The tilted density in $z$ is bounded below on any fixed bounded box. All six cost coefficients there are in a fixed compact subinterval of $(0,\infty)$. Before normalization the integral against Haar is at most $C\beta^{-3/2}$ since the energy is at least a positive multiple of $\beta(6-U\cdot a)$. On the box the energy is bounded and the chart Jacobian is comparable to $\beta^{-3/2}$. These bounds also hold for the step tilt even across its interfaces.

Subtract the value at $z=0$ in the link contribution to $S$. It equals, in $C^1$ on a fixed box,
$$
           f(z_{\rm base}/n)|a|\, |z|^2/2+O(1/n+1/\beta).
$$
For constant face weights this follows by the cosine expansion. For their $O(1/n)$ variations, each scaled face cost and its first derivative are bounded there by (3). Vary the first coordinate of each of the $d$ chart vectors near 1, keeping the others near zero. The Jacobian in the first coordinates is uniformly close on a sufficiently small box to an invertible basis matrix with columns $|a_i| f_i^{\rm base}$, where $f_i^{\rm base}$ is the full profile vector at the $i$-th chosen base. Its inverse is uniformly bounded. Hence the images contain a common translated cube for every choice of the other coordinates in a smaller box. Explicitly multiply the map by the inverse matrix, keep derivative error below $1/4$ and center displacement below one quarter of the box radius. The fixed point iteration for a target in the inner quarter then stays in the box and contracts. The Jacobian is bounded above, so integrating the other coordinates gives a fixed positive density lower bound from this restricted sublaw. Split off a constant density there, retaining its conditional chart distribution. This proves the uniform component assertion including its bounded costs.

Expose the independent success flags of this splitting. With probability bounded away from zero there are at least $\kappa V$ successes, since the conditional success count is binomial with mean at least $2\kappa V$ for small fixed $\kappa>0$. Leave $k=\lfloor\eta V\rfloor$ of them unexposed, $0<\eta<\kappa$, and expose everything else. On these histories $X$ has the form
$$
                     D+V^{-1/2}\sum_{l=1}^k U_l,                   \tag{4}
$$
where the $U_l$ are independent uniform vectors on $[-r,r]^d$, and the known translations are in $D$. Changing these hidden variables and their conditional lifts changes $T_w$ by at most $C k$. The centered sum in (4) is tight. Its density is bounded below by
$$
                  c_\eta\exp(-C_\eta |z|^2)
                  \quad\text{for } |z|\le c_\eta\sqrt V .          \tag{5}
$$
For each coordinate tilt a uniform interval by a real exponential so the new mean is $z_i\sqrt V/k$. For sufficiently small $c_\eta$ the parameters stay in a fixed compact neighborhood of zero with variance bounded below, and undoing the tilt at the desired sum costs at most $\exp(C_\eta z_i^2)$ by Taylor's theorem. The centered tilted sum divided by $\sqrt k$ has density bounded below at zero uniformly for large $k$. To see this, along any converging parameters its characteristic function converges to that of the corresponding nondegenerate Gaussian by Taylor expansion. The one-variable factors have modulus at most $1-c t^2$ near zero, strictly below one on compact annuli by positive interval density, and at most $C/|t|$ at infinity by direct integration. As in AT114i (5) these give an integrable majorant after scaling and taking powers. Invert and take the product to prove (5).

## 4. Lower bound away from the center, including tilts at the edge

Let $\Omega$ be the interior of the closed cone generated by the essential range of $f$, translated by $-c\int f$. It contains zero. Every finite sublevel of $I$ is compact in $\Omega$. Indeed small positive and negative coordinate tilts bound its radius, and it is closed by the supremum formula. For $y$ on or outside the boundary use a nonzero separating $v$ with $v\cdot f\le0$, $v\cdot(y+c\int f)\ge0$. Then $I(y)=\infty$ by testing $t=sv$, $s\to\infty$, since $v\cdot f<0$ on a set of positive measure. This strictness for every supporting normal also gives the assertion at zero.

For $y\in\Omega$ and any $\epsilon>0$ there is a positive rectangular step function $a$ on a fixed box containing the support, bounded above and below by positive constants depending on $y,\epsilon$, with
$$
       \int f(a-c)=y,\qquad
       J(a)=\int [a-c-c\log(a/c)]\le I(y)+\epsilon .                 \tag{6}
$$
To verify exact feasibility and the cost, take the infimum of $J$ at each feasible vector over such step functions, with infinity for the empty infimum. This function is convex by common refinement. Its domain has closure the stated translated cone by approximating positive combinations of essential values using small rectangles in the continuity pieces and a positive baseline tending to zero. Conversely integrals lie in the closed cone before translation. Every interior point lies in the domain by taking a surrounding simplex with vertices from the dense feasible set. The infimum function is finite continuous there and has a supporting affine minorant at each such point by finite-dimensional convex separation. Its conjugate at $t$ equals $K(t)$ for $\sup t\cdot f<1$ by scalar maximization at $a=c/(1-t\cdot f)$ and rectangular approximation. For $\sup t\cdot f>1$ it is infinite by increasing $a$ on a small rectangle. At equality the conjugate equals its radial limit from within by convexity and lower semicontinuity, also when infinite. The affine support therefore gives precisely $I$ at each interior point, proving (6) and continuity of $I$ there.

Fix any sequence $x/\sqrt V\to y\in\Omega$ and use $w=1-c/a$ from (6), zero outside the box. Under this tilt, by TL114i (1) for the combined list, in probability
$$
       S/V\to y,\qquad T_w/V\to \int w(a-c).
$$
Indeed apply exponential Markov to a small fixed change in each parameter in either direction and use differentiability of the limiting log moment at this interior tilt. Also $V^{-1}\log E e^{T_w}\to c\int\ell(w)$. Undoing the tilt at these typical values costs $J(a)$ per unit volume, since $\int w(a-c)-c\int\ell(w)=J(a)$.

Use (4), taking $\eta$ so small that the possible change in $T_w/V$ is below $\epsilon$. With probability bounded below over exposed histories one has $|D-x|=o(\sqrt V)$ and **all** hidden realizations except null sets have $T_w/V\le\int w(a-c)+2\epsilon$. Indeed on the positive probability success event the released sum is tight, the two convergence statements fail only with vanishing probability at suitably slowly decreasing tolerances, and any history admitting a typical lift has the asserted upper bound by the bounded change. This argument only discards histories, leaving the full uniform cube law on the retained histories for the lower estimate. By (5) the density price at $x$ is $\exp[-o(V)]$. These histories lie in $\mathcal B$. Thus
$$
                \liminf V^{-1}\log h(x)\ge -I(y).                   \tag{7}
$$
Take $\epsilon$ to zero after the limits. For precision, the density lower bound from the mixture is an almost-everywhere inequality against a continuous subdensity obtained by averaging the translated sum densities with the constant lower weight on the retained histories. Continuity of $h$ gives the inequality also at the target point. By taking convergent subsequences (7) is uniform on compact subsets in the form $\log h(x)\ge -V I(x/\sqrt V)-o(V)$. The reverse bound and its joint version follow by (2) and TL114i (1), testing any fixed tilt then taking the supremum along the convergent subsequence.

## 5. The intermediate range off the exceptional set

Assume now $\beta\notin E_0$. For $|x|\to\infty$, $y=x/\sqrt V\to0$, take $t=t(y)$ from §2, so $|t|\asymp |y|$. Under this tilt
$$
                       |X-x|=o_{\rm prob}(|x|).
$$
Indeed for a coordinate displacement threshold $\delta |y|$ in $S/V$, change the tilt by $\pm h |y|$ in that coordinate. The log Chernoff bound divided by $V$ is at most $(-h\delta+C h^2+o(1))|y|^2$ by TL114i (2) and $K'(t)=y$. Choose small fixed $h>0$ and use $V|y|^2\to\infty$. Thus in (4) a set of histories of probability bounded below has $|D-x|=o(|x|)$. Here any fixed sufficiently small $\eta$ works and no step-tilt slack is needed. By (5), $h_t(x)\ge\exp[-o(|x|^2)]$. Equation (2) now gives
$$
                  \log h(x)\ge -V I(y)-o(|x|^2).                  \tag{8}
$$
For joint upper bounds use (2) on the pair with both small optimal tilts. The error is $o(|x|^2+|x'|^2)+O(1)$, including when just one argument grows. For bounded $x$, $h(x)$ tends uniformly on compact sets to the strictly positive Gaussian density by §2.

## 6. Integrating the likelihood, including singular exceptions

Fix $p>1$ and use LR114i (1) with $2p$, taking $T$ sufficiently large to separate a containing cube from the reflected record. This gives $\|Z\|_{2p}\le e^{C_p V}$. For any removed sublaw of $P$ of mass at most $e^{-B V}$ its density relative to $Q$ is bounded by $Z$, so interpolation of first and $2p$ norms gives exponentially small $p$ norm for sufficiently large fixed $B$. Remove bad links in either record and the event that either scaled argument $x/\sqrt V$ is outside a sufficiently large compact $K_0\subset\Omega$ containing a neighborhood of zero. The first removal uses the $\exp(-c_1\beta V)$ estimate. The second can have any prescribed $B$ by choosing $K_0$ to contain the sublevel $I\le 2B+2$ in its interior. Outside a large ball use fixed signed coordinate tilts. On the remaining closed bounded complement use a finite cover by tilts for which the rate exceeds $B+1$, and TL114i (1).

For the rest, the $p$-th power of the likelihood norm is at most the integral on this pair of compact scaled ranges of
$$
                  \frac{j(x,x')^p}{[h(x)h(x')]^{p-1}} .            \tag{9}
$$
Indeed the actual marginal dominates $h(x)\,dx$, so this remains valid even with a singular additional part. By §4 the integrand is at most $\exp[-V(I(y)+I(y'))+o(V)]$. The volume is polynomial in $V$. This proves the first assertion of (1) by the triangle inequality and $\int Z\,dQ=1$.

Off $E_0$ the integrand extended by zero is bounded by $C\exp[-c_4(|x|^2+|x'|^2)]$ eventually. For a violating sequence with unbounded norm pass to convergent scaled arguments. If either limit is nonzero use §4 and the strictly positive lower bound of $I(y)/|y|^2$ on the compact range away from zero, with its positive quadratic limit bound near zero. If both tend to zero use (8) for diverging arguments, the compact Gaussian estimate for bounded ones and the joint upper of §5. In both cases the negative rate has coefficient one after the $p$ and $p-1$ powers. Bounded arguments are covered by the same Gaussian convergence. The integral tends to one by dominated convergence and §2. Hence $\|Z\|_p\to1$. For $p\ge2$ this implies $\|Z-1\|_p\to0$ by $s^p-1-p(s-1)\ge c_p|s-1|^p$ for $s\ge0$. For smaller $p$ use the result at two, enlarging $T$ as needed.

Finally at $p=2$ the second assertion of (1) bounds every centered unit return at the distant separation. At arbitrary couplings use $p=4$ in the first assertion on an event of mass $a\le e^{-\delta V}$. A unit reading supported there has $4/3$ norm at most $a^{1/4}$, giving uncentered absolute pairing at most $\exp(o(V))a^{1/2}$. Centering can only decrease reflected squared norm. The macroscopic tail has exponentially small mass by small fixed tilts and (1) of TL114i. Interpolate the centered positive transfer moments from the distant gap to $bn$ as in LR114i §2 using the raw norm bound at zero. Cauchy in the reflected form gives the same centered conclusion for different unit readings in the two copies. This finishes the claims.

At a general running this leaves probabilities with $-\log a=o(V)$ and action values $|X|=o(\sqrt V)$. Even a single exceptional sequence could matter. Also the constants and the dimension in this proof do not control all cells individually or the full record in the proposed last crossing.
