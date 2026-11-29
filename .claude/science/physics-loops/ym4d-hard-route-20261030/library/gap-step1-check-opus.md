# Gap STEP-1 joint check (row 1831, checker: Claude Opus 5.5)

Checked rows: 1827 (gap-step1-astra62.md, gpt-6.2-astra max) and 1826
(gap-step1-neon.md, Gemini 4 Neon). Context: row 1818
(gap-purity-direction-fable2.md), the crux card (gap-purity-crux-card.md),
ladders/README.md (K7).

## Plan

1. Read the crux card, the K7 test and the row 1818 STEP-1 statement.
2. Read row 1827 in full; check each step.
3. Read row 1826 in full; check each step.
4. Recompute the key numbers with exact code (scripts outside the clone).
5. Answer (A) to (D). Labels: PROVED, CITED, ARGUED, GUESSED, UNVERIFIED.
6. End with one RESULT line.

## Log

### Step 1 (done). Sources read in full

- `gap-purity-crux-card.md`, `ladders/README.md` (K7 line), row 1818 sections 4-6.5 (`gap-purity-direction-fable2.md` L100-L190).
- Row 1827 `gap-step1-astra62.md` L1-L415 in full.
- Row 1826 `gap-step1-neon.md` L1-L437 in full.
- Pinned clone head: `83cd6ee87` (branch claude/ym4d-hard-route).

Sign convention used below: log P = log purity = log Z_0(2u) - 2 log Z_0(u). J = -log P (Fable's D, Neon's Delta_imp). Purity rises when the step of log P is positive.

### Step 2-3 (done). Line-by-line verdicts are in section A below. Scripts live in a scratch directory outside the clone (`/private/tmp/claude-501/gap-step1-check-opus/`); python3 -I, standard library only (no sympy on this machine), exact parts in `fractions.Fraction`.

### Step 4 (done). Own computations

Scripts: `/private/tmp/claude-501/gap-step1-check-opus/exact_checks.py` (49 exact `Fraction` checks, all pass) and `numeric_checks.py` (floats; cross-checks only, not proof inputs). Results:

| Check | Method | Result |
|---|---|---|
| Two-loop vacuum sum -d(d-1)/4 + 3(d-1)/4 - 1/4 = -(d-2)^2/4, d = 2..7 | exact | holds |
| p_2/p_0 = -5/(8 pi^2); bulk g^2 term of log P = +(5/64) rho^3; (5/64) 512^3 = 5 * 2^21 | exact | holds |
| x cosh 2x / sinh x = 1 + (11/6) x^2; 5D 3 + (7/2) x^2; 2 b_0 = 11/(12 pi^2) | exact series | holds |
| R(U) = 3, R(W) = -9, R(K) = 12, R(\|X_4\|^4) = -5/8 (row 1827 (9)) | exact Gamma and S^3 moments; I also rederived the 3x4 Wishart measure (exponent (n-m-1)/2 = 0) and the substitution y = v/x, z = w/x | holds |
| The same R values from the unexpanded inner (v,w) integral at x = 12, 24, 48 | numeric | (I_U - x^2 I_1)/I_1 -> 12.001 = R(U) + 9, (I_W - x^2 I_1)/I_1 -> 0.016 -> 0 = R(W) + 9; holds |
| Large-aspect shape term: -6(1/12)^2 + (1/18)(-5/8) = -11/144; K_n finite part 55/384 rho^3 = bulk 30/384 + zero-mode 25/384 | exact | holds |
| Feynman-gauge two-loop with the diagonal p = -q removed: quartic -18 V I^2, cubic plus ghost 12(V I^2 - J_N), so -12 J_N | exact (and by hand: three-line sums lose the q = -p diagonal, one J_N each) | holds; both rows have -12 |
| RG value of the per-trace log n coefficient: -(3/2) 2 b_0 (8 pi^2) = -11 (units J_N = log n/(8 pi^2)); row 1827 split -12 + 3 - 2 = -11 | exact | consistent |
| Background-gauge cross-check: (11 C_A/12) R(K) = 22 = 3 (2 b_0)(8 pi^2), that is the 12-dim constant-mode integral ~ gbar^6 | exact | consistent; a different data path for row 1827's W_1 coefficient and R(K) |
| Taylor-cut rule for logs: int_1^inf x^-3 e^(-eps x) dx has eps^2 log(1/eps) coefficient 1/2, as the rule predicts | numeric quadrature vs closed form, eps = 1e-2, 1e-3 | agree to 1e-9 |
| Row 1827 (3): n^2 * 6(S_(Ln) - S_n) -> C_rho (1 - L^-2), rho = 2, L = 2 | numeric, n up to 32 (Ln up to 64) | 158.8, 136.9, 125.4, 122.2 -> 118.48; error falls like n^-2; holds |
| C_rho / rho^5 -> pi^4/20 (row 1827 C_rho against row 1826's pi^4/20 rho^3/u^2) | numeric rho = 2, 4, 8; exact int x^5/sinh x = pi^6/4 | 4.937, 4.875, 4.8706 -> 4.8705; the two rows agree |
| Compact Wilson U(1): k(2u) - 2k(u) -> 3/8 (row 1827), Delta_imp -> -3/8 (row 1826) | numeric, rho = 4, n up to 24 | -2.17, -0.48, 0.20, 0.335, 0.363, 0.370 -> 0.375; holds |
| E_3(1) and delta_fin | numeric theta formula | E_3(1) = -8.91363; delta_fin = 28 E_3/(5 pi^2 512) = -0.00988, inside 1/90 |
| 5D zero-mode exponent: 12 rotors (g^2/n)^-6, 15-dim quartic (g^2/n)^(15/4) by anisotropic rescaling; purity -> -(9/4) log L | exact by hand plus Fraction | holds |

## A. Line-by-line verdicts

### A1. Row 1827 (gpt-6.2-astra max), `gap-step1-astra62.md`

| Place | Claim | Verdict | Reason |
|---|---|---|---|
| L11-L19 | Sign names: delta_L D = -delta_L J; Fable's "positive sign kills" refers to J | HOLDS | Definitions only. Row 1826 section 1.4 makes the same split. |
| L23-L33 | Fixed-box mass Z^(0) = c beta^(-(9V-3)/2) log beta (1 + o(1)); each twist O(beta^(-3/2)/log beta); twists enter log Z_0 + log 8 at o(g^2) | HOLDS | Mass formula CITED from rows 1143, 1145 (checked by row 1146). I recounted the powers: an isolated flat orbit leaves 9V Gaussian directions, the untwisted valley 9V - 3 plus a log. Row 1826 Theorem 2.1 classifies the twisted flat orbits independently and gets the same g^3/log. |
| L35-L50, (1) | D(n,g) = -(3/2) log beta - log log beta + const - (9/2) log(2 rho) + 6 S_n + o_n(1); no expansion a_n + b_n g^2 | HOLDS | I rederived the ratio: B^t cancels, (1-z)^2/(1-z^2) = (1-z)/(1+z), (rho/2)^(9/2)/rho^9 = (2 rho)^(-9/2), the factor 8 from P_0. Row 1826 section 3 gets the same 3/2 and the same log log. |
| L52-L86, (2)-(3) | g -> 0 step = 6(S_(Ln) - S_n) = C_rho (1 - L^-2)/n^2 + O(n^-4) > 0; Maxwell shares it | HOLDS | Taylor step rechecked by hand. Numeric check at rho = 2, L = 2 converges to C_rho(1 - L^-2). C_rho -> pi^4 rho^5/20, which is row 1826's independent pi^4/20 rho^3/u^2. |
| L88-L131, (4)-(6) | Bulk two-loop -(d-2)^2/4; p_2/p_0 = -5/(8 pi^2); b = 11/(12 pi^2); bulk step 55/(768 pi^2) rho^3 g^4 log L | HOLDS | Standard; arithmetic rechecked exactly. Row 1826 sections 5.1 and 6.1 derive the same numbers. |
| L133-L147 | Maxwell: flux and photon parts independent of n; compact Wilson U(1) g^2 coefficient 3/8 + O(n^-4) | HOLDS | Numeric check converges to 3/8 (rho = 4, n up to 24). Row 1826 7.1 has -3/8 in Delta_imp, the same number. |
| L149-L192, (7) | 5D: -(9/4) log L in log P, g -> 0 first, then n -> infinity; bulk 5D two-loop step reversed | HOLDS for the exponent | My anisotropic rescaling of the 15-dim quartic gives (g^2/n)^(15/4) and the purity exponent +9/4 of g^2/n. The Gram-determinant constants (L165-L174) are UNVERIFIED; the step does not use them. |
| L194-L252, (8)-(10) | Generalized g^2 (log)^0 coefficient k(n,t) = b_* + R(a_4)/V; R(1) = 1, R(U) = 3, R(W) = -9 | HOLDS | R values verified exactly and from the unexpanded inner integral. The rule "the log coefficient comes from the x^0 term of the Taylor expansion, even where the Taylor term is not small at the cut" is right; I checked it on int x^-3 e^(-eps x). Slice, analyticity and Gaussian-domination steps (L204, L225, L244): read, plausible, UNVERIFIED in full detail. |
| L254-L311, (11)-(12) | Size logs: vacuum diagrams -9 J_N (-12 from the omitted diagonal, +3 from the based ghost term); windings -2 J_N | HOLDS AT THE LEVEL OF THE TOTAL | -12 rederived (both rows have it). The +3 based-ghost term is UNVERIFIED. The W_0 = W_1 - C_A K/abs(p)^4 interpolation is arithmetic-correct; W_1 = 11 C_A K/(12 abs(p)^4) agrees with the standard beta function by my background-gauge count (22 = 3 x 2 b_0 x 8 pi^2). The total -11 equals the RG prediction (3/2)(2 b_0)(8 pi^2). |
| L313-L345 | Lattice remainders give no other log; the n^2 term cancels (marking argument) | ARGUED by me as plausible; UNVERIFIED | Long argument; I did not redo it. Row 1826 5.2 reaches the same cancellation by a different (five-diagram) route, also UNVERIFIED here. |
| L347-L356, (14) | K_n = (11/(8 pi^2)) log n + const + o(1); K_(Ln) - K_n -> (11/(8 pi^2)) log L | HOLDS as a coefficient statement | Order: g -> 0 at fixed n, then n -> infinity. The row says it does not bound the full step at fixed g (L356, L407). |
| L358-L395, (15) | Single-trace shape term -11/144 z^3 = bulk -1/24 + GPY-squared -5/144; K_n finite part (55/384) rho^3 + O(rho^2) | HOLDS; error at rho = 512 UNVERIFIED | Arithmetic exact. h_z = -abs(B_4)^2/3 is the GPY quadratic term in row 1826's normalisation (V = (1/3) rho^3 Phi_0^2 with Phi_0 = t abs(B_4)). The row itself says the large-aspect error at 512 is unevaluated. |
| L397 | beta d_beta D -> -3/2 by convexity; times b gives 11/(8 pi^2) | HOLDS | log Z_0 is convex in beta (log Laplace transform of a positive measure). This is the RG reading; it is the same path that row 1826 uses. |
| L399-L405 | Short periods u = 1, 2 | UNVERIFIED | Not needed for n = 512u, u >= 3. |
| L407-L415 | Interpretation and RESULT | HOLDS | Scope stated correctly: coefficient only; uniform STEP-1 GUESSED. |

Precision added (not an error in the row): at fixed small g the expansion of D also has terms g/log(1/g) (from the degree-two Taylor terms: the GPY quadratic term and w_2), because a relative g term in the mass becomes g/log in log Z_0 (L252). These are larger than g^2. Their size dependence is O(n^-2) at fixed shape. So at fixed small g the order of the step is: C_rho(1 - L^-2)/n^2 at g^0 (Maxwell-shared), then O(g n^-2/log(1/g)), then (11/(8 pi^2)) g^2 log L. The coefficient (14) is the leading size-growing term, but not the leading term of the step at any fixed n.

**Row 1827 overall: HOLDS** (hand proof at the coefficient level; sub-steps +3 J_N, the marking argument and the slice details UNVERIFIED by me; their total agrees with an independent RG count).

### A2. Row 1826 (Gemini 4 Neon), `gap-step1-neon.md`

| Place | Claim | Verdict | Reason |
|---|---|---|---|
| 1.1-1.4 | beta = 4/g_0^2; Lean ratio beta_K/(K log L) -> 11/(3 pi^2); P_0 = average of 8 temporal-spatial twists; sign names | HOLDS | I read `PurIo.lean` L348-L356 (statement) and `Stage0.lean` L71-L72, L151. |
| Thm 2.1 | k != 0: four isolated flat orbits, stabiliser {+-I} | HOLDS | Rederived: V and W_r anticommute, so both are traceless and perpendicular; the other W_j are fixed up to sign. |
| Thm 2.2 | No zero modes for k != 0; one-loop ratio -(pi^2/12) rho_t^3 | HOLDS | Colour boundary conditions rechecked. 4 dof x (1/90)(-7/8 - 1) = -1/12. It equals the GPY height at alpha = 1/2. Prefactor g^9/(128 sqrt2 pi^(3/2)) UNVERIFIED (not used). |
| 2, remark | Domain walls cost ~ rho_t^2/g_0 | ARGUED | Interface-tension scaling CITED (Bhattacharya, Gocksch, Korthals Altes, Pisarski); not a proof. |
| Cor 2.3 | P_0 gives -log 8 at fixed box | HOLDS | Agrees with row 1827 L33. |
| 3.1 | GPY V = (4 pi^2/3) rho_t^3 alpha^2 (1-alpha)^2, quadratic coefficient 1/3 | HOLDS | Bernoulli identity and normalisation rechecked. |
| 3.2, Sub-regime I | Z_zero ~ gbar^-3 [log(1/(gbar^2 rho^3)) + C_zm + O(eps^(1/2))] | HOLDS AFTER CORRECTION | The exponent 3/2 holds (it agrees with row 1827 (1)). The error form O(eps^(1/2)), eps = gbar rho^(3/2), is wrong: the expansion runs in integer powers of g (row 1827 L244 degree count). The eps^2 term carries a log (Taylor-cut rule, checked above) and gives an additive -(5/144) z^3 g^2 per trace in log Z. Also, an eps^(1/2) error would be larger than the g^2 term that section 5 claims to resolve, so the row's own bound does not control its g^2 claim. |
| 3.2, IIa, IIb | c_zm = 2 and 5/2 | ARGUED | I redid the power counting in the stated model (GPY + quartic + V_static) and get the same exponents. The model itself (separable GPY, O(1) V_static) is not derived. |
| Prop 3.1 | Virial bound: per trace gbar^2 d log Z_zero <= -3/2 | HOLDS for one trace in the model without V_static | Divergence theorem on a convex box: correct. |
| Prop 3.1 | "Delta_imp,zero strictly decreases across all of gbar^2 rho << 1" | FAILS AS STATED; HOLDS AFTER CORRECTION | Delta_imp = 2 log Z(u) - log Z(2u) mixes signs. The derivative is -9/2 + 2<Q>_u - <Q>_(2u); the upper bound <Q> <= 3 does not bound it. Only the three plateau values are shown, not the crossovers. |
| 4 | One-loop pi^2/8 rho^3; lattice artefact +(pi^4/20) rho^3/u^2 in Delta_imp | HOLDS | Agrees with row 1827's C_rho limit (my numeric check). |
| 5.1 | Two-loop -(d-2)^2/4 g^2 N(N^2-1) I_T^2; -5/(8 pi^2) | HOLDS | Standard; same as row 1827 (4)-(5). xi-independence claim: UNVERIFIED (computer algebra not rerun). |
| 5.2 | Five-diagram lattice cancellation of the a^-2 T^2 term | UNVERIFIED | Same conclusion as row 1827's marking argument. |
| 5.3 | E_3(1) in [-9.166, -8.883]; abs(delta_fin) < 1/90 | HOLDS for the bulk tadpole correction | E_3(1) = -8.91363; delta_fin = -0.00988. The table line "abs(3 E_3/(pi^2 512)) = 0.0053" is a different number from delta_fin (label error; harmless). |
| 5.1-5.3, RESULT (2) | "The O(g_0^2) term of Delta_imp is -(5/64) rho^3 g_0^2 (1 + delta), abs(delta) < 1/90" | HOLDS AFTER CORRECTION | True for the bulk two-loop (thermal) term only. In Sub-regime I, the regime the row assigns to the trajectory, the full generalized g^2 coefficient at large aspect has rho^3 part -(55/384) rho^3 in Delta_imp (row 1827 (15)): bulk -30/384 plus the zero-mode GPY-squared term -25/384. The correction is 83 % of the bulk value, not under 1.1 %. Ingredients rechecked here (R(abs(X_4)^4) = -5/8, h_z = -1/3, the log rule); the error at rho = 512 is UNVERIFIED. The sign (purity-raising) does not change. |
| 5.4 | Plasmon +(N^2-1) m_E^3 T/(12 pi); turnaround g_* = (pi/6) sqrt(3/2) | HOLDS as arithmetic; ARGUED as meaning | The turnaround is the zero of the derivative of a truncated asymptotic series. It lies outside the test window, as the row says. |
| 6.1 | 2 b_0 = 11/(12 pi^2) by Landau levels; 5D infrared free | HOLDS | Series rechecked exactly. |
| 6.2 | Delta_imp(n; g_0^2) = F(gbar^2(n); rho) + O(u^-2) "under standard perturbative renormalizability on a torus" | ARGUED, not standard | Finite-volume perturbation theory with constant modes is not covered by standard renormalization theorems: the expansion contains log(1/g), log log, inverse logs and regime changes (row 1827 L50, L252; the row's own three sub-regimes). For the one coefficient used, row 1827 gives the hand proof at fixed box, and the row's own Feynman-gauge -12 J_N plus row 1827's zero-mode +1 gives -11. So the slope stands, on row 1827's proof, not on this step. |
| 6.2 item 1 | Zero-mode step -2 c_zm b_0 g_0^2 log L = -(11/(8 pi^2)) g_0^2 log L (Sub-regime I) | HOLDS AFTER CORRECTION | The number holds (= row 1827 (14)). The stated regime "g_0^2 rho << 1, g_0^2 log n << 1, u >> 1" is a joint regime that the row does not control; the proved statement is the coefficient with g -> 0 first. The IIa, IIb slopes 11/(6 pi^2), 55/(24 pi^2): ARGUED. |
| 6.2 item 1 | "dominates on the late calibrated trajectory K >= 70 by 2^2770" | FAILS | It uses the bare g_K. On the trajectory at fixed physical side l the box coupling gbar^2(l) enters. The bare-to-box running is not small: `PurIo.lean` L353-L356 gives g_0^2 K log L -> 12 pi^2/11 (with g_0^2 = 4/beta), so 2 b_0 g_K^2 log n -> 1 as K grows (CITED, Lean statement read). Sub-regime I's condition g_0^2 log n << 1 fails for large K. Purity near 457/625 needs a box far outside all three weak sub-regimes (crux card section 2: m l ~ 12,000). If, as the card quotes, beta_K exceeds 2^2800 at K = 70, then at moderate l the box coupling is also tiny and purity is near exp(-1.66 x 10^8) (ARGUED; calibration UNVERIFIED). |
| 6.2 item 3 | Combined step "< 0" with "+ ..." | ARGUED | The omitted terms include g/log(1/g) and inverse-log terms (A1 precision note) and the eps-terms of 3.2. No order of limits makes the full inequality proved. |
| 7.1 | U(1) twin: zero modes (3/2) log(2 pi rho/g_0^2), constant in n; compact Wilson -3/8; continuum step zero | HOLDS | Numeric 3/8 confirmed. Twisted U(1) sectors exp(-pi^2 rho_t abs(k)/(2 g_0^2)): ARGUED (Villain form). |
| 7.2 | 5D: +(9/4) log(n/g_0^2) in Delta_imp; two-loop -(1701 zeta(3)^2/(1024 pi^4)) g_0^2 rho^5/n | HOLDS | Matches row 1827 (7) and its bulk 5D term; my rescaling agrees. 5D twisted orbits: UNVERIFIED (not used). |
| 8 | Rational enclosures | UNVERIFIED as enclosures | Values agree with my floats where I checked (E_3(1), 11/(8 pi^2), 55/(768 pi^2)). |
| 9 | (Q2) fails as a band engine; (Q3) passes; K7 void | HOLDS (see C) | |

**Row 1826 overall: HOLDS AFTER CORRECTION.** Its slope 11/(8 pi^2) and its twin signs are right. Its proof of the step is the RG assumption, not a proof. Its full O(g^2) coefficient is incomplete (bulk only) and its zero-mode error term has the wrong form. Its trajectory claim (K >= 70 in Sub-regime I) fails.

### A3. The four points the brief names

- **Zero modes on the anisotropic tori.** Both rows find the same structure: 16 centre points; a 12-dim quartic valley with a log; GPY pins the time holonomy at scale rho^(-3/2); per trace gbar^-3; purity +(3/2) log g^2 - log log + const. Row 1827 does it on the lattice at fixed box (CITED rows 1143, 1145; chart argument). Row 1826 does it in a continuum effective model. Row 1827's treatment is the complete one: it keeps the GPY-squared term at order g^2.
- **Twisted sectors.** Both: O(g^3/log(1/g)) at fixed box, plus e^(-(pi^2/12) rho_t^3) at one loop. HOLDS at fixed box. Uniformity in n at fixed g: ARGUED (interface tension, row 1826 only).
- **Order of limits.** Row 1827: g -> 0 at fixed n, then n -> infinity, for a coefficient. PROVED by hand. Row 1826: a joint regime under the RG assumption. ARGUED. The trajectory needs a third order: n -> infinity with g_K -> 0 at fixed box coupling (continuum at fixed physics). Neither row treats it. In that order the RG reading predicts the step (11/(8 pi^2)) gbar^2(l) log L (1 + O(1/log(1/gbar^2))), and the known corrections (the log log term, the lattice artefact) have the same sign (ARGUED by me: d/dlog n of -log log(1/gbar^2) is +2 b_0 gbar^2/log(1/gbar^2) > 0; the artefact C_rho(1-L^-2)/n^2 > 0 and vanishes as K grows).
- **The finite-volume RG step of row 1826.** Not standard (see 6.2 above). For the leading log it is confirmed by row 1827's direct sum. For the c_zm = 2, 5/2 regimes and for every non-leading term it stays ARGUED.

## B. Do the two rows agree?

- **The slope: yes, one number.** Both give +(11/(8 pi^2)) g^2 log L for the step of log purity, that is (3/2) x 2 b_0: the purity exponent 3/2 of the box coupling times the one-loop running. Row 1827 states it as a coefficient: g -> 0 at fixed n, then n -> infinity (PROVED by hand). Row 1826 states it as a term in a joint regime under the RG assumption (ARGUED). Same coefficient; not the same limit; not the same status.
- **Independence.** Row 1826's route (exponent x running) is the same route as row 1827's "check from the coupling response" (L397). So that route counts once. The independent evidence is row 1827's direct sum -12 + 3 - 2 = -11 (in J_N units). The -12 is shared by both rows and rederived here. The +3 and the -2 are row 1827 only; I checked the -2 against the standard beta function by a background-gauge count, not the +3. The direct total agrees with the RG value. I count this as a strong consistency, not as two independent proofs.
- **The size-free g^2 coefficient: no.** Row 1826: -(5/64) rho^3 (1 + delta), abs(delta) < 1/90, in Delta_imp. Row 1827: -(55/384) rho^3 + O(rho^2) at large aspect. The difference, -(25/384) rho^3, is the zero-mode GPY-squared term that row 1826 drops (A2, section 3.2). Row 1827 is right on the ingredients I checked. This does not touch the slope.
- **Twisted sectors:** agree (-log 8; o(g^2) at fixed box). **Lattice artefact:** agree (row 1827's C_rho(1 - L^-2)/n^2 is row 1826's (pi^4/20)(1 - L^-2) rho^3/u^2 in the continuum limit; checked numerically). Both say it is Maxwell-shared (one third for Gaussian Maxwell).
- **Maxwell zero: right.** At every e > 0 the continuum step is zero: zero modes depend on n only through rho; photons do not interact; compact Wilson U(1) has the n-free coefficient 3/8 (confirmed numerically) and steps O(n^-4). What stays is the Gaussian lattice step 2(S_(Ln) - S_n) at order g^0, with the same sign as SU(2)'s.
- **5D sign: right, with a caveat.** g -> 0 first, then n -> infinity: -(9/4) log L in log purity, from the length dimension of g_5^2 (my rescaling agrees). This is an order-g^0 effect. The 4D effect is order g^2. So the twin pair compares a classical scaling step in 5D with a one-loop running step in 4D. The 5D bulk two-loop step is also reversed (both rows; arithmetic exact).

## C. Group and dimension reading (crux card test 2) and K7

- **What carries the sign.** The slope is c_zm x 2 b_0. c_zm = 3/2 is group-blind: 4D U(1) has the same 3/2 (row 1826 7.1, (3/2) log(2 pi rho/g_0^2)). The group enters only through b_0 > 0, the spin-one paramagnetism of the commutator (+4 against -1/3). The dimension enters through the 4D proper-time logarithm.
- **Twin test (card section 3).** U(1) twin with the same Z_2 projection: b_0 = 0, slope 0, continuum step 0. 5D SU(2): reversed. So at the coefficient level the step is void for weak 4D compact U(1) and reads the dimension: it passes test 2 and the twin test **as a coefficient**. (Q3) also asks for agreement with gapped 3D compact U(1). Neither row checks it. My one-line count: two spatial rotors give (g^2 t)^-1 per trace, so log purity gains + log L at order g^0 as n grows; the sign agrees, but through the length dimension of g_3^2, not through the monopole gap (GUESSED).
- **But it is not an estimate in the card's sense.** Test 1 asks for a K-uniform inequality on a box above the account's range. This result is a weak-coupling coefficient at fixed box. So test 2 is passed by an object that the gate does not admit.
- **K7.** K7 is a test for rungs at order-one bare coupling. STEP-1 claims nothing there. On any weak-coupling trajectory of the mixed weight exp(beta_F x + beta_A (4x^2 - 1)/3) with beta_F -> infinity, b_0 and c_zm are the same, so the slope 11/(8 pi^2) is the same; finite parts (the c_r of row 1827 (13)) change with the weight. So K7 cannot refute STEP-1 and STEP-1 says nothing on the K7 line: **passes K7 vacuously** (ARGUED). One remark: if beta_F stays bounded while beta_A grows, the centre is no longer suppressed by the action and the -log 8 reading of P_0 changes; so the twisted-sector part does read the weight (ARGUED, not computed).

## D. What would make it a uniform-in-K inequality, and its size against (PUR-io)

**The right form.** Row 1818 writes D_K(L n) <= D_K(n) - eta g^4 rho^3 with the bare g. On the trajectory the bare g_K -> 0, so that margin -> 0, while the true step at fixed physical side l is K-free. The leading term is the zero-mode term in the box coupling, not the bulk g^4 rho^3 term. The uniform statement is (my formulation):

> **STEP-1-U(l).** There are K_0 and eta > 0 such that for every K >= K_0, log purity_K(side L l L^K) - log purity_K(side l L^K) >= eta, both at beta_K = `betaAt L M K g_0`. Weak-side prediction (ARGUED): eta = (11/(8 pi^2)) gbar^2(l) log L (1 + O(1/log(1/gbar^2(l)))) when gbar^2(l) rho^3 << 1.

**What it needs (none of it is proved; labels per item).**
1. A K-uniform exact formula for both traces of both boxes at the account's last scale, with P_0 passed to the coarse lattice: Lemma TERM of row 1818, (k1)-(k4) (GUESSED there; reading test pending).
2. A rigorous small-box analysis of the terminal constant-mode integral: the 16 centre points, the 12-dim quartic valley, the GPY pinning, the regular flat locus, with remainders explicit in gbar^2(l) and smaller than (11/(8 pi^2)) gbar^2 log L. The remainders include inverse-log terms of the same order up to 1/log, so their coefficients must be computed, not bounded (ARGUED; row 1827 L407 says the same).
3. One block step of the account's flow between l and L l: gbar^2(L l) = gbar^2(l) + 2 b_0 gbar^4(l) log L + O(gbar^6) with K-free constants (standard in the account's range; CITED as a property of Balaban's flow, UNVERIFIED for this release).
4. The lattice artefacts vanish as K grows at fixed l, and have the same sign (PROVED at fixed box by (3); uniformity UNVERIFIED).

**Size against (PUR-io): smaller, and not on the path.** STEP-1-U(l) at weak box coupling lives inside the account's range and needs no infrared input. There purity is about exp(-(pi^2/8) 512^3) = exp(-1.66 x 10^8), and one step gains about 0.14 gbar^2 log L. It neither implies (PUR-io) nor follows from it. It fails the card's gate item "a fixed physical size above the range of the account" and pre-filter (Q2) (key step at weak coupling). Asking for STEP-1-U(l) at every l up to the box that (PUR-io) needs is the band. That is in the class that row 858 D1 calls "as hard as the seed", and monotony alone is not enough (`gap-skeleton-max-b.md` L178: the sequence can converge below the threshold). So: the weak form is strictly smaller than (PUR-io) and moves nothing on it; the strong form is at least as hard as the seed and still not sufficient.

## E. Labels

- PROVED (row 1827, hand; rechecked here where stated): fixed-box formula (1) from cited inputs; the g^0 step (2)-(3); the coefficient slope (14) with the UNVERIFIED sub-steps named in A1; the 5D exponent; the Maxwell zero; compact U(1) 3/8.
- PROVED (here, exact): all rational identities in `exact_checks.py`; R(U), R(W), R(K), R(abs(X_4)^4); 55/384 = 30/384 + 25/384; the RG and background-gauge consistency counts.
- CITED: rows 1143, 1145, 1146 (fixed-box mass and twists); `PurIo.lean` L353-L356 (coupling limits, statement read); interface tension (row 1826 remark).
- ARGUED: row 1826's step formula 6.2 and its c_zm = 2, 5/2; the continuum-order step on the trajectory; K7 vacuous pass; the weight-dependence remark in C.
- GUESSED: 3D compact U(1) sign agreement; holding of STEP-1-U(l).
- UNVERIFIED: row 1827's +3 J_N based-ghost term, the marking argument (L335-L337), the slice details, short periods, the large-aspect error at rho = 512; row 1826's xi-independence algebra, five-diagram lattice cancellation, rational enclosures, 5D twisted orbits.
- Numeric (floats, not proof inputs): eq. (3) convergence, C_rho -> pi^4 rho^5/20, U(1) 3/8, E_3(1), the log rule.

Checker: Claude Opus 5.5, row 1831, clone head `83cd6ee87`. Author rows: 1827 (gpt-6.2-astra max), 1826 (Gemini 4 Neon). This check uses a different provider from both authors. It is one check, not an audit.

RESULT: Row 1827 HOLDS (hand proof of the coefficient slope K_(Ln) - K_n -> +11 log L/(8 pi^2), g -> 0 at fixed box first; its +3 J_N ghost term and lattice-remainder argument UNVERIFIED, but the total -11 J_N equals the RG count (3/2)(2 b_0), and R(U) = 3, R(W) = -9, R(K) = 12, -11/144, 55/384 recomputed exactly; eq. (3) and C_rho -> pi^4 rho^5/20 confirmed numerically). Row 1826 HOLDS AFTER CORRECTION: the slope 11/(8 pi^2) = (3/2)(2 b_0), the -log 8 twist reading, the Maxwell zero and the 5D reversal (-9/4 log L, an order-g^0 effect) agree with row 1827; but its step rests on an RG assumption that is not standard on a torus with constant modes (the slope stands on row 1827's proof), its O(g^2) term -(5/64) rho^3 (abs delta < 1/90) is the bulk part only (the zero-mode GPY-squared term adds -(25/384) rho^3, total -(55/384) rho^3 in Delta_imp), its O(eps^(1/2)) error has the wrong form, its virial monotonicity across all gbar^2 does not follow, and its claim that the late trajectory sits in Sub-regime I fails (Lean gives 2 b_0 g_K^2 log n -> 1). The two rows agree on one coefficient in different limits, not on a step at any fixed coupling; the result passes the U(1)/5D twin test and K7 (vacuously) as a coefficient, but is not a K-uniform estimate; the uniform form STEP-1-U(l) (box coupling gbar^2(l), not bare g^4 rho^3) needs TERM, a rigorous terminal zero-mode expansion with computed inverse-log terms and one account flow step, and is strictly smaller than (PUR-io) and off its path at weak l, while its all-l form is the band; STEP-1-U and (PUR-io) stay OPEN.
