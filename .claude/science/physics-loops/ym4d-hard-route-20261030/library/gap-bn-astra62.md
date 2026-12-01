# Repo search

FINISH row 1994. Codex research text at `eff0f7d13`. The lead’s November 8 search covers thirteen earlier targets. I checked its closest hits. PR 10141, `tp1.md`, lines 71–88, assumes a free Gaussian covariance bound. PR 10114, `MASS_GAP_LOCAL_BLOCK_ASTRA.md`, lines 106–149, bounds a one-step transfer correlation from below. PR 10133 has the same source blob. Main at `8b11ae2bb`, `gap-ds-gauge.md`, lines 83–99, uses couplings of four-dimensional cubes. The target-specific prior file is absent. Exact-name searches on main and the local refs for PRs 10114, 10133, 10134, 10141 and 10144 yielded no outside-lane match. The registry yielded no owner of this input. [Lead’s search](prior/repo-search-2026-11-08.md) · [Open registry](open-registry.md)

**CITED local work.** Rows 836 and 1854 study gauge-fixed and thin blocks. Row 1849 (carbon2) assumes conditional block gaps and mixed derivative bounds. Rows 941 and 968 treat vacuum contraction and angular curvature. Row 1600, Attack 7, names the missing spatial Poincaré estimate. Row 1867, §3, compares these routes. Row 1074 already identifies frozen $O(4)$ sheets in a different block. The local Haar Lean file treats a finite rooted ring. [836](gap-blockcrit-opus.md) · [1854](gap-strong-bigblock-astra62.md) · [1849](gap-crux-carbon2.md) · [941](gap-lsivac-max.md) · [968](gap-avgcurv-max.md) · [1600](gap-wmix-solve-fable.md) · [1867](gap-band-mid-fable.md) · [1074](gap-bridge-exercise-check-astra.md) · [Haar.lean](../lean/haar/Haar.lean)

**CITED account.** Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, give a scalar block estimate at outline lines 773–779 and the single-bond convolution at lines 2197–2226. Its normalized fundamental eigenvalue is the first-coordinate mean used below. CA-I lines 49495–49514 give application conditions for the gauge clauses of Tadeusz Balaban’s papers. I located these excerpts through the indexes and read them at `31a47c543775`. [Outline chunks 01 and 02](sa-index/README.md) · [Obligations](sa-index/obligations.md) · [CA-I chunk 06](sa-index/ca-4.12-4.19/chunk-06.md)

## Target and choice of approach

Use the product round metric on the unit quaternions and normalized product Haar measure $\sigma$. On one link this is uniform surface measure on $S^3$, since quaternion multiplication preserves the round metric and acts transitively. With one orientation per link and one term per unoriented plaquette, write $S=\sum_p\operatorname{Re}w_p$ and $m_\theta=Z_\theta^{-1}e^{\langle\theta,w\rangle+\beta S}\sigma$. Let $R(\theta)$ be the least $L$ such that

$$
\operatorname{Cov}_{m_\theta}(g,\langle z,w\rangle)^2
\le L |z|^2 E_{m_\theta}|\nabla g|^2
$$

for every smooth $g$ and real quaternion array $z$, with $|z|^2=\sum_e|z_e|^2$. At $\beta=51/50$ the target is one common $L<625/2601$ for all even tori with sufficiently large periods and all $|\theta_e|\le2\beta$. [Row 1992, §§3.5–6](gap-ec-fable.md) supplies the hand implication to the infinite-time result, its floor $R(0)\ge1/12$, and Remark CAP on the Wilson Poincaré constant from the four staples. Row 1993 was assigned to check the implication. **GUESSED from row 1992’s simulation only.** The staggered-centre pair of flat neighbours gave a numerical lower estimate near $0.139$ at this coupling. That number served as a guide.

Pointwise curvature and one-link comparison already have explicit limits in row 1992. I tested whether conditioning on a whole spatial direction improves the comparison and whether local gauge rotations can bound the response with all links integrated. The conditional test fails on sixteen links. The integration argument gives $R(0)\le11/50$ and extends to a class of nonzero fields. The three-link test below isolates the gauge-invariant quantity that a further extension must control.

## A conditional test on sixteen links

**PROVED (hand argument).** Let all three periods be even and at least six. Take the sixteen links in direction 3 based on a $4\times4$ square in one horizontal plane. Call them $B$. For every $\beta>1011/1000$ there is an admitted field and a single linear function $g=\langle z,w\rangle$, $|z|=1$, supported on $B$, for which

$$
4\beta^2\operatorname{Var}(g\mid B^c)^2
> E(|\nabla_B g|^2\mid B^c)
$$

on an open set of exterior configurations. At fixed $\beta$ its probability has a strictly positive lower bound independent of the torus. Thus a proof that requires the row-1992 budget for every such conditional law, almost surely, or outside a set of probability tending to zero with volume, fails on an actual admissible field. The derivative on the right is the full gradient of this test.

**The conditional law.** Write $d_x$ for the number of nearest neighbours of $x$ outside the square in its plane. Put $\theta_{(x,3)}=-\beta d_x\,1$ on $B$ and set the field to zero elsewhere. Each $d_x$ is 0, 1 or 2. Set exterior links incident to a plaquette that meets $B$ to the unit quaternion. For an internal bond $xy$ of the square the corresponding plaquette contributes $s_x\cdot s_y$, where $s_x=w_{(x,3)}\in S^3$. A bond leaving the square contributes $s_x\cdot1$, cancelled by the field. All other terms are constant on $B$. The density on $B$ is therefore the ferromagnet on the free square, with weight $\exp(\beta\sum_{xy}s_x\cdot s_y)$.

**One-bond lower bound.** On a finite graph with unit $S^3$ spins, nonnegative scalar bond couplings and zero site fields, every spin-pair dot correlation is nonnegative. On a bond of strength $t>0$ the correlation is at least $a_4(t)$, the mean of $X=s\cdot s'$ for two independent Haar spins tilted by $e^{tX}$.

Keep spins at two marked vertices. Expand all bonds in powers of their dot products for the nonnegativity claim. For the one-bond bound, set aside the bond between the marks. Integrate each internal spin. Its odd moments vanish. Its tensor moment of order $2k$ is a positive constant times the sum over pairings of Kronecker deltas. To see this, write a standard Gaussian vector as its independent radius times its uniform direction. The Gaussian moment formula follows by differentiating $e^{|u|^2/2}$ at zero, and the radial moment is positive. Each paired index line then closes, ends twice at the same spin, or joins the marked spins. These give factors 4, 1 and $X$, respectively. The remaining weight is a series $\sum_k c_k X^k$ with $c_k\ge0$. Absolute convergence follows by expanding coordinate dot products in absolute value. We have $\sum_i |s_i s_i'|\le1$ on each bond, so the total before integration is at most the exponential of the sum of the couplings. After pairing, the coefficient sum is the value at $X=1$, bounded by the same exponential.

At $t=0$ every integral of $X^{k+1}$ is nonnegative by symmetry. At $t>0$, in the single-bond law, $\operatorname{Cov}(X,X^k)\ge0$ for odd $k$ since both functions increase. For even $k$, condition on $r=|X|$. The conditional mean is $r\tanh(tr)$, increasing with $r$, as is $r^k$. In each case the sign follows by multiplying the two differences on independent copies and taking half the mean. Hence $\int (X-a_4(t))e^{tX}X^k\,d\sigma\,d\sigma'\ge0$ term by term. Division by the positive partition function proves the bond bound.

**The constant by hand.** For $m\ge2$, let $X$ be the first coordinate of a uniform spin on $S^{m-1}$. Put $Z_m(t)=E e^{tX}$, $a_m(t)=Z'_m(t)/Z_m(t)$. The density of $X$ is proportional to $(1-X^2)^{(m-3)/2}$, by slicing the sphere. Integration by parts gives $Z'_m=t Z_{m+2}/m$. Differentiate $(1-X^2)^{(m-1)/2}$ and use $E(1-X^2)=(m-1)/m$ by rotation symmetry. The same density ratio gives $Z''_m=Z_m-(m-1)Z_{m+2}/m$. Differentiating the first identity and equating the two expressions for $Z''_m$ yields

$$
a_m(t)=\frac{t}{m+t a_{m+2}(t)}.
$$

For $t>0$, $a_m(t)>0$ by reflection, so $a_6(1)<1/6$ and $a_4(1)>6/25$. Also $a'_4=\operatorname{Var}_t(X)>0$. This gives the bound used in the square.

**The witness.** Fix a unit $c\in\mathbb R^4$ and set $g=\sum_{x\in B} c\cdot s_x/4$. Joint rotations give $E g=0$, $E[(c\cdot s_x)(c\cdot s_y)]=E[s_x\cdot s_y]/4$, and $E|\nabla_B g|^2=3/4$. The square has sixteen vertices and twenty-four bonds. All other spin correlations are nonnegative. The sixteen diagonal and forty-eight oriented nearest-neighbour terms give

$$
4\operatorname{Var}(g)\ \ge\ 1+3a_4(\beta)\ >\ 43/25 .
$$

The conditional response exceeds $1849/7500=(43/25)^2/12$. Thus $4\beta^2\operatorname{Var}(g)^2/E|\nabla_B g|^2>(43\beta/25)^2/3>1$. For the last sign, $\beta>101/100$, $43(101)/(25\cdot100)>26/15$, and $26^2>3\cdot15^2$.

**Positive probability.** Only the finite set $D$ of exterior links on plaquettes meeting $B$ affects the conditional ratio. Its numerator and denominator are continuous in these links by bounded integration on a compact space. The denominator is positive. The strict margin at the identity therefore persists on a product of open balls $U\subset(S^3)^D$, depending only on $\beta$ and the fixed patch. Given all links outside $D$, the variable part of the log density on $D$ has absolute value at most $6\beta |D|$. At most $4|D|$ plaquettes meet $D$, and each field has norm at most $2\beta$. The patch and its one-link neighbourhood have the same incidence pattern for all periods at least six. Consequently $m_\theta(w_D\in U)\ge e^{-12\beta|D|}\sigma_D(U)>0$, uniformly in the periods. The bound concerns conditional response. Averaging over $D$ remains necessary for the full spatial law.

**Averaging a squared conditional covariance.** The same witness rules out the estimate

$$
E\!\left[\operatorname{Cov}(f,\langle z,w\rangle\mid B^c)^2\right]
\le (4\beta^2)^{-1}E|\nabla_B f|^2
\quad\hbox{for all smooth }f .
$$

Take $f=\psi(w_D)g$ with a nonzero smooth bump supported in $U$. The conditional covariance and the $B$-gradient each acquire the same factor $\psi$. Integrating the strict violation against $\psi^2$ gives the claim. Such a bump can be taken as a product of smooth cutoffs in the squared chord distances to $1$. This localization is the mechanism recorded in row 1867, family F2, from row 1858. The new input here is its strict sixteen-link Wilson witness. The full gradient also charges the exterior derivatives of $\psi$.

The same patch gives a positive lower bound on an exterior derivative coefficient. Consider the following estimate for every smooth $f$ with a nonnegative coefficient $\eta_\Lambda$.

$$
4\beta^2 E[\operatorname{Cov}(f,\langle z,w\rangle\mid B^c)^2]
\le E|\nabla_B f|^2+\eta_\Lambda E|\nabla_{B^c} f|^2 .
$$

Shrink $U$ so the difference $4\beta^2\operatorname{Var}(g\mid B^c)^2-E(|\nabla_B g|^2\mid B^c)$ is at least some $\delta>0$ there. Choose a smaller product of balls $U_0$ with closure in $U$ and choose $\psi=1$ on $U_0$. For $f=\psi g$ the excess over the first energy is at least $\delta e^{-12\beta|D|}\sigma_D(U_0)$. The exterior energy is at most $16\|\nabla\psi\|_\infty^2$ because $|g|\le4$. Their ratio is a strictly positive lower bound for $\eta_\Lambda$, independent of volume. Thus even a positive exterior coefficient tending to zero fails in this squared conditional estimate.

**Whole direction, including zero field.** On any even torus with periods at least four, fix all horizontal links to $1$. Leave direction 3 free. With $\theta=0$, or with row 1992's pattern a, the conditional law is a product over heights of periodic square-lattice $O(4)$ sheets. The horizontal field contributes a constant. The plaquettes with direction 3 give one bond term per horizontal edge in each sheet. Use one sheet of $N$ vertices and the test $N^{-1/2}\sum_x c\cdot s_x$. Its expected energy is $3/4$. Every vertex now has four neighbours, so $4\operatorname{Var}(g)\ge1+4a_4(\beta)>49/25$ for $\beta\ge1$. The conditional response therefore exceeds $2401/7500$. The strict inequality persists on an open set of horizontal links of positive probability at every fixed volume. This contradicts a full-direction conditional budget even at $\theta=0$. The next result gives an upper bound below budget for that same zero-field law with all links integrated.

## A bound for the integrated Wilson law

**PROVED (hand argument).** Let $0<\beta\le21/20$ and let every period be at least four. Call a vertex *free* if the field vanishes on every incident link. If $z$ is supported on links with two free endpoints, then for every smooth real $g$,

$$
\operatorname{Cov}_{m_\theta}(g,\langle z,w\rangle)^2
\le \left(\frac{19}{108}+\frac{7\beta}{162}\right)|z|^2 E_{m_\theta}|\nabla g|^2 .
\tag{1}
$$

The coefficient is at most $239/1080<2/9$, and $4(21/20)^2(2/9)=49/50<1$. At $\beta=51/50$ the coefficient in (1) is $(1425+357)/8100=11/50$. Thus the actual zero-field Wilson law meets the budget for every $z,g$. Fields away from the stated endpoints may take any admitted values.

**An integration by parts at the endpoints.** Write $e=(x,y)$ and take $c\in\mathbb R^4$ of norm one. A gauge rotation sends $w_{ab}$ to $h_a w_{ab}h_b^{-1}$. For a free vertex $v$, denote by $X_{vj}$ the vector field induced by $h_v=\exp(tj)$, with $j$ running over the three quaternion units $i,j,k$. Each incident link carries an orthonormal triple of components of these fields, by the isometry of quaternion multiplication. The change of variables preserves the Wilson weight, field term and Haar measure. Differentiating the integral of a product gives $E[f X_{vj}g]=-E[g X_{vj} f]$.

Suppose a smooth quaternion $q=q(w)$ transforms as $w_e$ under rotations at $x,y$. Put $h_q=c\cdot q$ and introduce the tangent vector field

$$
V_e(q)=\frac16\sum_{v=x,y}\sum_j (X_{vj}h_q)X_{vj}.
$$

For each of the three units at either endpoint, $X_{vj}^2h_q=-h_q$. Hence $E\langle\nabla g,V_e(q)\rangle=E[g h_q]$. The latter is a covariance since a central sign at $x$ changes $h_q$ to $-h_q$. The construction depends linearly on $c$.

Let $u=c\cdot w_e$ and let $T$ have the single component $\nabla_e u/3$ at $e$. The $e$-component of $V_e(w_e)$ is $T$, since the three generators at either endpoint resolve the tangent projection of $c$. Write $A=V_e(w_e)-T$. Then

$$
E|T|^2=1/12,\qquad E|A|^2=5/24,\qquad
E|V_e(q)|^2\le (7/24)E|q|^2.                         \tag{2}
$$

Averaging a rotation at $x$ gives $E h_q^2=E|q|^2/4$. At each endpoint the squared coefficient sum is $\sum_j(X_{vj}h_q)^2=|q|^2-h_q^2$, since left or right multiplication of $q$ by $1,i,j,k$ gives an orthogonal frame of length $|q|$. The two endpoints have five other links each, all distinct. On each such link the squared length is its endpoint coefficient sum divided by 36. On $e$ the squared length of the sum of the two contributions is at most twice the sum of their squared lengths. Thus their total multiplier is at most $(5+2)/36$ per endpoint, which gives the last bound in (2). The ten other links give exactly $5/24$ for $q=w_e$. The spherical gradient of $u$ has squared length $1-u^2$, with $E u^2=1/4$. This gives the first value.

If $q\cdot w_e=0$ pointwise, $V_e(q)$ is orthogonal in mean square to both $T$ and $A$. Indeed at either endpoint

$$
\sum_j (X_{vj}u)(X_{vj}h_q)
=w_e\cdot q-(c\cdot w_e)(c\cdot q).
$$

This follows by resolving $w_e$ and $q$ in the orthonormal frame obtained by multiplying the unit $c$ by the quaternion units. Both minus signs for a right inverse cancel. The mean of the last product is $E(w_e\cdot q)/4$ by a common Haar rotation at $x$. Frame orthogonality on each of the five links, and the expression for $T$ on $e$, give the two asserted zero inner products. Also $T$ and $A$ have disjoint supports.

**A second integration by parts on the link.** Given the other links, $w_e$ has density proportional to $\exp(b\cdot w_e)$, where $b$ is $\beta$ times the sum of its four staples. Each staple transforms as $w_e$, misses $e$, and has norm one. Thus $|b|\le4\beta$. Write $q=b-(b\cdot w_e)w_e$. This $q$ obeys the covariance and orthogonality assumptions above. On the unit three-sphere $\Delta u=-3u$. The second derivative of a coordinate along each of three orthonormal unit-speed great circles is $-u$. Integration by parts in the conditional density gives

$$
E\langle T,\nabla g\rangle=E[g(u-h_q/3)],\qquad
E|q|^2=3E(b\cdot w_e)\le12\beta.                         \tag{3}
$$

For the second identity integrate the divergence of $e^{b\cdot w_e}\nabla_e(b\cdot w_e)$ at fixed $b$. So $T+V_e(q)/3$ and $T+A$ both represent $E[g u]$ against $\nabla g$. Give the first field weight $1/3$ and the second weight $2/3$. The result is

$$
F_{e,c}=T+\tfrac23 A+\tfrac19 V_e(q),\qquad
E|F_{e,c}|^2\le \tfrac1{12}+\tfrac49\,\tfrac5{24}
+\tfrac1{81}\,\tfrac7{24}\,12\beta .
$$

This is the coefficient in (1) for one link. Distinct source links have different unordered endpoint pairs. Some free vertex belongs to exactly one pair. Its central sign is an isometry preserving the law. Under this isometry each $F_{e,c}$ is transported with the sign of its source link. Indeed $b,q$ acquire the same sign as $w_e$, the central sign commutes with each endpoint rotation, and the gradient commutes with isometries. Hence $E\langle F_{e,c},F_{f,d}\rangle=0$ for $e\ne f$. Scale $c$ to $z_e$, sum over $e$, and apply Cauchy–Schwarz to $E\langle \nabla g,\sum_e F_{e,z_e}\rangle$. This proves (1).

## Small nonzero fields on a forest

**PROVED (hand argument).** Fix $\beta=51/50$. Let $T$ be the set of links with nonzero field. Assume $T$ is a forest and $T\cup\{e\}$ is still a forest for every link $e\notin T$. If $\tau=\sum_e|\theta_e|\le1/1000$, the inequality of row 1992 holds for **every** $z,g$, with one volume-independent coefficient strictly below $1/(4\beta^2)$. This includes every field on at most two links with this total strength. Indeed the torus graph with even periods at least four is simple and bipartite, so a cycle has at least four edges.

Let $P$ denote average over independent Haar rotations at all vertices, and let $\|\cdot\|_2$ refer to $m_0$. Gauge invariance and the group law make $P$ an orthogonal projection. Haar inversion gives self-adjointness and a second Haar average gives $P^2=P$. We need the elementary bound

$$
\|g-Pg\|_2\le 10\,\big(E_0|\nabla g|^2\big)^{1/2}.               \tag{4}
$$

Here only variation under gauge rotations enters. For a single Haar quaternion $U$, let $H$ be independent Haar. Then $U,UH$ are independent Haar, and twice the variance of $f(U)$ is $E|f(UH)-f(U)|^2$. Given $H$, join $U$ to $UH$ by multiplying on the right by a shortest constant-speed great-circle arc from $1$ to $H$. The length is at most $\pi<4$, since $\pi/4=\int_0^1(1+s^2)^{-1}ds<1$. At each fixed time the point on the arc is Haar after averaging $U$. The fundamental theorem of calculus and Cauchy–Schwarz give $\operatorname{Var} f(U)\le8 E|\nabla f(U)|^2$. For a finite product of Haar groups, the same constant multiplies the sum of the coordinate energies. To see this, split the variance into the mean of the last-coordinate variance and the variance of the last-coordinate average. Apply the one-coordinate bound to the first term, induction to the second, and differentiate the average using Jensen.

Apply this product bound to $k\mapsto g(k\cdot w)$ and integrate over $m_0(dw)$. Its mean-square variance is $\|g-Pg\|_2^2$ by invariance. At each vertex the three derivatives are obtained by summing the incident link gradients in orthonormal link frames (use left multiplication on the site variable). Cauchy–Schwarz over its six incident links, then counting each link twice, gives $\sum_{v,j}|X_{vj}g|^2\le12|\nabla g|^2$. The resulting constant $8\cdot12<10^2$ proves (4).

Write $D=e^{\langle\theta,w\rangle}/E_0e^{\langle\theta,w\rangle}$, $\ell=\langle z,w\rangle$ and $m=E_0[D\ell]$. On any forest the gauge-rotated link variables at fixed $w$ have product Haar law, as in row 1367. In each tree choose a root. Conditional on the gauges already exposed, the next new vertex gauge makes its parent link Haar and independent of those exposed. This works for either link orientation. Consequently $PD=1$. For a probe $e\in T$, the gauge average of $D w_e$ is the constant single-link tilted mean. For $e\notin T$, use the same argument on $T\cup\{e\}$ to get zero. In particular $P(D\ell)=m$ and $P\ell=0$. Also $\|\ell\|_2=|z|/2$ since a single link is Haar and any pair of distinct links forms a forest.

Set $\epsilon=e^{2\tau}-1$. We have $\|D-1\|_\infty\le\epsilon$ and $D^{-1}\le1+\epsilon$. Define $r=D(\ell-m)-\ell$. Then $Pr=0$ and

$$
\|r\|_2\le \epsilon(1+\epsilon)|z|/2 .
$$

Indeed $m=E_0[(D-1)\ell]$. Subtracting the mean of $(D-1)\ell$ reduces its norm, and the remaining term in $r$ is $-m(D-1)$. Now

$$
\operatorname{Cov}_{m_\theta}(g,\ell)=E_0[g\ell]+E_0[(g-Pg)r].
$$

Apply (1) at zero field to the first term and (4) to the second. Convert the energy back using $E_0|\nabla g|^2\le(1+\epsilon)E_{m_\theta}|\nabla g|^2$. The multiplier of $|z|\,(E_{m_\theta}|\nabla g|^2)^{1/2}$ is at most

$$
(1+\epsilon)^{1/2}\left(\sqrt{2/9}+5\epsilon(1+\epsilon)\right)
\le\frac{500}{499}\left(\frac{17}{36}+\frac1{96}\right)
<\frac{25}{51}=\frac1{2\beta}.                               \tag{5}
$$

For the signs, $e^s\le(1-s)^{-1}$ for $0\le s<1$ by the two power series, so $\epsilon\le1/499$. Also $288<17^2$, $96\cdot2500<499^2$, and $500\cdot139\cdot51<499\cdot288\cdot25$. Squaring the middle rational in (5) gives the claimed common $L$. This estimate uses the sum of the field strengths. The next identity identifies the missing term when the forest has a chord.

## How three field links expose a plaquette

**PROVED for the actual Wilson law.** Let $p$ be a plaquette, $e$ one of its links, and $T$ its other three links. Put $\theta_f=t\,1$ on $T$ and zero elsewhere, with $0<t\le2\beta$. Write $P_p=\operatorname{Re}(w_p)$ and $u_e=\operatorname{Re}(w_e)$. For every smooth gauge-invariant $h$,

$$
\operatorname{Cov}_{m_\theta}(h,u_e)=a_4(t)^3\operatorname{Cov}_{m_0}(h,P_p),
\qquad E_{m_\theta}|\nabla h|^2=E_{m_0}|\nabla h|^2 .       \tag{6}
$$

**Proof.** Use the forest Haar integration of row 1367 with three tilted increments. Orient $T$ as a path from the tail to the head of $e$. Reversing a link preserves its real part. At fixed $w$, choose independent Haar gauges $k_v$. The gauge at the root and the three transformed path increments $Y_i=k_{v_{i-1}}w_i^{\pm1}k_{v_i}^{-1}$ are independent Haar. In path order each new vertex gauge supplies a fresh Haar factor conditional on the previous ones. Write $U_T$ for the oriented old path product. The transformed direct link is

$$
k_x(w_e U_T^{-1})k_x^{-1}Y_1Y_2Y_3 .
$$

Weighting with the three fields contributes $Z_4(t)^3$. The independent increments now each have quaternion mean $a_4(t)1$, since conjugation symmetry kills the imaginary components. The mean real part is $a_4(t)^3P_p$, since $w_e U_T^{-1}$ traverses the plaquette and its real part is invariant under reversal or change of base point. The normalization is independent of $w$. Average the zero-field law under these gauges before integrating $w$. Every invariant function, including $h$ and $|\nabla h|^2$, is unchanged under this average. Applying it to $1,h,u_e,h u_e$ proves (6).

In particular no representation of all these covariances as $E_{m_\theta}\langle \nabla h,F_e\rangle$ with $F_e$ tangent to the gauge orbit almost everywhere is possible, even for arbitrarily small $t>0$. Take $h=P_p$. Its derivative along every gauge rotation vanishes. Its zero-field variance is positive because the Wilson density is positive and the continuous $P_p$ takes different values on open sets. Equation (6) gives a strictly positive left side. The horizontal part of the gradient, perpendicular to the gauge orbit, is therefore essential.

**A necessary bound in the neutral sector.** On an even torus with periods at least four, colour the plaquettes by their two directions and the two in-plane parities of their base point. This gives twelve classes. Distinct plaquettes of the same class have disjoint vertex sets. In one class give three links of every plaquette the same field $t\,1$. Use the fourth links as sources. The preceding gauge integrations factor because the vertex sets are disjoint. If the uniform (BN') bound holds with constant $L$, it follows by duality in the fourth-link coefficients that

$$
\sum_{p\ {\rm in\ one\ class}}
|\operatorname{Cov}_{m_0}(h,P_p)|^2
\le L a_4(t)^{-6} E_{m_0}|\nabla h|^2.                    \tag{7}
$$

The sum over all plaquettes costs at most $12L a_4(t)^{-6}$. For general smooth $h$, first replace $h$ by its Haar gauge average. This preserves its covariance with $P_p$, and averaging isometries decreases the expected squared gradient by Jensen's inequality. Row 977 had pointed to Wilson loops under tree pinning. Equation (7) specifies an actual bounded tilt, its exact coefficient, and the energy tested by row 1992.

## Why a bounded tilt of the zero-field estimate is insufficient

**PROVED obstruction.** Fix $\beta=51/50$ and any $t$ with $0<t\le2\beta$. In the class of smooth positive gauge-invariant densities on the spatial link space, the uniform zero-field response bound $L=2/9$, together with an oscillation $6t$ of the log density change on just three links, gives no finite volume-uniform bound on the new response. The following family proves the claim even as $t$ is chosen arbitrarily small and then kept fixed.

Take one class of disjoint plaquettes as above, of size $M\ge2$. Draw a common sign $\eta=\pm1$ with equal probabilities. Given $\eta$, give the links density proportional to $\exp(\eta\sum_{p} P_p)$ against product Haar. This gives a smooth positive gauge-invariant mixture $\mu$. At fixed sign every vertex admits gauge rotations, and each link sees at most one signed staple of norm one. This gives $|b|\le4\beta$, as needed in (3), so the proof of (1) applies. Each linear link mean is zero at either sign. Thus $\operatorname{Cov}_\mu(g,\langle z,w\rangle)$ is the average of the two conditional covariances. Squaring and applying Jensen proves the same $2/9$ upper bound for the mixture, for every $g,z$.

Tilt the three links of just one plaquette $p_0$ as in (6), and let $e$ be its fourth link. The normalizer of the tilt at either sign is $Z_4(t)^3$. The sign weights stay equal. At each sign the plaquettes use disjoint variables and are independent. A product around one plaquette is Haar before the signed tilt, by integrating any one of its links, so its mean real part after the signed tilt is $\eta a_4(1)$. Consequently the mean of $u_e$ in the new law at fixed sign is $\eta a_4(t)^3a_4(1)$ by (6), whose proof uses only gauge invariance. Take

$$
g=\frac{1}{M-1}\sum_{p\ne p_0}P_p .
$$

Given the sign, $g$ is independent of $u_e$ and has mean $\eta a_4(1)$. Hence their covariance in the tilted mixture is exactly $a_4(t)^3 a_4(1)^2$. The four link gradients of a single plaquette each have norm at most one, since varying that link composes a coordinate function with an isometry. Disjointness gives $|\nabla g|^2\le4/(M-1)$. The tilted response is at least

$$
\frac{M-1}{4}\,a_4(t)^6 a_4(1)^4 .
$$

This grows without bound as the torus grows. The log of the perturbing density is $t\sum_{f\in T}\operatorname{Re}w_f$ plus a constant and has oscillation $6t$. Each component has its own plaquette action. The comparison law shares one hidden sign over the whole torus. This obstruction concerns arguments based only on the stated zero-field response and bounded change of density. The specified Wilson law has a fixed local action and requires its own neutral-sector estimate.

## Verification and summary

**PROVED by hand, author only.** At $\beta=51/50$ the integrated Wilson law obeys $R(0)\le11/50<625/2601$. The same bound applies to sources whose endpoints are free. For every source the bound (5) covers fields of total strength at most $1/1000$ on a forest with no extra lattice edge joining two vertices of the same tree.

**PROVED obstructions.** The sixteen-link conditional inequality fails throughout the requested coupling interval. Its bad exteriors have probability bounded below independently of volume. Even its squared conditional average needs a positive, volume-independent coefficient on the exterior derivative energy. The frozen whole sheet also exceeds budget at zero field. A second obstruction concerns transfer from zero field by a bounded density change alone. Three arbitrarily weak link fields suffice to invalidate every such uniform bound for the explicit comparison family.

**ARGUED scope.** For the Wilson law itself, (6) and (7) identify the gauge-invariant plaquette response required at nonzero field. Estimate (1) controls the part that transforms at the two free endpoints. Pattern a has a nonzero horizontal field at every vertex and its total field strength grows with volume. Neither positive estimate reaches that pattern at full strength. The implication to infinite time in row 1992 still needs the supremum over the admitted fields.

The [Python replay](../ym4d-bn/check_constants.py) passed using exact fractions and the patch counts at periods six and eight. The proofs above give the counts for all periods and the rational comparisons by hand. The [Lean replay](../ym4d-bn/BNConstants.lean) provides closed natural-number checks of the arithmetic for the lead to run with Lean 4.36.0. Its trusted base on replay is `Init` and the Lean kernel using ordinary `decide`. Kernel execution and an independent check of the analysis are pending. No numerical sample or machine computation is a premise.

RESULT: PROVED by hand at beta = 51/50 for zero field (L = 11/50) and for the stated small forest fields. PROVED that the sixteen-link conditional budget fails on a volume-uniform positive-probability event for every beta in (1011/1000, 1.19). The full (BN'), (BN) and the resulting (M-1r) at this coupling remain open.
