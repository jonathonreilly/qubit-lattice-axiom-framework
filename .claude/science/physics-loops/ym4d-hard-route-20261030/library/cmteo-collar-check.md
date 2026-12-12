# cmteo collar check (FINISH row 2326)

Status: done 2026-12-06. Labels: PROVED, CHECKED, ARGUED, GUESSED, CITED. Floating-point results are guides, never proof steps.
Author: Claude Opus 5.5, laptop subagent. Record read: `~/ym4d-lead/clone` at `b38b561bd6e1e07299d7faf8d8cdf213a9efd406`; `L` = `.claude/science/physics-loops/ym4d-hard-route-20261030`.
Read in full: `L/library/cmtej-replica-response.md`; `L/library/cmtei-signedseams-astra62.md` lines 1-165 (sections (1)-(3) and the whole-cut bound).
Scripts: `cmteo-collar-check/` next to this file. Own implementation; no code from the record was used.

## 0. Rejection criteria fixed before any calculation

Corner factors are rejected if any of these hold.
- C1. On a genuinely rewired 4D graph (dense determinants, product measure dphi/sqrt(2 pi)), a corner log differs from 2F_j, F_(j+1), F_(j+1), 2F_j by more than 1e-9 relative.
- C2. A quadrature of the mixed derivative over [0,1]^2 differs from 2(2F_j-F_(j+1)) by more than the quadrature error, for example by a factor 1 instead of 2.

The covariance inequality Phi <= U is rejected if any of these hold.
- V1. At some (s,t), Cov(J_0,J_1) differs from Cov(m_0,m_1) beyond roundoff (nonzero conditional covariance).
- V2. The collar (Schur) conditional mean differs from brute-force Gaussian conditioning on the full chain or the full 4D graph.
- V3. A computed U(D) is below Phi(D).

The continuum estimate is rejected if any of these hold.
- E1. At some tested (D, mr, j, cut), int_0^1 sup_t sqrt(v_i) ds exceeds 4 sum_k coth(D omega_k/2)/sinh((2w+1) omega_k).
- E2. The per-mode s-integral of the coefficient product differs from sinh(omega)/sinh((2w+1) omega).
- E3. U(D) grows without bound in D at fixed mr (for example like D^2 from the soft mode).
- E4. The pass mr=768 fails at some D >= 768.

Outcome of the criteria (details below): C1, C2, V1, V2, V3, E1, E2, E4 not triggered. E3 not triggered: U(D) converges at fixed mr (it rises by about O(a) toward a finite limit, no D^2 growth).

## 1. Answer in brief

1. **PROVED (variance bound).** For the massive Gaussian, Phi(D) <= U(D) for every D >= 8. The proof uses only the Markov property of the tilted law, the vanishing conditional covariance, and Cauchy-Schwarz. The corner logs are 2F_j, F_(j+1), F_(j+1), 2F_j, so int int Cov = 2(2F_j - F_(j+1)). CHECKED numerically on genuinely rewired 4D graphs.
2. **PROVED (envelope).** int_0^1 sup_t sqrt(v_0) ds <= 2 sqrt2 sum_k coth(D omega_k/2)/sinh((2w+1) omega_k). So the proposed factor 4 holds with room. The power 1 of sinh and the placement (2w+1) come from an exact identity, the integral over s of the collar coefficient product. The edge windows of width O(a) are paid exactly. Numerically the true per-mode value is about 1.39 coth/sinh (ratio 0.347 to the factor-4 form).
3. **PROVED (continuum budget, arithmetic checked in the Lean kernel).** For mr >= 110 and every integer D >= max(75, mr), U(D) < 1/100. Hence limsup U < 1/100. The proposed pass mr = 768, D >= 768 works: each envelope is below 443300 e^(-123) < 1/32, so U <= 15/2048. It is very conservative.
4. **Numerical guides (not proof).** The exact U(D) converges as D grows. Its limit crosses 1/100 near mr = 25.5. The proposed envelope crosses 1/100 near mr = 46.7 in the continuum. The signed Phi crosses 1/100 near mr = 9.6. U/Phi grows like e^(mr/2): about 1e5 at mr = 20 and 5e7 at mr = 32.
5. **PROVED (lower bound on U itself).** U(D) >= Phi(D) >= 15 log coth(mr/2) for every D >= 8. So U(D) > 1/100 for every D when mr <= 7.9. Between mr = 25.5 and 46.7 the envelope fails but U itself is below 1/100 (numerical guide).
6. **Slow-state control (exact sums, guide).** In the positive two-state transfer, U >= the fold log[(1+x)^2/(1+x^2)], and U/fold -> 1 as x -> 1. So the budget never hides a slow state; it costs at least the true fold. For fixed x < 1, U converges in D and decays roughly like sqrt(x).
7. **Scope.** Every structural step (Markov, conditional covariance, Cauchy-Schwarz, corners) is measure-independent. The only Gaussian-specific step is the collar decay of the conditional mean, which here comes from explicit transverse modes. For Wilson tori that step is a quantitative decay across a collar of physical length r/8, i.e. a gap input at the box scale (ARGUED). The scalar test gives no comparison between the two measures.

## 2. Setting and locality

Notation. B_j has short axis period D and transverse periods L_i in {D, 2D}. Two sheets b = 0,1. The cuts are the bonds from layer 0 to 1 and from layer h to h+1, h = floor(D/2). The log weight is -(1/2) phi^T A(s,t) phi, with dphi/sqrt(2 pi) at each site. On a cut bond at transverse site x the straight pair (b,b) has weight 1-s and the crossed pair (b,1-b) has weight s. Thus the cross term is (1-s)(phi^0_0 phi^0_1 + phi^1_0 phi^1_1) + s(phi^0_0 phi^1_1 + phi^1_0 phi^0_1).

**PROVED (positivity).** A(s,t) = (ma)^2 I + sum over edges of weight times (e_x - e_y)(e_x - e_y)^T, with all weights in [0,1] for s,t in [0,1]. So A(s,t) >= (ma)^2 I > 0. The tilted law is a centred Gaussian Markov field on the union graph of nonzero weights.

**PROVED (scores).** J_0 = d(log weight)/ds = -sum_x (phi^0_0x - phi^1_0x)(phi^0_1x - phi^1_1x) = -2 sum_x phi^-_0x phi^-_1x, with phi^± = (phi^0 ± phi^1)/sqrt2. It depends only on layers 0 and 1. Likewise J_1 on layers h, h+1.

**PROVED (locality).** Let I_0 be layers -w+1..w and I_1 layers h-w+1..h+w, both sheets, w = floor(D/8) >= 1. The boundary layers are L_0 = -w, R_0 = w+1, L_1 = h-w, R_1 = h+1+w. For D >= 8, h >= 2w+1 and D-h >= 2w+1, so no edge joins I_0 to I_1 (the boundary layers may coincide, which is harmless). Given the exterior E, the fields on I_0 and I_1 are conditionally independent. The conditional law of I_0 has precision A_(I_0 I_0), which depends on s only, and mean -A_(I_0 I_0)^(-1) A_(I_0 E) phi_E, which depends on layers L_0, R_0 only (both sheets). Therefore:
- Cov(J_0, J_1 | E) = 0, and Cov_(s,t)(J_0,J_1) = Cov_(s,t)(m_0, m_1).
- m_0 = E[J_0|E] = const(s) + (quadratic form in the boundary values at L_0, R_0). It depends on s and the boundary values; its law depends on (s,t).
- If X is any function of the interior with E[X|E] = 0, then E[J_0 - X | E] = m_0. Subtracting such a term changes nothing in Cov(m_0,m_1) or v_0.
- The variance with the exterior held fixed, E Var(J_0|E), is a different term. It is the extensive part: at mr = 24, s = t = 1/4, Var(J_0) = 201, 2769, 27219 for D = 16, 32, 64 (about 0.1 D^3), while v_0 = Var(m_0) = 1.2e-4, 1.8e-4, 2.4e-4 (`extras.out`). U uses only v_0.

**PROVED (inequality).** By Cauchy-Schwarz, Cov(m_0,m_1) <= sqrt(v_0 v_1). With (3) below, Phi = (1/2) sum_j 2^(3-j) int int Cov <= U.

## 3. Corner factors, the factor 2, and multipliers

**PROVED.** Relabel the sheets on layers 1..h (b -> 1-b). This permutes the variables and preserves the product measure and the action. It maps (s,t) = (1,1) to (0,0) and (1,0) to (0,1). At (0,0) the graph is two copies of B_j. At (1,0) following sheet 0 along the axis returns after 2D steps on sheet 0, so the graph is B_(j+1) with the same per-site mass and bond terms. Hence log Z at 00,10,01,11 is 2F_j, F_(j+1), F_(j+1), 2F_j. The log weight is linear in (s,t), so d_s d_t log Z = Cov_(s,t)(J_0,J_1), and

    int_[0,1]^2 Cov_(s,t)(J_0,J_1) ds dt = 2(2F_j - F_(j+1)).                    (3)

This is (3) of row 2272 (CITED: `L/library/cmtei-signedseams-astra62.md:32`). The telescope 16F_0 - F_4 = sum_j 2^(3-j)(2F_j - F_(j+1)) gives Phi = (1/2) sum_j 2^(3-j) int int Cov.

**PROVED (multipliers).** A per-site factor kappa adds |B_j| log kappa to F_j and 2|B_j| log kappa to every corner. It cancels in (3) and in Phi, since |B_4| = 16|B_0|. A factor c per connected torus (for example a zero-mode normalization) adds log c per component. Then 2F_j - F_(j+1) gains (2-1) log c, and Phi gains (8+4+2+1) log c = 15 log c. The interpolation Z(s,t) lives on fixed variables with a fixed product measure, and at fractional (s,t) there is no component count. So the interpolation cannot see c. The correct statement is Phi_c = Phi_1 + 15 log c <= U + 15 log c: the term must be added outside the integral. With m > 0 and dphi/sqrt(2 pi) no such c appears (c = 1). No massless zero mode is used anywhere in this note.

**CHECKED (genuinely rewired 4D graphs, dense determinants, no Fourier; `genuine.py`, `genuine.out`).**
- Corners on true B_j for D = 3 (mr = 1.5) and D = 4 (mr = 2.0, 0.7), all j: max relative error 3.3e-15 against 2F_j, F_(j+1), F_(j+1), 2F_j computed on independently built tori.
- Gauss-Legendre quadrature (12 x 12) of (1/2) tr(A^-1 dA/ds A^-1 dA/dt) on the rewired graph: ratio to 2(2F_j - F_(j+1)) is 0.9999999981 (D = 4, transverse 4^3, mr = 2), 0.9999975 (D = 3, transverse 3x6x6), 0.99986 (D = 5, transverse 2x3x4). The factor is 2, not 1.
- Conditional test on rewired graphs (D = 8, 12, 16 with w = 1, 1, 2, small transverse sizes, four (s,t) points each): Cov(J_0,J_1) from the full Green function equals Cov(m_0,m_1) from boundary conditioning to 10 digits; v_0, v_1 agree with the mode formulas to 10 digits; |Cov| <= sqrt(v_0 v_1) at every point; m_0 depends only on layers L_0, R_0.
- Two-state transfer: (1/2) int int Cov(m_0,m_1) equals log[(1+x)^2/(1+x^2)] to 7 digits at every tested (D, x) (`twostate.out`, `twostate2.out`).

## 4. Mode reduction and collar elimination

**PROVED.** A(s,t) commutes with transverse translations and with the global sheet swap. In the real orthonormal transverse Fourier basis (cos and sin modes; Jacobian 1) and the ± basis, A(s,t) is a direct sum. The even channel does not depend on (s,t). For a real mode r with 2(cosh omega_r - 1) = (ma)^2 + 4 sum_i sin^2(pi k_i/L_i), the odd channel is a periodic chain with diagonal 2cosh omega, hopping 1, except hopping c_s = 1-2s on bond (0,1) and c_t = 1-2t on bond (h,h+1). The modes are independent in the tilted law, and J_0 = -2 sum_r psi_(0r) psi_(1r). Per mode the corner difference is 2 log coth(D omega/2), the doubled fold; so 2F_j - F_(j+1) = sum_k log coth(D omega_k/2).

**PROVED (collar).** Between L_0 and endpoint 0 there are w-1 collar sites. For a Dirichlet chain of n sites with diagonal 2cosh omega and unit hopping, G_11 = sinh(n omega)/sinh((n+1)omega) and G_1n = sinh omega/sinh((n+1)omega). Eliminating the collar gives the endpoint diagonal
    d = 2cosh omega - sinh((w-1)omega)/sinh(w omega) = sinh((w+1)omega)/sinh(w omega),
and the endpoint-boundary coupling kappa = sinh(omega)/sinh(w omega), as proposed. The conditional mean of (psi_0, psi_1) is kappa P^(-1)(psi_L, psi_R) with P = [[d, -c],[-c, d]], c = 1-2s. So mu_0 = a.X, mu_1 = b.X with X = (psi_L, psi_R), a = kappa(d, c)/(d^2-c^2), b = kappa(c, d)/(d^2-c^2). The conditional mean of the score is m_0 = -2 sum_r [G_01 + mu_0 mu_1]. With C_r the 2x2 covariance of X under the tilted law, Var(mu_0 mu_1) = (a C a)(b C b) + (a C b)^2.

CHECKED (`test_modes.py`): the closed-form 4x4 Schur complement on the boundary sites agrees with brute-force conditioning of the full chain to 9e-14 relative (D = 8, 11, 16, 24, 33; w = 0.05, 0.3, 1.1; five (s,t) points each, including s = 1/2 and s near 1), and the conditional mean uses exactly the sites L_0, R_0. Per-mode quadrature of int int Cov gives 2 log coth(D omega/2) to 10 digits for D = 16, 17, 24.

## 5. The envelope (PROVED)

**Theorem 1.** For D >= 8, m > 0 and each j,

    int_0^1 sup_t sqrt(v_0(s,t)) ds <= 2 sqrt2 sum_k [G^per_00(omega_k) + G^per_(0,2w+1)(omega_k)] sinh(omega_k)/sinh((2w+1)omega_k)
                                     <= 2 sqrt2 sum_k coth(D omega_k/2)/sinh((2w+1) omega_k),

with G^per the periodic chain Green function, G^per_00 = coth(D omega/2)/(2 sinh omega). The same bound holds for int_0^1 sup_s sqrt(v_1) dt.

*Proof.* (i) v_0 = 4 sum_r Var(q_r), q_r = mu_0 mu_1 of mode r, by independence of modes. So sqrt(v_0) <= 2 sum_r sqrt(Var q_r).
(ii) (a C b)^2 <= (a C a)(b C b) since C >= 0. So Var q_r <= 2 (a C a)(b C b) <= 2 ||C_r||^2 |a|^2 |b|^2, and |a| = |b| = kappa sqrt(d^2+c^2)/(d^2-c^2).
(iii) Write A(s,t) = 2cosh omega I - H. |H_xy| <= (H_per)_xy entrywise and ||H|| <= 2 < 2cosh omega. The Neumann series gives |A^(-1)_xy| <= G^per_xy for all s,t in [0,1]. L_0 and R_0 are 2w+1 bonds apart. So ||C_r|| <= max row sum <= G^per_00 + G^per_(0,2w+1) <= 2 G^per_00 = coth(D omega/2)/sinh omega, uniformly in (s,t).
(iv) With c = 1-2s, (d^2+c^2)/(d^2-c^2)^2 = d/dc [c/(d^2-c^2)]. Hence
    int_0^1 kappa^2 (d^2+c^2)/(d^2-c^2)^2 ds = kappa^2/(d^2-1) = sinh(omega)/sinh((2w+1)omega),
using d^2 - 1 = sinh((2w+1)omega) sinh(omega)/sinh^2(w omega) (from sinh^2 A - sinh^2 B = sinh(A+B) sinh(A-B)). This integral covers the whole interval, including the edge windows near s = 0 and s = 1.
(v) Combine: sup_t sqrt(v_0(s,t)) <= 2 sqrt2 sum_r ||C_r||_sup |a_r(s)||b_r(s)|, and integrate in s. For cut 1 the collar and the Green function bound are the same. ∎

Then int int sqrt(v_0 v_1) <= (int sup_t sqrt v_0 ds)(int sup_s sqrt v_1 dt), so U <= (1/2) sum_j 2^(3-j) E_j^(0) E_j^(1).

**Test of the three features.**
- Power of the denominator: one power of sinh, exact by (iv). CHECKED: quadrature of int |a||b| ds equals sinh omega/sinh((2w+1)omega) to 11 digits for the soft mode, k = (1,0,0) with L = D, and k = (1,1,0) with L = 2D, at mr = 8 and 24, D = 64..512 (`permode.out`).
- Boundary placement: (2w+1) omega, from d^2 - 1. The ratio of the true per-mode envelope to 4 coth/sinh is 0.3474 at mr = 8 and 0.3467 at mr = 24 (D = 512, soft mode). It does not drift with mr, so the exponent rate is right.
- Numerical factor: 4 is valid; 2 sqrt2 suffices; the true per-mode constant is about 1.39 (guide).

**Edge windows (guide).** For the soft mode the integrand sup_t sqrt(v_0) has half-width in s of about omega/4, i.e. O(a). Its height is O(1/a). At mr = 24, D = 2048, 96% of int sup_t sqrt(v_0) ds comes from strips of total width 0.24 within 10 omega of s = 0 or 1. Dropping these strips would make the budget falsely small; the identity (iv) pays them.

## 6. Uniform continuum budget (PROVED; arithmetic Lean-checked)

**Theorem 2.** Let mr >= 110 and D an integer with D >= max(75, mr). Then for each j and each cut, E := 4 sum_k coth(D omega_k/2)/sinh((2w+1)omega_k) <= 443300 e^(-0.161 mr), and U(D) <= 1.474e12 e^(-0.322 mr) < 1/100. For mr = 768 and D >= 768, E < 1/32 and U <= 15/2048.

*Proof.* Put N = 2w+1, w = floor(D/8); omega is the mode frequency.
(a) N >= (D-3)/4 >= 0.24 D for D >= 75 [Lean collarLen].
(b) Write 2 sinh(omega/2) = sqrt(M), M = (ma)^2 + sum_i 4 sin^2(pi k_i/L_i) <= 13 (ma <= 1). Let Y = sqrt13/2, so 1.8027 <= Y <= 1.80285 [yLow, yHigh] and 0.7Y <= 1.262 [yScaled]. From e^(-1.262) >= sum_(n<=11) (-1.262)^n/n! >= 5/18 (odd alternating Taylor truncation; [expNeg, divExact]) we get e^(1.262) <= 3.6, hence sinh(1.262) <= (3.6 - 1/3.6)/2 <= 1.8027 <= Y [sinhStep]. So arcsinh(Y) >= 0.7Y. As arcsinh is concave, arcsinh(y) >= 0.7 y for 0 <= y <= Y, hence omega >= 0.7 sqrt(M).
(c) Take k_i in (-L_i/2, L_i/2]. Jordan's inequality gives 4 sin^2(pi k_i/L_i) >= 16 k_i^2/L_i^2 >= 4 k_i^2/D^2. So D omega >= 0.7 sqrt((mr)^2 + 4|k|^2) and N omega >= 0.168 sqrt((mr)^2 + 4|k|^2) [c1].
(d) sqrt(A^2+B^2) >= 0.96A + 0.28B [c2]. So N omega >= 0.161 mr + 0.094|k| >= 0.161 mr + 0.054 |k|_1 [c3, c4, c5].
(e) The k are distinct integer vectors, so sum_k e^(-0.054|k|_1) <= coth(0.027)^3. Using 1 - e^(-0.054) >= 0.054 - 0.054^2/2, coth(0.027) <= 38.1 [cothStep], and 38.1^3 <= 55400 [cube].
(f) e >= 2.718 [eLow] and 2.718^20 >= 20001 [e20]. With N omega >= 0.161 mr >= 10 this gives 1/sinh(N omega) <= 2.0001 e^(-N omega); with D omega/2 >= 0.35 mr >= 10, coth(D omega/2) <= 1.0001.
(g) E <= 4 x 1.0001 x 2.0001 x 55400 e^(-0.161 mr) <= 443300 e^(-0.161 mr) [envConst]. By Theorem 1 (factor 4 >= 2 sqrt2) and section 5, U <= (1/2)(8+4+2+1) E^2 <= 1.474e12 e^(-0.322 mr) [uConst].
(h) For mr >= 110, e^(0.322 mr) > e^35 >= 2.718^35 >= 1.474e14 [uFinal], so U < 1/100. For mr = 768, 0.161 x 768 >= 123 [pass768a] and 443300 x 32 <= 2.718^123 [pass768b], so E < 1/32 and U <= (15/2)/1024 = 15/2048. ∎

So **some finite mr gives limsup U(D) < 1/100: yes, PROVED for every mr >= 110.** The real-analysis steps in (a)-(h) are written above and were checked by me only; the integer facts are kernel-checked (section 11).

## 7. Exact U, envelopes and Phi (numerical guides; `budget.py`, `sweep1.out`, `sweep2.out`, `phi.py`, `phi.out`, `contenv.out`)

Exact U(D) (lattice mode sums; modes truncated where their weight is below e^(-40) relative; 130 x 130 graded Gauss-Legendre grid in (s,t)):

| mr | D=256 | D=512 | D=1024 | D=2048 | limit (extrap.) | Phi (continuum) |
|---|---|---|---|---|---|---|
| 20 | 8.70e-2 | 9.85e-2 | 1.050e-1 | 1.084e-1 | ~1.12e-1 | 8.21e-7 |
| 24 | 1.444e-2 | 1.667e-2 | 1.794e-2 | 1.863e-2 | ~1.93e-2 | 1.95e-8 |
| 28 | 2.32e-3 | 2.72e-3 | 2.96e-3 | 3.09e-3 | ~3.2e-3 | 4.45e-10 |
| 32 | 3.63e-4 | 4.34e-4 | 4.77e-4 | 5.01e-4 | ~5.2e-4 | 9.87e-12 |
| 40 | 8.43e-6 | 1.04e-5 | 1.17e-5 | 1.24e-5 | ~1.3e-5 | 4.57e-15 |
| 48 | 1.87e-7 | 2.38e-7 | 2.71e-7 | 2.91e-7 | ~3.1e-7 | 2.00e-18 |

At small mr (D = 16..128): mr = 4: U = 16.7, 28.7, 39.4, 46.8 (Phi = 1.15); mr = 8: U = 2.77, 5.74, 8.91, 11.4 (Phi = 0.040); mr = 16: U = 0.065, 0.150, 0.282, 0.409 (Phi = 3.3e-5). The increments roughly halve per doubling of D: convergence at rate O(a), no D^2 growth from the soft mode. Odd D: at mr = 24, U(255) = 2.10e-2 and U(257) = 1.52e-2 (w = 31 and 32). The floor in w shifts finite-D values by a factor e^(O(mr^2/D)); the limit is the same.

Thresholds for 1/100 (log-linear interpolation, guides): exact U, mr ~ 25.5; proposed envelope bound (1/2) sum 2^(3-j)(4 sum coth/sinh)^2 in the continuum, mr ~ 46.7 (with 2 sqrt2: ~45.1); signed Phi, mr ~ 9.6. The continuum envelope at mr = 768 is E_0 = 3.6e-79, E_3 = 2.9e-78.

The product of the actual integrated envelopes, (1/2) sum_j 2^(3-j) (int sup sqrt v_0)(int sup sqrt v_1), agrees with U to 0.1% at mr >= 20: the factorization loses nothing here. (At mr = 32, D = 1024 it is 4.769e-4 against U = 4.7706e-4; the grid sup slightly underestimates the true sup. This is grid error, not a failure of a proved inequality.) The loss is in the per-mode sum outside the square root: the proposed envelope exceeds the actual integrated envelope by a factor of 40 to 70 at mr = 24..48.

Per-mode values (`permode.out`, mr = 8, D = 64, 128, 256, 512): the soft mode k = 0 has U_k = 0.051, 0.062, 0.067, 0.071 (converging) against its fold 6.71e-4; k = (1,0,0) with L = D has U_k = 0.0159..0.0234, fold 7.6e-5; k = (1,1,0) with L = 2D has U_k = 0.028..0.039, fold 2.1e-4. Per mode U_k >= fold_k at every mesh, as Cauchy-Schwarz requires.

## 8. Comparison with the signed determinant difference

In the same normalization Phi = sum_j 2^(3-j) sum_k log coth(D omega_k/2), which tends to its continuum value at rate O(a^2) (table). U/Phi is 14 to 40 at mr = 4, about 1.3e5 at mr = 20, 9.6e5 at mr = 24, 5e7 at mr = 32. The signed sum decays like e^(-mr); the collar budget decays like e^(-mr/2), because the collars and the boundary-to-boundary transport use only half of each arc. The signed value was never used to bound U.

## 9. Two-state slow-state control (exact finite sums, guide; `twostate.py`, `twostate2.py`)

Transfer T = [[(1+y)/2, (1-y)/2], [(1-y)/2, (1+y)/2]] (eigenvalues 1, y; strictly positive), x = y^D, two replicas, the same cuts and collars. The swap score at a cut takes the values 0 and ±2 log((1+y)/(1-y)), about ±2 log D: it is unbounded as D grows, and the tilt windows shrink like 1/log D.

| x | D=32 | D=512 | D=8192 | D=32768 | fold | U/fold (32768) |
|---|---|---|---|---|---|---|
| 0.5 | 0.861 | 0.931 | 0.9376 | 0.9379 | 0.5878 | 1.60 |
| 0.01 | 0.283 | 0.543 | 0.5706 | 0.5720 | 0.01980 | 28.9 |
| 1e-4 | 0.0188 | 0.0617 | 0.0683 | 0.0686 | 2.0e-4 | 343 |
| 1e-8 | 8.3e-5 | 6.3e-4 | 7.73e-4 | 7.82e-4 | 2.0e-8 | 3.9e4 |

At D = 128: x = 0.9 gives U = 0.7021 against fold 0.6904; x = 0.99 gives 0.69327 against 0.69312.

Findings. Phi <= U holds at every point (it is PROVED in general by sections 2-3; the chain is Markov). U converges in D for fixed x even though the score grows like log D. U decays roughly like 8 sqrt(x) while the fold decays like 2x. As x -> 1 the fold tends to log 2 and U/fold -> 1. **Scope:** the collar budget captures a slow common state completely (it passes the common-sign control of row 2288 section 2.1), so it can never be smaller than the true fold. When a slow state exists the budget is at least log 2; it certifies nothing that the signed quantity does not already have. Its smallness needs fast decorrelation across one collar.

## 10. Envelope failure versus a lower bound on U

- **PROVED lower bound.** Each j has the mode k = 0 with D omega_0 <= mr, and every term of Phi is positive. So U(D) >= Phi(D) >= 15 log coth(mr/2) for all D >= 8. For mr <= 7.9 this exceeds 1/100 (15 log coth(3.95) = 0.0111). In that range the budget itself fails, whatever the envelope.
- Between mr ~ 9.6 and ~ 25.5 (guides) Phi < 1/100 but the exact U > 1/100: the positive budget fails while the signed quantity passes. This is a failure of U, not of the envelope.
- Between mr ~ 25.5 and ~ 46.7 (guides) U < 1/100 but the proposed envelope bound does not show it. This is a failure of the envelope only.
- From mr = 110 on the bound is PROVED (section 6); the proposed pass at 768 is valid with a margin of about e^(-120).

## 11. Verification and process

Lean. File `cmteo-collar-check/Collar.lean` (sha256 397138693c07b6dfce21b99c230064989825d1c465438b86a23d8e54206506ec), copied to "/Volumes/SANDISK SSD/lean-replay/r2326/Collar.lean" on the Mac mini (69% free memory before the run). Command `~/.elan/bin/lean -j1 -M 4000 Collar.lean`, Lean 4.36.0, plain `decide` and one `omega`; no native_decide, no sorry; zero errors or warnings. `#print axioms` output, verbatim:

```text
'Collar2326.expNeg' does not depend on any axioms
'Collar2326.divExact' does not depend on any axioms
'Collar2326.sinhStep' does not depend on any axioms
'Collar2326.yLow' does not depend on any axioms
'Collar2326.yHigh' does not depend on any axioms
'Collar2326.yScaled' does not depend on any axioms
'Collar2326.cothStep' does not depend on any axioms
'Collar2326.cube' does not depend on any axioms
'Collar2326.collarLen' depends on axioms: [propext, Quot.sound]
'Collar2326.c1' does not depend on any axioms
'Collar2326.c2' does not depend on any axioms
'Collar2326.c3' does not depend on any axioms
'Collar2326.c4' does not depend on any axioms
'Collar2326.c5' does not depend on any axioms
'Collar2326.eLow' does not depend on any axioms
'Collar2326.e20' does not depend on any axioms
'Collar2326.envConst' does not depend on any axioms
'Collar2326.uConst' does not depend on any axioms
'Collar2326.uFinal' does not depend on any axioms
'Collar2326.pass768a' does not depend on any axioms
'Collar2326.pass768b' does not depend on any axioms
```

The kernel checks only the integer inequalities. The reductions from the real inequalities to them (Taylor truncation signs, concavity of arcsinh, Jordan's inequality, monotonicity of t - 1/t) are in section 6 and were checked by me only.

Numerics. Python with numpy, `nice -n 15`, one BLAS/OMP thread, well under 2 GB (largest dense matrix 4096 x 4096). Scripts and outputs in `cmteo-collar-check/`: `modes.py`, `test_modes.py`, `genuine.py`/`genuine.out`, `budget.py`/`sweep1.out`/`sweep2.out`/`odd.out`, `permode.py`/`permode.out`, `contenv.py`/`contenv.out` (its Phi column underflows for mr >= 40; use `phi.out`), `phi.py`/`phi.out`, `extras.py`/`extras.out`, `twostate.py`/`twostate.out`/`twostate2.py`/`twostate2.out`, `Collar.lean`, `lean.out`. The budget's own Phi column in the sweep files loses digits through log(1/tanh) for mr >= 32; `phi.out` uses a stable log1p form. All numerics are guides. The extrapolated limits and thresholds in sections 7-10 are log-linear interpolations of guides.

Independence. Two derivations of every conditional quantity: (1) dense Green functions and direct Gaussian conditioning on the full chain and on genuinely rewired 4D graphs, with no Fourier and no collar formula; (2) the closed-form collar and 4x4 boundary Schur complement in mode space. They are different code paths in the same scripts, written by the same author; they are not an independent review. Nobody else has checked this note.

Not done. No exact Lean computation of U itself; no rigorous continuum value of U below mr = 110; no statement about Wilson tori. The committee's own collar derivation file was not read; this is an independent calculation from the brief.

RESULT: PROVED for the massive nearest-neighbour Gaussian: corner logs 2F_j, F_(j+1), F_(j+1), 2F_j and int int Cov = 2(2F_j - F_(j+1)) (a per-torus constant c adds 15 log c outside the interpolation, a per-site constant cancels); the conditional covariance across the two collars vanishes, so Phi(D) <= U(D); the proposed envelope holds with 2 sqrt2 in place of 4 (one power of sinh, placement (2w+1)omega, edge windows paid exactly); and U(D) < 1/100 for every mr >= 110 and D >= max(75, mr), so limsup U < 1/100; the pass mr = 768, D >= 768 with envelopes < 1/32 and U <= 15/2048 is valid (integer steps Lean-checked, no axioms beyond propext/Quot.sound in one lemma). PROVED lower bound: U >= Phi >= 15 log coth(mr/2), so U > 1/100 for mr <= 7.9. Guides: exact U converges in D with threshold mr ~ 25.5, envelope threshold ~ 46.7, signed threshold ~ 9.6; U/Phi ~ e^(mr/2). Two-state control: U >= fold, U/fold -> 1 as x -> 1, so the budget cannot hide a slow state. FAILED: nothing in the Gaussian budget; the envelope is lossy by 40-70x. First unproved step for the Wilson trial: a decay bound across a collar of physical length r/8 for the conditional mean of the Wilson swap score as a function of the boundary links (the analogue of Theorem 1 step (iii)-(iv)), which is gap-type input at the box scale and has no transverse mode decomposition.
