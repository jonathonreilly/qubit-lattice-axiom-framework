# Check 0 of PLAN 2564.1 (FINISH row 2565)

Checker: Claude Opus 5.6, maximum effort, fresh session, not the author (author: gpt-6.3-astra).
Labels: PROVED (complete written proof here), CHECKED (by whom), ARGUED, GUESSED, CITED (file:line).
Paths: PLAN = LANE/library/next-plan-2564-astra63.md. Scratch and Lean files: ./check-2565/.

Status line: COMPLETE. The verdicts are in section H. Section I is segregated and unchecked.

Short answer. No claim of PLAN 2564.1 fails. The proved input holds. The implication holds, conditional on the listed imports. S is open.
By the rules in force the literal S run may go. My advice is to have section I checked first: it argues that S is false for every r, m and K.

## A. Own derivation, written before reading PLAN §5

What I had read when this section was written: PLAN lines 1-156 (decision, definitions (1)-(3), the
statement (S), the run bodies, the rule after the returns), the brief it answers, and nothing of §5
except its headings. Everything here is derived from the definitions in §1.3.

### A.1 Set-up as I read the definitions

* Lattice (Z/T)^4, SU(2) = unit S^3, V = beta sum_p (1 - (1/2)ReTr U_p). h = all temporal links.
  mu_h = Z_h^{-1} e^{-V(h,U)} prod_{spatial e} dU_e on M = (S^3)^{3T^4}. It is defined for every h by a smooth
  positive density, and the marginal of h has density Z_h/Z. The rows t are coupled cyclically, so the
  "seam" t = T-1 -> 0 is an ordinary bond: V given h has spatial plaquettes (four links of one row)
  and temporal plaquettes (the two links (t,x;j), (t+1,x;j) and two fixed temporal links).
* Tangent vectors w_e = i omega_e.sigma, |w_e| = |omega_e| is the unit-sphere norm.
  H = h0 + i h.sigma, K = k0 + i k.sigma.  [w,H] = -2i (omega x h).sigma and
  (Bw)_e = (1/2)ReTr([w_e,H_e]K_e) = 2 (omega_e x h_e).k_e = 2 omega_e.(h_e x k_e).
  So B reads one colour component of w_e, along n_e = h_e x k_e/|h_e x k_e|, and |Bw| <= 2|w|.

### A.2 The invisible sector (own proof, SU(2))

Let N = {w : Bw = 0 a.e.}. B acts link by link, so N is closed under restriction of components to any set
of links or rows.

1. (Bochner) On the product of unit spheres, integral(|dw|^2+|delta_h w|^2) = integral(|grad w|^2 +
   (Ric+Hess V)(w,w)), Ric = 2. For one plaquette the second derivative of (1/2)ReTr of the product along
   geodesics is at most (sum |w_i|)^2 in absolute value. A spatial link lies in 4 spatial plaquettes (4 variable
   links) and 2 temporal plaquettes (2 variable links), so |Hess V(w,w)| <= beta(4*4+2*2)|w|^2 = 20 beta|w|^2.
2. (Pointwise variation) Off the null set h x k = 0 let n = h x k/|h x k|. For w with w.n = 0 and any derivative X
   in the variables of the loops, n.(Xw) = -w.(Xn). At H the direction (0,n) is a unit tangent vector of S^3 (n.h = 0)
   and Xn = n x k/|h x k|; at K likewise Xn = h x n/|h x k|. With theta the angle between h and k and w in their plane,
   |w.X_H n|^2 + |w.X_K n|^2 >= [(w.k_perp)^2 + (w.h_perp)^2]/sin^2(theta) >= |w|^2 (1-|cos theta|)/sin^2(theta)
   = |w|^2/(1+|cos theta|) >= |w|^2/2.
3. Every one of the 4l links of the H loop occurs once in it and not in the K loop, and moving one link moves H by an
   isometry of the sphere; e itself is in neither loop, and a cross derivative d_f w_e (f != e) is an ordinary
   derivative of a coefficient. So sum_f |d_f w_e|^2 >= 4l*(1/2)|w_e|^2 = 2l|w_e|^2 a.e., with w allowed to depend on
   every link, and Q(w) >= (2l/beta - 20 + 2/beta)||w||^2 =: kappa ||w||^2 on N; kappa >= 2 beta - 16 for
   l = ceil((1+beta)^2).
4. (Rows) Two adjacent rows are coupled in Q only by the mixed second derivatives of the temporal plaquettes, so
   |Q(w_t,w_{t+1})| <= ||w_t|| ||w_{t+1}||, and rows at distance >= 2 are Q-orthogonal. On N therefore
   (1-2/kappa) sum_t Q(w_t) <= Q(w) <= (1+2/kappa) sum_t Q(w_t).
   VERDICT BEFORE READING: the proved input claimed in §1.3 (c l/beta - C, whole kernel, relative cost 1+o(1)) is
   TRUE for SU(2), for every h, every period and every mesh with aT > 2la, with c = 2, C = 20.
   For another simple group step 2 needs a separate argument (n^perp has dimension > 2); I leave it open here.

### A.3 From (S) to a vector splitting (own proof)

Q has zero kernel on one-forms (H^1 of a product of S^3 is 0, ellipticity), so (V_I,Q) is a Hilbert space and
R_I(f) = ||P_I phi_f||_Q^2 with phi_f the Riesz vector of w -> <f,Bw>. Closure of {phi_f} is N^perp (Q-orthogonal
complement of the kernel in E = V_{I(J)}). So (S) says ||phi||^2 <= K <phi, A_J phi> on N^perp, A_J = sum_{i in J}P_i.
Let phi = n + phi', n in N, phi' in N^perp, eps = 1/kappa. P_i n = n^(i) + P_i(boundary rows of I_i), and
P_i phi' is orthogonal to n^(i) (rows of n inside I_i lie in N). Hence with S_n = sum_t ||n_t||^2
   <phi,A_J phi> >= (1-4eps) S_n + Y^2,   (sum||P_i phi'||^2)^{1/2} <= Y + (2 S_n)^{1/2},
and Cauchy-Schwarz gives ||phi||^2 <= [ (1+2eps)/(1-4eps) + K(1+2/(1-4eps)) ] <phi,A_J phi>.
So the smallest positive spectral value of A_J is at least 1/(1+3K+o(1)).
   VERDICT BEFORE READING: 2+5K is a safe lifting cost for large beta (my own constant is 1+3K+o(1)).
   The converse is immediate (A_J >= g gives (S) with K = 1/g), so (S) is equivalent, up to these constants, to the same
   statement without B.

### A.4 The interval lemma and its threshold (own proof)

U_i = V_{I_i}, W_i = V_{(s_i,s_{i+1})}. U_i is Q-orthogonal to U_j for non-neighbours (row s_{i+1} separates I_i and
I_{i+2}); W_i is orthogonal to W_j and to every U_j with j not in {i,i+1}. Put Z_i = U_i minus (W_{i-1}+W_i).
Then sum_i P_i = 2 P_W + sum_i P_{Z_i}, an orthogonal sum. The sum map is injective on the direct sum of the Z_i
(row s_i is met only by I_i), and the direct sum of the Z_i is orthogonal to the kernel of the patch sum map. For
c_j = sin(j theta), theta = pi/(m+1), sum_j c_j c_{j+1} = cos(theta) sum_j c_j^2, so summing the patch bound over all
translates gives cos(theta)||Sz||^2 + (1-cos theta)||z||^2 >= g||z||^2. Hence
   sum_i P_i >= min(2,(g-(1-cos theta))/cos theta) on the whole space when every patch has g > 1-cos(theta).
   VERDICT BEFORE READING: the threshold 1-cos(pi/(m+1)) is right and sharp (rank-one chain with overlap 1/2, i.e. hat
   functions of the massless chain, has patch value exactly 1-cos(pi/(m+1)) and ring value 1-cos(2pi/n)).

### A.5 Feasible range of the first line of (S) (own proof)

A load on the centre row s_i gives R_{I_j}(f) = 0 for j != i and R_{I(J)}(f) >= R_{I_i}(f) > 0. So K >= 1 in every
true instance of (S). With 2+5K >= 7 the first line forces 1-cos(pi/(m+1)) < 1/7, that is m >= 5. m = 3 and m = 4 are
allowed by the text but can never satisfy its two lines together. (With 1+3K+o(1) the bound would be m >= 4.)

### A.6 Propagation and the time difference (own proof)

If a functional F on (V,Q) vanishes on U_i for i outside D_F, then A phi_F = sum_{D_F}P_i phi_F, and the Neumann series
A^{-1} = (1/2) sum_k (1-A/2)^k, 0 <= 1-A/2 <= 1-lambda/2, moves one index per step. So
   |Q(phi_F,phi_G)| <= (2/lambda)(1-lambda/2)^d ||phi_F|| ||phi_G||,  d = cyclic index distance of D_F and D_G.
Cov_h(f,g) = beta^{-1} Q(phi_f,phi_g) with phi_f = beta Delta_1^{-1} df (Witten Laplacian on one-forms), and
Var_h(f) = beta^{-1}||phi_f||^2. So conditional covariances decay at a rate of order 1/r with prefactor independent of
the absolute size of Q. For gauge-invariant F, a gauge transformation makes h independent of t (T-th root of the
time holonomy at each x), so E[T_s F|h] = E[F|h] exactly for every h, and F - T_s F has conditional mean zero.
   VERDICT BEFORE READING: the implication S => exponential decay of all time-differenced gauge-invariant bounded
   functionals is sound; what remains to import is the continuum construction, approximation in the needed norm,
   reflection positivity of the limit, density of the vectors reached, and a unique vacuum (a pure phase).

## B. Receipts and replay (done after section A, before the supporting arguments were judged)

* PLAN file: 82230 bytes, SHA-256 54bdcadee8ac6441595c18ced159294bdd41dbd522d8a79b7af497300d2f0268, equal to the
  value in checkpoint.md and verify-final.log. Window.lean 51191627..., Pin.lean e104e16d..., contract r8 4a527a76...:
  equal to the pinned values. The five run bodies in the PLAN are identical to briefs/P, 0, S, C, R (own script
  check-2565/bodies.py), and BRIEF.txt starts with body 0 unchanged.
* CHECKED by replay, Lean 4.36.0, -j1 -M 4000, no other lean process, 68 percent memory free: Window.lean exit 0, nine
  axiom lines byte-identical to window-2.log; Pin.lean exit 0, seven axiom lines byte-identical to pin-3.log. Axioms
  are propext, Classical.choice, Quot.sound only. No sorry, native_decide, axiom or other escape in either file.
* What the kernel covers: integer polynomial identities and integer inequalities only (cross products, the lift
  bracket against (12), the cleared form of (14), 2xy <= x^2+y^2, the grid separations, the partition identity, the pin
  resistance). It covers no estimate, no Hilbert-space step, no limit and no part of (7), (8), (21) or the gap.

## C. Claim-by-claim verdicts on PLAN §5 (written after sections A and B)

Method. I read all 528 lines of PLAN and rebuilt each step by hand. "HOLDS" means CHECKED by me (hand derivation) at the
stated scope. I name the independent route where I have one. No step of §5 failed.

| PLAN item | Verdict | Scope and route |
|---|---|---|
| §5.1 massless control, ratio 1/(1-cos theta) | HOLDS | Pin stiffness matrix is the Dirichlet second difference over d, single window 2/d. Same value by the route of A.4. |
| §5.1 quaternion control | HOLDS | (2) is -2w.(A x D); w = Im H on one link is in ker B and is not zero. |
| (4), (5), (6) | HOLDS | Weighted Bochner identity; the Hessian couples rows t, t+1 only through temporal plaquettes. My explicit SU(2) constants: Ric = 2, abs(Hess V) <= 20 beta, row coupling <= norm(w_t) norm(w_(t+1)). |
| Domains, no zero mode of (1) | HOLDS | H^1 = 0 for a product of three-spheres. The averaging argument for other groups is also right. Positivity is qualitative, as PLAN says. |
| (7) | HOLDS | See C.1. For defining SU(2), alpha = 1/2. |
| (8), (9) | HOLDS | Two independent proofs: PLAN's score argument and my pointwise argument A.2, which gives Q(w) >= (2l/beta - 20 + 2/beta) norm(w)^2 on ker B. The splitting cost is 1 + O(beta/l) in both. |
| (10), (11), (12) | HOLDS | See C.2. A.3 is a second route with the cost 1 + 3K + o(1). |
| (13), (14), A <= 3 | HOLDS | See C.3. A.4 is a second route with the same threshold. |
| (15), (16) | HOLDS | For every bounded F, smooth or not. See C.4. |
| Conditional mean of a row shift | HOLDS | For every h, not only typical h. See C.4. |
| (17), (18) | HOLDS, conditional | On the imports listed in section F. See C.5. |
| (19), (20), (21) | HOLDS | See C.6. Fixed P, then a -> 0. Not uniform in fast joint limits, as PLAN says. |
| (22), (23) | HOLDS | See C.6. |
| (24), both directions, end cells | HOLDS | See C.7. |
| Pin ratio 2i(m+1-i)/(m+1) | HOLDS | Series resistances on both sides of the loaded pin. |
| Limit of the charged multiplier (end of §5.10) | HOLDS | It is a statement on one proof style. It says nothing against S. |

### C.1 The colour estimate (7)

* The two loops are edge-disjoint (opposite quadrants, one common vertex). Each has a leg with l distinct forward links.
* For the field Z on one leg: link j moves by exp(s Ad(P_j^-1)X/l). Under the flow P_j becomes exp(s k X/l)P_j, so the
  generator at link j stays constant. So Z has unit-speed-free product geodesics, norm(Z)^2 = 1/l, zero Haar divergence, and
  abs(Z^2 V) <= C beta/l for every h. It moves the chosen holonomy by X and the other one not at all.
* Integration of Z((ZV)abs(v)^2) against exp(-V) gives U^2 <= C(beta/l)N^2 + 2 U D_Z. So the density change is paid also when
  v = w_e reads the same loops. This is the adaptive case that the brief asks for.
* M - alpha I is a finite sum of basis derivatives of bounded matrices. The average of M commutes with the irreducible adjoint
  action, so it is alpha I. SU(2): E abs(2 A x D)^2/3 = (4)(9/16)(2/3)/3 = 1/2.
* The coefficients may depend on every link: only the derivative of w_e along its own two legs enters, and the sum over e is
  bounded by the full norm(Dw)^2. No independence of the loops under the law is used.

### C.2 From scalar work to an exact vector split

* R_I(f) is the squared Q norm of the projection of the Riesz vector B*f. So the second line of S is
  norm(B*f)^2 <= K norm(L*B*f)^2. The functional L*B*f -> <f,Bw> is then well defined with norm sqrt(K) norm(w). Its Riesz
  vector y in the closed range gives BLy = Bw exactly. No closed range of B is needed.
* y_i is orthogonal to U_i intersected with ker B. k = w - Ly is in ker B. B acts link by link, so the row pieces k_i are in
  ker B, and Q(y_i + k_i) = Q(y_i) + Q(k_i). Then (8) gives (11). Cauchy-Schwarz gives sum norm(P_i w)^2 >= Q(w)/D_a.
* 2 + 5K - [K + (1 + sqrt(2K))^2] = (1 - sqrt(2K))^2 >= 0. So the first line of S is a safe form of (12).

### C.3 The kernel of the finite sum, the endpoints and the threshold

* I_i is open: it omits s_(i-1) and s_(i+1). The pin row s_i is in I_i only. Each open cell is in exactly two windows, except the two
  end cells of a list, which are in one.
* So the kernel of the sum map on a list is the orthogonal sum of the pairs (z,-z), z in W_i, over internal cells only. Zeroing
  rows is legal in the form domain. The projection on that kernel has norm squared (1/2)norm(P_W(y_i - y_(i+1)))^2.
* With sine weights the sum over translates gives c d + (1-c) b >= g[b - (1-c)p], and 4p <= d since P_W A = 2P_W. n > 2m+4 keeps
  the translates and neighbours distinct on the circle. So A >= [g-(1-c)]/[c + g(1-c)/4] when g > 1-c. The threshold
  1 - cos(pi/(m+1)) is right and is sharp (massless chain).
* A <= 3 is right for every n. Correction to my A.6: for odd n, A <= 2 is not guaranteed, so "0 <= 1-A/2" is not right there. The
  conclusion of A.6 stays: -1/2 <= 1-A/2 <= 1-lambda/2 and lambda <= 1 give the same norm bound.

### C.4 Observables

* <F, delta_h w> = 0 when w lives on rows that F does not read: integrate those variables first. No derivative of F is used.
  u_F = sqrt(beta) dv with delta_h dv = F - mean gives (15).
* I - D^k is a sum of products of at most k projections with neighbouring indices. The first one meets the source. The reach is at
  most (k+1)(2r+a) <= 6rk for a <= r. So (16) holds with the prefactor sqrt(Var Var) and no derivative count.
* Row shift: h and its shift have conjugate ordered products at each spatial site, so a time-dependent gauge transformation
  g maps one to the other, and mu_(shift h) is the image of mu_h under g. So E[tau_j F | h] = E[F | h] for each h and each gauge-invariant F.
  A mark that is not gauge invariant can fail (test in section D). F - tau F has zero conditional mean, and so has its reflection.
  So the unconditioned product is the average of the conditional covariance. This is the point where conditioning could have lost a mode.

### C.5 The consumer

* The supports in B_k(F) are (k-1)u_a apart: ((k-1/2)u_a, (k+3/2)u_a) against (-3u_a/2, u_a/2). The other way round the circle the
  distance tends to infinity with P. (17) follows with the factor q^-1 for the integer part and 4M^2 for the two sup norms.
* The order is: mesh, then period, at fixed k, epsilon, rho; then k to infinity; then epsilon to 0; then the character step at fixed
  rho; then rho to 0. M may depend on epsilon and rho, since it occurs to the power (j-1)/(k-1). This order is consistent.
* Character step: full support and continuity give an open set of positive measure; log-convexity keeps the ratio. Right also if
  the selected character is not an atom.
* (18): the detector gives m_phys >= m_W/2, and the support of the curl measure starts at gamma or above. So m_phys >= gamma/2.

### C.6 The charged sector and the restrictions on a bad load

* (19): the extended weights have squared length one, so only nearest-row terms change, by half the squared difference. The extra
  coordinate is nonnegative energy and is dropped. End cells use weight one. Right.
* (20): the circle generator at x moves the six incident spatial links in each row, abs(X)^2 = 6T. The sharp form is
  n_x^2 norm(w)^2 <= 6 T beta Q(w). The sum over characters has no vertex count.
* (21): excess C beta T (a/r)^2 = C beta P a/r^2 -> 0 at fixed P. The work splits exactly between the circle average and its complement.
  So S needs a proof only for circle-invariant loads, with K replaced by max(K, 1+eps).
* (22): E^2 <= (sum R_i)(E + C(a/r)^2 norm(u)^2) and sum R_i < E/K. Right.
* (23): the buffer row keeps d(XV) off the union. X is Killing and Haar-divergence free. The correction for X - X_0 uses only the mixed
  entries of du. Right, for one vertex and one axis at a time.

### C.7 The one-pin form (24)

* w = w_0 + w_1 with w_0 vanishing on all pins. Each y_i is orthogonal to the open cells, the sum of the y_i agrees with w_1 on every pin, so
  w_1 = sum y_i exactly. The end cells belong to w_0. The cost is at most m D_m Q(w).
* Converse: S gives A >= lambda on the circle, so the circle response to any load is at most 1/lambda times the sum of the window responses,
  for every load. I use this consequence in section I.

### C.8 What the first line of S allows (exact, from A.5)

Every true instance has K >= 1 (a load on one pin). PLAN §5.8 says the same. Then:

| m | 1/(1-cos(pi/(m+1))) | K must be below, with 2+5K | K must be below, with (12) |
|---|---|---|---|
| 3 | 3.4142 | 0.283 (empty, K >= 1) | 0.294 (empty) |
| 4 | 5.2361 | 0.647 (empty) | 0.651 (empty) |
| 5 | 7.4641 | 1.0928 | 1.1456 |
| 6 | 10.0978 | 1.6196 | 1.7761 |
| 7 | 13.1371 | 2.2274 | 2.5424 |
| 8 | 16.5817 | 2.9163 | 3.4442 |

(Floating-point values, rounded; a guide. The cases m = 4 and m = 5 at K = 1 are exact: 7(1-cos 36 deg) > 1 since
cos 36 deg = (1+sqrt 5)/4 < 6/7, and 7(1-cos 30 deg) < 1 since sqrt 3/2 > 6/7. The two integer facts are kernel-checked in
check-2565/Check2565.lean, m4_empty and m5_feasible. Table script: check-2565/scripts/numbers.py.)

So "m >= 3" in the text is formally allowed but empty for m = 3, 4. This is not an error in the implication. The author of S should know it.

### C.9 Index of the points that the brief names

| Point | Verdict | Where |
|---|---|---|
| Actual conditional measure | Right. mu_h is the full spatial-link law at fixed h with its actual marginal; nothing else is ever conditioned. | A.1, C.4 |
| Temporal seam | Right. The bond (T-1, 0) is an ordinary bond. | A.1, E.4 |
| Meaning of support | Right. A window restricts which links CARRY a component. Coefficients may read every link. So P_i is not a conditional expectation and no window is a local law. Distant windows are orthogonal only because Q couples nearest rows. PLAN uses support only in this sense in (6), (10), (13), (15), (16), (19) and (23). | C.2-C.4, C.6 |
| Holonomy variation | Right. (Bw)_e = 2 omega_e . (h_e x k_e) at fixed data, which is PLAN's -2 w . (A x D) in quaternion signs. | A.1 |
| Dependence of the measured coefficients | Right. Adapted coefficients are paid by their own derivative and by the score of the density. | A.2, C.1, E.3 |
| Constants and uniformity of the invisible-sector bound | Right. No factor of volume, h or period. Explicit constants for SU(2). | A.2, C table |
| Scalar work to an exact vector split | Right. No closed range of B is needed. | C.2 |
| Kernel of the finite sum | Right. Only the pairs (z, -z) on inner cells. | C.3 |
| Endpoints of the windows | Right, also the two end cells and odd n. | C.3, E.5, E.7 |
| Threshold and propagation | Right. 1-cos(pi/(m+1)) for g, (12) for K, rate gamma = -log(q)/(6r). | A.4, C.3, C.4 |
| Massless control | Right. Exactly at the threshold. | C table, E.1, D |
| Time difference | Right for every h. | C.4, E.9, G-B |
| Actual reflection | Right. The reflected difference moves backwards. | F |
| Bounded approximation | Right as used. It is an import (F4). | C.5, F |
| Order of limits | Right and used consistently. | C.5, F |
| Character support | Right. Full support and continuity are both needed. | C.5, F7 |
| Full-space detector | Right as used. It is an import (F9). | C.5, F9-F11 |

## D. Guides and my own kernel file

The criteria were written in check-2565/guides/CRITERIA.txt before each run. A guide is never a proof step. Scripts and logs are in the same folder.

| Guide | What it tests | Result |
|---|---|---|
| G-A | (10)-(14) on random block-tridiagonal forms; massless chain | PASS. 547 instances, no violation. On the 127 circle cases used, the circle bottom is at least 1.0397 times the bound from (14). Chain: g = 1-cos(pi/(m+1)) to 1e-15 and K(1-cos) = 1.000000000000 for m = 3, 4, 5, 6. Weak point: the largest (1/g)/cost is 0.2546, so the lift was never tested near equality. |
| G-B | Conditional mean of a row shift. Exact enumeration, group S_3, 2 sites, T = 3 | PASS. 46656 temporal fields, 46620 of them not constant in time. Invariant mark: 0 fields with unequal conditional means. Mark that is not invariant: 11664 fields, so the test has power. |
| G-C | Neck model of section I, uniform neck weight | The adverse prediction is confirmed in the model. |
| G-D | The same with the SU(2) small-instanton weight size^(7/3) | PASS. Table in I.3. |
| G-E | Lattice end of the neck: Wilson action of an explicit two-parameter family | First run failed its code control (wrong sign of the link phase; ge_bug.log is kept). After that one change, criteria unchanged: PASS. At size 3.5 a the action is 1.7 percent below the size formula. The box cut explains this: with the cut included (ge_tail.py) formula and lattice values agree to 0.15 percent at sizes 2 a to 3.5 a. |

Own Lean file check-2565/Check2565.lean, Lean 4.36.0, -j1 -M 4000, exit 0, no other lean process, 69 percent memory free
(SHA-256 0301e70b...). It certifies integer arithmetic only. Output, verbatim:

```text
'Check2565.m4_empty' does not depend on any axioms
'Check2565.m5_feasible' does not depend on any axioms
'Check2565.pointwise_square' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2565.lift_discriminant' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2565.loose_lift' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2565.power_count' does not depend on any axioms
```

## E. Controls, and attempts to break the claims

1. **Massless chain.** Ratio 1/(1-cos(pi/(m+1))) for every m. It fails the first line of S and the sharper test (12), and also the vector
   test without lifting cost. PROVED again by the route of A.4. The threshold is sharp for the projection value g.
2. **Maxwell and compact U(1).** B = 0, so the second line of S reads 0 <= 0 and holds with every K. S alone does not separate these
   theories. The step that fails is (8): the whole space is invisible and has no large cost. So the separating input is P, as PLAN says.
3. **A field that follows its own loops.** Covered. A.2 uses only the derivative of w_e along the links of its own two loops, pointwise.
   The field w = Im H on one link shows that the order l/beta in (8) cannot be improved.
4. **Seam.** The bond (T-1, 0) is an ordinary bond of the conditional law. (6), (13), (14) and (16) hold on the circle, both ways round.
5. **Odd n.** A <= 2 can fail, A <= 3 holds. PLAN is right here. My own A.6 was not (corrected in C.3).
6. **Rough marks.** (15) needs only a bounded F. No derivative of F enters.
7. **End cells and short lists.** Right in (13), (19) and (24). m = 3 and m = 4 are empty (C.8).
8. **A bad set of h that depends on the load.** Not allowed by S (common set), and PLAN uses only the common set. Right.
9. **Coexistence.** For each h the time difference has mean zero, so a mixture over h or over holonomy classes cannot enter (17).
   The phase premise enters only at the character step.
10. **A hidden spectator.** A field outside the spatial links is not seen by Q. It breaks the detector premise, not (1)-(16). PLAN says so.
11. **The neck of section I.** It does not break any claim of §5. It attacks S itself.

## F. Every import of the consumer (17)-(18)

I opened the lane passages named here. I did not check the construction or the approximation behind them (the brief excludes a replay).
Y = _releases/OpenAI-YM-20261104/lean/YangMills. "Conditional" means: a premise of (18), not a proved input.

| # | Import | Where it is used | Source | State |
|---|---|---|---|---|
| F1 | A matched defining SU(2) Wilson witness. Mesh limit at fixed period, then refined periods. | The family of S; all limits | Y/WilsonLattice:11-57, PerturbativeMatching:44-53, CutoffTrajectory:30-39 | Conditional. I opened these lines; the action, the Haar normalization and the "each plaquette once" rule agree with PLAN. |
| F2 | beta/log(1/a) tends to a positive constant | l/beta -> infinity, a l -> 0, beta a -> 0 in (8), (21) | Y/LatticeFields:50-64 | Conditional. Line content agrees. Only the slope of the running enters. |
| F3 | Separated unselected limits b_k exist on one refined sequence | (17), interpolation | next-plan-2558-astra63.md:216-227 | Conditional |
| F4 | Bounded approximation L at ONE even spacing u_a -> u: limsup K_(X-F)(u_a) <= eps^2, sup norm of F bounded on the tails, strict time margin below u_a/2 | Near endpoint of the interpolation | next-plan-2553-astra63.md:338-400; conditional verdict in FINISH.md:2662 | Conditional, substantive. It is an approximation in the reflected norm at positive separation, not in L^2 at one point. PLAN uses it only in this form. |
| F5 | The reversed raw pair at u_a has a bounded limit | Far endpoint K(P-u_a) | same lines, and 2558:218-226 | Conditional |
| F6 | Reflection positivity of the periodic Wilson law, for integer planes and even separation | B_k(Y) >= 0, log-convexity | Classical; the Gram form is reproved in the 2558 check:86-104 | Holds |
| F7 | Mixture over characters: probability measure with FULL support, continuous nonnegative readings, positive translate Gram in each character | Passage from b_j to the selected character | next-plan-2558-astra63.md:42-51, 246-264 | Conditional |
| F8 | In the selected character the marks are the mixed stress i T_0j; the three curls come from raw spatial differences, with rho -> 0 last | The curl measure nu_W | plan-2524-D-astra63.md:15-29, 226-249 | Conditional |
| F9 | Full-space detector m_W/2 <= m_phys <= m_W. It needs: the SAME stress implements rotations on all compact words, locality, covariance with boosts, spectrum condition, cyclicity, smooth separated continuation | (18) | plan-2533-H-astra63.md:326-363, (23); check:635 | Conditional. This removes the need for cyclicity of the curls alone. |
| F10 | Nontriviality: nonempty positive spectrum; if nu_W = 0, the arbitrary-hole argument | m_phys < infinity, division by readings | plan-2533-H check:635 and 2558:42 | Separate premise. PLAN says so. |
| F11 | Unique translation-invariant vacuum in the selected phase | Curls have no vacuum part; meaning of a gap | F9 sources | Conditional |

Checks that are mine:

* **Actual reflection.** Theta(tau_u Y) = tau_(-u)(Theta Y). So E[Theta(Y - tau_u Y) . tau_(ku)(Y - tau_u Y)] = A_k - 2A_(k+1) + A_(k+2) = B_k(Y).
  No coincident insertion occurs. The two supports are at least (k-1)u_a apart, as in (17).
* **Bounded approximation.** The triangle inequality in the reflected norm gives limsup sqrt(B_k(X-F)) <= 2 eps for every k >= 1, because
  A_k(X-F) is log-convex between u_a and P-u_a and the exponent of the far end tends to 0 when P -> infinity at fixed k.
* **Order of limits.** Mesh, period (k, eps, rho fixed); k -> infinity; eps -> 0; characters (rho fixed); rho -> 0. M(rho, eps) may grow
  without control. PLAN uses the same order at every place that I checked.
* **Good set.** The bad h cost 4M^2 times their probability at fixed k, eps, rho. This tends to 0 before k -> infinity. Right.
* **Character support.** Full support and continuity are both needed. Without full support, only almost every character has the bound.
* **What (18) does not contain.** Other gauge groups, perturbative matching at each order, the short-distance clauses of the contract.
  PLAN §5.11 lists them as open. Right.

Citations. The lines of the lane, of the release and of Jaffe-Witten that PLAN cites in §§1 and 5.7 say what PLAN says at the places that I opened.
I did not open every line range in the ledger of 2558 §5.2 (Y/FiniteVolume, Existence, CorrelationHierarchy, Phases, WilsonProof).
PLAN §1.1 still names Claude Fable 5.2. FINISH.md:2672 records the later instruction of the owner: every Claude slot is claude-opus-5-6.

## G. The decision tests of §§1-3

* **G1'.** The header is present. It names the mechanism and the step that must fail: in Maxwell and compact U(1) the measurement is zero and (8) fails;
  coexistence is removed by the time difference; a spectator breaks the detector premise. PASS as a header. On substance PLAN is honest:
  (8) uses only l/beta -> infinity. It holds also in a small box at weak coupling, so it carries no infrared information. P does not separate
  a pure Yang-Mills vacuum from a non-abelian phase with radiation. PLAN §1.3 (last paragraph) and §5.10 say this.
* **G2.** No literal hit on the blocklist. S is not known to be a restatement of a spent target. But the scalar form of S is equivalent, up to the
  lift constants, to the same comparison for all vector loads (A_J >= g gives S with K = 1/g; S gives g >= 1/D_a). So the scalar form earns
  nothing under 13(d), and PLAN does not claim that it does. Note for later: cmteq-owner-decisions-neon.md:67 also rejects targets
  "stronger than target in a comparator". No checked comparator of this kind is on file for S. Section I would be one, if a check confirms it.
* **G3.** r is free and physical. PASS.
* **13(a)-(c).** One named inequality at the physical coupling, a preset challenge, a stop rule. PASS.
* **Previous debits.** I found no spent target equivalent to S. PLAN counts P as the first debit on the finite-window question and leaves one
  ordinary author slot. That count is right. The search is not exhaustive: I opened gap-skeleton-max-b.md:500-545, gap-pe-max.md:405-475,
  gap-solve30-astra62.md:1-40, gap-afield-b-max.md, and the ancestors below. I did not open gap-next3-max.md:336, gap-brainstorm-max.md:299,
  gap-brainstorm2-max.md:257 and 381, gap-crux-skeleton-max.md:218-226, gap-k2-direction-checkpoint-fable.md:129,
  gap-mini-solve-e-fable.md:38, gap-mini-solve-q-fable.md (hits of a word search).
* **Test registry.** test-registry.md says itself that it is incomplete (13 named tests, 424 unclassified candidate rows). No registered test rejects S.
  Three notes on file warn that an auxiliary relaxation rate can be much smaller than the mass because of topological sectors:
  gap-crux-exercise-astra.md:404 (item E3), gap-ac-lat.md:151-153 (centre flux on a thin torus, heuristic),
  gap-largen-fgtyp-neon.md:404 (winding sectors at large N). None is a registered test, and none concerns the relative comparison of S.
* **What the progress claim says.** PLAN claims no gap, no band change and no progress from the implication (§1, §1.3, §3.4, §5.11). This is
  correct under 13(d) and r8:48-54. What may be recorded: (7)-(9) as a new estimate on the actual conditional law at every large beta, and
  (21) as a bound with K = 1 + o(1) on the charged loads. Both are at the actual coupling. Neither bounds the outstanding (invariant) part.
* **Earlier local-update, Witten and cut estimates** (primary files compared):

| File | What it asks or proves | Relation to S |
|---|---|---|
| gap-gamma2-astra.md:73-125, 348-417 | A Langevin gap with an absolute constant at coupling of order one. Open. | Absolute rate for functions. S is relative and for one-forms. |
| gap-solve29-astra62.md:466-502, (37); check:440-466 | PROVED there: upward transfer of the heat-bath gap from cubes of side s to side t, for one and the same Wilson law | Same direction (small to large). Other object: conditional expectations on functions, not component supports of one-forms. The gap at the smallest size stays open there. |
| gap-solve29-astra62.md:333-374, (28)-(30) | A criterion per mark: only the spectral weight of the source below a threshold matters, not the global gap | S is a statement for all loads, so it is stronger in form. See I.7. |
| plan-2545-K-astra63.md:92-142; check:481 | Witten form on an arc with a cut; the slow remainder is not paid | Same operator. The unpaid slow part there is what S must pay. |
| plan-2558-J-astra63.md:194-218; check:1284 | Propagation of the fast part of the one-form response | The same Bochner input. The slow part is again not paid. |

  None of them states the comparison by component support on overlapping intervals. So S is a new question, with the same unpaid part: slow
  invariant one-forms.
* **One sentence of PLAN §1.2 needs care.** "The proposed test never compares an auxiliary eigenvalue to a^2 ... It can tolerate an arbitrary common
  rescaling." This is right as written. But S does compare two auxiliary rates with each other: see Lemma N (b) in section I (unchecked).
  PLAN itself names the danger in the next sentence ("a relative failure").

## H. The separate verdicts

**First failure in PLAN 2564.1 including §5: none found.** Every claim labelled PROVED holds at its stated scope, some of them conditional on
section F. CHECKED by Claude Opus 5.6 by hand derivation, with a second route for (8), for the lift and for the threshold.

**(i) The proved input: HOLDS.**
* Scope: the actual conditional law mu_h, for EVERY h, every period and every mesh with a T > 2 a l. Coefficients may read all links, also the two
  loops. Defining SU(2), and also every compact connected simple group with PLAN's trace metric (constants depend on the group).
* Content: Q(w) >= (c l/beta - C) norm(w)^2 on the whole kernel of B; cost 1 + O(beta/l) for splitting it into groups of rows. For SU(2)
  my constants are Q(w) >= (2l/beta - 20 + 2/beta) norm(w)^2 (own proof, A.2).
* Also proved at scope: (S) with K = 1 + O(beta P a/r^2) for loads with zero average over the residual circles, every h, fixed P, then a -> 0.
* Limit of the result: it needs only l/beta -> infinity. It says nothing about the size of the response to invariant loads.

**(ii) The sufficient implication: HOLDS, conditional on F1-F11.** Numerical thresholds that survive:
* For the projection value g of a patch: g > 1 - cos(pi/(m+1)), strictly, with a margin that does not depend on a and P. Sharp.
* For K in S: [K + (1+sqrt(2K))^2] (1 - cos(pi/(m+1))) < 1, that is (12). The first line of S with 2+5K is a correct, looser form.
* Both need K >= 1, so m >= 5. Cleared bounds on K for (12): 1.1456 (m=5), 1.7761 (6), 2.5424 (7), 3.4442 (8).
* For the one-pin form (24): m D_m (1 - cos(pi/(m+1))) < 1, that is D_m below 1.309 (m=4), 1.493 (5), 1.683 (6), 2.073 (8), 2.469 (10).
  The massless chain has 2.4, 3.0, 3.43, 4.44, 5.45 at its central pin.
* For S it is enough to treat circle-invariant loads, with K replaced by max(K, 1 + eps). (21) is cleared for this use, for SU(2) and
  with the order "a -> 0 at fixed P".

**(iii) S itself: OPEN.** Neither proved nor refuted by a checked argument. P leaves the complete circle-invariant part. My own section I
argues that S is false for every r, m and K. That argument is not checked and part of it is semiclassical (ARGUED).

**(iv) Can the literal S run go now?**
* *By the rules in force: YES.* The finite input and the conditional chain are cleared, S is neither proved nor disproved, no registered test and
  no spent debit stands against it (PLAN §3.5). PLAN §3.3 asks for a hold if check 0 finds a duplicate, a conflict with an adverse test or an exhausted
  debit. I found none. Section I is not a test before it has passed rule 14(b). My own adverse argument is unchecked. By FINISH rules 12(g) and 14(b) it may not stop or steer the run.
* *My advice to the lead on the order: do not spend the S session first.* PLAN §3.1 says: if a new claim of the checker appears decisive, call a
  fresh decision for its one check before use. Section I appears decisive. Its check is short and bounded. By rule 12(g) it goes to
  the other provider (gpt-6.3-astra), because the author of section I is a Claude model. If section I is right, no work on the literal S can
  succeed, and a rigorous refutation would need control of small instantons in the actual law, which nobody has.
* *If the lead sends S at once:* keep the text of the body unchanged. The footer should give the cleared constants above and the fact m >= 5.
  It may name section I as "unchecked; you may challenge it" (rule 12(g)), not as an input (PLAN §3.1). The preset challenge under G1' should then be the
  neck load of section I: it is the one load that I know of which should break S. The check C goes to claude-opus-5-6 (FINISH.md:2672).

**Kinds of failure, kept apart.**
* False estimate: none in PLAN.
* Failed proof style: only the one that PLAN reports itself (paying for an invariant field with a charged multiplier, end of §5.10). Its scope is that
  shortcut. One of my own first claims (A <= 2 for odd n in A.6) was wrong and is corrected in C.3.
* Unproved comparison: S on circle-invariant loads.
* Optional generalizations: none failed. (22)-(24) and the other gauge groups are not needed for (1)-(18). If one of them fell, (1)-(18) would stay.

**Repair.** P and the implication need no repair. For S there is no checked defect, so no repair is earned (PLAN §3.5). If section I is confirmed, I know no
single specific correction of S: see I.7. In that case (1)-(24), the interval lemma and the consumer survive; only the target falls.

## I. New arguments of my own. ALL UNCHECKED. Keep apart from the verdicts on PLAN

No verdict in C, F, G, H(i) or H(ii) uses this section. Only the last two sentences of H(iii) and the advice in H(iv) refer to it.
Subject: a load that seems to break S for every r, m and K. In short: a small instanton can be moved in time at almost no cost in Q. Its creation
is very rare when a -> 0. So the one-form "instanton created, at time z", with a free coefficient f(z), is a copy of PLAN's massless control
(§5.1) inside the Wilson law.

### I.1 Lemma N, a necessary condition for S. PROVED by me, unchecked

Notation of PLAN §5: finite stage, fixed h, A = sum_i P_i on (V, Q), L_h = delta_h d on functions.

**Lemma N.** Let A >= lambda > 0 on (V, Q). Let v be a smooth real function of the spatial links. For each window I_i let sigma_i be a
smooth two-form and F_i a smooth function such that dv and delta_h sigma_i + dF_i have the same components on the rows of I_i. Then

    lambda Var_h(v)  <=  sum_i ( norm(sigma_i)^2 + norm(F_i)^2 ).                                        (I.1)

*Proof.* Solve delta_h d psi = v - E_h v (possible at a finite stage). Put phi = beta d psi. For every w in V:
Q(phi, w) = <delta_h d psi, delta_h w> = <v, delta_h w> = <dv, w>, since <1, delta_h w> = 0. So phi is the Riesz vector of w -> <dv, w>, and
Q(phi) = <dv, phi> = beta <v, delta_h d psi> = beta Var_h(v). Then lambda beta Var_h(v) <= <phi, A phi>_Q = sum_i norm_Q(P_i phi)^2, and
norm_Q(P_i phi)^2 = sup over u in U_i of 2<dv, u> - Q(u). For u in U_i only the rows of I_i enter, so
<dv, u> = <sigma_i, du> + <F_i, delta_h u>. Complete two squares: 2<dv, u> - Q(u) <= beta (norm(sigma_i)^2 + norm(F_i)^2). Divide by beta. QED

If S holds at h, then (12)-(14) give such a lambda, for example lambda_*(m,K) = min{1, [g-(1-c)]/[c+g(1-c)/4]} with c = cos(pi/(m+1)) and any fixed
g between 1-c and 1/[K+(1+sqrt(2K))^2]. It does not depend on a, P or h. Two special cases:

* (a) sigma_i = 0 and F_i = v - E_h[v | rows outside I_i]: Var_h(v) <= lambda^-1 sum_i E_h Var_h(v | rows outside I_i). So S implies a uniform gap for the
  heat bath that resamples one window at a time.
* (b) v = first eigenfunction of L_h, eigenvalue lambda_1, and mu = least value of Q(u)/norm(u)^2 over all u in all U_i:
  **lambda_* mu <= 2 lambda_1/beta.** So S forces the slowest relaxation rate of the whole field to be at least comparable with the cheapest
  one-form on ONE window. An absolute rescaling is harmless. A global function that relaxes much more slowly than (a/r)^2 is not.

### I.2 A bound in a two-variable model. PROVED in the model by me, unchecked

Model: z on a circle, s in an interval, measure D(s) dz ds, constant abs(dz)^2 = S_z, abs(ds)^2 = S_s, dz orthogonal to ds, free ends in s,
(log D)'' <= 0. Same Q and windows (half width r in z). Let v = v(s) with v' = J chi/D, 0 <= chi <= 1, J = 1/integral(chi/D), so v rises by 1. Then

    sup over u in U_i of [ 2<dv, u> - Q(u) ]  <=  beta (2 r^3/3) (S_s/S_z) J   (per unit of the other volume).      (I.2)

*Proof.* k(z) = integral of chi u_s ds vanishes at both ends of the window. So <dv, u> = S_s J integral(k) = -S_s J integral((z-z_i) k'), and
abs(k')^2 <= integral(chi^2/D) integral(D (d_z u_s)^2 ds) <= J^-1 integral(D (d_z u_s)^2 ds). The Bochner identity with a log-concave weight gives
Q(u) >= beta^-1 S_z S_s norm(d_z u_s)^2. Cauchy-Schwarz gives <dv, u>^2 <= beta S_s J (2r^3/3) Q(u)/S_z. QED
If the small end is closed by one point (all circles in z end in the same vacuum state), the same computation works with the curl of u in place
of d_z u_s, without log-concavity, up to a term of order J^2 at the large end. (ARGUED; tested in G-D.)

### I.3 Guides for the model (criteria fixed first; section D)

G-D, weight D = C s^(7/3), S_s/S_z = 3/8, r = 1, m = 3, n = 11, small end closed by one vertex:

| a | circle bottom of A | exponent in a | patch value g_3/(1-cos(pi/4)) | sum_i R_i(dv) / bound (I.2) |
|---|---|---|---|---|
| 1e-1 | 1.607e-1 | | 1.38801 | 0.8020 |
| 3e-2 | 3.331e-2 | 1.307 | 1.08041 | 0.9574 |
| 1e-2 | 7.743e-3 | 1.328 | 1.01869 | 0.9901 |
| 3e-3 | 1.557e-3 | 1.332 | 1.00376 | 0.9980 |
| 1e-3 | 3.600e-4 | 1.333 | 1.00087 | 0.9995 |

So in the model the bottom of A goes to 0 like a^(4/3), and the patch value goes to the massless threshold for a fixed m. With a cut at size 0.05
the ratio to the bound is 0.18 or less. G-C (uniform neck weight eps from 1 to 1e-5) gives the same picture: circle bottom from 1.4e-1 to 1.5e-4, and
g_m/(1-cos) = 1.0002, 1.0003, 1.0005 for m = 3, 4, 5 at eps = 1e-5. The identity R_circle(dv) = beta Var(v) holds to 2e-7 in all runs.

### I.4 The neck in the actual conditional Wilson law. ARGUED (one-loop semiclassics)

1. *Configurations.* Take a typical field and one small instanton (either sign) of size s at time z. When s shrinks to the lattice scale the
   instanton disappears. So fields of even and of odd charge are joined only through this thin neck, at any time z.
2. *Weight.* The number per unit physical volume and size is D(s) = const Lambda^b s^(b-5) up to logarithms, b = 11N/3 (CITED, I.8). For SU(2),
   b = 22/3 and D ~ s^(7/3).
3. *Fixed h.* In temporal gauge the averages of mu_h are traces of the T-th power of the transfer matrix with one gauge twist (the time holonomies). Sectors with static
   charges are smaller by exp(-c P/(a beta)) per charge. So for a gauge-invariant mark F, E[F | h] = E[F] up to such an error, for every h. In
   particular the parity of the charge fluctuates also at fixed typical h.
4. *Lengths.* Moving the instanton in time with the temporal links fixed changes the spatial link by a F_(0i). The squared length is 2 pi^2/a^2 (the
   electric half of the action 2 pi^2 beta). So abs(dz)^2 = a^2/(2 pi^2). Three quarters of the size mode lie on spatial links: abs(ds)^2 =
   (3/4) a^2/(4 pi^2). The ratio is 3/8, with no power of a or beta.
5. *Test function.* v = parity of the charge, and in the neck the harmonic interpolation. Then Var_h(v) >= c_1(P) > 0 and norm(dv)^2 = abs(ds)^2 P^4 J.
   Resistances add, so J <= [integral from s_c of ds/D]^-1 ~ (4/3) const Lambda^(22/3) s_c^(4/3) for every fixed s_c > 0. So J -> 0 as a -> 0.
6. *Two-forms.* sigma_i = -(z - z_i) Z^b ^ dv on the window (z_i = its centre), where Z is the vector field of item 4 with Z(z) = 1. From
   delta_h(p ^ q) = (delta_h p) q - (delta_h q) p - [p, q], with delta_h Z^b = 0 (a time shift maps mu_h to a gauge copy, PLAN §5.6),
   L_h v = 0 in the neck and [Z, grad v] = 0, all at leading order, delta_h sigma_i = dv on the rows of I_i. The corrections are of relative order g^2(s) and
   a power of s/r.
7. *Sum.* Each z lies in two windows and the mean of (z - z_i)^2 is r^2/3. So

    sum_i R_(I_i)(dv)/beta  <=  (2/3)(3/8) r^2 P^4 J (1+o(1))  =  (1/4) r^2 P^4 J (1+o(1)).                      (I.3)

   All powers of a have cancelled.
8. *Lattice end.* The coefficient f(z) is stiff only if instantons created at neighbouring times can be joined at low action. If the joining
   configurations have action x beta, J in (I.3) becomes J + J^2 a^6 exp(x beta). With a = exp(-3 pi^2 beta/11) and J ~ a^(4/3) the extra
   term vanishes when x < (6 + 8/3) 3 pi^2/11 = 23.33. A smooth instanton has 2 pi^2 = 19.74. Guide G-E: an explicit lattice family (every time position, sizes 0.05 a
   to 3.5 a, box 20^4) ends in the vacuum at small size and its action never exceeds 19.12 beta (2 pi^2 beta = 19.74 beta without the box cut).

### I.5 What follows for S

* Lemma N and (I.3) give lambda_*(m,K) Var_h(v) <= (1/4) r^2 P^4 J (1+o(1)) -> 0 as a -> 0 at fixed P. This contradicts item 5.
  So S is false for every r, every m and every K, at typical h. **ARGUED.** PROVED (by me, unchecked) is only this implication: Lemma N, together with
  (T1) for each large P: Var_h(v) >= c_1(P) > 0 for all small a, on a set of h whose probability stays above a fixed p_0 > 0, and
  (T2) on the same set, sum_i R_(I_i)(dv) <= beta eps with eps -> 0 as a -> 0 at fixed P,
  excludes S. (The good set of S has a limiting probability above 1 - p_0 at large P, so the two sets meet.)
* On one patch: take w = f(z) d psi, psi the harmonic function of the neck, f linear between pins and zero at both ends. Its energy is that of
  a massless chain. So the patch value tends to exactly 1 - cos(pi/(m+1)), and (12) needs strictly more. In terms of K: A.3 gives
  K >= (T-1)/3 up to o(1), with T = 1/(1-cos(pi/(m+1))), but the first line of S needs K < (T-2)/5. The failure is by a fixed factor for each m.
* These fields are gauge covariant, neutral under the residual circles, and satisfy (9), (22) and (23). They lie in the sector that PLAN §5.9 leaves
  open. The size of the instanton is the "fluctuating local color singlet" of that paragraph.
* The effect is asymptotic. It does not say that S fails visibly at the lattice spacings of present simulations.

### I.6 What is not proved, and what would break the argument

1. T1 and T2 are semiclassical. No theorem controls small instantons in the actual conditional law. So this is not a rigorous counterexample.
2. T2 for ALL window fields u needs that the other modes cost at least about (a/r)^2, or an equivalent corrector argument. My power count says that the
   corrections are small. I have no proof.
3. *First thing to test:* if a typical h froze the parity of the charge, the argument would fall. For a smooth twist the charge is fixed by h. My reason against:
   item 3 of I.4 makes the law of the twist nearly uniform at every site, so a typical twist is not smooth.
4. The joining action at the lattice end (item 8) at fixed temporal links. G-E uses free temporal links. Restoring the holonomy class costs
   O(beta a/P) per site (ARGUED).
5. The margin for SU(2) is only the power 4/3. For SU(N) the power is 11N/3 - 6. It is positive for every compact simple group.

### I.7 Small changes of S that do not help (ARGUED)

Open ends in time (the load lives on a patch in the bulk); only exact loads, or only gauge-invariant ones (dv is both); only loads even under reflection
(the parity of the charge is even); only circle-invariant loads (dv is one); another gauge group; other fixed r or m. So I know no single specific repair.
What would survive: the consumer needs A >= lambda only on the marks. If the spectral part of A below lambda has vanishing weight in u_F for each mark F, then (16)
holds up to that weight, and (17)-(18) go through. For the neck modes this weight is O(J). The same device is on file for heat-bath layers:
gap-solve29-astra62.md:333-374, (28)-(30). I do not propose it as a target: I know no finite-window test for it, and stated on the marks it is close to the
physical covariance itself (G2, 13(d)).

### I.8 Independent evidence (CITED; read in the papers; indirect, since none treats one-forms or S)

* M. Lüscher, https://arxiv.org/abs/1006.4518, §4.3. SU(3), Wilson action, given physical size: the probability of fields "between the sectors" goes to zero like a^6.
* M. Lüscher, S. Schaefer, https://arxiv.org/abs/1105.4749, §§3.2-3.3. On periodic lattices the change of sector is a lattice artifact ("an instanton falling
  through the lattice") with a rapidly decreasing rate, and it breaks the a^-2 scaling of Langevin-type algorithms.
* G. McGlynn, R. Mawhinney, https://arxiv.org/abs/1406.4551, (4.2), Table 3, §4.3. The charge density diffuses in time with a coefficient ~ a^2, plus a separate tunnelling rate.
  These are the two rates in Lemma N (b). My arithmetic on their table (periodic lattices): r^2/(diffusion coefficient x tunnelling time) at r = 1 fm is
  13.9, 6.9, 2.8, 1.3, 0.37 at a = 0.200, 0.160, 0.133, 0.114, 0.100 fm. S needs this kind of ratio to stay away from 0. Only the direction counts:
  SU(3), another action, hybrid Monte Carlo and not Langevin, and no clean power law (chi^2 = 15.7 for 3 degrees of freedom).
* S. Schaefer, R. Sommer, F. Virotta, https://arxiv.org/abs/1009.5228, abstract. Exponent about 5 for the squared charge in pure gauge theory. Wilson loops decouple from these modes.
* G. Münster, C. Kamp, https://arxiv.org/abs/hep-th/0005084, (4), (29) and the four-dimensional case. Size density with exponent b-d-1, b = 11N/3; 7/3 for SU(2) in four dimensions.
* W. Bietenholz et al., https://arxiv.org/abs/1603.05630, §5. Four-dimensional SU(2), heat bath and hybrid Monte Carlo: the autocorrelation time of the charge
  increases drastically for decreasing lattice spacing.

### I.9 The exact text for the one check

(1) Lemma N and its two special cases. (2) The bound (I.2). (3) T1 for typical h. (4) T2 with the constant and the powers of I.4, items 4-8. If (1)-(4) hold, S is
false as worded at the level of semiclassical physics. It is then not a K1 kill in the strict sense of rule 13(g), because T1 and T2 are not theorems. The lead decides
what this means for the slot.

### I.10 Other new remarks (unchecked, none is needed above)

* N1. The lifting cost can be improved from (12) to 1 + 3K + o(1), and further to D(K) = [(1+3K) + sqrt((1+K)^2+8K^2)]/2, the largest eigenvalue of
  [[1+2K, sqrt(2K)], [sqrt(2K), K]] (A.3 before the last Cauchy-Schwarz step). The test is then K < T(T-1)/(3T-1): 1.508 (m=4), 2.255 (5), 3.136 (6), 4.151 (7), 5.300 (8).
  With it m = 4 is not empty.
* N2. The explicit SU(2) constant in A.2.
* N3. Open chain of U(1) rotors, V = -beta sum cos(t_(k+1) - t_k), w = sum f_k dt_k: Q(w) = beta E[sin^2] sum (f_(k+1) - f_k)^2 exactly. So the comparison for all vector loads
  sits exactly at the massless threshold although the chain has a gap for functions. Here B = 0 and closed forms need not be exact, so this is no counterexample to S.
* N4. For SU(2) the same frame field costs O(1/beta) through its structure constants, and about (a/x)^2/beta for frames smeared over a length x. So longitudinal modes do not
  break S by this route.
* N5. Objections through rare h look weak to me, by item 3 of I.4.

## J. Process notes

**Order of work.** Section A was written before I read PLAN §5. Then receipts (B), claims (C), guides (D), the rest. I am the only author; no subagent.

**What has only one route.** (7), (9), (19)-(21), (23) and (24) were rebuilt by hand along the route of PLAN. I have no second route for them. (8), the lift and
the threshold have one (A.2-A.4). A.2 covers SU(2) only; for other groups I rely on PLAN's averaging argument, which I checked.

**Not done, or not verified.**
* No replay and no check of the base construction, of the bounded approximation, or of the stress identification (excluded by the brief).
* Not every line range of the import ledger in 2558 §5.2 was opened (section F). The debit search is not exhaustive (section G lists what was not opened).
* The hash of FINISH.md differs from the one in the author's checkpoint (33c57010... against f9c41bc5...). I assume that later rows explain it. I did not compare the two versions.
* The three public papers of PLAN were read only at the places that PLAN uses. PLAN proves its own versions of the covariance and interval steps.
* Section I has been checked by nobody. T1 and T2 in it are semiclassical.
* The guides are small. G-A never came close to equality in the lift. G-C and G-D test a model, not the Wilson law. G-E tests one family of lattice fields.

**Errors of my own, corrected.** A <= 2 for odd n in A.6 (corrected in C.3, the conclusion stays). Three wrong entries in a first version of the table in C.8 (recomputed by
script). Wrong sign in the first version of G-E (caught by its preset control; the failed log is kept).

**Machine and files.** Lean 4.36.0, one job at a time, -j1 -M 4000, no other lean process, 68 and 69 percent memory free before the jobs. Numerics: one thread, nice, below
2 GB. I wrote only check.md and check-2565/. One search output went to the system temp folder by mistake and was deleted. No repository was edited, nothing was
committed, pushed or posted.

**Web.** I sent only generic public queries, and downloaded the HTML renderings (ar5iv) of the six public arXiv pages listed in I.8. They are treated as data. Copies: check-2565/refs/.

**Files.** check-2565/Window_replay.lean, Pin_replay.lean and their logs; Check2565.lean and check2565_lean.log; guides/ (CRITERIA.txt, ga, gb, gc, gd, ge, ge_bug, ge_tail);
scripts/numbers.py and numbers.log; bodies.py.

RESULT: PROVED/CHECKED — no claim of PLAN 2564.1 including §5 fails; CHECKED by hand: the invisible-sector bound (7)-(9) for every h, period and large beta, the lift (10)-(12), the interval lemma (13)-(14) with the sharp threshold 1-cos(pi/(m+1)), the finite observable steps (15)-(16), the charged-load bound (21), the restrictions (22)-(23) and the one-pin form (24); the implication from S to a full gap (17)-(18) holds conditional on the imports F1-F11; 2+5K and the sharper K+(1+sqrt(2K))^2 are both cleared, and both need m >= 5; the kernel replay is byte-identical and covers integer algebra only. FAILED — no estimate of PLAN; only the proof style that PLAN itself reports (end of §5.10). FIRST UNPROVED STEP — S for circle-invariant loads: open, neither proved nor refuted by a checked argument. DISPATCH — by the rules in force the literal S run can go now; my advice is to call first the fresh decision of PLAN §3.1 on section I (own, UNCHECKED: Lemma N and small-instanton neck modes argue that S is false for every r, m and K). No repair is earned, no endpoint moves.
