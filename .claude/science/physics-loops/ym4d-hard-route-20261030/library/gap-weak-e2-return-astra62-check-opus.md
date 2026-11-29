# Line-by-line check of library/gap-weak-e2-return-astra62.md (row 1874)

Checker: Claude Opus 5.5 (laptop subagent). Source: gpt-6.2-astra, row 1874.
Status: COMPLETE.

## Plan

1. Read the note in full. Read row 1863 and its check only where needed.
2. Check every PROVED item: (5a) soft-noise tilt bound at every depth;
   (5b) large hard prediction with exterior action payment at y >= 2^21;
   (5) mark payment.
3. Check every claimed failure: (7), (7a) direct transport replacements;
   (11) fixed complex tube across the sharp cutoff after full grouping.
4. Check the scalar-vacuum and signed-average sections.
5. Check the U(1), 5D SU(2) and K7 readings.
6. Redo finite exact computations with exact rationals (python3 -I, fractions).
7. Verdict per item, then one VERDICT line.

## Findings

Sources read: the full note (316 lines); row 1863 (`gap-weak-e2-astra62.md`)
in full, for (1)-(7), (9), (14), (16), (17); the verdict lines of its check.
The CITED repo-search and literature paragraphs were not re-checked.

### C1. Haar face integration (1)-(2). HOLDS

- Tree gauge, L = 2. Offset (a,0) gives contour A_{z,a} g; offset (a,1)
  gives g A_{z+e_mu,a}. So the mean is 2^{1-d} sum_a T_{c,a} g_{c,a}, as in
  (2). The internal mu-link is a tree link iff all entries of a after mu
  vanish; then both A's are one and T = id. Checked.
- Product assertion. On an open run, the backward change
  (A_i, g_i) -> (p_i, t_i) = (A_i g_i, g_i A_{i+1}) at fixed A_{i+1} gives an
  independent Haar pair; A_i = p_i A_{i+1} t_i^{-1} is then a function of
  later data, and the next pair is again Haar given it. All summands are
  independent and isotropic; left invariance makes the direction Haar.
  Checked. A complete cycle blocks the change, as stated.
- E_A s^{-2} = 4: T^t u = (A-bar u + u B-bar)/2, |T^t u|^2 = (1+x)/2 with
  x = Re(A-bar u B u^{-1}) a Haar coordinate given either endpoint, and
  E(1+x)^{-1} = (2/pi) int_0^pi (1 - cos t) dt = 2. Checked.
- Self-loop: |(w + u^{-1} w u)/2| >= |projection of w on the commutant
  plane of u| = rho; Haar density of rho is 2 rho on [0,1]; E rho^{-1} = 2.
  Checked.
- |phi(zeta)| <= min(1, 2/|zeta|): integration by parts gives 4/(pi |zeta|),
  which is smaller. Checked.
- Product of transforms: each A occurs in at most two factors (two bonds of
  its line, same offset), a self-loop A in one. Finner's inequality with
  exponents 2 (shared) and 1 (self-loop) gives the stated product bound.
  Checked.
- Constant: (2 pi)^{-4} (2 pi^2)(64 + 256) = 40/pi^2; times 2 pi^2 m^4/4
  gives 20 m^4. Exact check S1 below. Tonelli gives the integrated
  supremum. Checked.
- Readings: U(1) common rotation of a bond's crossings gives product uniform
  directions, also on closed lines (constant one). 5D m = 16. Checked.

### C2. Real marked density (3), explicit range, (4), previous-level tilt. HOLDS

- Gain: one-cone weights give sum w_p q_p >= h|S|/m_d on B_S from the
  singleton bound (4) of row 1863. Spending beta/d leaves couplings
  beta(1 - w_p/d) >= 0; the ratio costs (2/d) log R_G sum w_p by row 1863
  (6) and its neutral version; sum w_p <= 2^{dj}|S|. Checked.
- Disintegration: if mu|_B <= C mu-tilde and nu = rho nu-tilde, then
  rho p^S_eta <= C p-tilde_eta a.e., so D_j <= C int sup p-tilde d nu-tilde.
  This is the step "its integral gives exactly the partition ratio". Checked.
- J_d by the staple bound; successive conditioning gives J^{|I_0|}.
  Pushforward of the dominance through (1) at each level gives
  K^{sum |I_i|}. I_{i-1} is by definition the full input of I_i. Checked.
- Counts: |I_i| <= 4d 2^{d(j-i)}|S| (sites of four corner blocks times d
  directions, crossings counted at their base); geometric sum correct.
  4D j = 2: |I_1| + |I_2| <= 256 + 4 = 260; (3/4) log 2 * 4048/24 < 89.
  Checked.
- Explicit range beta >= 2^40, (4), the previous-level tilt and the 5D range:
  exact checks S2-S6. All pass.
- Readings: U(1) K = 1; mixed weight factor exp[2(d-1) 4 beta_A/3] from the
  range of the incident adjoint actions. Checked.

### C3. Mark payment (5). HOLDS

- Telescope: |v_P - W_P| <= sum_c |W_c^{-1} v_c - 1|, so sum_c f > sqrt2 eps/2.
  Cauchy-Schwarz over four links: sum_c q >= eps^2/16 per face; incidence
  2(d-1) gives l_d = eps^2/(32(d-1)). Checked.
- Tube: |k(v^C)| <= e^{lambda(cosh r - 1)} k(v), cosh r - 1 <= r^2,
  4 r^2 = 2^{-22} <= l_d/2. Witness tilt <= (y/d) 2 * 2^d per face.
  Exact checks S7. The per-face exponent is at most -11y, stronger than -y.
- For a hard step the class is empty (v = W). Checked.

### C4. Soft-noise transfer (5a). HOLDS

- q is 1-Lipschitz (q(a) - q(b) = Re(b - a)), so
  |Q(v) - Q(W)| <= sum_c b_c f(W_c^{-1} v_c). Checked.
- Young with alpha = u_c lambda gives y^2 b_c^2/(2 d^2 u_c lambda); with
  u_c = b_c/(4(d-1)) and sum b_c = 4 sum w_P the sum is
  8(d-1) y^2/(d^2 lambda) sum w_P. Checked.
- b_c <= 2(d-1) gives u_c <= 1/2; convexity of log z on [1/2, 1] gives
  z((1-u)lambda)/z(lambda) <= R_G^{2u}; sum 2 u_c log R_G =
  2 log R_G sum w_P/(d-1). Checked.
- Complex loss lambda r_c^2 <= u_c sums to sum w_P/(d-1). Checked.
- Numbers: S8.

### C5. Large hard prediction (5b) at y >= 2^21. HOLDS

- On A_S, 1 <= e^{(y/d)(Q_S(W) - tau|S|)}; then
  e^{-(y/d)Q_S(v)} 1_{A_S} <= e^{-y tau|S|/d} e^{(y/d)|Q_S(v) - Q_S(W)|},
  and (5a) with w = 1_S gives (5b) pointwise in the parent. Checked.
- y tau/d at 2^21: 13.1 (4D), 10.49 (5D); C_soft + 1/(d-1) < 1.04 (4D),
  < 0.79 (5D). Margin > 6, also after the residual budget e^{2|S|}. S9.
- The note correctly says the ownership of the exterior share is open.
- The Haar-parent remark: a face of one output link per line misses a bond
  on each line; its prediction is Haar; P(A) is fixed. Checked.

### C6. Scalar vacuum with free spectators (6). HOLDS (claimed failure confirmed)

- y_test(2) = alpha beta from row 1863 (16); Markov gives E q_Q and the
  regular tail. Sum failure <= 1/4; regularity union bound is polynomial in
  N = beta^2 times e^{-c beta}. Checked.
- Flip of the macroface crossings: Haar Jacobian one, rim cost
  2(d-1) R^{d-2} * 2 beta, exactly one terminal bond flips, q -> 2 - q on its
  star, spectator terminal links unchanged. Checked.
- Haar measure of {sum q_i <= BN/beta} <= [e z(beta/B)]^N; z(t) <= 16 t^{-s/2}
  (constants (pi/2)^{5/2} and sqrt(pi/2)/2, S13). The ratio grows like
  (c beta^{s/2})^{beta^2} against e^{-C beta}. Diverges. Checked.
- Scope sentence (does not refute (17) with a matched local reference) is
  correct.

### C7. Signed average (7) and its gauge counterexample. HOLDS (failure confirmed)

- One orientation: each site bases exactly one face; independent site gauge
  average gives sinh(x)/x <= e^{x^2/2}, and |b|^2 = 1 - (Re U)^2 <= 2q.
  The large-|h| Young step and row 1863 (6) with weights min(1, d|h|^2/beta)
  give C_* = 2 log R_G + d/2. Schur test ||D_i|| <= sqrt(4 * 2^{2-d}) = rho.
  Gaussian integration and -log(1 - w/2) <= w log 2 on [0,1]. Checked.
- Counterexample: gauge j_0 at odd x_2 conjugates e^{i phi} to e^{-i phi};
  the two transverse offsets t_2 = 0, 1 of every translated square have the
  same in-plane positions and opposite b; so D_0 b = 0 and Y = 0. Block
  roots have even x_2, so the coarse field and its mark are unchanged.
  Other orientations are flat. Checked.
- U(1): beta cos + h sin = sqrt(beta^2 + h^2) cos(theta - delta); the
  character sum is dominated by the unshifted one; amplitude cost
  <= sum h^2/(2 beta) since E cos <= 1. C_* = 1/2, s = 1. Checked.

### C8. Frame supremum (7a). HOLDS (failure confirmed)

- H_P = sum a_p |b_p| (distinct base sites, nonnegative a_p); sum a_p = R^2.
- Cap mass: (4/pi) int_0^{arcsin delta} sin^2 <= (pi^2/6) delta^3 <= 4 delta^3;
  with density <= J, P(cap) <= 1/4; Markov gives H_P >= delta R^2/2 with
  probability >= 1/2. The flip keeps every |b_p| and maps {q < 1} onto
  {q > 1} at weight ratio <= e^{4(d-1) beta_F R^{d-2}}. Checked.
- Divergence: y delta^2 >= c > 0 for y >= beta/2; R >= beta^2;
  R^4 dominates beta R^2 (4D) and beta R^3 (5D). K7 at fixed couplings:
  R^4 against R^2. U(1) caps <= 4 delta/pi <= 2 delta. Checked.

### C9. Sharp cut after full grouping, (8)-(11). HOLDS (failure confirmed)

- (8): bi-invariant triangle inequality and 1 - cos u >= 2u^2/pi^2 with
  Cauchy-Schwarz give sum q >= h^2/(2 pi^2). Checked.
- (9): Z_+ <= 1 in shifted units, periodic weight >= 2^{1-d}; I_1 spans at
  most four of eight sites per axis and the terminal face one bond per line,
  so (1) gives product Haar; noise preserves it. Checked.
- (10): Lagrange weights sum to (5n)^n/n! <= 16^n (S11); Cauchy remainder
  <= (4/3) M 3^{-(n+1)}, below the stated 2M 3^{-(n+1)}; 16 = 48^{1-theta}.
  Checked.
- (11) and its divergence: m/g_0 = O(lambda^6) e^{O(beta) - lambda h^2/(2pi^2)}
  -> 0 when beta r^2 -> infinity at lambda = 250 beta^2. Checked.
- Real consequence and the necessary payment: h(eps/2) = h_d (S1);
  gamma >= h_d/(d m_d tau) = 25/12288 (4D), 49/102400 (5D). S10.
- (11a): sigma_d^2 = 9/2^d from multiplicities (1,2,1) x (1,2,1) at 2^{d-2}
  transverse offsets, divisor 2^d (S10). Inverse a(x) is the positive root
  of C u^2 + sigma u = x. gamma >= 2^d/(9 d m_d) = 1/54, 4/225. Checked.
- Hard limit: a holomorphic representative of 1_A G vanishes on an open
  real set, hence on the connected real domain; contradiction. Checked.
- Zero-free tube: Im of the half-trace exponent <= sinh r; sinh r <= 2r for
  r <= 1 gives 4 lambda sinh r <= 1/2; |F/G| <= 1/cos(1/2) < 2. Checked.
- (11b): sector densities <= C_0 = e^{S_max}; half-exponent spend gives
  m_1. (11c): e^{4 lambda R^2} = e; Cauchy coefficients; r/R = g_0/(8C_0)
  <= 1/8; e/7 < 1/2. Checked.
- Weak repair at r = 2^{-21} beta^{-1/2}: S12. Exponent <= -15 beta/2^32
  <= -beta/2^29. Checked. This does not conflict with (11): there
  m/g_0 is large (the vacuum cost 2 N_p beta dominates lambda h^2).

### C10. U(1), 5D SU(2) and K7 readings. HOLD

- U(1): (1) has constant one by common rotation; R_G = 2 in (5a); the circle
  normalizer in (5); (6) with the half-turn flip; (7) with s = 1, C_* = 1/2
  and the shifted-cosine domination; (7a) with circle caps and
  J = pi e^{1/2}[1 + 2(d-1) beta]^{1/2}; (8)-(11a) with the same h_4,
  sigma_4 and C_{4,2}. Each step uses only norms, incidence and Haar facts
  that hold for U(1). Checked.
- 5D SU(2): m = 16, K_5 < 2^21, J_5 <= 2^11 beta^{3/2}, gain > beta/2^27,
  cost <= 260(1 + log2 beta) 32^j, sixteen sectors; incidence eight in (5);
  (7) coefficient 2^j beta/(8 C_*); gamma >= 4/225. Exact checks pass.
- K7: (5a) and (5b) are pointwise in the parent, so they hold for its law;
  (3) gives a finite, not small, bound with the adjoint factor; (6) does not
  apply at fixed couplings, as stated; (7) and (7a) use beta_F and fixed J;
  (11) and (11a) diverge as the artificial lambda (and y) grow, since g_0 is
  a fixed positive constant. The flat stiffness 39/10 is below y >= 2^18 in
  (5). Checked.

### C11. Ladder update and RESULT. HOLDS

The ARGUED disposition matches the proved content. It keeps the open items
open: the interacting return M(U) under the formed parent, the ownership of
the exterior share in (5b), and an explicit weak floor. Zero movement at
both endpoints is correct. The GUESSED paragraph is labelled as such. The
strong-edge number b_* is CITED and was not re-checked here.

## Exact computation

One python3 -I script with fractions.Fraction, 70 checks, all PASS. Logs use
rational bounds proved from partial sums of the exponential series:
log 2 in (69/100, 7/10), log 3 < 11/10, e < 272/100, pi in (333/106, 355/113).
Checked items: h_4, h_5 and h(eps/2); the 320 and 40/pi^2 -> 20 m^4
constants; 3981312, 19660800 and the 5D gain against 2^22, 2^25, 2^27;
K_4 < 2^17, K_5 < 2^21, J_4(2^40) < 2^70 (by squaring); the 2^40 cost
203916 < 2^18 - 6 and the gain > 2^18; the 89 and 260 coefficients; the
(4) and 5D cost coefficients (<= 200, <= 260) and margins; the
previous-level tilts; l_d, 2^{-22} <= l_d/2, the 13y tilt and the (5)
exponent <= -y at y = 2^18; C_soft + 1/(d-1) < 2 (4D, 5D, U(1)); the (5b)
margins at 2^21; 25/12288, 49/102400, 1/54, 4/225; sigma_d^2 = 9/2^d and
row sum 4 from the multiplicity array; (5n)^n/n! <= 16^n for n <= 300 and
5e < 16 in general; the repair exponent; the z(t), cap, e/7 and sinh
constants. Floats were not used for any verdict.

## Notes (no correction needed)

- The Haar transform bound is 4/(pi|zeta|); the note's 2/|zeta| is weaker
  and valid.
- The Cauchy remainder in (10) is (4/3) M 3^{-(n+1)}; the stated 2M is valid.
- (5) leaves a large margin: the per-face exponent is below -11y.
- (5b), (5) and (11a) are tests or conditional payments. The note does not
  claim that the Wilson history owns the exterior share. That scope is
  stated correctly in each place.

## Verdict table

| Item | Verdict |
|---|---|
| (1)-(2) Haar face integration, product law, K_d = 20 m^4 | HOLDS |
| (3) real marked density; beta >= 2^40; (4); previous-level tilt; 5D range | HOLDS |
| (5) mark payment for noise-created marks, y >= 2^18 | HOLDS |
| (5a) soft-noise tilt transfer, every depth | HOLDS |
| (5b) large hard prediction with exterior payment, y >= 2^21 | HOLDS (conditional on the exterior share, as stated) |
| (6) scalar vacuum with free regular spectators fails | HOLDS (failure confirmed) |
| (7) signed average bound | HOLDS |
| (7) gauge counterexample, Y = 0 on a marked field | HOLDS (failure confirmed) |
| (7a) frame supremum, divergent tilted mass | HOLDS (failure confirmed) |
| (8)-(11) fixed tube fails after full grouping and four-link vacuum | HOLDS (failure confirmed) |
| Real consequence; gamma >= 25/12288, 49/102400 | HOLDS |
| (11a) gamma >= 1/54 (4D), 4/225 (5D) | HOLDS |
| Hard-limit non-analyticity; zero-free small tube | HOLDS |
| (11b)-(11c) radius order lambda^{-1/2} at fixed couplings | HOLDS |
| Weak repair at r = 2^{-21} beta^{-1/2}, beta >= 2^40 | HOLDS |
| U(1), 5D SU(2), K7 readings | HOLD |

Checked line by line by Claude Opus 5.5 (laptop subagent) against the note
and row 1863. Not independent of the method: same derivations re-done by
hand; the numerics were re-done by exact rational script.

VERDICT: HOLDS - every PROVED item and every claimed failure re-derives by hand, the explicit counterexamples (scalar-vacuum spectators, alternating site gauge, frame supremum, sharp-cut tube) check out, and all 70 exact rational checks pass, with no corrections needed.
