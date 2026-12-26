# Repo search

Row 1855. Research text at `825a8a5ab`. The target-specific prior note is absent. Carbon's completed Step 7 is absent at the pin. I read `library/gap-crux-carbon2.md` 413–449 and its companion `carbon2/verify_part6_zero_mom_stiffness.py` from local commit `ce833cabd3d24925eee37705feffff895b6cf73a`. The row 1855 brief there has no separate “Repo prior work” entry.

**CITED.** I searched Markdown and TeX on `origin/main` (`8b11ae2bb95e`), `pr/10114` (`f76f6c649cff`), `pr/10133` (`89faef229ff6`), `pr/10134` (`1e70c7211a2c`), and `pr/10141` (`c73ad7b177d9`). The first bounded search used `THIN-VS-SMEARED`, `smeared stiffness`, both row names and `15/44`. The fraction matched unrelated counting and Kubo examples. I also searched the lane registry, open-core list, FINISH rows and FLOOR notes. R12 is the downstream carry, with no owner. Rows 1793, 1796 and 1799 own the earlier local readouts. The row 1855 target is the extension of Carbon's seam measurement. [Registry](open-registry.md) · [FLOOR](ladders/FLOOR.md)

- The November 8 inventory, §§2 and 12, points to `research/ym4d/library/fp1.md`, Lemma 4, on PR 10141. Equation (8) equates two flat fibre minima and bounds them between one and 256 times the coarse curvature energy. Its straight **average** sums over starting sites. This gives a flat comparison for exact curvatures. [Prior inventory](prior/repo-search-2026-11-08.md)
- FL3, “Dimension and scope”, already obtains tree slopes 1 in four dimensions and $L$ in five for a thin straight path at small nonzero momentum. Its finite-coupling contradiction concerns the subtracted Hessian of a reached action. FL3c tests two plaquette fits of QC3. Row 1850 controls cuts on fine and averaged stars at two or more lengths and leaves the sign of the retained purity change open. [FL3](gap-floor-fl3-astra62.md) · [FL3c check](gap-floor-fl3c-astra62-check-opus.md) · [Row 1850](gap-weak-new-astra62.md)
- A second five-ref search used `SP-div`, `BFT-4` with `open|remainder`, `flat-fibre equality`, `step scaling` with `coupling`, and seam/stiffness terms. On PRs 10114 and 10133, `ym4d-proof/FLOW.md` 4146–4156 gives growth for thin lines at fixed nonzero momentum and distinguishes the transverse average. `BFT34_55.md` 378–396 makes the soft-route polymer bound conditional and leaves the gauge-invariant, curvature-small class open. On main, `research/mass-gap/library/prior/gap-seed-lit.md` §S4 describes a perturbative Dirichlet step-scaling calculation. Its periodic-volume consumer is a different estimate. The companion `gap-skeleton-final.md` 549–557 records the limitations of step-scaling couplings as purity witnesses. These sources supply no uniform finite-coupling bound for Carbon's readout.
- FL3c already gives a Haar-Jacobian decrement $(\dim G+2)/(2q)$ at a marked star. Section 5 below tests the curvature Hessian of the full action at all momenta. The flux digest distinguishes the discrete SU(2) centre sectors from an external continuous U(1) flux. [FL3c, (8)–(11)](gap-floor-fl3c-astra62.md) · [Flux prior](prior/gap-band-cut-lit-luna.md)
- A further five-ref search for the row and theorem names, “zero-momentum transverse stiffness”, seam jump with Bianchi, face means with pure gauge, a flux-stiffness Jacobian, and a quartic plaquette flow returned no lines. I found no competing owner for this measurement at the pin.

**Finding.** Carbon's two cell values are correct for the printed constraints. The thin value $15y/44$ requires a seam with a magnetic source. Closing the flux gives $y$ for **both** blocks in 4D. Step 7 specifies a quadratic minimum. A Wilson step also needs the constrained integration measure and its response to the background.

## Plan

1. Read the goal, finish rules, registry, and repo search notes. Check the five specified refs for prior results on the smeared block, its coupling readout, and repeated weak steps.
2. Use the outline index to locate the definitions and theorem scope. Check Carbon Theorem 7.1 from the definitions, including its normalization and the order of limits.
3. Apply the same readout to a second step. Look for a uniform two-sided estimate on the calibrated trajectory, or identify and demonstrate the first failed implication.
4. Enter the resulting floor in this note against the band ledger. Give the U(1), five-dimensional SU(2), and K7 readings with each result. End with the ladder update and the threshold or failure.

## 1. Check of Carbon's cell minimum

**PROVED by hand.** Write $L=L_c$, $t=x_0$, $z=(x_2,\ldots,x_{d-1})$, and $s_t=1_{t=L-1}$. The cell has period $L$ on each axis. Carbon's field is $f=d\theta+s_t\psi(x_1,z)e_{01}$. The energy is $y\|f\|^2/2$, with $y>0$. For the Wilson class angle along $T^2=-I$, this $y$ is the ledger's $\beta$. Each specified sum of $\theta_\mu$ can be set to zero by adding a constant to that component. This leaves every curvature fixed.

For the cell average, $\sum_x f_{01}(x)=L^{d-2}\Phi$ by telescoping. Cauchy–Schwarz gives $\|f\|^2\ge L^{d-4}\Phi^2$. The first error is at Carbon line 438. Its equality field $\theta=0$, $\psi=\Phi/L$ puts the entire curvature on the seam. Its energy exceeds the minimum by a factor $L$ for $\Phi\ne0$. A minimizing field is

$$
 \theta_1(t,x_1,z)=\frac{\Phi}{L^2}\left(t-\frac{L-1}{2}\right),
 \qquad \theta_{\mu\ne1}=0,\qquad \psi=\Phi/L .
 \tag{1}
$$

Use $0\le t<L$ as periodic representatives. The wrap difference in $\theta_1$ is $-(L-1)\Phi/L^2$. Adding the seam gives $f_{01}=\Phi/L^2$ everywhere. The link means vanish. This proves (7.1) for every stated $d,L$.

**PROVED by hand.** For the thin rule $\sum_{x_1}\psi(x_1,0)=\Phi$. Average any competitor over translations in $x_1$. Convexity decreases the energy and the flux constraint is preserved. Restore the harmless link constants afterwards. At the minimum we can thus use $\psi(z)$ and $A(t,z)=\theta_1$. All other link components can be set to zero. Their curvature terms are separate squares once the fields are independent of $x_1$. The remaining cost, divided by $y/2$, is

$$
 L\sum_{t,z}\left[(\Delta_0 A+s_t\psi)^2+
                       \sum_{j=2}^{d-1}(\Delta_j A)^2\right],
 \qquad \psi(0)=\Phi/L .
$$

Use the unitary discrete Fourier transform on the $N=L^{d-2}$ transverse sites. Put $\lambda(q)=4\sum_j\sin^2(q_j/2)$ and $w(p)=4\sin^2(p/2)$ for $p=2\pi k/L$. For a transverse mode of eigenvalue $\lambda>0$, minimizing in each time Fourier coefficient of $A$ gives the weight

$$
 h(\lambda)=\frac1L\sum_p\frac{\lambda}{w(p)+\lambda},
 \qquad h(0)=1/L.
$$

Indeed the seam delta has squared Fourier amplitude $1/L$. Completing the square leaves the indicated fraction. At $\lambda=0$ just the constant time mode survives. The cost is $L\sum_q h(\lambda(q))|\widehat\psi(q)|^2$. Apply weighted Cauchy–Schwarz to $N^{-1/2}\sum_q\widehat\psi(q)=\Phi/L$. Equality uses $\widehat\psi(q)$ proportional to $1/h(\lambda(q))$, real and even. Hence

$$
 \frac{y'_{\rm thin}}y=\frac{N}{L\sum_q h(\lambda(q))^{-1}}.
 \tag{2}
$$

The zero mode contributes $L$ to the denominator sum. Each other mode adds a positive number. This proves strict loss for **all** $d\ge3$ and $L\ge2$ in Carbon's minimization. It fills the general case beyond the four KKT values.

For $L=2$ a mode with $r$ transverse entries equal to $\pi$ has $h^{-1}=2(r+1)/(2r+1)$, with multiplicity $\binom{d-2}{r}$. For $d=3,4,5$ the respective sums are $10/3,88/15,376/35$. Equation (2) gives $3/10,15/44,35/94$. For $d=3,L=3$ the eigenvalues are $0,3,3$ and the inverse weights are $3,3/2,3/2$. This gives $1/6$. These are hand evaluations of (2).

**Twin readings for (1)–(2).** The flat Wilson Hessian is the same scalar curl in every Lie algebra colour. Four-dimensional U(1) has one copy. In five-dimensional SU(2), (1) gives $Ly$ and (2) gives $35y/94$ at $L=2$. For K7 write $x=\tfrac12\operatorname{tr}U_p=\cos\theta$. The negative log weight, shifted to vanish at $x=1$, is $\beta_F(1-x)+(4\beta_A/3)(1-x^2)$. Its quadratic coefficient in the class angle is $Y=\beta_F+8\beta_A/3$. Replace $y$ by $Y$ in the scalar formulas when $Y>0$. At $(3/2,9/10)$ this gives $39/10$. These statements concern the tangent at the identity.

### Finite-momentum checks in the same theorem

**PROVED by hand.** Carbon also quotes a localized link energy and an edge-of-zone shear. Here the fine torus has side four and the coarse torus side two. In a coarse Fourier mode $K\in\{0,\pi\}^d$, the fine modes are $p=K/2+\pi n$, $n\in\{0,1\}^d$. Write $g_\mu=e^{iK_\mu}-1$. Adding a fine gradient changes a straight coarse link by a coarse gradient. All coarse gradients lift, by prescribing the fine scalar at coarse sites. Thus one may minimize first with fine energy $\sum_{p,\mu}\hat p^2|a_\mu(p)|^2$, then minimize over the coarse gradient, where $\hat p^2=\sum_j4\sin^2(p_j/2)$. Indeed the fine curl energy equals this diagonal energy minimized along each fine gradient. This also proves the reverse inequality by lifting the coarse gradient. At $K=0$ constant links realize every coarse constant at zero cost.

For $K\ne0$, a straight coarse link sums two fine links. In unitary Fourier coordinates its coefficients are $2^{-d/2}(1+e^{ip_\mu})$. Weighted Cauchy–Schwarz on the aliases gives diagonal costs $|b_\mu|^2/D_\mu$ before the coarse-gradient minimum. Let $r$ count the entries $K_j=\pi$ and $m=d-r$. Write $a$ for an active direction ($K_\mu=\pi$) and $i$ for an inactive one. Counting the inactive aliases with $p_j=\pi$ gives

$$
 D_a=2^{1-m}\sum_{s=0}^m\binom ms(2r+4s)^{-1},\qquad
 D_i=2^{2-m}\sum_{s=0}^{m-1}\binom{m-1}s(2r+4s)^{-1}.
$$

Omit $D_i$ if $m=0$. A coarse gradient is a multiple of $g$. Its entries on the active axes are all $-2$. Removing the mean on those axes gives a unit link diagonal $H_a=(1-1/r)/D_a$ or $H_i=1/D_i$. For $d=4$ the four rows are

| $r$ | $H_a$ | $H_i$ |
|---|---:|---:|
| 1 | 0 | $15/7$ |
| 2 | $12/7$ | $8/3$ |
| 3 | $5/2$ | 3 |
| 4 | 3 | — |

The shear in the statement has $r=1$ and inactive polarization. Dividing its $15/7$ by the coarse Wilson symbol 4 gives $15/28$. A single link has weight $1/16$ in each Fourier mode. The active and inactive multiplicities are $\binom3{r-1}$ and $\binom3r$. The sum of the diagonals is $45/7+36/7+8+15/2+3+3=463/14$. Its energy is $463y/448$, against the coarse Wilson value $3y$. This proves the local ratio $463/1344$. U(1) has the same single-colour energies. In 5D SU(2) the formulas use $m=5-r$. For this shear $D_i=(1/2+3/6+3/10+1/14)/4=12/35$, giving $H_i=35/12$. K7 uses $y=Y$ in the same 4D table. These are finite-momentum measurements.

## 2. Which flux can be carried to another cell?

**PROVED.** For a periodic closed two-form, the sum of $f_{01}$ over a full $01$-plane is independent of $z$. Sum $(df)_{01j}=0$ over $t,x_1$. The two tangential differences telescope and the remaining difference is that of the plane sums. For Carbon's field, $(df)_{01j}=s_t\Delta_j\psi$, $j\ge2$, in the forward-curl convention. Thus a transverse jump in $\psi$ introduces a magnetic source on the seam. On the closed subspace both rules give the same minimum $L^{d-4}y\Phi^2/2$. All planes have flux $\Phi$, so the previous Cauchy–Schwarz bound applies. For the thin rule use (1) without the centering constant to meet its link sums. The strict inequality in (2) forces every thin minimizer at $\Phi\ne0$ to violate closure when $d\ge3$.

Consequently the factor $15/44$ belongs to a relaxation in which the fine curvature can have a source. The difference $29y/44$ does not measure a transfer into Wilson multiloop terms. In the **untwisted periodic** Wilson tangent, every plaquette field is $da$. Its flux on each full coordinate plane is exactly zero, including on a one-site coarse torus. A nonzero uniform flux needs external background data or boundary data. An ordinary limit through nonzero transverse momenta uses a different observable, as in FL3. The same exactness holds in U(1), for each tangent colour in 5D SU(2), and at the flat K7 field. A closed external flux has weights $y,Ly,Y$ in their respective tree tests. [FL3 small-momentum calculation](gap-floor-fl3-astra62.md)

**PROVED.** Extending the displayed cell sum to each block as a raw link average also fails a gauge test. Write $x=LX+r$, $0\le r_j<L$, and $R_\mu a(X)=L^{1-d}\sum_r a_\mu(LX+r)$. For a fine pure gauge $a=df$, define $m_\mu(X)$ as the mean of $f$ on the face $r_\mu=0$. Direct summation gives $R_\mu df(X)=m_\mu(X+e_\mu)-m_\mu(X)$. These need not be differences of one coarse scalar. To see this, set $f=L^{d-1}h(X)$ at $r_1=0$, $r_j=1$ for every $j\ne1$, and zero elsewhere. Then $m_1=h$, while all other face means vanish. The coarse $01$ curvature is $\Delta_0\Delta_1 h$. Take $h$ supported on one coarse site on a torus with both periods at least three. This gives nonzero coarse curvature at exactly zero fine action. One can also use $h(X)=\cos(qX_0+qX_1)$ at arbitrarily small allowed $q\ne0$. Scaling the fine gauge amplitude puts the test in any identity chart.

This obstruction holds on the periodic member of the calibrated family at every coupling. It holds to first order in a common Cartan direction for both SU(2) dimensions and K7, and in the U(1) tangent. It pertains to the literal blockwise row. Sussman and Alpoge already repair gauge covariance in QC3 with endpoint transports and length-$L$ paths. QC15 contains a common site correction. On $df$ the path average alone is the difference of two **block** means of $f$, so its coarse curl vanishes. Comparing the actual nonlinear blocks requires their responses away from the identity. [Outline index, QC3 and QC15](sa-index/chunk-07.md)

## 3. A finite-coupling test on the calibrated Wilson law

**PROVED.** Keep a physical periodic rectangle fixed while blocking. Let $V$ count its sites, $A=n_0n_1$ its $01$-plane area in lattice units, and $\Phi$ a fixed external total flux. If $Z_j(\Phi)$ is the full mass after $j$ exact normalized blocks of the sourced measure, use the stiffness

$$
 Y_j^{\rm mass}=\frac{A_j^2}{V_j}
 \left.\frac{d^2}{d\Phi^2}[-\log Z_j(\Phi)]\right|_{\Phi=0}.
 \tag{3}
$$

The prefactor makes a uniform quadratic energy $yV_j(\Phi/A_j)^2/2$ read as $y$. Assume the indicated derivative exists. Integration of each kernel over its output gives one for every input. Hence $Z_{j+1}(\Phi)=Z_j(\Phi)$ pointwise. Since $A_{j+1}=A_j/L^2$ and $V_{j+1}=V_j/L^d$, (3) gives $Y_{j+1}^{\rm mass}=L^{d-4}Y_j^{\rm mass}$ **at every coupling**. This applies to smeared exact blocks. It also applies within each compatible sector. This uses the sourced mass identity of Sussman and Alpoge, outline 394–408. Changing the physical box would define a separate test.

In four dimensions the decrement in (3) is exactly zero for SU(2), U(1), and K7. In five dimensions the measured coefficient is multiplied by $L$. Holding the flux and physical box fixed is essential. For the *literal Gaussian* of Step 7, translate the pinned fibre by its minimizer. The remaining quadratic form and the linear zero-flux constraint are independent of $\Phi$. Quotient the common null space and integrate. The Gaussian mass ratio is exactly $\exp[-y'\Phi^2/2]$. This holds in each of the three tangent comparisons of §1.

**PROVED. A quantitative test of a fixed colour source.** Here is an explicit compact continuation one can test on the bare law. At each site $x$ multiply the forward $01$ plaquette by $\exp(hT)$, with $h=\Phi/A$ and $T^2=-I$ a fixed class-angle generator. Use the usual Wilson weight on the resulting plaquettes. This inserts the same colour matrix in every local frame. At zero source this is precisely the periodic Wilson measure. It gives

$$
 Y_{\rm lab}
 =\frac1V\sum_x\left[
 \beta\,\mathbb E u_x-\frac{\beta^2}{3}\mathbb E(1-u_x^2)\right]
 \ \le\ \beta-\frac{\beta^2}{4+2(d-1)\beta},\qquad \beta\ge1 .
 \tag{4}
$$

Here $u_x=\tfrac12\operatorname{tr}U_{x,01}$. The periods are at least three. In a centre-twisted sector include its fixed plaquette sign in the quaternion. The first action derivative has mean zero in each sector. Thus the same proof applies to their positive neutral average. In particular (4) holds on every sufficiently fine rectangle of the calibrated trajectory, with no size condition on $\beta$. [Twisted partition](../lean/gapchain/GapChain/Stage0.lean)

Write the unit quaternion of the plaquette as $(u_x,\mathbf v_x)$, and take $T$ as the third direction. Its scalar part after insertion is $u_x\cos h-v_{x,3}\sin h$. Twice differentiating the finite Haar integral gives the mean second action derivative minus the variance of the first. At distinct sites a vertex gauge rotation at one basepoint averages its vector to zero and leaves the other plaquette vector fixed. At one site the rotation average gives $\mathbb E v_{x,3}^2=\mathbb E(1-u_x^2)/3$. This proves the identity. The cancellation of untransported colour vectors at distinct sites is already on file. [Earlier colour-frame test, §4.6](gap-global-reform-max.md)

For the inequality, condition on all links except one edge of this plaquette. Its quaternion $w\in S^3$ has density proportional to $e^{b c}$, where $c$ is a unit coordinate and $0\le b\le H\beta$, $H=2(d-1)$. Each incident Wilson plaquette adds one linear functional of norm $\beta$. The scalar $u_x$ is another unit coordinate of $w$. Integration of $\operatorname{div}(e^{bc}c\nabla c)$ on $S^3$ gives

$$
 4\mathbb E c^2=1+b\mathbb E[c(1-c^2)]
 \le 1+b(1-\mathbb E c^2).
$$

Thus $1-\mathbb E c^2\ge3/(4+b)$. In each perpendicular direction the second moment is $(1-\mathbb E c^2)/3\le1/3$. Cross terms vanish by symmetry. Every unit coordinate therefore has mean square deficit at least $\min(3/(4+b),2/3)\ge3/(4+H\beta)$ for $\beta\ge1$ and $d=4,5$. Use this in (4), with $u_x\le1$. The one-link conditional law is also used in row 1850. [Row 1850, (12)](gap-weak-new-astra62.md)

**Consequence for the requested step.** Write $u=g_{\rm std}^{-2}=\beta/4$ for SU(2) and $\delta=11\log L/(12\pi^2)$. In ledger units the proposed decrement is $4\delta$. With bare input $\beta$, this flux reading costs at least $\beta/10$ on the first 4D comparison for $\beta\ge1$. In standard units the cost is at least $u/10$. Its error relative to $\delta$ is at least $u/10-\delta$. The release gives $\beta_K/(K\log L_{\rm rel})\to11/(3\pi^2)$ under its calibrated offset hypotheses. Thus this error is unbounded there. If entry already uses (3), the per-step error in standard units is exactly $\delta$ and the lower bound on a positive decrement fails. This is an actual failure on the periodic Wilson measures for the indicated reading. [Sussman–Alpoge trajectory in the lane, coupling_limits_at_offset](../lean/gapchain/GapChain/PurIo.lean)

**Twins of (4).** In five-dimensional SU(2), $H=8$ gives $Y_{\rm lab}\le11\beta/12$ for $\beta\ge1$, before the geometric factor $L$ in (3). In U(1) the same differentiation gives $Y_{\rm lab}=\beta V^{-1}\sum_x\mathbb E\cos\theta_x-\beta^2V^{-1}\operatorname{Var}(\sum_x\sin\theta_x)$. Conjugation acts trivially, so mixed covariances remain. For K7 put $a=8\beta_A/3$ and $b(u)=\beta_F+au$. The exact summand in (4) becomes $\mathbb E[ub(u)-(1-u^2)(a+b(u)^2)/3]$. This follows by differentiating the mixed action twice and averaging the colour as above. At the guide point the shifted action ranges from zero to $507/160$ by its quadratic formula in $1-u$. Each conditional one-link density dominates Haar with weight $e^{-H507/160}$. Haar has $\mathbb E(1-u^2)=3/4$. Since $ub(u)\le39/10$, the reading is at most $39/10-(3/5)e^{-H507/160}$ in four dimensions. The argument uses the actual mixed weight. It gives no K7 purity estimate.

## 4. Pinning the coarse field

**PROVED.** Pin every transported coarse link to the identity on the untwisted torus. Use the same external $01$ source as in (4). Let $I(h)$ be the infimum of the sourced Wilson action on this fibre. In SU(2), $I(h)/h^2\to0$ at fixed torus. For the dyadic block a compact configuration attains zero for all sufficiently small $h$.

Take fine links $U_1(x)=\exp[h(-1)^{x_0}T/2]$ and $U_{\mu\ne1}=1$ on a torus with even periods. Their $01$ plaquettes are $\exp[-h(-1)^{x_0}T]$. Take an even block size dividing all periods. The transports commute and translated endpoint contours cancel. The straight path sums average to zero, giving the identity on every coarse link. This uses the analytic path formula of QC3 on an even cell with translated contours. The account itself specifies odd $L$. Take a site gauge equal to one on even $x_0$ and equal to a Weyl element $w$ on odd $x_0$, with $wTw^{-1}=-T$. All coarse roots have the same gauge, so the pin survives. Every $01$ plaquette now equals $e^{-hT}$. Its sourced plaquette is the identity, and every other plaquette is the identity. Nonnegativity proves the minimum is zero.

For the actual odd $L\ge3$ in QC3 the same quadratic failure follows on a period-$L$ pattern tiled over the torus. Choose unit Lie algebra vectors $n_t$ at the vertices of a regular $L$-gon in a colour plane. They sum to zero. Solve $a_1(t+1)-a_1(t)=-n_t$ periodically and subtract its mean. Set the other $a_\mu$ to zero. The differential QC15 annihilates $a$. The path sums in direction 1 average to zero, and translated endpoint terms agree by periodicity. Start with $U_\mu(x)=\exp[h a_\mu(t)+c_\mu]$, $t=x_0\bmod L$. The output has one group element per direction by periodicity. The derivative of its logarithms in the constant vectors $c_\mu$ at zero is $L I$. The analytic implicit function theorem gives constants $c_\mu(h)=O(h^2)$ making all coarse links exactly one. This finite construction uses only one period, independently of torus size.

Choose periodic site gauges sending each $n_t$ to $T$ by conjugation. The pin again survives. Each sourced plaquette now differs from the identity by $O(h^2)$, since the first $01$ variation before conjugation was $-n_t$. The Wilson cost is between zero and $C(L)\beta Vh^4$ for all sufficiently small $|h|$, with both constants fixed on the cell before tiling. This proves zero quadratic cost for the minimum. A fixed-colour background at every free site allowed the local frames to rotate. A transported background includes those frames in its definition. The argument does not exchange a minimum with a derivative of a quantum integral.

**Twin readings.** The same SU(2) configurations work with a fifth coordinate and at K7. In five dimensions take the analogous transported path average, constant in the extra direction. At K7 the mixed action is nonnegative and has a quadratic upper bound in the plaquette angle. In U(1) site gauges cannot reverse the inserted generator. On a fixed torus in the periodic sector the product of plaquettes on each $01$ plane is one. For $h$ near zero the minimum with the pin is exactly $\beta V(1-\cos h)$. Indeed the identity is an admissible trial field of this cost. As $h\to0$ every minimizing shifted plaquette angle goes to zero, since each term is nonnegative. Their sum on each finite plane must then be $Ah$ in the principal branch. Convexity of $1-\cos$ near zero gives the matching lower bound by Jensen. The size of this last angle neighborhood may depend on the torus. This is a finite-torus derivative at zero.

## 5. Testing the small-momentum interpretation

**PROVED.** Even a source-independent, gauge-covariant completion of the cell average can change the transverse Hessian by an arbitrary constant while keeping Carbon's classical data. The parent Wilson law can be held fixed. This tests the inference from (7.1) if “zero momentum” is read as a limit of transverse waves. It extends the local Haar-Jacobian test of FL3c to the entire curvature quadratic form. [FL3c, (8)–(11)](gap-floor-fl3c-astra62.md)

Take a periodic coarse torus with periods at least three. Let $M$ be the proposed smeared block. Assume its output has a positive twice differentiable density at the identity against product Haar. On the coarse links put $W=\sum_p q_p^2$, $q_p=1-\operatorname{Re}V_p$, with normalized real trace. Write $X_e(V)=(\nabla_e W)V_e^{-1}$ in the unit-sphere metric. Use the local map $E_s(V)_e=\exp(sX_e(V))V_e$. This is the Riemannian exponential of the gradient at each link. It commutes with gauge transformations and lattice isometries.

In the maximum of the link distances, $X$ is Lipschitz with constant $C=48(d-1)$. For a single plaquette word each first directional derivative of $q_p$ has absolute value at most one on unit vectors. Each ordered second derivative has the same bound. Differentiation inserts one unit quaternion or circle generator per derivative in the word, also when differentiating an inverse. Thus the second derivative of $q_p^2$ is bounded by $2+2\cdot2=6$. There are four arguments and $2(d-1)$ incident faces, which gives $C$. If $|s|C<1$, the inverse equation $V_e=\exp(-sX_e(V))B_e$ is a contraction for fixed output $B$. The translated derivative of the exponential is an average of orthogonal adjoint maps. This gives Lipschitz constant one for the bi-invariant metric. The fixed point is unique. Its derivative equation is invertible by the same bound, so the inverse is smooth.

Fix $t\in\mathbb R$ and an integer $n>C|t|$ before the cutoffs. Set $P_t=E_{t/n}^{\,n}$, a diffeomorphism of range at most $n$ plaquette layers. The new block is $P_t\circ M$, with the same rule throughout the source family.

At the identity the gradient starts in degree three, since $q_p^2$ starts in degree four. Hence $P_t$ fixes the identity, has derivative $I$, and has zero second derivative in link logarithms there. Every source pin $M(U)=I$ defines precisely the same fibre after composing with $P_t$. Its classical cost is identical. Its density at that point also agrees whenever defined, because the Haar Jacobian at $I$ is one. All full masses agree by pushforward.

Let $m=\dim G$, with $m=1$ for U(1) and $m=3$ for SU(2). Let $F,F_t$ be the output negative log densities before and after $P_t$. For any coarse Lie algebra one-form $a$, the exact difference of second derivatives is

$$
 \left.\frac{d^2}{ds^2}\right|_{0}
 [F_t(e^{sa})-F(e^{sa})]
       =8(m+2)t\sum_p |(da)_p|^2 .
 \tag{5}
$$

The contribution of one plaquette to $\operatorname{div}\nabla W$ is $4\Delta_G q^2(V_p)$. With the other three links fixed, the plaquette word is an isometry in the remaining link. If $v=\operatorname{Re} V_p$, the unit-sphere identities $\Delta v=-mv$ and $|\nabla v|^2=1-v^2$ give

$$
 \Delta_G q^2=2(1-v^2)+2m v(1-v).
$$

At $e^{sa}$ this is $(m+2)s^2|(da)_p|^2+O(s^3)$. To compute the forward log Jacobian, use link logarithms $b$ and write $X_3$ for the cubic part of the gradient. One map has expansion $b\mapsto b+(t/n)X_3(b)+O(|b|^4)$. Its quadratic log Jacobian is $(t/n)\operatorname{tr}DX_3$, the quadratic part of $(t/n)\Delta W$. The Haar density ratio adds no quadratic term because $b$ changes by $O(|b|^3)$. These terms add in the $n$ maps. The forward log Jacobian enters $F_t$ with a plus sign. Substituting $P_t^{-1}$ into $F$ preserves its first two derivatives. This proves (5) for each finite volume. After division by the curl energy, the shift is the same at every transverse momentum and in any existing small-momentum limit. A constant wave has zero shift.

For four-dimensional SU(2) the shift is $40t$ in ledger units or $10t$ in standard units. From the **same parent**, choose $t=0$ and $t=2\delta/5$. Their one-step decrements differ by $4\delta$ at every qualifying cutoff. At least one has absolute error at least $2\delta$ against the proposed decrement. This works along the calibrated sequence whenever the stated density exists. Compatible large rectangles follow by fixing the physical side divisible by $1024L$ before the cutoffs. Both maps have the same flat derivative and the same identity pin. A claim specific to unmodified QC3 needs its actual fluctuation determinant. Equation (5) compares two completions at one common parent. The limiting beta function of a fixed scheme is a separate question.

**Twins of (5).** The shift in class-angle units is $24t$ in U(1), $40t$ in five-dimensional SU(2), and $40t$ at K7. It survives in the Abelian case even though the Maxwell one-loop beta coefficient is zero. The five-dimensional tree factor is still $L$. At K7 the shift is independent of the bare pair $(\beta_F,\beta_A)$. In fact its plaquette action is $Yq-(4\beta_A/3)q^2$, with the same tree Hessian as Wilson at $Y$. The induced Haar term alone cannot identify a group-dependent running coupling.

## 6. The coupling of the complete account

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of the text, use Tadeusz Bałaban's background-field method. At source revision `31a47c543775` the outline calls equality of the linearized averages at the identity “insufficient” (3898–3906, A4). QC3 and QC15 specify the actual block and its differential (7944–7987, 8178–8189). CA-I 3807–3832 defines the increment as a whole-lattice second moment of the Hessian of localized effective terms, evaluated on the actual background response. RF11a extracts the transverse quadratic coefficient on arbitrarily large tori. The determinant in RF12 includes the constraints, gauge determinant and current correction (outline 20365–20412). The hand check of Carbon's cell has none of these data. [A4 and B3 index](sa-index/chunk-04.md) · [QC3 index](sa-index/chunk-07.md) · [RF index](sa-index/chunk-19.md) · [Obligations](sa-index/obligations.md)

**CITED.** In their units $x_0=\beta$, and RF6 subtracts the extracted increment. RF10 gives $c_0=11\log L/(3\pi^2)=4\delta$ for SU(2). CA-I 3898–3948 cites the finite-part bound $|\sum_{l=1}^k\beta_l^0-kc_0|\le c_2$. CA-II 27042–27074 and 27108–27118 proves its cumulative law under the flow and one-loop hypotheses. It expressly reserves the sign of an individual increment. There is a stronger late-depth result for the **Gaussian coefficient**. Under its stationarity and offset hypotheses, CA-III 36809–36860 gives $\beta_l^0\to c_0$ and $|\beta_{l+1}^0-\beta_l^0|\le C_D\rho^l$, where $\rho=L^{-\theta/8}<1$. Summing the geometric tail gives $|\beta_l^0-c_0|\le C_D\rho^l/(1-\rho)$. Its two Hessian traces and the derivative of the Jacobian are displayed in that source. [Complete-account index](sa-index/ca-full/index.tsv)

**ARGUED.** For the account's matched coordinate one must also bound the difference between the full increment and $\beta_l^0$. Outline B3 (3986–4004) asks for bounds of order $x^{-1/2}(\log x)^p$ and $x^{-(\kappa_0-4)/2}$ on the two errors. RF23 (20736–20779) applies “for any formed prefix in the weak class”. Each next action needs analytic formation and closure. CA-I 4136–4207 cites Bałaban's CMP 109, Theorem 3, and CMP 116, (2.31), for the hereditary small-field class. Their threshold is chosen after the other constants. The literature record also gives the small-coupling hypothesis of CMP 122b, Theorem 1. None of these cited bounds gives a numerical moderate threshold for the new measurement. [Bałaban source record](lit-balaban.md) · [Release admission and separation](gap-weak-floor-astra62.md)

For a fixed block with a regular fibre at coarse field $B$, the pinned curvature is $\mathbb E_B S''-\operatorname{Var}_B S'$ when the smooth source enters only the action $S$. Differentiate $-\log\mathbb E_B\exp[-(S_\Phi-S_0)]$ twice at zero. Bounded source derivatives on the finite compact field space justify differentiation under the integral. Here $\mathbb E_B$ uses the zero-source fibre. A background-dependent coordinate change must include its Jacobian in the action. Equation (4) used the **unconditioned** measure. The corresponding estimate for the matched, conditional traces of CA-III is open at moderate coupling.

In standard units the ledger needs a formed child in the same class and constants $u_a$, $\epsilon>0$ fixed before the cutoffs. A sufficient bound is $|(u_j-u_{j+1})-\delta|\le R(u_j)\le\delta-\epsilon$ whenever $u_j\ge u_a$, with the sector masses carried exactly. Under (3) the error equals $\delta$. With bare entry and (4), any proposed finite upper step bound $D$ fails at a calibrated cutoff with $u>\max(u_a,10D)$. These are distinct failures. A fixed, transported background and the complete regular action still allow a different step.

**GUESSED.** The unmodified covariant step with the account's regular-action coordinate could reach a moderate threshold. Its order-one term must be computed for that specific step. Compact U(1) has no charged gauge-boson trace, five-dimensional SU(2) already has the engineering factor $L$, and the order-one K7 weight has the extra quartic term in §5. The cited calibrated slope and the band below refer to four-dimensional Wilson SU(2) only.

## Ladder update

**FLOOR FL3b/FL3c and SU2 S3.** Carbon's (7.1) holds with the repaired equality field. All of (7.2) holds for the printed seam problem. The physical interpretation of the thin comparison fails because its minimizer violates $df=0$. On a closed flux the two tree coefficients agree. The earlier FLOOR results concern their own local readings. The finite-coupling test (4) and the pinned counterexample in §4 give explicit failures for the fixed-colour continuation. Equation (5) shows that even the one-cell pin and its mass cannot fix the transverse Hessian of the full effective action.

**Band ledger.** No repeatable two-sided Wilson step at a numerical $y_a$ follows. At the requested pin the ledger's last update has strong endpoint $88/201$ for untwisted bare Wilson. The weak endpoint $y_F$ in $\beta$ units is finite and existential, with $y_F>2^{2800}$. The tests here move neither endpoint. No independent check of the new arguments or Lean computation was run. All new numerical factors above have hand derivations. This research note grants no status. [Band ledger, §§3.4, 5.2 and final update](gap-band-ledger-opus.md) · [Strong-edge check](gap-strong-edge-astra62-check-opus.md)

RESULT: Failure to obtain a repeat threshold $y_a$. The closed-flux tree stiffness is $L_c^{d-4}y$ for both blocks. An exact full-flux reading has zero 4D decrement. The weak endpoint remains existential, $y_F>2^{2800}$ in ledger units.
