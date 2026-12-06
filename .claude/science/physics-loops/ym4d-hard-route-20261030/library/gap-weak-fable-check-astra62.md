# Repo search

Row 1866. Codex checked Claude Fable's rows 1859, 1862 and the specified finding in 1861 at `b742805c6`. This is research text. The verdicts apply to the stated models and hypotheses. They grant no audit status. Paths beginning with `library/` are relative to the lane named in `GOAL.md`.

Searched `*.md` and `*.tex` on `origin/main` (8b11ae2bb95e), `pr/10114` (f76f6c649cff), `pr/10133` (89faef229ff6), `pr/10134` (1e70c7211a2c) and `pr/10141` (c73ad7b177d9). Terms included “cell-averaged polar”, “polar-kernel block”, the three row filenames, “regular critical point per background”, “exactly carried readout” and “uniform STEP-1”. This search had no hits on the five refs. A broader capped search used “twisted partition functions”, “block axial gauge”, “lasso decomposition”, “block averaging operator”, “lower bound on the Hessian” and “uniform step scaling”. The relevant matches follow.

- `origin/main:research/mass-gap/library/gap-flux-exercise.md`, Lemma GS, gives finite Fourier identities for electric and magnetic twist sums. It does not construct the polar block. Other hits in `research/mass-gap/ROWS.md` point to literature and earlier tasks.
- In `pr/10114:.claude/science/toe-ruleset-20261021/agents/ym4d-proof/`, `HIST.md` 997–1005 already bounds a loop defect by the sum of its face defects. This supplies the lasso step in N. `CODEX_REVIEW_MINCB.md` 122–128 gives the axial ladder of transverse plaquettes for an off-tree link in a centred block. This supplies the geometry of TG, before the crossing-link and polar estimates.
- `pr/10141:research/ym4d/library/fp1.md` 142–168, Lemma 4, gives the 4D hard-fibre bound `||da||² ≤ E_k(a) ≤ 256||da||²`. It identifies the straight and contour minima by adding gradients. Its lower bound already uses the two tent weights. `library/prior/repo-search-2026-11-08.md` §§2, 8, 12 locates it and distinguishes the regular minimiser in `library/out-mu.md` from results for other averages.
- In this checkout the exact statement search outside the lane found no matching check. Inside, the three source files are `library/gap-weak-step2-fable.md`, `library/gap-weak-e1-fable.md` and `library/gap-weak-e3-fable.md`. The row-specific prior file is absent. No matching check owner appeared in `library/open-registry.md`. The supplied row number follows the last row, 1865, printed in the pin. Row 1864 takes the uniform STEP-1 proof. This note checks the proposed identification with that problem.
- CITED. Sussman and Alpoge, with Claude and Codex, `YM4_sketch_500.tex` at the supplied revision `31a47c543775`, 396–416, distinguish mass preservation from identification of an observable. Lines 8520–8554 and 8582–8588 (CF8–CF12) already prove T's curl contraction, including multiplicity on a torus. They give the factor in general dimension. Their blocks are centred. Moving the origin and using an even side leaves their counting proof valid. Lines 3835–3862, 3898–3906 and 9660–9668 distinguish flat coercivity, the required nonflat estimate, transfer between averages and uniqueness for their own background problem. See `library/sa-index/chunk-01.md`, `chunk-04.md`, `chunk-08.md`, `chunk-09.md` and `library/sa-index/obligations.md`.
- CITED. `library/lit-balaban.md` §0 and its discussion of CMP 102b, Theorem 1, give uniqueness in Bałaban's own regularity class. `theorem_0_complete_account_raw_I.tex` 4136–4207 cites CMP 109, Theorem 3, for a family already satisfying its inductive hypotheses. The thresholds there are existential. Neither reference supplies the constants for Fable's polar map. Carbon, `library/gap-crux-carbon2.md`, Lemma 2.1 and Theorem 7.1(1), gives the twist cylinder and a single-cell stiffness. Row 1751 defines the carry. Row 1827 and check 1831 give the fixed-box input for the purity test. Their specific uses are given below.

The target that remains for this check is the polar block, its finite-radius constants and the exact scope of the two readouts. The known contraction and lasso bound are reused.

## Row 1859. Exact carry and the tree estimates

**A, lines 49–73. HOLDS, PROVED given Carbon Lemma 2.1 (CITED).** Work on one fundamental time slab in each twist sector. Move each spatial cut to a block face. The ratio of the old and new spatial sign fields is the coboundary of a central site sign $h$. On the time cover a gauge change with $g(t+T,x)=h(x)g(t,x)$ moves the cut and preserves the integral. Each contour stays inside its block. Each straight segment crosses the relevant face exactly once if its coarse link crosses it. Thus every term of the quaternion mean has the same twist sign. Translation by one time period gives precisely the coarse twist. This also makes the soft kernel covariant when the coarse link transforms with it.

For each fundamental coarse link, the squared norm of its mean is analytic in the fundamental fine links. With all slab links equal to 1 and cuts between blocks, the mean is 1. Even the translated endpoint contour of a time link stays inside a block. The zero set is therefore Haar null, also on the twisted slab. Haar translation gives integral one for each soft factor. A Dirac factor has mass one. Tonelli now gives equality of the **unnormalised** masses sector by sector. The $2^{-3}$ sum over all eight sectors gives the same neutral mass at every Wilson coupling, and the ratio at periods $u,2u$ gives the same purity. For the carry use $Z'_0(t)=Z_0(Lt)$ for all admissible periods. Thus its limiting log mass per time step is multiplied by $L$. The subtracted term in $X$ agrees too. This uses the time-limit meaning of $X$ in `library/gap-cont-ct4-fable.md` §3.1. It constructs no new coarse transfer operator. Iteration is valid through each allowed division of the periods.

For the hard block the immediate conclusion is an image **measure**. Here the density language can also be justified. Vary all crossing links of each face by three independent common left velocities. Those variables move only that output link. The four real columns consisting of its unnormalised mean and its three derivatives have determinant nonzero at the identity slab field. There the columns are $1,i,j,k$. That determinant is analytic on the connected product of fine groups. Hence the polar map has full rank off a Haar-null set. Submersion coordinates and Fubini give absolute continuity of its image. Sectorwise mass equality only uses the measure statement. The identity concerns the exact sector marginals. The normalisation argument extends to other compact groups given an equivariant probability kernel. The specific polar construction uses SU(2). For example, equal weights on $I$ and $e^{2\pi i/3}I$ in SU(3) have polar part $e^{i\pi/3}I$ of determinant $-1$.

**T, lines 75–102. HOLDS, PROVED.** Apply the already proved CF8–CF12 contraction cited above. On a gradient each path telescopes, so $Qd\lambda=d'(\lambda|_{\rm roots})$. The two contour sums in $Q$ change the straight average by a coarse gradient. It drops out of the curl. The kernel is the product of two length-$L$ interval convolutions and the other block indicators, divided by $L^d$. It has row sum $L^2$ and column sum $L^{2-d}$. The second count fixes one block for each pair of offsets. Periodize the weights, counting all lifts of an index. Weighted Cauchy gives $S_y\ge S'_{L^{d-4}y}(Q\theta)$. Minimisation on the fibre preserves the inequality. Constant curl saturates Cauchy. A nonzero uniform flux requires a flux sector or seam. A periodic real potential has zero total curl in each plane. This argument proves domination at every momentum. Equality of the two actions at every momentum would be stronger.

**T2, lines 104–115. HOLDS AFTER CORRECTION.** Let $H$ be the Hessian of the hard **quadratic** minimum. The map $Q$ is onto. In tree gauge a constant value on each set of crossing links, with all other links zero, gives any prescribed coarse field. With $a$ the quadratic strength, exact minimisation over $w=Q\theta$ gives
$$
 H_a=aH(aI+H)^{-1},\qquad
 y'D(I+y'D/a)^{-1}\ \preceq\ H_a\ \preceq\ H,\quad H_a\preceq aI .
$$
The lower bound follows by minimising with $y'D$ in place of $H$. Here $y'=L^{d-4}y$ and $D=d'^*d'$. The group kernel of line 59 has $a=2a_3$ because its trace is $2\cos\phi$.

- **Displayed sandwich and link cap. HOLDS, PROVED.** A directional Hessian is at most $a\|v\|^2$. In particular a unit-link diagonal is at most $a$. A normalisation is essential. Rescaling a local direction rescales its Hessian by the square. Choosing the zero input gives the same cap at the last step for any nonnegative quadratic input with value zero at the origin.
- **Long waves. HOLDS, PROVED with the upper bound supplied.** The lower stiffness per unit curl tends to $y'$. For the upper bound, lift a transverse coarse wave of momentum $k$ to a single fine wave at $p=k/L$. Its component-$j$ multiplier is the block mean of $e^{ipx}$ times $\sum_{t<L}e^{itp_j}$. The product is $L(1+O_L(|k|))$. Divide each component by its multiplier. The contour correction is a coarse gradient, which a fine gradient can cancel. The fine curl then has amplitude $L^{-2}$ times the coarse curl up to relative $O_L(|k|)$ on transverse vectors. There are $L^d$ fine sites per coarse site. This gives the matching upper limit through nonzero momenta. A uniform flux uses the seam convention specified under T.
- **Loss below the Wilson reference. HOLDS, PROVED.** At momentum $k$, the nonzero eigenvalue of $D$ is $\lambda=\sum_j4\sin^2(k_j/2)\le4d$. In four dimensions the lower comparison stiffness is $y/(1+y\lambda/a)\ge y-16y^2/a$. Consequently $H_a\succeq (y-16y^2/a)D$. This applies to any direction with nonzero curl after division by its Wilson curl energy. With $a\ge250y^2$, $16/250=8/125<0.2574/4$. In 5D the corresponding bound is $20(y')^2/a$ with $y'=Ly$. The choice of $a$ is sufficient for this comparison. The lower bound alone proves no necessary design rule.
- **Loss from the actual hard readout to its softened value. FAILS, PROVED counterexample.** The first unsupported step is the “so” in T2c if “loses” means this difference. T gives $H\succeq yD$. It gives no upper bound $H\preceq yD$. There is a violation even for the stiffness of one link, with the standard Wilson normalisation.

For that last test take $L=2$, $d=4$, fine side four, coarse side two, $y=1$ and $a=250$. Read the Hessian on a single direction-3 link $e$, divided by $\langle e,De\rangle=6$. Write $K$ for a coarse momentum with entries $0,\pi$. Each such mode has weight $1/16$ in this diagonal.

First take $K_3=0$. Let $s$ count the $\pi$ entries among the other three coordinates. On a direction-3 wave $v$ of this momentum the hard eigenvalue is $8s$. To see this, copy the coarse signs to all fine sites in their block, giving a link field $u$ in direction 3. Each active coordinate has signs $++--$. Thus $d^*du=2s\,u$ and $\|u\|^2=16\|v\|^2$. For every fine field $\eta$, $\langle v,Q\eta\rangle=\langle u,\eta\rangle/8$. The contour gradient drops from this pairing, and the two shifted straight-link sums are equal. The straight average of $u/2$ is $v$. Add a fine gradient to cancel its contour gradient. This gives a lift $w$ with $\langle dw,d\eta\rangle=8s\langle v,Q\eta\rangle$ for **every** $\eta$. It both minimises on its fibre and gives $Hv=8s\,v$.

For $K_3=\pi$, the transverse part of the direction-3 unit vector has squared norm $s/(s+1)$. On that space $D=4(s+1)I$. The hard energy kills gradients and $H\succeq D$ there. The eigenvalue loss is $h^2/(a+h)$, increasing in $h\ge0$. These two cases give a lower bound on the loss in the **same** single-link readout:
$$
 \frac{\langle e,(H-H_a)e\rangle}{6}
 \ \ge\ \frac1{96}\sum_{s=0}^3 {3\choose s}
 \left[\frac{(8s)^2}{250+8s}
 +\frac{s}{s+1}\frac{[4(s+1)]^2}{250+4(s+1)}\right]
 \ \ge\ \frac{22}{274}>\frac{16}{250}.
$$
For the second inequality bound both denominators by 274. The numerator sums are 1536 and 576. By homogeneity the same lower bound at general $y$ is $22y^2/(a+24y)$ before the last comparison. It exceeds $16y^2/a$ whenever $a>64y$. The discrepancy persists at arbitrarily large $y$ with $a=250y^2$.

**N, lines 117–127. HOLDS, PROVED.** Use the lasso inequality cited above, with $2\sqrt q=\|I-U\|_{\rm HS}$. Conjugation preserves this norm. Squaring the sum of $L^2$ defects costs at most $L^2$ by Cauchy. Each fine face occurs $L^2$ times among all translated squares of its orientation. Division by $L^d$ for the block mean gives the stated factor $L^{d-4}$ on the coarse side. The output bounds the mean Wilson cost of translated fine loops. Even at quadratic order the mean of squared fluxes can exceed the square of their mean. T supplies that inequality at the linearised curl. N supplies no inequality for the coarse plaquette made of four polar links.

## Row 1862. The conditional fluctuation estimate

Take fine periods divisible by $L$ and at least $2L$. On the tree slice let $F_V=\sum_p q(U_p)+\kappa'\sum_c q(V_c^*\widehat W_c)$, with $q(g)=|1-g|^2/2$ in quaternion norm and $\kappa'\ge1$. For a hard kernel keep only the face cost and require $\widehat W=V$ at both endpoints. A regular centre is critical, has $|1-U_{0,p}|\le\delta$ everywhere and, in the soft case, has $\mathrm{Re}(V_c^*\widehat W_{0,c})\ge0$ everywhere. The radius condition is $\max_l |B_l|\le\rho$. All constants refer to the global slice on that torus.

**TG and its incidence counts, lines 35–106. HOLDS, PROVED.** Use the corner-rooted tree specified in line 49. All comparisons take place in its slice, modulo gauge maps equal to 1 at the roots. Distances below are in that slice. On an internal ribbon both transverse sides of each face are tree links. Thus the new link equals the inverse face product times the old link. At a crossing the neighbour-block side is a tree link. Solving the face equation gives $U_{\rm new}=U_s^{-1}U_P^{-1}U_{\rm old}$. For transverse $j<\mu$, the extra side $s$ uses an internal ribbon in plane $(j,\mu)$. For $j>\mu$ that side is 1. The chosen base point matters. Reversing the two axes at that same point gives the inverse standard face. No uncontrolled conjugation enters the difference of two fields.

Write a straight path term as $M_xU_b b_x$, with $b$ the base crossing. For $L=2$ put $t_j=x_j-y_j\in\{0,1\}$. The crossing factor $E$ uses $\sum_{j\ne\mu}t_j(1+[j<\mu])$ faces. The two end pieces **together** use $\sum_{j>\mu}t_j$ faces. Only one end piece is present. Hence the total number in one term is $2\sum_{j\ne\mu}t_j$. Its mean is $d-1$. Each face fixes at least one offset bit. Its frequency is at most $1/2$. End-piece faces, internal side faces and crossing faces have different positions or planes. Each occurs at most once per term. For the internal ribbon of a direction-$k$ link, a face traversed at coordinate $j>k$ fixes the preceding coordinates and that bit. At most $2^{d-2}$ endpoints can use it. For a crossing ribbon, fixing the face coordinate and the transverse step again leaves at most $d-2$ free bits. An internal side face in $E$ also specifies that step. A given face can be in $E$ for only one coarse link. A face internal to one block can be in the full lists of at most three coarse links (the two adjacent links in the smaller axis and one in the larger). This proves the needed bounds without an enumeration.

| $L=2$ | $n_I$ | $m_I$ | $N_E$ | $m_E$ | $N_a$ | $N_M$ | $N_T$ used | mean | $f_*$ | $m_P$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $d=4$ | 3 | 4 | 6 | 4 | 3 | 6 | 9 | 3 | 1/2 | 3 |
| $d=5$ | 4 | 8 | 8 | 8 | 4 | 8 | 12 | 4 | 1/2 | 3 |

Here $N_T=N_M+N_a$ is an upper bound. The actual maximum total per term is 6 or 8. The table justifies all uses of the larger numbers. With unit factors, telescoping gives $\|1-M_x\|\le N_M\delta$, $r_c\ge1-N_T\delta$, and $\|\widehat W_c-U_b\|\le2N_T\delta$. The last inequality uses that the polar part is a closest unit quaternion.

**CO, lines 108–133 and 197–205. HOLDS, PROVED.** Use chordal link differences $D_l$, standard based face differences $P_p$ and polar-link differences $\Omega_c$. Products telescope with coefficient one. Write $\widehat W=U_b\widehat R$, where $R$ is the mean of $U_b^{-1}M_xU_b b_x$. For two base crossing links the conjugation of $M_x-1$ costs at most $2N_M\delta D_b$. The Lipschitz constant of polar normalisation is at most $1/r$. For two vectors of lengths $s,t$, the squared distance is $(s-t)^2+st\|\hat u-\hat v\|^2$. Thus with $\vartheta=1-2N_M\delta/r$,
$$
 \vartheta D_b\le\Omega_c+r^{-1}\sum_p f_c(p)P_p .
$$
Internal links cost $n_Im_I$ after squaring and summing. For crossing links split into the polar difference, the weighted face sum and the $E$ sum. Squaring costs a factor 3. Weighted Cauchy costs at most $\bar n f_*$ per face in one list. Summing across crossings and blocks gives
$$
 K_P=n_I m_I+3N_E m_E+
 \frac{3m_P2^{d-1}\bar n f_*}{(\vartheta r)^2},\qquad
 K_\Omega=\frac{3\,2^{d-1}}{\vartheta^2}.
$$
In 4D these are $84+108/(\vartheta r)^2$ and $24/\vartheta^2$. Passing from a chord to its principal angle costs $1/\chi$, where $\chi=1-\rho^2/24$. The two-point bound is $\sum_l|B_l|^2\le K(\sum_p P_p^2+\sum_c\Omega_c^2)$, with $K=\max(K_P,K_\Omega)/\chi^2\le204$ in the 4D parameter range below. It applies near the regular base point with the lower bound on $r$ below. It is not a global constant for arbitrary polar means tending to zero.

**TA and MU, lines 135–179. HOLDS, PROVED.** Differentiate the ordered products along $U_0e^{tB}$. A face has second derivative bounded by $4\sum_{l\in p}|B_l|^2$. Each straight path has length $L$. A fixed parallel link occurs on at most $L$ paths in one mean. Thus both $|W'|^2$ and $|W''|$ are at most $L^{2-d}\|B\|^2_{N(c)}$. A link belongs to at most two neighbourhoods. For $W=rn$, differentiate $n'=P_nW'/r$. The bound on $|n''|$ costs $1/r+2/r^2$. Expanding the half squared chord at each endpoint leaves the positive difference-square and a remainder with integral weight $1-t$. Counting the $2(d-1)$ faces through a link gives the face remainder $4(d-1)\delta\|B\|^2$.

For MU, multiply every crossing link of one face by the same $e^{t\xi}$ on the left. Other coarse links stay fixed. The linear change of that polar mean in left coordinates differs from $\xi$ by at most $2N_a\delta/r_0$. Hence the constraint derivative is onto. Of the moving plaquettes, $2(d-1)L^{d-2}$ meet one moving link. Each contributes at most $\delta$. The $(d-1)(L-1)L^{d-2}$ interior face plaquettes meet two. Cyclicity of the real trace reduces their derivative to the pairing of the imaginary face with $\xi-U_s\xi U_s^{-1}$. Its norm is at most $2n_I\delta^2$. These counts give $G$ in line 167. Thus $\kappa'|\sin\phi|\le G/\mu_*$ at a soft critical point. The nonfrustration condition gives $2\sin(\phi/2)\le\sqrt2\sin\phi$. On a hard fibre, the same independent variations bound each Lagrange multiplier by $G/\mu_*$. These steps keep the error uniform in $\kappa'=2a_3/y\ge1$.

**Conditional E1 and SC, lines 181–217. HOLDS, PROVED.** The path mean has norm at least $r=1-N_T\delta-L\rho$. Use CO with this $r$. In the soft case, stationarity cancels the linear term. In the hard case both endpoint polar means equal $V$. Their first derivative along the exponential path is minus the integral of their second derivative with weight $1-t$. MU bounds the resulting multiplier term even though the intervening path may leave the fibre. Hence
$$
 F_V(U_0e^B)-F_V(U_0)\ \ge\
 \left[\frac1{2K}-4(d-1)\delta
 -\Lambda L^{2-d}(1/r+2/r^2)\right]\|B\|^2 .
$$
For SC retain the first derivative and insert the assumed mismatch bound in place of $\Lambda$. For the hard Hessian, apply the endpoint inequality to a smooth curve in the regular fibre and take its second derivative at zero. For a soft critical point it bounds the full slice Hessian. Multiplication by $y$ restores the physical exponent.

At $\delta=1/100000$, $\rho=1/40$ and $d=4$ the worst values are
$$
 r_0=99991/100000,\quad r=94991/100000,\quad
 \vartheta r=94979/100000,\quad \mu_*=99985/99991,\quad
 \chi=38399/38400,\quad G=24\delta+72\delta^2 .
$$
Cross multiplication in $K=\max(K_P,K_\Omega)/\chi^2$ gives $203.73112<K<203.73113$. For either kernel take $\Lambda\le(14143/10000)G/\mu_*<0.00034$, since $14143^2>2\cdot10000^2$. Then $1/(2K)>0.0024542$ and the two subtracted terms sum to less than $0.0003975$. The coefficient exceeds $0.002056>1/500$. A coarser hand check uses $K<204$, $r>47/50$ and $1/r+2/r^2<10/3$. It gives $1/408-12/100000-(17/50000)(10/12)>1/500$. All bounds improve as $\delta,\rho$ decrease. This proves $\gamma\ge1/250$ on the stated ball, conditional on its centre. The 5D substitutions give $K_P=224+288/(\vartheta r)^2$, $K_\Omega=48/\vartheta^2$, $G=64\delta+256\delta^2$, $K<544$ and $\gamma/2>0.00039029>1/2600$.

**Uniqueness, lines 219–231. HOLDS, PROVED.** Under the hypotheses of LOC, an internal link costs at most $n_I(\delta_0+\delta_1)$. At a crossing, insert the two polar means and their common target $V$. The cost is at most $(2N_T+N_E)(\delta_0+\delta_1)+s_0+s_1$, with $2N_T+N_E=24$. For two regular critical points this is at most $29/25000$. The hard case has $s_i=0$. The principal-angle threshold has chord
$$
 2\sin(1/80)\ \ge\ \rho-\rho^3/24
 =38399/1536000>0.024999 .
$$
E1 applies in both directions. Adding the two growth inequalities forces zero distance. This proves **at most one** in the slice for each $V$.

**Marks and barrier, lines 233–244. HOLDS, PROVED.** Without a mark, LOC gives a chord at most
$$
 24(1/100000+1/2000)+17/50000+1/100
 =1129/50000=0.02258 .
$$
This is strictly inside the angle ball. Its contrapositive gives a face with $q>1/8000000$ or a bond with $q_c>1/20000$. A zero polar mean implies some face chord is at least $1/9$, already a face mark. The regular face threshold itself is $\delta^2/2=1/20000000000$. On the first exit sphere one squared angle is $\rho^2$. The excess of $yF_V$ there is at least $y\rho^2/500=y/800000$. These are distinct bounds. The mark costs an absolute action term, and the barrier bounds an excess above $U_0$ on any continuous exit path. Neither estimates a mark probability.

**Flat $V$, lines 246–252. HOLDS, PROVED.** Set internal links to 1 and crossings above $c$ to $V_c$. The only potentially nontrivial fine faces meet two seams. There they equal coarse plaquettes, hence are 1. The lifted field has zero cost and exact mean $V$. For an arbitrary comparison field with defined polar parts, $|1-\hat R|\le2|1-R|$ by nearest-point projection. CO now uses 2 in place of $1/(\vartheta r)$, independent of how small a nonzero mean becomes. Thus $K_{\rm fl}=\max(84+4\cdot108,24)=516$ and $F_V\ge{\rm dist}^2/1032$. Here $\mathrm{dist}^2$ sums **squared chords** to the stated lift. The hard case is on the fibre. The 5D value is $224+4\cdot288=1376$.

**Abelian quadratic model, lines 254–262. HOLDS, PROVED.** Differentiate the product relations at the identity, or take real additive path sums. This gives the linear CO inequality with both polar and conjugation factors equal to 1. Thus $\|\theta\|^2\le192(\|d\theta\|^2+\|Q\theta\|^2)$, since $\max(84+108,24)=192$. Every coarse field has a lift using only the crossings. On its affine fibre, the positive quadratic form on $\ker Q$ has a unique minimiser. Stationarity kills the energy cross term. The excess is at least $y\|\theta-\theta_0\|^2/384$ on the tree slice. The analogous 5D denominator for the Hessian is 512. This suffices to exclude a volume-dependent slow mode for the constrained operator.

**Background domain, line 270. FAILS, PROVED counterexample to openness as stated.** Flat backgrounds belong to $\mathrm{Bg}(\delta_0)$. The assertion that this whole set is open is false even on a fixed torus with finite $\kappa'=1$. The regular inequalities use closed thresholds. The regular critical pairs $(V,U)$ form a closed subset of a compact product. At every limit $r_c\ge1-9\delta_0>0$, so the gradient is continuous there. Their projection to $V$ is compact and closed. It is also proper. The base crossings around a coarse square give the fine $2$ by $2$ boundary, since the axis links inside the blocks are tree links. Its chord defect is at most $4\delta_0$ by the lasso bound. Each such crossing is within $18\delta_0+0.00034$ of $V_c$ by TG and MU. Thus every coarse plaquette of a background in the set has chord defect at most $4\delta_0+4(18\delta_0+0.00034)<2$. Put $-1$ on one coarse link and 1 on the others. Some coarse plaquette then has defect 2. A nonempty proper closed subset of the connected space of coarse fields cannot also be open. Strict interior margins do permit local continuation by the implicit function theorem. This correction leaves conditional E1 and its constants intact.

## Row 1861. Exact readout and STEP-1

**“E3 is false for the exactly carried readout.” HOLDS.** Proposition J and Theorems 1–2 (lines 49–73) are PROVED given A. Use the same coordinate $h$ at both ends. On a fixed physical box A gives $D'=D$ and $y'=y$. Thus $r=b\log L$. Since $y=h(D)$ tends to infinity in the stipulated weak limit, $|r|\le C/y$ is impossible for $b\log L\ne0$. On a fixed *lattice* size $n$, the result of $k$ blocks on successively larger input boxes is $h(D(L^kn,\beta))$. This is an identity between the appropriate families of sector measures. Row 1859, line 135, asks for a coordinate of the effective action. The argument here tests specifically the choice $h(D)$. It does not rule out running of a separately defined action coefficient.

**Fixed lattice size, lines 75–103. HOLDS, PROVED given CITED inputs.** Use (1)–(3) of [row 1827](gap-step1-astra62.md). At each fixed $n=512u$, $u\ge3$, $D_n=G(\beta)+c+6S_n+o_n(1)$ with $G(x)=-\tfrac32\log x-\log\log x$. The limiting shifts $\epsilon_n=6(S_{Ln}-S_n)$ are positive and $\epsilon_{Ln}/\epsilon_n\to L^{-2}$ for large $n$. Take the limits in order. First let $\beta\to\infty$ at fixed size, then $n\to\infty$.

For a common non-increasing $h$, take any sufficiently large fixed triple $n,Ln,L^2n$. As $\beta$ varies, continuity gives every sufficiently negative starting value $x$ at each of the first two sizes. Any such chosen preimage tends to infinity as $x\to-\infty$. E3 would make increments of $h$ tend to the same $-b\log L$ for both limiting shifts. Choose $0<A<B$ strictly between them. Then monotonicity squeezes the increments at $A$ and $B$ to that same limit. Subtraction and translation give increment zero **in the limit** at $B-A$. Telescope any fixed integer number of these increments large enough to cover $A$. Monotonicity then forces the limit at $A$ to be zero. This contradicts $b\log L\ne0$ without differentiating $h$ or requiring it to be strictly monotone.

For Wilson matching on the size $n$, solve $D(n,\tilde\beta)=D(Ln,\beta)$ below $\beta$ by continuity. For all sufficiently large $\beta$ there is a solution, and it tends to infinity. With $s=\log(\tilde\beta/\beta)\le0$, (1) gives $-3s/2-\log(1+s/\log\beta)\to\epsilon_n$. Both terms are nonnegative. Hence $s$ is bounded and the second term tends to zero. The ratio limit is $\exp[-2\epsilon_n/3]=\exp[-4(S_{Ln}-S_n)]<1$ at each sufficiently large fixed $n$. This loss has order $\beta$. One colour of the free thermal determinant already gives a finite-size effect in the U(1) twin (`library/gap-step1-neon.md` §7.1). The SU(2) matching exponent uses the SU(2) winding prefactor.

**“The repair equals the open uniform STEP-1.” FAILS as an identification of statements.** Line 118 is the first failing inference. The repaired assertion (lines 109–121) is block-free. Put $\hat y_n=G^{-1}(D_n-c-6S_n)$. It asks for a **two-sided** error $C/\hat y_n$ about a specified decrement, for **all** weak $(n,\beta)$ with $n^2\ge c_0\hat y_n$. At fixed $n$ the cited expansion gives $\hat y_n/\beta\to1$ by the same log-ratio argument. It supplies no uniform error after inversion.

The actual [check 1831, part D](gap-step1-check-opus.md) asks for $\log P(Ln,\beta_K)-\log P(n,\beta_K)\ge\eta(\ell)>0$ on $n=\ell L^K$, for all late $K$ at fixed physical $\ell$. The coefficient in its weak-box prediction is $11/(8\pi^2)$. Its stated inequality fixes only a positive margin. A lower bound on that sequence leaves both the size of a decrement off the sequence and its upper error free. Conversely, applying E3* there requires proof that the weak-coordinate domain contains the sequence. Even a positive raw-$D$ gain of order $1/\hat y_n$ need not have a $K$-independent positive margin if $\hat y_n$ grows. This follows directly from $G'(y)=-(3/2+1/\log y)/y$. Domain matching, bounds on the effective box coupling and conversion of errors would be additional inputs. [The fixed-reference calculation](gap-step1-uniform-astra62.md) likewise leaves the thermal comparison to the calibrated fine boxes open.

Line 120 also overuses Theorem 3. Its obstruction assumes the **same** $h$ for all $n$. Subtracting $6S_n$ expressly changes that hypothesis. Here is a logical test using just (1)–(3). Choose a positive function $f>1$ equal to $t$ for $t\ge3$ and bounded for $t\le3$. Set $D_n=c+6S_n+G(f(\beta-b\log n))$. At each fixed $n$ this has the required leading asymptotics, since $G(\beta-b\log n)-G(\beta)\to0$. After subtraction its coordinate is $f(\beta-b\log n)$. For all large enough values of that coordinate the decrement is exactly $b\log L$, independently of $n$. This example tests the inference only. It is not a Wilson-law construction. The stated size restriction is a proposed domain, not a proved necessity after subtraction.

**ARGUED** that E3* is a related quantitative Wilson step. Its $1/y$ rate is **GUESSED**. Row 1861 quotes a two-loop floor estimate conditional on matching the continuum coordinate to that order. The conversion is $8b_0=11/(3\pi^2)$ and $32b_1=17/(3\pi^4)$ for $\beta=4/g^2$. The size of the putative remainder then gives $C\ge17\log L/(3\pi^4)$ and $C/(b\log L)\ge17/(11\pi^2)$. Leading agreement $\hat y/\beta\to1$ alone does not fix a two-loop coefficient in this coordinate. No $C$ or weak endpoint follows. The conjunction of the two quoted findings therefore **FAILS** at the identification of E3* with uniform STEP-1.

## Exact recomputation

I ran fresh Python 3 code in isolated mode, with integers and fractions. I enumerated the 16 and 32 offsets, each internal ribbon and each crossing path. Grouping by the actual based face gave the TG table, including maximum list incidence 3 and maximum crossing-list incidence 1 across coarse links. A second count translated each fine square and grouped its faces modulo the block side. It gave the row and column sums in T for $L=2,3$ and $d=3,4,5$. As a separate check on the T2 counterexample, I formed the signed boundary of every elementary square on the fine side-four torus. Summing the actual contour and straight-link coefficients gave $16Q^*v=2u$ and $d^*du=2s\,u$ for $s=0,1,2,3$.

As an additional integer check of line 262, the 49 absolute reconstruction rows at the flat point gave maximum row and column sums 10 and 16. Their product is 160. The proof above uses the hand bound 192. The Bloch eigenvalues at sampled momenta in line 262 are floating-point guides.

The compact arithmetic below reproduces the main comparisons. All decimal bounds in the checks are rational. For the dyadic coefficient I also used the first six terms of $2\operatorname{artanh}(1/3)$ and a geometric upper tail for $\log 2$. The eight- and nine-term alternating arctangent sums in $\pi=16\arctan(1/5)-4\arctan(1/239)$ enclose $\pi$. They put $11\log2/(3\pi^2)$ strictly between 0.2574 and 0.2576.

```python
from fractions import Fraction as F
from math import comb

delta, rho = F(1, 100000), F(1, 40)
chi = 1 - rho**2/24
for d in (4, 5):
    n, m = d-1, 2**(d-2)
    base = n*m + 3*(2*n)*m
    weight = F(3*3*2**(d-1)*n, 2)
    omega = 3*2**(d-1)
    r0 = 1 - 3*n*delta
    r = r0 - 2*rho
    theta = 1 - 4*n*delta/r
    mu = 1 - 2*n*delta/r0
    K = max(base + weight/(theta*r)**2, omega/theta**2)/chi**2
    G = 2*n*m*delta*(1+n*delta)
    mult = F(14143, 10000)*G/mu
    err = 4*n*delta + mult*(1/r + 2/r**2)/m
    half = 1/(2*K) - err
    if d == 4:
        assert F("203.73112") < K < F("203.73113")
        assert mult < F(".00034") and err < F(".0003975")
        assert half > F(".002056") > F(1, 500)
        assert (base+4*weight, base+weight) == (516, 192)
    else:
        assert K < 544 and half > F(".00039029") > F(1, 2600)
        assert (base+4*weight, base+weight) == (1376, 512)

s0 = F(".00034")
assert 48*delta + 2*s0 == F(29, 25000)
assert 24*(delta+F(1,2000)) + s0 + F(1,100) == F(1129,50000)
assert F(".02258") < F(".024999") < rho*chi
assert (delta**2/2, F(1,2000)**2/2, F(1,100)**2/2, rho**2/500) == (
    F(1,20000000000), F(1,8000000), F(1,20000), F(1,800000))
loss = sum(comb(3,s)*(F((8*s)**2,250+8*s)
           + F(s,s+1)*F((4*(s+1))**2,250+4*(s+1)))
           for s in range(4))/96
assert loss == F(8474902,102638893)
assert loss >= F(22,274) > F(16,250)
```

**Proof basis.** The verdicts above use the written finite-dimensional arguments and the named CITED inputs. The arithmetic inequalities can be checked by integer multiplication. CPython and its fractions library served as a cross-check. No Lean kernel check or compiled evaluator was used. Existence on a prescribed nonflat small-field set, a regional bound, payment of the marks and a repeatable weak step remain open at this pin.

RESULT: A, T and N HOLD. T2 HOLDS AFTER CORRECTION to the Wilson-reference loss. The hard-to-soft loss bound FAILS. Conditional E1, K ≤ 204, uniqueness, both marks, the exit barrier, the flat bound and the abelian bound HOLD. Openness at the closed regularity threshold FAILS. The obstruction to E3 for the exactly carried readout HOLDS. Identification of E3* with uniform STEP-1 FAILS. No new weak floor.
