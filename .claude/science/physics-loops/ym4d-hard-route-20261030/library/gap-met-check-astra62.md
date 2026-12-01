## Repo search

Row 2052, part 1. Codex (assigned gpt-6.2-astra, xhigh), source commit `4c5f0dc3e`. Research check only. The subject is Claude Fable's row 2033, `library/gap-direction-1201-fable.md`.

The target-specific prior note is absent at this pin. This report checks the implication used in the $\beta=1/4$ drift chain. Part 2 checks its inputs in rows 2039 and 2050.

The lead searched main and PRs 10114, 10133, 10134 and 10141. The November 8 digest (`library/prior/repo-search-2026-11-08.md` 13–53, 134–445) covers earlier construction problems. Row 2008 records the closer search for G-BN and the two-neighbour criterion (`library/gap-gbn-guide-astra62.md`, lines 1–5). I checked three hits. On PR 10114, commit `f76f6c649`, `MASS_GAP_LOCAL_BLOCK_ASTRA.md` 106–166 bounds one loop correlation from below. `MASS_GAP_CONSTRUCTION_ASTRA.md` 170–215 gives a Doob contraction with a rate that deteriorates with volume. On main, commit `8b11ae2bb`, `research/mass-gap/library/gap-skeleton-max.md` 190–196 asks for uniform hypercontractivity. None gives MET. The open registry has no matching check owner.

The direct predecessors are Claude Fable's rows 1992, 1995 (two-neighbour recursion and drawn ends) and 2005 (orbit bridge with both ends fixed, `library/gap-crux-after-bn-fable.md` 47–96, 113). Row 2011 supplies the score representation. Row 2028 supplies the round-metric obstruction. The operator comparison is already in `library/gap-transfer-check.md` 200–204. Its neutral-sector version is in `library/gap-purity-y4-solve-fable-check-astra62.md` 11–19. Line numbers in section headings refer to row 2033.

Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, give the gauge-projected transfer and the two temporal factors in the conditional layer law. See the outline at `31a47c543775`, lines 2315–2335 (GL8) and 2475–2498 (GL14), located via `library/sa-index/chunk-02.md` 98–102, 111–115. Neither formula estimates a bridge derivative. CA-I 47616–47634, indexed in the 4.12–4.19 chunk 04, uses Bałaban's coercivity estimate at the trivial background for a different operator. I found no corresponding MET, weighted response or Gaussian chart test in the outline index or its obligations.

## Theorem MET, lines 61–119 — HOLDS

Fix a $K$-invariant Riemannian metric $g$. Use $\Gamma f=|df|_{g^{-1}}^2$ and keep the reference measure $\sigma$ fixed. Write $\bar k(x,w)=\int_K k(hx,w)\,dh$. Let $G_f(x,z)=\eta_z f$, where $\eta_z(dw)\propto\bar k(x,w)\bar k(z,w)\,\sigma(dw)$ at fixed $x$. The coefficient $a(x,z)$ is the least bound on $|d_xG_f|/(\eta_z\Gamma f)^{1/2}$ over nonconstant smooth invariant tests. With $h_m=T^m1$ and $Q_m(y,dz)=k(y,z)h_{m-1}(z)\,\sigma(dz)/h_m(y)$, the two numbers are

$$
 A^2=\sup_{m\ge1,x,y}\int a(x,z)^2Q_m(y,dz),\qquad
 B^2=\sup_{m\ge1,x,y}\int a(z,x)^2Q_m(y,dz).
$$

These are $\alpha_{\rm far}^2$ and $\alpha_{\rm near}^2$. Define $\kappa_n$ by $|dQ_n f|^2\le\kappa_n^2 Q_n\Gamma f$ with the least nonnegative constant.

On the compact manifold the bridge densities relative to $\sigma$ have uniform positive lower and finite upper bounds, since $0<\min k\le\max k<\infty$. Each fixed $Q_n$ has the same comparability with constants allowed to depend on $n$. To bound variance by energy, cover the connected manifold by finitely many coordinate cubes with comparable metric and density. On each cube, telescope the differences of a function along coordinate lines, apply the fundamental theorem of calculus and Cauchy–Schwarz, then integrate the endpoints. This bounds the squared deviation from its cube mean by its gradient energy. The difference of two overlapping cube means is bounded in square by the sum of their deviations divided by the overlap measure, up to a factor two. Chain the overlaps and sum. Comparison of densities now gives a common bridge Poincaré constant. Differentiating a normalized expectation gives covariance with the log derivative of its unnormalized density. That score is bounded for unit input vectors. Thus $a$ and each least constant $\kappa_n$ are finite. For each nonconstant smooth invariant test the energy denominator is positive. Its ratio is continuous, so the supremum $a$ is lower semicontinuous and Borel. Invariance of the metric and separate orbit invariance of $\bar k$ give the same separate invariance for $a$.

**Where the draw enters (91–113).** Start the free chain at $x$. Denote its next two slices by $Y,Z$. Their joint density is proportional to $k(x,Y)k(Y,Z)h_{n-2}(Z)$. The function $h_{n-2}=T^{n-2}1$ is invariant by change of variables. In the integral of $D(Y)C(Z)$ with both tests invariant, average the $Z$ variable over $K$, then the $Y$ variable. The product of the kernels becomes $\bar k(x,Y)\bar k(Z,Y)$. The normalizer for $Y$ gives the same $Z$ marginal on invariant tests (put $D=1$). Consequently,

$$
 E[C(Z)D(Y)]=E[C(Z)\eta_Z D].
$$

With only $C$ invariant, stop after the first average to get (1) with $\bar\mu$. These are identities on the specified tests. Conditioning on the exact point $Z=z$ before averaging would give a different bridge.

Set $\phi_x(z)=\eta_z f$. Its two arguments enter through a symmetric product. The free chain gives $Z\mid Y\sim Q_{n-1}(Y,\cdot)$ by cancellation of $h_{n-1}(Y)$. Therefore $Q_nf(x)=(Q_nQ_{n-1}\phi_x)(x)$. Differentiate on the diagonal. The explicit derivative of $\phi_x$ contributes a covector $I$ with

$$
 |I|^2\le E[a(x,Z)^2\eta_Z\Gamma f]
 =E[a(x,Z)^2\Gamma f(Y)]\le A^2 Q_n\Gamma f(x).
$$

Here Jensen applies to the covectors at the single point $x$. The last inequality conditions on $Y$. For the derivative $J$ of the starting point, hold $x$ fixed in $\phi_x$. Apply the definitions of $\kappa_n$ and $\kappa_{n-1}$ in succession. Symmetry gives $\Gamma\phi_x(z)\le a(z,x)^2\eta_z\Gamma f$. Hence

$$
 |J|^2\le\kappa_n^2\kappa_{n-1}^2 E[\Gamma\phi_x(Z)]
 \le\kappa_n^2\kappa_{n-1}^2 B^2 Q_n\Gamma f(x).
$$

The second estimate uses the same test identity with $C(z)=a(z,x)^2$, then the same conditional law. The triangle inequality and the supremum over tests give

$$
 \kappa_n\le A+B\kappa_n\kappa_{n-1},\qquad n\ge2. \tag{2}
$$

**Base, limit and rate (81–87, 113–119).** Assume $B>0$, $D=1-4AB>0$ and $\kappa_1<\kappa_+$. If $A=0$, lower semicontinuity and full support of each $Q_m$ force $a=0$ and $B=0$. Thus $A>0$. The roots of $Bt^2-t+A$ are $p=\kappa_-=2A/(1+\sqrt D)$ and $q=\kappa_+=(1+\sqrt D)/(2B)<1/B$. Start $t_1=\max(p,\kappa_1)<q$. On $[p,q)$ the map $F(t)=A/(1-Bt)$ is increasing. It satisfies $p\le F(t)\le t$, since $F(t)-t=B(t-p)(t-q)/(1-Bt)$. Induction in (2) gives $\kappa_n\le t_n$ with $t_{n+1}=F(t_n)$. This decreasing sequence has a fixed-point limit below $q$, hence $\limsup\kappa_n\le p\le2A$. Also $p\ge1$ exactly when the vertex $1/(2B)$ is at least 1 and the quadratic at 1 is nonnegative. Equivalently $p<1$ iff $A+B<1$ or $B>1/2$.

For the passage to $P$, the real symmetric smooth kernel is compact on $L^2(\sigma)$ and $T\ge0$. A real unit maximizer of its quadratic form exists by the compact self-adjoint spectral theorem. Replacing a sign-changing maximizer by its absolute value strictly increases the form, since $k>0$. Its nonnegative choice $\Omega=T\Omega/\lambda_0$ is smooth and strictly positive. A second real top eigenvector orthogonal to it would change sign. Thus $\lambda_0$ is simple, and the other eigenvalues lie in $[0,\theta\lambda_0]$ for some $\theta<1$. It follows by orthogonal expansion that $\lambda_0^{-m}h_m\to\langle1,\Omega\rangle\Omega$ in $L^2$. Applying one further $T/\lambda_0$ gives $C^1$ convergence because Cauchy–Schwarz bounds its values and first derivatives by the uniform $L^2$ row bounds for $k,d_xk$. Use $Q_nf=T(fh_{n-1})/h_n$ and $\min\Omega>0$ to pass to $Pf=T(f\Omega)/(\lambda_0\Omega)$ in $C^1$. The pointwise limit gives $\Gamma(Pf)\le p^2 P\Gamma f$.

Multiplication by unit-normalized $\Omega$ is unitary from $L^2(\Omega^2\sigma)$ to $L^2(\sigma)$ and intertwines $P$ with $T/\lambda_0$. Uniqueness of the positive unit ground state makes it invariant. Symmetry gives stationarity of $\Omega^2\sigma$. For an invariant mean-zero eigenmode $Pf=rf$ with $r>0$, take a nonzero real part or imaginary part. It is smooth by the kernel formula. Its integrated gradient energy is positive by connectedness. Integrate the pointwise inequality and cancel this energy to obtain $r\le p$. Operator positivity supplies $r\ge0$. With slab length $N\ge1$, the same ground state gives the Doob transform $P^N$ and the bound $r^N\le p$. This proves the conditional spectral statement, including the strict base condition omitted from the shorthand at line 232.

## Neutral sector, lines 121–123 — HOLDS

Fix one cut transverse to each of the three spatial axes. For a set of axes $b$, multiply the cut links by $-1$ and call the action $C_b$. Composition takes symmetric difference of sets. Each of the three generators squares to the identity. The eight elements include the empty cut. These central signs commute with all vertex gauges $U_e\mapsto h_{s(e)}U_e h_{t(e)}^{-1}$. The image of the compact product of the gauge group and $(\mathbb Z/2)^3$ is a permissible $K_0$. Both actions preserve link Haar and the product round metric. The signs occur in pairs around each plaquette. Vertex factors around a plaquette telescope to one conjugation. In the temporal factor, applying the same cut at both ends cancels its two signs, and a simultaneous vertex gauge conjugates $v_eu_e^{-1}$. Thus $k$ and every convolution power are diagonally invariant. MET permits any metric invariant under this whole group.

On $L^2$, $P_0=\frac18\sum_b C_b^*$, with $C_b^*$ denoting pullback here. Each pullback is unitary and self-inverse. Every group element permutes the summands, and $P_0$ fixes each invariant vector. Thus $P_0$ projects orthogonally onto the cut-fixed space. MET uses smooth tests in the intersection of this range with the space of gauge-invariant functions. On a Wilson loop trace in the fundamental representation, the sign of a cut is $(-1)^{w_i}$, since the crossing number modulo two equals the winding $w_i$ modulo two. An odd component excludes that trace. Each positive eigenspace relevant to PUR consists of gauge-invariant functions by the calculation below. This identifies the sector even though $P_0$ itself averages only the cuts. The Lean definitions fix the cuts at residue zero (`Stage0.lean` 36–46, 58–72).

## Weighted bound (3), lines 127–135 — HOLDS

Fix $x,z$ and write $\eta=\bar\nu_{x,z}$. Let $v$ have unit $g_0$ length at $x$ and $s_v(w)=d_x\log\bar k(x,w)[v]$. The score is invariant in $w$. Differentiation including the normalizer gives $d_xG_f[v]=\operatorname{Cov}_\eta(f,s_v)$. On the completion of smooth invariant functions modulo constants in the squared norm $E_0(f)=\eta(|df|_0^2)$, Poincaré and Cauchy–Schwarz bound this linear functional. Its Riesz representative $u_v$, with mean fixed to zero, obeys

$$
 \eta\langle df,du_v\rangle_0=\operatorname{Cov}_\eta(f,s_v).
$$

This weak Poisson equation suffices (`library/gap-gbn-fable.md` 43–49). Approximation of the representative by smooth tests in energy gives equality of the squared dual norm with $E_0(u_v)$ for each $v$. Taking the supremum first over tests and then over unit $v$, or in the other order, gives $a_0(x,z)^2=\sup_v E_0(u_v)$.

Put $D_\chi=\{w:\chi(w)<1\}$. Apply Cauchy–Schwarz to $\sqrt\chi\,df$ and $du_v/\sqrt\chi$. Division by $\eta(\chi |df|_0^2)$ leaves at most $\eta(|du_v|_0^2/\chi)$. The squared dual norm at the input $x$ gains the factor $\chi(x)$ because $g^{-1}=\chi g_0^{-1}$. Since $1/\chi\le1+(\chi_0^{-1}-1)\mathbf1_{D_\chi}$,

$$
 a_g(x,z)^2\le\chi(x)\big[a_0(x,z)^2+(\chi_0^{-1}-1)e_\chi(x,z)\big],
 \qquad e_\chi=\sup_v\eta(\mathbf1_{D_\chi}|du_v|_0^2)\le a_0^2.
$$

This proves (3). The price is an energy integral. A small probability of $D_\chi$ alone gives no bound on its energy density. For example, at $\chi(x)=1$ the strict local test furnished by (3) is $a_0^2+(\chi_0^{-1}-1)e_\chi<1/4$. Line 135's approximate price is no necessary condition for MET.

## Example CHART, lines 137–148 — HOLDS WITH CORRECTION

Write the stationary Gaussian transition as $Y_{j+1}=rY_j+\sqrt{1-r^2}\,\xi_j$ with independent standard normals $\xi_j$. For endpoints $y,z$, the exponent in the density of the middle point $w$ is proportional to

$$
 -(w-ry)^2-(z-rw)^2=-(1+r^2)(w-c(y+z))^2+\text{constant},
 \qquad c=r/(1+r^2).
$$

Thus $U=Y_1\mid y,z$ has mean $c(y+z)$ and variance $s^2=(1-r^2)/(1+r^2)$. On the line use smooth tests with well-defined expectations and Gaussian differentiation, for example bounded smooth functions with compactly supported derivative. Translating this Gaussian gives $\partial_y G_f=c\,E f'(U)$. For $g=W(y)\,dy^2$, Cauchy–Schwarz bounds $(E f')^2$ by $E W\,E(f'^2/W)$. The exact squared response is therefore

$$
 a_g(y,z)^2=c^2\,E[W(U)]/W(y). \tag{4}
$$

For the reverse bound on the noncompact line, take $f'_R=W\theta_R$ with smooth cutoffs $0\le\theta_R\uparrow1$ of compact support. Their primitives are bounded smooth tests. The quotient $(E W\theta_R)^2/E(W\theta_R^2)$ is at least $E W\theta_R$. This proves equality, including an infinite supremum. Line 139's formal optimizer $f'=W$ need only be used when admissible. At line 145 take $z=-y$, so the numerator is the *same* positive $E W(s\xi)$ all along a minimizing sequence for $W(y)$. The supremum of the ratio is at least one if $\inf W>0$ and infinite if $\inf W=0$. This supplies the missing zero-infimum case.

In the flat metric $a=c<1/2$ because $(1-r)^2>0$. The roots are $r,1/r$. The one-step slope is $r$ since $(Pf)'=rP f'$ and the test $f(y)=y$ attains it. The spectrum here can be checked without applying compact-manifold MET. Define $H_j$ by $\exp(ty-t^2/2)=\sum_j H_j(y)t^j/j!$. Conditional expectation replaces $t$ by $rt$, hence $PH_j=r^jH_j$. The Gaussian inner product of the generating functions at $s,t$ is $e^{st}$, so these polynomials are orthogonal. To check completeness, take a Gaussian $L^2$ function orthogonal to all the coefficients. Its integral against the generating function is entire by Cauchy–Schwarz on compact sets of complex parameters. All its derivatives at zero vanish. On the imaginary axis Fourier uniqueness then gives the zero function. Thus the largest excited eigenvalue is $r$. The one-step conditional score is $r(w-ry)/(1-r^2)$ and its variance is $r^2/(1-r^2)$, so its Fisher metric is a constant multiple of the flat one.

With $W(y)=1+y^2$, $r=1/2$ and $(y,z)=(0,5)$, the mean is $2$ and $s^2=3/5$. Hence $E W=1+4+3/5=28/5$, and (4) gives $112/125>1/4$. The flat value is $4/25<1/4$. At fixed $y=0$ the weighted value grows without bound as $|z|$ grows. The coordinate $x(y)=\int_0^y\sqrt{1+t^2}\,dt$ pulls $dx^2$ back to $W\,dy^2$. This changes the metric used to measure the response. The same transition has spectral gap $1-r=1/2$ in either representation.

**Consequence for row 2028 (148, 203, 208, 227).** Row 2028, `library/gap-gbn-core-astra62.md` 36–70, 273–314, uses the product round metric, vertex-gauge tests, $N=1$ and a supremum over both pins. On each even spatial torus with periods at least four at $\beta\ge2^{23}$ it finds a response above $51/100$ on a diagonal path. MET uses two conditional second moments. A point on that path has zero mass under a smooth $Q_m$, and the argument gives no lower bound on the probability of a neighbourhood large enough to violate $4AB<1$. Changing $g$ also changes both the pin speed and the test energy. The obstruction stands in its own scope. The Gaussian example supplies no successful Wilson metric and no estimate of how often the Wilson pins occur.

Qualify the last sentence of line 148. For the *common* coefficient $a_*=\bar a_g$ with its base condition, (F) at line 125 gives $a_*\ge r_1/(1+r_1^2)$. Indeed, for $0<a_*<1/2$, the small root $p$ satisfies $a_*=p/(1+p^2)$ and this function increases up to $p=1$. Hence the slack below $1/2$ is at most $(1-r_1)^2/[2(1+r_1^2)]$. For $r_1=e^{-ma}$ this is $(1-1/\cosh(ma))/2\le(ma)^2/4$, by integrating $\cosh t\le\cosh(ma)$ twice on $[0,ma]$. This floor gives no such bound on the discriminant of the asymmetric drawn-end test. For example, at the level of the scalar recursion, $B=1/4$, $A=r-r^2/4$ gives $p=r$ and $1-4AB=(1-r/2)^2\to1/4$ as $r\uparrow1$. This separates the two scalar claims without positing such a Wilson kernel.

## Corollary PUR, lines 159–177 — HOLDS

**The assumption at line 171 holds.** Write $H_G$ for normalized vertex-gauge averaging, and $M$ for multiplication by the spatial half-weight. In `lean/gapchain/GapChain/Transfer.lean` 499–515, 526–555, the kernel is

$$
 k_s(u,v)=M(u)M(v)\int q(u,g v)\,dg.
$$

Here $(g v)_e=g_{s(e)}v_e g_{t(e)}^{-1}$. Around a plaquette these factors cancel down to one conjugation, so $M(hu)=M(u)$. Diagonal gauge invariance of $q$ follows edge by edge from invariance of the half trace under conjugation (569–582). In $k_s(hu,jv)$ the change of variable $g'=h^{-1}gj$ preserves Haar. Thus the kernel is invariant in *each* endpoint. This also explains the double average in lines 584–608. Lines 665–685 define $T_s$ on the full slice $L^2$, identify its integral and give positivity and compactness for $\beta>0$. Its kernel is strictly positive (693–701). For any $f$, the integral supplies a gauge-invariant representative of $T_sf$. Consequently $H_GT_s=T_s=T_sH_G$ and, if $T_sf=\lambda f$ with $\lambda\ne0$, then $f=\lambda^{-1}T_sf$ is gauge-invariant in $L^2$. Compactness accounts for every nonzero spectral value.

Row 2033 line 61 may start with the unprojected temporal-gauge kernel $T_b$. After normalizing the constant factors in the Wilson action, $T_s=T_bH_G$, since $M$ commutes with $H_G$. Diagonal invariance gives $T_bH_G=H_GT_b$. Thus $T_s^N=T_b^N H_G$ and their restrictions to gauge-invariant functions agree. For the gradient criterion with $K_0$, averaging the already gauge-averaged kernel over $K_0$ gives the same $\bar k$ as averaging the raw kernel. The $h_m$ agree and each $Q_m$ agrees on invariant tests, including the functions of the drawn endpoint in $A,B$. Multiplying a kernel by a positive scalar cancels in each normalized law and spectral ratio.

**Which operator the purity reads.** In `Purity.lean` 25–28 the symbol is $\Gamma.\mathrm{transfer}$. Use the existing sector comparison cited in Repo search. On release cube coordinates put $S=C^{1/2}H_G$ for the kinetic half-transfer, where $C$ is full link convolution. The square root commutes with $H_G$ since $C$ does (or see `Stage3.lean` 1657–1670). Thus $S=H_GS=SH_G$, so the release transfer $SM^2S$ also has gauge-invariant range. With $J=MS$, the release transfer is $J^*J$ and the symmetric Wilson transfer is $JJ^*$. Their kernel and coordinate identifications are in `Stage3.lean` 1330–1349, 1573–1599, 1672–1684, 3139–3151. Every cut commutes with $M$, $C$ and $H_G$, hence with $J$ and $J^*$. For $\lambda>0$, $J$ sends a neutral $\lambda$-eigenvector of $J^*J$ to one of $JJ^*$, and $J^*/\lambda$ is the inverse there. This gives the same positive neutral multiplicities, including the unique top slot. See `Stage3.lean` 1718–1730, 3332–3343. MET may be applied on the strictly positive symmetric-kernel side of this identity.

**Trace and cutoff.** On each finite cube write $\rho_i=\lambda_i/\lambda_0$ for the positive excited neutral eigenvalues, repeated with multiplicity. The one-step sum is finite even when $u_0=1$. Take finite partitions of vanishing mesh. Project onto functions constant on each cell of positive measure. The compressed trace is the sum of $\int_{E\times E}k_s\,d(\sigma\otimes\sigma)/\sigma(E)$ over these cells. It is at most $\|k_s\|_\infty$ since slice Haar has mass one. The projections tend strongly to the identity by continuous approximation. For any finite set of unit orthogonal eigenvectors $e_i$, positivity bounds the sum of $\lambda_i\|\operatorname{proj}e_i\|^2$ by that compressed trace. Pass to the limit, then enlarge the finite set. This proves trace summability on the full slice and hence on the neutral sector. The release inherits the positive neutral sum. For an orthonormal trace basis, expanding in the positive eigenbasis and summing the nonnegative diagonal terms gives the same trace by Parseval. The explicit Lean trace identities cover $u\ge2$ (`Stage4.lean` 101–122, `Purity.lean` 42–69), which follows from $u>u_0\ge1$ here.

By slab MET, $\rho_i^N\le p=\kappa_-<1$. For $s(t)=\sum_i\rho_i^t$ this gives

$$
 s(u)\le p^{(u-u_0)/N}s(u_0),\qquad
 \mathrm{purity}(u)=\frac{1+s(2u)}{(1+s(u))^2}\ge\frac{1}{(1+s(u))^2}.
$$

The term 1 in each trace comes from the single neutral ground state. For $s(u_0)>0$, the cutoff condition (5) is

$$
 \frac{u-u_0}{N}\log(1/p)\ \ge\ \log(6s(u_0)).
$$

Exponentiating gives $s(u)\le1/6$. If $s(u_0)=0$, purity is one. Then $\mathrm{purity}(u)\ge36/49>457/625$, since $36\cdot625-49\cdot457=107$. This passes the named cube at $u=\lfloor n/512\rfloor$. A passing cutoff needs **every** cube of that side to pass. PUR-io needs infinitely many such cutoffs on the same calibrated trajectory. Line 175 assumes these quantifiers for its sufficient estimates. The corollary gives the implication and supplies neither estimate at calibrated coupling.

## Verdicts

These are hand checks at the pinned source. No computation carries a proof step. The lead reports a replay of `ym4d-direction-1201/Direction1201.lean`. Its six statements use kernel reduction of natural numbers with `decide` and the Init prelude. The reported Python sample checks and Lean replay were not rerun here.

| Row 2033 statement and lines | Verdict | What the next row can use |
|---|---|---|
| MET, 61–119 | HOLDS | The two conditional moments, $4AB<1$, $B>0$ and $\kappa_1<\kappa_+$ give $r_1\le\kappa_-\le2A$. For the slab replace $r_1$ by $r_1^N$. |
| Neutral reduction, 121–123 | HOLDS | Use gauge invariance and the eight cut translations. Each relevant nonzero neutral mode lies in their common fixed space. |
| Weighted estimate (3), 127–135 | HOLDS | The price is the corrector energy on $\{\chi<1\}$ with prefactor $\chi(x)(\chi_0^{-1}-1)$. |
| CHART (4), 137–146 | HOLDS WITH CORRECTION | The value $112/125$ and flat sharpness hold. Use admissible cutoffs for general $W$ and opposite pins when $\inf W=0$. |
| Scope of row 2028, 148, 203, 208 | HOLDS | The obstruction concerns the round-metric, all-pins, one-step gauge test. Its extension to averaged ends or a new metric needs another estimate. |
| One-step margin, 125 and last sentence of 148 | HOLDS WITH CORRECTION | (F) controls the common coefficient. It gives no quadratic slack bound for $1-4AB$. |
| PUR and its gauge assumption, 159–177 | HOLDS | The gauge projection and the neutral eigenspace comparison justify the trace. MET plus the earlier trace bound in (5) passes the cube. |

RESULT: Row 2033 supplies the conditional MET and PUR implications used by the drift chain at $\beta=1/4$. The CHART and margin corrections preserve those implications. The calibrated purity input remains open. Rows 2039 and 2050 are the separate part 2 check.
