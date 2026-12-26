# Repo search

**CITED.** Lane pin `f89115df4392`. The Markdown and TeX searches used `origin/main` (`8b11ae2bb95e`), `pr/10114` (`f76f6c649cff`), `pr/10133` (`89faef229ff6`), `pr/10134` (`1e70c7211a2c`) and `pr/10141` (`c73ad7b177d9`). Terms included “repeat threshold”, “two-sided decrement”, “starting-site QC3”, “averaged logarithms”, “straight-path decimation”, “Wilson-matched plaquette”, “tilted open-box”, “protected star” and “quartic cooling”. The final search for coarse Bianchi row norms, a QC3 plaquette fit and a quartic star flow returned no lines.

| Relevant hit | Statement and use |
|---|---|
| PRs 10114/10133, `ym4d-proof/CODEX_REVIEW_LARGE.md:243` and `FLOW.md:4146` | A logarithmic mean and an arithmetic transporter mean differ. At a fixed nonzero axial momentum the straight-path free covariance grows with path length. Its transverse average has a product of Dirichlet factors at the identity. This concerns the linear map. |
| Main and PR 10141, `research/ym4d/library/fp1.md:142–168` | A gradient equates the two flat-fibre minima. The coarse curl has two tent factors, row sum $L^2$ and column sum $L^{-2}$ in 4D. We use its curvature row. [FP1](fp1.md) |
| PRs 10114/10133, `ym4d-existence/EXISTENCE.md:1374` and `ym4d-proof/PANEL_P3.md:64` | These credit Sourav Chatterjee for the leading $U(N)$ free energy. Row 1143 gives the SU(2) open-box comparison. Row 1151 (22) tilts one *fine* plaquette orientation. Its (24) compares bounded Lipschitz tests of fine face radii. The QC3 response also reads their relative colour directions. [Row 1143](gap-solve-astra62.md) · [Row 1151](gap-solve5-astra62.md) |
| Lane PS8sel, after (20) | On a periodic thermodynamic subsequence the 4D circle curvature has Gaussian moments with exact-curl covariance. Its nonabelian theorem takes a planar limit. We use the circle result to check the variance bound below. [PS8sel](gap-largen-ps8sel-astra62.md) |

The “protected plaquette” hit at line 538 of `NATIVE_INTERACTING_WEYL_PROTECTED_PATHS_BOUNDED_THEOREM_NOTE_2026-09-13.md` on all five refs concerns Weyl paths at a boundary. The registry assigns hereditary closure to S12, the Gaussian coefficient to OL-TRANSFER, and downstream Wilson carry to R12. FLOOR assigns FL3c here. The target prior and the row 1798 check are absent at this pin. The four supplied TeX hashes match the record for `31a47c543775`. [Earlier search, §12](prior/repo-search-2026-11-08.md) · [Registry](open-registry.md) · [Source hashes](arr.md) · [Outline index](sa-index/README.md) · [Indexed obligations](sa-index/obligations.md)

**Plan saved at the start.** Check the earlier exclusions, test the full map against its local readouts, construct an alternative if possible, and check both group and dimension.

## Full QC3 with a Wilson plaquette fit

**PROVED by hand.** For any fixed odd $L\ge3$, full QC3 in four-dimensional SU(2) sends either plaquette reading of row 1796 to $Y'>(7/5)y_0$ in one step. Here $y_0=\beta/4$. This holds for all sufficiently large $\beta$ on every periodic rectangle whose coarse sides are at least $3\lceil(\log\beta)^2\rceil$. In particular a volume-uniform or bulk decrement fails already on bare Wilson. Both the circle test and the five-dimensional test follow below. Another local block has an exact decrement with floor $1/2$.

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex, use Tadeusz Bałaban's background-field method. Their odd-$L$ map first takes the contour mean inside each block. It closes the length-$L$ straight segment from every starting site against its reference transport. It exponentiates the mean of those logarithms and restores the reference. Off the small-curvature chart it averages intrinsic path logarithms when defined, and otherwise uses the straight transport. All three rules are included below. At the identity the reference derivative cancels. The central crossing derivative in QC16 is $L^{-3}I$ in 4D. The equal-start twin in $d$ dimensions gives $L^{1-d}I$. The two contour terms in QC15 form a coarse gradient. A plaquette curl removes them. The tent weights for the resulting curvature already occur in FP1 and in WI15. [Outline at `31a47c543775`, 7049–7082](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L7049-L7082) · [QC1–QC3](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L7957-L7987) · [QC15–QC16](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L8167-L8199) · [WI15](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L8946-L8958) · [FP1, Lemma 4](fp1.md)

Take the hard pushforward $\nu=\mathcal M_\#\mu_\beta$ of the full periodic Wilson law. Use normalized Haar measure and $s(U)=1-\operatorname{Re}U$ in circle or unit-quaternion coordinates. On SU(2), $\operatorname{Re}U=\tfrac12\operatorname{tr}U$. The norm $|U-1|$ is the Euclidean norm, so $s(U)=|U-1|^2/2$. On a finite torus $\Lambda$ let $e_\Lambda(t)$ be the bare mean plaquette loss at Wilson weight $e^{-t\sum_p s(U_p)}$. Match a measured loss $a$ to $Y=e_\Lambda^{-1}(a)/4$ on the current torus, as in row 1796. The bare curve has derivative $-\operatorname{Var}_t(\sum s)/\#p<0$. The endpoint conventions are $Y=+\infty$ at zero loss and $Y=0$ at loss at least one. The unmarked measurement is the mean of $s(V_p)$. The marked one weights that loss by $1+s(U_{\square(p)})/2$ and divides by the mean mark. Here $\square(p)$ is the fixed nearby fine plaquette of row 1796. Initially both use the unmarked Wilson calibration. [Plaquette readouts in row 1796](gap-floor-fl3b-astra62.md)

**Family and quantifiers.** Fix $d\in\{3,4,5\}$, $G=\mathrm U(1)$ or $\mathrm{SU}(2)$, and $m=\dim G$. Fix $L$ and a single rule for all volumes and couplings. Require covariance under gauge changes and coarse translations. Each output plaquette reads a fixed finite rectangular patch that contains its four bond stencils. The block is Borel and maps the identity field to a flat field. Its output plaquette is $C^2$ in a link chart at the identity. Suppose the linear term of its plaquette logarithm is $(TDX)_p$ in each colour. Here $D$ is fine curl and $T$ has fixed, finite rows translated with the blocks. Assume $\|w_p\|_2^2\le\kappa$ for each row $w_p$ of one such representation. The marks may be any bounded gauge-invariant local functions at least one, translated with the blocks, with value one and bounded first derivative near the identity.

For each fixed $r>0$ with $r\kappa<2/d$, there exists $\beta_*$ with the following property. For all $\beta\ge\beta_*$ and all fine periods $L n_i$ with $n_i\ge3\lceil(\log\beta)^2\rceil$, either fit gives $Y'>r y_0$. If $\kappa<2/d$, choose $r>1$. Given any finite floor $y_a$ and allowance $D_0$, take $y_0\ge y_a$ so large that $(r-1)y_0>D_0$. Then even $Y'\le y_0+D_0$ fails. The class may admit unrestricted action remainders and exact sector masses.

**The row norm.** For QC3 the coarse curl telescopes the four sides of a translated $L\times L$ square, then averages over the $L^d$ translates. In each plaquette direction the weight counts overlaps of two length-$L$ intervals. In every other direction it counts one interval. The unnormalized tent has squared sum $L^2+2\sum_{j=1}^{L-1}j^2=L(2L^2+1)/3$. With the starting-site factor $L^{-d}$ this gives exactly

$$
 \kappa_d(L)=L^{4-d}\frac{(2+L^{-2})^2}{9}. \tag{1}
$$

For $d=4$, even this row has $\kappa_4(L)\le361/729<1/2$. The circle has the same derivative. In the five-dimensional equal-start analogue use $L^5$ starts and the coordinate-order contours in five axes.

**PROVED — the six faces improve the bound.** Write $w$ for one row in the $\mu\nu$ plane and $u=\|w\|^2=\kappa_d(L)$. For each of the $t=d-2$ transverse directions $j$, take the oriented sum $v_j$ of the six rows on the coarse cube in directions $\mu,\nu,j$. Choose its sign so that $w$ has coefficient $+1$. Then $v_j DX=0$ for every link variation, by the boundary-of-a-boundary identity on the coarse field. Opposite faces with the same orientation have disjoint support in their normal coordinate. Each of their starting intervals has exactly $L$ sites. Distinct orientations use distinct fine plaquette coordinates. Hence $\|v_j\|^2=6u$ and $\langle w,v_j\rangle=u$. For $i\ne j$ the only common orientation is $\mu\nu$. Its two displaced faces and the original face are pairwise disjoint. Thus $\langle v_i,v_j\rangle=u$. The row $w-(t+5)^{-1}\sum_jv_j$ gives the identical linear response on every curl. Its squared norm is

$$
 \kappa=\frac{5}{d+3}\,L^{4-d}\frac{(2+L^{-2})^2}{9}. \tag{2}
$$

Enlarge the fixed patch to contain these cubes. In four dimensions (2) permits $r=7/5$, since $(7/5)(5/7)(361/729)=361/729<1/2$. In five dimensions it permits $r=5L/4$, since $(5L/4)(5/8)(361/(729L))<2/5$. Thus the five-dimensional plaquette reading even exceeds the engineering value $L y_0$ by a fixed fraction. In three-dimensional compact U(1) it gives $Y'>(3/(2L))y_0$ for the corresponding equal-start map, since $(3/2)(5/6)(361/729)<2/3$. This last comparison is to $y_0/L$.

## From the local derivative to the Wilson law

**PROVED.** Put $A=\sum_p s(U_p)$ and let $a'$ denote the output loss per coarse plaquette, with either mark convention. For the tori in the theorem we prove

$$
 \limsup_{\beta\to\infty}\ \sup_n\,\beta a'\le \frac m2\kappa,
 \qquad \lim_{\beta\to\infty}\ \sup_n\left|r\beta e_{\Lambda_n}(r\beta)-\frac md\right|=0 . \tag{3}
$$

Here $\Lambda_n$ is the *coarse* torus with sides $n_i$, and $r>0$ is fixed. Then $r\kappa<2/d$ gives $a'<e_{\Lambda_n}(r\beta)$ eventually, uniformly in $n$. Wilson matching on the coarse torus gives $Y'>r\beta/4$. This proves the first-step assertion once (3) is established. Taking $n$ arbitrarily large also tests any volume-independent limit. If a strict bound in the limit is needed, choose a slightly larger admissible $r$ first.

**CITED — comparison on an open cube.** Row 1143, §7, gives the open-cube Gaussian comparison, the cost to join cubes and the bare pressure slope for four-dimensional SU(2). Its check confirms (14)–(16). The method uses weak-coupling free-energy comparison, credited there to Sourav Chatterjee. We reuse the bare comparison. The new estimate adds the actual coarse observable *only inside the cubes*. Jensen’s inequality then bounds its Wilson expectation. We give the needed bounds for both groups and all three dimensions. [Row 1143, §7](gap-solve-astra62.md) · [Check of (14)–(16)](gap-solve-check-opus.md) · [Earlier fine-orientation tilt](gap-solve5-astra62.md)

**Local domination.** Write $H_p=A_p s(V_p)$ for an interior output plaquette, with $A_p=1$ in the unmarked case. On its fixed rectangular patch let $A_{\rm patch}$ be the sum of fine losses. In a tree gauge on that patch each remaining link is the product of a bounded number of conjugated face matrices or their inverses. To see this, contract its loop to the tree root by exchanging adjacent coordinate steps and cancelling opposite edges in the rectangle. Each exchange inserts one such face. There are finitely many fixed paths. The triangle inequality and $|U-1|^2=2s(U)$ give $\max_e |U_e-1|\le C\sqrt{A_{\rm patch}}$ in that gauge. For small $A_{\rm patch}$ the local chart and the first derivative bound give $H_p\le C A_{\rm patch}$. For the remaining values use boundedness of the mark and $s\le2$. Gauge invariance makes the estimate valid in any frame. Each fine plaquette belongs to a bounded number of translated patches. Thus, for every open cube and any set $I$ of rows whose patches lie inside it,

$$
 0\le \sum_{p\in I}H_p\le C_* A_{\rm box}. \tag{4}
$$

All constants hereafter may depend on the fixed map, $d$ and $L$. They are independent of the box side $B$, the number of boxes and $\beta$. Equation (4) is where the proof handles every off-chart branch of QC3.

**The bare denominator.** First prove (3) for cubes with coarse side $n$ a multiple of $B=L\lceil(\log\beta)^2\rceil$, $n\ge3B$. Use open cubes with $B^d$ vertices. Fix a coordinate tree. It uses each positive $i$-link whose starting coordinates below $i$ are zero. The remaining scalar link count is $b_B=(d-1)B^d-dB^{d-1}+1$. Let $D$ now denote the open-cube curl on those variables, $K=D^*D$, and $h_G$ the normalized Haar density at zero in Lie algebra coordinates. Fix $0<c_1<c_2$. For $c_1\beta\le s\le c_2\beta$ put

$$
 G_B(s)=h_G^{b_B}(2\pi/s)^{mb_B/2}(\det K)^{-m/2} .
$$

For an open non-tree $i$-link take the smallest $j<i$ for which $x_j>0$. In the $ji$ plaquette one unit back, the two $j$-links are on the tree. It compares the chosen link to its predecessor along $-e_j$. After at most $dB$ comparisons one reaches a tree link. The faces in this path are distinct. Cauchy–Schwarz gives $\max|U_e-1|^2\le C B A_{\rm box}$. Its linear version gives $\|X\|^2\le C B^{d+1}\|DX\|^2$. Counting the faces at a link gives $K\le C I$. Both bounds hold with additional links fixed at one, or zero in the linear case. In tree gauge, Haar on the remaining links is product Haar. Indeed, conditional on the tree links, the change at every remaining bond is multiplication on the left and right by fixed group elements.

Set $\eta=\beta^{-1/4}$. Outside $\max|\log U_e|\le\eta$ the open integral has cost at least $c s\eta^2/B$ in the exponent. This dominates $C B^d\log\beta$, an upper bound on $-\log G_B(s)$. Inside, the fine plaquette equals $1+(DX)_p$ up to $C\eta\sum_{e\in p}|X_e|$. The action differs from $\|DX\|^2/2$ by at most $C\eta B^{(d+1)/2}\|DX\|^2$. The product Haar density differs from $h_G^{b_B}$ by a factor between $\exp(-C b_B\eta^2)$ and one. The Gaussian assigns probability at most $C b_B B^{d+1}/(s\eta^2)=o(1)$ to the omitted cube complement, by its coordinate variance bound. A relative change $o(1)$ of its precision changes its log integral by $o(B^d)$. These estimates give $\log Z_{\rm box}(s)=\log G_B(s)+o(B^d)$. They hold for the principal submatrix of $K$ with additional links fixed. This is row 1143's comb-tree proof with $m$ real colours and $d$ axes.

For a periodic cube tiled by $M$ such boxes let $F(s)$ be its log partition function per fine site. Dropping the crossing plaquettes gives an upper bound. For the lower bound put each joining link and each free boundary-tangent link within distance $s^{-1}$ of one, after fixing the trees. This costs at most $C(1+\log s)B^{d-1}$ in the negative log per box, since each small Haar ball has mass at least $c s^{-m}$. Setting those links to one gives a comparison field with every crossing plaquette equal to one. In the original field the change to any face matrix is at most the sum of its changed bond distances. With $\epsilon=s^{-1/4}$ use $(a+b)^2\le(1+\epsilon)a^2+(1+\epsilon^{-1})b^2$. Thus the exponent costs at most the interior action at $s(1+\epsilon)$ on the comparison field plus $CM B^{d-1}(1+\epsilon^{-1})/s$. Freezing $O(B^{d-1})$ links in $G_B$ costs $O(B^{d-1}(1+\log\beta+\log B))$ in its log. In fact each eigenvalue of the Schur complement on the frozen coordinates lies between $c B^{-d-1}$ and $C$, by minimizing the quadratic form over the free coordinates. The per-box errors are $o(B^d)$. Hence, uniformly in $M$,

$$
 F(s)=B^{-d}\log G_B(s)+o(1). \tag{5}
$$

Apply (5) to the coarse bare cube, which also tiles, with the same $B$ at $s=r\beta$ and $(1\pm h)s$, $0<h<1$. The determinant and the Haar factors cancel in the secants. Convexity bounds $sF'(s)$ between $[F(s)-F((1-h)s)]/h$ and $[F((1+h)s)-F(s)]/h$. First send $\beta$ to infinity, then $h$ to zero. Since $b_B/B^d\to d-1$, both bounds tend to $-m(d-1)/2$. Dividing $-F'(s)$ by the number $d(d-1)/2$ of plaquettes per site gives the second assertion of (3).

**The tilted numerator.** Select all orientations at each coarse base point whose common enlarged patch fits inside one open box. Use the same translated set in every box. Let $J$ be the number of selected plaquettes per box. Then $J/B^d\to {d\choose 2}/L^d$. By translation invariance the expected selected sum divided by $MJ$ equals the full orientation-averaged numerator of the loss. The denominator for the marked reading is at least one. If $K_0$ is a uniform bound on $\|T\|^2$, fix $\lambda>0$ with $\lambda\max(C_*,K_0)<1/2$. Such a $K_0$ exists by finite range and bounded row and column sums. Tilt the fine weight by $\exp(\lambda\beta\sum_{\rm selected}H_p)$. Drop only crossing *bare* plaquettes to bound its integral above by a product of open integrals. Equation (4) bounds the open action after subtraction below by $A_{\rm box}/2$.

On the small link chart let $T_I$ be the rows of $T$ for the selected faces of one box. Taylor's formula gives the error $C\eta\sum_{e\in\mathrm{patch}(p)}|X_e|$ after the linear term in $V_p-1$. Bounded overlap and the tree estimate bound the $\ell^2$ norm of these errors by $C\eta B^{(d+1)/2}\|DX\|$. The mark differs from one by $O(\eta)$ there. Expanding the square $|V_p-1|^2/2$ therefore gives

$$
 A_{\rm box}-\lambda\sum_{p\in I} H_p
 =\tfrac12\big(\|DX\|^2-\lambda\|T_I DX\|^2\big)+o(1)\|DX\|^2 . \tag{6}
$$

The error is uniform on this chart as $B=L\lceil(\log\beta)^2\rceil$. The displayed quadratic term is at least $\|DX\|^2/4$. Outside the chart use (4). The off-chart tail is at most $\exp(-c\beta\eta^2/B)$. Inside the chart, (6) and the Haar bound compare the integral to the tilted Gaussian, with log error $o(B^d)$. The partition function in the denominator integrates all torus holonomies.

Write $P=DK^{-1}D^*$, the orthogonal projection onto the scalar exact curvatures in the open cube. Relative to $G_B(\beta)$ the Gaussian log integral changes by $-(m/2)\log\det(I-\lambda T_I P T_I^*)$. Indeed the change of variables $K^{1/2}X$ makes $DK^{-1/2}$ an isometry, and the two Gram matrices have the same nonzero eigenvalues. Every eigenvalue of $T_I P T_I^*$ is in $[0,K_0]$. Its trace is at most $\sum_{p\in I}\|w_p\|^2\le J\kappa$. Since $-\log(1-\lambda z)\le\lambda z/(1-\lambda K_0)$ on that interval, Jensen's inequality and the bare lower bound (5) give

$$
 \lambda\beta MJ a'\ \le\ \log\mathbb E_\beta
 e^{\lambda\beta\sum_{\rm selected} H_p}
 \ \le\ M\left[\frac{m\lambda J\kappa}{2(1-\lambda K_0)}+o(B^d)\right]. \tag{7}
$$

Divide by $\lambda M J$. Take $\beta\to\infty$ at fixed $\lambda$, then $\lambda\downarrow0$. This proves the first assertion of (3). All error bounds survive the supremum over the admissible $n$. Changing from quaternions to circle angles changes the Haar volume power to $m=1$. Changing dimension changes the tree length, the number of plaquettes per site and the row norm as shown above. This proves the stated twins by the same finite-volume argument.

**PROVED — general periods.** The common multiple in the cube proof can be removed. Put $b=\lceil(\log\beta)^2\rceil$. Partition each coarse period $n_i\ge3b$ into intervals of lengths between $b$ and $2b$. Take $\lfloor n_i/b\rfloor$ intervals and distribute the remainder. Use their products on the coarse torus and the $L$-fold dilates on the fine torus. Each rectangle $R$ has aspect ratio at most two. In (5) use its own $G_R(s)$ and sum the logs over rectangles. Its free link count is $(d-1)|R|-|R|\sum_i|R_i|^{-1}+1$, where $|R_i|$ is the side in direction $i$. The tree path bound uses $d\max_i|R_i|$. The boundary count is $O(|R|/b)$ and the selected row count is ${d\choose 2}|R|/L^d+O(|R|/b)$ on a fine rectangle. Thus the log errors above are $o(|R|)$ uniformly in its shape. In the bare secants keep the *same partition* at the three couplings, so every rectangle's determinant cancels. In (7) sum the individual $J_R$ and errors. This proves (3) uniformly for all these periodic rectangles.

**CITED and PROVED — a circle check.** PS8sel, after (20), identifies the 4D compact U(1) thermodynamic weak-coupling limit of $\sqrt\beta\sin\theta_p$ with a Gaussian field. Its covariance $P_{\rm ex}$ projects onto the closure of the square-summable curl range. That proof bounds every fixed moment of $\sqrt\beta|1-U_p|$. In the local tree gauge, the coarse plaquette equals one plus its linear curvature term up to $O(\sum_{\rm patch}|1-U_p|^2)$. This follows from Taylor's formula and the tree bound, also for replacing fine linear curls by $i\sin\theta_p$. Outside the chart some fine face exceeds a fixed loss. The higher moments then make the contribution to the scaled second moment tend to zero. Hence the unmarked $\beta a'$ has limit $\tfrac12 w P_{\rm ex} w^*$ per orientation on that subsequence. The cube corrections annihilate curls, so (2) bounds this by $\kappa/2$. This checks the circle sign through the limiting field. [Circle limit in PS8sel](gap-largen-ps8sel-astra62.md)

## What the three exclusions share

**PROVED — necessary scale dependence.** A two-sided step with a fixed floor and bounded decrements requires $Y_j/y_0\to1$ at *every* depth $j=o(y_0)$ from bare Wilson as $y_0\to\infty$. Indeed if $|Y'-Y|\le D$ while $Y\ge y_a$, induction gives $|Y_j-y_0|\le jD$ whenever $y_0-jD\ge y_a$. This condition applies to measured couplings on the exact marginal. Bookkeeping choices for the classical head, the remainder and vacuum constants cannot change it.

In four dimensions, for each fixed pair of block and readout below, no finite $y_a$ and constants $0<\delta\le D<\infty$ can give $y-D\le y'\le y-\delta$ on a class containing arbitrarily weak bare Wilson inputs and their required images. The torus and bulk quantifiers for each earlier family are those of the cited rows.

- **CITED.** For the straight dyadic map with its subtracted Hessian, row 1793 gives $|Y_j|<1/256$ at $j=O(\log y_0)$ in four-dimensional SU(2). The circle bound is $1/32$ and the five-dimensional SU(2) bound is $1/128$. Check 1795 accepts this obstruction for soft or hard central pins. The separate two-step Laplace comparison has an ARGUED check. [Row 1793](gap-floor-fl3-astra62.md) · [Check 1795](gap-floor-fl3-astra62-check-opus.md)
- **CITED.** For the whole-face kernels of row 1796 (3), its rectangle estimate bounds the two fitted plaquette readings by 16 and 64 at logarithmic depth. For its nonlinear means (8), the two readings are at most 16 and the subtracted Hessian has the bounds above (an upper bound suffices on the circle). Those estimates expose conditionally independent links in a lifted loop or in the two ends of a bond. [Row 1796](gap-floor-fl3b-astra62.md)
- **PROVED here.** For the finite-stencil family with $\kappa<2/d$, (3) forces $Y_1/y_0>r$ for some $r>1$. For full QC3 both plaquette fits give $r=7/5$ in four dimensions. Averaging reduces the leading plaquette loss below the bare calibration. Wilson fitting reads the smaller loss as a larger coupling. Thus the shared failure is loss of the required leading calibration, with opposite signs in the two constructions. The comparisons in (2) give the circle and five-dimensional readings.

## An exact return with a local coupling

**PROVED by hand, author only (alternative b).** In four-dimensional SU(2) the block below gives $y'=y-5/12$ at every depth. Take $y_a=1/2$. The same fixed rule acts on samples at all couplings. Its coordinate reads the joint density of the links of the plaquettes incident on one marked link. It equals $\beta/4$ on the bare Wilson action. The rule preserves a period-three cell and marks one bond direction. These choices specify which local degree of freedom survives each step.

Use a periodic rectangular graph in dimension $d$. Put $q=2(d-1)$, the number of plaquettes incident on a link. Fix any integer blocking factor $b\ge2$. Each step divides all periods by $b$. For a requested depth $k$ take each initial period divisible by $3b^k$, with final periods at least six. There is no upper bound on a period or on $k$.

**Geometry.** In each coordinate set $f(3j+s)=3b j+s$ for $s=-1,0,1$. Use the product map on vertices. For every positive coarse bond $xy$ retain the ordered product from $f(x)$ to $f(y)$ along its axis. The spacings are $1,1,3b-2$ in each period, up to a cyclic shift. The paths for distinct positive bonds have disjoint links. The retained vertices differ from the nominal $bx$ by at most $b-1$ fine units per coordinate. Gauges act at the retained vertices. Every marked bond goes from $a$ to $a+e_1$ with $a\in(3\mathbb Z)^d$. Its star consists of that bond and the three other bonds of each incident plaquette. All star vertices have the form $a+s$, $s\in\{-1,0,1\}^d$. Thus $f(a+s)=ba+s$. Decimation copies this entire star from the marked fine bond at $ba$, with every orientation intact. Distinct marked stars have disjoint vertices.

**One fixed field operation.** On each copied central bond $u$ run the negative gradient flow for unit time of

$$
 B(u,v)=q^{-1}\sum_{p\ni u}s(V_p)^2 . \tag{8}
$$

Here $v$ is the rest of its star. Hold $v$ fixed. Use the unit-sphere metric, for which $t\mapsto\exp(tT)$ has unit speed if $T^2=-1$. Leave all other bonds as their path products. The smooth vector field on the compact group gives a diffeomorphism with the backward flow as inverse. The loss and metric are gauge invariant, so the flow commutes with changes of the endpoint frames. This sequence of path products and local flows defines one deterministic, normalized kernel. Its geometry, loss and flow time are fixed before sampling.

**The readout and its class.** Use positive smooth gauge-invariant densities against product Haar with period-three translation symmetry. Denote the joint marginal density on any marked star by $p(u,v)$. The rest of the lattice is integrated. Put

$$
 Y(p)=-\frac{1}{4q}\left.\frac{d^2}{dt^2}\log p(\exp(tT),\mathbf1)\right|_{t=0}. \tag{9}
$$

The value at $v=\mathbf1$ uses the unique continuous density. Equivalently one can use the conditional density in $u$ at that $v$. Normalization in $u$ divides by a factor depending only on $v$. The same derivatives follow by restricting $v$ to shrinking Haar balls around $\mathbf1$, by smoothness. Colour independence follows by simultaneous conjugation for SU(2). The circle derivative has the same value for either orientation. On bare Wilson, fixing $v=\mathbf1$ leaves precisely $q$ incident factors depending on $u$. Thus $p(\exp(tT),\mathbf1)=C\exp(q\beta\cos t)$ and $Y=\beta/4$ at every volume. Other fine plaquettes and links enter the constant $C$.

Path products preserve smoothness and strict positivity of the output density. In each disjoint path solve for one selected input link using its product. This change preserves product Haar. Integrating the remaining links on the compact group preserves every derivative and positivity. Flow on the marked bonds then makes a smooth change of variables. Both operations preserve gauge invariance and commute with a translation of three coarse units paired with $3b$ fine units. The stated class returns at every step. More strongly, at $v=\mathbf1$ the entire outgoing star density in $u$ is the pushforward of the incoming section by that single-bond flow. This follows from exact copying of the star and the fact that (8) fixes its $v$. It applies even when distant stars are correlated.

One can attach the output to the nominal vertices $bx$. Choose fixed short paths from $bx$ to $f(x)$ with transports $C_x$. Replace each output $W_{xy}$ by $C_xW_{xy}C_y^{-1}$. The dressed rule is covariant at $bx$. Its law and the original output law are both gauge invariant. Gauge-invariant tests agree on the two outputs for each sample. Averaging any test over coarse gauges therefore proves equality of the laws.

**Jacobian and sign.** At $v=\mathbf1$, (8) is $(1-\cos t)^2$. The radial equation is $\dot t=-2(1-\cos t)\sin t=-t^3+O(t^5)$. Its time-one map is $t-t^3+O(t^5)$. This follows by equating the cubic coefficients in the flow equation with initial cubic coefficient zero. Write $h(t)=t+t^3+O(t^5)$ for the inverse. Haar in polar coordinates has radial factor $(\sin t)^{m-1}$, including $m=1$ in a signed circle chart. The inverse Jacobian is

$$
 h'(t)\left(\frac{\sin h(t)}{\sin t}\right)^{m-1}=1+(m+2)t^2+O(t^4). \tag{10}
$$

The change $t\mapsto h(t)$ keeps the first two derivatives of $\log p(\exp(tT),\mathbf1)$ at zero. The added log Jacobian has second derivative $2(m+2)$. Hence the exact child and parent readings obey

$$
 Y'=Y-\frac{m+2}{2q}. \tag{11}
$$

For $d=4$ this gives $5/12$ for SU(2) and $1/4$ for U(1) as the decrement. For $d=5$ it gives $5/16$ for SU(2). The circle in $d=3$ gives $3/8$. In each case the positive decrement lies in $[3/32,1/2]$. Thus if $Y\ge1/2$ then $Y-1/2\le Y'\le Y-3/32$ and $Y'>0$. For every admissible $k$ and every bare $y_0=\beta/4$, the exact finite-volume reading is $y_0-k(m+2)/(2q)$. In particular its bulk value on this tower exists. In four-dimensional SU(2), starting with $y_0\ge1/2$, the first reading below $1/2$ occurs at $1+\lfloor12(y_0-1/2)/5\rfloor$ steps if the box admits them.

The same marked star descends from a unit fine star at every depth. Replacing unit flow time by $h>0$ multiplies the decrement in (11) by $h$. The inverse cubic coefficient becomes $h$. At $v=\mathbf1$ the radial flow decreases every angle in $(0,\pi)$. The conditional mean of $s(u)$ is therefore bounded at *every depth* by its bare value. Under the bare conditional law, the probability of $t\ge\epsilon$ is at most $\exp[-q\beta(\cos(\epsilon/2)-\cos\epsilon)]$ divided by the Haar mass of the ball of radius $\epsilon/2$, for $0<\epsilon<\pi$. Thus the conditional mean tends to zero even at the crossing of $1/2$. This argument holds for the circle and both SU(2) dimensions.

The normalized kernel preserves each input mass. On a compatible cut torus evaluate the path products with that sector's transition functions and apply the gauge-covariant flow to the lifted star. The integral of the pushforward over all output fields is the input mass in that sector. This statement also holds for the Dirac kernel of QC3 and for both comparison groups. It gives no estimate of a ratio of masses.

## The coupling used in the account

**CITED.** The account extracts an increment from the effective action. CA-I 3808–3832 forms a whole-lattice second moment $\beta_j=\sum_u u_\mu u_\nu\Pi^{(j)}_{\infty,\mu\nu}(u)$, $\mu\ne\nu$. The kernel uses the Hessians of the localized effective terms with their specified background response. RF6 starts at $x_0=\beta$ and subtracts these increments from the running weight. CA-I 4136–4207 invokes Bałaban's CMP 109, Theorem 3, and CMP 116 (2.31) on a hereditary small-field class. Its coupling ceiling depends on the earlier choices. RF10 calls for the lattice trace. RF23 bounds $x_i-x_j$ between $3c_0(j-i)/4-c_5$ and $B_\sharp(j-i)$ on a formed prefix. It retains a separate formation hypothesis. CA-II 27042–27069 and 27108–27118 assume both flow and one-loop inputs and explicitly leave individual signs open. CA-III 98620–98668 assumes the one-loop partial-sum law to compare the orientation-weighted coefficient. These source statements use four dimensions and a nonabelian group. The circle and five-dimensional tests above concern the corresponding block maps and readouts. [CA-I increment](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L3808-L3832) · [CA-I small-field step](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L4136-L4207) · [RF6](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L20266-L20272) · [RF10](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L20348-L20363) · [RF23](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L20760-L20779) · [CA-II individual signs](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_II.tex#L27098-L27118) · [CA-III drift hypotheses](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L98620-L98668) · [Bałaban quotations, §3](lit-balaban.md)

**Evidence.** Row 1799 consists of author-only hand arguments. An exact integer enumeration checked the six-face cancellations and the rational comparisons at $(d,L)=(3,3),(4,3),(5,3),(4,5)$ as a guide. The proof uses the displayed counts for every odd $L$. Independent review and Lean kernel verification have not been performed. This research note grants no status.

## Ladder update

**PROVED (FL3c).** The full QC3 map fails with either Wilson-matched plaquette reading. A different exact block has a local star reading with repeat floor $y_a=1/2$. **ARGUED (SU2 S3).** Locality alone therefore permits a moderate floor. The star's decrement comes from its Haar Jacobian and occurs also in the circle and five-dimensional tests. It supplies no signed gain for the neutral purity budget $\log(625/457)$ and no control of the action needed at entry to S1. S3 and a moderate explicit floor for the account's own coefficient remain open. **GUESSED.** A local observable calibrated to its own coarse-field law could still serve that physical step. Its repeated calibration and its relation to the order-one action require proof. Neither a sector mass nor a transfer eigenvalue ratio is forced by these results.

RESULT: At sufficiently weak bare coupling, full 4D SU(2) QC3 gives $Y'>(7/5)y_0$ for both Wilson plaquette fits. A different exact block gives $y'=y-5/12$ from $y_a=1/2$ with a local star readout. The account's own running-coupling floor remains open.
