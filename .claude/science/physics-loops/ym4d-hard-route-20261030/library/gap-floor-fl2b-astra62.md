## Repo search

**CITED.** Lane revision `fb5dc325e`. I searched Markdown and TeX on `origin/main` (`8b11ae2bb95e`), `pr/10114` (`f76f6c649cff`), `pr/10133` (`89faef229ff6`), `pr/10134` (`1e70c7211a2c`) and `pr/10141` (`c73ad7b177d9`). Terms included the FLOOR row names, “bare straight block”, “straight-block coefficient”, “15/256”, “first nonlinear coefficient”, “plaquette tadpole”, “bounded finite parts” and “charged determinant sign”. The broad fraction search reached its cap on unrelated results. The first nonlinear coefficient in `docs/GAUGE_VACUUM_PLAQUETTE_MIXED_CUMULANT_AUDIT_NOTE.md` is a strong-coupling plaquette reduction. Its Corollary 2 forces $\beta_{\rm eff}=\beta+\beta^5/26244+O(\beta^6)$ under the stated matching law. The target-specific prior file is absent. Registry R12 asks for a carry from coupling at least 2 to the release floor. It assigns no straight-block coefficient. [Prior search, §12](prior/repo-search-2026-11-08.md) · [Registry, R12](open-registry.md)

The `ym4d-proof/` paths below start at `.claude/science/toe-ruleset-20261021/agents/`. The density-forest paths start at `.claude/science/physics-loops/`.

| Source | Exact result used or compared |
|---|---|
| Main, `research/ym4d/library/in1.md`, 373–387. PR 10141, `research/ym4d/library/fp1.md`, 142–168 | IN1 bounds the drift on a formed segment from below by $\lambda_\sharp(j-i)-c_5$. FP1 puts the flat averaged-fibre energy between $\lVert da\rVert^2$ and $256\lVert da\rVert^2$. Neither evaluates this one-loop trace. |
| PR 10114, `ym4d-proof/REVIEW_UNIFORM_ONE_LOOP_COUPLING_ASTRA.md`, 39–45, 278–295, also located on PR 10133 | For the paired contour mean at odd side, $B_n=\beta_0 n\log L+a_n-a_0$ with bounded finite parts. This permits a finite change at the first step. |
| PR 10114, `ym4d-proof/DETERMINANT_SIGN_ASTRA.md`, 43–73, and `CHARGED_DETERMINANT_SIGN_ASTRA.md`, 3–21, 538–572 | The quadratic fluctuation determinant at the saddle contributes at order one. For the normalized mean of $24L^4$ paths the authors give $b_N=N^2 C_L-B_L$ and propose $b_N\le -N^2$ for sufficiently small penalty. The companion source-zero remainder note, `BARE_COUPLING_REMAINDER_ASTRA.md` lines 1–17 and 44–53, obtains an infrared marginal error of order $1/u$ for its own original cut. Its link normalizer depends on the fine field. The single path here has a constant normalizer. The companion check in `gates/charged-sign-b1979a0173.md` reports a partial check. |
| Main, `su2-gauge-aligned-response-20261108/parts/` files `zero-shift-marked-density-forest.md` 1–32, `full-connected-four-response.md` 1–41 and `marginal-connected-density-expansion.md` 1–36 | The first gives a fixed-reference density expansion under a decomposition $C=P+E$ with positive finite-range $P$. The second applies a compact fixed-reference expansion to two hidden levels at odd $L\ge3$ with paired words and their radial normalizers. The third integrates the seven marked edges of two terminal plaquettes. I use the idea of leaving the compact law at its true real argument. The bounds (13)–(16) below pay the full straight-path cell loss in each Gaussian marginal. |
| [Row 1754, (5), (8a)–(8b)](gap-floor-fl1-astra62.md) and [row 1766, (6)–(11)](gap-floor-fl2-astra62.md) | At fixed stiffness $\alpha>0$ these give the free propagator, an absolutely convergent Wick sum for the ordered Wilson coefficient and $J_{\rm U(1)}=-\bar g/8$. Row 1766 encloses $\bar g$ in $[15/32,1/2]$. It also gives the circle bound $\limsup Y_\beta(q)\le y-y/(1+48y)$ at finite coupling. Its proof about a full real $C^2$ ball already answers that different question. Row 1769 is assigned to check row 1766. |

The method search included “fixed-reference”, “density forest” and “connected density”. A further five-ref search for “independent covariance entries”, “off-diagonal covariance variables”, “marked Gaussian density”, “per-cell coercivity” and “cellwise coercivity” returned no match.

Ethan Sussman and Levent Alpoge, with Claude and Codex, use Tadeusz Bałaban's method. Their QC3 averages transport logarithms (outline 7972–7987). RF10 asks for a lattice calculation and bounds the accumulated finite parts (20348–20363). RF23 needs a formed prefix and separate analytic closure (20760–20779). CA-I 4136–4162, 4186–4207 cites the small-field induction of CMP 109 and 116 on its own class. CA-II 27042–27118 gives a conditional cumulative law and expressly leaves individual signs open. I use the on-disk texts at the supplied revision `31a47c543775`. [Outline index](sa-index/README.md) · [Open obligations](sa-index/obligations.md) · [Bałaban quotations, §3](lit-balaban.md)

## Bare Wilson result

The block has a parameter $\alpha=a/y$. Equations (2) and (8), and the rational series following (9), give the exact coefficients at fixed $\alpha$. Negative entries below are corrections to the output coupling. Each pair of decimal endpoints is rational.

| Pin | SU(2) output correction | U(1) output correction |
|---|---:|---:|
| $a=y$ | $[-0.3545983,-0.3544679]$ | $[-0.06145251266930,-0.06145251266929]$ |
| $a=2y$ | $[-0.3373590,-0.3257469]$ | $[-0.06085692413716,-0.06085692413715]$ |

**ARGUED for the numerical enclosures.** The two SU(2) intervals are disjoint, and each excludes row 1754's continuum guess. The finite arithmetic awaits a Lean kernel check. **PROVED by hand in this note.** The U(1) correction is negative for every $\alpha>0$. For both groups the finite-coupling error at the bare input obeys $|y'-y-J|\le\alpha^2 C_*/(32y)$ uniformly in volume. Equation (17) gives the constant, and (18) gives a sufficient bare threshold. Repeating the step requires bounds on the full output action.

## Plan recorded at the start

1. Read the FLOOR ladder, the owner rules, the registry and the two source rows. Check who owns the coefficient and record prior results.
2. Identify the exact straight block, conditional measure, Taylor coefficient and order of limits. Trace each to its source.
3. Try to evaluate the bare Wilson coefficient for SU(2) and U(1). Use rational arithmetic for all bounds on lattice sums. Track what would still need a Lean kernel check.
4. Test the first interacting error estimate for uniformity in the volume. State what the next scale needs and update the ladder.

## The straight path and the circle coefficient

Use unit quaternions, or unit complex numbers on the circle. Write $s(u)=1-\operatorname{Re}u$. On a coarse torus with $N_c$ sites take twice each period on the fine torus. The loss divided by $\beta=4y$ is
$$
 S(U,V)=\sum_p s(U_p)+\alpha\sum_{c}s(V_c^*W_c),\qquad
 W_{(x,\mu)}=U_{(2x,\mu)}U_{(2x+e_\mu,\mu)},\qquad \alpha>0 .
$$
For clarity, $H$ denotes the Cartan Hessian of $-\log\int e^{-\beta S(U,V)}\,dU$ at $V=1$. For parallel direction-2 links set $D(q)=\sum_z H_{(0,2),(z,2)}\cos(qz_1)$, $w=4\sin^2(q/2)$ and $Y(q)=[D(q)-D(0)]/(4w)$. This is row 1754's readout. Take the order-one term at a fixed torus and a fixed nonzero axial momentum first. Its bulk and low-momentum limit defines $J$. At fixed $\beta$, the bulk and low-momentum limit of the full $Y(q)$ defines $y'$. A negative correction means the output coupling decreases.

**PROVED by hand, using row 1766 (10)–(11).** There is an exact four-variable scalar integral for the circle value at every $\alpha>0$. Let $p$ be uniform on $[-\pi,\pi]^4$, $w_i=4\sin^2(p_i/2)$ and $W=\sum_i w_i$. At $p\ne0$ set
$$
 c_i=\cos(p_i/2),\quad
 s_i=2^{-4}\sum_{\epsilon\in\{-1,1\}^4}
 \frac{2(1+\epsilon_i c_i)}{8-2\sum_j\epsilon_j c_j},\qquad
 t_i=(1+\alpha s_i)^{-1},\qquad
 T=\sum_i t_i-\frac{\sum_i w_i t_i^2}{\sum_i w_i t_i}.
 \tag{1}
$$
Set $T(0)=0$. Then
$$
 \boxed{-J_{\rm U(1)}(\alpha)=\frac{45+\mathbb E_p T}{768}.}
 \tag{2}
$$
This value depends strictly on the pin. For the choice $a=y$, hence $\alpha=1$, a rational enclosure is
$$
 \boxed{\frac{263}{4352}\ \le -J_{\rm U(1)}(1)\le\frac{79}{1280}.}
 \tag{3}
$$

Here is the reduction. On the rooted forest slice let $D$ be the fine curl, $Q$ the straight sum and $C=(D^*D+\alpha Q^*Q)^{-1}$. The coarse tree Hessian is $h=\alpha I-\alpha^2QCQ^*$. Row 1766 gives $-J_{\rm U(1)}=\bar g/8$, with $\bar g$ the mean diagonal of $DCD^*$ on the 96 fine plaquettes per cell. The identity $\operatorname{Tr}(C C^{-1})=49N_c$ thus gives
$$
 96N_c\bar g_\Lambda=45N_c+\operatorname{Tr}(h/\alpha).
$$
The average over orientations agrees with the axial value in the bulk by cubic symmetry.

Let $d_i=e^{ip_i}-1$ and $P$ be the projection orthogonal to $d$ at $p\ne0$. Telescoping gives $Q\nabla=\nabla_c r$, with $r$ restriction to coarse roots. Hence $Q^*b$ is fine transverse for $b\perp d$. On this subspace the free fine inverse is $1/(8-2\sum_j\epsilon_j c_j)$ at each of the 16 aliases. The straight multiplier is $1+e^{ik_i}$ at $k=p/2+\pi m$, of modulus squared $2(1+\epsilon_i c_i)$. The unitary volume factor is $1/16$. In the minimization of $\lVert DA\rVert^2+\alpha\lVert b-QA\rVert^2$, the pin force $j=\alpha(b-QA)$ is transverse. Solving the fine equation and projecting the pin equation gives $(P(I+\alpha\operatorname{diag}s_i)P)j=\alpha Pb$ on $d^\perp$. Gradients cost zero. A constant coarse field has a constant fine lift at zero cost. Thus the trace of $h(p)/\alpha$ is $T$ in (1). In fact, for $A=I+\alpha\operatorname{diag}s_i$ the inverse on $d^\perp$, extended by zero, is $A^{-1}-A^{-1}d(d^*A^{-1}d)^{-1}d^*A^{-1}$. Multiplication by $PAP$ verifies this formula. The bounded symbol is continuous off the origin, so torus averages tend to (2).

Each denominator in (1) is at least $W/4$, since $4\sin^2(k_j/2)\ge\sin^2(p_j/2)$ at either alias. The average numerator is 2. In the other direction weighted Cauchy–Schwarz gives $s_i\ge 4/(16-4c_i^2)\ge1/4$ because the mean of numerator times denominator is $16-4c_i^2$. Compress to the three-dimensional transverse space to get
$$
 \frac{3W}{W+8\alpha}\le T\le\frac{3}{1+\alpha/4}.
$$
Independence of the angles gives $\mathbb E W=8$ and $\mathbb E W^2=72$. Cauchy–Schwarz gives $\mathbb E[W/(W+8\alpha)]\ge64/(72+64\alpha)$. The bounds in (3) follow from the more general interval
$$
 \frac{15+8/(9+8\alpha)}{256}
 \ \le -J_{\rm U(1)}(\alpha)\le
 \frac{15+4/(4+\alpha)}{256}.
 \tag{4}
$$
Every transverse eigenvalue of $P\operatorname{diag}(s_i)P$ is positive. Thus $T$ decreases strictly as $\alpha$ increases. Bounded convergence gives the limits $1/16$ and $15/256$ for the decrement at $\alpha\downarrow0$ and $\alpha\uparrow\infty$, respectively.

For arbitrary precision in (2), fold each angle and set $r_i=\tan(|p_i|/4)\in[0,1]$. Then $c_i=(1-r_i^2)/(1+r_i^2)$, $w_i=4(1-c_i^2)$. Integrate the rational function $T$ with weight $\prod_i(1+r_i^2)^{-1}$ and divide by the integral of that weight. This removes every trigonometric constant from the enclosure. Bisect the unit cube on a uniform dyadic mesh. On each box evaluate (1) and the weight by rational interval operations. Use $[0,3]$ for $T$ if a division interval contains zero, and intersect every other bound with $[0,3]$. Multiply by the box volume and add lower and upper endpoints separately. Divide the numerator interval by the positive denominator interval. The latter has lower endpoint at least $1/16$. These rational bounds converge for rational $\alpha>0$. Away from the origin all divisors have positive minima on compact sets. The absolute contribution of any omitted cube about the origin is at most three times its volume. This gives an exact value as a common limit with a stopping test on the returned width. Equations (3)–(4) need no computer evaluation.

There is a small numerical check of (2) that uses only scalar intervals. At the $N$-point mesh in each direction, sort the four nonnegative coordinate indices. If their multiplicities are $m_r$, the weight is $(4!/\prod m_r!)\,2^{\#\{\text{interior indices}\}}$, counting repeated interior indices. For $c_j=\cos(\pi j/N)$ use the rational phase construction below with $2N$ phases. Enclose it by its rounded value plus or minus $2^{-49}$, intersect with $[0,1]$, and use the exact values at $j=0,N/2$.

Use units $1/U$ with $U=2^{60}$. For each of the 16 aliases evaluate $(1+\epsilon_i c_i)/[8(8-2\sum_j\epsilon_j c_j)]$ with downward and upward integer division. Add the 16 lower and upper endpoints for $s_i$. Round $t_i,w_i$ outwards in the same units. Form bounds on $d=\sum w_i t_i$ and $n=\sum w_i t_i^2$ by multiplying their nonnegative endpoints. The lower bound on $T$ subtracts the upper bound on $n$ divided by the lower bound on $d$ from the lower sum of the $t_i$. Reverse the endpoints for the upper bound. Round outwards to $1/U$ and intersect with $[0,3]$. At the all-zero node use $T=0$. This calculation has a different propagator representation from the 49-link matrix check. The circle strip bounds below give its error from replacing the integral by the finite mesh.

**ARGUED from rational intervals, pending Lean.** Let $L,H$ below be the weighted sums of lower and upper integer endpoints for $UT$. The finite scalar mean lies in $[L,H]/(U N^4)$. All alias denominators outside the zero node, and the lower denominator for $n/d$ at those nodes, passed the strict positivity tests.

| $\alpha$ | Distinct sorted nodes | $L$ | $H$ |
|---:|---:|---:|---:|
| 1 | 367290 | 296123190118480948599088041 | 296123190118485204000577255 |
| 2 | 163185 | 99769104841496796336461203 | 99769104841498540827717509 |

Apply (2) with reversed endpoints and add the respective circle strip errors $2^{-64}$ and $2^{-54}$. This gives
$$
 J_{\rm U(1)}(1)\in[-0.06145251266930,\,-0.06145251266929],\qquad
 J_{\rm U(1)}(2)\in[-0.06085692413716,\,-0.06085692413715].
$$
Each interval is contained in the corresponding result from the four pinned diagonals of the matrix inverse. The two evaluations share the trigonometric enclosure method. Their propagators, integrands and summation loops differ.

## A charged determinant for the actual straight pin

**PROVED by hand at one loop.** The neutral colour contributes $J_{\rm U(1)}(\alpha)$ to the output coupling. The other two colours give one complex determinant. The following matrices specify its integral. They use 49 fine link types per coarse cell and 16 aliases only for the external lift. In particular, the pin has no field-dependent Haar normalizer. The determinant method follows the soft-route bare determinant calculation cited above. The phases below are for the two-link straight block.

Use the increasing-coordinate tree on the 16 fine sites in each cell. Fix its 15 links to their prescribed background values. Successive changes of variables by internal site gauges preserve product Haar measure and every coarse endpoint. This choice of tree values is allowed for each background. In each of the four straight paths, the first fine link belongs to the tree. A pin therefore has a single free link. At coarse background zero put
$$
 K(k)=D(k)^*D(k)+\alpha E^*E,\qquad C(k)=K(k)^{-1}.
 \tag{5}
$$
Here $D$ sums the free edges with their boundary signs on each of the 96 oriented positive plaquettes per cell. $E$ picks the four free straight crossing links. A link in cell $x$ carries Bloch factor $e^{ik\cdot x}$. Row 1766 (6) bounds the spectrum away from zero at every $k$.

Use a coarse direction-2 field in the fixed Cartan colour $T$, of amplitude one and momentum $q e_1$. To first order the fine background at $z=2x+r$, $r\in\{0,1\}^4$, vanishes outside direction 2. Its direction-2 component is
$$
 a_2(z;q)=e^{iqx_1}\frac{h_\alpha(w)}8
  \sum_{m\in\{0,1\}^4:\,m_2=0}
  \frac{e^{i(qe_1/2+\pi m)\cdot r}}
       {4\sum_j\sin^2((qe_1/2+\pi m)_j/2)} .
 \tag{6}
$$
Here $w=4\sin^2(q/2)$ and $h_\alpha=(\alpha^{-1}+1/w+6/(32+w)+5/(96+w))^{-1}$. At zero set $a_2=1/2$. Indeed the transverse pin force is $h_\alpha b$. Its lift by $Q^*$ has multiplier $2/16$ on the indicated aliases and zero elsewhere. The fine inverse on each such component is the inverse scalar Laplacian. This solves the normal equations on all fine links. Use the resulting values on the tree. At each fixed torus the true saddle lies in the same circle as the real coarse profile, by uniqueness near the flat minimum and conjugation by that circle. Conjugation reversing $T$ gives oddness of its angles. Thus the quadratic background derivative of the fine angles vanishes. Two real profiles may be polarized to use the waves $q$ and $-q$. The centered Haar density in intrinsic fine fluctuations has its constant value at the saddle. The fixed-volume differentiated Laplace expansion gives one half the log determinant of the real intrinsic Hessian, up to a constant. This follows by the same saddle shift as row 1766 (11), with the integration coordinates translated in each free group factor.

For each plaquette in a cell, number its four oriented occurrences in boundary order. Let $s_i=\pm1$ be the orientation and $A_i=s_i a_{e_i}(q)$ the oriented angle at that occurrence, with the anchor cell at zero. Include the angles on tree links. Put
$$
 f=\sum_i A_i,\qquad m_i=\sum_{l<i}A_l+A_i/2,\qquad
 L_{ij}=2(m_j-m_i)-f\quad(i<j).
 \tag{7}
$$
For this paragraph $s_i$ is an orientation sign. To verify (7), insert each free fluctuation in the middle of its link, as $e^{Ta/2}e^X e^{Ta/2}$. Let $v=X^1+iX^2$ in the oriented plane orthogonal to $T$. Transport around the plaquette rotates $v_i$ by $e^{2i m_i}$. The quaternion product gives $u\cdot v\cos f+(u\times v)_T\sin f$ in the cross term of the loss. Thus the charged Hermitian Hessian has diagonal $\cos f$ and entry $s_i s_j e^{i L_{ij}}$ at $i,j$ for real background angles. Use the conjugate in the reverse entry. The neutral Hessian is $\cos f$ times the curl Gram matrix on that plaquette. The intrinsic Hessian of a pin on its one free link is $\alpha\cos(Qa-b)$ times the identity in all three colours. All formulas refer to the loss, which fixes the sign of the Hessian.

The following rule constructs three 49 by 49 matrices. Sum contributions from one cell. Keep only free occurrences as matrix indices. Write $d_i$ for the cell displacement of occurrence $i$. For input momentum $k$ and output $l$, multiply each entry $i,j$ by $e^{ik\cdot d_j-il\cdot d_i}$. The repeated contributions to any matrix entry add.

- $K$ at zero background uses the rows in (5).
- $V(k,q)$, with $l=k+q e_1$, has off-diagonal entry $i s_i s_j L_{ij}(q)$ for $i<j$. The reverse entry uses $-i s_i s_j L_{ij}(q)$ before its Bloch factor. Its diagonal and its pin terms vanish.
- $U(k,q)$, with $l=k$, has diagonal $-|f(q)|^2$ and symmetric off-diagonal $-s_i s_j |L_{ij}(q)|^2$. Each pin adds $-\alpha |(Qa-b)_c|^2$ on its free link. These are the mixed derivatives in the waves $q$ and $-q$.

Let $\langle\cdot\rangle_k$ be normalized integration on the four-dimensional coarse momentum torus. Then the exact ordered coefficient is
$$
 J_{\rm SU(2)}(\alpha)=J_{\rm U(1)}(\alpha)
 +\tfrac14[q^2]\left\langle\operatorname{tr}\left(
 C(k)U(k,q)-C(k+qe_1)V(k,q)C(k)V(k,q)^*
 \right)\right\rangle_k .
 \tag{8}
$$
Here $[q^2]$ denotes the Taylor coefficient, so it includes the factor $1/2$ of a second derivative. A complex charged mode accounts for two real colours and cancels the $1/2$ in the Gaussian determinant. Differentiating the determinant gives the two terms and their relative minus sign. Subtraction of the constant wave removes the zero-order term. Reflection in direction 1 removes the linear term after integration, and $w/q^2\to1$. The apparent pole of the $m=0$ term of (6) cancels against $h_\alpha$. The other seven terms are regular. The gap in (5) gives uniform bounds on any fixed number of $k$ and $q$ derivatives on the real torus. Taylor expansion with uniform remainder and convergence of the finite momentum averages justify (8) also along the compatible growing tori of row 1766. Both terms in (8) are needed before taking the coefficient.

For $\alpha=1$ the three terms in (6) through degree two in $u=iq$ have a particularly small rational stencil. At a direction-2 link based at $z$ relative to the plaquette anchor they are
$$
 \frac12+\frac{z_1}4u+
 \left(\frac{z_1^2}{16}+\frac{125}{192}
 -\frac1{32}\sum_{m\ne0,\ m_2=0}
                   \frac{(-1)^{m\cdot z}}{|m|_1}\right)u^2 .
 \tag{9}
$$
Here $125/192=(1+23/96+1/16)/2$. It comes from $w/(4\sin^2(q/4))=4\cos^2(q/4)$ at the low alias. The other components vanish. With $K_j=[q^j]K(k+qe_1)$, $V_j=[q^j]V(k,q)$ and $U_2=[q^2]U(k,q)$, (5), (7) and (9) specify seven finite Laurent stencils. In particular the entry of $U_2$ from a pair with $L=L_0+uL_1+u^2L_2$ is $s_i s_j(2L_0 L_2-L_1^2)$ before its Bloch factor. In $V$ the output phase supplies the additional factor $e^{-u(d_i)_1}$. Both factors matter at this order.

At any other $\alpha>0$, change $125/192$ in (9) to $125/192+(\alpha^{-1}-1)/2$, and use the pin $\alpha E^*E$ in (5). The pin mismatch is $O(q^2)$, so its squared modulus contributes zero to $U_2$. There is also a direct rational definition of the exact number in (8). Set $r_j=\tan(k_j/4)\in[-1,1]$. Replace $e^{ik_j}$ by $[(1+ir_j)/(1-ir_j)]^2$. After the Taylor coefficient has been taken, every entry and each trace is a rational function of the four $r_j$ for rational $\alpha$. Integrate with weight $\prod_j(1+r_j^2)^{-1}$ and divide by the integral of that weight. In the inverse use the adjugate and intersect the real determinant interval with $[\lambda^{49},M^{49}]$, using row 1766 (6). Every true denominator stays positive. Rational interval evaluation on successive dyadic cubes, with the weight and volumes included, bounds each constituent integral separately. Take cumulative maxima of lower endpoints and minima of upper endpoints. Uniform continuity and the inclusion property on a compact cube imply that their common limit is the value in (8). Thus (8) specifies the value to arbitrary precision. The much smaller sign calculation below uses a periodic sum at the worked choice $a=y$.

There is a check on the constant part of the lift. A constant coarse Cartan angle $t$ has the constant fine lift $t/2$. The fine site rotations with angle $-t z_2/2$ remove this flat connection. A charged link then acquires twice the Cartan phase, so the loop momentum in direction 2 shifts by $2t$, up to orientation. More explicitly, $\Theta_{(r,j)}=r_2+\mathbf1_{j=2}/2$ gives $K_t(k)=e^{-it\Theta}K(k+2t e_2)e^{it\Theta}$ in the orientation of (7). For each pair $L_{ij}(0)=\Theta_j-\Theta_i+2(d_j-d_i)_2$, which checks $V_0=2\partial_{k_2}K+i[K,\Theta]$ directly. The bulk integral of the log determinant is unchanged by this shift. Thus its constant-wave second derivative integrates to zero. Changing $\alpha$ in (9) adds a multiple of the constant fine lift to the $u^2$ term. In the full integral (8) its contribution is a multiple of this zero derivative. Equivalently one may use the same external Taylor stencil at all $\alpha$ and retain the true pin in $K$ when integrating over *all* loop directions. This identity does not remove the dependence on $\alpha$ of $K^{-1}$.

There is an exact rational sequence without angle integrals. Use row 1766's Neumann bound (6), (9) with the seven determinant stencils above. Put $c=1/\lambda$, $\rho=1-\lambda/M$ and
$$
 C_m=M^{-1}\sum_{j=0}^m (I-K/M)^j .
$$
In the circle trace and the six charged traces below, replace every $C$ by $C_m$, perform the indicated products **without rounding**, and take the constant Laurent coefficient in the four variables $e^{ik_j}$. Include the circle sign and the charged factor $1/4$. Call the result $J_m$. Constant coefficient equals normalized integration for each finite polynomial. Let $A\ge1$ bound the absolute row and column coefficient sums of all the external vertices and $K_1,K_2$. The bound $A=23$ works at $\alpha=1,2$. With rational $\alpha$ all $J_m$ are rational. For a trace of length $d\le4$ and absolute integer prefactor $v\le2$, telescoping gives an error at most $49vd(cA)^d\rho^{m+1}$. This uses $\|C-C_m\|\le c\rho^{m+1}$ and $\|C_m\|\le c$ on the real torus. In particular
$$
 J_{\rm SU(2)}(\alpha)=J_0+\sum_{m\ge0}(J_{m+1}-J_m),\qquad
 |J_{\rm SU(2)}(\alpha)-J_m|
 \le [588(cA)^4+\alpha c/192]\,\rho^{m+1}.
$$
The same tail bound proves absolute convergence of the series of differences. The circle part on its own has tail at most $(\alpha c/192)\rho^{m+1}$. This gives a second exact definition and rational tail bounds on each unfolded lattice sum. For a replay at $m=0$, constant-term multiplication gives $J_0=661607/21934848$ at $\alpha=1$ and $J_0=-24587/921984$ at $\alpha=2$.

### How the momentum sum is enclosed

A uniform strip in one momentum coordinate gives a direct check on quadrature error. It is useful to fix the high-alias gauge only for this estimate. The determinant in (8) still uses the actual rooted tree. Write $v_{m,i}=2\sin(k_{m,i}/2)$, $k_m=p/2+\pi m$, $D_m=v_m^Tv_m$ and $L_{m,i}=(-1)^{m_i}\cos(k_{m,i}/2)/2$. Here fine and coarse Fourier phases are based at link midpoints. The harmless common factor $i$ in the gradient has been removed. Transpose denotes the continuation from the real midpoint symbol.

Add to the free loss the quadratic divergence term on the 15 high aliases $m\ne0$. A gauge gradient with scalar zero at each coarse root has arbitrary high potential components, and its low component is fixed by their sum. Each high divergence changes by $D_m$ times that component. At real momentum $D_m\ge2$ for $m\ne0$. Integration over these gauge variables is a constant independent of the tree variables. Thus the tree covariance is the covariance of the full field projected to the tree slice by root-fixed gradients. In the full gauge the high diagonal blocks before the pin are $D_m I$ and the low block is $D_0 I-v_0v_0^T$. Integrating the high variables with the rank-four pin gives the low Schur complement
$$
 P_0=D_0 I-v_0v_0^T+\operatorname{diag}(b_i/A_i),\qquad
 b_i=L_{0,i}^2,\qquad A_i=1+\sum_{m\ne0}L_{m,i}^2/D_m .
 \tag{10}
$$
This identity also holds at zero real momentum by continuity. It supplies a small matrix in which to prove strip bounds. In particular it avoids a determinant lower bound raised to the 49th power.

Here are bounds for (10). They apply to complex loop momentum with $\sum_i|\operatorname{Im}p_i|\le53/100$. Choose each real component in $[-\pi,\pi]$ and put $D_m^r=D_m(\operatorname{Re}p)$ and $b_{mi}^r=L_{m,i}(\operatorname{Re}p)^2$. For the high aliases, $D_m^r\ge2|m|_1$ and $\sum_{m\ne0}1/D_m^r\le103/24$. In fact
$$
 \sum_{m\ne0} b_{mi}^r/D_m^r\le41/120 .
$$
Each summand is convex in each $c_j=\cos(\operatorname{Re}p_j/2)$ separately on $[0,1]$. For $j=i$ differentiate $(1+\epsilon_i c_i)/(a-2\epsilon_i c_i)$ twice. The sign of its second derivative is the sign of $a+2$. For $j\ne i$ only the inverse of a positive affine denominator varies. It suffices to check the corners of the cube. For $c_i=0$, with zero through three ones among the remaining coordinates, the four sums are $15/64,59/240,25/96,157/560$. For $c_i=1$ they are $7/24,5/16,41/120,29/96$. These fractions follow by grouping the 15 terms by their signs on the coordinates equal to one.

In the following bounds decimals denote terminating rationals. The power series give $\cosh(.265)-1<.036$, $\sinh(.265)<.269$, $4\sinh^2(.1325)<.071$. A sum of the corresponding positive power-series remainders at the individual imaginary components is at most the remainder at their sum. Thus $\operatorname{Re}D_m\ge .964D_m^r$, $|\operatorname{Im}D_m|<.538$. With $b_{mi}=L_{m,i}^2$ one has $|b_{mi}|\le b_{mi}^r+.0045$, $\operatorname{Re}b_{mi}\ge-.0045$, $|\operatorname{Im}b_{mi}|<.034$. For example the modulus uses $|1+\cos(x+iy)|=\cosh y+\cos x$. The preceding two sums give
$$
 |A_i-1|<3/8,\qquad \operatorname{Re}A_i>.93,\qquad
 |\operatorname{Im} A_i|<.26 .
$$
For the first bound use $(41/120+.0045\cdot103/24)/.964$. For the second subtract $(.0045+.034\cdot.538/1.928)(103/24)/.964$ from one. For the third use $.034(103/24)/.964+(.538/1.928)(3/8)$. Now $\cos(\arg A_i)>.96$, $|\sin(\arg A_i)|<.28$, and $\operatorname{Re}b_i\ge1/8$ at the low alias. Hence $\operatorname{Re}(b_i/A_i)>(.96/8-.034\cdot.28)/(11/8)>.08$. With $v_0=x+iy$, the Hermitian real part of $D_0 I-v_0v_0^T$ is bounded below by $-|y|^2 I$, and $|y|^2\le4\sinh^2(.1325)$. It follows that $\lVert P_0^{-1}\rVert<128$.

Let $D_H$ denote the diagonal matrix of high $D_m$ and $L_H$ the high part of the pin. We have $\lVert D_H^{-1}\rVert<.52$, $\lVert L_H\rVert,\lVert L_H^T\rVert<1.45$, $\lVert L_0\rVert<.51$, and $\lVert\operatorname{diag}(A_i)^{-1}\rVert<1.08$. In the high inverse the correction to $D_H^{-1}$ is $-D_H^{-1}L_H^T\operatorname{diag}(A_i)^{-1}L_HD_H^{-1}$. The high inverse has norm below 1.2. Either off-diagonal elimination factor, without its identity block, has norm at most $.52\cdot1.45\cdot1.08\cdot.51<.42$. The full inverse therefore has norm at most $1.2+128(1+.42^2)<160$. This uses the column $(I,-Z)^T$ and row $(I,-Z')$ in the Schur correction, each of norm at most $\sqrt{1+.42^2}$.

To return to the tree, subtract the two endpoint tree potentials on each free fine link. The absolute row sum is at most 9. A tree edge lies on paths to at most eight corners of its cell. Each corner is incident on eight links, so the absolute column sum is at most 64. Put $\eta_\pm=\sum_i(\pm\operatorname{Im}p_i)_+$. Each cell shift in the tree projection is zero or a single positive coordinate step. The midpoint Fourier transform has site displacement $(r+e_j/2)/2$ with components in $[0,3/4]$. Thus the two full projections from aliases to tree links, on the left and right, have norms at most $24 e^{7\eta_-/4}$ and $24 e^{7\eta_+/4}$. The single low alias gives better bounds of $7e^{7\eta_\mp/4}$ on the two sides. Indeed its Fourier normalization is $1/4$. Each tree word reads any given direction at most twice, counting its own link. Its row norm on the four low components is at most $\sqrt{4(2/4)^2}=1$ before the exponential factor. There are 49 rows. Apply these projections separately to the high inverse and the rank-four Schur correction above. On the whole strip,
$$
 \|C(p)\|\le[1.2\cdot24^2+128(7+.42\cdot24)^2]e^{7(.53)/4}<98000 .
$$
For the last inequality the exponential is less than $51/20$ by its power series. The projected inverse identity continues from real momenta. A change of real representative merely relabels the aliases.

Take $\tau=5/3$ and $|q|\le1/54$. If a single loop component has imaginary part of size at most $\log\tau$, both loop inverses in (8) lie in the strip just proved. For the low term in (6) use
$$
 h_1/D_0^{\rm ext}=
 4\cos^2(q/4)\big/\{1+w[1+6/(32+w)+5/(96+w)]\}.
$$
Here $|w|<1/2048$. The seven high external denominators have modulus greater than 3.99. The occurrence phases cost at most $e^{1/54}$, since their fine bases have $0\le z_1\le2$. Thus $|a|<3/5$. At most two direction-2 angles enter $f$. In $L_{ij}$ the coefficients at $i,j$ cancel, leaving only the other two occurrences with signs. Hence $|f|,|L_{ij}|\le6/5$. The pin mismatch is at most $11/5$. There are at most 18 off-diagonal occurrences and six plaquette diagonals per free link. Bloch factors cost less than 1.7. Row and column sums give $\lVert V\rVert,\lVert V_-\rVert<40$ and $\lVert U\rVert<64$. For complex arguments $V_-$ is the return vertex obtained from the opposite wave. It agrees with $V^*$ on the real integration domain. Continue $|L(q)|^2$ as $L(q)L(-q)$, and likewise for the other mixed products. Cauchy's bound at $|q|=1/54$ bounds the charged integrand, including its $1/4$, by
$$
 (49/4)54^2\left(64\cdot98000+40^2\cdot98000^2\right)<2^{59}.
 \tag{11}
$$
The circle integrand in (2) is also $-(49-\sum_{e\ {\rm pinned}}C_{ee})/768$ for the **output** correction at $\alpha=1$. Its strip bound is $2^9$.

For a periodic function bounded by $M$ on this closed strip in one coordinate, moving the integration contour gives $|\widehat f(j)|\le M\tau^{-|j|}$. Averaging over $n$ equally spaced nodes retains the multiples of $n$. The one-coordinate error is at most $2M/(\tau^n-1)$. Successive one-coordinate averages have norm one. At $n=104$ the four-coordinate errors are below $37181/10^9$ for the charged contribution, using the left side of (11), and $2^{-64}$ for the circle. Indeed $(5/3)^{104}>2^{76}+1$, by integer powers.

There is a saving in this sum. First integrate the loop coordinate $k_1$ exactly and call the resulting function of the other three coordinates $g$. It is even in $k_2,k_3,k_4$ separately and invariant under $k_3\leftrightarrow k_4$. To see this for the charged trace, start with a real periodic external wave of rational wave number in direction 1. The external fields are constant in the other directions. The charged Hessian splits under their translations, with arbitrary unit Bloch phases. Each of these partially transformed determinants is independent of the rooted tree chosen. At the saddle the Hessian kills internal gauge gradients. Adjoin the columns of these gradients to the coordinates on any tree slice. In the rows of its tree edges the gradient map is triangular in vertex depth, with diagonal entries of modulus one. This remains true in each transverse Bloch sector, including a reflected tree whose vertices have shifted cell labels. The changes of slice have determinant of modulus one there. Spatial reflection now changes just the phase in the reflected direction. Reflection in direction 2 also reverses the external wave's sign, which disappears in its second derivative. Interchange of directions 3 and 4 preserves that wave. Take the growing longitudinal period, then take its wave number to zero. Uniform Taylor bounds from (11) justify these limits. Equivalently one may average over both quadratures of the real wave before passing to the limit. This proves the symmetry for the full longitudinal integral $g$. For the circle the symmetry follows directly from (1). In the three transverse quadratures retain their nonnegative indices and sort the last two. Double each interior reflection weight and double the interchange weight when its indices differ. At each retained triple replace the exact longitudinal average by its 104-point rule. The weights sum to one after normalization, so the same four error bounds apply.


### Integer verification of the finite sum

Set $N=104$, $S=2^{40}$. Round the real and imaginary parts separately to multiples of $1/S$. Write $\operatorname{rd}$ for this operation. The following specification uses integers of arbitrary length. Its seven matrix slots, in order, are $K,K_1,K_2,V_0,V_1,V_2,U_2$. Index the corners $r$ in lexicographic bit order and then the directions $j=1,\ldots,4$. Skip $(r,j)$ when $r_j=0$ and every $r_b$ for $b>j$ vanishes. The 49 surviving pairs index the rows. For an occurrence based at $z$ its type uses $z\bmod2$ and its displacement is $d=\lfloor z/2\rfloor$.

Here is a direct way to replay the stencils. For each corner and each $\mu<\nu$ use the four triples $(r,\mu,+)$, $(r+e_\mu,\nu,+)$, $(r+e_\nu,\mu,-)$, $(r,\nu,-)$. Use (9) on every occurrence to form the triples of coefficients of $f,m,L$ in (7), in powers of $u=iq$. A free occurrence adds 1 to its own $K$ diagonal and $2f_0 f_2-f_1^2$ to its $U_2$ diagonal. For a distinct free pair $i<j$ write $L=l_0+u l_1+u^2l_2$. Process both directed entries. In the forward entry let $\rho=1$, in the reverse entry $\rho=-1$. Let $d$ be the column displacement minus the row displacement, and $x$ the first component of the row displacement. Add to the entry at shift $d$ the real tuple
$$
 s_i s_j\left(1,d_1,-d_1^2/2,\rho l_0,
       -\rho(l_1-xl_0),-\rho(l_2-xl_1+x^2l_0/2),2l_0l_2-l_1^2\right).
$$
Add 1 to the $K$ diagonal of each of the four crossings $(e_j,j)$. Multiply slots $K_1,V_0,V_2$ by $i$ when evaluating the symbol. This yields 773 distinct row, column and displacement tuples, with common denominator 48. The maximum of the sums of the absolute coefficients on any row or column, in each slot, is
$$
 23,\quad5,\quad5/2,\quad5,\quad3,\quad31/4,\quad69/8 .
$$
The maxima on a single row-column pair are $7,1,1/2,2,3/2,41/12,137/24$. The numbers of nonzero row-column pairs are $637,102,102,286,178,286,315$. A row of $K$ reads at most 15 columns.

For the $N$ phases use the alternating series for $\arctan(1/5)$ and $\arctan(1/239)$ through term 32. Its next term bounds each error. The tangent addition formula gives $\pi=16\arctan(1/5)-4\arctan(1/239)$. Let $p_0$ be the middle of this rational interval. For $0\le j<N$, set $q_0=\lfloor4j/N+1/2\rfloor$, $x=(2j/N-q_0/2)p_0$. Approximate $\sin x$ through degree 23 and $\cos x$ through degree 24, restore the quadrant, and round to units of $1/(512S)$. Each component has error below one such unit. Indeed $|x|<1$, and the error before rounding is at most $1/25!+|2j/N-q_0/2|\Delta_\pi$, where $\Delta_\pi$ is the half-width of the $\pi$ interval. The table respects complex conjugation at opposite indices. Sum these phases times the rational stencil before rounding the completed entries to units of $1/S$. Call the results $\widehat A$. Their entry errors are below $1/S$ per component, their Frobenius errors below $19/S$, and $\widehat K_1,\widehat K_2,\widehat V_0$ are Hermitian. The Frobenius bound uses $\sqrt{2\cdot637}(1/2+7/512)<19$. In the row norm the error in $K$ is below $(15+2\cdot23/512)/S<16/S$.

At node $k=2\pi(i,j,l,h)/N$ choose a Hermitian dyadic inverse witness $B$ in units of $1/S$. A rational inverse of $\widehat K$ rounded to this grid is one possible proposal. The calculation used a Cholesky proposal and checked its residual in integers. Define $\|A\|_{\rm row}$ with the entry weight $|\Re a|+|\Im a|$. Form
$$
 L=\operatorname{rd}(B\widehat K_1),\quad D=\operatorname{rd}(B\widehat K_2),
 \quad P=\operatorname{rd}(B\widehat V_0),\quad
 Y=\operatorname{rd}(B\widehat V_1),\quad Z=\operatorname{rd}(B\widehat V_2),
 \quad Y_-=\operatorname{rd}(B\widehat V_1^*).
$$
The replay tests are $\|B\|_{\rm F}\le32$, $\|B\|_{\rm row}\le64$, $\|\operatorname{rd}(B\widehat K)-I\|_{\rm row}\le512/S$ and a Frobenius norm at most 64 for each of $L,D,P,Y,Z,Y_-$. Test further that $\Re\operatorname{tr}(L^2),\Re\operatorname{tr}(D^2),\Re\operatorname{tr}(P^2),\Re\operatorname{tr}(Y Y_-)$ are at most $7^2,11^2,8^2,10^2$, respectively. Check squared norms against integers. No proposed inverse or square root is taken on trust. Set $P_2=\operatorname{rd}(P P)$, $L_2=\operatorname{rd}(LL)$ and $P_L=\operatorname{rd}(PL)$. Use integer dot products for the six traces below, in units of $1/S^2$.
$$
 \Re\operatorname{tr}\left(
 B\widehat U_2,\quad -2ZP,\quad -Y Y_-,\quad 2Y P_L,\quad
 D P_2,\quad -L_2 P_2 \right).
$$
The trace here acts on each slot separately. These signs follow by expanding $C(k+q)=C-qCK_1C+q^2(CK_1CK_1C-CK_2C)+O(q^3)$ in (8). Accumulate $49-\sum_{e\ {\rm pinned}} B_{ee}$ in units of $1/S$ for the circle. Loop over $0\le i<N$, $0\le j,l\le N/2$, $l\le h\le N/2$. Give each point weight
$$
 (1+\mathbf1_{l<h})\prod_{m\in\{j,l,h\}\ {\rm with\ multiplicity}}
       (1+\mathbf1_{0<m<N/2}).
$$
There are $7\,887\,672$ matrix nodes. The integer weights total $N^4=116\,985\,856$.

**PROVED, conditional on the integer inequalities just specified.** The witness estimates yield a rational endpoint correction in each slot. First $\|B K-I\|_{\rm row}\le(512+49+64\cdot16)/S=1585/S$. The Hermitian matrix $K^{1/2}B K^{1/2}$ is similar to $BK$. It follows that $B>0$. The eigenvalues of $B^{1/2}K B^{1/2}$ lie in the same interval about one. Thus $G=B^{-1/2}CB^{-1/2}$ satisfies $\|G-I\|\le r=1585/(S-1585)$. Any normalized vertex $B^{1/2}AB^{1/2}$ changes by at most $v=608/S$ in Frobenius norm on replacing $A$ by $\widehat A$.

For $K_1,K_2,V_0,V_1$ and their adjoints, the normalized norms are at most $8,12,9,11$, respectively, for the exact and rounded vertices. In the rounded-vertex case their squares are the traces in the four trace tests before intermediate product rounding. Each such rounding has Frobenius error at most $e=49/S$. The trace error is at most $2(65)e+e^2<1$. For $U_2,V_2$ use 280. In a basis diagonalizing $B$, bound $b_i b_j$ by $(b_i^2+b_j^2)/2$ in the squared Frobenius norm. This gives $\|B^{1/2} A B^{1/2}\|_{\rm F}\le\|B\|_{\rm F}\|A\|$, and $32(69/8+19/S)<280$. For an unrounded trace with $d\ge2$ factors and corresponding bounds $b_i$, its error on replacing all inverses and vertices is at most
$$
 ((1+r)^d-1)\prod_i b_i+v\sum_j\prod_{i\ne j}b_i.
$$
Insert $G$ between the normalized exact vertices and telescope. Two Frobenius norms and operator norms for the remaining factors bound each trace. For one factor the bound is $7(rb_1+v)$. Multiply by the absolute integer prefactor of the slot. The trace of length one has no internal rounding. For lengths $2,3,4$ add, before the integer prefactor, at most $e(130+e)$, $e(65^2+e+65\cdot131)$, $2e\cdot131(65^2+e)$, respectively. Each first product has norm at most 65 before or after rounding. Each product of two first products changes by at most $131e$ including its last rounding. Apply Cauchy–Schwarz to the last two factors. In the order of the six slots, upper bounds for the **absolute errors times one billion** are
$$
 (2830,\ 14863,\ 367,\ 8273,\ 4936,\ 80578).
$$
These bounds apply to the weighted mean as well as to one node. The factor $1/4$ in (8) brings the finite charge error below $27963/10^9$. The strip adds less than $37181/10^9$ by (11). The finite circle error is at most $4\cdot32r/768<2^{-31}$, with strip error below $2^{-64}$. These are separate rational enclosures of the neutral and charged lattice sums. Folding applies to the full charged coefficient after its longitudinal integral. The individual six *unfolded* continuum terms have the separate rational quadratures specified after (9). Simple individual absolute bounds there are $49c(69/8),98c^2(31/4)5,49c^2 9,98c^3\cdot75,49c^3(5/2)25,49c^4 5^4$, respectively, with $c=43008$. The third and sixth terms are nonpositive because they are negatives of squared Frobenius norms after conjugation by $C^{1/2}$.

As a check on signs and phases, at $k=(0,0,0,0)$ and $(\pi,\pi,\pi,\pi)$ all seven stencils become real rational matrices after stripping the three factors $i$. Fraction-free elimination on the integer matrix $48K$ gives the following values at single nodes. The circle symbols are also given directly by (1), since $T=0$ and $T=12/5$ there.

| Loop node | Circle | Charged, including the factor $1/4$ |
|---|---:|---:|
| All zero | $-15/256$ | $-497429/18432$ |
| All $\pi$ | $-79/1280$ | $176387/153600$ |

**ARGUED from the arithmetic.** The two charged samples have opposite signs, which excludes a pointwise sign argument for this tree symbol. To replay the elimination, start from $[48K\mid I]$ with previous pivot 1. At pivot $p$ in row $j$, replace each other row $i$ by $(p\,\mathrm{row}_i-a_{ij}\,\mathrm{row}_j)/p_{\rm prev}$. The right block at the end is the adjugate. Multiply it by $48K$ and check that the result is the last pivot times $I$. This check uses a different inverse algorithm from the full grid. Both paths share the same stencil construction.

### Integer sums at $a=y$

**ARGUED, exact arithmetic performed outside Lean.** All $7\,887\,672$ nodes passed the specified inequalities. The maximum recorded Frobenius bound for $B$ was 22. The maximum row bound was $43427815200159/S$, the maximum intermediate Frobenius bound was 53, and the largest rounded inverse residual was $288/S$. The four upper integer square roots from the trace tests were $6,10,7,9$.

Let $T_i$ be the six weighted trace numerators, in slot order, and $Q$ the weighted neutral numerator at its true stiffness. For each run the finite charged center is $(\sum_i T_i)/(4S^2 N^4)$. The circle center is $-Q/(768S N^4)$. The following integers include all weights.

| Total | Integer numerator |
|---|---:|
| $T_0$ | -12426870602100370918532131901131498 |
| $T_1$ | 13194202074528416679746777053990892 |
| $T_2$ | -1495867148628451632158305117041778 |
| $T_3$ | 848365578225419631817359318604984 |
| $T_4$ | 3988256375735755094555344413714587 |
| $T_5$ | -4273884559523692036839929228863282 |
| $Q$ | 6070633983988337643778 |

Adding the finite and strip errors gives these outward rational intervals. Every displayed decimal endpoint is a terminating rational.
$$
 J_{\rm U(1)}(1)\in[-0.061452513,\,-0.061452512],\qquad
 J_{\rm charged}(1)\in[-0.2931458,\,-0.2930154],\qquad
 \boxed{J_{\rm SU(2)}(1)\in[-0.3545983,\,-0.3544679].}
$$

**GUESSED in row 1754.** The proposed $-11\log(2)/(12\pi^2)$ has magnitude below $11/108$, using $\log2<1$ and $\pi>3$. Its interval and the computed SU(2) interval are disjoint. Subject to the stated arithmetic check, (17) therefore excludes the continuum decrement with a fixed $C/y$ error even at this bare input.

### A second stiffness

Row 1754 fixes the ratio $a/y$ but leaves its value free. The main calculation takes $a=y$. To test whether the SU(2) number itself is specific to that choice, take $a=2y$ in the same map. Equation (9) and the four pin diagonals are the only stencil changes. At $\alpha=2$ the maximum row or column sums become $23,5,5/2,5,3,21/4,45/8$. The largest single-pair sum is 8. The same integer tests and finite error bounds apply, with $\sqrt{2\cdot637}(1/2+8/512)<19$. The circle numerator is now $49-2\sum_{e\ {\rm pinned}} C_{ee}$.

Here is the quadrature estimate for this case. In (10) replace $1$ in $A_i$ by $1/2$. Work on $\sum|\operatorname{Im}p_i|\le.59$. The series give $\cosh(.295)-1<.044$, $\sinh(.295)<.300$, $4\sinh^2(.1475)<.088$. Hence $.956D_m^r\le\Re D_m\le1.044D_m^r$ and $|\Im D_m/\Re D_m|<.314$ on the high aliases. The allowances for $b_{mi}$ in its modulus, real part and imaginary part are $.0055,.0055,.0375$. Weighted Cauchy–Schwarz gives $\sum_{m\ne0} b^r_{mi}/D_m^r\ge49/256$. In fact the high weights sum to at least $7/4$, and the sum of $b^r_{mi}D_m^r$ over all aliases is $16-4c_i^2$. Thus
$$
 |A_i-1/2|<.383,\qquad
 \Re A_i\ge\frac12+\frac{49/256}{1.044(1+.314^2)}
 -\frac{103}{24}\frac{.0055+.0375\cdot.314}{.956}>.589,\qquad
 |\Im A_i|<.29 .
$$
The modulus and imaginary-part estimates follow from the same high-alias sums as in (10). The phase of $A_i$ has cosine above $.89$ and absolute sine below $.45$. This gives $\Re(b_i/A_i)>(.89/8-.0375\cdot.45)/.883>.106$ and $\|P_0^{-1}\|<56$. The high inverse has norm below $1.54$ and either elimination factor below $.66$, using $\|D_H^{-1}\|<.524$, $\|L_H\|<1.46$, $\|L_0\|<.506$ and $\|\operatorname{diag}(A_i)^{-1}\|<1.7$. The projected norm is below $[1.54\cdot24^2+56(7+.66\cdot24)^2]\,2.82<86000$. Here $e^{7(.59)/4}<2.82$.

Use $N=84$, $\tau=7/4$ and $|q|\le1/36$. Their two imaginary widths sum to less than $.59$. In (6), $|w|<1/1024$ and $|a_2|<3/5$. The Bloch weights cost at most $e^{.59}<1.81$, so $\|V\|,\|V_-\|<40$ and $\|U\|<80$, including the pin with strength 2. The normalized four-dimensional strip error for the charged coefficient is at most
$$
 \frac{8(49/4)\,36^2(80\cdot86000+40^2\cdot86000^2)}
 {(7/4)^{84}-1}<5778/10^6 .
$$
The circle strip bound is below $2^{-54}$ by $(49+8\cdot86000)/768<1024$. The finite circle error doubles. This mesh has $3\,416\,952$ matrix nodes and weight $49\,787\,136$.

### Integer sums at $a=2y$

**ARGUED, exact arithmetic performed outside Lean.** All $3\,416\,952$ nodes passed. The maximum Frobenius bound for $B$ was 16 and the maximum row bound was $34379232262680/S$. The largest intermediate Frobenius bound was 29. The largest rounded inverse residual was $283/S$. The four upper integer square roots were $5,7,7,6$. Here $Q$ already includes the factor 2 multiplying the four pinned diagonal entries.

| Total | Integer numerator |
|---|---:|
| $T_0$ | -2784107117259217237880503405331674 |
| $T_1$ | 3037617666820496132070075693875318 |
| $T_2$ | -474238949309847458392796705727958 |
| $T_3$ | 229506948996978585975353805627950 |
| $T_4$ | 821499153255928657547031576431267 |
| $T_5$ | -895449345357884401764764716134993 |
| $Q$ | 2558516305413167030484 |

The same normalization of $T_i,Q$, with the errors for this pin, gives
$$
 J_{\rm U(1)}(2)\in[-0.060856925,\,-0.060856923],\qquad
 J_{\rm charged}(2)\in[-0.2765020,\,-0.2648900],\qquad
 \boxed{J_{\rm SU(2)}(2)\in[-0.3373590,\,-0.3257469].}
$$
The two SU(2) intervals are disjoint. This tests the dependence on $a/y$ within the same bare Wilson family. Formula (8) applies to every positive stiffness. Its numerical signs here are for the two stated choices.

### Trusted base of the arithmetic

**ARGUED until a Lean kernel check.** The stencil and phase generators use rational arithmetic. The fast summation uses dyadic matrix entries, integer dot products and integer acceptance inequalities. The floating Cholesky inverse only supplies candidates for $B$. A square-root estimate used to choose a norm bound is followed by a comparison of the exact squared integers. A different proposal may give different last digits in the integer centers. A replay can invert $\widehat K$ rationally, round it, and check the endpoints directly. The claims depend on the inequalities and on the total weights.

In the two-word integer implementation, a proposed inverse entry has modulus below 1024 before rounding. The raw matrix norm is below 24. Therefore the first products have Frobenius norm below $24\cdot 2^{16}$ and their squared integer norms fit in signed 128 bits at scale $S$. Raw stencil sums fit in signed 64 bits since $48\cdot24\cdot512S<2^{60}$. After the norm checks, each rounded second product has norm at most $65^2+1$. Each real trace numerator is checked below $2^{95}$ in modulus before summation. The total weight is below $2^{27}$. Unbounded integers give the same specification.

The formal arithmetic obligation is to construct the rational stencils and phase intervals, cover every weighted node, check the dyadic residuals and trace bounds, and compare the two rational endpoint expressions. A later Lean proof can check integer and rational proof terms in the kernel and report the axioms of the resulting theorem. It must also prove the analytic reductions to obtain a formal theorem about the original integrals. The evaluation here uses the local Python runtime, C++ compiler and integer implementation outside Lean. No Lean executable was available on the configured path. The analytic implications marked PROVED are hand arguments. This research note makes no change to scientific or audit status.

The full local checkpoint logs are [104-point Wilson sum](/tmp/ym4d-floor-fl2b.dbzCXS8V/grid104.log), [84-point Wilson sum](/tmp/ym4d-floor-fl2b.dbzCXS8V/grid84-alpha2.log) and [scalar interval sums](/tmp/ym4d-floor-fl2b.dbzCXS8V/circle.log). The [integer verifier](/tmp/ym4d-floor-fl2b.dbzCXS8V/verify.cpp), [rational stencil generator](/tmp/ym4d-floor-fl2b.dbzCXS8V/stencil_alpha.py), [phase generator](/tmp/ym4d-floor-fl2b.dbzCXS8V/phases.py), [scalar evaluator](/tmp/ym4d-floor-fl2b.dbzCXS8V/circle_intervals.py) and [endpoint checks](/tmp/ym4d-floor-fl2b.dbzCXS8V/endpoints.py) are in the same temporary directory. The formulas and integer totals in this note specify a replay after those files expire.

## The interacting error at the bare input

**PROVED by hand for the straight pin at $V=1$.** Fix $\alpha>0$. For both groups there are constants $b,s_*>0$, chosen below, independent of the four periods. Put $\epsilon=\beta^{-1/2}$ and let $A_{0z},B_{0z}$ be the fixed-torus coefficients of row 1754 (8a), with the circle version on U(1). For $0<\epsilon\le s_*/2$,
$$
 \sum_z e^{b d(0,z)}
 \left|\epsilon^{-2}\operatorname{Cov}(\xi_0,\xi_z)
           -A_{0z}-\epsilon^2 B_{0z}\right|
 \le 2s_*^{-6}\epsilon^4 .
 \tag{12}
$$
Here $\xi_{(x,2)}=\langle T,\operatorname{Im}W_{(x,2)}\rangle$. The covariance uses the fine density proportional to $e^{-\beta S(U,1)}$, and $d$ is shortest cell sup distance. The fixed-coupling connected kernel has a common bulk limit on growing rectangles. The proof uses the positive Wilson and pin losses locally. A cutoff requiring every link on a large torus to be in one Taylor ball would fail. In fact an off-path free link, conditional on every other link, gives any Haar set of measure $p$ conditional probability at least $p e^{-12\beta}$, from its six plaquettes. Taking one such link per cell and conditioning successively gives a probability at most $(1-p e^{-12\beta})^{N_c}$ that they all avoid the set. This tends to zero at each fixed coupling when $p>0$.

**Local energy.** On the tree slice of (5), distribute each plaquette and pin loss equally among the $3^4$ cells within distance one of its base cell, counting translates. Call the resulting cell loss $S_x$. It reads only cells within distance two. The sum over $x$ is the full loss. Let $X_e\in\mathbb R^3$ be the rescaled exponential coordinate of a free link, or $X_e\in\mathbb R$ on the circle. Let $Q_x(X)$ be the quadratic term of $S_x(e^{vX})$ in $v$. In particular $\sum Q_x=X^TKX/2$, with independent colour copies of (5). Use
$$
 m=10^{-8}\min(1,\alpha),\qquad
 S_{x,\epsilon}=\epsilon^{-2}S_x(e^{\epsilon X})
       +m\sum_{e\in x}|X_e|^2\mathbf1_{|\epsilon X_e|>\pi}.
$$
Both $Q_x$ and $S_{x,\epsilon}$ dominate $m\sum_{e\in x}|X_e|^2$ on the whole coordinate space. Indeed the tree word of row 1766 (6) expresses a link as at most seven conjugated plaquette or pin factors in the indicated cells. Squared chord distance costs a factor at most seven, with multiplicity at most seven for any input factor. Weight allocation costs $81/\min(1,\alpha)$, and there are 49 free links per cell. An angle of size at most $\pi$ has $1-\cos t\ge t^2/8$. These constants give the stated lower bound for the sum over the links inside their charts. The added mass covers the remaining links. Taking $\epsilon\to0$ gives the quadratic bound.

Use the normalized Gaussian of covariance $C=K^{-1}$. The exact interacting integral relative to it, up to a constant canceled in expectations, is the product of $1+f_x$, where
$$
 f_x=h_x e^{Q_x-S_{x,\epsilon}}-1,\qquad
 h_x=\prod_{e\in x}\mathbf1_{|\epsilon X_e|\le\pi}
       \operatorname{sinc}(\epsilon |X_e|)^{n-1},
 \qquad n=3\text{ or }1 .
$$
Here $\operatorname{sinc}t=\sin(t)/t$, with value one at zero. The added mass has no effect on that integral. Every straight path starts with a fixed tree link. Its scaled insertion is $Z_e=\xi_e/\epsilon=X_e^1\operatorname{sinc}(\epsilon|X_e|)$ on the crossing link.

The following elementary local bounds specify the needed Taylor control. Use $L_x=1+\sum_{i\in B(x,2)}|X_i|$, summing scalar coordinates, and $P_x=L_x^{40}$. For $|\epsilon|\le1$ write
$$
 f_x=\epsilon f_1+\epsilon^2 f_2+\epsilon^3 f_3+\epsilon^4 r_x,
 \qquad Z_e=Z_0+\epsilon^2 Z_2+\epsilon^4 r_e.
 \tag{13}
$$
The Taylor coefficients are independent of $\epsilon$. They and $r_e$ have absolute value at most $B_{\rm loc}P_x$. The bound on $r_x$ has the extra factor $1+e^{Q_x-S_{x,\epsilon}}$. One may take $B_{\rm loc}=2^{100}[101(1+\alpha)]^{10}$. To check it, on $|\epsilon|L_x<1$ differentiate each plaquette or pin word on the real axis. The $j$th derivative has norm at most $L_x^j$ by the multinomial theorem and unitarity. The total local weight is at most $100(1+\alpha)$. Division of the loss by $\epsilon^2$ gives a cubic polynomial in $\epsilon$ about $Q_x$, with error at most $100(1+\alpha)|\epsilon|^4L_x^6$. If $D=S_{x,\epsilon}-Q_x$, then $|D|\le100(1+\alpha)|\epsilon|L_x^3$. Taylor's inequality for $e^{-D}$ through degree three costs at most $|D|^4(1+e^{-D})/24$. The smooth Haar product has $j$th derivative bounded by $(2L_x)^j$, since each sinc is an average of unit phases. Multiplying these degree-three expansions and collecting the omitted powers gives the bounds above. For example one can first replace $D$ by its cubic polynomial in the three powers $D,D^2,D^3$. Each replacement costs the displayed fourth-order error times at most $3(1+3\cdot100(1+\alpha)L_x^5)^2$. There are at most $4^4$ products in the truncated polynomials. On $|\epsilon|L_x\ge1$, use $|f_x|\le1+e^{Q_x-S_{x,\epsilon}}$ and absorb each missing power of $|\epsilon|$ into $L_x$. This treats the Haar cutoff without differentiating its indicator. The insertion uses the real sinc Taylor bound.

**Expansion on disjoint supports.** For clarity, at a fixed real $\epsilon$ use an auxiliary complex variable $u$. In (13) replace the displayed powers of $\epsilon$ by powers of $u$, keeping the two remainders evaluated at the original real $\epsilon$. Denote these polynomials by $f_x(u)$ and $Z_x(u)$. The latter uses the direction-2 crossing under test. Each cell admits the ordinary label $f_x(u)$ and two independent marks $t_x Z_x(u),s_x Z_x(u)$. Multiply one plus each such factor and take Gaussian expectation. At $u=\epsilon$, differentiating its logarithm once in $t_0$ and once in $s_z$ gives exactly the scaled covariance in (12), including $z=0$.

Expand the product by its active label set $A$. Give each label its full support of cells $B(x,2)$. Use $d_0=147$, $D_s=5^4d_0$ and $H=3\cdot5^4$ as bounds for scalars per cell, scalars per support and supports per scalar. From row 1766 (6) put $\lambda=\min(1/43008,\alpha/56)$, $M=24+2\alpha$, $\sigma=\lambda/M$. Then $|C_{ij}|\le \lambda^{-1}e^{-\sigma d(i,j)}$ and $C\succeq I/M$. Choose an integer $R>4$ so large that
$$
 d_0\lambda^{-1}\sum_{d(v,0)>R-4}e^{-\sigma d(v,0)/2}
 <\min(1/(2M),m/(2M^2)),\qquad
 e^{-\sigma(R-4)/2}<1/2 .
 \tag{14}
$$
All counting sums defining constants here use $\mathbb Z^4$ and sup distance. They dominate shortest-representative torus sums.

Join any two active labels at distance at most $R$. The resulting components have disjoint coordinate sets $S_j$. Write $S=\bigcup S_j$, and $C_D=\bigoplus_j C_{S_j S_j}$. For each unordered pair of scalars in different components, multiply the two symmetric cross-covariances by a common variable $z_{ij}$. Call the resulting matrix $C(z)$. Integrate the active factors with the normalized Gaussian density of this covariance. At all $z_{ij}=1$ this is exactly the original marginal.

The estimate must pay the loss removed at every activated cell. Define the block diagonal real matrix $L_A$ on $S$ by
$$
 x^T L_A x/2=\sum_{v\ {\rm ordinary\ active}}Q_v(x)
             +m\sum_{c\in S\ {\rm cells},\ c\ {\rm without\ ordinary\ label}}
                     |x_c|^2 .
$$
Here $|x_c|^2$ sums all scalar coordinates in cell $c$. Minimizing the full Gaussian energy over the exterior of each $S_j$ proves $C_D^{-1}\succeq L_A$. Indeed the active $Q_v$ in that component stay intact, and each other $Q_c$ pays the indicated mass on its own cell. This comparison keeps the whole active quadratic form, including all off-diagonal entries.

On $|z_{ij}|\le e^{\sigma d(i,j)/2}$, (14) bounds every absolute row and column sum of $C(z)-C_D$. The resolvent identity gives $\lVert C(z)^{-1}-C_D^{-1}\rVert\le m$. Its determinant factor obeys $|\det C(z)|^{-1/2}\le(2M)^{|S|/2}$, where $|S|$ counts scalar coordinates. The branch is the continuation of the real block-diagonal normalizer. For any subset $A'$ of the ordinary active factors, the modulus of the Gaussian exponential times $\prod_{v\in A'}e^{Q_v-S_{v,\epsilon}}$ is bounded by $e^{-m|x|^2/2}$. This follows by using $Q_v\ge m|x_v|^2$ for the unselected terms of $L_A$ and $S_{v,\epsilon}\ge m|x_v|^2$ for the selected terms. It holds even when every cell is activated.

Put
$$
 I=1+\sqrt{2M/(2\pi)}\int_{\mathbb R}(1+|x|)^{40H}e^{-m x^2/2}\,dx,
 \qquad H_0=8B_{\rm loc} I^{D_s}.
$$
If $|u|,|t_x|,|s_x|\le h\le1$, the active expectation is holomorphic in the covariance variables and bounded throughout the polydisc by $(H_0h)^{|A|}$. Indeed $P_v\le\prod_{i\in S_v}(1+|x_i|)^{40}$. Each scalar occurs at most $H$ times. Expand the at most two exponential majorants per ordinary factor and integrate the preceding Gaussian bound in at most $D_s|A|$ scalar coordinates. Dominated integration proves holomorphy. Cauchy's formula bounds the Taylor coefficient with exponents $l_{ij}$ by
$$
 (H_0 h)^{|A|}\prod_{ij} e^{-\sigma d(i,j)l_{ij}/2}.
 \tag{15}
$$

A monomial in (15) joins the near components by those cross pairs with $l_{ij}>0$. Its coefficient factors over the final connected components. To verify this, set every variable between different final components to zero before taking the indicated derivatives. The Gaussian density and its chosen normalizer then factor into precisely the marginal densities for these components. Thus summing the connected monomials on a nonempty label set $P$ gives a polymer activity. Two polymers are incompatible if any pair of their labels is at distance at most $R$. Summing over compatible collections gives exactly the original finite Gaussian expectation at $z_{ij}=1$. In particular an ordinary label can occur only once in the original product.

Here are explicit counting bounds. Set $b=\sigma/8$, $W=d_0\sum_{d(0,v)>R-4}e^{-\sigma d(0,v)/2}$ and $H_1=H_0 e^{2WD_s}$. Let $\ell(P)$ be the minimum tree length on its labels, with edge length given by the cell distance. Define
$$
 H(x,y)=e^{bR}\mathbf1_{d(x,y)\le R}
       +D_s^2e^{2\sigma}e^{-(\sigma/2-b)d(x,y)},\quad
 H_T=3\sum_y H(0,y),\quad N_R=(2R+1)^4 .
$$
The sum of the moduli of the connected monomials on $P$, times $e^{b\ell(P)}$, is bounded by $(H_1 h)^{|P|}$ times the sum over labeled spanning trees of $\prod H(x,y)$. To see this, sum each unrestricted far exponent as a geometric series. Their full product costs at most $e^{2W|S|}$ since each far weight is below $1/2$. A required positive exponent supplies one extra factor $e^{-\sigma d(i,j)/2}$. In a connected monomial choose a spanning tree within each near component and one required far pair for each edge of a tree of components. Assign each scalar endpoint to an active label reading it. The required pairs are distinct. Dropping this restriction after extracting their weights only enlarges the bound. A far pair between labels at distance $d$ has scalar endpoints at distance at least $d-4$, with at most $D_s^2$ choices. Pay $e^{b\ell(P)}$ along the chosen tree. This gives the two displayed terms in $H(x,y)$.

For a fixed root label and $j=|P|\ge2$, summing the other labels in any fixed tree from the leaves costs at most $H_T^{j-1}$. There are $j^{j-2}$ labeled trees, by the Prüfer code, and the unordered distinct labels supply $1/(j-1)!$. Their ratio is at most $e^j$, by the exponential series. For $j=1$ use the empty tree. Choose
$$
 s_*=[24 N_R H_1 H_T e^{3+bR}]^{-1}.
 \tag{16}
$$
At $h=s_*$ the sum over polymers containing one fixed label, with the extra weight $e^{b\ell(P)+(2+bR)|P|}$, is at most $\sum_{j\ge1}(24N_R)^{-j}<1/(12N_R)$. This uses the sum of moduli before the connected monomials are combined. These choices specify a positive threshold independent of volume. All their lattice sums also have elementary upper bounds. For $s>0$, $\sum_v e^{-s d(0,v)}\le(1+8/s)^4$ by $4d(0,v)\ge |v|_1$. Its tail beyond $r$ is at most $(1+16/s)^4/(1+sr/2)$ by spending half the exponential. These bounds can be used directly to choose the integer in (14).

For completeness, use the hard-core connected-graph and rooted-tree bounds of Ethan Sussman and Levent Alpoge with Claude and Codex, outline 1191–1343. The comparison just proved verifies their activity hypothesis here. A polymer $P$ has at most $3N_R |P|$ possible labels in incompatible neighbors. Hence the sum of their weighted activities times $e^{|P'|}$ is at most $|P|$, with a spare factor $e^{|P'|}$. In the formal logarithm the alternating sum over connected incompatibility graphs is bounded in modulus by the spanning-tree count. To see this, toggle the least edge whose endpoints already have a path of smaller edges. The surviving connected sets are trees. Deleting the root of a labeled tree gives the exponential recursion for its children. The displayed incompatible sum bounds that recursion by $e^{|P|}$ at every height. This gives an absolutely convergent connected logarithm, equal to the logarithm of the exact integral by the exponential identity at zero and continuation in the activities. Rooting at a polymer containing the first mark bounds its total marked series. A tree of incompatible polymers adds a distance at most $R$ per joining edge. Thus the individual weights $e^{b\ell(P)+bR}$ pay $e^{b d(0,z)}$ for any two marks that occur in one connected term. [Outline index, chunk 01](sa-index/chunk-01.md)

Extract one mark of each type and set all marks to zero. Terms that survive are linear in each of the two mark parameters. Their total modulus summed over $z$, with the indicated distance weight, is at most $s_*^{-2}$ on $|u|\le s_*$. The two inverse powers remove the two mark fugacities. This argument also allows the two marks on one cell, since they have distinct labels. Cauchy in $u$ bounds the sum of absolute coefficients of each fixed degree $j$, in that same norm, by $s_*^{-2-j}$. The degrees through three in (13) are independent of the original $\epsilon$. On any fixed torus they therefore equal the genuine Taylor asymptotic coefficients, by evaluating at $u=\epsilon$ and using the degree-four tail. Row 1754 (8a) identifies them as $A,0,B,0$. Alternatively reversal of the signed scaling parameter and of all real coordinates removes the odd powers. The sum of the tail at $|\epsilon|\le s_*/2$ proves (12).

For growing rectangles, every fixed marginal of the Gaussian converges by the finite-range series in row 1766 (6). On a fixed finite cluster the local integrals therefore converge by the same Gaussian domination used in (15). The spare activity weight bounds the tail in the number of labels, including repeated polymers in the log. Half of the distance weight bounds the spatial tail since the tree length dominates the maximum distance from the root. At bounded size and distance the coordinate set is finite, and the covariance Taylor series has uniform geometric tails by (14). This proves convergence of the exact connected kernel and its second moment. At fixed $\beta$ the leading and order-one kernels have the same convergence by the massive Gaussian bounds. This proves the bulk assertion without exchanging two uncontrolled limits.

In the notation of row 1754 (8b) one can take
$$
 C_* = 4/(b^2s_*^6),\qquad \beta\ge4/s_*^2 .
 \tag{17}
$$
Indeed $d^2\le2b^{-2}e^{bd}$ and $\beta=\epsilon^{-2}$. The cosine inequality of that row gives
$$
 |y'-y-J_W(\alpha)|\le \alpha^2 C_*/(32y)
$$
for the actual bare step on either group. This estimate is at $V=1$ for the specified readout. The proof constructs no analytic band at other backgrounds.

For a size entirely in integers at either $\alpha=1$ or $2$, take $R=4+1024/\sigma$, where $\sigma^{-1}=43008(24+2\alpha)$ in (14). Splitting the exponent in half bounds the first tail there by $d_0\lambda^{-1}2^{-256}(1+32/\sigma)^4<2^{-120}$. This is below both right-hand bounds. Only the far pairs enter $W$. Hence $2D_s W<1/2$ by (14), and $H_1<2H_0$. Also $N_R<2^{136}$, $bR<129$, $H_T<2^{398}$ and $e^{3+bR}<2^{264}$. For $H_T$ use the counting sum after (16) with $s=\sigma/2-b$. Put $k=40H=75000$. The even Gaussian moment gives
$$
 I\le 1+\sqrt{2M/m}\,2^{k-1}\bigl(1+(k/m)^{k/2}\bigr)<2^{2^{21}}.
$$
Indeed $(k-1)!!\le k^{k/2}$, $2M/m<2^{33}$ and $k/m<2^{43}$. Since $D_s<2^{17}$, $B_{\rm loc}<2^{190}$, a smaller rational choice in (12)–(17) is
$$
 s_\circ=2^{-(2^{38}+1024)} .
$$
These estimates give a large explicit sufficient coupling. They provide no lower bound on the threshold obtainable with sharper estimates.

## What must return at the next scale

**PROVED, conditional on a signed enclosure.** If $0<d_-\le-J_W\le d_+$, (17) gives the bare decrement interval
$$
 y-y'\in[d_-/2,d_++d_-/2],\qquad
 y\ge\max\{s_*^{-2},\,\alpha^2 C_*/(16d_-)\}.
 \tag{18}
$$
With the rational choice $s_\circ$ above, $y\ge2^{2^{41}}$ suffices at $\alpha=1,2$ whenever $d_-\ge15/256$. Indeed $b^{-1}<2^{24}$, $\alpha^2/(16d_-)<5$ and $6(2^{38}+1024)+53<2^{41}$. For the circle at $\alpha=1$, (3) alone gives $d_-=263/4352$, $d_+=79/1280$ in (18), independently of the integer grids. This is a single bare step.

At that explicit threshold the error satisfies $\alpha^2 C_*/(32y)<2^{47+6(2^{38}+1024)-2^{41}}<10^{-9}$. Thus $35446/100000\le y-y'\le35461/100000$ is an explicit bare SU(2) interval at $a=y$, conditional on the integer enclosure. The next scale would need an interval valid on its own input class.

**ARGUED.** The SU(2) induction needs a statement on the actions actually reached from Wilson, or on a specified class containing them with common analytic bounds. Let $T_{\alpha y}$ be the exact normalized straight-path map, keeping the additive constant in the coarse log density. For every admitted $\Phi$ at readout $y\ge y_a$, on both compatible time extents and with the required centre twists, the next step must establish all of the following together.

1. The bulk subtracted transverse Hessian of $T_{\alpha y}\Phi$ exists and defines $y'$. Prove fixed positive numbers $\delta_1,\delta_2$ with $y-\delta_2\le y'\le y-\delta_1$ throughout this class. For example a class with a common signed margin and a common version of (17) would supply these numbers by (18).
2. Put $T_{\alpha y}\Phi$ in the *same* class at $y'$ with specified head coefficient boxes and a bound on the sum of connected remainder interactions, weighted by $e^{\kappa|X|}$ in the rooted $C^2$ norm. State the common control of higher local derivatives or the corresponding estimates along the reached orbit. Already the bare tree symbol $h_\alpha(w)$ in (6) is not a finite-range polynomial. Row 1754 (7) prices the order-$y$ part left outside a fixed loop head.
3. Supply all-background and exterior-uniform fluctuation data for the next conditional law, including the positive margin $\min_B(p_B-\sum_{B'\ne B}q_{BB'} e^{\kappa_f d(B,B')})$ if using the criterion of row 1751. Preserve the unnormalized masses so equality holds for each of the eight twists at the rescaled time. Under row 1751’s neutral transfer hypothesis this preserves the finite-time correction $X$. These data must stay in the stated boxes on repetition. [Row 1751, §§3.1–3.3](gap-cont-ct4-fable.md) · [Row 1754, (5), (7)–(10)](gap-floor-fl1-astra62.md)

To repeat the proof in this note, the first missing estimate concerns the new conditional density. For every activated subset $A'$ one needs a positive $m'$ independent of volume, background and exterior, with
$$
 \Re\!\left[\tfrac12 X^T C'_A(z)^{-1}X
       -\sum_{v\in A'}(Q'_v-S'_{v,\epsilon})\right]\ge m'|X|^2/2
$$
on the covariance discs used for the new slice, together with summable local Taylor remainders. Here primes denote the conditional expansion at the next step. A separate proof of the required connected bounds could also supply the return. The positive plaquette and pin split above treats a bare input at the identity. Its two-mark estimate leaves the other backgrounds and the full output density open. Row 1766's opposite quartic variations exclude a full real $C^2$ neighborhood as the induction class.

## Ladder update

**FL2b, bare step.** The exact coefficients (2), (8), their rational series, and the uniform centered error and bulk limit (12)–(17) have hand proofs in this research text. The two computed SU(2) corrections are negative and differ with the pin. Their enclosure has status ARGUED pending a Lean kernel check. The sign of the U(1) correction for all $\alpha>0$ follows from (4). The scalar arithmetic gives the sharper intervals above.

**FL2 return and FL3.** Row 1766's obstruction on the full real $C^2$ band stands. The reached-action return, including the other backgrounds, remains open. The explicit threshold $2^{2^{41}}$ suffices for a bare step at either tested stiffness. A moderate threshold for a step that can be repeated remains open.

RESULT: Bare SU(2) gives J in [-0.3545983,-0.3544679] at a=y and [-0.3373590,-0.3257469] at a=2y. Both enclosures await Lean verification. The bare finite-coupling error is volume-uniform by (12)–(17). The next-scale return remains open.
