# Repo search

**CITED.** At lane pin `3690caf34`, I searched Markdown and TeX on `origin/main` (`8b11ae2bb95e`), `pr/10114` (`f76f6c649cff`), `pr/10133` (`89faef229ff6`), `pr/10134` (`1e70c7211a2c`), and `pr/10141` (`c73ad7b177d9`). Terms included “next-scale return”, “straight-block coefficient”, “classical perfect action”, “straight-path decimation”, “perimeter suppression”, and combinations of “convolution”, “pin”, and “block kernel”. Broad passes were capped. A five-ref search for the exact row name, “terminal localization data”, a composite-pin Hessian, or a two-step straight-block coefficient returned no lines. The lane search for the two-step circle bounds also returned no match. The target-specific prior card is absent. Registry R12 concerns the downstream carry from coupling at least two to the release floor. FINISH assigns this return to row 1793. [Registry](open-registry.md) · [Prior search, §12](prior/repo-search-2026-11-08.md)

| Source hit | Exact statement and use here |
|---|---|
| PRs 10114 and 10133, `ym4d-proof/PROOF.md` 7933–7947, also `REVIEW_S22.md` 344–358 | BFT-4 asks for a depth-uniform analytic bound on the normalized classical remainder, with its marginal fixed. It is open for their map. |
| Same PRs, `ym4d-proof/FLOW.md` 4146–4156, SP-div | At the flat field and fixed momentum with nonzero first component, the 11-entry of the projected covariance grows linearly with straight-path length. This concerns a fixed momentum at tree level. FL3 reads a subtracted slope at zero momentum at finite coupling. |
| Same PRs, `ym4d-proof/REVIEW_CROSSOVER_LITERATURE_BRIDGE_ASTRA.md` 49–54 | For $M$ separately Haar-centred pivots sharing no plaquette, a fixed-coupling bound gains $(1-e^{-12\beta_W})^M$. Here the observable is a spatial moment of a log-density Hessian. |
| PR 10141, `research/ym4d/library/fp1.md` 142–168 | A curvature-preserving gradient equates the flat fibres of two block averages. Their minimum curvature cost lies between one and 256 times the coarse cost. They average over transverse starting sites. |
| Row 1754, (9)–(10), and row 1145 | Fourier multipliers of successive thin-link noises multiply. Row 1754 bounds the subtracted Hessian using a fixed head range and a terminal localization bound. It also handles Wilson interiors with a hard straight product. The present test allows the entire classical head to change range with depth. [FL1](gap-floor-fl1-astra62.md) · [Wilson interiors](gap-solve2-astra62.md) |
| Rows 1766, 1769 and 1770 | A positive-radius real $C^2$ band fails the ordered-coefficient route. At $a=y,2y$ the reported bare SU(2) enclosures are respectively $[-0.3545983,-0.3544679]$ and $[-0.3373590,-0.3257469]$. Row 1770 gives a volume-uniform $O(1/y)$ error at the identity. Both numbers awaited Lean in that note. The return concerns the full reached action. [FL2](gap-floor-fl2-astra62.md) · [Check](gap-floor-fl2-astra62-check-opus.md) · [FL2b](gap-floor-fl2b-astra62.md) |
| Rows 1783 and 1786 | LB-RHO rules out a single plaquette head with a fixed absolute remainder at large coupling for side four. SMALL-ALPHA bounds the SU(2) response of any gauge-invariant input for a single weak exponential link pin. Its proof averages over the coarse-site gauge orbit. The composed pin has a different density. [O1-STEP, §§4–7](gap-o1step-neon.md) · [Check, items 2–6](gap-o1step-neon-check-opus.md) |

On main, `research/mass-gap/library/prior/gap-lit-2.md` 26–33 records Chatterjee's open perimeter and area asymptotics for rectangular Wilson loops. This concerns a different observable. The outline index locates GL3, QC3, RF10 and RF23 in chunks 02, 07 and 19. The source passages and their scope appear under “Replacement for the return”. [Outline index](sa-index/README.md) · [Obligations](sa-index/obligations.md)

**Plan recorded at the start.** Identify the uncovered return, test the full Wilson marginal through a second block, and give either a repeat threshold or a counterexample with its scale. Check the circle and five-dimensional cases.

## The return being tested

**PROVED below.** There is no finite repeat threshold for the straight map with the row 1770 coupling. The obstruction allows the full classical head at every scale. After $O(\log(1+y_0))$ steps, the four-dimensional SU(2) Hessian readout has absolute value below $1/256$, even when the starting coupling $y_0$ is very large. Equations (3) and (7) give the bound and the step count. The contradiction concerns iteration. Equation (9) gives a separate result at the second step itself on the circle.

Write a candidate action, in negative-log units, as $F=C+4y\mathcal H_k+4y R^{\rm cl}_k+R^{\rm q}_k$. Here $\mathcal H_k$ may be the entire tree-level blocked head, $R^{\rm cl}_k$ a classical remainder, and $R^{\rm q}_k$ a quantum remainder with a fixed rooted bound. One can put the full classical minimum in $\mathcal H_k$ and take $R^{\rm cl}_k=0$. The proof tests their sum. It allows the classical interaction range to grow and drops the proposed bound on $R^{\rm q}_k$. It requires that $y$ equal the subtracted Hessian readout and that the class contain each exact image when the input readout is at or above the floor. A coordinate defined by another observable is a different return.

## The finite-volume test

**PROVED (hand argument, author only).** Use a periodic rectangular coarse lattice with all periods at least four. For the circle take equal periods in the two tested directions. Each step retains the straight product of two links and uses normalized Haar measure. Fix all scalar pin strengths before integrating that tower. They may be selected from the previous action's bulk readout. For the $j$th step write $s_j=4a_j$. Let $F_k$ be minus the log density after $k$ steps, constants included, and $H=F_k''(1)$. Let $N_c$ count coarse sites. Use row 1770's unit wave $b_q(x)=e^{iqx_1}/\sqrt{N_c}$ on direction-2 links in one Cartan colour. Write $b_0$ for its constant version and $w=4\sin^2(q/2)$. Thus $Y_k(q)=(b_q^*Hb_q-b_0^*Hb_0)/(4w)$. A single periodic member suffices to test a class which also promises return in twisted sectors.

**CITED (composition).** Conditional on the original field, each last link is its straight product times a central rotation. Different last links have independent rotations. The density of the rotation obeys $P_{j+1}=P_j*P_j*p_{s_{j+1}}$, starting with $P_1=p_{s_1}$, where the normalized single-pin density $p_s$ is proportional to $\exp(s\,\operatorname{Re}u)$. Thus the actions reached from untwisted Wilson have the exact form

$$
 e^{-F_k(V)}=\int \exp\!\left[-4y_0\sum_p(1-\operatorname{Re}U_p)\right]
 \prod_e P_k\!\left(V_e^{-1}W_{2^k,e}(U)\right)\,dU .
$$

Here $p$ runs over fine plaquettes, $e$ over final positive links, and $W_{L,e}$ is the ordered length-$L$ fine transport. All Haar measures have mass one. On SU(2), $\operatorname{Re}U=\tfrac12\operatorname{tr}U$ and a unit generator satisfies $T^2=-I$. Row 1754 proves composition and row 1145 proves the SU(2) Bessel bound. Write

$$
 z=\sum_{j=1}^k\frac{2^{k-j}}{1+s_j},\qquad \tau=e^{-z}.
 \tag{1}
$$

For $\tau\le 1/256$, every effective density $p$ has

$$
 \|p-1\|_\infty\le u=\frac{4\tau}{1-4\tau},\qquad
 \|\partial_T\log p\|_\infty\le S=24\tau
 \tag{2}
$$

for every unit Cartan generator and all its conjugates. These are the character and first derivative bounds preceding (9) in row 1754. They concern one conditional factor. A pointwise bound on mixed derivatives alone cannot be summed over an infinite lattice. [FL1, proof of (9)](gap-floor-fl1-astra62.md) · [Row 1145, §1](gap-solve2-astra62.md)

**PROVED (spatial bound for the composite density).** For $\tau\le1/256$ and dimension $d=4$ or 5,

$$
 c=(1-8\tau)^{-2}-1,\qquad
 |Y_k(q)|\ \le\ \frac{S^2c}{(1-2dc)^2}.
 \tag{3}
$$

This holds for SU(2), every fine gauge-invariant probability law, every allowed nonzero axial momentum, and every compatible torus specified above. No norm of the effective action occurs in (3).

To prove it, allow different central densities $p_e$ satisfying (2) and different transports $B_e$ on each link, conditional on data $\omega$. Their mixture must give a gauge-invariant output. Average its density over gauge transformations of the last sites. At $V=1$, conditional on $\omega$, the law of the site variables is

$$
 d\mu_\omega(g)\ \propto\ \prod_{e=xy}p_e(g_xB_e g_y^{-1})\prod_x dg_x .
$$

At general $V$ the argument of each factor starts with $V_e^{-1}$. This representation follows by a gauge change of $V$ in its invariant density and by centrality. The distribution of $\omega$ at $V=1$ includes the integral over $g$. Define $f_e$ to be the derivative of the log of its factor when $V_e=\exp(tT)$, at $t=0$. Then $|f_e|\le S$. Global left multiplication of all $g_x$ conjugates the source generator. Its conjugacy average is zero in $\mathfrak{su}(2)$, and the derivative is linear in that generator. Hence $\mu_\omega f_e=0$ for every $\omega$. For different links,

$$
 H_{ee'}=-\mathbb E_{\omega\mid 1}\operatorname{Cov}_{\mu_\omega}(f_e,f_{e'}).
 \tag{4}
$$

This uses the gauge averaging in row 1783, (5.4), for a smooth central pin of general shape. The diagonal drops out of $Y_k$.

Here is the mixing estimate at fixed $\omega$. If one neighbor of $x$ changes, just one factor in the density for $g_x$ changes. Its maximum to minimum ratio is at most $(1+u)/(1-u)=(1-8\tau)^{-1}$. After single-site normalization the likelihood ratio is at most $(1-8\tau)^{-2}$. The total variation distance is at most $c$. Write $A$ for nearest-neighbor adjacency, $P_x$ for conditional expectation in $g_x$, and $\delta_x h$ for the oscillation of $h$ at that site. Then $\delta_x(P_xh)=0$, and for $v\ne x$,

$$
 \delta_v(P_xh)\le\delta_v h+cA_{vx}\delta_x h .
$$

Indeed one term changes the integrand at $v$. The other changes the law for $g_x$ and costs its total variation times $\delta_xh$. Let $P$ be the mean of the $N_c$ site updates. Its iterates satisfy $\delta(P^n h)\le[I-(I-cA)/N_c]^n\delta h$. For $2dc<1$ the sum over sites of the oscillations of $P^nh$ tends to zero as $n$ increases. The integral of $P^nh$ is fixed, so $P^nh$ tends uniformly to that integral. Telescope $\mu_\omega[(P^nf-P^{n+1}f)h]$ over $n$. Each term is the mean over sites of a conditional covariance. The range bound on that covariance is $\delta_x(P^nf)\delta_x h/4$, by Cauchy–Schwarz and the variance bound for a bounded interval. Summing the matrix series proves

$$
 |\operatorname{Cov}_{\mu_\omega}(f,h)|
 \le \tfrac14\,(\delta h)^t(I-cA)^{-1}\delta f .
 \tag{5}
$$

This argument uses positivity on the real group and works also for the circle. It extends the single-site argument in row 1783 to the composite pin without a special Poincaré constant.

The score oscillates by at most $2S$ at either endpoint and is constant at other sites. Put $G=(I-cA)^{-1}$. Equations (4) and (5) bound each off-diagonal entry between parallel links based at $0$ and $v$ by $S^2[2G_{0v}+G_{0,v+e_2}+G_{0,v-e_2}]$. This estimate also holds with any common translate. For a shortest representative of the first coordinate,

$$
 \frac{1-\cos(qv_1)}{4w}\le\frac{\tilde v_1^2}{8}.
$$

The torus walk sum is the periodization of the infinite walk sum. A shortest squared coordinate is at most its squared unwrapped value. On $\mathbb Z^d$, $\sum_v G_{0v}=1/(1-2dc)$ and $\sum_v v_1^2G_{0v}=2c/(1-2dc)^2$. The second identity follows by differentiating $[1-c(2d-2+2\cos q)]^{-1}$ twice at zero, with a minus sign. Shifts in direction 2 leave the first coordinate fixed. The four endpoint terms and the factor $1/8$ give (3), including for the spatially averaged quadratic form if the conditional transports vary by site.

For $\tau\le1/256$, $c\le 63/961<1/15$ and $S\le3/32$. In four dimensions (3) is at most $135/50176<1/256$. In five dimensions it is at most $27/5120<1/128$. These inequalities hold before taking the bulk limit. The five-dimensional proof changes the vertex degree from eight to ten. At tree level the zero alias in the first dyadic step instead gives $Y_{\rm tree}=2y$ in five dimensions and $Y_{\rm tree}=y$ in four. The flattening at large depth is a statement about the exact compact marginal at finite input coupling. [FL1, (5)–(6)](gap-floor-fl1-astra62.md)

## The circle comparison

**PROVED.** Take the cosine Wilson action, the same $s_j$, and the same transverse test. In (1) replace $1+s_j$ by $1+2s_j$ and call the result $z_{\rm circ}$. Use $\tau=e^{-z_{\rm circ}}$. The circle multipliers are $I_{|m|}(s)/I_0(s)$, by Fourier expansion of the one-bond density. Row 1145 bounds successive Bessel ratios by comparison in their scalar differential equation. For the additional ratio $R_0=I_1/I_0$, the same series gives $R_0'=1-R_0/s-R_0^2$. Its positive stationary root $\exp[-\operatorname{arsinh}(1/(2s))]$ increases and starts as $s$, while $R_0$ starts as $s/2$. At first contact the derivative of the ratio minus the root would be negative. Thus $R_0\le\exp[-1/(1+2s)]$, using $\operatorname{arsinh}x\ge x/(1+x)$. Higher ratios satisfy this weaker bound by row 1145. The $m$th composite multiplier is at most $\tau^{|m|}$. The two Fourier sums $2\sum_{m\ge1}\tau^m$ and $2\sum_{m\ge1}m\tau^m$ give (2), including the division by $1-u$ for the score.

There is a needed correction to the circle argument in row 1783, §5.1. The rotation $\theta_x\mapsto\theta_x+\phi$ fixes $\theta_x+\theta_{B_e}-\theta_y$ on each edge. It cannot set the conditional mean of its sine to zero. Check 1786, item 3, left that argument unverified. A longitudinal gauge variation supplies the missing upper bound for Wilson. [Row 1783](gap-o1step-neon.md) · [Check 1786](gap-o1step-neon-check-opus.md)

Let $H_\omega$ be the Hessian of minus the log of the gauge integral at fixed $\omega$, and $\bar H=\mathbb E_{\omega\mid1}H_\omega$. The Hessian of minus the log of the full integral is $\bar H$ minus the covariance matrix of the conditional scores. Thus $H\preceq\bar H$, also on complex waves by testing their real and imaginary parts. At different edges (5) bounds $H_\omega$ by the same endpoint sum as above. Two exact symmetries handle the constant mode.

1. A simultaneous shift $t/2^k$ on all original direction-2 links fixes all fine Wilson plaquettes. It shifts the length-$2^k$ transports by $t$. Haar invariance and the exact convolution representation give $b_0^*H b_0=0$ at finite volume, including all holonomies.
2. At fixed $\omega$ the integral over the coarse gauges is invariant under $V\mapsto V+\nabla\varphi$ in angle coordinates. The direction-2 wave with momentum $q e_2$ is such a gradient (take real and imaginary parts). Its quadratic form in $\bar H$ is zero. Equal periods permit the same nonzero $q$ along axes 1 and 2.

Subtract this longitudinal quadratic form from the transverse one in $\bar H$. The diagonal cancels. The difference of the two cosines costs at most $w(\tilde v_1^2+\tilde v_2^2)/2$. In the spatial sum along axis 2 the two shifted endpoint terms add a further $2\sum G_{0v}$, by expanding $(v_2\pm1)^2$ on the covering lattice. Equation (5) now gives

$$
 0\le Y_k^{\mathrm{U}(1)}(q)\le
 S^2\left[\frac{2c}{(1-2dc)^2}+\frac{1}{4(1-2dc)}\right]<\frac1{32}
 \quad (d=4,\ \tau\le1/256).
 \tag{6}
$$

Indeed $1-2dc\ge1/3$, and the bracket is at most $6/5+3/4<2$. For the lower side, expand each Wilson plaquette and soft pin as $e^{s\cos t}=\sum_m I_{|m|}(s)e^{imt}$. The coefficients are nonnegative and sum to $e^s$. Each term integrates to zero or one on each hidden link. The finite-volume marginal therefore has nonnegative Fourier coefficients and takes its maximum at $V=1$. A hard straight step restricts the fine Fourier coefficients to the injective dual of the path map and preserves the same property. The smooth negative log density has a positive semidefinite Hessian there. Apply the flat shift in item 1 to obtain the lower side of (6). In SU(2), (4) and (5) already give both sides in four and five dimensions.

## No finite repeat threshold

**PROVED.** Fix $y_a<\infty$ and any finite $D\ge0$ before the cutoffs. Suppose that the proposed class contains bare Wilson at arbitrarily large $y_0$, that the parameter is the bulk limit of the stated readout, and that each input at or above the threshold returns to the class with $y'\ge y-D$. These are necessary parts of the requested return. In particular an estimate $y'=y+J+O(1/y)$ with a common constant implies this inequality above any fixed positive floor. The sign and the numerical enclosure of $J$ are unnecessary for the contradiction.

For SU(2) an upper bound on the first depth at which (3) applies is

$$
 k_*(a_1)=1+\left\lceil\log_2\!\big[6(1+4a_1)\big]\right\rceil .
 \tag{7}
$$

The first pin alone gives $z\ge2^{k-1}/(1+4a_1)$. At $k_*$ this is at least 6, and $e^6>(8/3)^6>256$ by the exponential series. All later positive stiffnesses are free. For $a_1=y_0$ or $2y_0$, $k_*=O(\log(1+y_0))$. Take an admitted $y_0$ large enough that $y_0-k_*D>\max(y_a,1)$. The claimed return would keep every one of the first $k_*$ inputs above the threshold and give $y_{k_*}>1$. But (3) gives $|Y_{k_*}(q)|<1/256$ on every compatible four-dimensional torus at every allowed nonzero axial momentum. The same bound holds for any claimed bulk limit. The order of choices is $D,y_a$, then $y_0,k_*$, then arbitrarily large compatible tori. There is no choice of head or its range in this test.

For Wilson data the conclusion even allows hard straight pins. For $L=2^k\ge5$, condition on the exterior of the $L-2$ interior fine links in each final path. Row 1145 proves their joint conditional independence. Their one-link laws are translates of central Wilson densities with parameters at most $2(d-1)\beta_0$, since this many plaquettes meet one link. The independent products therefore have the same conditional representation with edge-dependent densities and centers. Additional central pin noises only decrease the character bounds. Thus the exponent in (1) can be increased by $(L-2)/(1+8(d-1)y_0)$, with a hard pin contributing zero to the pin sum. The SU(2) test applies in $d=4,5$ with no assumption on the initial stiffness. On the circle the denominator for this extra term is $1+16(d-1)y_0$, by the bound on $R_0$. The full Wilson mixture keeps the flat shift in (6). In particular the circle also fails any bounded-drop return from unbounded bare coupling. For five-dimensional SU(2), even a proposed tree-sized lower law $y'\ge 2y-D$ fails on iteration. At fixed depth and fixed positive ratios of pin strength to bare coupling, its tree slope doubles per dyadic step. [Wilson interior estimate](gap-solve2-astra62.md) · [FL1, hard-product version of (9)](gap-floor-fl1-astra62.md)

**PROVED (finite starting band).** Given a finite $y_0$ and $y_0-k_*D>1/256$, a return valid up to exit must have

$$
 y_a>y_0-(k_*-1)D .
 \tag{8}
$$

Otherwise it forces all $k_*$ steps. For a numerical example take the *bare* sufficient threshold of row 1770, $y_0=2^{2^{41}}$, either of its pins, and a proposed maximum drop $D=1$. Then $6(1+4a_1)<64y_0$, so $k_*\le 2^{41}+7$. The proposed floor would have to exceed $2^{2^{41}}-(2^{41}+6)$. The example uses $D=1$ to price a bounded band. The impossibility for unbounded input holds for every fixed $D$. The five-dimensional bound replaces $1/256$ by $1/128$. For the circle replace $4a_1$ by $8a_1$ in (7) and $1/256$ by $1/32$ in (8).

## What happens at step two

**PROVED (ordered two-step reduction).** Write $J^G_{L,d}(\eta)$ for the bare, single straight-path output coefficient at path length $L$ in dimension $d$, with pin strength $\eta\beta_0$ and $\beta_0=4y_0$. Take the order-one term at fixed torus and momentum first. Subtract the constant-wave Hessian and pass to the bulk and small-momentum limit as in row 1770. Write $\alpha_1=a_1/y_0$ and $s_2=\lambda_2\beta_0+t+o(1)$, with $\alpha_1,\lambda_2>0$ and $t$ fixed. In four dimensions the rule $a_2=\alpha_2 y_1$ gives $\lambda_2=\alpha_2$ by the bare estimate of row 1770.

For either $G=\mathrm{SU}(2)$ or $G=\mathrm{U}(1)$ the two successive dyadic blocks have the same **total ordered coefficient** as a single length-four Wilson block of stiffness

$$
 \eta=(2/\alpha_1+1/\lambda_2)^{-1}.
$$

More precisely, the difference of their order-one readouts, after subtraction and division by $4w$, is $O(w)$ uniformly in the torus for small nonzero $q$. The assertion about equality of limits holds whenever the direct coefficient has a limit. This comparison permits the full intermediate classical action. The individual **second** correction in four dimensions is therefore $J^G_{4,4}(\eta)-J^G_{2,4}(\alpha_1)$. To repeat the first coefficient with an error that tends to zero would require $J^G_{4,4}(\eta)=2J^G_{2,4}(\alpha_1)$. With the same pin ratio at both steps, the direct stiffness is $1/3$ for $a=y$ and $2/3$ for $a=2y$.

**Circle values at step two.** Row 1770, (3)–(4), encloses the first decrement by hand. Row 1783, (7.3), encloses the side-four decrement for *every* positive stiffness by $[255/4096,1/16]$. By the two-step reduction this last interval is for the total drop. Subtract the upper first endpoint from $255/4096$ and the lower first endpoint from $1/16$. This gives

$$
\begin{array}{c|c|c}
 \alpha_1 &\text{first ordered decrement}&\text{second ordered decrement}\\ \hline
 1 &[263/4352,\ 79/1280]&[11/20480,\ 9/4352]\\
 2 &[383/6400,\ 47/768]&[13/12288,\ 17/6400].
\end{array}
 \tag{9}
$$

The intervals for consecutive steps are disjoint. This compares the ordered coefficients. A uniform finite-coupling error for the isolated second circle step would be a further result. [Bare circle coefficient](gap-floor-fl2b-astra62.md) · [Side-four coefficient](gap-o1step-neon.md) · [Check 1786, item 5](gap-o1step-neon-check-opus.md)

**Proof of the reduction.** Write $Q_1,Q_2$ for the two straight link sums, $Q_4=Q_2Q_1$, $A$ for the fine angles, and $B$ for the intermediate angles. The tree cost, with its common factor removed, is

$$
 \|DA\|^2+\alpha_1\|B-Q_1A\|^2+\lambda_2\|b-Q_2B\|^2 .
$$

Disjoint rows give $Q_2Q_2^*=2I$. Minimize in $B$. For $r=b-Q_4A$ the minimizing mismatches and remaining cost are

$$
 B-Q_1A=(\eta/\alpha_1)Q_2^*r,\qquad
 b-Q_2B=(\eta/\lambda_2)r,\qquad
 \|DA\|^2+\eta\|r\|^2 .
 \tag{10}
$$

The normal equation $\alpha_1(B-Q_1A)=\lambda_2Q_2^*(b-Q_2B)$ verifies all three expressions. On the minimizing fine field for the unit axial wave, $\eta r=h_\eta^{(4)}(w)b$. Hence $\|r\|=O(w)$ and $r=0$ for the constant wave, by L4-TREE. The bound is uniform over compatible tori.

The full group pin needs a second check. At one final edge its exact density is the convolution of two first pins and one second pin. Condition on their product $\exp X$ and eliminate the first two group rotations. The leading loss is the minimum of

$$
 \alpha_1\big[s(u)+s(v)\big]+\lambda_2 s\big((uv)^{-1}\exp X\big),
 \qquad s(U)=1-\operatorname{Re}U .
$$

Here $\operatorname{Re}U$ is the scalar part of the unit quaternion or circle element. At $X=0$ the only zero has $u=v=1$. Its Hessian is positive because the first two losses already control both tangent variables. The implicit function theorem gives a smooth minimizing branch. Compactness excludes competing minima near zero. Denote the minimized loss by $f(X)$, and its order-one contribution to the negative log density by $l(X)$, up to an additive constant. The latter consists of half the log determinant of the two-rotation Hessian, the local Haar factors, and $t$ times the last pin loss at the minimum. These functions are smooth, central, and even in $X$. For SU(2) an element is conjugate to its inverse. On the circle change both rotation angles to their negatives. The tree calculation (10) on this edge gives

$$
 f(X)=\eta s(\exp X)+O(|X|^4),\qquad l(X)=l(0)+O(|X|^2).
$$

These are single-edge functions. Their Taylor coefficients are independent of the fine torus.

For the remaining fine integral, use a forest with roots at final sites. Zero loss requires flat fine plaquettes and unit transports on all final edges. Its periods are trivial. A fine gauge change equal to one at the final roots thus gives the identity on the slice. The linear version gives a positive sliced Hessian at zero. At fixed volume the local saddle is smooth. After translation to that saddle, the excess loss and its first two background derivatives vanish to second order in the fluctuation. A Gaussian bound after rescaling justifies taking those derivatives in the Laplace formula. Off the local chart compactness gives a positive loss gap. One may do this on the joint integral: at its saddle the Schur determinant identity factors the joint Hessian determinant into the auxiliary pin determinants times the fine Hessian determinant for the minimized loss. This accounts for the order-one term $l$ with the same normalization for each edge.

To compare the fine determinants, set $R_e=\log(V_e^{-1}W_{4,e})$ near the flat point. The added classical term $f(R_e)-\eta s(\exp R_e)$ starts at degree four. The two fine saddles therefore have the same derivatives through order two in $b$: their stationarity equations agree through order two and their sliced linearization is invertible. The local fine Haar density evaluated at the saddle also has the same two derivatives. The background derivative of the pin residual at the flat point is $-r_e$. In the second derivative of half the log determinant, the terms with two first derivatives of the precision agree, since the change of action has zero third derivative at the flat point. Only its quartic term can enter. Its two fine legs at $e$ are $Q_{4,e}$ and its two background legs are $r_e$. If $C$ is the common fine covariance on the slice, the absolute trace of this change is bounded by

$$
 C_f\sum_e |r_e|^2\operatorname{tr}(Q_{4,e} C Q_{4,e}^*)
 \ \le\ C_f\,\frac{\dim G}{\eta}\|r\|^2 .
$$

Here $C_f$ depends only on the fourth derivative of the single-edge difference at zero. The bound on each trace follows from $C^{-1}\succeq\eta Q_4^*Q_4$ in the common quadratic cost. Terms from higher derivatives of the residual have too high a degree to enter this quartic comparison. The second derivative of $\sum_e l(R_e)$ costs at most $\|l''(0)\|\|r\|^2$, since $l'(0)=0$. Polarization gives the same bounds for the real and imaginary parts of the wave. They vanish at the constant wave and are $O(w^2)$ before division by $4w$. This proves the reduction, including both charged SU(2) colours.

**Dimension and scope.** In five dimensions the zero alias of a straight path of fixed length $L$ has squared multiplier $L^2/L^5$ and fine inverse $1/[4\sin^2(q/(2L))]$. Its product is $1/(Lw)+O(1)$. The other surviving aliases stay bounded near zero. Finite inverse pin stiffness adds a bounded term, so the tree slope is $L$ in five dimensions and 1 in four. This also gives $\|r\|=O(w)$ in (10) for five dimensions. The ordered comparison of the two pins with a single pin thus holds there. The comparison with the natural second tree value $2y_1$ would subtract twice the first ordered coefficient from the length-four coefficient. In four-dimensional SU(2) the Cartan-neutral trace agrees with the circle trace at a Cartan saddle. The charged plane adds its own trace. The sign and size of the isolated second SU(2) increment remain open here. The finite-coupling contradiction in (7) already covers the sum of all three colours. [FL2b, (5)–(8)](gap-floor-fl2b-astra62.md) · [L4-TREE, §§7.1–7.2](gap-o1step-neon.md)

## Replacement for the return

**PROVED (finite-depth statement).** Keep the exact path length, composite density, fine Wilson law, and total mass. For a specified deterministic sequence of pins these data give every reached marginal by the convolution before (1). Integrating a normalized kernel gives one for each input. Thus the full mass in each sector and time extent survives exactly. On a run with existing bulk readouts and $k=k_*(a_1)$, telescoping gives

$$
 \max_{1\le j\le k}(y_{j-1}-y_j)\ \ge\ \frac{y_0-1/256}{k}
 \qquad\text{for 4D SU(2)} .
 \tag{11}
$$

One must allow a drop of this size or end the claimed weak run earlier. The circle has $1/32$ at its depth from (6). Five-dimensional SU(2) has $1/128$ at the depth in (7). Each statement concerns the field Hessian. Sector masses can carry information even when this particular Hessian is small.

**CITED (another block map).** Ethan Sussman and Levent Alpoge, with Claude and Codex, use Tadeusz Bałaban's background-field method. At the supplied source revision `31a47c543775`, their QC3 takes straight transports from all starting sites of the block, closes each with contour transports, and averages logarithms. Their GL3 gives the SU(2) character multiplier used in (1). RF10 requires an actual lattice trace and control of its finite parts. RF23 gives a cumulative drift bound on a formed prefix and names analytic closure as a separate hypothesis. CA-I 4136–4207 cites the small-field theorem for its hereditary analytic class, with the CMP 109 and 116 thresholds chosen after its other constants. CA-II 27042–27069 and 27108–27118 give the conditional cumulative one-loop law and explicitly leave the individual signs open. Those are results about their own fields and coefficient. The same starting-site average in the circle has linear angles in its regular chart. The powers and coefficient in RF10 refer to four dimensions and $N\ge2$. [Outline GL3](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2197-L2231) · [QC3](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L7963-L7987) · [RF10](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L20348-L20363) · [RF23](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L20760-L20779) · [CA-I](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L4136-L4207) · [CA-II](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_II.tex#L27042-L27118) · [Bałaban source record, §3](lit-balaban.md)

**ARGUED.** For a long weak flow one can instead test fields averaged over transverse starting sites, or an observable that also reads the integrated fields. The disjoint-string convolution used in (1) then needs a new analysis. The other three repairs in row 1783 remain relevant to a proposed analytic class. One needs global real control on remainders, sufficient stiffness for the chosen kernel, and access to fine bad plaquettes inside a coarse cell. Check 1786 locates the frozen chimney's frustration on a fine plaquette. Its small-$\alpha_0$ exclusion for the side-four exponential pin reaches $3/20$ for the stated order-one window. Choosing $\alpha_0$ above that value or moving the full classical action into the head leaves (3) intact for the repeated straight map. **GUESSED.** An averaged block with its own running coordinate could admit an explicit moderate floor. Its coefficient, finite-coupling errors, and analytic return require proofs for that map. The circle and the five-dimensional theory would require their own drift laws. [Repairs and their scope](gap-o1step-neon-check-opus.md)

## Ladder update

- **FLOOR FL3 — PROVED obstruction, author only.** For the repeated dyadic straight map and the row 1770 Hessian coupling, no finite $y_a$ supports a cutoff-independent bound on the drop per step from arbitrarily large bare Wilson inputs. Equation (8) gives a necessary floor on a finite starting band. The sign of the isolated second SU(2) increment remains open here.
- **SU2 S3 — this straight-path return is excluded.** A carry with a different block or readout remains open, as does the isolated side-four order-one step above the exclusion in check 1786. Integrating the normalized pin preserves each unnormalized sector mass. These estimates supply no bound on the neutral purity. In the circle the second ordered decrement already differs from the first. In five-dimensional SU(2) the exact large-depth estimate also conflicts with repeated classical growth.
- **Evidence.** All new inequalities above have written hand arguments. No computation supplies a proof step and no Lean proof or independent check was run for this row. The row 1791 check and row 1792 Lean enclosure files are absent at this pin. Row 1770 records its two SU(2) enclosures as pending kernel verification. Neither numerical enclosure is a premise of (3)–(8) or (11). This research note grants no status.

RESULT: No finite repeat threshold exists for the dyadic straight Wilson marginal with the row 1770 Hessian coupling and uniformly bounded steps. At depth (7) the 4D SU(2) readout has absolute value below 1/256 on every compatible torus. Equation (8) prices finite runs, and (9) separates the first two ordered circle decrements.
