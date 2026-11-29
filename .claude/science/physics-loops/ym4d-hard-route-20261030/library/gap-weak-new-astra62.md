## Repo search

**CITED.** Row 1850 in the owner’s brief. The pinned FINISH table does not yet include this row. Checkout `50e71a2cf032f31b21aa43c74554ce36dd6ca761`. The target-specific prior file is absent. I searched Markdown and TeX on `origin/main`, `pr/10114`, `pr/10133`, `pr/10134`, and `pr/10141`. The first search used two-period purity, neutral purity, weak-coupling floor, calibrated trajectory, and purity readout. It returned no matches. A second search used thermal purity, finite-time correction, BASE-Phi, bulk subtraction, two periodic partitions and relative character or spectral truncation.

- Main, `research/mass-gap/library/gap-phys-seed.md` 356, 409–420, asks for a uniform upper bound on the doubling defect of **two cubes**. E1–E3 identify bulk cancellation, continuation below the torus floor, and the remaining flat-holonomy integral. Its companion `research/mass-gap/library/gap-phys-seed-check.md` at lines 94 and 133 adds the missing APR hypothesis to MB1. These results concern the symmetric-box defect.
- PRs 10114 and 10133, `HRP_LOG.md` 124–133, treat the split-link word and periodic partitions for reflection positivity. On all five refs, the polynomial mediator note, line 1315, says that thermal purity alone does not control energy moments against a growing norm. Its system differs from Wilson gauge theory. The Nov. 8 inventory, §11, identifies `MASS_GAP_LOCAL_BLOCK_ASTRA.md` 106–149 as a positive one-step loop correlation. It is a local insertion. [Earlier repo search](prior/repo-search-2026-11-08.md)
- A further five-ref search for plaquette-star or block-action maxima, extreme-value plaquettes, marked-plaquette chessboards and Dirichlet block integrals returned no matches. A transverse-average search located `research/ym4d/library/fp1.md`, Lemma 4, lines 142–168 on main and PR 10141. Its flat cochain curvature map has row sum $r^2$, column sum $r^{-2}$ and operator norm at most one. I use the tile count in the nonlinear compact-group test below.
- In the [registry](open-registry.md), R12 has no owner. TWO-PER is the differential inequality in coupling along a moving period, owned by row 1520. ANISO-TAIL concerns the spatial-coupling axis. This row asks for a change of length scale on the isotropic calibrated law.

## Plan

1. Read the prior-work inventory, owner rules, band ledger, and source rows. Check registry ownership.
2. Search the five named refs and the outline index for the precise target and proposed method. Trace relevant entries to their source lines.
3. Select an uncovered construction. Derive its signed two-period or carry estimate with explicit constants. Test scale iteration on the calibrated trajectory.
4. Check the U(1), 5D SU(2), and K7 readings. Record the smallest justified floor, the trusted base of any proof computation, and the ladder update.

## Inputs and scope

**Outcome.** The cap on each straight coarse star fails after one block. Averaging the shifted stars gives explicit one-step bounds on all four masses. The sign of their retained purity change stays open. The moderate numbers below are cut thresholds in bare coupling, each with a size hypothesis.

**CITED.** The [band ledger and update](gap-band-ledger-opus.md) record the Wilson interval $(2/5,y_F)$, with an existential $y_F>2^{2800}$. [Row 1842](gap-weak-floor-astra62.md) gives separate admission and separation conditions. [Row 1847](gap-weak-step-fable.md), with [Grok's corrections](gap-weak-step-fable-check-grok.md), gives $x>2^{2881}$ from the fifth term of the release locality estimate. It gives $x>2^{8089}$ from clause (S) with the release margins. Neither is a sufficient floor. [Row 1841](gap-weak-edge-astra62.md), (24)–(28), gives a Wilson gain greater than 100 on the fixed $1024,2048$ pair when $\beta$ exceeds its (28). The comparison requires $\sqrt{\beta}/n\ge 2^{23}$, which fails at fixed physical side on the calibrated sequence. [Row 1751](gap-cont-ct4-fable.md), (X3), already preserves the neutral carry under exact marginalization. The requested gain must come from an estimate of the law after the step.

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, outline at `31a47c543775`, lines 238–262, 394–408, 19822–19851, 20736–20779 and 22069–22084. Exact mass preservation is conditional on the stated operator identity. In RF23 the numerical drift is proved “for any formed prefix in the weak class.” Analytic formation is a separate hypothesis. CA-I 4136–4207 cites Tadeusz Bałaban, CMP 109, Theorem 3, and CMP 116, (2.31), with a small coupling threshold chosen after the other constants. CA-I 56414–56437 states that it uses no per-step sign and lists inputs to its first-passage result. The on-disk Bałaban digest, line 147, records the small-coupling hypothesis of CMP 122b, Theorem 1. These literature inputs are unchecked here. [Bałaban digest](lit-balaban.md) · [Outline index](sa-index/chunk-19.md) · [Obligations](sa-index/obligations.md)

## A block step with a cap on the local action

I use the two-period route. Choose the release parameters and a fixed physical side $\ell$ divisible by 2048 before the cutoff $K$. Write $n=\ell L^K$, $t=n/512$, $\beta=\beta_K$, and $b=11/(3\pi^2)$. Use the calibrated subsequence of [PurIo, coupling_limits_at_offset](../lean/gapchain/GapChain/PurIo.lean), with a fixed first-passage offset and the stated release hypotheses. Its conclusion gives $\beta/\log n\to b$ since $\ell$ is fixed. All cutoff limits below refer to this subsequence. The four tori have spatial side $s=n,2n$ and time period $a s/512$, with $a=1,2$. They have even periods. Each probability below refers to its own torus. Bounds on the four failure events can be added in any joint realization. Use Haar probability and the finite centre average of the card. If a twist meets a face, include its sign in the face variable. Write $q_p=1-\operatorname{ReTr}(U_p)/2$. An elementary time link meets six faces in one time slab. Call their sum $A_e$. The proposed step cuts out stars with $A_e>11$, integrates fine links and keeps ordered products on the dyadic grid. Both the cap and the grid are fixed in advance.

**GUESSED, tested below.** The fine cap might pass again on the straight image with small loss. Equations (7)–(9) test this return on the actual Wilson laws and their twins.

**CITED.** Row 1797, (1), (2), (4), extends row 1151's orientation bound to mixed sets of faces in the neutral law. It uses trace Hölder, with the centre unitary in the first time trace. The outline, GL3 at lines 2195–2231, proves positivity of each Wilson convolution eigenvalue. Row 1157, (12), (17), already uses disjoint insertions in locally flat exteriors and removes bounded clean components of a sign lift on the physical slope. Row 1200, line 185 (the paragraph headed “Threshold”), gives $12\pi^2/11$ as the action at which placement entropy balances a proposed lattice lump. That row credits Lüscher and Pugh–Teper for the dislocation threshold and marks that historical attribution as recalled. Row 1793 proves loss of stiffness under repeated straight-path blocking for a subtracted Hessian. I use these inputs. The test here concerns the largest action on a star, its change after **one** dyadic block, and the error in the four neutral log masses. [Neutral chessboard](gap-su2-cell2-astra62.md) · [Check 1802](gap-su2-cell2-astra62-check-opus.md) · [Earlier local insertions](gap-solve8-astra62.md) · [Action threshold, row 1200](gap-mini-solve-j-fable.md) · [Straight-path result](gap-floor-fl3-astra62.md)

### Deleting all couplings on a marked set

**PROVED, by hand.** Let $S$ be a set of $m$ distinct faces on one rectangle. For the Wilson weight put $V_p=\beta q_p$ and $z=\int_G e^{-V(g)}\,dg$. For the K7 weight use its shifted plaquette action. In spacetime dimension $d$ the finite half-turn or centre projection satisfies

$$
 \Pr_+\!\left(\sum_{p\in S} V_p\ge h\right)
 \le 2^{d-1}z^{-m}e^{-h}. \tag{1}
$$

Here the exponent uses the full action cost. To see it, the exponential moment at unit tilt deletes precisely the $m$ marked factors. Apply the layer Hölder bound of row 1797, (2), in the original time direction first and then in the remaining axes. The final periodic integrals have, for each orientation, either its original coupling everywhere or zero everywhere. In the average of their logarithms the fraction with orientation $\alpha$ deleted is $|S_\alpha|/|\Lambda|$. The zero-coupling kernel is allowed by continuity, or directly as a rank-one convolution.

To remove one whole orientation in a final integral, use one of its axes as time. The electric one-link convolution with $e^{-V}$ equals $z$ on constants and is positive on their orthogonal complement. Hence it dominates $z$ times Haar projection. Tensoring the electric factors, restricting to gauge-invariant functions, and multiplying on both sides by the same positive magnetic factor preserve this order. Min-max and the trace of the time power bound the deletion cost by $z^{-|\Lambda|}$. This works with any other orientations already deleted. The needed positive type follows by expanding exponentials of normalized characters with nonnegative couplings, also for the adjoint character at K7. Summing over the cuts in the numerator and keeping the periodic term in the denominator gives the prefactor in (1). Exponential Markov gives the stated tail. The order comparison is on the homogeneous periodic integrals.

For SU(2) and $\beta\ge1$,
$$
 z_\beta\ge \frac{1}{32\beta^{3/2}}. \tag{2}
$$
Integrate the class-angle density $2\sin^2\theta/\pi$ up to $1/\sqrt{\beta}$. There $\sin\theta\ge 2\theta/\pi$ and $e^{-\beta(1-\cos\theta)}\ge e^{-1/2}>1/2$. The integral exceeds $4/(3\pi^3\beta^{3/2})$. On the circle the same interval about zero gives $z_\beta\ge 1/(8\sqrt{\beta})$. In five dimensions (2) still holds, with sixteen twists in (1). For K7 with nonnegative $\beta_F,\beta_A$, use $V(q)=\beta_F q+(4\beta_A/3)q(2-q)$ and $z\ge z_{\beta_F+8\beta_A/3}$. These are finite-volume inequalities for the actual indicated weights.

### What the first cut costs

**PROVED.** On a four-dimensional torus with $V$ sites, deletion of configurations with any temporal star above 11 loses a fraction at most
$$
 p(V,\beta)=8V(32\beta^{3/2})^6 e^{-11\beta}. \tag{3}
$$
There is one forward temporal star per site. Use (1) and (2) and sum. In particular $p=o(1)$ on all four tori since $4/b=12\pi^2/11<11$. The inequality follows already from $\pi<22/7$. This compares positive integrals at both periods, including all twists. The bound holds for $\beta\ge1$. Its value also depends on the size.

Write $Z_c$ for the cut neutral mass and $d_{s,a}=\log(Z_+/Z_c)$. If $p<1$, then $0\le d_{s,a}\le-\log(1-p)$. Set $P(s)=Z_+(s,2s/512)/Z_+(s,s/512)^2$, and use $P_c$ for the cut masses. With $\Delta f=f(2n)-f(n)$,
$$
 \Delta\log P_c-2d_{2n,1}-d_{n,2}
 \le\Delta\log P\le
 \Delta\log P_c+d_{2n,2}+2d_{n,1}. \tag{4}
$$
This follows by subtracting the four logarithms, with their multiplicities. Thus a strictly positive margin for the cut law, larger than the loss on the left, would be a Wilson margin. For several dyadic pairs the total error is at most the sum of the individual bounds. At one bare coupling their volumes form a geometric progression, so even that sum is bounded by a fixed multiple of the largest volume times the factor in (3), once all $p\le1/2$. The remaining test is the return of the cut under integration.

### A finite patch occurs on the calibrated torus

**PROVED.** The following insertion estimate supplies the lower bound at the first cut and tests the return. Let the spatial side be $s$, the time period a fixed positive multiple of $s$, and $\beta/\log s\to b>0$. In a fixed box start from identity links. Change finitely many links. Let $I$ be the sum of $q_p$ on the faces that they change, counting also faces that meet the boundary of the changed links. Let $O$ be a gauge-invariant open condition on that box satisfied by the changed field. For every $I'>I$ with $b I'<d$, the probability that no translate realizes $O$ tends to zero. For the Wilson weight it is at most
$$
 2^{d-1} e^{-c_1\beta M}+\exp[-c_2 M e^{-I'\beta}],\qquad M\ge c_3 s^d, \tag{5}
$$
for all sufficiently large $s$. The positive constants depend only on the fixed patch, its neighborhood, the aspect and $I'$. One may use only translates on a fixed subgrid.

Select $M$ separated translates, away from the fixed seam, so no face meets two sets of changed links. Pad each set by a finite rectangular box containing the faces used in $O$ and all faces touching a changed link. Condition on the twist and all links except the changed links in these translates. The $M$ conditional integrals factor. Call an exterior good when it admits a completion on its padded box with all plaquette angles below $\epsilon$. This condition is measurable in the exterior (use the infimum of the maximum angle over a fixed countable dense set of completions). In a good box set a coordinate tree to one. Each other link is a path product about a loop that can be tiled by finitely many plaquettes in this box. Thus its angle is at most $C_{\rm box}\epsilon$ by the triangle inequality and conjugation invariance. In that frame, put the changed links in small balls about the prescribed link values. By continuity and the strict inequalities, one choice of $\epsilon$ and ball radii puts every such filling in $O$, with the sum on **all faces incident to the changed links** below $I'$. This gives a conditional probability of at least $v e^{-I'\beta}$, where $v>0$ is the product of Haar ball volumes. Every factor of the conditional denominator is at most one after shifting the Wilson action. All radii are chosen before $K$.

If at least half the boxes are bad, every filling has a face of action $q_p\ge 1-\cos\epsilon=:\delta>0$ in each of at least $\lceil M/2\rceil$ distinct boxes. If there are $m$ faces in one padded box, the union bound and (1) give at most $2^{d-1}2^M(mz^{-1}e^{-\beta\delta})^{\lceil M/2\rceil}$, once the factor in parentheses is below one. Equation (2) makes this at most the first term of (5) for a fixed $c_1>0$. On the other exteriors multiply the conditional miss probabilities on the good boxes. This gives the second term with $c_2=v/2$. This proof quantifies the disjoint-local-insertion argument of row 1157 for the full neutral torus.

**PROVED. Sharp threshold at the fine scale.** Let $H=2(d-1)$, and $M_1=\max_e A_e$ over time links. In 4D SU(2)
$$
 M_1\ \longrightarrow\ C_4=\frac{4}{b}=\frac{12\pi^2}{11}
 \qquad\text{in probability}.                                      \tag{6}
$$
For any $a>C_4$, use (1) on each star with $h=\beta a$. The exponential rate beats the number of sites, and the six normalization factors grow only as a power of $\beta$. For $a<C_4$, rotate one link through an angle $c$ with $a<H(1-\cos c)<C_4$. In a flat exterior the $H$ faces give exactly that total action. The event $A_e>a$ is open, so (5) applies. This also proves the general value $\min(2H,d/b)$ for the 4D circle and for 5D SU(2) on the indicated common numerical test trajectory (choose the angle strictly below the smaller bound when the two bounds coincide). The same four rectangles obey each marginal limit. At fixed K7 couplings every fixed open finite pattern has a positive conditional filling probability bounded below on a box where all links can be varied, since each positive face weight has a fixed positive minimum. Thus its unscaled maximum tends to $2H$ at fixed couplings.

### Testing the same cap after exact dyadic blocking

**PROVED.** Let $M_2$ be the maximum of the *coarse* temporal star action. Use coarse links formed from two consecutive fine links and keep the original neutral weights. In 4D SU(2),
$$
                    M_2\longrightarrow12\quad\text{in probability}.  \tag{7}
$$
This holds also conditional on the fine cap $M_1\le11$, whose probability tends to one by (3).

Here is a finite Wilson configuration that proves (7). Work in a fixed circle subgroup. Use two consecutive layers of time links. In each layer set the angle on the central line to $c$, on its six spatial nearest neighbours to $x=1/4$, and on its twelve face diagonals (offsets $\pm e_i\pm e_j$, $i<j$) to $v=1/12$. Set all other angles to zero. The coarse link at the origin has angle $2c$. The neighbouring coarse temporal links and all spatial links are identity. The coarse star therefore has action $6(1-\cos(2c))$. With $Q(w)=1-\cos w$, the **whole fine cost** is
$$
 I(c)=2\{6Q(c-x)+6Q(x)+24Q(x-v)+48Q(v)\}.                         \tag{8}
$$
Only time-space faces carry action. In one time layer the six neighbours have one central, one axial outer, and four diagonal neighbours each. Each face diagonal has four further neighbours with zero angle. These counts give (8), including every exterior face.

With $c=\pi/2$ the coarse star is exactly 12. Using $Q(w)\le w^2/2$ and $\sin x\ge x-x^3/6$ gives
$$
 I(\pi/2)\le 2\{6(1-1/4+1/384)+3/16+1/3+1/6\}
 =333/32<21/2<4/b .
$$
The last inequality follows from $\pi>157/50$. Apply (5) to each open condition $A^{\rm coarse}_e>12-\epsilon'$, $\epsilon'>0$, with $I'=21/2$. Bound $M_2$ above by 12. This proves (7) with the angles fixed before choosing a cutoff.

There is a larger margin for the cap at 11. Choose $\cos c=1/4$. The coarse action is $45/4$. Since $\sqrt{15}/4>15/16$, $\cos(1/4)\ge31/32$ and $\sin(1/4)\ge95/384$, equation (8) gives $I(c)<8$. Use $I'=8$ in (5). Since $b<3/8$, eventually $\beta<(3/8)\log s$, and $M e^{-8\beta}\ge c_3s$. Thus for some $c_4>0$, at every sufficiently late cutoff and at each of the four tori,
$$
 \Pr_+(M_2\le 11\mid M_1\le 11)\le e^{-c_4s}.                      \tag{9}
$$
To condition, divide the unconditional upper bound by (3)'s passing probability, which tends to one. Constants and the open pattern can be set before all cutoffs. The block side stays at two as $K$ increases. Each individual log mass pays at least $c_4s$ if the same cap is imposed again. Equation (4) requires a different signed estimate to cancel these costs between periods.

**Twins of (7)–(9).** The four-dimensional U(1) half-turn projection admits exactly the same circle-valued pattern, with (1) and (5), so it has the same jump from $C_4$ to 12. For 5D SU(2) on the same numerical sequence the fine threshold is $5/b$ (strictly between 13 and 14). A simpler pattern already breaks its cap at 14. Use two consecutive temporal links at $\cos c=1/4$ with all other links identity. The fine cost is $2\cdot8\cdot3/4=12<5/b$. Its coarse star has action $8\cdot15/8=15$. A fixed open neighborhood therefore violates the cap with probability tending to one somewhere, by (5). The 5D estimate here is a lower bound of 15 in probability for the coarse maximum, in the sense that it exceeds $15-\eta$ for each $\eta>0$ with probability tending to one. At the K7 guide point use its actual shifted action. It is bounded by $39/10$ times $q$ per face. At $-I$ its value is $2\beta_F=3$. A neighbourhood of the displayed coarse pattern has fixed positive weight there. Every open neighbourhood of a maximally rough fine star also occurs somewhere with probability tending to one. K7 has no first-cut estimate of the Wilson form (3) on a fixed-coupling sequence.


### Averaging the shifted grids

**PROVED.** A different cut does survive the first block. Fix a site $x$ and a length $r\le\min(s,T)/4$. At each $x+v$, $v\in\{0,\ldots,r-1\}^d$, take the $H=2(d-1)$ squares of side $r$ that meet the forward time segment there. Average the $r^d$ star sums. Call the result $\bar A_r(x)$. Use the product of seam signs on each tiled square. Sliding the roots defines this test even when $r$ does not divide the periods. The test is gauge invariant. For the Wilson law,
$$
 \Pr_+(\max_x \bar A_r(x)>a)
 \le 2^{d-1} |\Lambda|\,z_\beta^{-H r^d}
 \exp\{-\beta r^{d-4}H F_{r^2}(a/H)\},\qquad
 F_m(u)=m^2[1-\cos(\arccos(1-u)/m)] .                              \tag{10}
$$
Here $0\le a\le 2H$. This bound measures the mass removed jointly by **all** roots, including overlapping ones.

For a square of $m=r^2$ tiles let $\theta$ denote its class angle and $\theta_i$ those of the tiles. Cancelling interior edges expresses the square as a product of conjugated tile transports with the indicated signs. The bi-invariant angular distance gives $\theta\le\sum_i\theta_i$. Reduce the angles until their sum is $\theta\le\pi$. For two such angles of fixed sum, giving them equal values minimizes the sum of $1-\cos$. This follows from the cosine addition formula and the nonnegative cosine of half their sum. Repeated averaging, or successive averaging of the largest and smallest angles, gives $\sum_i q_i\ge m(1-\cos(\theta/m))$. Also $F_m$ is convex and increasing in $u$. Its derivative in the interior is $m\sin(\theta/m)/\sin\theta$, increasing because $t\cot t$ decreases on $(0,\pi)$. At fixed $u$, $F_m(u)$ increases with $m$, by the decrease of $\sin t/t$.

Across the $Hr^d$ squares, let $c_p$ count copies of face $p$, and put $w_p=c_p/r^2$. For a face in the time-$i$ plane the other coordinates fix the transverse offsets. At most $r^2$ choices of the two remaining offsets can cover it. The positive and negative $i$ tiles at a given root have disjoint interiors. Hence $0\le w_p\le1$ and $\sum w_p=Hr^d$. Apply the square inequality and Jensen to get
$$
 r^{d-4}H F_{r^2}(\bar A_r(x)/H)\le \sum_p w_p q_p .
$$
The exponential-moment bound in the proof of (1) extends to these weights. Decompose the weight vector as the average of its threshold indicators $\mathbf1_{\{w_p\ge t\}}$ for $0<t\le1$. Convexity of the log moment gives $\log\mathbb E_+\exp(\beta\sum w_p q_p)\le (d-1)\log2-(\sum w_p)\log z_\beta$. Exponential Markov and a sum over roots prove (10).

**PROVED, a signed four-mass comparison at numerical couplings.** In 4D take $a=33/4$. At $r=2$,
$$
 6 F_4(11/8)=96\bigl[1-\sqrt{1/2+\sqrt5/8}\bigr]>11.
$$
Indeed $\sqrt5<9/4$ and $25/32<(85/96)^2$. Thus the same exponent $11\beta$ is available at every $r\ge2$. On each of the four rectangles $|\Lambda|\le n^4/16$. For
$$
 \log n\le 97\beta/36,\qquad
 6r^4\log(32\beta^{3/2})\le\beta/9,\qquad r\ge2,\quad \beta\ge1,     \tag{11}
$$
(10) gives a loss fraction at most $\tfrac12e^{-\beta/9}$. The first inequality holds eventually on the calibrated subsequence since $1/b=3\pi^2/11<132/49<97/36$. At $r=2$ the second holds for every $\beta\ge 2^{14}$ because at that value the left side is $96\cdot26\log 2<2^{14}/9$, and its ratio to $\beta$ decreases. For any **fixed** finite set of block lengths at least two, all satisfy (11) eventually. More generally, for $k$ lengths satisfying (11), the total probability removed is at most $k e^{-\beta/9}/2$ by addition. Equation (4) gives the signed error with this probability at each of the four masses. In particular the averaged cut at 2 has vanishing loss where (9) gives vanishing acceptance for the single-grid cut. The two estimates refer to different observables on the same neutral laws.

For $\beta\ge64$ the Gaussian lower bound proved with (13) gives $z_\beta\ge1/(2\beta^{3/2})$. In (3) this replaces $32$ by 2. For $\log n\le97\beta/36$ the loss is at most $32\beta^9e^{-2\beta/9}<1/16$ at every $\beta\ge256$. Use $81\log2<512/9$ at 256 and monotonicity thereafter. The possible downward correction in (4) then has magnitude less than $3/15=1/5$ since $-\log(1-p)\le p/(1-p)$. The number 256 controls one fine cut under the stated size restriction.

**Twins of (4), (10), (11).** On the circle the angular argument and $H=6$ are the same. At $\beta\ge1$ its lower bound $1/(8\sqrt\beta)$ also implies (2), so (11) and the signed error follow unchanged. For its 256 comparison, integrating $|\theta|\le1/\sqrt\beta$ gives $z_\beta\ge e^{-1/2}/(\pi\sqrt\beta)>1/(2\beta^{3/2})$ when $\beta\ge64$. In 5D, $H=8$ and (10) gains a factor $r$ in the exponent, with $|\Lambda|\asymp n^5$ at the same aspect. At the cut $a=11H/8=11$, $rH F_{r^2}(11/8)\ge 2\cdot8\cdot11/6>5/b$ for $r\ge2$. Thus every fixed averaged block length passes with high probability. Its fine test uses the threshold $5/b$ from (6). At K7 use $\beta_F$ in the negative exponent in (10), since $V(q)\ge\beta_Fq$, and use the mixed-action $z$ in its prefactor. On the fixed guide point any fixed $r$ admits a local field with all those square holonomies equal to $-I$. Inside the test box set the time-link angle to $\pi\sum_i y_i/r^2$ in a fixed circle, and set spatial links to identity. A side-$r$ square then has angle $\pm\pi$. The field extends by identity outside a finite box. A small open neighbourhood has a fixed positive filling probability. Some translate therefore exceeds every $a<2H$ with probability tending to one. K7 gives no rare-cut conclusion at fixed $r$. Identity (4) itself holds for all three twins.

### What these averages read at a physical length

**CITED.** Row 1145, §1, integrates links that share no plaquette and bounds the conditional Fourier coefficients of their straight product. In particular a fixed physical straight grid with a fixed number of links converges in density to product Haar. The number of sites and the number of shifted loops used in our maximum both grow with the cutoff. We use the same one-link method and count the transverse translates explicitly. [Conditional path estimate](gap-solve2-astra62.md)

**PROVED.** Let $g=\dim G$, $H=2(d-1)$, and $\xi=2H\beta/(2H\beta+g)$. For any even $r\le\min(s,T)/4$, with $m=(r/2)^{d-1}$ and $u>0$,
$$
 \Pr_+\left(\max_x |\bar A_r(x)/H-1|>\xi^r+u\right)
 \le 2H\,2^{d-1}|\Lambda|r\exp(-m u^2/2).                       \tag{12}
$$
Indeed, condition on the centre cut and the exterior of the $r$ links of one side of a square. No elementary face uses two of these links. Each conditional link weight has the form $\exp(h\cdot U)$ on $S^g$, in the quaternion or circle coordinates, with $|h|\le H\beta$. For $E=|h|$ let $c$ be the component along $h$. Rotational symmetry and integration of the spherical divergence of $e^{Ec}\nabla c$ give $g\mathbb E c=E\mathbb E(1-c^2)$. Thus $0\le\|\mathbb EU\|=\mathbb E c\le2E/(2E+g)$, using $1-c^2\le2(1-c)$. At $h=0$ the mean is zero. The fixed seam sign changes only the sign of the observed trace. Conditional independence and multiplication of the mean matrices bound the absolute conditional mean of the normalized loop trace by $\xi^r$.

Fix the root, orientation, sign, and the time offset. Split the $r^{d-1}$ spatial shifts by their coordinate parities. Each of the $2^{d-1}$ classes has $m$ loops. Pick the forward time segment at the root of each loop. These segments are separated transversely by at least two lattice spacings. No two chosen links share a plaquette. The opposite time segment of each square lies outside the entire interval of root offsets in direction $i$, since it is displaced by $+r$ or $-r$. The embedding bound prevents periodic overlap. Thus no other side of any loop uses a chosen link. Condition jointly on the other links and the cut. The $m$ signed real traces are now independent in $[-1,1]$, with individual conditional means in $[-\xi^r,\xi^r]$. Its bounded range gives variance at most one under every exponential tilt. Integrate this bound twice for its centered log moment and apply exponential Markov. Each class mean exceeds its conditional mean by $u$, in either specified direction, with probability at most $e^{-m u^2/2}$. If the full average violates the stated interval, one class violates it. Sum over classes, time offsets, signs, orientations and roots. This proves (12) for the joint positive neutral law.

For 4D Wilson SU(2), $r\ge64(1+\beta)$ implies $\xi^r\le e^{-3}<1/16$. With $u=1/4$, even the upper endpoint is below the cut $\bar A_r/H=11/8$. There is an explicit budget for any number of these cuts. Take $\beta\ge1$, $\log n\le97\beta/36$, and $R=\lceil64(1+\beta)\rceil$. The total probability removed on each torus by **all** admissible even lengths $r\ge R$ is at most
$$
 p_* \le 96|\Lambda|\sum_{r\ge R} r e^{-r^3/256}
 \le 12\exp\{97\beta/9-R^3/512\}\le e^{-\beta}.
$$
For $r\ge64$, $r\le e^{r^3/512}$. Bound the remaining series by its first term times $(1-e^{-3R^2/512})^{-1}\le2$. Now impose these cuts one at a time. On each torus the successive log-mass losses are nonnegative and sum to at most $p_* /(1-p_*)$. Thus in the geometric log-purity step (4), the total of all downward corrections is at most $3p_* /(1-p_*)$, and the same holds for all upward corrections. This also bounds every prefix, with constants independent of the number of doublings.

At any fixed positive physical length within the stated embedding range, $r$ is proportional to $n$. Then $\xi^r\to0$, and (12) with $u=r^{-(d-1)/4}$ proves $\max_x|\bar A_r(x)/H-1|\to0$ in probability on each of the two periods at both spatial sizes. Any *fixed bounded Lipschitz* function of finitely many such averages has the same limiting expectation on the four tori, its value at the constant vector one for the averages divided by $H$.

**Twins of (12).** In 4D U(1) use $g=1,H=6$, and in 5D SU(2) use $g=3,H=8$. The same $64(1+\beta)$ and $u=1/4$ suffice at the common numerical slope. In 5D the tail has $m=(r/2)^4$. Since $|\Lambda|\le n^5/8$, the corresponding joint loss on one torus is at most $64\exp(485\beta/36-R^4/1024)\le e^{-\beta}$ under the same size condition. In 4D U(1) the displayed $p_*$ bound applies directly. At the fixed K7 guide point $(\beta_F,\beta_A)=(3/2,9/10)$, each shifted face action lies between zero and $507/160$, by maximizing its quadratic in $q$. Each conditional one-link density thus contains Haar probability with weight at least $\varepsilon=\exp(-507H/160)$. Its matrix mean has norm at most $1-\varepsilon$. The same proof gives (12) with $\xi=1-\varepsilon$. For $R\ge\max(64,3/\varepsilon)$ the same geometric-series bound on this four-dimensional torus is $192|\Lambda|e^{-R^3/512}$, useful when $R$ also grows with volume. In particular the macroscopic averages converge to $H$ there as well. This coexists with the fixed-$r$ lower example after (11), since the limits have different orders.

### Keeping the same threshold at the first two lengths

**PROVED.** The relative normalization for a partial tilt costs less than deletion. In SU(2) the change of variable $v=2\sin(\theta/2)$ gives
$$
 z_\beta=\frac2\pi\int_0^2 v^2(1-v^2/4)^{1/2}e^{-\beta v^2/2}\,dv,
 \qquad \frac{z_{\beta/4}}{z_\beta}\le8 .                           \tag{13}
$$
After substitution the scaled interval widens and the square-root factor increases with $\beta$. Hence $\beta^{3/2}z_\beta$ increases, which proves (13). In the layer proof of (1) use a $3/4$ tilt. Row 1797, (4), proves the required order of the normalized electric convolutions as a product of increasing adjacent Bessel ratios. It bounds the cost per tilted face by $z_{\beta/4}/z_\beta$. The threshold interpolation after (10) keeps the same bound for fractional weights. Thus (10) also holds with $z_\beta^{-Hr^d}$ replaced by $8^{Hr^d}$ and its negative exponent multiplied by $3/4$. The circle uses row 1797's bound $4^g=4\le8$. Five-dimensional SU(2) obeys (13) without a change.

Two consequences specify the scale and the numerical size of this improvement. Throughout take $n\ge4096$ and $\log n\le97\beta/36$.

- The **same cap 11** at $r=1,2$ passes on each 4D torus with loss less than $1/8$ for $\beta\ge256$. At length one, use (11)'s fine-cut comparison. At length two, $6F_4(11/6)>18$. In fact $\cos(\theta/2)=1/\sqrt{12}<3/10$ at $\cos\theta=-5/6$, whence $\cos(\theta/4)<13/16$. The total bound for this second cut is at most $\tfrac12\,8^{96}e^{-49\beta/18}<1/16$. Both losses tend to zero on the calibrated subsequence.
- A looser **common cap $95/8<12$** already passes at both lengths with loss less than $1/8$ for $\beta\ge32$. For SU(2), lower-bound the square root in (13) by $1-v^2/4$ and extend that lower integral to infinity, where its added integrand is nonpositive. Gaussian integration gives $z_\beta\ge\sqrt{2/\pi}(1-3/(4\beta))\beta^{-3/2}\ge(3/4)\beta^{-3/2}$ for $\beta\ge32$. The circle satisfies this last bound by the interval estimate after (11). At length one the failure bound is $\tfrac12(4/3)^6\beta^9 e^{-79\beta/72}<1/16$. At 32 this follows from $\log2<347/500$, $\log(4/3)<29/100$, and $48(347/500)+6(29/100)<316/9$. The ratio decreases thereafter. At length two $6F_4(95/48)>24$, since $\cos(\theta/2)=1/\sqrt{96}<1/8$. Its failure bound is $\tfrac12\,8^{96}e^{-65\beta/9}<1/16$ for $\beta\ge32$. Both bounds are strict and tend to zero. The unaveraged coarse maximum still exceeds this looser threshold with probability tending to one, by (7).

In either case impose both cuts on each rectangle and write $P_c$ for their retained purity. Substitution in (4) gives the finite bound
$$
 \Delta\log P_c-3\log(8/7)\le \Delta\log P\le\Delta\log P_c+3\log(8/7).
$$
The error tends to zero on the calibrated subsequence. This interval still contains the unknown retained step.

The log bounds used here follow, for example, by integrating the geometric series for $\log x=2\sum_{k\ge0}z^{2k+1}/(2k+1)$, $z=(x-1)/(x+1)$. For $\log2$ retain the terms through $k=2$ and bound the tail by $2z^7/[7(1-z^2)]$ at $z=1/3$. For $\log(4/3)$ retain the first term and bound the tail by $2z^3/[3(1-z^2)]$ at $z=1/7$. These are hand inequalities.

**Twins of the common caps.** The same two-length, four-mass bounds hold for the 4D circle. In 5D the fine maximum tends to $5/b>13$, so either numerical common cap in these bullets fails already at length one on the common slope. A cap at 14 passes at length one asymptotically and, by (10), also for the translated average at length two. At K7 the fixed-length open pattern gives maximum $2H$ in the large-volume limit. Thus both common caps in the bullets fail at the guide point. The log-mass comparison (4) uses the appropriate four positive integrals in each case.

### The sign in the actual transfer

**PROVED, exact finite-volume test.** Return to the original Wilson integrals. Let $N$ count coarse temporal stars over 11 on the straight grid of spacing two. Give each configuration a factor $e^{-hN}$, $h\ge0$, and call the positive neutral mass $Z_h(s,a)$. Put
$$
 \mathcal D f=f(2n,2)-2f(2n,1)-f(n,2)+2f(n,1),\qquad
 \rho_{s,a}(h)=\mathbb E_{s,a,h}N/|\Lambda_{s,a}|.
$$
By differentiation, with $V_n=|\Lambda_{n,1}|$ in four dimensions,
$$
 \mathcal D\log Z_\infty-\mathcal D\log Z_0
 =-2V_n\int_0^\infty
 \bigl[16(\rho_{2n,2}-\rho_{2n,1})-(\rho_{n,2}-\rho_{n,1})\bigr]\,dh . \tag{14}
$$
Indeed $|\Lambda_{2n,1}|=16V_n$. The identity for a finite upper limit follows from the boundedness of $N$ on a finite lattice. Each $Z_\infty$ is positive since the periodic term includes a neighbourhood of the identity. The four integrals of $\mathbb E_hN$ therefore exist separately. A bulk density independent of the time period cancels **exactly** in (14).

One can locate the missing sign in the spectrum. At fixed $s$, integrate the Wilson action and this penalty on one slab of width two. Split the magnetic weights on its end slices in half. Call the resulting transfer $K_h$. Each tested square and both time links of its central segment lie in this slab. Reflection interchanges its ends and preserves each real star sum. Thus the kernel is symmetric. It is bounded on a finite product of compact groups and is Hilbert–Schmidt, as is its $h$ derivative. Integration of the time links gives gauge invariance, and the spatial centre transformations commute with the kernel. Closing the slab product with the centre average restricts its trace to the neutral space. At $h=0$ this is the ordinary two-layer Wilson transfer. The underlying gauge projection and periodic trace are GL8 in the outline, lines 2315–2335. [Index entry](sa-index/chunk-02.md) All time powers $k=s/1024$ for period $s/512$ are even by the original choice of $\ell$.

Use an orthonormal eigenbasis for $K_h$ on the neutral space. For each nonzero eigenvalue set
$$
 w_i=|\lambda_i|^k,\qquad p_i=w_i/\sum_j w_j,\qquad
 A_i=-\langle u_i,K'_h u_i\rangle/\lambda_i .
$$
Then the **true** penalized log purity on side $s$ obeys
$$
 \partial_h\log P_h(s)=
 -2k\frac{\operatorname{Cov}_{p}(A_i,w_i)}{\mathbb E_p w_i}.       \tag{15}
$$
For the proof, cyclicity gives $\partial_h\operatorname{Tr}K_h^k=k\operatorname{Tr}(K_h^{k-1}K'_h)$. Terms with $\lambda_i=0$ vanish. The trace converges by the Hilbert–Schmidt inequality even at $k=2$. Divide by the trace to get $-k\mathbb E_p A_i$. At twice the period the weights become $p_i w_i/\mathbb E_p w_i$. Subtract twice the first derivative. This derivation requires neither nonnegative one-slab eigenvalues nor derivatives of individual eigenvectors. It also gives the formula with the first fine cap imposed in every fine slab.

**ARGUED, limit of the signed estimate.** Equation (9) forces large individual log losses for the straight cap. It gives no sign to the combination (14). For the averaged cap, equations (4), (10), (12) and (13) control the error of replacing all four masses in the specified length ranges. This cut keeps a function of many overlapping grids. An exact pushforward keeps its total mass. A common coarse transfer with a proved physical decrement, or a gain for the retained four-mass ratio, is still missing. The range between (11) and the long-length condition of (12) is also uncovered by those uniform estimates. The concentration at fixed physical length makes every fixed bounded Lipschitz reading of the normalized averages converge to the same number at the two periods. It cannot evaluate a difference of unnormalized log masses by itself.

As a check on that inference, row 1830 already constructs a neutral two-state factor which preserves all normalized Wilson-field expectations while changing the log-purity doubling step by $\log[p(2^{-1/2})/(5/9)]<0$, with $p(w)=(1+w^2)/(1+w)^2$. The physical Wilson transfer in (15) is fixed. The example tests an inference from normalized observations alone. Row 1145, (16)–(18), also already removes the vertex gauge projection at physical time and places the physical electric-flux sectors in the trivial vertex representation. Using that result still leaves the neutral covariance in (15). [Neutral-factor test](gap-step1-uniform-astra62.md) · [Vertex projection](gap-solve2-astra62.md)

**Twins of the sign test.** Equations (14) and (15) hold in 4D U(1) with its eight half-turns. In 5D SU(2) the spatial doubling and time doubling give the factor 32 in (14), and the trace uses all sixteen centre cuts. At K7 use the bounded mixed action in every slab and the mixed neutral transfer in (15). Reflection symmetry and the even trace powers still apply. Neither the integral nor the covariance has a proved physical sign in these tests. The group and dimension enter the local thresholds above. A strictly positive SU(2) purity increment on the calibrated tori would need information that distinguishes their neutral spectra.

## Ladder update

**PROVED in this research note, by hand and unchecked.** On the calibrated 4D Wilson rectangles, the largest fine temporal star tends to $12\pi^2/11$. Its largest straight dyadic image tends to 12, including after the fine cap at 11. Averaging the shifted images permits the same cap at both lengths for $\beta\ge256$, or the cap $95/8$ for $\beta\ge32$, when $\log n\le97\beta/36$. In each case the resulting four-mass comparison has the signed bounds (4). Equations (11) and (12) give further ranges of block lengths with vanishing cutoff error. All constants in these tests are fixed before the cutoffs.

**ARGUED.** FLOOR FL3b and the trajectory step remain open. A return to a class of actions with a physical decrement has not been constructed. The signed value of the retained purity gain has not been bounded from below by a positive margin. The U(1), 5D and K7 tests are recorded above for the same observables. The published inputs are credited at their uses. A Python fractions check agreed with seven rational estimates. It served as a guide. All new arguments are by hand. No Lean calculation or independent check was used to discharge them. It grants no status.

RESULT: No new weak floor proved. The band remains $(0.400,y_F)$ with existential $y_F>2^{2800}$. The number 32 controls a two-length cut comparison only.
