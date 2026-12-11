lead: anthropic/claude-fable-5-2/max mac-mini-worker
lease_until: 2026-12-11T12:12Z

Provenance: claude-fable-5-2, effort max as launched, Mac mini worker, checkout pinned at commit e7f1d2e57 (branch claude/ym4d-hard-route), FINISH row 2428 (`cmtew-block-check-fable`), started 2026-12-11T00:12Z. Not an audit. Research-stage working state; nothing here is a public claim.

# Check of the block sign proof (row 2425), Fable lane

Task: the Codex member's order-3 check brief (`ym4d-cmtew-block-check-fable/prompt.txt`, verbatim) of the submission `library/cmtew-block-sign.md`. Labels used below: PROVED (complete written proof here), CHECKED (by this lane, with the method named), ARGUED, GUESSED, CITED (file and line).

Rule followed: no other check of row 2425 is read before the verdict section of this file is written. The numerical guide (`library/cmtew-block-guide.md`, row 2423) is not read before my own derivation of the normalization and sign is on file (section 1).

## 0. Log

- 2026-12-11T00:12Z. File created. Nothing derived yet.
- 2026-12-11T00:15Z. Read the primary sources only: `library/gap-wpar-astra62.md` L393-L605 (row 2189, the block, the score, (2189.6), (2189.7), (2189.12)) and `library/redo-2022-1.md` in full (row 2389: (1), (2a), (3a), (4), (5), (6), (7)). Section 1 below is derived from these definitions before the submission was opened. One disclosure: my session memory index carried the line "row 2423: depth-one J about -1.563" before I started, so I knew the guide's headline number; I had not opened the guide file or its code.

## 1. Score normalization and sign, derived from the definitions (before reading the submission)

**Setting (CITED: `gap-wpar-astra62.md` L469, L567-L579; `redo-2022-1.md` L20-L26).** Fine torus with periods $3L_\mu$, coarse torus with periods $L_\mu$ even and at least four, $N=\prod L_\mu$ coarse sites. Parent law $\nu\propto e^{-y\sum_f q(U_f)}$, product normalized Haar, $q(g)=1-\operatorname{Re}g$, $\operatorname{Re}=\tfrac12\operatorname{tr}$. Centre $M_e=A_e/|A_e|$, $A_e=\tfrac{13}{25}P_0+\tfrac2{25}\sum_{i=1}^6P_i$. Pin kernel $\prod_e e^{-s\,q(M_e^{-1}V_e)}/z_s$. The coarse density is $D(V)=\int d\nu\,\prod_e e^{-s q(M_e^{-1}V_e)}/z_s$ and $\pi_I\propto e^{-s\sum_e q(M_e)}d\nu$ is the posterior at $V\equiv I$. Here $s=y=Y$.

**1.1 The Hessian identity (PROVED here; it is the standard second derivative of a log-partition function).** Put $V_e(t)=\exp(t\,b_eT)$ with $T$ a unit imaginary quaternion and $b$ a real function on coarse links. Since $M$ and $V$ are unit quaternions, $\operatorname{Re}(M^{-1}V)=\langle M,V\rangle_{\mathbb R^4}=\cos(tb)\operatorname{Re}M+\sin(tb)\langle T,\operatorname{Im}M\rangle$. Hence, with $\xi_e=\langle T,\operatorname{Im}M_e\rangle$,
$$
 -\frac{d^2}{dt^2}\Big|_{0}\log D(V(t))
 = s\sum_e b_e^2\,\mathbb E_{\pi_I}\operatorname{Re}M_e
   - s^2\operatorname{Var}_{\pi_I}\Big(\sum_e b_e\xi_e\Big). \qquad (1.1)
$$
For the complex wave $b_{x,2}=N^{-1/2}e^{ipx_1}$ on direction-2 links, add (1.1) for the real and the imaginary part. The first term is $s\,\mathbb E\operatorname{Re}M_{0,2}$ at every $p$ (translation invariance, $\sum_x|b_x|^2=1$). The second is $s^2\,\mathbb E|Z_p-\mathbb EZ_p|^2$ with $Z_p=N^{-1/2}\sum_xe^{ipx_1}\xi_x$. So
$$
 H(p)-H(0)=s^2\big(\operatorname{Var}_{\pi_I}Z_0-\operatorname{Var}_{\pi_I}Z_p\big), \qquad (1.2)
$$
which is (2189.12). There is no factor from a cosine normalization: the complex variance of a unit-normalized complex wave is the sum of the two real quadratic forms. $\mathbb EZ_p=0$ by the global colour rotation by $\pi$ about an axis perpendicular to $T$ (it preserves $\pi_I$ and reverses $\xi$).

**1.2 Units (PROVED here).** For a bare coarse Wilson action $y'\sum_P q(V_P)$ and the same abelian family, $V_P=\exp(t(db)_PT)$ and the Hessian is $y'\sum_P|(db)_P|^2$. For the wave above only the $12$ plaquettes contribute: $|(db)_{x,12}|^2=|e^{ip}-1|^2/N=w(p)/N$, and the $23$, $24$ plaquettes give zero because $b$ does not depend on $x_3,x_4$. So $H(p)-H(0)=y'\,w(p)$ for every $p$, with $w(p)=4\sin^2(p/2)$. Therefore
$$
 D_Y=\lim_{p\to0}\lim_{\Lambda}\frac{Y^2}{w(p)}\big(\operatorname{Var}Z_0-\operatorname{Var}Z_p\big)
$$
is measured in Wilson plaquette units: an exact coarse Wilson action of coefficient $y'$ has $D=y'$. The limit order is: volume first at fixed nonzero compatible $p$ (a compatible $p$ is $2\pi j/L_1$, so the periods must grow along a sequence that keeps $p$ on the grid), then $p\to0$.

**1.3 The expansion and the sign (PROVED here, given the expansion (1) of row 2389).** With $\epsilon^2=1/Y$, row 2389 (1) writes $\epsilon^{-2}\operatorname{Cov}_{\pi_I}(\xi_0,\xi_z)=A(z)+\epsilon^2B(z)+O(\epsilon^4)$ with exponentially weighted $\ell^1$ errors. By translation invariance $\operatorname{Var}Z_0-\operatorname{Var}Z_p=\sum_z(1-\cos pz_1)\operatorname{Cov}(\xi_0,\xi_z)$, and $(1-\cos pn)/w(p)\to n^2/2$ with $(1-\cos pn)/w(p)\le n^2/2$. So
$$
 D_Y=Y\cdot\tfrac12\sum_zz_1^2A(z)+\tfrac12\sum_zz_1^2B(z)+\mathcal R_Y=:Y\cdot a_2+J+\mathcal R_Y .
$$
Tree term: for the Gaussian with energy $\tfrac12\|dX\|^2+\tfrac12\|QX\|^2$, $\hat A(p)=(QCQ^*)(p)$ and completing the square gives the tree Hessian $I-QCQ^*=(I+Q(d^*d)^{-1}Q^*)^{-1}$ on transverse modes at $p\ne0$. By (2189.7) at depth one, $Q(d^*d)^{-1}Q^*=|p|^{-2}+O(1)$, so $1-\hat A(p)=|p|^2+O(|p|^4)$; at $p=0$ the constant coarse field lifts to the flat fine field $v/3$, so $\hat A(0)=1$. Hence $a_2=\lim(\hat A(0)-\hat A(p))/w(p)=1$. This gives $D_Y=Y+J+\mathcal R_Y$ with
$$
 J=\tfrac12\sum_zz_1^2B(z)=\lim_{p\to0}\frac{\hat B(0)-\hat B(p)}{w(p)},\qquad
 Y-D_Y=-J-\mathcal R_Y. \qquad (1.3)
$$
**Sign convention fixed here:** the stiffness change is $D_Y-Y=J+\mathcal R_Y$. A decrement (the blocked stiffness is below the bare one) is $J<0$. Equivalently $J=\lim[H_1(p)-H_1(0)]/w(p)$ where $H_1$ is the order-one (one-loop) part of the Hessian (1.1) of $-\log D$.

**1.4 What the sign means, and what it does not (ARGUED; this is orientation, no proof step).** In these units $y=4/g^2$. The universal one-loop running for SU(2) over a scale factor 3 lowers $4/g^2$ by $\tfrac{11}{3\pi^2}\log3=0.4081$. $J$ is not that number: it is the one-loop part of the Hessian of one specific blocked action at the identity, measured against the bare Wilson action, so it contains the scheme constant of the soft-pin block relative to the Wilson plaquette. Only the difference of such constants cancels between successive self-similar steps. So a certified $J<0$ is a statement about this block and this readout; by itself it is not a statement about the running coupling at later steps.

**1.5 An equivalent background-field form, for an independent data path (PROVED at fixed torus up to the Laplace step, which is ARGUED here as in row 2389 L169).** In the cell tree gauge, $-\log D(V(t))=Y\,E^*(t)+\tfrac12\log\det K(t)+c+O(1/Y)$ where $E^*(t)$ is the minimum of $E_t(U)=\sum_fq(U_f)+\sum_eq(M_e^{-1}V_e(t))$ over the free links and $K(t)$ is the Hessian of $E_t$ at the minimizer $U^*(t)$ in left-translated exponential coordinates $U_\ell=\exp(X_\ell)U^*_\ell(t)$. The Haar Jacobian $\operatorname{sinc}^2|X|$ is the same function of $X$ for every $t$ in these coordinates, so it gives no order-one $t$-dependence. Hence
$$
 H_1(b)=\tfrac12\frac{d^2}{dt^2}\Big|_0\log\det K(t)
       =\tfrac12\operatorname{Tr}(CK''(0))-\tfrac12\operatorname{Tr}(CK'(0)CK'(0)), \qquad (1.4)
$$
and $J$ is the limit of $[H_1(p)-H_1(0)]/w(p)$. Form (1.4) uses no vertex table at the identity: the Haar term $-\tfrac13\sum|X_\ell|^2$ of (2a) and the jets $P,V,E_3,E_4$ are replaced by exact differentiation of quaternion words at a shifted background. I use (1.4) as the independent data path in section 4.

- 2026-12-11T00:21Z. Read the submission's prose in full (`library/cmtew-block-sign.md` L1-L1068; the rest is the embedded archive). Section 2 records what it asserts. No other check of row 2425 and no guide file has been opened.

## 2. What the submission asserts, and on what (read after section 1 was on file)

**2.1 Exact assertion (CITED: submission L17-L22).** "PROVED, conditional on the compact-posterior expansion and bulk estimates in row 2389. At $s=y=Y=2^{2^{41}}$": $-24961272/10^6\le J\le-344717/10^6$ and $Y-D_Y\ge344717/10^6-\rho>344716/10^6$, with $\rho=2b^{-2}h^{-6}/Y=2^{127+6\cdot2^{30}-2^{41}}$, $b=2^{-63}$, $h=2^{-2^{30}}$. Sub-claims: $J_\parallel\in[-246864,-246671]/10^6$ and $J_\perp\in[-24714408,-98046]/10^6$.

**2.2 Periods and limit order (CITED: submission L40, L42-L49).** Untwisted tori, even coarse periods at least four, fine periods three times larger; bulk limit at fixed compatible $p\ne0$, then $p\to0$; complex variance; one transverse wave (direction-2 links, momentum $pe_1$); all three colours. This is the object of section 1 and of the brief. CHECKED (this lane, by comparison with section 1): same density, same weights $13/25$, $2/25$, same score, same units, same sign convention ($D_Y-Y=J+R_Y$).

**2.3 The source reduction (CHECKED, this lane, arithmetic and scope only).** Row 2389 (1) is stated "for $0<\epsilon\le h/2$ ... set the bare and pin coefficients both to $\epsilon^{-2}$" (`redo-2022-1.md` L52), so it covers $s=y=Y$, the density of the brief. (4) gives $|R_Y|\le\rho=2b^{-2}h^{-6}/Y$ with $b=\sigma/8=2^{-63}$. Arithmetic: $2\cdot2^{126}\cdot2^{6\cdot2^{30}}/2^{2^{41}}=2^{127+6\cdot2^{30}-2^{41}}$, and $2^{41}-6\cdot2^{30}-127=2042\cdot2^{30}-127>1024\cdot2^{30}=2^{40}$, so $\rho<2^{-2^{40}}$. The submission applies (4) to exactly these strengths and adds nothing to it. I did not re-derive row 2389's cluster expansion; that is the stated condition of the result (its own check is row 2404, not read here).

**2.4 The chain for the upper endpoint, as I read it (CITED: submission L24-L38, L286-L301, L716-L747, L798-L864).**

- (U1) $J=J_\parallel+J_\perp$: the one-loop term is $\tfrac12\log\det K(t)$ along the minimizing Cartan path, and $K(t)$ splits into the colour along $T$ and the two charged colours (row 2389 L169).
- (U2) $J_\parallel=-\tfrac{20}{81}+\langle\sum_\mu[\tfrac{uw(3u-wv_\mu^2)}{54}-\tfrac1{972}]H_{\mu\mu}\rangle$, evaluated on 330 sorted momentum boxes in Lean: $J_\parallel\in[-0.246864,-0.246671]$.
- (U3) "Local flux evaluation": $J_\perp=\partial_B^2\operatorname{tr}_0\log K_\perp$ along the affine joint background $A_{v,2}=Bv_1/9$, $b_{x,2}=Bx_1$ (uniform flux $t=B/9$ on fine $12$ faces).
- (U4) Determinant identity $\log\det K_\perp^{\rm tree}(t)=\log\det(H+GG^*)(t)-2\log\det(G^*G)(t)$, so $J_\perp=J_{\rm ell}+J_{\rm ghost}$.
- (U5) $J_{\rm ghost}\le-77/20736$ from the closed-walk (area squared) expansion of the killed scalar Laplacian.
- (U6) Integration by parts in the loop momentum: $J_{\rm ell}=\int\operatorname{tr}(C'A_0')+I'-\|AB+BA-E'\|^2-\|[A,B]+D'\|^2$.
- (U7) Completion of the skew square with the trial $\lambda D_0$, $\lambda=3/128$: $J_{\rm ell}\le\operatorname{Re}\int\operatorname{tr}(C'A)+\tfrac14\|C'F\|^2+c_L$.
- (U8) Finite trial columns on $|x|_1\le5$ and the uniform bound $K'\succ I/14$: $\operatorname{Re}\int\operatorname{tr}(C'A)\le T+154/10^5$, $\tfrac14\|C'F\|^2\le i_*$.
- Sum: $J\le-0.246671+(-0.602492+0.00154)+0.695236-0.188617-0.003713=-0.344717$.

The lower endpoint uses the same identities with Cauchy-Schwarz and a killed-walk bound $\gamma<7$ for the scalar determinant.

**2.5 What is new in row 2425 relative to row 2389 (my reading).** Row 2389 had the expansion, the limits, $|R_Y|\le\rho$ and $J_\parallel\in[-27/100,-919/4050]$, and left $J_\perp$ open. Row 2425 claims the bound on the two charged colours (and a narrower neutral interval). So the new content is (U2)-(U8); (U1) and the reduction are imported.

**2.6 Plan of this check.** (a) Compute $J_\parallel$ and $J_\perp$ from the primary definition by my own code: exact quaternion words, tree slice, exact minimizing lift $a=CQ^*b$, finite $p$, automatic differentiation of the local energy terms instead of vertex tables (form (1.4)). (b) With the same code, test the analytic identities (U3), (U4), (U6), (U7) numerically and locate the certified rationals ($T$, $c_L$, $i_*$, the ghost bound) against float values of the integrals they bound. (c) Read the load-bearing written arguments line by line. Floats are guides: they can refute an identity or an interval, never certify one.

- 2026-12-11T00:30Z. Own code written (`ym4d-cmtew-block-check-fable/blk.py`, `bloch.py`, `oneloop.py`). Control 1 passed; first one-loop values on file in section 3. Numeric lock held (holder fable-2428-blockcheck), memory free 80 percent at start.

## 3. Independent computation of $J$ from the primary definition (floats, a guide)

**3.1 Method (this lane's own data path).** Files: `ym4d-cmtew-block-check-fable/blk.py` (geometry, ordered tree, quaternion words, the seven-path polar mean), `bloch.py` (Bloch assembly), `oneloop.py` (the integral). Each local energy term (a plaquette word $1-\operatorname{Re}U_1U_2U_3^{-1}U_4^{-1}$, a pin $1-\langle A_e,V_e\rangle/|A_e|$ with its 33 link slots) is a `torch` function of left-translated link variables $U_\ell=\exp(X_\ell)\exp(A_\ell T)$. The Hessian in $X$ at $X=0$ and its first and second derivatives along the background are taken by automatic differentiation. No hand vertex table, no expansion of the polar square root, no Haar term enters: the Haar measure is invariant under the left translation (section 1.5). The background is the exact minimizing lift on the tree slice, $A=t\,CQ^*b$, tree links at the identity, with $Q^*$ read from the mixed second derivative of the pin. Then
$$
 H_1(p)=\tfrac12\big\langle\operatorname{tr}C(k)\ddot K\big\rangle_k-\tfrac12\big\langle\operatorname{tr}C(k)\dot K^\dagger C(k+pe_1)\dot K\big\rangle_k ,
$$
on a uniform $L^4$ grid of loop momenta, all three colours, and $J(p)=[H_1(p)-H_1(0)]/w(p)$ with both terms on the same grid. This is form (1.4), at finite $p$, before any Taylor expansion in $p$.

**3.2 Control 1 (CHECKED, this lane; pass criteria written in `t01_tree.py` before the run).** 244 free link types. $K(k)$ Hermitian, eigenvalues in $[0.023,14.7]$ at sampled real $k$ (the submission uses $K\preceq19$, $\|C\|<260$: consistent). Tree return $H_{\rm tree}(\pi)=0.7449661572517138$ against the exact $17500/23491=0.7449661572517134$ (submission L62). $H_{\rm tree}(0)=1.6\cdot10^{-14}$, $H_{\rm tree}(p)/w(p)=0.99725$ at $p=0.05$, tending to one. $\|a(0)\|^2=27.000000$ (submission L75). The local neutral Hessians equal the abelian parameter Hessians to machine precision. So the geometry, the tree, the weights and the pin linearization agree with the submission's exact controls.

**3.3 First values (floats; `logs/oneloop_L468.log`).** Columns: grid size $L$, $p$, then $J_\parallel(p)$, $J_\perp(p)$, $J(p)$.

| $L$ | $p$ | $J_\parallel(p)$ | $J_\perp(p)$ | $J(p)$ |
|---:|---:|---:|---:|---:|
| 4 | 0.1 | -0.244050 | -1.192979 | -1.437029 |
| 6 | 0.1 | -0.244047 | -1.278885 | -1.522931 |
| 8 | 0.4 | -0.209855 | -1.040925 | -1.250780 |
| 8 | 0.2 | -0.236268 | -1.233181 | -1.469449 |
| 8 | 0.1 | -0.244046 | -1.292164 | -1.536210 |

Richardson in $p^2$ at $L=8$: $J_\parallel\approx-0.24674$, $J_\perp\approx-1.313$. The neutral value sits inside the submission's $[-0.246864,-0.246671]$. The charged value still moves with $L$; finer grids are running. The mixed neutral-charged blocks of both vertices are zero and the neutral first vertex is zero, as symmetry requires. Reading so far: $J\approx-1.56$, inside the claimed $[-24.96,-0.3447]$, and about $1.2$ below its upper endpoint.

- 2026-12-11T00:38Z. Second code layer (`sys2.py`, `integ.py`, `t02_nodes.py`, `t03_Jtree.py`) reproduces the submission's exact node values and its 16-corner mean; section 4.1 and 4.2. Background runs of `oneloop.py` at L = 12, 16 still going.

## 4. Tests of the submission's intermediate objects against direct quaternion differentiation

Second code layer, `sys2.py`: the submission's conventions (midpoint coordinates $U=e^{AT/2}e^{X}e^{AT/2}$, smooth matched family $A_{v,2}=t\,e^{ipv_1/3}/3$ on every fine direction-2 link with each pin centred at the polar image of the background, Bloch basis rephased by link midpoints). Every local tensor (second derivative in the fluctuation, first and second derivative in the background, for the plaquette word, the 33-slot matched pin, the covariant divergence and the ghost link) is produced by `torch` automatic differentiation of the exact quaternion expression. Nothing is copied from the submission's integer word tables or from its archive.

**4.1 Exact node values (CHECKED, this lane; criteria in `t02_nodes.py` before the run).** The submission states two Lean-checked exact values of the full subtracted two-colour integrand $g(k)=-[v^2]\operatorname{tr}\{C(k)U-C(k)V_-C(k+pe_1)V_+\}$ on the 244-dimensional tree slice (L355, L439). My values:

| node | this lane (float) | submission (exact rational) | difference |
|---|---:|---:|---:|
| $k=0$ | $-7.177933846495577$ | $-331132668517/46132031250=-7.1779338464963$ | $7\cdot10^{-13}$ |
| $k=(0,0,0,\pi)$ | $4.01531727288544$ | $1685788215200511388769/419839355306791875000=4.015317272885589$ | $1.5\cdot10^{-13}$ |

The basis-independent first piece $-\operatorname{tr}(CU_2)$ at $k=0$ is $-5.01355281$ here and $-91372/18225=-5.01355281$ there. At two random $k$ the closed-square form (L359-L366) equals the numerical second $p$-derivative of the finite-$p$ trace to $10^{-7}$. So the submission's word tables, phases, pin-length curvature and the closed-square algebra agree with direct differentiation of the quaternion words at these nodes, to 12 digits. This is the "direct quaternion differentiation against vertex tables" comparison of the brief; it covers both charged colours, the matched pins, the constant-probe square (it is inside $g$) and the tree gauge. Note $\operatorname{tr}\{CU-CV_-CV_+\}$ at $p=0$ is not zero pointwise ($-2.63$ and $-1.77$ at the two random $k$): the constant-mode cancellation is an integrated Ward identity, as the submission says.

**4.2 The zone average of $g$ (CHECKED, floats; `t03_Jtree.py`).** $g$ is invariant under each reflection $k_j\to-k_j$ to $10^{-14}$. Uniform $L^4$ grids:

| $L$ | $-\langle\operatorname{tr}CU_2\rangle$ | sum $=J_\perp$ estimate |
|---:|---:|---:|
| 2 | $-3.82510838$ | $-1.3728320718$ |
| 4 | $-3.75910581$ | $-1.3081548$ |
| 6 | $-3.75751461$ | $-1.3142440$ |
| 8 | $-3.75741880$ | $-1.3156452$ |
| 12 | $-3.75740949$ | $-1.3160674$ |

The $L=2$ row is the submission's 16-corner mean: it states $S_2\in[-1372833,-1372832]/10^6$ and first piece in $[-3825109,-3825108]/10^6$ (L791-L796). Both agree. The sequence converges to about $-1.316$, and the finite-$p$ exact-lift computation of section 3 (a different background family, a different coordinate chart, no Taylor expansion in $p$) gives $-1.313$ at $L=8$. So the claim (U3) that the $p^2$ coefficient of the matched smooth family equals the subtracted response of the true minimizing lift is supported numerically. The mixed-vertex average $-3.7574$ lies in the submission's two-sided price $J_U\in[-4.351051,-3.672289]$ (L696).

- 2026-12-11T00:42Z. Elliptic and ghost systems built (`t04_ell.py`, `t05_pieces.py`). The two raw spin contractions and $c_L$ are reproduced exactly; $t(A_{\rm src})$ approaches $T$; sections 4.3-4.5. Finer grids running.

**4.3 The elliptic Hessian and the ghost (CHECKED, floats; `t04_ell.py`, criteria written first).** $K'=H+GG^*$ on all 324 links per cell, with the squared covariant divergence at the 80 nonroot sites; ghost $G^*G$ on the nonroot sites. Smallest eigenvalue of $K'(k)$ on 44 sampled real $k$: $0.08522$, at $k=0$, above $1/14=0.07143$ (submission L751). It equals the smallest eigenvalue of $G^*G$ at $k=0$, as it must ($K'G\varphi=GG^*G\varphi$). Closed-square forms of both systems equal the numerical second $p$-derivative. Zone averages:

| $L$ | $J_{\rm ell}=\langle g'\rangle$ | $J_{\rm ghost}=-2\langle g_{\rm gh}\rangle$ | sum | tree $J_\perp$ (4.2) |
|---:|---:|---:|---:|---:|
| 4 | $-1.369454$ | $-0.040137$ | $-1.409591$ | $-1.308155$ |
| 6 | $-1.284227$ | $-0.039232$ | $-1.323459$ | $-1.314244$ |
| 8 | $-1.278075$ | $-0.038707$ | $-1.316781$ | $-1.315645$ |

The two columns approach each other (difference $0.101$, $0.0092$, $0.0011$): the determinant identity (U4) is supported. $J_{\rm ghost}\approx-0.039$ is negative and inside $[-\gamma,-77/20736]=[-6.03,-0.0037]$ (U5).

**4.4 Exact raw contractions (CHECKED, this lane).** With my own $K'$ and $D_0=V_1+K'_{,12}$ (built by differentiation, not from the word tables):

| quantity | this lane | submission (L829-L834) |
|---|---:|---:|
| $\langle\|D_0\|_F^2\rangle$ | $7.9346083872$ | $1301474140704/405000^2=7.9346083872$ |
| $\langle\operatorname{tr}K'D_0^*K'D_0\rangle$ | $333.7202509117$ | $85528850243413063680/(1250\cdot405000)^2=333.7202509117$ |
| $c_L=\lambda^2(\cdot)-2\lambda(\cdot)$, $\lambda=3/128$ | $-0.1886167592$ | $-318290781191359/1687500000000000=-0.1886167592$ |

These are finite Parseval sums, so the grid value is exact once $L\ge4$. $D_0$ is skew-Hermitian and $V_0=\mp2iK'_{,2}$ pointwise to machine precision (L521). So the submission's full-link words for $K'$ and $D_0$, including the divergence rows, agree with direct differentiation to 11 digits.

**4.5 The pieces of the upper test (CHECKED, floats; `t05_pieces.py`).** Zone averages on $L^4$ grids. $t(\cdot)=\operatorname{Re}\langle\operatorname{tr}C'\,\cdot\rangle$.

| $L$ | $t(A_0')$ | $I'$ | $\|H_s\|^2$ | $\|Z+D'\|^2$ | $t(A_{\rm src})$ | $\|Z+D'-\mathcal T\|^2$ | $\tfrac14q'(F)$ | $\tfrac14\|C'F\|^2$ | identity residual |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | $-0.605042$ | $0.359521$ | $0.154966$ | $0.871864$ | $-0.603611$ | $0.684678$ | $0.457906$ | $0.473980$ | $-9.7\cdot10^{-2}$ |
| 8 | $-0.604152$ | $0.280544$ | $0.179559$ | $0.773146$ | $-0.602708$ | $0.585973$ | $0.378417$ | $0.391574$ | $-1.8\cdot10^{-3}$ |

"Identity residual" is $\langle g'\rangle-[t(A_0')+I'-\|H_s\|^2-\|Z+D'\|^2]$; the same number comes out for the completed form $t(A_{\rm src})+c_L+I'-\|H_s\|^2-\|Z+D'-\mathcal T\|^2$. Both identities use integrations by parts in $k$, so they hold for the integral and not for a coarse grid; the residual falls by a factor 55 from $L=4$ to $L=8$. The certified trace centre is $T=-0.6024918$ with error $0.00154$; my grid values $-0.603611$, $-0.602708$ approach it (finer grids in section 4.6). The certified quadratic price $i_*=0.695236$ is above $\tfrac14\|C'F\|^2\approx0.39$.

- 2026-12-11T00:48Z. Grids at L = 12 done for both code layers; controls 6 (fibrewise determinant identity, Ward identity, eigenvalue scan) done; section 4.6. Archive extracted to a private scratch folder (SHA-256 matches the note); endpoint theorems read.

**4.6 Finer grids and three more controls (CHECKED, floats; `logs/t05_L12_16.log`, `logs/oneloop_L12.log`, `t06_ident.py`).**

- $L=12$, elliptic system: $\langle g'\rangle=J_{\rm ell}=-1.277572$; $t(A_0')=-0.604146$; $I'=0.279605$; $\|H_s\|^2=0.180811$; $\|Z+D'\|^2=0.772168$; $t(A_{\rm src})=-0.602702$; $\|Z+D'-\mathcal T\|^2=0.584995$; $\tfrac14q'(F)=0.377474$; $\tfrac14\|C'F\|^2=0.390591$; $\|C'\|^2_{L^2,F}=14.3045$; $\|D'\|^2=0.764840$; $J_E'=0.000471$; $\|Z\|^2=0.017052$.
- Identity residuals (both forms of (U6)/(U7)): $-9.7\cdot10^{-2}$, $-1.8\cdot10^{-3}$, $-5.1\cdot10^{-5}$ at $L=4,8,12$. The auxiliary identity $3\|H_s\|^2=J_E'+2I'-\|Z\|^2$: residual $-6.5\cdot10^{-5}$ at $L=12$. So the integrated identities hold in the limit.
- $t(A_{\rm src})$: $-0.603611$, $-0.602708$, $-0.602702$ at $L=4,8,12$. Converged value $-0.60270$. The certificate says $T=-0.6024918$ with $|t(A_{\rm src})-T|\le0.00154$. The observed difference is $2.1\cdot10^{-4}$: **the certified signed trace centre is confirmed by zone quadrature of my own source operator.**
- Every inequality of the upper chain holds with room: $J_{\rm ell}=-1.2776\le t(A_{\rm src})+c_L+I'=-0.5117\le t+c_L+\tfrac14q'(F)=-0.4138\le t+c_L+\tfrac14\|C'F\|^2=-0.4007\le$ certified $-0.0943$. The room in the last step is the trial's residual price ($\sqrt N+14\sqrt{E_F}=1.6676$ against $\|C'F\|=1.2500$).
- Every norm in the lower chain is below its certified price: $\|C'\|=3.782\le4.7188$; $\|D'\|=0.8746\le s_D=2.3808$; $\|E'\|=0.0217\le s_E=0.7345$; $\|Z\|=0.1306\le s_Z=1.3892$; $\|\mathcal T\|=0.428156\le s_T=0.428157$.
- Finite-$p$ exact-lift layer at $L=12$: $J_\parallel(p)=-0.209855,-0.236267,-0.244046$ and $J_\perp(p)=-1.040998,-1.235085,-1.294837$ at $p=0.4,0.2,0.1$. Richardson in $p^2$: $J_\parallel=-0.246744$, $J_\perp=-1.31575$. The matched Taylor layer gives $J_\perp=-1.31607$ at the same $L$.
- Control 6a: at zero background, $\log\det K_{\rm tree}(k)=\log\det K'(k)-2\log\det(G^*G)(k)$ at five real $k$, to $10^{-12}$ (values near $327=647-2\cdot160$). This is the algebra of (U4), fibre by fibre.
- Control 6b: the zone average of $\operatorname{tr}\{CU-CV^\dagger CV\}$ at $p=0$ is $1.59,\,0.056,\,0.0045,\,0.0005$ at $L=2,4,6,8$ (tree; same decay for the elliptic and ghost systems). So the constant-mode square cancels against the constant-mode tadpole in the bulk, as an integrated Ward identity. The $L=2$ value $1.594990$ is also what my first code layer gives ($H_c(0)$ in `oneloop.py`), in a different chart and gauge.
- Control 6c: smallest eigenvalue of $K'(k)$ on the $12^4$ reflection grid plus 3000 random $k$: $0.0852175$, attained at $k=0$. The certified bound is $1/14=0.0714$.

**4.7 What the kernel statements are (CHECKED by reading `EBridge.lean` and `write_elltrial.py` in the embedded archive).** `EllipticTotal2425.top` is defined as `t+14*cross+(sq (sn+14*se))/4+cost-77/20736-246671/1000000` and `upper`, `fullEnclosure`, `transfer` are Boolean rational comparisons proved by `decide`. The summands `t`, `sn`, `se`, `cross` are tied to integer lists by sum identities. So the kernel checked arithmetic on integer stencils and trial columns. That these integers are the Hessian words of the Wilson and polar terms, and that `top` bounds $J$, is the written analysis (U1)-(U8). Sections 4.1-4.6 test exactly that link from outside.

- 2026-12-11T00:50Z. Toy test of the imported step (U1) done (`t07_toy.py`, `logs/t07_toy.log`); section 4.8.

**4.8 Toy test of the imported step (U1): Haar, contact and connected terms (CHECKED, this lane; criteria in `t07_toy.py` before the run).** Row 2425 inherits from row 2389 the statement that $J$, defined through the covariance formula (2a) with its Haar term, is the second variation of $\tfrac12\log\det K(t)$. My lattice code uses the determinant form only. To test the bookkeeping between the two forms on a case where the exact answer is computable, take two SU(2) links with normalized Haar measure, $E_t=q(U_1)+q(U_2)+q(M^{-1}e^{tT})$, $M$ the polar mean of the noncommuting words $U_1U_2$ (weight $13/25$) and $U_2U_1$ (weight $12/25$), score $\xi=\langle T,\operatorname{Im}M\rangle$. With $H(Y)=Y\,\mathbb E\operatorname{Re}M-Y^2\operatorname{Var}\xi=Yh_0+h_1+O(1/Y)$:

| evaluation of $h_1$ | value |
|---|---:|
| (a) brute-force 6-dimensional quadrature of the exact Haar integral, $Y=4000,8000$, Richardson | $-0.18554070$ |
| (b) row 2389 (2a): $-\tfrac12\langle|QX|^2\rangle-B$, jets $P,V,E_3,E_4$ in the fixed chart, Haar term $-\tfrac13\sum|X|^2$, connected covariance | $-0.18554074074$ |
| (c) determinant form (1.4), left-translated chart at the minimizer, no Haar term | $-0.18554074075$ |

(b) and (c) agree to $1.2\cdot10^{-11}$, and (a) tends to them at rate $1/Y$. The Haar summand of $B$ alone is $-0.148$, so it is neither negligible nor double counted: it is required in the fixed chart and absent in the translated chart, as the submission says at L288 ("Adding that summand again would count it twice"). This is a toy, with no gauge directions and no volume limit; it tests the generic expansion only. On the lattice, gauge fixing and the limits are row 2389's part.

- 2026-12-11T00:53Z. Control 8 done: the submission's integer full-link stencils equal my operators to machine precision (`t08_stencils.py`, `logs/t08_stencils.log`); section 4.9. Next: my own trial columns for an independent float rebuild of the two prices.

**4.9 The certificate's input stencils, entry by entry (CHECKED, this lane; criterion in `t08_stencils.py` before the run).** The finite part of the upper bound is arithmetic on four integer Laurent stencils of the elliptic system: $K'$, $F=K'_{,11}+K'_{,22}$, the affine source $A=\operatorname{Herm}(-U_2+4i\partial_2V_2+K'_{,1122})-2\lambda(G_2D_0G_1-G_1D_0G_2)$, and $D_0$ (for $c_L$). I generated the submission's stencils from its own archive modules (`words.py`, `feynman.py`: the integer word table of faces, pins and divergence marks; the eight conversion formulas of `fey_patch.geos` and the combination of `fey_support.matrices`, copied into my script so that no other archive code runs). I compared them, as Bloch matrices in the midpoint basis at three random real $k$, with the same operators from `sys2.py`:

| operator | $\max|\text{mine}-\text{theirs}|$ | scale |
|---|---:|---:|
| $K'$ | $9\cdot10^{-16}$ | 8.27 |
| $G_1,G_2$ | $2\cdot10^{-16}$ | 0.33 |
| $F$ | $1\cdot10^{-16}$ | 0.14 |
| $K'_{,12}$ | $2\cdot10^{-17}$ | 0.036 |
| $D_0$ | $6\cdot10^{-17}$ | 0.11 |
| $-U_2$ | $2\cdot10^{-16}$ | 0.025 |
| $4i\partial_2V_2+K'_{,1122}$ | $1\cdot10^{-17}$ | 0.016 |
| $A$ | $2\cdot10^{-16}$ | 0.025 |

All 324 link types, all displacements. Two trigonometric polynomial matrices that agree at random points to 16 digits are the same stencil. So the integer inputs of the elliptic certificate are the Hessian words of the actual Wilson, polar-pin and divergence terms, with the right phases, pin-length curvature and second-order jets. The submission's ordering of link types is the one I use (residues lexicographic, then axis), checked by an assertion. What this does not cover: the Lean files re-derive these stencils from "raw words" and compare; I did not replay that, I compared the generator's output.

- 2026-12-11T01:07Z. Control 9 done: independent float rebuild of the trace and quadratic prices with my own trial columns (`t09_trial.py`, logs `t09_trial_R3.log`, `t09_trial_R5.log`, `t09_trial_R5_lsq.log`); section 4.10. Grid L = 16 for the elliptic pieces done.

**4.10 Independent rebuild of the decisive enclosure (CHECKED, floats; criteria in `t09_trial.py` before the run).** Nothing from the archive is used here. Operators: `sys2.py`. Real-space stencils of $K'$ (9 cell shifts), $F$, $D_0$ (11 shifts) and the affine source $A$ (129 nonzero shifts, range $|z|_1\le3$) are formed from my own entries; the real-space $A$ equals the Bloch formula of section 4.5 at a random $k$ to $10^{-17}$. Orbits of the 324 link types under the 32 signed isometries are computed by my own union-find: 40 orbits with the representatives and sizes `0:16 1:16 2:32 4:16 ... 268:1`, identical to the submission's list (L821-L826). Trial columns: for each representative $j$ and each source $X\in\{I,F,A\}$, the patch-supported $a$ ($|x|_1\le5$, 681 cells, 220,644 unknowns) that minimizes the whole-lattice residual $\|X_j-K'a\|$ (LSQR). Residuals are evaluated on the patch and on the shell $|x|_1=6$, which is everything since $K'$ couples nearest cells only.

| quantity | own trial (float) | submission (Lean-checked rational) |
|---|---:|---:|
| $T$ | $-0.602490226$ | $-0.602491756$ |
| $N=\sum\|a_F\|^2$ | $1.454140022$ | $1.454250330$ |
| $N_I=\sum\|a_I\|^2$ | $13.795412574$ | $13.795902973$ |
| $E_F$ | $1.085465\cdot10^{-3}$ | $1.087516\cdot10^{-3}$ |
| $E_I$ | $5.145406\cdot10^{-3}$ | $5.147746\cdot10^{-3}$ |
| $E_A$ | $1.742\cdot10^{-6}$ | $2.333\cdot10^{-6}$ |

Mine is the least-squares optimum on that patch, theirs an integer-rounded proposal, so each of their residuals must be at least mine. It is, by 0.2 percent, 0.05 percent and 34 percent. A wrong stencil entry or a wrong multiplicity on their side would not produce residuals sitting just above the true optimum. Resulting float prices:

- trace: $\operatorname{Re}\langle\operatorname{tr}C'A\rangle\in[-0.603816,-0.601165]$ (half-width $14\sqrt{E_AE_I}=1.33\cdot10^{-3}$). It contains my zone-quadrature value $-0.602702$ (section 4.6) and sits inside the certified window $[-0.604032,-0.600952]$.
- quadratic: $\tfrac14\|C'F\|^2\le\tfrac14(\sqrt N+14\sqrt{E_F})^2=0.694828$ (certified $0.695236$; quadrature $0.390570$).
- upper endpoints: $J_{\rm ell}\le-0.094954$, $J_\perp\le-0.098667$, $J\le-0.345338$ with the certified neutral upper value $-0.246671$ (my own neutral value is $-0.246744$).

So the decisive signed enclosure $J\le-344717/10^6$ is rebuilt, at float precision, from a different derivation of the operators (quaternion differentiation), a different trial (exact least squares instead of the integer iteration) and different arithmetic (numpy instead of the Lean kernel). With a Galerkin trial on the same patch the prices are weaker ($J\le-0.045$), and at radius 3 the test is inconclusive ($J\le1.9$): the patch radius 5 and the residual-minimizing trial are both needed for the certified margin. A float rebuild is a guide, not a proof step; the proof step is the kernel replay, which I did not rerun.
