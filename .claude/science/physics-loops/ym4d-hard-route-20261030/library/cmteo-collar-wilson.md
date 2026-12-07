# Wilson cut response on ordinary tori

FINISH row 2327. Source revision `fe38089572661b2d8d81e32b7c598359ccea4776`. Take physical side $r=8$, lattice side $D=8d_N$, and the common target coupling $\beta=C.\mathrm{path}.\mathrm{beta}\ N\ p\ N$ for every shape. In the defining representation choose one witness $C$ of the October construction with penalty one. Start with the full order in mesh and period, choose one returned refinement, and keep both $C$ and that refinement fixed. Write $P=\mathrm{period}(p)$ for a period in that order. The requested order is arbitrarily fine jointly good meshes at fixed refined period, for cofinally many such periods.

## Rejection criteria recorded before the controls

* Reject a normalization or a trial if it changes the four Haar corner integrals, the zero-coupling fold, the slow two-state fold, or the effect of a factor per connected component.
* Count a partial payment only for an identified part of the response between cuts at positive physical separation, with its dependence on all placements and the coupling stated. A one-link fluctuation by itself supplies no such payment.
* Accept the entrance only with an upper bound on the full signed defect or a sufficient upper bound on the residual norms in the tilted joint law. A scalar comparison, a fit, or a statement about the first pinned push supplies no Wilson bound. Failure of a trial at this side leaves the existential entrance open.

**PROVED (partial result).** With the cuts a physical distance $r/2$ apart, (11) pays the part of their signed covariance visible on a boundary graph containing winding loops in every direction. Its cost is smaller than any power of the mesh. Equation (14) also pays the fast part of an explicit multilayer trial. The remaining expectation (17) involves the two conditional cut means in their joint four-slice boundary law. The estimate obtained for that expectation does not deliver $1/100$.

## The four corners and the two collar boundaries

**CITED (inputs).** The October running law gives a positive limiting slope for $\beta/\log d_N$, and $d_N\to\infty$. The partial upper bounds use only $\beta\ge0$ and $\beta=O(\log D)$ on the fine tail. The running bound applies with its level index equal to $N$, uniformly in the period index $p$. All rectangles at that $(N,p)$ use this same number. One may take the cofinal tail $P\ge 2r$. All four shape estimates below hold jointly on the same fine tail. [Defining representation, lines 7–17](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/ConcreteSU2.lean#L7-L17), [construction and refinement, lines 13–24](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/Construction.lean#L13-L24), [October Wilson energy, probability Haar and mesh, lines 18–51](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/PublicWilson.lean#L18-L51), [bare endpoint, lines 29–41](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Source/Construction.lean#L29-L41), [uniform running on the log mesh, lines 12–36](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Pert/Asymptotics/RawAxis.lean#L12-L36). The distinction between constructions and the limit order are checked in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-checkthermalport-opus.md`, lines 22–39, 108–116 and 172–183.

**PROVED (ordinary tori).** With $u(g)=\operatorname{ReTr}(g)/2$, use

$$
 Z(B)=\int\prod_{p\subset B}e^{-\beta(1-u(U_p))}\prod_{\ell\subset B}d_{\rm Haar}U_\ell .
$$

There is one oriented representative per geometric plaquette, probability Haar on every positive link, and periodic boundary conditions. $W_{00}$ is the product of the two straight-copy integrands. Write $F_j=\log Z(B_j)$, $V_j=2^jD^3$ for the spatial slice volume, and $M_j=3V_j$ for its positive bonds. Suppress $j$ in an expectation. Take cuts at the steps $u_0=0,u_1=D/2$. Store every link at its departing vertex and sheet. For $e=(x,y=x+\hat k)$ let $X_e^b,C_e^b$ be spatial links at $u,u+1$, and $H_x^b,H_y^b$ the departing time links. With arrival permutation $\pi$ the plaquette in one orientation is

$$
 H_x^b C_e^{\pi(b)}(H_y^b)^{-1}(X_e^b)^{-1}.
$$

Cyclicity of the real half trace and $\operatorname{Re}(g^{-1}h)=g\cdot h$ for unit quaternions give $B_e^b\cdot C_e^{\pi(b)}$, where $B_e^b=(H_x^b)^{-1}X_e^bH_y^b$. The time link $H_x^b$ is the same variable for all incident bonds. The log change, summed over the two departing sheets, is

$$
 j_{u,e}=-\beta(B_e^0-B_e^1)\cdot(C_e^0-C_e^1),\qquad
 J_i=\sum_{e} j_{u_i,e},\quad |J_i|\le4\beta M_j.                 \tag{1}
$$

The interpolation weights of the four half traces are $1-s,s,s,1-s$ at the first cut and likewise with $t$ at the second. The constant per two plaquettes is $-2\beta$ throughout.

Let $Z_{st}$ integrate $W_{00}\exp(sJ_0+tJ_1)$ against product probability Haar, with the time links present. A sheet relabeling $b\mapsto b\oplus d_v$ at time $v$ changes a wiring bit by $d_v\oplus d_{v+1}$. Taking $d_v=1$ on the strip $1,\ldots,D/2$ toggles both cuts and permutes the stored variables. Traversing time with odd parity closes only after $2D$ steps and visits each sheet once. In the order $00,10,01,11$, the integrals are $e^{2F_j},e^{F_{j+1}},e^{F_{j+1}},e^{2F_j}$. This counts every spatial and temporal plaquette once, with no gauge fixing or sector projection. Bounded scores justify differentiating twice under the finite integral. With $\mu=\mu_{st}$ its normalized law, and $A_j=2F_j-F_{j+1}$,

$$
 \partial_s\partial_t\log Z_{st}=\operatorname{Cov}_\mu(J_0,J_1),\qquad
 A_j=\tfrac12\int_{[0,1]^2}\operatorname{Cov}_\mu(J_0,J_1),\qquad
 \Phi_2=\sum_{j=0}^3 2^{3-j}A_j.                                  \tag{2}
$$

The last identity follows by collecting each $F_j$. Each ordered pair of transverse orientations and each displacement has $V_j$ placements. There are $M_j^2$ ordered pairs altogether, including coincident transverse positions. This rederives `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-signedseams-astra62.md`, lines 11–37.

**PROVED (what a collar update can remove).** Put $w=D/8$, using its tail $w\ge4$. A collar centered at the join $u+\tfrac12$ has half-width $w$. Put its two boundary slices at $l=u-w+2,\ h=u+w-1$ modulo $D$. Integrate the spatial links at $l<v<h$ and all time links on steps $l,\ldots,h-1$, both sheets, as its interior $I_i$. A plaquette reading an interior link uses only these links and spatial links at $l,h$. This leaves a buffer within the designated collar. Its cut is at physical distance $(w-3/2)a_N\to r/8$ from either boundary, and the cuts are at distance $r/2$. Write $\mathcal B$ for the spatial links on all four boundary slices, both sheets. Conditional on the exterior of the two interiors, their Boltzmann factors and Haar integrals factor. Each interior conditional reads only its own two boundary slices, so the same conditional independence holds given $\mathcal B$. For $f_i=J_i-\mu J_i$, put $m_i=E_\mu[f_i\mid\mathcal B]$. Thus

$$
 \operatorname{Cov}_\mu(J_0,J_1)=\langle m_0,m_1\rangle_\mu .       \tag{3}
$$

In particular the boundary law in (3) includes both collar partition functions and both intervening slabs. It depends on both tilts.

Let $P_e$ be the single-link conditional expectation. It is an orthogonal projection. For every $g$ independent of the value of link $e$ as a function of the configuration, $\langle(1-P_e)h,g\rangle_\mu=0$, since $P_eg=g$. The statement uses measurability, with no assumption of statistical independence. An update and its staples supported in one collar are therefore orthogonal to the original score and to every permitted update in the other. For the chosen interiors $e\in I_i$, set $c_i=\mu J_i$. The residuals have mean zero and

$$
 \langle R_0,R_1\rangle_\mu=\operatorname{Cov}_\mu(J_0,J_1),
 \qquad E[R_i\mid\mathcal B]=m_i,\qquad
 \|R_i\|_2^2=\|m_i\|_2^2+\|R_i-m_i\|_2^2.                        \tag{4}
$$

The tower argument also works for conditioning on the full exterior of $I_i$. In particular any real exterior $Y$ of positive finite variance gives $\|R_i\|_2^2\ge |\operatorname{Cov}(J_i,Y)|^2/\operatorname{Var}Y$. Cauchy–Schwarz in (2),(4) gives the product-of-norms test in the brief. If each integral of the product is at most $1/1000$, the full bound is $15/2000<1/100$.

## Explicit conditional updates and their cost

**PROVED (one link).** For each plaquette occurrence of $q=U_e$, cyclically write its half trace as $\operatorname{Re}(q^\sigma A)$, $\sigma\in\{+1,-1\}$, where $A$ is the ordered product of the other three factors starting immediately after $q^\sigma$. Its vector is $\bar A$ for positive traversal and $A$ for negative traversal. If $\alpha$ is the corresponding ordinary or fractional coefficient, the staple is $v_e=\beta\sum\alpha\,(\bar A\text{ or }A)$. The six geometric incidences have total coefficient six even at a join. The two choices split a departing incidence by a row of the wiring matrix and an arriving spatial incidence by a column. The matrix has both sums equal to one. There are no repeated links in a plaquette at these sizes. In particular $|v_e|\le6\beta$, also for a time link.

Given the rest, $q$ has Haar density proportional to $e^{v_e\cdot q}$. With $x=\cos\theta$, Haar has radial density $(2/\pi)\sin^2\theta\,d\theta$ on $[0,\pi]$. At $b=|v_e|>0$ the partition function is $2 I_1(b)/b$, as follows by integrating $e^{b\cos\theta}\sin^2\theta$ by parts. Differentiating its log, or differentiating the power series of $I_1(b)/b$, gives the conditional mean

$$
 Q(v_e)={I_2(b)\over I_1(b)}\,{v_e\over b},\qquad Q(0)=0.          \tag{5}
$$

For an explicit first trial use just the upper links of each cut. Put $h_{i,C_e^b}=(-1)^{b+1}\beta(B_e^0-B_e^1)\cdot C_e^b$, zero elsewhere. The two incident terms sum to (1). The residual is their sum with every $C_e^b$ replaced in its own term by $Q(v_{C_e^b})$, then centered. The neighboring staples are still random under $\mu$.

**PROVED (integrated scale of an upper bound).** At a straight join an upper-vertex center gauge flip on one sheet kills each wrong-sheet trace in expectation. The time links transform at their actual endpoints. This change of variables is trivial at the other join even when its wiring is fractional. At a fully crossed join use the gauge action for the crossed endpoints to kill the straight trace. Hence the absolute expectation of $J_i$ at either endpoint of its own tilt is at most $2\beta M_j$. The derivative of that expectation is $\operatorname{Var}_\mu J_i$. Integrating first in its own tilt yields

$$
 \int_{[0,1]^2}\|f_i\|_2^2\le4\beta M_j,\qquad
 \int_{[0,1]^2}\|f_0\|_2\|f_1\|_2\le4\beta M_j.                  \tag{6}
$$

This bound pays all placements before taking the square root. The directional scale is $O(\beta D^3)$, much smaller than the squared pointwise range. It still grows at fixed physical size.

## A part of the collective boundary response with a uniform price

**PROVED.** One can bound the projection of the *whole* $m_i$ onto a joint observation of all four boundary slices. The observed graph contains every fine bond in one spatial direction, families of thin rectangles at every transverse offset along that direction, and winding loops in all three directions. Arbitrary joint readings on both cuts and both sheets are allowed. The price below tends to zero faster than every inverse power of $D$. The argument uses the local noise of bare Wilson transports and does not give a rate for propagation of a general gauge-invariant observable.

On each boundary slice order the spatial axes $1,2,3$, of lengths $L_1,L_2,L_3$. Put $b=\lceil(\log(D+2))^3\rceil$ and use the tail $4\le b\le D$. Partition the $a$-th circle at $K_a=\lfloor L_a/b\rfloor$ sites into consecutive segments as equal in length as possible. Their lengths lie in $[b,2b]$, including the segment crossing the periodic origin. Observe

* all direction-1 bonds,
* direction-2 bonds on the division planes of axis 1,
* direction-3 bonds on the intersections of division planes of axes 1 and 2.

Let $\mathcal G_a$ retain the observations of directions $a,\ldots,3$, on all four slices of $\mathcal B$ on both sheets. Take $\mathcal G_4$ trivial and $\mathcal G=\mathcal G_1$. These are observations of the original links. For example, the graph supports every axial winding in direction 1, and distinct windings can be compared using observed transverse transports. It also contains the entire three-dimensional grid with the prescribed division sites.

**PROVED (conditional density of all segment products).** Fix $a$. On each observed direction-$a$ line select those links whose departing spatial site has even coordinate sum. All $L_k$ are even across the periodic seam. Two parallel sides of a spatial plaquette have opposite base parity. A temporal plaquette cannot have spatial links on two of the selected boundary slices, since those slices are nonadjacent. Hence no plaquette contains two selected links. Condition on all remaining links, calling their sigma algebra $\mathcal F_a$. This retains $J_0,J_1$ and $\mathcal G_{a+1}$. The selected links have independent conditional laws, each a translate of

$$
 h_z(g)\,dg={e^{z\operatorname{Re}g}\,dg\over\int e^{z\operatorname{Re}u}\,du},
 \qquad 0\le z\le B=6\beta .
$$

This is the Wilson step in the estimate. The conditional law follows from the actual plaquettes, with no change to the tilt or to the marginal of $\mathcal F_a$.

Convolution by any one of these translated laws on Haar-mean-zero $L^2(\mathrm{SU}(2))$ has norm at most

$$
 q={4\beta\over 1+4\beta}.                                        \tag{7}
$$

The class density $h_z$ acts by a scalar on each irreducible representation. For the symmetric power $\operatorname{Sym}^{n-1}(\mathbb C^2)$ the dimension is $n$ and summing its torus weights gives the character $\sin(n\theta)/\sin\theta$. These representations suffice for the norm estimate. The entries of the defining representation and their conjugates generate polynomials in the four real coordinates, uniformly dense on the unit sphere. The determinant form identifies the conjugate defining representation with the defining one. Tensoring $\operatorname{Sym}^{m}$ by the defining representation gives $\operatorname{Sym}^{m+1}$ and, for $m\ge1$, $\operatorname{Sym}^{m-1}$. Indeed symmetrization supplies the first summand, and contraction with the determinant form maps onto the second and annihilates the first. Their dimensions add to $2(m+1)$. Each symmetric power is irreducible since its distinct one-dimensional torus weights are linked by the raising and lowering operators on the monomials. The resulting matrix coefficients thus span a dense subspace for the self-adjoint central convolution. Integrating the character against the radial Haar law gives the unnormalized coefficient $(I_{n-1}-I_{n+1})/n=2I_n(z)/z$, using integration by parts on the angle integral. Thus the normalized multiplier is $I_n(z)/I_1(z)$. For $n\ge1$, $I_{n+1}/I_n$ is the mean of $x$ for density proportional to $e^{zx}(1-x^2)^{n-1/2}$ on $[-1,1]$. Indeed the integral is a constant times $I_n(z)/z^n$, by expanding the exponential and integrating the even powers, and its logarithmic derivative is the asserted ratio. This mean is in $[0,1)$. The largest nonconstant multiplier is therefore the $n=2$ multiplier $m=I_2/I_1$. Integrating the derivative of $e^{zx}(1-x^2)^{3/2}$ gives $3m=zE(1-x^2)\le2z(1-m)$. This bounds $m$ by $2B/(2B+3)=q$. At $z=0$ Haar annihilates the centered space. Left and right translations are isometries on it.

Each segment contains at least $d=\lfloor b/2\rfloor$ selected links. For $d\ge3$ the density of its ordered transport conditional on $\mathcal F_a$ differs from one in sup norm by at most

$$
 e_D=e^B q^{d-2}.                                                   \tag{8}
$$

Indeed $\|h_z-1\|_2^2\le\|h_z\|_\infty\le e^B$ by Jensen at Haar mean zero for $\operatorname{Re}g$. Use the centered first and last densities in the $L^2*L^2\to L^\infty$ convolution inequality and (7) on every intermediate draw. The fixed intervening link multipliers act by translations and preserve these bounds. Convolution of the centered densities equals the full convolution minus one because Haar constants are preserved. Distinct segments have disjoint sets of draws, even if they meet at a vertex.

There are precisely

$$
 n_{ja}=8\Big(\prod_{k\le a}K_k\Big)\Big(\prod_{k>a}L_k\Big)         \tag{9}
$$

segments in this calculation. The factor eight is four boundary slices times two sheets. Thus the conditional joint density of the segment transports $U$, against product probability Haar, lies between $(1-e_D)^{n_{ja}}$ and $(1+e_D)^{n_{ja}}$ for $e_D<1$. This includes the original joint exterior, even for aligned transverse coordinates on the two boundaries.

**PROVED (from densities to squared residuals).** For $f=f_i$ write $P_a f=E[f\mid\mathcal G_a]$. In taking this expectation one can replace the observed fine direction-$a$ links by the full list of their segment transports $U$, retaining $\mathcal G_{a+1}$. To see this, gauge-transform at each internal vertex of a segment, with identity at division sites and independently on each sheet and boundary slice. Such a vertex has only the two axial incidences in the observed graph at this stage. The transformation preserves the tilted density, $f$, and $\mathcal G_{a+1}$. It acts transitively on the tuples of links with a given segment product, as is seen by successively fixing the internal frames along the segment. Averaging any test on these orbits proves the conditional-expectation assertion. This orbit argument is made before fixing $\mathcal F_a$.

Set

$$
 \delta_{ja}=\left({1+e_D\over1-e_D}\right)^{n_{ja}}-1,\qquad
 \chi_j^2=\sum_{a=1}^3\delta_{ja}^2 .
$$

Given $\mathcal G_{a+1}$, the density of $U$ is the average of its density given $\mathcal F_a$, hence lies in the same interval. Bayes' formula bounds the ratio of these densities between $1/(1+\delta_{ja})$ and $1+\delta_{ja}$. Since $f$ is $\mathcal F_a$-measurable, subtract $P_{a+1}f$ inside this formula. Cauchy–Schwarz gives

$$
 |P_a f-P_{a+1}f|\le\delta_{ja}\sqrt{\operatorname{Var}(f\mid\mathcal G_{a+1})}.
$$

The three increments of this nested sequence of conditional expectations are orthogonal in the true law. In particular

$$
 \|E[m_i\mid\mathcal G]\|_2^2
 =\|E[f_i\mid\mathcal G]\|_2^2\le\chi_j^2\,\|f_i\|_2^2 .           \tag{10}
$$

This bounds the supremum of $|\operatorname{Cov}(J_i,Y)|^2/\operatorname{Var}Y$ over all nonconstant square-integrable $Y$ observed on the graph. It includes neutral nonlinear contrasts and products of winding loops. At a single stage the same Bayes bound applies to the increment from observing the segment *products* given any additional spectator data in $\mathcal F_a$, for instance all transverse boundary links. In that version the baseline conditional variance can already contain a physical signal.

**PROVED (signed price and remaining margin).** Let $E_{\mathcal B},E_{\mathcal G}$ denote the two orthogonal projections, and $L=E_{\mathcal B}-E_{\mathcal G}$. Since $\mathcal G\subset\mathcal B$, this difference is also an orthogonal projection. Using these orthogonal subspaces in (3) gives

$$
 \operatorname{Cov}(J_0,J_1)
   =\langle E_{\mathcal G} f_0,E_{\mathcal G} f_1\rangle+
     \langle Lf_0,Lf_1\rangle .
$$

In particular the remaining integrand also equals the expectation of $\operatorname{Cov}(m_0,m_1\mid\mathcal G)$. Equations (6) and (10) give

$$
 \left|\Phi_2-\frac12\sum_j2^{3-j}\int\langle Lf_0,Lf_1\rangle\right|
 \le \varepsilon_{\rm graph}:=\tfrac12\sum_j2^{3-j}\,4\beta M_j\chi_j^2 .  \tag{11}
$$

All unqualified parameter integrals here and below run over the unit square. The cost is uniform in the October sense. Indeed $\log q\le-1/(1+4\beta)$ for $\beta>0$, and $n_{ja}\le8V_j$. On the uniform logarithmic running tail, $\log e_D\le6\beta-(d-2)/(1+4\beta)\le-c(\log D)^2$ eventually for some fixed $c>0$. Consequently $D^m\varepsilon_{\rm graph}\to0$ for every fixed $m$, even after summing all placements and shapes. A signed upper bound $1/100-\varepsilon_{\rm graph}$ on the remaining expression in (11) suffices. Orthogonality similarly gives $\|m_i\|_2^2=\|Lf_i\|_2^2+\|E_{\mathcal G} f_i\|_2^2$, an additive price for part of the exact conditional-mean variance.

**CITED (relation to earlier estimates).** Row 2272 bounds conditional transmission on a single spatial-link history and retains the signed covariance of its local readings against all readings on the other cut. The private-link convolution argument in row 2309 treats a fixed grid on a single stationary slice. Equations (8)–(11) use a growing graph on four boundaries of the fractional, ordinary-torus law and bound the variance of the two whole-score projections there. They do not assume the stationary vacuum or a pressure bound on a different construction. Sources are `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-signedseams-astra62.md`, lines 176–184, 196–229, 242–265, and `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtel-cylinder-splitting.md`, lines 88–111.

## Extending the trial across the collar

**PROVED (explicit finite trial).** Give a stored link the color consisting of its direction and the parity of the sum of all four coordinates at departure. Use the same eight colors on both sheets. Each plaquette contains the two directions, and its opposite parallel links have opposite base parity. This remains true on the mixed seam and at every wrap. The $P_e$ of one color commute because the conditional law of these links given the others is a product. Write $Q_c$ for their product, in any fixed order. For a function depending on a time interval, a single $Q_c$ reads at most one extra departing layer at each end. Only the updated links in the support matter, and their staples introduce no other link of that color.

This also prices the unsmoothed incident trial following (5). On the upper slice alone there are six spatial colors. For that trial the sum of its updates in one color is $(1-Q_c^{\rm upper})f_i$, because each link enters only through its own linear mark. The simultaneous integral replaces each mark by its conditional mean. Thus the centered residual is $[1-\sum_{c=1}^6(1-Q_c^{\rm upper})]f_i$. The sum of these six orthogonal-projection operators lies between $0$ and $6I$ in operator order, even across colors that do not commute. The residual norm is at most $5\|f_i\|_2$. The following multilayer trial has norm at most $\|f_i\|_2$ and suppresses its fast components.

Order the eight colors and form the positive, self-adjoint contraction

$$
 K=Q_1\cdots Q_8 Q_7\cdots Q_1
   =(Q_1\cdots Q_8)(Q_1\cdots Q_8)^* .
$$

Put $k=\lfloor(w-4)/15\rfloor$. For a polynomial $p(x)=\sum_{a=0}^k c_a x^a$ with $p(1)=1$, take $R_i=p(K)f_i$. The following formula specifies the individual $h_{i,e}$ required in the brief. In each word $K^a=B_1\cdots B_n$ expand each color as an ordered product of the individual $B_\ell=P_{e_\ell}$. Working from the right, omit links outside the current support on that color pass. For each occurrence $e_\ell=e$, add

$$
 c_a B_{\ell+1}\cdots B_n f_i \quad\text{to }h_{i,e},\qquad 1\le a\le k.  \tag{12}
$$

The identity $1-B_1\cdots B_n=\sum_\ell (1-B_\ell)B_{\ell+1}\cdots B_n$ telescopes without a commutation assumption. It proves the required representation since $\sum_a c_a=1$. Each word uses at most $15k\le w-4$ color passes from the two departing layers $u_i,u_i+1$. Every nonzero update in (12), its integrand and its staples stay inside the collar and off all four boundary slices. Constants depending on $\mu$ are harmless. This constructs $h$ from finite Wilson conditional integrals.

On the tail $k>8\log D$, set $\eta=(8\log D/k)^2$, $\Pi={\bf1}_{(1-\eta,1]}(K)$, and use

$$
 p(x)={T_k(2x/(1-\eta)-1)\over T_k((1+\eta)/(1-\eta))},\qquad
 \tau=2D^{-16},
$$

where $T_k$ is the Chebyshev polynomial. On $[0,1-\eta]$ its numerator has absolute value at most one. The denominator is $\cosh(2k\,\operatorname{atanh}\sqrt\eta)\ge e^{2k\sqrt\eta}/2$, and the ratio lies in $[0,1]$ on $[1-\eta,1]$. The spectral theorem therefore proves the squared-residual bound

$$
 \|R_i\|_2^2
 =\|p(K)\Pi f_i\|_2^2+\|p(K)(1-\Pi)f_i\|_2^2
 \le\|\Pi f_i\|_2^2+\tau^2\|f_i\|_2^2 .                            \tag{13}
$$

In particular the integrated fast squared residual at this *physical* separation is at most $4\beta M_j\tau^2$ for each score. The bandwidth is $O(\log^2 D/D^2)$. This estimates the fast part of the specified trial, with no assumption about the sign or size of a sharp spectral projection of the raw covariance. The spectrum here is that of resampling the original tilted links.

**PROVED (combined signed bound).** Telescoping (12) against any boundary observable gives $E_{\mathcal B}p(K)f_i=E_{\mathcal B}f_i$. Set $z_i=Lp(K)\Pi f_i$. The residual projection $L$ in (11) need not commute with $K$. In the order written,

$$
 \|Lf_i-z_i\|_2\le\tau\|f_i\|_2,\qquad
 \max\{\|Lf_i\|_2,\|z_i\|_2\}\le\|f_i\|_2 .
$$

Replace the two factors of the inner product in (11) in turn and apply (6). This proves

$$
 \boxed{\left|\Phi_2-\tfrac12\sum_{j=0}^3 2^{3-j}\int\langle z_0,z_1\rangle\right|
       \le\varepsilon_D:=\tfrac12\sum_{j=0}^3 2^{3-j}\,4\beta M_j
                    \big(\chi_j^2+2\tau\big).}                       \tag{14}
$$

The error tends to zero uniformly in $p$, simultaneously on all four shapes. In particular it is eventually below $1/10000$. The signed remainder in (14) would then have to be bounded above by $1/100-\varepsilon_D$ for this sufficient test, and $99/10000$ would suffice. The trial functions in (12) use only the listed local one-link conditionals. The spectral indicator and the joint boundary projection enter the estimate of their covariance. All operators in (13)–(14) use the same $(s,t,j,N,p)$ as their inner product. To see parameter measurability, identify the $L^2$ spaces by the square root of their positive densities relative to product Haar. The conditional integral kernels are measurable, as are the matrix elements of their finite products. Approximate the spectral indicator pointwise by bounded continuous functions and use polynomial approximation on $[0,1]$. Conditional expectation on a fixed set of coordinates has the same measurable density formula. These steps justify the parameter integrals.

For comparison the unpriced full product bound for this trial is $4\beta M_j$ per directional integral by (6), or $192\beta D^3=O(D^3\log D)$ for the weighted half sum. These are upper bounds, with no matching growth assertion. Row 2324 also used a polynomial in conditional expectations, on its pinned first push. Equations (12)–(14) use only original Wilson plaquettes, link conditionals and ordinary-torus boundary laws. Equation (14) applies the local resampling filter before projecting onto the unmeasured boundary data. See `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmten-pinned-cuts.md`, lines 190–228 and 250–252.

**PROVED (how close a single-link trial can get to the exact boundary variance).** Alternatively, order all $n=|I_i|$ interior links and take the full ordered sweep $S_i=P_{e_1}\cdots P_{e_n}$. For any fixed exterior, (5) and $|v_e|\le6\beta$ put each conditional density between $e^{-12\beta}$ and $e^{12\beta}$ relative to link Haar. One sweep has density between $e^{-12\beta n}$ and $e^{12\beta n}$ relative to product interior Haar, from every initial state. The interior conditional law $\pi$ is stationary for each step and so also has density at most $e^{12\beta n}$. The sweep consequently dominates $\gamma\pi$ as a transition kernel, $\gamma=e^{-24\beta n}$. After subtracting this minorant the remaining kernel, divided by $1-\gamma$, is stationary and contracts $L^2(\pi)$ by Jensen. The case $\gamma=1$ is direct Haar resampling. Taking $v=\lceil16\log D/\gamma\rceil$ and disintegrating over the true exterior gives

$$
 0\le\|S_i^v f_i\|_2^2-\|m_i\|_2^2
   =\|S_i^v f_i-m_i\|_2^2\le D^{-32}\|f_i\|_2^2 .                   \tag{15}
$$

The suffix prescription (12), with one word $S_i^v$ of coefficient one, again gives the trial functions. Repetition cannot cross the fixed collar boundary. Thus for this choice of interior the infimum of the squared residual over the permitted single-link updates equals $\|m_i\|_2^2$, by taking arbitrarily many sweeps in (15) and using (4). The sweep count can be exponential in $\beta n$. This explicit minorization prices the error of realizing the boundary means, while (10) prices part of the means themselves. Neither calculation supplies the unmeasured part of their variance.

## Attempt at the remaining expectation

**PROVED (exact integral).** Let $A_i,B_i'$ denote the two spatial boundary configurations of collar $i$, both replicas. Write $G_\lambda(A,B')$ for its collar partition kernel, with mixing parameter $\lambda$ at the central step, and $H(B',A)$ for the ordinary two-replica slab between successive collars. Each slab uses half the spatial plaquette weight at its endpoint slices, the full weights inside, and every intervening time-link integral. The lengths of $G$ and $H$ are $2w-3$ and $2w+3$. Under $\mu$ the density on the four boundaries, against their product Haar, is exactly

$$
 Z_{st}^{-1}G_s(A_0,B_0')H(B_0',A_1)G_t(A_1,B_1')H(B_1',A_0).    \tag{16}
$$

Joining the four integrals restores each half weight and all time steps. In particular $m_i$ is $\partial_\lambda\log G_\lambda(A_i,B_i')-\mu J_i$ at its own parameter. With $b_i=\partial_\lambda\log G_\lambda$, the first unpaid expectation in (11) is

$$
 \int \big(b_0-E[b_0\mid\mathcal G]\big)
       \big(b_1-E[b_1\mid\mathcal G]\big)\,d\mu_{\mathcal B}.      \tag{17}
$$

Here $\mu_{\mathcal B}$ is (16), also inside the conditional expectations. Replacing the product in (17) by the square of each factor gives exactly the unpaid parts of the two boundary variances. Equation (14) further prices the fast contribution to the signed test of (17).

**PROVED (direct bound on full boundary influence, insufficient on the running tail).** Consider a one-sheet ordinary step with fixed spatial endpoints. With the spatial half weights divided out, its kernel is $E_H\exp[\beta\sum_e (u_e-1)]$, with $u_e=B_e\cdot C_e$. It is at most one. Independent vertex Haar gives $E_H u_e=0$ since $x\ne y$, so Jensen gives the lower bound $e^{-\beta M_j}$. Thus the oscillation of the log ratio of two rows is at most $2\beta M_j$. The estimate is unchanged by multiplying the kernel by positive factors of either endpoint, and by reversing time.

For clarity, a positive kernel of four-point log-ratio diameter $v$ contracts log-ratio oscillations of positive input densities by $\tanh(v/4)$. Interpolate the inputs geometrically. At each output the derivative of its log mass is the expectation of the input log ratio under the resulting backward law. At two outputs the likelihood tilt between these laws has max/min at most $e^v$. A tilt in $[1,b]$ with mean $z$ changes total variation by at most $(z-1)(b-z)/(z(b-1))$, by the chord bound for the positive part. Its maximum over $z$ is $(\sqrt b-1)/(\sqrt b+1)$. Integrate the derivative difference to prove the contraction. For fixed input pins the first step already bounds the row log-ratio oscillation by $v$.

Each of the four ordinary one-sheet arms from a boundary to its central seam has length $d'=w-2$. The preceding estimate bounds the log-ratio oscillation of each incoming message for two choices of pins by

$$
 \Delta=2\beta M_j\,\tanh(\beta M_j/2)^{d'-1}.
$$

At the central join one multiplies four such messages by its *same* local tilted weight, including the time links. The total oscillation is at most $4\Delta$. The TV bound and the range in (1) now give $\operatorname{osc}_{\mathcal B} b_i\le8\beta M_j\tanh\Delta$, and hence $\|m_i\|_2\le4\beta M_j\tanh\Delta$. This is a bound on the complete conditional cut mean. On the positive logarithmically running tail $w[1-\tanh(\beta M_j/2)]\to0$, so $\Delta/(2\beta M_j)\to1$. The estimate from the full-plane kernel does not improve the integrated bound (6) to a constant. Controlling (17) in the *joint* pin law at physical distance is the missing dynamics.

**PROVED (a neutral Wilson exterior witness).** At $s=t=0$ take $Y$ to be the sum $E_{u_1}^{\,0}$ of the ordinary temporal plaquette half traces at the opposite cut, on sheet 0. Write $E_u$ for the one-sheet sum and $C_D=\operatorname{Cov}_{B_j}(E_0,E_{D/2})$. The center flips used in (6) leave $Y$ fixed. Independence of the two ordinary sheets then gives $\operatorname{Cov}_{00}(J_0,Y)=-\beta C_D$. In fact $C_D>0$ for every finite $\beta>0$ here.

To prove strictness, on the one-sheet gauge-invariant slice take $T=M P K_\beta P M$ with $M$ the positive spatial half-weight multiplier, $P$ the vertex-gauge average, and $K_\beta$ the product of the one-link convolutions by $e^{-\beta(1-\operatorname{Re}g)}$. The time integrals and pairing of the half weights give $Z(B_j)=\operatorname{Tr}T^D$. The continuous transfer kernel on the compact slice is Hilbert–Schmidt. Its character multipliers before the magnetic sandwich are nonnegative. For $\beta>0$ all convolution multipliers are strictly positive, $K_\beta$ commutes with the gauge action, and $M$ is invertible. Thus $T$ is positive and injective on the invariant space. Its positive powers have dense range there.

Let $S$ be the layer kernel with an insertion of $E_u$. It is $T'_\beta+M_j T$, differentiating only the temporal coupling while retaining both spatial half weights. Put $\bar E=E_{B_j}E_u$ and $n=D/2$. Multiplication of layer kernels now gives

$$
 C_D={\|T^{(n-1)/2}(S-\bar E T)T^{(n-1)/2}\|_{\rm HS}^2\over Z(B_j)} .
$$

If this vanishes, then $S=\bar E T$ by dense range and boundedness. Removing the magnetic factors would make $PK_\beta'P$ proportional to $PK_\beta P$. Test this on the constant and on a single elementary spatial Wilson plaquette trace. The latter is gauge invariant, of fundamental type on its four distinct edges and constant on every other edge. Thus its convolution eigenvalue divided by the constant's eigenvalue is $(I_2/I_1)^4$. The log derivative of this ratio is strictly positive because $I_2/I_1$ is the positive mean of $x$ in (5) at $\beta>0$, and its derivative is the strictly positive variance of $x$. Proportionality would give derivative zero. This proves strictness with the full thermal trace. In particular the electric derivative and the spatial multiplier are kept on their respective sides in the sandwich. Symmetry permits contributions from nontrivial matching sectors. Compare `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtej-replica-response.md`, lines 36–64.

The opposite-plane energy has nonzero finite variance because the positive Wilson density has full support and this bounded continuous energy takes different values. At the straight corner every collar trial on side 0 consequently obeys $\|R_0\|_2^2\ge\beta^2 C_D^2/\operatorname{Var}_{B_j}(E_{D/2})>0$. Continuity gives a nonzero covariance in a cutoff-dependent neighborhood. The witness certifies no positive cutoff-uniform lower bound on the parameter integral.

## Controls and verification

**PROVED (normalization and slow state).** At $\beta=0$ all ordinary $Z$'s equal one, the two scores vanish, and the displayed trials give zero. A separately supplied scalar $c>0$ per connected torus contributes $\log c$ to each $A_j$ and $15\log c$ to $\Phi_2$. This term must be added outside the normalized covariance interpolation. A factor per site cancels by the volume identity.

For the two-state control use reference probability $1/2$ at each spin $\sigma=\pm1$, and temporal kernel $1+y\sigma\sigma'$, $0<y<1$, at both sizes. Its eigenfunctions $1,\sigma$ have eigenvalues $1,y$. Its log is a constant plus $\kappa\sigma\sigma'$, $\kappa=\operatorname{atanh}y$, so exchanging the arrivals gives $J=-\kappa(\sigma^0-\sigma^1)(\sigma'^0-\sigma'^1)$ at either cut. Closing the four actual wirings gives the two powers of the ordinary trace and the two doubled traces exactly as in (2). With $x=y^D$ the directional fold is $\log[(1+x)^2/(1+x^2)]$. For $y=\exp(-1/D^2)$, $x\to1$ and the fold tends to $\log2$. For any interior conditional subtraction the fiber integral against the other cut is zero, so (4) preserves this fold, including for a sequence of iterated local updates. Independent transverse chains multiply the cost by their count.

**PROVED (Maxwell test).** In transfer-normalized free lattice Maxwell theory fix the harmonic sector. On the $B_3$ spatial torus a real transverse mode of momentum $2\pi/(2D)$ has oscillator kernel proportional to $\exp[-A(x^2+y^2)/2+xy]$, $A=1+2\sin^2(\pi/(2D))$. Indeed the time-gradient square gives $(y-x)^2/2$ and the spatial difference contributes $4\sin^2(\pi/(2D))$ to the mode's squared frequency, split equally between endpoints. Integrating this kernel against $e^{-s x^2/2}$ and $x e^{-s x^2/2}$, $s=\sqrt{A^2-1}$, gives a positive ground function and a level with ratio $1/(A+s)=e^{-\omega}$, $\omega=2\operatorname{arsinh}\sin(\pi/(2D))$. The positive ground function gives the top eigenvalue by the ground-state Markov transform. Thus $D\omega\le\pi$. For nonnegative transfer eigenvalues put $p_n=\lambda_n^D/\sum\lambda_n^D$. Then $A_3=-\log\sum p_n^2\ge-\log p_{\max}\ge\log(1+e^{-\pi})>1/100$, since $\pi<4,\ e<3$ and $\log(1+1/81)\ge1/82$. Independent modes add nonnegative directional folds. The single physical oscillator already exceeds the budget. See `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtej-cruxledger-openai.md`, lines 207–212, for the cubic mode. The separate scalar comparison in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteo-collar-check.md`, lines 27–35 and 105–119, keeps the physical mass fixed as $a\to0$. Its envelope estimates the scalar variance only.

**CITED and PROVED (coexistence test).** The control with single-face weight $e^{-b(1-x)}+e^\lambda e^{-Rb(1-x)}$ at the specified coexistence parameters has full defect $>1/100$ for every $D\ge3$. Sources are `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-wpar-astra62.md`, lines 23–43 and 159–171, and `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-exit-opus.md`, lines 59–83. Its marginal log weight has a nonlinear dependence on $x$. Keeping a slope label per departing face restores a bounded linear staple for fixed labels. At the boundary, conditional on those labels and the other links, the density calculation (7)–(10) applies with the larger fixed slope $Rb$ in place of $\beta$, while its coexisting phases remain in the exterior law. Thus even the Wilson-form private-link noise can pay the graph contribution in this control. The estimate needed to distinguish the single-slope Wilson law from coexistence concerns the phase-sensitive expectation (17). No phase selection or pinned coarse field occurs in (16).

**CITED (interpolation squares).** The Hilbert–Schmidt angle in row 2288 gives a nonnegative integral over each of the two diagonal corner squares. The two-state control there also exhibits signed cancellation in the other intervals. Those results give no upper estimate on the expectation (17) in the Wilson law. See `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtej-replica-response.md`, lines 66–104, 116–138 and 144–161.

**CHECKED by the author.** I used the four assigned notes at the team-designated checkout pin. All four working files match their Git blobs at that revision. The separately named lead clone was unavailable on this machine. I inspected the cited October source declarations. I did not replay the October construction. The continuum-mesh estimates here are hand proofs and have not received independent review.

**CHECKED by the Lean 4.36.0 kernel.** The quaternion check uses the multiplication table on the real basis of the quaternions. Both sides of the transported-trace identity with inverses written as conjugates are real multilinear in the four arguments, so the basis check also gives a second verification of the algebraic identity. The spin check enumerates the four actual corner sewings of two four-step rings with equal-spin weight 9 and unequal-spin weight 1. Their integer transfer has eigenvalues 10 and 8. A second check uses two half-tilted seams and verifies the incident update against the opposite score separately on every exterior fiber. The last checks concern plaquette colors, placements and allowances. No floating-point result enters the proof.

The requested SSH alias did not resolve on the assigned Mac mini. I ran the kernel directly there in its designated replay folder, with 69 percent free memory immediately before the final replay. Lean reported version 4.36.0, compiler commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. The command was `lean -j1 -M 4000 R2327.lean` using the Elan launcher, and it exited zero. The source is `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmteo-collar-wilson/R2327.lean` with SHA-256 `dd2eca7b7ba1031c1691599f55f20d8cb6ce1a36e3a7dff443add17d99237ad7`. The complete final output from `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmteo-collar-wilson/R2327.out` follows.

```text
'R2327.transportedTrace' depends on axioms: [propext]
'R2327.spinCorners' does not depend on any axioms
'R2327.fractionalUpdate' does not depend on any axioms
'R2327.distinctFaceColors' does not depend on any axioms
'R2327.placementAndBudget' does not depend on any axioms
'R2327.controlMargins' does not depend on any axioms
```

RESULT: PROVED the Wilson four-corner and local-update identities and a uniform signed price for the joint bare boundary graph and the fast part of the multilayer trial, with total error (14) eventually below 1/10000 at r = 8. The remaining full product bound is O(D^3 log D), and a neutral exterior energy has strictly nonzero overlap at the straight corner. FAILED to establish the 1/100 full pressure entrance. The first unproved step is a uniform upper bound on the weighted integral of the remaining joint boundary covariance (17), or its slow part in (14), at arbitrarily fine common meshes for cofinally many refined periods.
