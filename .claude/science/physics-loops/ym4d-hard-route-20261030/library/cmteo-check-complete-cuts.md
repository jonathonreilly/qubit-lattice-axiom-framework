# Row 2329 · A check of the complete-cut counterexample

**Record.** The source revision is `983e0844bdb70e08e556fe441453a76e3a89e301`. In citations below, `LANE` expands to the repository-relative directory `.claude/science/physics-loops/ym4d-hard-route-20261030`. The question is whether row 2328 justifies the two closure decisions in `LANE/FINISH.md:2411`. This is a targeted cross-provider check by Codex.

## Verdicts

**CHECKED (Codex).** The scalar counterexample survives at one common mass. The record's K1 for the actual Wilson inequality and a general K3 for complete cuts exceed the evidence.

| Step | Verdict | Exact scope | Evidence |
|---|---|---|---|
| L1 · Lemma G | HOLDS | Exact for the indicated non-self-conjugate real cosine, including the sign and normalization of the four-pin ratio. | PROVED by an endpoint cofactor before inspecting the scripts. |
| L2 · Uniform growth | HOLDS | \(mr=12,\ \beta=1,\ \alpha=1/4\), cube, every even \(L\ge12\). The five Lean instances check a sufficient rational bound. | PROVED by the hand estimate below. CHECKED by Lean for the listed sizes and constants. |
| L3 · Same-theory separation | HOLDS WITH NARROWER SCOPE | At \(mr=30\) the trace passes on every shape for \(L\ge12\), and (C) fails on sufficiently fine even cubes. At \(mr=12,\ L=12\), the fully doubled shape violates the trace bound. | PROVED by the periodic determinant, shape-corrected sum, exact lower certificate and L1 limit. |
| L4 · K1 for Wilson (C) | FAILS | K1 applies to the generic assertion for gapped comparators. K3 applies to deriving unrestricted (C) from a gap or small trace alone. Wilson (C) is undecided on the running trajectory at any named radius. | CHECKED against the quantifiers of row 2325. PROVED scalar witness at \(mr=30\). |
| L5 · Identity (I) | HOLDS | For \(k\ge2\), a positive covariance sign and an exact **path integral** in the two-end bridge, with smooth representative paths and the temporal links integrated. | PROVED by differentiation, temporal-link conditioning and gauge invariance. |
| L6 · Theorem V | HOLDS | H1–H4 together pay for the good square and its periodic tail, with every eigenvalue counted. The fold also requires absolute sewing on all shapes. | PROVED by stationarity, symmetry and Hilbert–Schmidt squaring. CHECKED rational budgets by Lean. |
| L7 · End of line | HOLDS WITH NARROWER SCOPE | R6 can stop the present variant at H1. Only the integrated pinned response is restated. A class-wide K3, an equivalence to the trace and a pointwise bridge estimate do not follow. | PROVED distinction by L5–L6, the signed average and a two-state example. ARGUED possible direct tool, with no trajectory estimate supplied. |
| L8 · Lemma F | HOLDS | Under (C), each nonzero joint centre character is bounded relative to the fully neutral trace at half time. Radius thresholds remain GUESSED. | PROVED by pairing terms of the character projection. CHECKED the role of the table separately. |

## Rejection criteria fixed before calculation

| Step | What would reject or narrow the claim |
|---|---|
| L1 | A different endpoint coupling after Gaussian integration, a different cosine norm, or a sign or factor error in forming the four-pin ratio. Derive this before opening the source scripts. |
| L2 | A reversed comparison, a constant that fails anywhere in the claimed even range, or a Lean proposition with the wrong argument, index or denominator. Distinguish a finite replay from the uniform proof. |
| L3 | Different parameters, shape or cutoff ranges on the two sides, without an analytic argument giving overlap. Check the trace estimate itself before invoking it. |
| L4 | A K1 for Wilson requires an actual violation on a Wilson quotient at the specified scaling. Test the quantifiers in the radius and the comparator's field space separately. |
| L5 | A mixed action derivative left over, a wrong covariance sign, a changing integration measure, or a gauge-dependent choice affecting the equality. |
| L6 | A missing normalization, an uncontrolled tail on either coordinate, an uncounted sector or multiplicity, or a budget unable to absorb its trace-dependent term. |
| L7 | Identifying two quantities merely because one bounds the other, overlooking the pinned ensemble or path integration, or treating a missing bound as proof that every complete-cut route fails. |
| L8 | Failure of the centre pairing or positivity, an incorrect character projection or contraction factor, or promotion of a guessed sector ratio to a counterexample. |

## L1 · Endpoint cofactor, derived before source comparison

**PROVED (mode convention).** For \(f(n)=\cos(q\cdot n)\) with \(2q\ne0\) modulo the reciprocal periods, character orthogonality gives \(\sum f^2=N_s/2\). The spatial quadratic form divided by this norm is \(s_q=(ma)^2+\sum_i4\sin^2(q_i/2)\). The calculation below uses the test momentum explicitly and applies to each such real mode upon replacing \(s\) by \(s_q\).

**PROVED (own derivation).** Write a slice mode as \(t_i f\) with \(f(n)=\cos(2\pi n_1/L)\). For \(L>2\), summing \(\cos^2=(1+\cos(4\pi n_1/L))/2\) gives \(h=\sum f^2=N_s/2\). With \(s=(ma)^2+4\sin^2(\pi/L)\), the time-difference squares and the interior spatial and mass terms give the following part of the action. Set \(t_0=A,t_k=B\), collect the \(n=k-1\) interior amplitudes in \(v\), and discard only terms depending on a single end:
\[
 \tfrac{\beta h}{2}\{v^tD_nv-2(Ae_1+Be_n)^tv\},\qquad
 D_n=\operatorname{tridiag}(-1,2+s,-1).
\]
The Gaussian integral adds \(\beta h(Ae_1+Be_n)^tD_n^{-1}(Ae_1+Be_n)/2\) to the log kernel, plus a pin-independent determinant. Other orthogonal real modes decouple. The cofactor for \((D_n^{-1})_{1n}\) is 1: the minor has diagonal \(-1\) and is triangular, and its cofactor sign cancels its determinant sign (empty minor for \(n=1\)). Writing \(d_n=\det D_n\), expansion gives \(d_0=1, d_1=2+s, d_n=(2+s)d_{n-1}-d_{n-2}\). Thus \(d_n=U_n(1+s/2)=\sinh((n+1)w)/\sinh w\) by the recurrence and its two initial values, with \(\cosh w=1+s/2\). The mixed term is \(+\beta (N_s/2)AB/d_{k-1}\). The four-pin difference at \((A,A',B,B')=(\alpha,-\alpha,\alpha,-\alpha)\) multiplies that coefficient by \(4\alpha^2\), giving \(\log CR=2\beta N_s\alpha^2\sinh w/\sinh(kw)\) exactly. The real-mode norm must be adjusted for a constant or Nyquist cosine; neither is the selected pin. For a single time step the edge itself gives the same formula with \(U_0=1\).

**CHECKED (Codex, subsequent comparison).** Row 2328 uses the classical Dirichlet solution and summation by parts. Its script eliminates the full spatial Hessian numerically on small boxes. The cofactor above works symbolically for arbitrary \(k\) and gives the same coefficient. The Chebyshev convention also agrees with the standard formula at \(z=e^w\). [Row 2328, lines 108–122](../library/cmteo-complete-cuts.md#L108) · [gauss_check.py, lines 16–48](../ym4d-cmteo-complete-cuts/gauss_check.py#L16) · [NIST DLMF, Eq. 18.5.2](https://dlmf.nist.gov/18.5.E2)

## L2 · The bound for every even \(L\ge12\)

**PROVED (check of the source method).** Here \(\beta=1,\ \alpha=1/4,\ mr=12,\ a=r/L\). Write \(s=(12/L)^2+4\sin^2(\pi/L)\). Then \(s\le13\), and \(\sin x\le x,\ \pi<22/7\) give \(L^2s\le8992/49\). The latter bound on \(\pi\) follows, for instance, by integrating \(x^4(1-x)^4/(1+x^2)\) from zero to one, which gives \(22/7-\pi>0\). Concavity of \(\operatorname{arsinh}\) makes \(\operatorname{arsinh}(t)/t\) decreasing. For \(t=\sqrt{s}/2\le\sqrt{13}/2<1.803\), we have \(\sinh(1.351)<1.803\) and \(1.351>0.749(1.803)\). Thus \(0.749\sqrt{s}\le w=2\operatorname{arsinh}(t)\le\sqrt{s}\). This supplies a little more precision than the source's quoted \(\operatorname{arsinh}(1.803)>1.35\), whose rounded lower bound alone is insufficient to justify \(0.749\).

Consequently \(kw\le\sqrt{8992/49}/2<6.78,\ \sinh(kw)<881/2<441\), and \(\sinh w\ge w\ge0.749(12/L)>8.98/L\). L1 gives \(\log CR\ge 8.98 L^2/(8\cdot441)\ge L^2/393>L^2/400\). In particular this exceeds \(\log(65/64)<1/64\) throughout the claimed range. The decimal constants here are rationals. For the transcendental comparisons use \(P_n(x)=\sum_{j=0}^n x^j/j!\) and
\[
 e^x\le P_n(x)+\frac{x^{n+1}}{(n+1)!}\frac1{1-x/(n+2)}\qquad(0\le x<n+2).
\]
This follows by bounding all successive tail ratios by \(x/(n+2)\). The rational upper bounds are \(e^{1.351}<3.863\), with \(3.863-1/3.863<2(1.803)\), and \(e^{6.78}<881\). All comparisons used here are cleared-denominator tests in § Lean replay. [Row 2328, lines 124–136](../library/cmteo-complete-cuts.md#L124) · [R2329.lean, handConstants](../ym4d-cmteo-check-complete-cuts/R2329.lean#L20)

**PROVED (own check of the Lean encoding).** Put \(u_n=U_n(1+t/2),\ u_{-1}=0,\ v_n=u_n-u_{n-1}\). The determinant recurrence gives \(v_{n+1}=v_n+t u_n,\ u_{n+1}=u_n+v_{n+1}\), starting at \((1,1)\). Both are polynomials in \(t\) with nonnegative coefficients, hence nondecreasing for \(t\ge0\) (strict for \(u_n,\ n\ge1\)). Induction with \(t=\sigma/M,\ \sigma=8992,\ M=49L^2\) identifies the two natural numbers in \(\mathrm{UV}\) with \(M^n(u_n,v_n)\). The Boolean compares \(M^{k-1}u_{k-1}\) to \(50LM^{k-1}\) in the required direction. At the actual \(s\) the desired bound is *equivalent* to \(U_{k-1}(1+s/2)\le50L\). The Lean comparison uses the larger argument \(t\) and is **sufficient** for that bound. It certifies exactly \(L=8,16,32,64,128\). The negative control rejects the coefficient 30 at the last three sizes for the rational surrogate. It tests the sensitivity of that certificate. [R2328.lean, lines 16–33](../ym4d-cmteo-complete-cuts/R2328.lean#L16) · [negative control, lines 24–33](../ym4d-cmteo-complete-cuts/R2328_negcontrol.lean#L24)

## L3 · A common mass, box family and time

**PROVED (own trace derivation).** Let \(M=mr>0,\ L_i\in\{L,2L\}\), and use centered integer spatial momenta \(n_i\) modulo \(L_i\). Each real normal coordinate has \(s_n=(M/L)^2+\sum_i4\sin^2(\pi n_i/L_i)\) and \(\cosh w_n=1+s_n/2\). Counting each momentum once counts exactly the real dimension, including the two real coordinates in each non-self-conjugate Fourier pair. Sew a single real Gaussian coordinate periodically at time \(t\). Its quadratic form has eigenvalues \(2\cosh w-2\cos(2\pi j/t)\), \(0\le j<t\). Their product is \(e^{tw}(1-e^{-tw})^2\), by factoring each term and multiplying over the \(t\)-th roots of unity. Gaussian integration therefore gives a per-step factor to the power \(t\), times \((1-e^{-tw})^{-1}\). The product of the per-step factors is \(\lambda_0\), by taking the \(t\)-th root as \(t\to\infty\). Thus
\[
 1+\theta_B(t)=\prod_n(1-e^{-t w_n})^{-1},\qquad
 \theta_B(t)\ge\sum_n e^{-t w_n}.
\]
In particular the smallest excitation energy per unit physical time is \(w_0/a\) (read the leading nonconstant exponential), tending to \(m\). This derivation also fixes the normalization and multiplicities for the bounds below.

**PROVED (error at \(mr=12\)).** The source gives a numerical guide for two *cubes*. Its all-shape target at this mass actually fails for the admitted even size \(L=12,\ B=(2L)^3,\ 2k=12\). To see it, keep just \(-5\le n_i\le5\), which are distinct momenta on the spatial 24-torus. With \(N=\sum n_i^2\), the sine upper bound gives \(2\cosh w_n\le b/d,\ d=1764,\ b=3d+121N\). If \(x=2\cosh w\), tripling \(w\) sends \(x\) to \(x^3-3x\), and doubling sends it to \(x^2-2\). All are increasing for \(x\ge2\). Apply one tripling and two doublings to \(b/d\) to obtain \(D_{12}/d^{12}\). Then
\[
 e^{-12w_n}>\frac1{2\cosh(12w_n)}\ge\frac{d^{12}}{D_{12}}.
\]
The integer sum of \(\lfloor 10^{12}d^{12}/D_{12}\rfloor\) over these modes is \(297595619\), counting the two signs of each nonzero coordinate. The kernel checks \(4096\) times this sum exceeds \(10^{12}\). The trace lower bound above therefore gives \(\theta_B(12)>297595619/10^{12}>1/4096\). This refutes the all-shape, all-even-\(L\ge12\) reading at \(mr=12\). It leaves the fine-mesh limit at that mass undecided. [Row 2328, lines 138–145, 232–234 and 396–399](../library/cmteo-complete-cuts.md#L138) · [R2329.lean, traceAtTwelve](../ym4d-cmteo-check-complete-cuts/R2329.lean#L59)

**PROVED (corrected uniform bound at \(mr=30\)).** In the source estimate, the bound involving \(16|n|^2/L^2\) with integer mode labels applies to a cube. A doubled direction contributes the lower bound \(4n_i^2/L^2\). Also the quoted \(0.749\) comparison is derived for \(s\le13\), for which \(ma\le1\) suffices. The following bound works for **all four shapes, all integer \(L\ge12\), and \(t=2\lfloor L/2\rfloor\)**. We have \(s_n\le12+(30/12)^2\), so \(\sqrt{s_n}/2\le9/4\). Because \(e^{3/2}<9/2\) gives \(\sinh(3/2)<9/4\), concavity as in L2 gives \(w_n\ge(2/3)\sqrt{s_n}\). In particular \(w_0/a\ge 2m/3\). On the centered half interval \(\sin(\pi |n_i|/L_i)\ge 2|n_i|/L_i\), so \(L^2s_n\ge 30^2+4|n|_2^2\). Since \(t/L\ge12/13\), \(\sqrt{A^2+B^2}\ge(A+B)/\sqrt2\), and \(|n|_2\ge |n|_1/\sqrt3\),
\[
 t w_n\ge\frac{12}{13}\frac23\left(\frac{30}{\sqrt2}+\frac{2|n|_1}{\sqrt6}\right)
 >13+\tfrac12 |n|_1 .
\]
Write \(H=\log(1+\theta_B(t))\). Use \(-\log(1-u)\le u/(1-u)\) and extend the momentum sum to \(\mathbb Z^3\). The geometric sum has ratio \(e^{-1/2}<8/13\) by the first three Taylor terms of \(e^{1/2}\). Thus
\[
 H \le \frac{1}{e^{13}-1}
 \left(\frac{1+e^{-1/2}}{1-e^{-1/2}}\right)^3
 <\frac{75}{e^{13}-1}<\frac1{4097}.
\]
Indeed \(e>8/3\) by the exponential series, and \((8/3)^{13}>75\cdot4097+1\). Now \(e^H\le1/(1-H)\) gives \(\theta_B(t)<1/4096\). Literally all \(L\), without any lower cutoff, would be false. At \(L=2,\ B=4^3,\ t=2\), each \(e^{w_n}<2+s_n\le239\), so \(\theta_B(2)\ge\sum_n e^{-2w_n}>64/239^2>1/4096\). Fine-mesh uniformity suffices for the question. [Row 2328, lines 138–144](../library/cmteo-complete-cuts.md#L138) · [R2329.lean, traceConstants](../ym4d-cmteo-check-complete-cuts/R2329.lean#L30)

**PROVED (own limit from L1).** On the cube put \(W=\sqrt{M^2+4\pi^2}\). Since \(L\sin(\pi/L)\to\pi\) and \(\operatorname{arsinh}(v)/v\to1\), \(Lw\to W,\ L\sinh w\to W,\ kw\to W/2\). Thus
\[
 \lim_{L\to\infty}\frac{\log CR}{L^2}
 =2\beta\alpha^2\,\frac{W}{\sinh(W/2)}>0 .
\]
The even subsequence alone suffices. At the **same fixed \(mr=30,\ \beta=1,\ \alpha=1/4\)** the target holds on every shape for \(L\ge12\), and (C) fails on the cube for every sufficiently fine even mesh. One failing shape refutes the conjunction over shapes. This conclusion follows from the formula in the source, although its scaling table only samples \(mr=4,8,12\). [Row 2328, lines 116–120, 135–144](../library/cmteo-complete-cuts.md#L116)

## L4 · What the counterexample excludes

**PROVED (scope check).** The quantified subject of row 2325 is the four-dimensional SU(2) Wilson transfer on its full gauge quotient at a calibrated physical side. A real scalar with Lebesgue integration has a different slice space, action and transfer. Field values bounded by \(1/4\) put the *test pins* in a bounded set. All intermediate scalar variables still have their Gaussian laws. Continuity and full support also give positive-measure neighborhoods of any strict violation. The scalar is a fair test of an inference that uses only a gap, or only small normalized excited trace and general positive-kernel structure. L3 disproves even the implication from *both* inputs to (C). The reverse sufficient implication follows from row normalization and stationarity as in row 2325. Thus (C) is strictly stronger in this comparator class. A derivation using a Wilson-specific premise is outside the refuted class. [Row 2325, lines 119–129](../library/cmteo-check-sources.md#L119) · [row 2328, lines 80–94, 147–163](../library/cmteo-complete-cuts.md#L80)

**CHECKED (Codex, kill decision).** **K1** applies to the universal comparator assertion or to a method's explicit input that (C) holds for every such gapped field. **K3** applies to the proof style that requires deriving unrestricted (C) from just those generic inputs. There is **no established kill of Wilson (C)** at even one fixed \(r\) on the running trajectory, hence none at every \(r\). Even a proved failure at a particular radius would leave other permitted radii to check for an existential choice of \(r\). The fixed-box cold-coupling test varies \(\beta\) at fixed \(D\), a different quantifier. The compact massive U(1) argument is unnecessary for the proved scalar separation. It would need uniform control of the compact measure and defects to supply a compact gauge example. Even that example would establish no SU(2)-specific violation. [Row 2325, line 148](../library/cmteo-check-sources.md#L148) · [row 2328, lines 157–163, 184–192, 230–240](../library/cmteo-complete-cuts.md#L157)

**PROVED (own quotient check).** For a literal transplant of the two opposite signs of a single Cartan cosine, the constant SU(2) Weyl rotation \(i\sigma_2\) conjugates \(\sigma_3\) to \(-\sigma_3\). Acting on every site of the slice converts one pin to the other if the other links are the identity (or the entire Cartan field is sign reversed). They then define the same point of the quotient and their four-pin ratio is exactly one. Inequivalent pins still admit a substantive question. **ARGUED** in row 2328, the Nielsen–Olesen calculation challenges dominance of a coherent abelian saddle for large pins. Its continuum Hessian gives neither an upper nor a lower estimate on the integrated Wilson kernel for general inequivalent pins. **GUESSED** flux scales are treated under L8. [Row 2328, lines 165–192](../library/cmteo-complete-cuts.md#L165) · [no_threshold.py, lines 1–7](../ym4d-cmteo-complete-cuts/no_threshold.py#L1)

## L5 · Mixed boundary derivative of the slab

**PROVED (direct differentiation, same identity as the source).** Use the positive action \(S\), including \(\beta\), and weight \(e^{-S}\). Lift each boundary orbit to link representatives. In a \(k\)-step product with \(k\ge2\), count the two spatial end potentials with half weight for symmetric transfer, and each interior spatial potential once. Assign the first and last sets of time-like plaquettes to \(S_f(x,z_1,h_0)\) and \(S_l(z_{k-1},y,h_{k-1})\), respectively, along with the corresponding exterior half potentials. Put the remaining terms in \(S_m\). Here \(h_j\) denotes the temporal links of step \(j\). No plaquette touches both exterior slices. For \(k=2\) the two terms share the interior spatial slice; their temporal links are still distinct. A purely one-end term drops from the covariance. With \(\nu\) the product Haar probability of all interior spatial and temporal links, \(F(s,u)=\log\int e^{-S(x_s,z,h,y_u)}d\nu\) obeys
\[
 \partial_s F=-\mathbb E S_s,\qquad
 \partial_u\partial_s F=-\mathbb E S_{su}+\operatorname{Cov}(S_s,S_u)
 =+\operatorname{Cov}^{x_s,y_u}(\partial_s S_f,\partial_u S_l).
\]
The differentiations are legitimate for smooth representative paths on the compact finite lattice. If the action is written as \(\beta A\), the last covariance of derivatives of \(A\) carries \(\beta^2\). Integrate the derivative over the unit square with \(x_0=x',x_1=x,y_0=y',y_1=y\). Its corners give \(F(1,1)+F(0,0)-F(1,0)-F(0,1)=\log CR\).

**PROVED (link integration and quotient).** Alternatively integrate each group \(h_j\) at fixed adjacent spatial slices first. The one-step weight is smooth and strictly positive, and its effective action is minus its logarithm. Its boundary derivative is the conditional mean of the original derivative. Conditional on all spatial slices the first and last groups of temporal links are independent, so their conditional cross covariance vanishes. The law of total covariance recovers exactly the formula above with the effective derivatives. Separate endpoint gauge transformations extend to changes of interior and temporal Haar variables. This gives the same \(F\) at each endpoint orbit, without gauge fixing or an endpoint Jacobian. Smooth paths exist in the product of SU(2)'s between any chosen representatives. The integrated mixed derivative depends only on the four endpoint orbits. The insertions occupy layers \([0,1]\) and \([k-1,k]\), with macroscopic separation \(r/2-O(a)\). For \(k=1\) the one-step action generally has a mixed derivative. [Row 2328, lines 10–18 and 68–78](../library/cmteo-complete-cuts.md#L68)

## L6 · Theorem V, including the periodic tail

**PROVED (re-derived following the note).** Normalize \(\int\Omega^2 dx=1\), write \(d\pi=\Omega^2 dx\), \(p=K/(\lambda_0^k\Omega(x)\Omega(y))\). The eigenfunction equation gives row mass one. Self-adjointness gives symmetry and then stationarity. Put \(q=\pi(G^c)\), \(b_x=\int_{G^c}p(x,y)d\pi(y)\), \(a_x=1-b_x\), and \(b=\int_G b_x d\pi(x)\). Stationarity gives \(b\le q\). Let \(A=\int_G a_x d\pi(x)=1-q-b\), so \(1-2\eta\le A\le1\) by H3. Write \(c=1+\varepsilon\). H1 and its reciprocal, obtained by interchanging two pins, give on \(G^3\)
\[
 c^{-1}a_xp(x',y)\le p(x,y)a_{x'}\le c\,a_xp(x',y)
\]
by integrating the cross-multiplied inequality over \(y'\in G\). Now integrate \(x'\in G\). Symmetry gives \(\int_Gp(x',y)d\pi(x')=a_y\), hence \(c^{-1}a_xa_y\le p(x,y)A\le c a_xa_y\). H2 yields
\[
 \frac{(1-\eta_1)^2}{1+\varepsilon}\le p(x,y)\le\frac{1+\varepsilon}{1-2\eta}\quad (x,y\in G).
\]
With \(\varepsilon=1/128,\ \eta_1=1/1024,\ \eta=1/16384\) the lower and upper deviations are bounded by \(\delta_1=1-(1023/1024)^2(128/129)\) and \(\delta_2=(129/128)(8192/8191)-1\). Each is at most \(1/100\).

**PROVED (tail budget).** Use \(R=(G\times G)^c\), with product measure \(\pi^2=\pi\otimes\pi\). Then \(\pi^2(R)=2q-q^2\), whereas \(\int_R p\,d\pi^2=q+b\), by partitioning on the first coordinate. Thus
\[
 \int_R(p-1)^2\,d\pi^2=\int_R p^2\,d\pi^2-q^2-2b
 \le2\int_{G^c}p_{2k}(x,x)\,d\pi(x)=2\tau .
\]
The inequality covers \(R\) by its two coordinate strips and uses symmetry and composition \(p_{2k}(x,x)=\int p(x,y)^2 d\pi(y)\). With \(\eta_{\rm per}\) the *actual* single-slice bad probability in the sewn \(2k\)-torus, \(\tau=\operatorname{Tr}(1_{G^c}T^{2k})/\lambda_0^{2k}=(1+\theta)\eta_{\rm per}\). This is where H4 pays for rare pins amplified by \(p^2\).

**PROVED (all states).** Multiplication by \(\Omega\) is unitary from \(L^2(\pi)\) to the slice \(L^2(dx)\). It conjugates the operator with kernel \(p\) to \(T^k/\lambda_0^k\), and the constant kernel 1 to the ground-state projection. Their squared Hilbert–Schmidt distance gives \(\int(p-1)^2d\pi^2=\sum_{n\ge1}(\lambda_n/\lambda_0)^{2k}=\theta\), including multiplicities. With \(d=\max(\delta_1,\delta_2)\), the two pieces give \((1-2\eta_{\rm per})\theta\le d^2+2\eta_{\rm per}\). The denominator is positive at the H4 ceiling \(1/32768\). Inserting \(d\le1/100\) gives \(\theta\le1/4096\). The three rational comparisons are exactly delta1, delta2 and variantBudget in the replay. With all four shapes, eigenvalue monotonicity for odd \(D\) and absolute Haar sewing, the one-axis folds sum to at most \((8+4+2+1)2/4096=30/4096<1/100\). This is a conditional Wilson result throughout. [Row 2328, lines 258–287](../library/cmteo-complete-cuts.md#L258) · [R2328.lean, lines 39–46](../ym4d-cmteo-complete-cuts/R2328.lean#L39) · [row 2325, lines 15–23](../library/cmteo-check-sources.md#L15)

## L7 · What ends under the stopping rule

**PROVED (identity and its limits).** For specified \(G\), H1 is *exactly* a bound by \(\log(129/128)\) on the signed double path integral in L5, uniformly over quadruples of endpoints in \(G\). Swapping one pair gives the absolute-value bound on the integral. The interior of either path can leave \(G\). The integral can exhibit cancellations and its integrand depends on the path velocities. Reparametrizing a path can increase those velocities on a short interval while preserving the integral. Therefore (I) identifies a finite difference of a pinned slab free energy with an integrated boundary response. It gives neither a pointwise bound on a specified pair of insertions in each bridge nor an identity with a vacuum two-point function or with \(\theta\). The exact average that *does* equal \(\theta(2k)\) is the squared two-end **density** defect in L6. The broader wording “any pi-average of the cross-ratio defect” does not follow. For example, averaging the **signed** \(\log CR\) against four independent \(\pi\)-pins gives zero by swapping \(x,x'\) on a compact strictly positive kernel, including kernels with positive excited trace. [Row 2328, lines 68–78, 253–256 and 320–331](../library/cmteo-complete-cuts.md#L253)

**PROVED (own separation of H1 from the trace).** For a two-state vacuum law \(\pi=(1-q,q)\), let the lag kernel be \(P=(1-u)\Pi+uI\), \(0<u<1\), where \(\Pi\) samples \(\pi\). Its positive symmetric density against \(\pi\) is \(1-u+u\,1_{x=y}/\pi(y)\). For \(G\) the common state, H1 holds with \(CR=1\), H2 escape is \((1-u)q\), and H3 has bad mass \(q\). Both probabilities can be arbitrarily small. The nonconstant eigenvalue of \(P\) is \(u\), so the excited trace at twice the lag is \(u^2\), above budget for any \(u>1/64\). H4 carries information that H1 can miss even on a high-probability \(G\). This example distinguishes logical statements. It makes no Wilson estimate.

**ARGUED (tool and closure).** A connected-cluster expansion of the pinned slab's \(\log K\) is an identifiable way to estimate H1 directly. Terms meeting just one face cancel in the mixed boundary difference. An absolutely convergent bound on the sum of the four differences of clusters touching both faces, uniform in allowed endpoints, would estimate H1 without resolving the spectrum. It must pay for all positions on the faces and remain small on the physical slab as the cutoff shrinks. Row 2328 supplies no such estimate on the running Wilson family. Even its success on \(G\) would leave the escape and periodic-tail bounds to establish. Conversely H1–H4 *together* are logically sufficient for the trace by L6. This one-way implication alone gives neither equivalence nor a comparison of proof difficulty. [Row 2328, lines 320–343](../library/cmteo-complete-cuts.md#L320)

**CHECKED (Codex, steering verdict).** H1 is the first unsupplied estimate for an appropriate \(G\) at the proposed scale. Under the note's explicit R6 convention, treating an integrated pinned covariance at physical separation as a stopping obligation supports shelving **this version, with the present inputs**. If “restatement” means the original excited trace itself, or a pointwise physical two-point estimate already required elsewhere, the assertion fails. K3 is warranted for the specific gap-only, unrestricted-pin proof style falsified in L3–L4. An administrative stop for the present variant can be recorded with that narrow scope. There is no failed necessary test here for *every* good-set variant, no disproof of H1 on Wilson theory and no exclusion of complete cuts as a class. [Row 2328, lines 95–102, 295–310, 327–331](../library/cmteo-complete-cuts.md#L95) · [ledger decision, row 2328](../FINISH.md#L2411)

## L8 · Flux sectors and their normalization

**PROVED (one involution, source argument).** A spatial centre sheet changes the sign on links crossing one periodic cut. The signs cancel in spatial plaquettes, and also in temporal plaquettes when the same sheet is applied on every slice. Haar and the gauge quotient respect the transformation. Therefore \(K(gx,gy)=K(x,y)\) and the unitary involution commutes with \(T\). Put \(A=K(x,x)>0,\ B=K(x,gx)>0\). At \(x'=y'=gx,\ y=x\), (C) gives \((A/B)^2\le c=65/64\). The two parity kernels on the diagonal are \((A+B)/2\) and \((A-B)/2\). Thus the odd/even comparison has factor
\[
 \rho_*=\frac{\sqrt c-1}{\sqrt c+1}
       =\tanh\!\left(\frac{\log c}{4}\right).
\]
The projected transfer is positive since it is a product of commuting positive \(T^k\) and an orthogonal projection. Integrating its continuous diagonal gives the sector trace. The kernel's rational endpoint comparisons bracket \(\rho_*\); the endpoint comparisons are strict at both decimal test values (an equality of their rational Möbius ratio with the irrational \(\sqrt{65}/8\) is impossible). [Row 2328, lines 194–209](../library/cmteo-complete-cuts.md#L194) · [R2328.lean, lines 35–37](../ym4d-cmteo-complete-cuts/R2328.lean#L35)

**PROVED (own completion for the joint sectors).** The even space of one sheet contains several flux sectors. To compare to the *fully neutral* sector let \(H=(\mathbb Z_2)^3\), \(A_h=K(x,hx)\) and \(\chi_e(h)=(-1)^{e\cdot h}\) for \(e\ne0\). Choose \(g\) with \(\chi_e(g)=-1\). Apply (C) to \((x,gx,hx,ghx)\). Simultaneous centre invariance gives \((A_h/A_{gh})^2\le c\). Pair \(h\) with \(gh\), taking \(\chi_e(h)=+1\). For each pair \(A_h-A_{gh}\le\rho_*(A_h+A_{gh})\). Sum and divide by \(|H|\): the two sides are precisely \(K_e(x,x)\) and \(\rho_*K_0(x,x)\) by the character formulas for \(P_e,P_0\). Integrate using the same quotient measure. Thus \(\operatorname{Tr}(T^kP_e)\le\rho_*\operatorname{Tr}(T^kP_0)\) for every nonzero joint flux, on each shape under (C). The single-sheet computation in the source needed this additional pairing for its last assertion.

**GUESSED (source's numerical interpretation).** The table uses a single torelon weight at half time as a guide to a sector ratio, and three full-time weights as a guide to a contribution to the excited trace on the cube. The two times belong in these respective comparisons. The denominator of the actual ratio contains all neutral excitations and its numerator all excitations with the chosen flux. Even an exact lowest relative flux energy would give the lower bound from that state *divided by* the normalized neutral trace. A small modeled contribution cannot certify an upper bound on the ratio. The row at 3.4 itself is still slightly above the threshold in the table. Failure near 3.0–3.2 and disappearance of this particular indication at larger radii are model-dependent readings. No table entry establishes a violation or a pass of Wilson (C). The proof of F uses none of the entries. [Row 2328, lines 211–226](../library/cmteo-complete-cuts.md#L211)

## Lean replay

**CHECKED by Codex with Lean 4.36.0**, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, on the Mac mini. The SSH alias failed to resolve from this checkout. The replay ran directly on the Mini in the assigned SSD folder `r2329`, with `lean -j1 -M 4000` and no external Lean dependencies. The sparse checkout lacked the preflight helper's Python import. Supplying the pinned copy in scratch allowed preflight to pass. Each reported run below started with 69 percent free according to `memory_pressure -Q`. The supplied files were replayed byte-for-byte. All accepted certificates use plain `decide`. The Python guide scripts were inspected for method and scope and were not rerun.

**Supplied positive file**, exit 0, SHA-256 `d8c200998f7f0e183736e1d25b8c80f7ea869c13ece7ef705b02e767b6e4f11c`. Verbatim combined output follows. [Source](../ym4d-cmteo-complete-cuts/R2328.lean) · [transcript](../ym4d-cmteo-check-complete-cuts/R2328.out)

```text
'Row2328.gauss_L8' does not depend on any axioms
'Row2328.gauss_L16' does not depend on any axioms
'Row2328.gauss_L32' does not depend on any axioms
'Row2328.gauss_L64' does not depend on any axioms
'Row2328.gauss_L128' does not depend on any axioms
'Row2328.rhoStar_lower' does not depend on any axioms
'Row2328.rhoStar_upper' does not depend on any axioms
'Row2328.delta1' does not depend on any axioms
'Row2328.delta2' does not depend on any axioms
'Row2328.variantBudget' does not depend on any axioms
'Row2328.foldBudget' does not depend on any axioms
```

**Supplied negative control**, exit 1 as intended, SHA-256 `5b66d296423fb491f4cfc6bf3698b2e39913cf578688f96793a3c2ceceada4e8`. Verbatim combined output follows. [Source](../ym4d-cmteo-complete-cuts/R2328_negcontrol.lean) · [transcript](../ym4d-cmteo-check-complete-cuts/R2328_negcontrol.out)

```text
R2328_negcontrol.lean:31:49: error: Tactic `decide` proved that the proposition
  gaussLower 32 = true
is false
R2328_negcontrol.lean:32:49: error: Tactic `decide` proved that the proposition
  gaussLower 64 = true
is false
R2328_negcontrol.lean:33:49: error: Tactic `decide` proved that the proposition
  gaussLower 128 = true
is false
```

**Negative-control truth values**, exit 0. The original negative source has no axiom-print commands. A separate replay kept its coefficient 30, changed exactly the three rejected Boolean conclusions to `false`, and printed axioms after each theorem. The names match the original. Verbatim combined output follows. [Exact source transformation](../ym4d-cmteo-check-complete-cuts/control-truth-values.awk) · [transcript](../ym4d-cmteo-check-complete-cuts/ControlTruthValues.out)

```text
'Row2328.gauss_L8' does not depend on any axioms
'Row2328.gauss_L16' does not depend on any axioms
'Row2328.gauss_L32' does not depend on any axioms
'Row2328.gauss_L64' does not depend on any axioms
'Row2328.gauss_L128' does not depend on any axioms
'Row2328.rhoStar_lower' does not depend on any axioms
'Row2328.rhoStar_upper' does not depend on any axioms
'Row2328.delta1' does not depend on any axioms
'Row2328.delta2' does not depend on any axioms
'Row2328.variantBudget' does not depend on any axioms
'Row2328.foldBudget' does not depend on any axioms
```

**New arithmetic certificates**, exit 0, SHA-256 `27c42045dca99672b39ae7de6cbe195dd0a84272e18c3e6f7fbaab68de64496c`. An initial rational-arithmetic draft did not reduce under plain `decide`. The delivered version clears positive denominators in natural numbers. The first two theorems check rational bounds used in L2–L3, the third checks the one-particle lower sum, and the last output line is its integer value from kernel reduction. The analytic identifications are proved in the text. Verbatim combined output follows. [Source](../ym4d-cmteo-check-complete-cuts/R2329.lean) · [transcript](../ym4d-cmteo-check-complete-cuts/R2329.out)

```text
'Row2329.handConstants' does not depend on any axioms
'Row2329.traceConstants' does not depend on any axioms
'Row2329.traceAtTwelve' does not depend on any axioms
297595619
```

RESULT: PROVED the bounded-pin scalar counterexample and the same-parameter separation at mr=30. At mr=12 the all-shape trace claim fails on the fully doubled L=12 box. PROVED (I), Theorem V and the joint-sector Lemma F in their stated conditional domains. K1 excludes the generic gapped-field assertion. K3 excludes deriving unrestricted (C) from a gap or small trace alone. Neither Wilson (C) nor the complete-cut style as a whole is refuted. The first unproved step for the proposed variant is H1 on a suitable good set at fixed physical scale on the running Wilson family, with H2–H4 also outstanding.
