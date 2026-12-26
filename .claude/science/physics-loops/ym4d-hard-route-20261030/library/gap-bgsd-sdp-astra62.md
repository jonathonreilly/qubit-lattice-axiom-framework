## Repo search

Checkout `9a1428993`. The task-specific prior was absent. I searched `origin/main` (8b11ae2bb95e), `pr/10114` (f76f6c649cff), `pr/10133` (89faef229ff6), `pr/10134` (1e70c7211a2c), and `pr/10141` (c73ad7b177d9). BG-FM-ID, BG-SD-FLOW, KL-WALL, triangle-wave torque/background and impedance-subtracted coupling/stiffness gave zero hits on those refs. The Wilson/SU(2) search near weak pin, soft pin or coarse-site Ward also gave zero. Broader terms were SD, semidefinite, BOOT_eps and Kazakov–Zheng.

- CITED. On main, `research/mass-gap/ROWS.md:51` requests a literature search. `research/mass-gap/library/gap-mid-max.md:81–87` asks whether two symmetric RP/SD states agree on one central plaquette within epsilon. It gives the SU(2) trace reduction and leaves agreement open.
- CITED. Main's `docs/INDUSTRIAL_SDP_BOOTSTRAP_LATTICE_BRACKET_NOTE_2026-05-03.md:32–48,122–135` gives an all-ones feasible point with plaquette upper optimum one. Its comparison and `plaquette-bootstrap-closure-20260503/LITERATURE_BRIDGES.md:11–12` concern the plaquette average.
- CITED. Lane files `gap-sk-dual-neon.md` (1787) and `gap-sk-dual-neon-check-opus.md` (1811) give the covariance formula, the corrected finite-moment obstruction and the isotropic plaquette example. `lean/isosd/IsoSD.lean:40–81,674–718` gives $719/5003\le u\le8123/9999$ at beta two in the 4D limit, conditional on its isotropic constraints. The background pin changes the equations. Row 1787 (3.3) bounds a pin mean using $s+6\beta$.
- CITED. `gap-band-tool-neon.md:125–140,250–273,325–328` proposes the test and the tilted torque identity. It gives no width. `fc-r2.md` (G0) treats a seam exponent. `gap-floor-fl3b-astra62-check-opus.md:96–105` explains the nonlinear first moment of a raw-face-mean pin. The November 8 search digest covers other targets. The assignment at `open-registry.md:362,779` concerns a conditional T-step layer. I found no competing row for this test.

The initial plan was to check prior results, build the pinned moment equations, solve the width test, replay the certificates and update the ladder.

## Width of the coupling decrement

ARGUED (numerical search followed by exact rational replay). With the straight two-link pin, **$s=\beta$ misses the $0.064$ width at all three couplings**. The miss persists with every ordinary ten-edge loop equation, all selected marked equations and both tilted profiles in a single system. A fixed pin $s=1$ also misses. The allowed soft choice $s=\beta/32$ **passes at all three**. Its intervals place the decrement close to the entire input $y$. The straight-pin hand bound below gives $\Delta y\ge\beta/16$ for every $s>0$ in 4D. Even at $\beta=2$, this exceeds $0.064$.

The main table uses $R=1$, four coarse sites per axis and $s=\beta$. Here $r=D(\pi)/s$, $y=\beta/4$, $y'=sr/[16(1-r)]$ and $\Delta y=y-y'$ on the positive branch. For the signed increment $y'-y$, negate and reverse the decrement endpoints. Its width is the same. The fourth column encloses the physical decrement. The last column encloses the width of the SDP range of $\Delta y$. Its lower end comes from two feasible moment vectors. Its upper end comes from a dual bound and $D\ge0$. Both columns use outward rounding. All three levels contain the complete ordinary same-endpoint path matrices through perimeter eight. The larger cutoffs add the stated longer loop families and SD rows.

| $\beta$ | Fine-edge cutoff | Larger feasible $r$ | Enclosure of $\Delta y$ | Width of SDP range |
|---:|---:|---:|---:|---:|
| 2 | 8 | 639/1000 | [0.2658, 1/2] | [0.2212, 0.2342] |
| 2 | 12 | 627/1000 | [0.2658, 1/2] | [0.2101, 0.2342] |
| 2 | 16 | 617/1000 | [0.2667, 1/2] | [0.2013, 0.2333] |
| 4 | 8 | 86/125 | [0.4140, 1] | [0.5512, 0.5860] |
| 4 | 12 | 679/1000 | [0.4140, 1] | [0.5288, 0.5860] |
| 4 | 16 | 679/1000 | [0.4163, 1] | [0.5288, 0.5837] |
| 8 | 8 | 697/1000 | [0.6782, 2] | [1.1501, 1.3218] |
| 8 | 12 | 87/125 | [0.6782, 2] | [1.1447, 1.3218] |
| 8 | 16 | 347/500 | [0.6837, 2] | [1.1339, 1.3163] |

Each smaller witness in this table attains $r=0$. For that endpoint I imposed zero parallel-pin colour covariance at every nonzero displacement and $u=sC(0)$. At $L=16,\beta=2$ the isolated replay accepted all 2,186 pivots, including 57 zero pivots with zero residual columns. Thus the upper endpoint $\Delta y=\beta/4$ is attained within the SDP. I imposed the same value at the second transverse momentum, $D(\pi/2)/s=r$, on every listed witness. Fixing both objectives in the search can only lower our witness separation. The finite Wilson law has one fixed value within its enclosure. The two feasible vectors establish freedom of the relaxation independently of the optimizer.

GUESSED. Row 1834, line 327, estimates the dyadic one-step loss as $0.0644$ from one loop. Its line 130 proposes the separate half-step margin $0.032$ at $L_c=2$. I use the requested width threshold $0.064$ throughout.

### What stays loose

ARGUED (exact rational replay). At cutoff 16, start at the checked $r=1/2$ point. Freeze the constant and every stored trace whose fine bonds have connected support, including every stored ordinary single Wilson loop and $u=E[c(W)]$. This fixes 7,972 of 8,456 coordinates. The remaining 484 enter 74 nonconstant SD rows and 72 nonconstant PSD blocks. At **each** coupling I found a second rational point at $r=1/1000$ with exactly those same 7,972 values. I checked the reconstructed vectors in the original 200-block problem.

At $\beta=2$ the common $u$ is $84826005901/10^{11}$. The transverse covariance changes from $(u-1/2)/2$ to $(u-1/1000)/2$. At $\beta=4,8$, the common $u$ is $45298427213/(5\cdot10^{10})$ and $18999163361/(2\cdot10^{10})$, respectively. At $\beta=2$ these two points alone give width at least $499/3996$. The separation comes from disconnected path moments. Any additional constraint on just those fixed coordinates which accepts one witness accepts both.

CITED and PROVED by application (longitudinal control). The outline already gives the endpoint covariance rule at 9669–9674 and the Hessian identity $D^2F(0)[d\chi,C]=0$ in PH8 at 13048–13065 (index chunks 09 and 12). Here a periodic coarse gradient in the active link direction is pure gauge. Change fine link variables by the corresponding rotations at the coarse sites. The Wilson factors stay fixed, and the soft pins change covariantly. Thus $D_\parallel(k)=0$ at $k=\pi/2,\pi$, with no small-coupling assumption. I also used the SD identities from rotating a whole coarse site. Its $2d$ incident pins enter the equation and its Wilson derivatives cancel. Tests include all displaced parallel pin pairs, words on the incident star, and paths around a coarse plaquette. This identity holds in U(1), in 5D and for K7 because each fine plaquette weight is a class function.

ARGUED (stronger SDP replay). With these conditions and the associated Gram and RP blocks, the system has 9,942 coordinates, 1,473 equalities before the two target rows, and 206 PSD blocks. At all three couplings $r=1/100$ and $r=1/2$ each passed 1,475 equalities and 2,247 pivot tests. The resulting width floors are $49/396$, $49/198$ and $49/99$. Even an exact longitudinal response leaves the transverse width above target. At $r=0$ the first gauge-constrained trials missed a scalar PSD block. Enforcing covariance supported at the origin repaired that block, but the new trials had a negative rational pivot in a $10\times10$ block. The zero endpoint for this extension remains open.

### How pin stiffness changes the answer

PROVED (soft-pin width pass). Row 1834 allows every $s>0$. Orient all $2d$ coarse pins $P_j$ out of the starting site of $W$, taking an inverse on each incoming pin. The coarse-site SD equation with test $c(W)$ gives $n u=s\sum_j V(W,P_j)$, with $V(W,P_j)$ the mean dot product of their vector parts, $n=3$ for SU(2) and $n=1$ for U(1). The flat torus makes the scalar second moments of all these pins equal. Their vector Gram bound and scalar variance give $V(W,P_j)\le1-E[c(W)^2]\le1-u^2$. Thus

$$
 0\le r\le u,\qquad n u\le 2ds(1-u^2).
$$

This uses fine words of length at most four in the coarse-star test. It holds for either Wilson group, in 5D, and for K7. For $s=\beta/32$ at the three specified Wilson couplings, $s\le1/4$. In 4D SU(2), insertion of $u=1/2$ gives $n u\ge 2ds(1-u^2)$, so $u\le1/2$ and the width is at most $s/16\le1/64$. In all three controls use $u=4/5$ as a common comparison value in the same inequality. This gives width at most $s/4\le1/16<0.064$. The K7 statement uses the same soft $s$, with its own input $y$. The bound locates $\Delta y$ close to the whole bare $y$. It therefore passes the stated **width** test even in the twins. It does not locate a Wilson decrement of magnitude $0.064$.

ARGUED (rational dual certificates). The local cutoff-eight SDP with the coarse-site equations gave the following soft-pin intervals at $R=1$. Each certificate was rebuilt by `python3 -I -B dual_check.py`. Any higher cutoff that retains these same rows and blocks inherits the soft upper width. At fixed $s=1$, the cutoff-twelve system admits $r=1/1000$ and $r=13/25$ at all three couplings. Their width separation is $4325/63936>0.064$. Its outer width bounds are in the last column.

| $\beta$ | Soft $s$ | Soft enclosure of $\Delta y$ | Soft width at most | $s=1$ width at most |
|---:|---:|---:|---:|---:|
| 2 | 1/16 | [0.499878, 1/2] | 0.000122 | 0.144898 |
| 4 | 1/8 | [0.999012, 1] | 0.000988 | 0.191982 |
| 8 | 1/4 | [1.992031, 2] | 0.007969 | 0.226110 |

At $\beta=2$ the soft dual uses 16 rank-one cuts and gives $D(\pi)\le317370215572411/167772160000000000$. The exact width bound is $317370215572411/2603107784813462784$. At $\beta=4$ the 16-cut certificate gives width at most $588439224819413/595768419223115136$. At $\beta=8$ the 19-cut certificate gives width at most $14165416128888981/1777767927751105216$. The star argument uses only the gauge transformation of the endpoint, the unit norm, the equal pin moments and diamagnetism. An averaged pin with these properties has the same soft upper bound.

At $R=2$ I also imposed the literal subtraction $4/s$ on the soft-pin data. If $D(\pi/2)\le d_*<s/2$, then the width is at most $s d_*/[8(s-2d_*)]$. The isolated dual replays give upper widths $0.000246$, $0.002262$ and $0.032521$ in 4D Wilson. The last bound before rounding is $14165416128888981/435590647751105216$. Thus both finite profiles pass with these soft pins. Only the $R=1$ formula has the stated tree convention for the step.

The same $R=2$ calculation gave these upper widths in the controls. The Wilson couplings are 2, 4 and 8 in order. K7 keeps its mixed action fixed.

| Control | $s=1/16$ | $s=1/8$ | $s=1/4$ |
|---|---:|---:|---:|
| 4D U(1) | 0.001943 | 0.126549 | unbounded |
| 5D SU(2) | 0.000390 | 0.003809 | 0.146859 |
| 4D K7 | 0.000198 | 0.001962 | 0.031732 |

The three control failures also have primal tests. In U(1) at $\beta=4$, $r=1/10000$ and $91/200$ give width at least $113725/1439712>0.064$. At $\beta=8$ the U(1) points $1/10000$ and $1/2$ make the positive-branch range unbounded by convexity. In 5D at $\beta=8$, $r=1/10000$ and $43/100$ give width at least $107475/1119776>0.064$. These points constrain only $D(\pi/2)$ and pass the original coarse-site Ward, Fourier and PSD blocks. K7 passes all three literal soft $R=2$ tests.

There is also a short certificate in named moments. Put $U=8s/3$ and $V_j=V(W,P_j)$. Then $U-r=(s/3)\sum_j(1-V_j)+s\widehat C+(s\sum_jV_j-3u)/3$. The first term is a sum of nonnegative trace-box bounds, the second is a Fourier PSD bound, and the last is zero by SD. Isolated Fraction replay gave widths at most $1/1280,1/256,1/32$, respectively. Each is below $8/125$. This certificate can be checked from the displayed identity alone.

## Observable fixed before the solve

Use the normalized trace $c(A)=\operatorname{tr}(A)/2$ and $T=i\sigma_3$. For coarse site $z$ set $W_{z,\mu}=U_{2z,\mu}U_{2z+e_\mu,\mu}$. Write $j=z_1\bmod 2R$ and $h_z=(\min(j,2R-j)-R/2)/2$. The only nonidentity background links are $V_{z,2}=\exp(\theta h_z T)$. The integral $Z(\theta)$ uses product Haar measure and the log weight

$$
 H=\beta\sum_p c(U_p)+s\sum_{z,\mu} c(V_{z,\mu}^{-1}W_{z,\mu}).
$$

PROVED (finite-volume differentiation). Write $u_z=c(W_{z,2})$, $v_z=-c(TW_{z,2})$, $N_c=|\Lambda'|$ and $f_R(\theta)=[\log Z(0)-\log Z(\theta)]/N_c$. Row 1834 gives the exact first moment

$$
 f'_R(\theta)=\mathcal J_R(\theta)
   ={s\over N_c}\sum_z h_z E_\theta[u_z\sin(h_z\theta)-v_z\cos(h_z\theta)].
$$

The curvature in its convention is $b_R=4 f''_R(0)$. The torus is finite and the first two derivatives of the weight are bounded. At zero field global colour conjugation gives $E v_z=0$. Direct differentiation gives

$$
 b_R=4\left[s\,\overline{h^2}\,E u_0
       -\frac{s^2}{N_c} E_0\!\left[\left(\sum_z h_z v_z\right)^2\right]\right].
$$

Here $L_c=2$. The waves for $R=1,2$ are single Fourier modes at $q=\pi,\pi/2$. Their respective $\overline{h^2}$ are $1/16,1/8$. Thus $b_R=D(q)/w(q)$ with $w=4,2$ and $D(q)=s E u_0-s^2\widehat C(q)$ in the notation of row 1787. Here $\widehat C(q)=\sum_{z\in\Lambda'}\cos(qz_1)E_0[v_0v_z]$. On the bare Wilson input the loss per site on the same triangle is $\beta(1-\cos(\theta/2))$, so its curvature coefficient is $\beta$ and $y=\beta/4$. For K7 that coefficient is $\beta_F+8\beta_A/3$. I report the **decrement** $y-y'$, where $4y'=b_1/(1-4b_1/s)$ on the positive branch. At $R=2$ the same $4/s$ subtraction is an extra convention. Row 1834 states its tree calibration for $R=1$ and the bulk slab.

The test uses the straight two-link pin in row 1834(iii), coarse side four, fine side eight, and $s=\beta$ ($\alpha=1$). The row leaves $s$ and the side free. This choice fixes both before fitting and includes both profiles on the same box. Part (iv) gives its tree identification for an averaged path. On this fine torus the only two-edge path from $x$ to $x+2e_\mu$ takes two forward steps. Parallel strands require endpoint transports and an averaging rule. Their choice enters the loop equations. U(1) has the same derivative with $v=\sin\arg W$. Complex conjugation of all links supplies its sign symmetry. Five-dimensional SU(2) has the same derivative with a fifth coordinate in the sum. K7 changes the measure in both terms.

## The straight pin already gives a decrement in its controls

PROVED (hand bound at finite coupling). On each direction-2 coarse path rotate its first link on the left and its last link on the right through $t h_z T/2$. Let $L$ be the derivative of this product Haar motion, $X=\sum h_z v_z$ and $S=L\log(\text{weight})$ at zero background. Haar integration gives $E[XS]=-E[LX]=-N_c\overline{h^2}u$ and $E S^2=-E[L^2\log(\text{weight})]$. Here $u=E c(W_0)$. The path feels both halves of the rotation. Each fine plaquette feels at most one moving link, since parallel active lines are two fine spacings apart. Reflection about the path midpoint gives equal mean staple sums at its two ends. Write $A=(\beta/2)\sum_{p\ni e} E c(U_p)$ for the first link $e$. The resulting Gram block, divided by the common positive factor and with a change of sign of the score, is

$$
 \begin{pmatrix}\widehat C(q)&u\\u&su+A\end{pmatrix}\succeq0.
$$

For $R=1$ this gives $D(\pi)\le su-s^2u^2/(su+A)$. If the denominator is zero, the block forces $u=0$ and the same upper bound follows by continuity. Row 1834(ii) gives $D\ge0$ at the two triangle modes. For the constant mode the crossing factor is a unitary insertion in the positive transfer product, as in check 1811, item (2). The same argument uses nonnegative character coefficients for K7 and Fourier coefficients for U(1). Together $D\ge0$ and $\widehat C\ge0$ give $u\ge0$. Since $u\le1$ and $A\le(d-1)\beta$, increasing $A$ to its cap and then increasing $u$ to one gives $D(\pi)\le s(d-1)\beta/[s+(d-1)\beta]$. The subtraction therefore gives $\beta'_{\rm eff}\le(d-1)\beta/4$. In 4D, even the U(1) twin certifies a decrement of at least $\beta/16$. In 5D this bound gives $\beta'_{\rm eff}\le\beta$. For K7 replace each $\beta E c_p$ in the staple sum by $E[\beta_F c_p+(8\beta_A/3)(c_p^2-(U_p)_3^2)]$, with the insertion based at the rotated endpoint. Its cap is $\beta_F+8\beta_A/3$. The Wilson/5D conclusions use the bare Wilson weight. A strictly positive sign at fixed momentum can thus arise with the wrong twin response.

An independent hand check also bounds the finite-angle integral. In $Z(\theta)/Z(0)$ make the same Haar change of variables with rotation parameter $\lambda\theta$. Jensen bounds the log loss above by the mean action loss at zero field. A direction-2 pin feels angle $(1-\lambda)h_z\theta$. Each moved plaquette feels $\lambda h_z\theta/2$. The sine terms have zero mean by colour symmetry. Use $1-\cos x\le x^2/2$ and $c\le1$. Then

$$
 0\le 8 f_R(\theta)/\theta^2\le 4\overline{h^2}\,[s(1-\lambda)^2+(d-1)\beta\lambda^2].
$$

Minimization gives $\lambda=s/[s+(d-1)\beta]$ and reproduces the curvature cap. The same change works in U(1) and in 5D. For K7 use the pointwise upper bound $\beta_F+8\beta_A/3$ on the negative second derivative of a single plaquette term along a unit rotation. This verifies the cap on the integral without a quadrature assumption.

CITED and PROVED by substitution. Row 1754 gives the straight-pin tree response in `gap-floor-fl1-astra62.md:132–162` as $D_{\rm tree}(q)=\beta/[\alpha^{-1}+G(w)]$, $G(w)=1/w+6/(32+w)+5/(96+w)$, $s=\alpha\beta$. At $R=1$, $G(4)=7/15$, so $\beta'_{\rm eff,tree}/\beta=15/28$, independent of $s$. The same number holds for U(1). In 5D the same alias sum gives $4G_5(4)=(1+3/3+3/5+1/7)/2=48/35$, hence $35/48$. K7 has the same quadratic form with the small-field coefficient $\beta_F+8\beta_A/3$. These numbers belong to the straight pin at fixed coarse momentum. The low-momentum tree slope in row 1754 has the expected dimensional scaling.

The one-plaquette Ward reduction in row 1834(iii) cannot be imposed on these data. The exact constant-test equation is $0=E[D_e\log(\text{weight})]$. Reflecting a transverse coordinate preserves the active link and commutes with its left rotation. Its two plaquette *derivatives* have equal expectations. Inverting the loop also inverts the occurrence of the varied link. Dropping these two terms on grounds of opposite orientation loses one sign. I retained every incident plaquette and the pin. The differentiated-log first moment still holds.

CITED and PROVED at tree level using the quadratic operator of row 1754. For the straight pin, $k_2=0$, $k_1=\pm\pi/2$, and $(k_3,k_4)\in\{0,\pi\}^2$. The four transverse aliases have equal source amplitude. The fraction of the fine force in direction $\nu$ at the active line is the average of $4\sin^2(k_\nu/2)/\sum_j4\sin^2(k_j/2)$. Thus direction 1 contributes $(1+2/3+1/5)/4=7/15$ and directions 3 and 4 each contribute $4/15$. A right plaquette doubled accounts for only the first fraction. The two transverse forces invalidate the reflection argument for dropping them. U(1) has the same force split. In 5D and with positive K7 quadratic stiffness the transverse aliases also contribute. The finite-coupling SDP uses the full Ward equation.

## Which part of KL-WALL is bypassed

PROVED. At fixed nonzero angle and fixed $R$, the integrand is one marked path mean in each background orbit. A loop bootstrap may target it directly. KL-WALL in rows 1787 and 1811 concerns an inverse spectral moment that can grow without bound with finitely many moments fixed and slack in the sum rule. The torque at a fixed angle uses a bounded path in the tilted measure and needs no such inverse moment. For the coupling at zero angle one must take $4\mathcal J'_R(0)$, or give a uniform error when replacing that derivative by a finite-angle difference. Differentiating the tilted *measure* produces the mode variance displayed above. A pointwise angular interval of half-width $e$ on the whole integration interval leaves an error up to $8e/|\theta_1|$ in $8f_R(\theta_1)/\theta_1^2$, even before the curvature approximation.

At fixed $R$ the Fourier weight $w(q)>0$ is finite. In the bulk, row 1787 instead asks for $(D(q)-D(0))/(4w(q))$ as $q\to0$. Our triangle measures $D(q)/(4w(q))$ at each of the two pure modes. Control of $D(0)$, of the small-momentum remainder and of the limits is still needed for that identification. A uniform bound on the small-angle, large-period torque could give a different route to the bulk. The same differentiation and limit requirements apply to U(1), 5D and K7. For U(1) the uniform-link shift gives $D(0)=0$ already on the torus (row 1787, check 1811).

PROVED (an angular bound used in the tilted SDP). For every real angle, direct differentiation gives $f_R''(\theta)\le M=s\overline{h^2}$, since a score variance is subtracted and $c\le1$. Diamagnetism gives $f_R\ge0$. The upper quadratic tangent evaluated at $\theta-f'_R(\theta)/M$ yields $|f'_R(\theta)|^2\le2M f_R(\theta)$. Combine this with the finite-angle Haar change above to get $|\mathcal J_R(\theta)|\le M|\theta|\sqrt{a/(s+a)}$, $a=(d-1)\beta$. At $t=\tan(\theta/8)=1/16$ use $\theta<8t$ to write the squared bound as a rational $2\times2$ PSD block. It uses the same dimension and weight caps for U(1), 5D and K7 as the Haar change. This removes spurious order-one torques near zero angle before the numerical test.

ARGUED (tilted SDP replay). At that actual nonzero angle, the length-eight local systems give the following outer intervals for $\mathcal J_R$. Each is symmetric and the table gives its outward-rounded positive end. The targets $4\mathcal J_R/s=\pm1/16$ are feasible at all six settings. Both signs also pass at cutoff twelve for $\beta=2$ and both profiles. For example, at cutoff twelve, $R=2$, the two rational points each meet 1,341 equalities and 31 PSD blocks. These intervals refer to a torque at one angle. They do not by themselves give the zero-angle coupling.

| $\beta$ | $R=1$, torque magnitude bound | $R=2$, torque magnitude bound |
|---:|---:|---:|
| 2 | 0.05413 | 0.10826 |
| 4 | 0.10826 | 0.21651 |
| 8 | 0.21651 | 0.43302 |

PROVED (finite-box error for taking the derivative). Put $M_j=s\overline{|h|^j}$ and $N=N_c$. The fourth derivative of $\log Z$ is the sum of $E H^{(4)}$, $4\operatorname{Cov}(H',H''')$, $3\operatorname{Var}(H'')$, the third joint cumulant $6\kappa(H'',H',H')$, and the fourth cumulant $\kappa_4(H')$. Each $|H^{(j)}|\le NM_j$. For $|X|\le K$, $\operatorname{Var}X\le K^2$ and $|\kappa_4(X)|\le7K^4$. Also $|\kappa(Y,X,X)|\le2\|Y\|_\infty K^2$. Since $f$ is even, Taylor's formula gives

$$
 \left|4\mathcal J_R(\theta)/\theta-b_R\right|\le \tfrac23 B_4\theta^2,\qquad
 B_4=M_4+4NM_1M_3+3NM_2^2+12N^2M_2M_1^2+7N^3M_1^4 .
$$

For any stored trace with absolute value at most one, its mean changes by at most $NM_1|\theta|$. If it is even under $T\mapsto-T$, the bound improves to $(NM_2+2N^2M_1^2)\theta^2/2$ by differentiating its mean twice. These estimates apply on the U(1), 5D and K7 tori with their own $N$. At $s=2$ and $t=2^{-24}$, the two curvature error bounds are below $0.00000113$ for U(1) and K7 ($N=256$), and below $0.0000714$ for 5D ($N=1024$). The constants grow with volume.

ARGUED (torque measured close to zero). I repeated the cutoff-eight angular solve at $t=\tan(\theta/8)=2^{-24}$. The curvature error $\tfrac23 B_4(8t)^2$ is below $0.000286$ in all six 4D Wilson runs. At each $(\beta,R)$, the length-16 flat witnesses at $r=1/1000$ and $r=1/2$ both admit tilted moments with $4\mathcal J_R/s=8tr/w$. Since $t(1-t^2/3)\le\arctan t\le t$, each slope agrees with its flat curvature to within the displayed error. At $R=1$ the check coupled 177 even moments to their flat values and bounded 259 odd means. At $R=2$ the counts are 344 and 400. For a two-mark even moment I averaged the Cartan axis over global colour before matching. The exact replay checked the entire tilted system, every stated continuity bound and the target slope at all six settings. For these feasible-point searches I capped each odd response by $64t$, inside the larger analytic interval. Both endpoints meet this extra restriction. These points have sufficient angular accuracy to tell the two curvatures apart, yet both satisfy the tested equations.

At tilted cutoff twelve, fitting those same two *fixed* flat vectors at $\beta=2$ exceeded the joint continuity bounds for both $R$. This is a failed lift of particular moment vectors. It does not bound the width of a joint SDP in which the flat moments may move.

ARGUED (joint flat and tilted solve). I therefore let the flat moments move. I kept the cutoff-16 flat system, its coarse-site Ward equations, and the cutoff-twelve tilted equations at $t=2^{-24}$. For every tilted word I introduced its exact flat mean and a bounded change. An odd mean vanishes at zero. A mean with two $T$ insertions reduces by the colour identity in the SD equations. I imposed both the flat limits and the finite-angle equations for the same observables. I then attached **both** profiles to the same flat vector. The $R=1$ lists contain 2,908 even and 2,903 odd tilted moments. The $R=2$ lists contain 5,997 even and 4,517 odd moments. At each coupling the joint model has 26,966 coordinates.

Rational points at $r=1/100,2/5,1/2$ each passed 3,673 equalities and all 262 PSD blocks, followed by replay of each original tilted problem. The simultaneous torques still permit width floors $49/396$, $49/198$ and $49/99$, respectively. At these $R=1$ witnesses $r\le1/2$ and $dy'/db_R=1/[4(1-r)^2]$. On the curvature error intervals this factor is below $1.01$. The induced error in $y'$ is below $0.00029$.

PROVED (check on the subtraction itself). Take the allowed identity block $L_c=1$. Its Cartan quadratic form has Fourier Hessian $D(q)=s\beta w(q)/(s+\beta w(q))$ by minimizing a single square. For the pure $R=2$ mode the impedance is $2/s$. For any triangle, $4\overline{|\nabla h|^2}=1$ and $\overline{|\Delta h|^2}=1/R$, since only its two corners have nonzero second difference in one period. Parseval gives $0\le\beta-b_R\le4\beta^2/(sR)$. Thus the bulk $b_R$ tends to $\beta$ before subtraction. Keeping $4/s$ in that limit fails already for the identity block. The proof is unchanged for U(1), in five dimensions at $L_c=1$, and at quadratic order for K7 with $\beta$ replaced by $\beta_F+8\beta_A/3$. For the actual straight dyadic pin at $s=\beta$, row 1754 gives $G(2)=606/833$. At $R=2$ the literal $4/s$ yields $\beta_{\rm eff,tree}'/\beta=-833/454$ in both 4D groups. Its pole can therefore matter even in the reference calculation.

CITED. The outline index (chunk 03 and the common-period obligations) points to the quaternion trace and the site-cut proof at `YM4_sketch_500.tex:2775–2794,2811–2818`. Sussman and Alpoge, with Claude and Codex, give the trace dot product, positive Gram expansion and conditioning on cut links there. I use the cut only for mirrors respected by the pin. The supplied raw-source revision is `31a47c543775`. The raw directory has no Git metadata. The account's averaging map supplies no identification of this particular block. Outline A4 (3898–3906) asks for uniform transfer between averages. QC1–QC3 (7957–7987) average logarithms of transported paths. CA-I 786–801, 828–842 uses odd blocks, a symmetrised mean and an off-chart rule with a straight path on an exceptional set. CA-II 60440–60463 proves RP for the unpinned Wilson measure. Section 6.1 does not provide a tilted dyadic averaged-path loop equation. A raw matrix average of two distinct unit quaternions generally has norm below one, in which case its soft pin has normalizer $z(s|W|)$. The $z(s)$ in row 1834 requires a group-valued prescription or a separate normalization.

## Moment problem and solver

PROVED (necessary constraints). For each oriented fine word $A$ let $x[A]=E\,\mathrm{tr}(A)/2$. Words may carry a fixed matrix $T$. An open path with coarse endpoints is an allowed matrix observable in the pinned law. Put $x[1]=1$ and $|x[A]|\le1$. Use cyclicity, inversion, immediate backtracking and $T^2=-I$. Identify words under lattice symmetries of the *pinned* measure. At zero angle conjugation kills terms odd in $T$. At nonzero angle a shift by $R$ coarse sites in direction 1 requires the colour conjugation $T\mapsto-T$. The scalar and vector Gram entries are

$$
 P(A,B)=\tfrac12(x[AB^{-1}]+x[AB]),\qquad
 V(A,B)=\tfrac12(x[AB^{-1}]-x[AB]).
$$

These are exact at $N=2$. They integrate products of scalar parts and dot products of vector parts, respectively. Impose both Gram matrices and their reflected versions on half-space words. A coarse site plane normal to direction 3 splits the action conditional on its boundary links, including at nonzero angle. Reflections normal to direction 1 at nonzero angle were used only at a symmetry plane of the source. The Fourier reflection blocks below use the flat source.

For the loop equation, let $D_a$ left-rotate *one fine link* by $\exp(t i\sigma_a)$. An inverse letter places a minus insertion after the letter. For every chosen test $c(A)$ use all distinct links in $A$ and impose

$$
 E\sum_{a=1}^3[D_a^2 c(A)+D_a c(A)D_a H]=0 .
$$

$H$ is the **full** log weight. At a moving link its Wilson terms are the six incident oriented plaquettes ($2(d-1)$ in dimension $d$). Add each traversing pin as $s\cos(h_z\theta)c(W_z)-s\sin(h_z\theta)c(TW_z)$, with $h=0$ outside direction 2. The derivative of a scalar trace places a generator at each occurrence with its orientation sign. For two distinct insertions separated by subwords $A,B$ use $\sum_a c(T_a A T_a B)=-c(AB)-2c(AB^{-1})$, and for one twice-differentiated letter use $-3c(A)$. For two first derivatives use $V(A,B)$. These identities follow from $\sum_a T_a A T_a=A-4c(A)I$. At finite angle also impose $E[D_3 c(A)+c(A)D_3H]=0$, including the constant test. In K7 add $(2\beta_A/3)c(P^2)$ to $H$ for each plaquette (additive constant omitted). In U(1) an edge with signed multiplicity $n$ contributes $-n^2 c(A)$ to the Laplacian and has one sine insertion. The 5D construction uses eight incident plaquettes.

The local path lists start with a straight pin $W$, all six plaquettes $P_j=(2,j,-2,-j)$ on its first link ($j=\pm1,\pm3,\pm4$), and the identity. The additional Gram lists use powers of $W$, the displaced paths $(j,2,2,-j)$, $1\times2$ and $2\times2$ rectangles, and the words $WP_j^{\pm1},P_j^2,W^2P_j$. Indices in parentheses are signed directions. Use only rows of length at most half the cutoff. The SD test list includes the above shapes, powers and their short products, including pairs of plaquettes, whenever deformation fits the cutoff. A mark $T$ costs zero fine edges. At zero angle include both traces in $V(W_0,W_z)$ and their SD equations for **every** coarse displacement. The two paths cost four fine edges in total and can be far apart. There is no discarded tail in the variance.

For SU(2) at zero angle $C(z)=V(W_0,W_z)/3$ by global colour symmetry. For U(1) remove the divisor three. Impose positivity of the full discrete Fourier transform. In a direction transverse to $W$, first Fourier transform the other coordinates. For each resulting slice sequence $C_j$ impose $(C_{a+b})_{0\le a,b\le2}\succeq0$ and $(C_{a+b+1})_{0\le a,b\le1}\succeq0$, with indices modulo four. The first is a coarse site mirror. The second cuts halfway across a straight coarse bond, where the positive-character pin splits into reflected halves as in row 1787, lines 96–99. Include the score block above and $D\ge0$ at $q=0,\pi/2,\pi$. This defines a finite relaxation in each of the three models and in K7. Increasing length in the selected lists need not exhaust the lattice hierarchy.

I strengthened each 4D Wilson problem in the main table with every ordinary fine path of length at most four, grouped by common endpoints. The matrices have entries $x[AB^{-1}]$. A closed Wilson loop of perimeter at most eight splits into two such paths. Taking one start per parity orbit of the coarse grid and one end per signed-permutation orbit gives 1,197 path rows before removal of repeated blocks. For endpoints in the same transverse coarse site plane, I also used paths in its positive half and their reflected matrix. I included the SD rows at every edge of every ordinary closed test of perimeter at most $\min(8,L-4)$, in every fine parity class. At $L=16,\beta=2$ this enlarged problem has 8,456 coordinates, 1,293 SD equalities and 200 PSD blocks. The two-mode vectors at $r=1/100$ and $r=1/2$ both passed all 1,295 equations and all 2,186 exact pivot tests. This supplies a width obstruction after the full perimeter-eight Gram test and all perimeter-eight ordinary test equations. The table uses the selected larger path families at perimeters twelve and sixteen. A separate nonbacktracking path count gives 12,179,494 upper-triangle entries for the ordinary full perimeter-twelve bank and 14,102,698,420 at perimeter sixteen before removal of repeated matrices. This count excludes RP and SD.

I also built all ordinary paths through five fine edges, grouped by common endpoint, and the corresponding coarse-site reflection matrices. Together with the shorter bank these matrices cover every ordinary Wilson loop through perimeter ten. The five start parity classes give 6,353 path rows. After symmetry reduction the new bank has 132 blocks, 479,252 lower-triangle entries and largest dimension 199. It adds 589 moments to the 9,942-coordinate flat coarse-site system.

At each coupling the low point $r=1/100$ passes 1,475 exact equations, the 206 base blocks and all 132 new blocks. The first 400-step trials at $r=1/2$ failed at least one PSD test at each coupling. Interpolation on the affine SD space gave $r=99/200$ at all three couplings. Both endpoints passed every original constraint. The respective width floors are $2425/19998$, $2425/9999$ and $4850/9999$. For each new matrix $A$ the replay used an integer triangular $K$ and proved diagonal dominance with a nonnegative diagonal for $2^{88}A-KK^T$ using rational outward bounds. All 132 new matrices passed this test at every endpoint. The construction also defines ordinary and reflected matrices in U(1), 5D and K7. The separate control solves below use their shorter banks.

ARGUED (both angles and all perimeter-ten path matrices). I attached the 132 flat path matrices to the common $R=1,2$ tilted system. At each coupling, $r=1/100$ and $23/50$ each pass 3,673 equalities and 394 PSD blocks in 27,555 coordinates. The respective width floors are $125/1188$, $125/594$ and $125/297$. The checker also reconstructs each tilted vector and the whole perimeter-ten vector from this one solution.

A separate check differentiated rational unit-quaternion products directly at three selected fine links. It generated the action by listing each torus plaquette once, applied the product rule twice and included the K7 derivative and a nonzero rational Cartan rotation. The output was `direct quaternion product jets and independently enumerated plaquettes: 36 exact equalities`. This checks the SD implementation on those inputs. It does not replace the Haar derivation or formalize a certificate.

PROVED (unsummed loop equation). I also marked each cyclic position of each chosen flat fine-link test independently of the varied edge $e$. Use the three tests $c(T_a A)$ in the three single-generator Ward equations and sum over $a$. If the insertion at occurrence $i$ splits $A=A_i B_i$, its derivative contributes $-\epsilon_i[x[A]+2x[A_i B_i^{-1}]]$. Each action word $P$ with coefficient $h_P$ contributes $h_P\sum_{j\in P\cap e}\epsilon_j V(A,P_j)$, where $P_j$ starts at the generator insertion. The sum of all these terms is zero. The signed sum over the marked occurrences recovers the Casimir equation. This uses matrix order in SU(2). U(1) has one generator and cyclic reordering changes no abelian product. Five dimensions changes the incident plaquettes. K7 adds the two traversals in $P^2$.

ARGUED (unsummed SD replay). At cutoff twelve and $\beta=2$, the full perimeter-eight bank with the coarse-site conditions and these additional marked equations has 104,155 coordinates. Both $r=1/100$ and $r=1/2$ passed 11,348 original and target equalities and all 206 PSD blocks. A separate calculation formed the three quaternion product derivatives explicitly for each mark. It agreed with the trace generator in 102 exact cases, including a repeated plaquette, a reversed word and the K7 action. At cutoff sixteen the marked system has 108,788 coordinates and 12,011 equations including the two targets. Both witnesses passed every equation and all 206 PSD blocks at each of the three couplings. The resulting width floors are $49/396$, $49/198$ and $49/99$.

ARGUED (finite-$N$ trace identities). I also used $Z+Z^{-1}=2c(Z)I$ before taking the trace. For any three path words this gives

$$
 x[AZB]+x[AZ^{-1}B]=x[ABZ]+x[ABZ^{-1}].
$$

I generated it on 4,959 triples containing local staples, repeated pins, coarse stars or pairs of parallel pins at every coarse displacement, with both orientations. It adds 8,490 distinct equalities to the marked cutoff-16 system. At $\beta=2,4$ the endpoints $r=1/100,1/2$ pass 20,501 equations and 206 PSD blocks in 118,460 coordinates. At $\beta=8$ the first $r=1/100$ trial has a negative pivot in one $3\times3$ block. Exact interpolation on the SD affine space gave checked endpoints $r=2/5$ and $r=1/2$, with width at least $1/6$. In U(1) commutation gives these identities directly. The same SU(2) matrix identity holds in 5D and in K7. The coefficients of their Ward equations continue to read dimension and weight.

I also assembled one system with the marked equations, the trace identities, both tilted profiles, all perimeter-ten path matrices and the ordinary SD equations at every edge of every perimeter-ten Wilson loop. The full ordinary path bank contains 3,026 canonical traces of length ten. Their single-link variations add 28,114 scalar SD rows to the flat and tilted system before the marked equations are merged. At each coupling the merged system has 328,493 coordinates and 394 PSD blocks. Its 50,736 equalities are supplemented by two curvature rows and two torque rows.

The 1,750 MiB watchdog stopped the first direct factorization at $\beta=2$. At $\beta=4$ I first eliminated 300,938 hidden coordinates. The remaining $78,296\times78,296$ system had 589,396 stored entries before factorization. The direct factorization also reached the watchdog there. Neither run supplied an endpoint. I switched to sparse linear programs. I used negative eigenvectors to add rank-one inequalities. I projected the resulting vectors onto all original rational SD and target equations and replayed all blocks. At $\beta=8$, $r=1/100$ and $9/20$ both passed all 50,740 equalities and 394 PSD blocks. This gives a width floor of $40/99$. The $23/50$ trial missed a PSD block. The convex combination at $9/20$ passed.

At each of the three couplings I also eliminated, in exact rational arithmetic, 300,938 additional moment coordinates that occur only in affine equations and box bounds. This selected 42,610 hidden pivots. After duplicate removal, 3,881 affine equations with 44,598 nonzero coefficients remained on the 27,555 retained coordinates. The count can include linearly dependent rows. The hidden box bounds $|x_j|\le1$ still apply when lifting a reduced solution.

At $\beta=2$ a linear program found the hidden free coordinates at $r=1/100$ and $23/50$. Exact back-substitution restored the 42,610 pivots while keeping the PSD coordinates fixed. The largest absolute moments outside the constant were below $0.999901$ and $0.999973$, respectively. Both reconstructed vectors passed the full 50,740 equalities and 394 PSD blocks. Their width floor is $125/1188$. These counts use the pure 4D SU(2) Wilson weight. In U(1) more words coincide by commutation. In 5D the ordinary bank has the fifth direction. K7 uses the adjoint deformation of length eight. Their measured width tests are in the control tables.

At $\beta=4$ the first two reduced vectors met the affine and PSD constraints but could not meet the hidden moment bounds. The same elimination left 3,881 equations. For an exact linear combination of the full equations, write $a_c\cdot x_c+a_h\cdot x_h=0$. The boxes imply $\lVert a_h\rVert_1\pm a_c\cdot x_c\ge0$. The LP found two such cuts. Its multipliers had support on three equations in the first search and two in the second. The checker formed each cut with rational coefficients. Adding them gave full rational lifts at $r=1/10$ and $2/5$. Those two vectors alone give width $5/36$.

To tighten the inner widths I searched at $r=0.59,0.65,0.67$ for $\beta=2,4,8$, respectively. These three trials missed a PSD or hidden-box condition. I interpolated toward an accepted vector on the exact affine space, restored the hidden coordinates, and replayed the original matrices. The next table gives the largest separation I verified at each coupling.

ARGUED (combined width after all ten-edge equations). Each pair below passed all 50,740 equalities and 394 PSD blocks. The exact separation in the fourth column applies to this strongest finite 4D system. The last column inherits the verified dual of the cutoff-sixteen system in the first table.

| $\beta$ | Smallest checked $r$ | Largest checked $r$ | Exact lower width | Outer width at most |
|---:|---:|---:|---:|---:|
| 2 | 1/100 | 21/40 | 515/3762 | 0.2333 |
| 4 | 1/10 | 111/200 | 455/1602 | 0.5837 |
| 8 | 1/100 | 107/200 | 1750/3069 | 1.3163 |

### Bounds and replay

ARGUED (research computation). I used SciPy 1.17.1 with NumPy 2.4.4 and sparse HiGHS linear programs to search for upper bounds on $D$. Each cut is $v^T Bv\ge0$ for a PSD block $B$ and an integer vector $v$. Negative eigenvectors of the current trial matrices choose the next directions. The dual replay rounds the nonnegative cut weights and signed SD multipliers to a common denominator of $10^{10}$. After subtraction, a residual $a_0+\sum_i a_i x_i$ is bounded below by $a_0-\sum_i|a_i|$. This pays for the entire residual, including roundoff. The checker regenerates the equations, blocks and objective with rational coefficients. For example, the local cutoff-twelve certificate at $\beta=2$ has 62 active rank-one cuts and yields

$$
 D(\pi)\le {44201046310268349\over33554432000000000}.
$$

At cutoff sixteen, the 292-cut dual for the enlarged $\beta=2$ system improves this to $D(\pi)\le218459303238128677/167772160000000000$. The native cutoff-sixteen duals at $\beta=4,8$ use 347 and 314 rank-one cuts. They give $D(\pi)\le29365422875803127/10485760000000000$ and $D(\pi)\le486341273248410043/83886080000000000$, respectively. The larger systems also inherit valid bounds on their principal submatrices and shorter SD rows. The table uses the best available inherited or native upper certificate. For every listed high and low point I also projected its canonical coordinates to each shorter level and replayed every equality and PSD block there. I searched separately for feasible primal points by alternating an affine solve, PSD projection and a box projection. The replay rounds free coordinates to denominator $10^{11}$, back-substitutes the exact equalities and checks every original block. Exact symmetric elimination accepts a zero pivot only if the remaining pivot column is zero. It rejects a negative pivot. The first direct $r=0.62$ attempt at cutoff 16, $\beta=2$, failed in two blocks. Rejected trial vectors supply no endpoints.

For a witness at $r$ the subtracted coupling is $y'(r)=s r/[16(1-r)]$. Two witnesses give width at least $y'(r_{\rm high})-y'(r_{\rm low})$. An upper certificate $D\le sU$ with $U<1$, together with $D\ge0$, gives $\beta/4-y'(U)\le\Delta y\le\beta/4$. On the literal $R=2$ convention, $y'=s r/[8(1-2r)]$. With $s=\beta$ the flat $r=1/2$ and lower witnesses give feasible $r\uparrow1/2$ by convexity. Hence that positive-branch SDP range is unbounded at all three cutoffs and couplings in the main table. The pole belongs to the proposed subtraction. The $s=1$ cutoff-twelve points also straddle $r=1/2$ at the second mode, with $r=1/1000$ and $13/25$. Convexity gives the same unbounded interval on the positive branch there. Its occurrence in the exact Wilson law is undecided.

### Three controls

CITED for the choice of controls, `library/ladders/README.md`. ARGUED for the numerical intervals below. In U(1) I commuted the link factors, used its single generator in the loop equations, and used $C=V$. In 5D I included the fifth direction both in the action and in the discrete Fourier transform. K7 uses the actual mixed plaquette weight with $(\beta_F,\beta_A)=(3/2,9/10)$ and pin strengths $s=2,4,8$. The two Wilson controls use $\beta=s$. The K7 input curvature gives $y=(\beta_F+8\beta_A/3)/4=39/40$. I used cutoff twelve for K7 so a four-edge test and the eight-edge adjoint deformation both fit. These control solves use the selected local Gram and RP lists, the full set of two-path displacements, and the score block. The $R=1$ results use outward rounding.

| Control | Pin $s$ | Cutoff | Enclosure of $\Delta y$ | Width of SDP range |
|---|---:|---:|---:|---:|
| 4D U(1) | 2 | 8 | [0.1737, 1/2] | [0.1237, 0.3263] |
| 4D U(1) | 4 | 8 | [0.3010, 1] | [0.2474, 0.6990] |
| 4D U(1) | 8 | 8 | [0.5522, 2] | [0.4949, 1.4478] |
| 5D SU(2) | 2 | 8 | [0.1535, 1/2] | [0.1237, 0.3465] |
| 5D SU(2) | 4 | 8 | [0.1769, 1] | [0.2474, 0.8231] |
| 5D SU(2) | 8 | 8 | [0.1913, 2] | [0.4949, 1.8087] |
| 4D K7 | 2 | 12 | [0.4811, 39/40] | [0.1237, 0.4939] |
| 4D K7 | 4 | 12 | [0.4081, 39/40] | [0.2474, 0.5669] |
| 4D K7 | 8 | 12 | [0.3407, 39/40] | [0.4949, 0.6343] |

Each control admits $r=1/100$ and $r=1/2$ at both transverse modes. The witness width is $s(1-1/99)/16$. It exceeds $0.064$ at each pin strength in every control. All three permit the same $R=2$ approach to the pole. The spectra, force scores and dual upper bounds depend on the group, dimension and weight. Row 1834, line 328, asks whether the three control SDPs refrain from certifying a decrement. Each control interval has a strictly positive lower endpoint when input and output both use the background curvature.

If K7 is compared to its fundamental coefficient alone, $y_F=3/8$, subtract $3/5$ from the K7 endpoints. At $s=2$ the resulting enclosure $[-0.1189,3/8]$ leaves that sign undecided. This straight-pin sign cannot identify the 4D Wilson flow or establish K7 purity.

At $s=2$ I also fixed every connected fine-bond moment at the higher control witness and solved again at $r=1/100$. U(1) kept 214 coordinates fixed, 5D kept 51, and K7 kept 123. Those counts include the constant. All three lower witnesses passed their original equations and PSD blocks. The residual freedom in disconnected moments therefore has a counterpart in each control.

### Replay and trusted base

The scripts, rational vectors, dual multipliers and full logs are in `/tmp/bgsd-1835.EpDolIG3`. The main endpoints are in `nested2.log`, `nested4.log` and `nested8.log`. Native dual logs start with `fullupper`. The frozen-coordinate runs are in `slice16b*.log` and the joint angular runs in `joint12b*r*.log`. The cyclic vector and SU(2) trace identity runs are in `traces16b*.log` and `trace_repair.log`. The full perimeter-ten runs are in `tenmixedcheck*.log` and their common tilted replays in `combinedcheck*.log`. The largest system uses `cutcheck8.log`, `replayall2.log` and `replayall4.log`. Files `eliminate*.log` and `liftcore*.log` record the elimination and lifting tests. The tightened witnesses are in `sharpcheck*.log` and `mixfinal*.log`. I regenerated the full $\beta=2$ coefficient system from its source words. The witnesses at $r=1/100$ and $21/40$ again passed all 50,740 equations and 394 PSD blocks. Both file digests matched. The record is `source_rebuild2.log`. The passing first-mode soft-pin duals are in `sensitivity-soft/width8b*.log`. The second-mode soft duals are in `half-*/half.log` and their control witnesses in `soft_control_check.log`. The larger pin strengths in the controls are in `twin-*/comparison.log`. The final isolated replay of all three passing first-mode duals and the three named certificates is in `passing_soft_replay.log`.

The following commands replay certificates from that directory.

```sh
python3 -I -B exact.py 16 2 --full8 --all-sd --r 0 0.617 --check
python3 -I -B dual_check.py sensitivity-soft/dual8_2_4_0_0_1_0_Dpi_-1g.json
python3 -I -B tiny_check.py tiny8_2_1_0.5_24_match.json
python3 -I -B short_certificate.py
python3 -I -B ten_check.py ten2_0.01.json.gz ten2_0.495.json.gz
python3 -I -B superten_check.py superten8_0.01.json.gz superten8_0.535.json.gz
BG1835_REBUILD=1 python3 -I -B superten_check.py superten2_0.01.json.gz superten2_0.525.json.gz
```

The logs contain these lines for a soft-pin dual, a nesting check and the full ten-edge system.

```text
RATIONAL dual8_8_4_0_0_1_0_Dpi_-1g.json bound 14165416128888981/167772160000000000 decimal 0.08443245964580166 rank_one 19 sha 146cec771450fe439bfd7e3bf58a06ad4d3ef9de42de4fa985133c5799a79cfa
NESTED 16 to 8 r 0 source b55c71b81e4de5a61d5ac5519f54fdbd1ca6dc44dc01130c35d399beb1d1a3b2
ALL RATIONAL 8 107/200 vars 328493 equations 50740 psd 394 sha 31b39d9c65fdaf8c45f1726614cef082e33ba130fd381f4080d77c3319e1c921
```

ARGUED. The arithmetic replay trusts CPython 3.13.5 integers, `fractions.Fraction`, the word and constraint generators, and the checkers. The large checker verifies the SHA-256 of its locally generated coefficient matrix. It tests the reconstructed tilted vectors and the complete ordinary path bank as well as all original equations and box bounds. Float eigenvalues, optimization codes and stopping tolerances only found candidates. The numerical workers ran one at a time with one BLAS and HiGHS thread. A native watchdog checked RSS every 50 ms and enforced a 1,750 MiB limit. The largest RSS printed in a completed search was 1,156.6 MiB. The watchdog stopped the two direct factorizations described above. The sandbox declined the request to lower process priority. I did not run a Lean kernel check on these new certificates. PROVED marks a deduction in the text. ARGUED marks these new computational results under the owner’s kernel rule.

## Ladder update

ARGUED. Link 3 (BG-SD-FLOW) has a finite-volume torque, rational bounds for two profiles, and a quantitative failure of the order-one straight-pin width test at the three Wilson couplings. At $R=1$ the soft-pin width pass survives all three controls. With the literal $R=2$ subtraction, U(1) misses the width at $\beta=4,8$, 5D SU(2) misses at $\beta=8$ and K7 passes at all three pin strengths. The next missing inputs for the proposed physical step are a specified, calibrated averaged block and constraints that fix the separated-path response on it. The direct first moment removes the specific KL inverse-moment problem for a fixed angle and fixed period. The bulk S2k identification still requires small momentum and control of the zero mode. U(1) shares the straight-pin loss, 5D also loses coupling on this finite box at all three tested couplings, and K7 admits the same wide response. This entry gives no change to audit status, no bulk step, and no conclusion about purity.

RESULT: At $s=\beta$ the strongest tested straight-pin system has width at least 0.1368, 0.2840 and 0.5702 at $\beta=2,4,8$. At $s=\beta/32$ both finite profiles pass 0.064, as do all three $R=1$ controls. BG-FM-ID bypasses KL-WALL for fixed-angle torque. The calibrated bulk step remains open.
