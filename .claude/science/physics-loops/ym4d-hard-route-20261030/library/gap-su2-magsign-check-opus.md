# Check of rows 1817 and 1820: the S5 magnetic-sign test (FINISH row 1821)

Checker: Claude Opus 5.5 (row gap-su2-magsign-check-opus). Date 2026-11-29.
Branch claude/ym4d-hard-route, head b7bb9a4d3 at start.

## Plan

1. Read row 1814 (direction note), rung S5 (ladders/SU2.md), crux card section 3.
2. Read row 1817 (Astra) and row 1820 (Neon) in full.
3. Check each main theorem line by line. Recompute constants with exact code
   outside the clone.
4. Reconcile the two limits. Decide which limit row 1814 and the crux card need.
5. Judge free Maxwell at fixed beta as a model of weak compact U(1) on the
   calibrated trajectory.
6. Verdict on crux-card test 2. RESULT line.

## Log

### Step 1. Sources read (done)

I read row 1814 in full, ladders/SU2.md, the crux card, row 1817 (247 lines)
and row 1820 (342 lines) in full at head b7bb9a4d3. The pull was a no-op.

The lemma of row 1814 fixes L, M, g_0, r, b and tau before K. Then
n = l L^K with l = 2048 b r, u = n/512, q = u/4 = b s_r, and the coupling is
beta_K = betaAt(L, M, K, g_0). So b stays fixed and beta_K grows like
(11/(3 pi^2)) K log L as K grows. The U(1) and 5D twins of row 1814 keep the
same numerical beta_K.

### Step 2. Exact recomputation (done)

Scripts are in `/private/tmp/claude-501/magsign-check-1821/`, outside the
clone. All run with `python3 -I`.

- `exact_checks.py` uses `fractions.Fraction` and the rational bounds
  333/106 < pi < 355/113. Result: ALL PASS (45 checks). It confirms:
  127/4096 = (63/64)(1/64) + 1/64; the Theorem 1 brackets of row 1820
  (R = 1/4224 passes and 1/4223 fails at 127/4096; R = 2^-27 and
  1/67117060 pass and 1/67117050 fails at 1/4096); the sheet exponents
  -9/50 (4D, j = 6) and -43/75 (5D, j = 8) of row 1817 (9), and that j = 5
  (4D) and j = 7 (5D) do not decay; row 1820's 209/(5 pi^2) > 4,
  836/(15 pi^2) > 5, 1463/(30 pi^2) < 5; 25/576 and 9/256 = 144/4096 above
  127/4096; k = 3 + 6/p for the p-colour photon contrast; 2(pi/512)^2 < 1/256;
  (255/256)^2 = 65025/65536 > 99/100; 16(1 - (pi/512)^2)/(3 pi^2) > 1/2;
  2051/7920 > 1/4 from 293/360 and 1/pi > 7/22; 39/200 = 2(1 - (19/20)^2);
  the box and tanh constants of row 1820 Step 3B.
- `spectral_sanity.py` is a different data path. It builds 300 random
  strictly positive S-symmetric transfers with an S-odd sign (floating point,
  sanity only, not a proof step). Largest violations: row 1820 (T1.1)
  -1.7e-7, (T1.2) -2.2e-7, row 1817 (10) -4.7e-8. No violation. (A first run
  showed violations. The cause was my own builder: its in-place symmetrization
  broke the S-symmetry, so the top state was not S-even. After the fix, none.)
- `guide_quadrature.py` (floating point, GUIDE ONLY): c_exact = 0.135974 and
  c0 = 0.083230, so beta_cal = c0/(2 ln 2) = 0.0600. These agree with row 1820.
  In that Gaussian model the calibration window [1/4, 3/4] needs
  0.030 <= beta <= 0.145.

### Step 3. Row 1817 (Astra), line by line (done)

| Claim | Verdict | Reason |
|---|---|---|
| (8), (9): neutral sheet bound 2^(d-1) e^(-19 beta_K j/10); no connected 6-set (4D) or 8-set (5D) of marked plaquettes, rates n^(-9/50), n^(-43/75) | HOLDS | Flip the coupling on A in the numerator; POS bounds each flipped partition function by the untwisted one; the denominator contains the untwisted term. Walk count Delta_d^(2j-2) with Delta_d = 4(2d-3) is right. beta_K >= (11/30) log n eventually follows from the CITED slope 11/(3 pi^2) and pi^2 < 10. Exponents recomputed exactly. |
| Both sign products occur on open sets with every plaquette near 1 | HOLDS | Support statement only. It uses the commuting wave of row 1814 and continuity of inverse flow at fixed cutoff. |
| (10): C_K = 2Tr(A_+ V* A_- V)/(Tr A_+^2 + Tr A_-^2) <= sqrt(1 - (Z_S/Z)^2) | HOLDS | F maps the S-even space onto the S-odd space; Hilbert-Schmidt Cauchy-Schwarz gives 2xy/(x^2+y^2) with Z_S = x^2 - y^2. Random-instance sanity check: no violation. The seam lower bound e^(-2 beta (d-1) n^(d-1)) is correct and useless, as the row says. |
| Spectator example: C = 0 while Z_S/Z = (1-gamma^u)/(1+gamma^u) | HOLDS | Direct trace computation. |
| (11): k <= 9 and h_D >= 63/64 give C_K >= 25/576 | HOLDS | E|X| = E(FX); split F and X into boundary projections and remainders; Cauchy-Schwarz twice; Holder gives E|X| >= k^(-1/2). Constants recomputed. |
| (12): every raw-slice plaquette within angle 1/8 has probability <= exp(-a_G n^(d-2)/2^(d-2)) | HOLDS | The chosen direction-1 links share no plaquette (also no time plaquette, since one slice). One-link law exp(beta k cos d(g,h)), k <= 2(d-1) <= 8, 1 - cos(1/2) <= 1/8, beta_K <= log n eventually. Ball construction checked. |
| (13), (16): convexity of g_j; E D^4 <= 16v^2 and q E(D_1-D_0)^2 <= v/256 (or b E(D_(s_r)-D_0)^2 <= v/256) give C_K >= 9/256 | HOLDS | Second difference equals a sum of squares times (lambda_i - lambda_k)^2. Chord bound then (11)-type argument with k <= 16. |
| (14) and its divergence | HOLDS | It is a method failure only. The Lipschitz factor e^((d-2)s_r^2) and the ball lower bound on E a_p are right. |
| Free photon on the full diagonal: 2b(1 - rho^2) <= 2(2q omega)^2 < 1/256, k = 3 + 6/p | HOLDS | Recomputed exactly. Linear Gaussian laws reject on every box. |
| Fixed-box weak limit (steps 1-3): at fixed n, u, s_r and beta -> infinity, 4D and 5D SU(2) tend to the three-colour photon value (> 1/4) and 4D compact U(1) to the one-colour value (> 4/9) | HOLDS (hand proof; structure checked, chart estimates not redone) | The ingredients are consistent: CITED Z_per ~ beta^(-(m-6)/2) log beta (4D) makes the noncentral term smaller by 1/log beta; the constant links a are log-uniform on [beta^(-1/4), 1] in 4D, so a -> 0 in probability; tightness of beta S from Z(beta/2)/Z(beta) bounded; (15) kills the constant-mode part after sqrt(beta) scaling. Short-period rho = sech(omega u/2) is the right Green function at period u (row 1814 (6) used period 2u). |
| (18) and C_K in (0, 1) at finite beta | HOLDS | Axis-exchange bookkeeping is exact. Strictness argument is plausible; it is not load-bearing. |
| Table and RESULT: calibrated tests open for all three laws; all three reject in the fixed-box weak limit | HOLDS | This matches what the row proves. The fixed-box limit is not the trajectory limit; the row says so. |

**Correction to row 1817 (PROVED here from row 1820).** The table entry
"4D compact U(1): whether it passes remains open" is correct for the compact
law. For the free non-compact Gaussian model of that twin on the actual
trajectory (fixed b, beta_K -> infinity), row 1820 Theorem 3A proves rejection
(limit > 99/100). So the GUESS at the foot of row 1817 now has its Gaussian
half proved. The compact half stays open.

### Step 4. Row 1820 (Neon), line by line (done)

| Claim | Verdict | Reason |
|---|---|---|
| Theorem 1 (T1.1): 0 <= E_u[F_0F_(u/2)] <= (2 r_(1,odd)^(u/2) + R_u)/(1+R_u) <= (2 sqrt(R_u) + R_u)/(1+R_u) | HOLDS | Perron-Frobenius for the positive neutral kernel gives a simple S-even top state, so <0|F|0> = 0. The cross terms give at most 2 r_(1,odd)^(u/2) since F^2 = 1; AM-GM bounds the excited block by R_u. Thresholds recomputed exactly. Random-instance sanity check: no violation. |
| Theorem 1 (T1.2): log-convexity of G(t) | HOLDS | Each term lambda_i^t lambda_j^(u-t) is log-linear; sums of log-convex functions are log-convex. |
| Consequence: if a gap makes R_u -> 0 as l grows, the test passes at large b | HOLDS as an implication; the gap premise is ARGUED | Read with Lemma (3)'s quantifier "there exist r, b", this means the cheapest rejection cannot refute the lemma in a theory with that gap. The test is a consistency check, not a route to a contradiction. |
| Theorem 2A (T2.1): E[1 - c(W)] <= (2 + C(d-1,2)) s_r^4 E[1 - c(U_p)] | HOLDS | Dissipation identity, Cauchy-Schwarz over 4 s_r edges and time s_r^2/8, each 1- or 2-edge on 2 s_r squares, lattice Stokes for the unflowed square. Constants 15/4, 5/4, 24/5 recomputed. The input E[1-c(U_p)] = g/(d beta) + o(1/beta) is CITED (row 1797). |
| Theorem 2B (T2.2) and m_0 = 6 (4D), 8 (5D) | HOLDS | Same proof as row 1817 (8) (not an independent check of it: same method). Exponents recomputed. |
| 3.3, 3.4 (ISO-SD, ORD-S, release reach) | HOLDS as reading notes (CITED, ARGUED) | No proof claim. |
| Theorem 3A: free non-compact 4D Maxwell, fixed r, b, beta_K -> infinity: limit [(2/pi) arcsin sech(pi/512)]^2 > 99/100; calibration fails | HOLDS | Var B_lin = 256/(beta (2048b)^4)(1+o(1)) checked from (4.1). The convolution bound gives E B_NL^2 <= C beta^(-3)(2048b)^(-3); ratio O(b/beta^2) -> 0. sech x > cos x on (0, pi/4) is right. |
| Theorem 3B: free non-compact 4D Maxwell at fixed beta; for b >= b_0(beta): E_(pi_t)[m^2] <= C(beta) b^(-1/3); with beta = beta_cal all three clauses of Lemma (3) hold | HOLDS for that model (proof structure and scalings checked; constants C(beta), b_0(beta) not explicit) | Step 1: Gaussian bridge gives Phi = mu + eta with eta independent and S-symmetric, so m = E_eta[F(mu+eta) - F(eta)]. Step 2: the M_1 term dominates and gives E|Delta~|^2 <= C(beta) b^(-1). Step 3: the Ornstein-Uhlenbeck covariance identity, the bound Var Q <= 128 cosh(4 sigma^2) c^4 n^3 ||G||_1^2 ||G||_2^2 (rechecked term by term) and (4.9) give d_W <= C_W b^(-3/2). Step 4 is plausible. Two minor points: (a) "for every K >= 1" in (T3B.1) uses limits written with o(1) in 4.2; read it as "for all late K"; (b) b_0(beta) and C(beta) contain factors like e^(c/beta) and beta^2, so b_0 grows at least like beta^2 for large beta (by 3A it must exceed every fixed b as beta -> infinity). |
| Theorem 4A Part 1 (running beta_K, fixed b): 3-colour model with the exact holonomy tends to the 3-photon value > 1/2 | HOLDS | Remainder E|R_x|^2 = O(b^2/beta_K^2) from the product bound and |HWH^-1 - W| <= 2|H-I||W-I|. |
| Theorem 4A Part 2: for fixed beta, E|B^(2)|^2 / E|B^(1)|^2 > 256 b^2/beta; decorrelation O(b^-2 log b) of the p_3 = 0 part | HOLDS for the stated variance and correlation bounds (ratio constant 4096 c_exact recomputed; c_exact > 1/16 exact). The conclusion "passing (7) can occur deep inside the massless perturbative regime" is ARGUED, not PROVED | No sign correlation is computed. Also the window beta^(1/2) << b << beta has sigma^2 ~ 1/beta small, so the calibration clause fails there. It is not the calibrated regime. |
| Theorem 4B (5D 3-colour model): limit > 1/2 at every fixed beta or beta_K; calibration fails | HOLDS | Link variance O(1/(beta s_r^3)) makes the remainder ratio O(b^6/(beta s_r)). |
| Verdict "F REFUTED as a mass-gap discriminator (PROVED in free massless 4D Maxwell)" | HOLDS AFTER CORRECTION | What is proved: in the non-compact Gaussian model at a FIXED order-one coupling (beta_cal = 0.0600) and b >= b_0, all clauses of (3) hold with no gap. That refutes "(3) implies a gap" and shows that the bounded read sin(Phi) can pass through ultraviolet saturation noise. It does NOT show that weak compact U(1) meets the bound on the trajectory. Row 1820's own Theorem 3A shows the Gaussian model of that twin fails the bound there. |
| Summary bullet: rejections in 3A and 4B are "solely because" the scale-s_r variance vanishes | ARGUED (interpretation) | The proved facts are the limits. In the model, small variance and absence of saturation noise are the same thing (noise/signal ~ b/beta^2), so the reading is fair, but it is a reading. |

### Step 5. Reconciliation of the two rows (done)

**No conflict (PROVED by comparing the stated limits).** The rows prove
statements about three different limits.

| Limit | Model | Result | Row |
|---|---|---|---|
| (i) n, u, s_r fixed; beta -> infinity | compact 4D SU(2), 4D U(1), 5D SU(2) | reject (> 1/4, > 4/9, > 1/4) | 1817 (also 1814 for U(1) at period 2u) |
| (ii) r, b fixed; K -> infinity; beta_K -> infinity | non-compact Gaussian 4D U(1); 3-colour 4D and 5D models | reject (> 99/100, > 1/2, > 1/2); calibration fails | 1820 Thms 3A, 4A.1, 4B |
| (iii) beta fixed; b >= b_0(beta); then K late | non-compact Gaussian 4D U(1) | pass, all clauses of (3) at beta_cal | 1820 Thm 3B |

(i) and (ii) agree in direction. (iii) differs from (ii) only in the order
of limits: by 3A, at every fixed b the Gaussian law rejects once beta_K is
large, so b_0(beta_K) eventually exceeds any fixed b.

**Which limit the lemma needs (CITED from row 1814 and the crux card).**
Row 1814 fixes r, b, tau before K. The cube has side l L^K with
l = 2048 b r. The SU(2) law has bare coupling beta_K -> infinity. The twins
keep "the numerical coupling beta_K". So for the twins the required limit is
(ii): b fixed, K -> infinity, beta_K -> infinity. Limit (i) is not the
trajectory: row 1817 (12) proves that the small raw chart used there has
probability tending to zero on the trajectory. Limit (iii) is not the twin's
trajectory either.

**For 4D SU(2) the picture is different (ARGUED).** The bare beta_K grows,
but the calibration clause asks for an order-one flowed square at scale s_r.
If that clause holds, the effective coupling at the read scale is order one.
Then the fixed-beta Gaussian of (iii), not (ii), is the nearer caricature of
the SU(2) read. A rough continuum count from (4.1) and (4.4) gives
noise/signal about 4 b beta J(beta) with J(beta) = integral of
[sinh(g/beta) - g/beta] over the rescaled slice. This is about b/beta^2 at
large beta, and of order b at beta_cal. So at the calibrated scale the bounded
read sin, or the transported square, is dominated by short-range noise for
large b. GUESSED: a calibrated SU(2) cube passes the short test for large b
whether or not there is a gap. Row 1820 Theorem 1 gives the gapped half of
that guess as an implication.

**Is free Maxwell at fixed beta the right model for weak compact U(1) on the
trajectory? No.**
- Running (PROVED in the Gaussian model by 1820 Thm 3A). The twin carries
  beta_K -> infinity. U(1) has no asymptotic freedom, so nothing drives its
  read-scale coupling to order one. The Gaussian model at beta_K rejects.
- Compactness at fixed small beta (CITED from memory, UNVERIFIED in this
  checkout: the strong-coupling mass gap of Osterwalder and Seiler, 1978).
  Compact 4D U(1) at beta <= 0.145, the whole calibration window of the
  Gaussian model, is in its confined strong-coupling region. It is not
  massless. So model (iii) at beta_cal models no massless compact U(1) law.
  GUESSED: no Coulomb-phase compact U(1) law meets the calibration window,
  since that phase has renormalized stiffness well above 0.145. I did not
  verify the literature values.
- Compactness at beta_K -> infinity (ARGUED). Monopole loops cost action
  linear in beta_K per unit length. The Coulomb-phase results that row 1820
  cites (Guth 1980; Frohlich-Spencer 1982; I did not read them, UNVERIFIED)
  give a renormalized stiffness beta(1 - O(e^(-c beta))) at fixed large beta.
  Row 1817 (12) shows that local defects do occur somewhere on each slice.
  No estimate on file bounds their effect on the flowed square at scale s_r
  uniformly in the volume (l L^K)^4. So the compact carry of 3A is open. Both
  rows say so.

### Step 6. Crux-card test 2 for S5 (done)

Test 2 asks that the estimate be false or void for weak 4D compact U(1), and
that its proof read the dimension.

1. **The SU(2) estimate is not proved (both rows agree; ARGUED overall).**
   Neither side of 127/4096 is established on calibrated 4D SU(2) cubes. So
   the clause "its proof reads the dimension" has no proof to read. It is
   void for now.
2. **Falsity for the weak U(1) twin: not proved for the compact law; PROVED
   for its Gaussian model.** Row 1820 Thm 3A proves that the non-compact
   twin on the trajectory has limit > 99/100 > 127/4096 and also misses the
   calibration. Rows 1814 and 1817 prove rejection for compact U(1) at each
   fixed box for large beta. Neither carries to compact U(1) at beta_K on
   cubes l L^K.
3. **Row 1820 Thm 3B does not make S5 fail test 2.** Its model is not weak
   and not compact (Step 5). It does prove a separate fact: at a matched
   order-one Gaussian coupling, a massless law satisfies all of (3). So even
   if test 2 passes, a 4D SU(2) pass could read only the order-one coupling
   at scale r. The calibration clause already demands that. This bears on
   test 3 and on the remaining term D_E of row 1814 (5): in that massless
   model C <= 1/4096 while purity -> 0, so D_E carries the whole defect.
4. **The cheapest rejection cannot refute the lemma in a gapped theory
   (PROVED implication, row 1820 Thm 1).** Lemma (3) lets one choose b. If
   R_u <= 1/4224 at some admissible l, then the short test passes there.

**Verdict on the record as checked: UNDECIDED.** S5 neither passes nor fails
test 2. The U(1) half leans toward pass (Gaussian model PROVED, compact
fixed-box PROVED, compact trajectory ARGUED). The one statement that decides
it:

> (U1-TRAJ) For 4D compact cosine Wilson U(1) with the numerical coupling
> beta_K = betaAt(L, M, K, g_0), the three spatial half-turn cuts and the read
> (1) of row 1814, on cubes of side l L^K with the same fixed r, b:
> liminf_(K -> infinity) E_u[F_0 F_(u/2)] > 127/4096.

If (U1-TRAJ) holds, the U(1) half of test 2 passes. If compact U(1) instead
meets E_u[F_0 F_(u/2)] <= 127/4096 on a cofinal set of K, row 1814's own rule
discards the read. The second half of test 2 stays void until an SU(2) proof
of the estimate exists.

Checked by Claude Opus 5.5 (this row) by hand, line by line for the items in
the tables, with exact rational recomputation of the constants. This is not an
audit. It grants no status.

RESULT: Rows 1817 and 1820 both HOLD (1820's "F refuted as discriminator" HOLDS AFTER CORRECTION: its fixed-beta Maxwell model at beta_cal = 0.060 is neither weak nor compact U(1), and its own Theorem 3A proves that the Gaussian twin at beta_K with fixed b rejects, limit > 99/100); the rows treat different limits and do not conflict; the lemma needs b fixed with beta_K -> infinity; on the record S5 is UNDECIDED on crux-card test 2, leaning pass, and is decided by (U1-TRAJ): compact cosine Wilson 4D U(1) at beta_K on cubes l L^K with the same fixed r, b has liminf_K E_u[F_0 F_(u/2)] > 127/4096; separately, a calibrated SU(2) pass may read only the order-one coupling (1820 Thm 3B), and the short test cannot refute the lemma in a gapped theory (1820 Thm 1).
