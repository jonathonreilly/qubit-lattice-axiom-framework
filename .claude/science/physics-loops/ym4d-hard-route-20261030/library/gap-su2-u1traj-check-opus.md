# Check of rows 1822 and 1823 on (U1-TRAJ) (FINISH row 1824, gap-su2-u1traj-check-opus)

Checker: Claude Opus 5.5 (this file). Branch claude/ym4d-hard-route at 7e586b879.
Inputs: ladders/SU2.md (rung S5), gap-purity-direction3-astra62.md (row 1814),
gap-su2-magsign-check-opus.md (row 1821), gap-su2-magsign-u1-neon.md (row 1822),
gap-su2-u1traj-astra62.md (row 1823).

## Plan

1. Read the five inputs in full.
2. (A) Check row 1822 Theorems 3A, 3B line by line. Check row 1823 main theorem and (16), (17).
   Recompute key constants with exact code (scripts outside the clone).
   Check the uses of Guth 1980 and Froehlich-Spencer 1982.
3. (B) Is row 1822's verdict "S5 does not survive" correct under check 1821's limit?
4. (C) Does row 1823's heat-flow rejection transfer to F's Wilson-flow read; what does (17) need?
5. (D) Status of S5 on crux-card test 2; the single closing statement.
6. RESULT line.

## Log

### Step 1. Sources read (done)

The pull moved the branch to 7e586b879. I read in full: rung S5 of ladders/SU2.md,
row 1814 (155 lines), check 1821 (204 lines), row 1822 (287 lines), row 1823 (278 lines).
I also read test 2 of the crux card (section 3) and the on-file literature reading
prior/gap-lit-u1.md (42 lines), which both rows rely on for Guth and Froehlich-Spencer.

Limit fixed by check 1821 and row 1814: L, M, g_0, r, b, tau fixed before K;
n = l L^K, l = 2048 b r, u = n/512, s_r = r L^K, beta = beta_K, with
beta_K / (K log L) -> 11/(3 pi^2). Row 1814 states that the U(1) twin keeps
"the numerical coupling beta_K", and that one evaluates the sign "even when a
twin misses the calibration interval".

### Step 2. Exact recomputation (done)

Scripts are in `/private/tmp/claude-501/u1traj-check-1824/`, outside the clone.
Both run with `python3 -I` (the user site directory is appended to sys.path by
hand, since -I drops it).

- `exact_checks.py` (fractions.Fraction and sympy; 333/106 < pi < 355/113):
  50 checks, 49 PASS, 1 FAIL. The FAIL is a planted test of a rounded step
  in row 1822 (see Step 3). Confirmed, among others: the integral
  8828/10395 of row 1822 (T1.1) and the bound J(a) <= 1 - a/6 + a^2/30;
  c_0 < 87/1000; beta_cal < 63/1000; Turan coefficients of I_1^2 - I_0 I_2
  positive up to x^12; 22/(6858 pi^2) < 1/2500; the thermal piece < 1/10^4;
  c_0(b) < 9/100; 22 - 10 sqrt2 < 7.86 and (22 - 10 sqrt2) 11/(3 pi^2) < 2.92;
  (255/256)^2 = 65025/65536 > 99/100; (127/128)^2 > 4/9;
  cos(pi/5) < 33/40; the cube minima 3, 2 + 5(1 - cos(pi/5)), 4 all > 11/4;
  the square case 2 + 20(1 - cos(pi/5)) > 11/2; 121/(6 pi^2) > 2 + 1/120;
  121/(3 pi^2) > 4; 58 > 3 x 19; the Legendre majorant maximum 6/59 < 1;
  511 < 24^2; (3/16)^2 = 144/4096 > 127/4096; and the SU(2) slope
  8 b_0 = 11/(3 pi^2) with b_0 = 11 N/(48 pi^2), N = 2.
- `guide_numerics.py` (floating point, GUIDE ONLY, a different data path):
  c_0 from (T1.1) by quadrature = 0.0832300, so beta_cal = 0.06004 and
  9 sqrt2 beta_cal = 0.764 (this agrees with check 1821's 0.083230);
  random-search minimum of the charged-cube energy 2.986 (analytic 2.955);
  square-case minimum 5.8197 at x = pi; the Legendre supremum 0.096;
  [(2/pi) arcsin sech(pi/512)]^2 = 0.9922028; [(2/pi) arcsin sech(pi/256)]^2
  = 0.98444.

### Step 3. (A) Row 1822 (Gemini 4 Neon), line by line (done)

| Claim | Verdict | Reason |
|---|---|---|
| Thm 1 Part 1: (T1.1) and c_0 <= 8828/(10395 pi^2) < 87/1000, beta_cal < 63/1000 | HOLDS | Schwinger substitution and the three Gaussian integrals re-derived; both Taylor majorants are nonnegative on [0, 1], so their product bounds the integrand; integral recomputed exactly. Cosmetic: "beta_cal < 63/1000, hence 9 sqrt2 beta_cal < 4/5" does not follow from the rounded 63/1000 (2(9 x 63/1000)^2 > 16/25, planted FAIL). It does follow from c_0 < 87/1000 directly. Only theta < 1 is used, and that holds. |
| Thm 1 Part 1: c_0(b) < 9/100 for b >= 4 | HOLDS for the constants (recomputed); Poisson and Riemann-sum set-up not redone (UNVERIFIED) | Used only for Clause 1 in Thm 3A. |
| Thm 1 Part 2: Dobrushin sum <= 9 sqrt2 beta | HOLDS | 18 neighbour links per link in 4D; |A| <= 2 beta; Var(sin(theta - psi)) <= 1/2 from E cos^2 >= 1/2 and I_1^2 >= I_0 I_2 (series re-derived; coefficients checked); Cov <= (1/2) sqrt(Var u). |
| Thm 1 Part 3: |E_t[F_0 F_w]| <= 3 n^3 theta^floor(w/2) | HOLDS | The cut plaquettes lie outside the slab, so the slab law is the untwisted one for every cut. The path sum can carry an extra factor 1/(1 - theta); this does not change the limit. Scope: fixed beta < 1/(9 sqrt2), which is limit (iii) of check 1821, not the trajectory. It extends row 1814's strong-coupling range beta <= 1/400. |
| Thm 2A (T2.1) | HOLDS AFTER CORRECTION | The second-derivative step gives beta E_0[(sum h_p sin)^2] <= sum_p h_p^2 E_0 cos theta_p. Time and space plaquettes have different means when t differs from n, so one common E_0[cos theta_p] is not justified. The bound sum h_p^2 / beta holds in any case. |
| Thm 2A (T2.2) | NOT CHECKED line by line | Not used by Thms 3A, 3B or the verdict. |
| Thm 2A (T2.3), (T2.4) | HOLDS | d_s of the lift is conserved; the harmonic part is also constant and sits in f^cl; Duhamel is exact. |
| Thm 2B items 1, 2 | HOLDS (standard Villain Hodge factorization; constants recomputed) | Not used by the verdict. |
| Thm 2B item 3: explicit cosine pi-plaquette cost 22 - 10 sqrt2, exponent < 2.92 < 3 | HOLDS | Consistent with row 1823: there every plaquette with angle near pi costs more than 11/2 locally, and 11/2 < 7.86. Both say: near-pi plaquettes are rare per plaquette (row 1823: O(n^(-2-delta'))) but occur somewhere on a slice. |
| Section 4.1, Guth 1980 | HOLDS AFTER CORRECTION | On file (prior/gap-lit-u1.md: abstract only, full text refused) Guth gives a Coulomb-form Wilson-loop lower bound for the Villain action at g^2 < 0.168. Row 1822's "perimeter-law lower bound" is a weaker reading of that. Guth says nothing about the cosine action. |
| Section 4.1, Froehlich-Spencer 1982, items (i), (ii) | HOLDS | On file (full scan read): perimeter lower bound and non-summable field-strength correlations at large beta; detailed proof for Villain; the cosine extension is stated with its proof omitted. |
| Section 4.1, Froehlich-Spencer item (iii): beta_eff(beta) = beta(1 - o(1)), Villain correction O(e^(-c beta)), cosine one-loop shift -1/4 | FAILS as a citation (UNVERIFIED) | The on-file reading records no renormalized coupling theorem. The -1/4 shift comes from a perturbative recollection in gap-lsij-scale-opus.md, not from FS. Row 1823 also marks this UNVERIFIED. Consequence: beta_eff in (GSL-beta) has no source definition; the hypothesis must define it. |
| "Honest scope boundary": neither paper gives the flowed scaling limit | HOLDS | Agrees with the on-file reading and with row 1823. |
| Thm 3A (fixed beta >= beta_0, b >= b_1(beta)) | HOLDS AFTER CORRECTION, as an implication from (GSL-beta) | The chain (7), Markov, the J ratio of row 1814 and (4) is right. Corrections: (a) beta_eff needs its own definition (row above); (b) the Clause 2 pass inherits row 1820 Thm 3B Step 4, which check 1821 found only plausible; (c) b_1(beta) grows at least like b_0(beta), so at least like beta^2 (check 1821). (GSL-beta) itself is unproved and the row gives no proof route; it is ARGUED. The remark that Clause 1 fails in the whole Coulomb phase uses beta_c = 1.011 and alpha_R = 0.19-0.20 from simulations: UNVERIFIED. |
| Thm 3B (trajectory beta_K, fixed r, b) | HOLDS, as an implication from (GSL-beta_K) | Limits recomputed: arcsin(sech x) > pi/2 - x gives > (255/256)^2 = 65025/65536 at x = pi/512, and > (127/128)^2 > 4/9 at x = pi/256. (GSL-beta_K) is unproved for the Wilson-flow read. Row 1823 (12) now proves its analogue for the heat read (Step 4). |
| Section 5 verdict "S5 does not survive test 2; park S5" | FAILS | See Step 5. |

### Step 4. (A) Row 1823 (gpt-6.2-astra max), line by line (done)

| Claim | Verdict | Reason |
|---|---|---|
| Limit set-up and the negation of (U1-TRAJ) | HOLDS | Matches row 1814 and check 1821 limit (ii). |
| Literature paragraph (FS, Guth, Garban-Sepulveda) | HOLDS | Agrees with prior/gap-lit-u1.md. It correctly marks the cosine stiffness claim of row 1820 UNVERIFIED. The FS preprint reference "section 2.11, (2.90)-(2.92)" is not in the on-file reading: UNVERIFIED by me. No proof step in the row uses these papers. |
| (1): characteristic-function and moment bounds for X_h = sqrt(beta) <h, j>, h in ran d | HOLDS | Re-derived: translation by z v preserves Haar in every cut, giving E(X_h G) = beta^(-1/2) E d_v G; then phi' = -t E[e^(itX) sum h_p^2 cos f_p]; the remainder sum h_p^2 (1 - cos f_p) is >= 0 with mean <= eps_K; integration gives (1). The moment induction uses sum h_p^2 cos f_p <= 1. Uniform in h, so Cramer-Wold applies. |
| (2): projected read F^P rejects, limit [(2/pi) arcsin sech(pi/512)]^2 | HOLDS | Checked: e_12 at spatial wave (2 pi/n, 0, 0) lies in ran d only at temporal frequency 0, and the temporal symbol is lambda/(lambda + 4 sin^2(k_0/2)); H_K^2 is of order (s/n)^4 = (2048 b)^(-4), bounded above and below at fixed b; the sine error is O_b(beta^(-3/2)) against the scale H_K/sqrt(beta); the two axes are orthogonal; the sign formula of row 1814 (6) applies at period u. |
| (4): E exp[beta sum_A (1 - cos alpha_p)] <= 8 [e^beta / I_0(beta)]^|A| and e^beta/I_0 <= pi e^(1/2) sqrt(1 + beta) | HOLDS | Every twisted weight is positive; numerator by triangle inequality on characters; denominator keeps the constant coefficient on A. |
| (3): Pr((*m)_e != 0) <= C (1 + beta)^12 e^(-11 beta/2); components have <= 57 edges | HOLDS | Cube minimum 2 + 5(1 - cos(pi/5)) = 2.955 > 11/4 (exact; guide search agrees); four-step path cases checked: two dual edges share a dual plaquette exactly when their cubes share a face; the square case has 21 distinct faces and energy >= g(pi) = 5.82 > 11/2; g decreases since 1 - 4 sin(pi/5) < 0. Exponents 121/(6 pi^2) = 2.043 > 2 + 1/120 and 121/(3 pi^2) = 4.086 > 4 recomputed. The margins are thin but strict. |
| (5): bounded filling N with dN = m on G | HOLDS (structure; absolute constants not made explicit) | |
| (6), (7) | HOLDS | Re-derived: the harmonic part pairs to zero with a mean-zero test; the error is O(s^2 n^(-2-delta)) = O(n^(-delta)) against scale beta^(-1/2), and n^(-delta) sqrt(beta) -> 0. |
| (8)-(11): E<h, alpha - j>^2 <= C beta^(-2) ||h||^2 | HOLDS (identity (9), both bounds in (10) and the Legendre step re-derived; the contour constants in (11) and the vertical-side bound not redone line by line) | The Legendre inequality sup_v[20(cosh(v/4) - 1) - (cosh v - 1)] < 1 is exact (majorant maximum 6/59), so the exponent is <= -3 beta. |
| Harmonic fluxes vanish with probability -> 1 | HOLDS | |
| (12), (13): heat read of the principal spatial curvature on one actual slice rejects, limit > 99/100 | HOLDS | U - V = <Pw, alpha - j> + 2 pi <(I - P)w, N> on G_0 re-derived; per-square error C_b (beta^(-1) + n^(-delta)) is o(beta^(-1/2)); sine is 1-Lipschitz. This is a rejection theorem for the compact law on the full trajectory, for a read that differs from F only in the flow. |
| (14) and the early flow v <= (log beta)/192 | HOLDS | Gronwall with row sum 16 gives e^(48 v); at v_* this is beta^(1/4); error C_b (log beta) beta^(-1/4) -> 0. |
| (16): the regular part is paid; the error is bounded by beta^(-1) plus two integrals of Q | HOLDS | Energy identities, the potential A, n^(-3) E||A(0)||^2 <= C/beta in 3D, and the kernel bound C s/sqrt(1 + z) checked. |
| Q(0) = O(n^(-2-delta')) | HOLDS | Each of the four cubes on a face p has its other five faces with absolute sum >= |alpha_p|; the local energy at pi is 5.82 > 11/2. |
| Modified-force comparison | HOLDS | p is globally Lipschitz with quadratic potential; the proof of (16) closes with error C/beta. |
| Pointwise crossing example | HOLDS | Rate >= 15/8 crosses the gap 2 eta <= 1/32 before time 1/16. It is a deterministic example, not a measure bound. |
| (17): liminf |E_u[F_0 H_0]| >= 9/32 implies liminf C_F >= 9/256 > 127/4096 | HOLDS | Conditional-mean decomposition about the slices -u/4, u/4; both C_F and C_H equal E m^2 by row 1814 (7); Cauchy-Schwarz twice; sqrt(511)/256 < 3/32 since 511 < 576. |
| 5D: Ad_h X - X = -2X for h = i sigma_1, X = i sigma_2 | HOLDS | Quaternion product recomputed. 5D rejection GUESSED, as the row says. |
| Ladder update and RESULT | HOLDS | It claims no more than it proves. |

**Sharpening of (17) (PROVED here, exact).** Suppose C_F -> x <= 127/4096 on
a subsequence. Since C_H -> c_H > (255/256)^2, the bound in (17) gives
limsup |A_K| <= sqrt(x) + sqrt(1 - x) sqrt(511)/256. The right side increases in x
on [0, 127/4096]. At x = 127/4096 it equals (sqrt127 + 63 sqrt511/256)/64,
which is less than 17/64 (exact rational bounds). So liminf |A_K| >= 17/64
already gives liminf C_F > 127/4096, that is (U1-TRAJ). In agreement
probability: 81/128 = 0.6328 suffices, in place of 41/64 = 0.6406. The guide
value of the sharp threshold is 0.6312.

### Step 5. (B) Is row 1822's verdict "S5 does not survive" correct? No (done)

1. **It uses a limit that the lemma does not use (CITED).** Row 1814 defines the
   compact twin with "the numerical coupling beta_K". It also says to evaluate
   the sign "even when a twin misses the calibration interval". Check 1821
   fixes limit (ii): r, b fixed, beta_K -> infinity. Row 1822's verdict rests
   on Regime B: beta fixed, b >= b_1(beta). That is limit (iii) of check 1821,
   carried to the compact law by hypothesis.
2. **On the required limit, row 1822's own result points the other way.** Its
   Thm 3B (conditional on (GSL-beta_K)) says the twin rejects with limit
   > 65025/65536. Row 1823 (12) now proves this for the heat read without that
   hypothesis. On limit (ii) the U(1) half of test 2 leans PASS, not FAIL.
3. **Even in Regime B the full lemma is false for U(1).** Thm 3A says Clause 1
   fails there (conditional). Test 2 asks that the estimate be "false or void"
   for weak compact U(1). So Regime B also meets that clause as written. Row
   1822 reaches FAIL only by reading the discard rule as a test of the odds
   clauses alone. That is an interpretation of test 2. It is not a result
   under test 2.
4. **Regime B is conditional (ARGUED).** (GSL-beta) has no proof and no proof
   route. Its beta_eff has no source definition (Step 3, FS item (iii)).
5. **What survives (ARGUED, conditional).** If (GSL-beta) holds, a weak
   compact U(1) law with b >= b_1(beta) meets the odds clauses, (7) and the
   paid sign. So at large b the odds clauses alone do not tell a massless law
   from a gapped one. This is the warning that check 1821 item 3 drew from row
   1820 Thm 3B, now in a weak compact law. It bears on test 3, on (Q2), and on
   the second half of test 2 ("its proof reads the dimension"). It is not a
   reason to park S5 under test 2.

Verdict: row 1822's verdict FAILS. Its Theorem 1 HOLDS (outside the
trajectory). Its Theorems 3A and 3B HOLD as implications from unproved
hypotheses.

### Step 6. (C) Does the heat-flow rejection transfer to F? Not yet (done)

**What is proved (row 1823, checked here).** F and the heat read H use the same
slice, the same principal curvature at flow time 0, the same square, wave and
axes. They differ only by the Duhamel remainder J in (14). The early part
(v <= (log beta)/192) is small (PROVED). The regular part of the rest is paid
by (16) (PROVED). The modified-force flow keeps the heat limit (PROVED). The
open term is the density Q(v) of lifted large angles at late flow time.

**How close the reads are (ARGUED).** At small curvature the Wilson flow is
the heat flow; the curvature at scale 1 is O(beta_K^(-1/2)); near-pi faces have
density O(n^(-2-delta')) per face at time 0 (PROVED). The flow lowers the
energy. So I expect F and H to agree with probability -> 1. No measure bound on
the evolved slice law supports this yet. The crossing example of row 1823 shows
that a pointwise maximum principle cannot give it.

**A looseness in route (16) (ARGUED).** (15) needs only |e^(iJ) - 1|. Route
(16) bounds the real |J| through Q, which weighs every lifted value above theta
by (1 + |a|). A face whose lift moves through pi and settles near 2 pi has
energy near zero and no effect on the holonomy, but Q still counts it. So Q
can stay large while (15) holds. A proof should track the angle modulo 2 pi
(for example the DeGrand-Toussaint charges of the flowed slice) rather than the
lift.

**What the sufficient conditions need, from weakest to strongest (PROVED
implications, checked here).**

- (A17) liminf_K |E_u[F_0 H_0]| >= 17/64 (row 1823's form: 9/32). Same slice,
  same law: 4D compact cosine Wilson U(1), three half-turn cuts, short torus of
  period u, beta_K, r and b fixed. With (12) this gives (U1-TRAJ).
- It follows from liminf_K Pr_u(F_0 = H_0) >= 81/128 (row 1823: 41/64).
- That follows from Pr_u(F_0 != H_0) -> 0, which follows from (15) and the
  tie nullity of the Gaussian limit.
- (15) follows from: the two Q integrals in (16) are o(beta_K^(-1/2)). Since
  T = s^2/8, a sufficient form is sup over v <= T of Q(v) = o(n^(-2)
  beta_K^(-1/2)). At v = 0 this holds with margin n^(-delta') sqrt(beta_K).

(17) and (A17) are sufficient only. Their failure would not refute
(U1-TRAJ) (row 1823's Markov-chain example).

### Step 7. (D) Status of S5 on crux-card test 2 now (done)

- **U(1) half ("false or void for weak 4D compact U(1)"): UNDECIDED, leaning
  PASS.** Evidence on limit (ii): the compact law rejects for the heat read,
  limit > 99/100 (PROVED by hand by row 1823; this check re-derived the main
  steps; no Lean certificate; this check is not an independent derivation);
  the Gaussian model rejects (row 1820 Thm 3A, PROVED); row 1822 Thm 3B
  rejects conditional on (GSL-beta_K). Rejection for the actual Wilson-flow
  sign F is open.
- **Second half ("its proof reads the dimension"): VOID.** No proof of Lemma
  (3) for calibrated 4D SU(2) exists. The 5D compact SU(2) comparison is open
  (GUESSED reject).
- **Separate caution (ARGUED, conditional on (GSL-beta)).** At fixed weak
  coupling and large b, compact U(1) may meet the odds clauses. So an SU(2)
  pass of those clauses could read only the order-one coupling at scale r.
  This is for test 3 and (Q2), not test 2.

**The single statement that closes the U(1) half (on PROVED (12) and the
sharpened (17)):**

> (A17) For 4D compact cosine Wilson U(1) at beta_K = betaAt(L, M, K, g_0),
> with the three spatial half-turn cuts, on the short torus of period u and
> spatial side l L^K with r, b fixed: liminf_(K -> infinity)
> |E_u[F_0 H_0]| >= 17/64, where F_0 is row 1814's Wilson-flow sign and H_0
> the sign of the heated principal-angle read (row 1823 (12)) on the same
> slice.

(A17) implies (U1-TRAJ). (U1-TRAJ) itself remains the exact criterion; (A17)
is the cheapest sufficient form on file. Its negation does not decide the
question. A refutation needs a cofinal set of K with E_u[F_0 F_(u/2)] <=
127/4096.

Checked by Claude Opus 5.5 (this row), by hand, line by line for the items in
the tables, with exact rational recomputation of the constants. I did not read
the primary papers of Guth or Froehlich-Spencer; citation checks are against
the on-file reading prior/gap-lit-u1.md. This is not an audit. It grants no
status.

RESULT: Row 1822: Theorem 1 HOLDS (fixed beta < 1/(9 sqrt2), off the trajectory); Theorems 3A and 3B HOLD (3A after correction) only as implications from the unproved (GSL-beta), (GSL-beta_K); its Froehlich-Spencer citation FAILS for beta_eff = beta(1 - o(1)) (not in the on-file reading), Guth HOLDS AFTER CORRECTION (Villain only); its verdict "S5 does not survive test 2" FAILS, because it uses fixed beta, not check 1821's limit (beta_K, r, b fixed), where its own Theorem 3B and row 1823 point to rejection, and because Lemma (3) is false for U(1) even in its Regime B. Row 1823: all main steps HOLD; the heat read rejects on the full trajectory (limit > 99/100, hand proof); (16) pays the regular part; the transfer to the Wilson-flow sign F is open (late-time large-angle density Q; route (16) also overcounts 2 pi lift jumps). S5 on crux-card test 2: UNDECIDED, leaning pass on the U(1) half; the "reads the dimension" half is void. The single closing statement for the U(1) half is (A17): liminf_K |E_u[F_0 H_0]| >= 17/64 on one slice of compact cosine 4D U(1) at beta_K (this sharpens row 1823's 9/32; agreement 81/128 suffices), which with row 1823 (12) gives (U1-TRAJ).
