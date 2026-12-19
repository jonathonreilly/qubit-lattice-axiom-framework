# Check 2487: the outside thread's gap.md at 72bfea1c61 (codex/ym4d-gap-20261215)

Checker: Claude Opus 5.5 (Anthropic), laptop subagent, 2026-12-18. The return's author is OpenAI
gpt-6.3-astra max. This check is by a different provider. It is one check; it is not the two-provider
check of rule 14 (b).

Status: complete. Sections 1-8 (the verdict) were written before reading row 2479's check; section 9 after.

## 0. Inputs read

(filled as read)
- INPUT: thread/.claude/science/physics-loops/ym4d-gap-20261215/parts/gap.md. The checkout under
  ~/ym4d-lead/check-2487/thread matches commit 72bfea1c6181 of codex/ym4d-gap-20261215 (SHA-256 of
  gap.md, match63.md, circle62.md, force62.md, critic62.md agree with `git show 72bfea1c61:<path>`).
- BRIEF: ~/ym4d-lead/committee/Y-opus/brief-crux-y.txt (cmp: identical to LANE/committee-Y/opus copy),
  section THE MEASURE, THE FAMILIES AND THE FORMS OF THE ESTIMATE, and the sections on the outside
  thread, the two ends and the theories to tell apart.
- LANE HEAD e48c83ac2 contains f00fd0984.
- Thread GOAL.md lines 1-40 (contract and latest route entries).
- Notes read in full: match63.md (MA63), match53.md (MA53), match54.md (MA54), critic62.md
  (CR62), force62.md (FR62), circle62.md, match62.md, outside62.md, tensor62.md, array60.md, tail54.md.
  Read in part: period62.md (lines 1-70), period55.md (lines 1-90), and the notes listed in W10.

## Working notes (written as the check goes; the verdict section comes later)

### W1. Labels used by the return
gap.md labels every headline item "argued" (with written derivations, "same-family", "self-check
only", "no independent closure") or "open". It never uses the label PROVED. Below, a "claim" is a
numbered statement that a note presents with a written proof ("working proof"). I treat those as the
return's claimed results, at the label ARGUED, and check them at their own scope.

### W2. MA63 (match63.md), as stated
Quantifiers in order. Fix 0 < beta < oo (pure isotropic Wilson SU(2), 4D, Haar, half trace). Fix
one translation-invariant infinite-volume Gibbs law that (imported from MA54 §§1-4, MA53) is
reflection positive for the four axial planes and all six diagonal planes x_i = x_j, and is jointly
translation ergodic at this cutoff. For every centered local gauge-invariant reading F with raw L2
norm b and support of width <= w (w even >= 2):
 (1) the spectral measure of F for the Z^4 action of stride-w translations has density
     <= C b^2 / max_j sin^2(q_j/2), C absolute;
 (2) ||1_[0,h](e)[F]||^2 <= C b^2 min(1,(wh)^2) and <[F],R^n[F]> <= C b^2 (1+n/w)^-2,
     e = -log R the lattice time generator of the reflected (OS) space.
 (7) on any refinement limit (one ultralimit, families of bounded raw norm, fixed physical support,
     positive time buffer): <v,e^{-TH}v> <= C b^2 (1+T/W)^-2, hence the time-zero eigenspace of H is
     spanned by the constant on that completion ("simple vacuum").
Scope: infinite volume (no torus), any fixed beta, the selected law only (existence of a law with all
six diagonal positivities is MA54's claim, imported; the return requests an audit of it). No
statement on the October, SA or November families, on Phi_2, h(D), theta^neu, zbar or (2567).
The authors state that (1)-(2) are "consistent with a gapless theory" and that no positive edge
follows (match63.md lines 5, 80, 82).

### W3. MA63 line check (my rederivation)
- Parity split: J_j = tau_{w e_j} theta_j are commuting unitary involutions of raw L2 (law invariant
  under translations and axial reflections); the 16 parity pieces are orthogonal; spectral sets
  invariant under sign changes commute with them; general sets cost a factor <= 16. HOLDS.
- Reflected marginal domination nu_p mass <= 1: ||[G]||^2 = <theta G, G>_raw <= ||G||^2_raw applied
  to trigonometric polynomials in the tangential stride-w translations. HOLDS.
- (3) first identity: with theta_j F = s tau_{-w e_j} F, <[F], R_j^{(n-1)w} tau_k [F]> =
  s <F, tau_{w n e_j + w k} F>_raw for n >= 1. HOLDS. Second part: MA53 (2) cone for the pair (j,k)
  plus |sin(w a/2)| <= w|sin(a/2)| and w sinh(E/2) <= sinh(wE/2). HOLDS given MA53 (2).
- (4): sum_{n>=1} lambda^{n-1} cos(nq) = (cos q - lambda)/D_lambda(q); off q = 0 the Poisson
  smoothings converge uniformly in lambda in [0,1] on |q| >= eps (D_lambda(q) >= min(1, sin^2 eps));
  f_p >= 0 there. With p_k in I = [pi/2, 2pi/3]: sinh(E/2) >= 1/sqrt2 gives lambda <= 2 - sqrt3 and
  f_p <= 2 + sqrt3. HOLDS. (The note says the local uniform convergence is "by (3)"; it follows
  without (3); harmless.)
- (5): s = -1: g(c) = (c - lambda)/(1 - 2 lambda c + lambda^2) has dg/dc = (1-lambda^2)/D^2 >= 0 and
  min -1/(1+lambda), so f_p <= 3 and f_p(u) >= 1 on I. s = +1: f_p(q) - f_p(pi) =
  2 int (1-lambda)(1+cos q)/((1+lambda) D_lambda(q)) dnu_p (checked algebra), and
  D_lambda(q) = (1-lambda)^2 + 4 lambda sin^2(q/2) >= (1+lambda)^2 sin^2(q/2) >= D_lambda(u) sin^2(q/2).
  HOLDS.
- (6): three successive conditionings, each on an axis k != j with q_j in I among the conditioning
  coordinates, so the cone in the pair (k,j) gives density <= 2+sqrt3 in q_k. HOLDS.
- Joint bound off the origin with C = 16 * 48 * (2+sqrt3)^3; origin removed because the one-step
  axis autocorrelation converges (R_j^n converges strongly), so the one-step marginal has no nonzero
  atoms, aliases of the coarse origin reduce to the one-step origin, and joint ergodicity plus
  centering kill it. HOLDS. Ergodic components keep all axial and diagonal positivities by the
  invariant-multiplier argument (MA54 §5); I rederived it: theta acts trivially on invariant
  functions (approximate the odd part by a local reading pushed far into the positive half), then
  E[theta(A)A | invariants] >= 0. HOLDS.
- (2): integrating (1) over q_0 gives spatial density <= C b^2/max_k|p_k|; the reflected spatial
  marginal is dominated by the raw one; on e <= h <= 1/w the time-k cone gives max|p_k| <= C w h;
  integral of 1/|p| over a 3-ball of radius Cwh is C (wh)^2; Laplace transform gives
  <[F],R^n[F]> <= 2 C b^2 (w/n)^2. HOLDS.
- (7) and simplicity: the bound is uniform in beta and cutoff, so it passes to any matched limit;
  lim_T <v, e^{-TH} v> = ||P_0 v||^2 = 0 for centered generators. HOLDS on the stated completion.
- Imports not rechecked here: MA54 (existence, at each beta, of a translation-invariant Wilson Gibbs
  law with all six diagonal reflection positivities, by finite alphabets and the (eps, d)
  perturbation), CU52 (axial positivity of translation-invariant Wilson DLR laws), MA53 (2) (I did
  recheck MA53 (2)'s multiplier proof: with G = U^{d+1+N/2} W^{-N/2} ((1-rW)/(1-rU))^N F, both
  Cauchy factors have unimodular multipliers, so int x^{2d+2}(sqrt x |1-re^{ip}|/(1-rx))^{2N} dnu
  <= ||F||^2, N -> oo then r -> 1 gives |sin(p/2)| <= sinh(E/2); HOLDS given diagonal positivity).
- Scale. (1), (2), (7) hold at every beta and cutoff on the selected law, uniformly. They are not an
  estimate of the excited trace: they hold for the free massless field and for Maxwell (the authors'
  own control: raw density proportional to 1/sum sin^2(q_j/2), dispersion sinh^2(E/2) =
  sum sin^2(p_j/2)). The only nontrivial matched system offered (match63.md §4, from MA53 §3) sits
  at inverse spacing c beta^(1/4)/log(2+beta) <= m <= C(1+beta): a power of beta lattice spacings,
  not exp(3 pi^2 beta/11). At logarithmic running the authors say there is no nontriviality result.

### W4. CR62 (critic62.md)
Claim (1), quantifiers: fixed 0 < beta, translation-invariant DLR law with axial positivity and
positive transfer (no ergodicity needed for (1)); even s, 1 <= u <= s/4; F real centered gauge
invariant on [0,b]^4, ||F||_2 <= 1, |F| <= B; 1 <= b < L, M = floor(s/(64L)) >= 1. Then for all
E >= 0: ||1_[0,E](H)[F]|| <= a_L(F) + (58 B^2 e^{2uE/m} G / M^3)^(1/4), G = log Tr (T_s/||T_s||)^{2u}
on a separate periodic spatial cube s^3 at the same beta (all sectors and multiplicities).
My line check:
- B p_i = E(F_i | X_<i) and X_<i is measurable for (exterior of site i's L-box, coins), so
  ||B p_i|| <= a_L(F); ||P_i|| <= ||p_i||; ||D_i|| <= ||F_i - B p_i|| <= 1. HOLDS.
- E[D_i D_i^opp] = B E[(X_i - p_i) D_i^opp] (coins integrated; D_i^opp field-measurable). HOLDS.
- Condition on (Y, X_<i): |q_i - p_i|^2 <= 2 KL (binary Pinsker), chain rule, Cauchy over M^3 terms:
  sum_i <[D_i],R^u[D_i]> <= B sqrt(2 M^3 I(X;Y)). HOLDS.
- Band restriction: R^u >= 0 gives <v,R^u v> >= e^{-uE/m}||1_[0,E] v||^2; translation invariance and
  ||[P_i]|| <= ||P_i||_2 give M^3 (r_E - a_L)_+^2 <= e^{uE/m} B sqrt(58 M^3 G). Fourth root gives (1).
  HOLDS.
- I(X;Y) <= 29 G: from PE55 (6), I <= 2(2w+u) d_s + log C_u(l), C_u(l) <= r^4 Tr(Pi_0 R^{2u}). I
  rechecked (6): I(A;B) <= D(pi||q x q) = 2 D(pi||Q) + E_pi log(Q^2/(q q pi)), Jensen, and
  ||A|| <= r for the column operator by pointwise Jensen with weights f_a/f; HOLDS. With PE55 (1)
  (d_s <= 14 s^-1 log Z_{s/2}(s)) and u <= s/4, 2w+u <= s: I <= 29 G. PE55 (1) and PE55 (2) (the
  stationary comparison path law, built by tiling, Schatten-Hoelder and a subsequential limit) are
  imported; not rechecked line by line here.
Verdict on CR62 (1): HOLDS as an implication, given PE55 (1)-(2). It is a consumer, not an estimate.
Claim (2) (fixed coupling): if G <= S^{delta+o(1)} at 2u/m ~ C_* log S along an unbounded sequence,
delta < 3, then on a jointly ergodic law the lattice edge on the centered local completion is
>= (3-delta)/C_* and the vacuum is simple. Given (1) and ET54 (1) (a_L -> 0 on ergodic laws,
imported): HOLDS as an implication.
Claim (3) (moving both ends, explicit exterior estimate): conditional-expectation bound with constant
exp[C_r h^w (beta (d+w+1)^3 + log(1/eta))]; argued in §2; not rechecked line by line (it is used only
to make (1) apply to all buffered generators at growing coupling, condition (6):
c^{w_0} beta (m+1)^3 = o(log S), i.e. an auxiliary side S of order exp(exp(O(m))), with m = number of
spacings per physical unit).
Free-field test of the input (2): the free massless Bose gas has G of order (S/log S)^3 at period
C_* log S (fails); a massive gas with g C_* > 3 has G -> 0 (passes). The authors state both.

### W5. FR62 (force62.md)
Objects: ordinary periodic Wilson torus, spatial side s (even >= 8), period B (even >= 4), T the full
symmetric transfer, R = T/||T||, G_B = log Tr R^B, D_B = 2 G_B - G_{2B}. Note D_B is exactly the
team's one-torus quantity at another aspect: h(D) = D_B at s = 2D, B = D (row 2431). D_B in
[G_B, 2 G_B] (Tr R^{2B} <= Tr R^B and >= 1, and Tr R^{2B} <= (Tr R^B)^2): HOLDS.
- (1) D_B = N int_0^oo d(t) dt, N = 3 s^3. A(0) = int sqrt(P_+ P_-) = Tr T^{2B}/(Tr T^B)^2 = e^{-D_B}
  (four half-period kernels close one 2B cycle); A(oo) = 1; for positive heat solutions a, b,
  d/dt int sqrt(ab) = (1/4) int sqrt(ab) |grad log a - grad log b|^2 (I redid the integration by parts:
  (1/2)|alpha|^2 - alpha.beta + (1/2)|beta|^2); the z <-> z' symmetry of sqrt(P_+ P_-) doubles one term.
  HOLDS (exact identity).
- (2) d(t) <= 3/(t + 1/(12 beta)), every beta > 0. Under W_t, x and x' are conditionally i.i.d. given
  (z, z') (sqrt(P_+P_-) factorizes); E|f(X)-f(X')|^2 <= E|f(X)+f(X')|^2; integration by parts against
  e^{(u_x+u_x')/2}; Delta u_x >= -18 beta N at t = 0 (per row: 4N/... I recounted: spatial plaquettes
  of the row give >= -6 beta N, backward temporal ones >= -3 beta N, doubled by the square: -18 beta N);
  Bochner with Ric(S^3) = 2 and |Hess|^2 >= q^2/(3N); comparison ODE phi' = 2 phi^2/(3N),
  phi(0) = -18 beta N gives phi = -3N/(2(t + 1/(12 beta))). HOLDS.
- (3) large-noise decay C e^{-24t} (all beta) and C e^{-24t}(beta^-2 + e^{-cs}) (beta >= 2): argued by
  a local cluster expansion of the heat kernels and an imported subset estimate (RC55 §3, TT61 §5).
  Not rechecked line by line. Plausible at large noise time (first nontrivial character decays as
  e^{-3t}, gauge invariance forces four factors, squared score gives e^{-24t}).
- Consequence of (1)-(3): D_B/s^3 <= C(1 + log beta) uniformly in B and s (beta >= 2). This is a
  proved-as-argued upper bound of order log beta on the thermodynamic doubled-period defect. It is
  not small and does not decay in B.
- (5)-(6): h_beta(B) = limsup_s D_B/s^3, g_beta = limsup_B -log h_beta(B)/B; on a jointly ergodic law
  the lattice edge is >= g_beta. I checked that (6) is CR62 (1) at u = B/2, m = 1, with D_B >= G_B and
  M ~ s/(64L), s -> oo first: HOLDS as an implication given CR62 (1) and ET54.
- (7): 3aB J <= D_B/s^3 <= 3aB J + C e^{-24aB}(beta^-2 + e^{-cs}) is the identity (1) split at noise
  time aB plus (3). HOLDS given (3).
- Open step (the return's own): limsup_s J_{s,B} <= exp(-(gamma_beta - o(1)) B) along unbounded even B
  with liminf m_beta gamma_beta > 0 on a matched calibration. By (7) this is, up to the e^{-24aB} tail,
  exactly exponential decay in B of the thermodynamic doubled-period defect density
  lim_s D_B/s^3 with a rate that is positive in physical units. Free fields: massless D_B/s^3 ~ B^-3
  (fails); massive ~ e^{-gB} (passes). Same separation as the gap.

### W6. CI62 (circle62.md)
- (1) L(0) = D_KL(U_0||P_0) = D_B (cyclic invariance of U_0 makes the four expected log kernels
  cancel; ||T|| cancels): HOLDS. -L'(t) = 4N j(t): de Bruijn identity for a common heat flow, scores
  of row zero are posterior mean forces; the reflection (0<->1, 2<->3) and the rotation by two rows act
  transitively on rows and preserve U and P: HOLDS.
- (2) j(t) <= C beta (1 + log beta): |L_e|^2 <= 12 beta^2 sum_{p ni e} H_p (|grad <z,m>|^2 <= 2(1-<z,m>)),
  faces counted <= 4 times, so the tilt is (beta/12) sum H_p; entropy duality with the chain-rule cost
  L(t) <= D_B <= C N (1 + log beta). HOLDS given the imported subset estimate. Large-noise bound: as FR62
  (3), not rechecked.
- (3) is (1) split at aB. HOLDS given (2). Open step is the same as FR62's.

### W7. MA62 (match62.md)
- (1) pi_T(A) >= pi_T(A_*) >= e^{-Delta(T)} (P_4/P_2)^216, Delta(T) = log Z_T - |T| p_oo: argued by
  reflected Cauchy along the first axis, two "turns" using the diagonal swap S (needs MA54's swap
  positivity), and a torus comparison. Not rechecked line by line.
- (5) P_4/P_2 >= 1 - 6(1-r): I rechecked (spectral Jensen at gap 8w with padding at eigenvalue 0 gives
  P(1,4) >= p r^4; union bound over three failures; 1 - r^4 <= 4(1-r)). HOLDS.
- (6) Delta((6w)^4) <= log 2 - delta implies 1 - r >= h_delta = (1-e^{-delta/216})/6 for p <= 1/2:
  rechecked from (2) applied to A and its complement (equal absolute mismatch). HOLDS given (1)-(2).
  Then a contraction factor b_delta < 1 of centered reflected pairings, and a simple vacuum on the
  matched completion if the premise holds at an unbounded list of fixed physical widths. A criterion
  for simplicity only; MA63 now supersedes it on the six-swap laws (the return says so).
- §4 bounded calibration: at l_0 of order beta^(1/5) lattice spacings (power of beta), on imported
  packet inputs (MA53 §3, CR60 §1). Not the physical scale.

### W8. OA62 (outside62.md)
- Subset (Moebius) expansion D(F) = sum_{A subseteq F} d(A) of the same D_B: exact, HOLDS by inversion.
- (2)/(6)/(7)/(8): for winding tube shells of cross-section H with beta >= H^4 (so H <= beta^(1/4)),
  n, B >= 12H, the grouped sums over specific fillings are bounded by Bn^3 H^{-(4 sqrt2 - 1 + o(1))N}
  and, summed over all H and odd windings, by 2J^5 exp[-2 * 24^(7/8) J^(1/8)], J = n + B; rectangular
  caps cannot do this ((3)). Argued via an exact Bessel-character transfer (5) and a Gaussian operator
  model; threshold H_* not effective. Not rechecked line by line.
- Scope: one class of supports of the expansion of D_B at weak coupling with tube widths at most
  beta^(1/4) spacings; the remainder W "on the remaining supports" has no bound (outside62.md §6:
  "It gives no upper on W"). No estimate on D_B, G_B, Phi_2 or the excited trace follows.

### W9. TT62 (tensor62.md) and PE62 (period62.md)
- TT62 (3): given vanishing returns (1), G(u) <= S^{delta+o(1)} at 2u/m ~ C_* log S, B^2 G(v_D) = o(mS)
  and delta + 2 kappa < 3, the band [0, (3-delta-2 kappa)/C_*) carries no weight in the limit. Same
  architecture as CR62 (1) (grid, Pinsker, PE55 information bound), with a block prediction l_i
  controlled by an analytic-continuation polynomial (6)-(7). Not rechecked line by line beyond the
  shared CR62 core. A consumer with an open heat input.
- TT62 (11): G(v) <= -log[1-(1-a_0)^{2v-1}], a_0 = e^{-12 beta s^3}. A true but trivial finite-volume
  (Doeblin type) bound, useful only at periods v >> e^{12 beta s^3}. The note says so.
- PE62 (1): F/6 <= G <= 8F + CN[u^4(beta^-2 + e^{-cn}) + (beta/S)^2], F an information functional of
  a Brownian observation of the half-period row. Argued; a two-sided reformulation of G. (2) is a
  restatement. The return labels its required "middle estimate" open.

### W10. Further notes read for the verdict
- OA60 §1 (outside60.md lines 1-39): statement (1) at 0 <= beta <= 0.72, even n, B >= 64, exponent
  beta ReTr(U_p)/2, i.e. the team's normalization (the brief's weight exp(-beta(1 - Re tr U_p/2))).
  OD57 line 7 says this beta is the beta_W of Bhattacharjee-Bhattacharya-Lockwood-Romanov.
- TT61 §5 (tensor61.md lines 197-215): (9) at beta >= 2, arbitrary fixed n, u >= 4; constants
  e^{CN}, e^{-CV_0}.
- CR59 §2 (critic59.md lines 36-50): (1), (3), (3a). I checked (3): with likelihood ratios in
  [a, b], b/a <= e^Delta, total variation is at most (1-a)(b-1)/(b-a), maximal at a = 1/b, giving
  (b-1)/(b+1) = tanh(log b / 2) <= tanh(Delta/4); oscillation of an eigenfunction contracts by this
  factor, so ||R^d restricted to the complement|| <= tanh(Delta/4). HOLDS (Birkhoff-Hopf type bound).
- MA61 header and (1)-(9) tags, PE61 (5), CR60 (1)-(2), MA59 (1)-(4), SW58 (1)-(5) tags read for
  scope only.
- ET54 (tail54.md, read in full): (1) tail = invariant = Fix(U_i^k) on every translation-invariant
  Wilson DLR law at fixed beta, via CU52 axial positivity on two-layer joinings. Not rechecked.
- SA outline (~/ym4d-lead/sa/YM4_sketch_500.tex, Sussman and Alpoge, commit 31a47c543775), lines
  3195-3254 read: Theorem "Uniform plateau bound" (thm:lattice-plateau, PL3).
- Lane: library/ph1.md (PH1) and library/lg1.md (LG1, Theorem 13 clause 5) headers and statements;
  gates/ph1-gate.md verdict; FINISH row 279. Row 2459 solution.md (721)-(722) and (750) re-read.
  library/cmtew-crux-fable-5-2.md (1.1)-(1.4). Outside-port RESULT lines (and -check, -check2).
- Guide scripts (floating point, not proof steps), in ~/ym4d-lead/check-2487/scratch/:
  ma63_ineq5.py (MA63 (5) on a grid: max ratio 0.749 <= 1; lambda_max = 2 - sqrt3; C = 39921.2);
  oa60_scale.py (first even D with 16*0.0142*D*(2D)^3*e^{-0.002 D} <= 1/100 is D = 22658).
- Lean: the return names no Lean file for its own claims (the only .lean links, in PE60-PE62, point
  to the separate arithmetic projects of others). Nothing to replay; no Lean run made.

## 1. Faithfulness (step 1)

CHECKED. Each headline sentence of gap.md matches its note at the scope given in W2-W10. Precisions:
- Nothing in the return carries the label PROVED. Every item is "argued" (same-family, self-checks
  only) or "open". Below, "claim" means a numbered statement with a written proof in a note.
- No item concerns the October, SA or November family, a coupling path, Phi_2, E(r), h(D), N(r),
  theta^neu, zbar or (2567). Every edge in CR62, FR62 and AR60 is a lattice edge at one fixed
  coupling (m = 1), on a translation-ergodic volume-first law (side to infinity first), on the
  centered local gauge-invariant completion. The "physical" versions (CR62 (6), AR60) need the extra
  refining hypotheses and a matched calibration that the return does not supply.
- MA63 holds on one law per cutoff. Its existence (all six diagonal swap positivities) is imported
  from MA54; the return itself asks for an audit (gap.md lines 33, 79). Its conclusion is simplicity
  of the time-zero eigenspace on the specified completion, not a gap; the note says the free massless
  pole satisfies it.
- FR62 (2)-(3): "exponential" is in the artificial noise time t, not in the period B (gap.md line 12
  says so).
- OA60: beta is in the team's normalization; range 0 <= beta <= 0.72; uniform in even n, B >= 64.
- TT61 (9): "order beta^{3/2} log beta" holds at fixed side and period only; the factors e^{CN} and
  e^{-CV_0} are exponential in the volume.
I found no headline that states more than its note.

## 2. Verdict table (steps 2 and 3)

Labels in the verdict column: CHECKED = I redid the lines; NOT RECHECKED = scope reported, proof not
redone. "Given X" = the step holds if the named import holds; the import was not rechecked unless the
row says so.

| # | Claim (return label: argued) | Scope | Scale reached | Verdict | First failing line, correction, note |
|---|---|---|---|---|---|
| 1 | MA63 (1): stride-w spectral density of a centered reading <= C b^2 / max_j sin^2(q_j/2), C = 16*48*(2+sqrt3)^3 | one jointly ergodic infinite-volume Wilson law per cutoff with axial and six diagonal swap positivities; any fixed 0 < beta < oo; centered local gauge-invariant F, raw norm b, width w | all beta and cutoffs, infinite volume; holds for the free massless field and Maxwell, so it is no excited-trace estimate | HOLDS given MA53 (2), MA54, CU52 (CHECKED) | none; minor: the local uniform convergence of the Poisson smoothing holds without (3), which the note cites |
| 2 | MA63 (2): ||1_[0,h](e)[F]||^2 <= C b^2 min(1,(wh)^2); <[F],R^n[F]> <= C b^2 (1+n/w)^{-2} | same | same | HOLDS given the same (CHECKED) | none |
| 3 | MA63 (7): <v,e^{-TH}v> <= C b^2 (1+T/W)^{-2} on any refinement limit; simple time-zero eigenspace | ultralimit of the laws above; families of bounded raw norm, fixed physical support, positive time buffer | uniform in the cutoff; nontrivial calibration only at c beta^{1/4}/log(2+beta) <= m <= C(1+beta) spacings per unit (a power of beta) | HOLDS on the stated completion (CHECKED) | no identification of the limit fields; no gap |
| 4 | MA53 (2) (import): |sin(p/2)| <= sinh(E/2) | laws with diagonal reflection positivity | all beta | HOLDS given diagonal positivity (CHECKED) | none |
| 5 | MA54 (import): at each beta a translation-invariant Wilson law with all six diagonal positivities; ergodic components keep them | each fixed beta | - | NOT RECHECKED (component step CHECKED in W3) | the lane's LG1 clause 5 states more (section 4, N1) |
| 6 | CR62 (1): ||1_[0,E](H)[F]|| <= a_L(F) + (58 B^2 e^{2uE/m} G/M^3)^{1/4} | fixed beta; translation-invariant DLR law with axial positivity; real centered gauge-invariant F, ||F||_2 <= 1, |F| <= B; G on a separate periodic cube s^3, all sectors | any s; a consumer, not an estimate | HOLDS as an implication given PE55 (1)-(2) (CHECKED; PE55 (6) CHECKED) | none |
| 7 | CR62 (2): G <= S^{delta+o(1)} at 2u/m ~ C_* log S on an unbounded sequence, delta < 3 => lattice edge >= (3-delta)/C_* and simple vacuum | fixed beta; jointly ergodic volume-first law; centered local completion | input needed on all large S at period C_* log S | HOLDS as an implication given (1) and ET54 (1) (CHECKED) | ET54 (1) not rechecked |
| 8 | CR62 (3), (6): refining version with explicit exterior estimate | growing coupling; auxiliary side S of order exp(exp(O(m))) | consumer | NOT RECHECKED | - |
| 9 | FR62: G_B <= D_B <= 2 G_B, D_B = 2 G_B - G_{2B} | periodic s^3 x B, full transfer, all sectors | - | HOLDS (CHECKED) | D_B is the team's h(D) at s = 2D, B = D |
| 10 | FR62 (1): D_B = N int_0^oo d(t) dt, N = 3 s^3 | every beta > 0, s, B | exact identity | HOLDS (CHECKED) | none |
| 11 | FR62 (2): d(t) <= 3/(t + 1/(12 beta)) | every beta > 0 | - | HOLDS (CHECKED; -18 beta N, Bochner with Ric(S^3) = 2, comparison ODE rederived) | none |
| 12 | FR62 (3): d(t) <= C e^{-24t}(beta^{-2} + e^{-cs}) at large t, beta >= 2 | beta >= 2 | - | NOT RECHECKED (plausible) | rests on the RC55 section 3 / TT61 section 5 subset estimate |
| 13 | Consequence of (1)-(3): D_B/s^3 <= C(1 + log beta) uniformly in s, B | beta >= 2 | every side; size of order log beta; no decay in B; never reaches h(D) <= 1/100 | HOLDS given (3) (ARGUED by me from (1)-(3)) | weaker in beta than TT61 (9)'s upper, if that holds |
| 14 | FR62 (5)-(6): lattice edge >= g_beta = limsup_B -log h_beta(B)/B, h_beta(B) = limsup_s D_B/s^3 | fixed beta; jointly ergodic volume-first law with ET54 | consumer | HOLDS as an implication given CR62 (1), ET54 (1) (CHECKED: (6) is CR62 (1) at u = B/2, m = 1, with D_B >= G_B) | none |
| 15 | FR62 (7): 3aBJ <= D_B/s^3 <= 3aBJ + C e^{-24aB}(beta^{-2} + e^{-cs}) | beta >= 2 | - | HOLDS given (3) (CHECKED) | none |
| 16 | CI62 (1): L(0) = D_B and -L'(t) = 4N j(t) | doubled Wilson circle, four-row display | exact identity | HOLDS (CHECKED) | none |
| 17 | CI62 (2): j(t) <= C beta (1 + log beta) | beta >= 2 | - | HOLDS given the imported subset estimate (CHECKED) | large-noise part as row 12 |
| 18 | CI62 (3): split of (1) at noise time aB | beta >= 2 | - | HOLDS given (2) (CHECKED) | open step = FR62 (7)'s |
| 19 | MA62 (1): pi_T(A) >= e^{-Delta(T)} (P_4/P_2)^{216} | six-swap law, torus T | - | NOT RECHECKED | uses MA54 swap positivity |
| 20 | MA62 (5): P_4/P_2 >= 1 - 6(1-r) | - | - | HOLDS (CHECKED) | none |
| 21 | MA62 (6): Delta((6w)^4) <= log 2 - delta => 1-r >= (1 - e^{-delta/216})/6; simple vacuum if this holds at unbounded fixed physical widths | six-swap law | calibration at about beta^{1/5} spacings | HOLDS given (1)-(2) (CHECKED) | premise open; simplicity only; superseded by MA63 |
| 22 | OA62: subset (Moebius) expansion of D_B | - | exact | HOLDS (CHECKED) | - |
| 23 | OA62 (2), (6)-(8): grouped winding tube shells <= 2 J^5 exp[-2*24^{7/8} J^{1/8}], J = n + B | beta >= H^4 (cross-section H <= beta^{1/4}), n, B >= 12H | one class of supports; the remainder W has no bound | NOT RECHECKED | no bound on D_B follows (outside62.md section 6) |
| 24 | TT62 (3): no weight in [0,(3-delta-2 kappa)/C_*) in the limit | fixed beta; vanishing returns and heat inputs | consumer | NOT RECHECKED beyond the shared CR62 core | heat input open |
| 25 | TT62 (11): G(v) <= -log[1 - (1-a_0)^{2v-1}], a_0 = e^{-12 beta s^3} | finite s | useful only at v >> e^{12 beta s^3} | NOT RECHECKED (Doeblin-size bound) | - |
| 26 | PE62 (1): F/6 <= G <= 8F + CN[u^4(beta^{-2} + e^{-cn}) + (beta/S)^2] | - | reformulation | NOT RECHECKED | middle estimate open (return) |
| 27 | AR60 (1): edge criterion with sqrt(A + 116 B^2 G/M) | growing crossing / fixed beta | consumer | HOLDS given PE55 (CHECKED: B E l_i^2 = E[F_i l_i] <= sqrt(A E l_i^2) by spatial reflection Cauchy) | superseded by CR62 (1) |
| 28 | AR60 (2): B^2 G = o(S/log S) allows delta = 1 | - | consumer | NOT RECHECKED | superseded by CR62 (2) |
| 29 | OA60 (1): 0 <= G_B <= D_B <= 16*0.0142*B n^3 e^{-0.002 B}; lattice gap >= 0.002 | 0 <= beta <= 0.72; even n, B >= 64; all sectors | every side, strong coupling only; gives h(D) <= 1/100 only for D >= 22658 (guide computation) | NOT RECHECKED (walk counts N_k, H_k, S_k not rebuilt) | below 0.816009490 |
| 30 | TT61 (9): e^{-CV_0} beta^{3/2} log beta <= Tr R^u <= e^{CN} beta^{3/2} log beta | beta >= 2; fixed n, u >= 4 | fixed volume only | NOT RECHECKED | - |
| 31 | CR59 (3): ||R^d on the complement|| <= tanh(Delta/4) | finite spatial torus, beta >= 2 | fixed side | HOLDS (CHECKED, W10) | - |
| 32 | CR59 (1), (3a): Delta <= C n^3(beta^{1/4} + beta/min(n,d)^3); Delta >= c beta n^3/d^3 - C n^3[d + log(2+beta)] | beta >= 2, n >= 4 | with (3), a gap of order e^{-Delta/2}/d, exponentially small in n^3 beta^{1/4} | NOT RECHECKED | - |
| 33 | SW58 (1): pinned-interior likelihood ratio <= e^{C(beta + m^3 beta^{1/4})} | CHM58 inputs | useful only while m^3 beta^{1/4} = o(log S) | NOT RECHECKED | - |
| 34 | CR60 (1): annulus exchange acceptance (p^ann)^{1/k} -> 1 | fixed-list DLR packet premise | negative finding about one test | NOT RECHECKED | - |
| 35 | MA59, MA60, MA61 (1)/(3), PE60 (5), PE61 (5), TT60, CR61, OA61 | as in the notes | criteria, reformulations or negative findings | NOT RECHECKED | each leaves an open input (gap.md lines 57-75) |

## 3. Scale (step 3)

ARGUED from the table.
- Uniform statements (rows 1-3, 10-11, 13, 16-17) hold at every side and cutoff, but each also holds
  for a gapless theory: MA63 for the free massless field and Maxwell (the authors' control); the
  bound of row 13 for the free massless field, whose D_B/s^3 is of order B^{-3}. They tell gapped
  from gapless at no scale.
- Decaying estimates: OA60 (1) only at 0 <= beta <= 0.72, at every side (rate 0.002 per spacing;
  the one-torus threshold 1/100 only at D >= 22658 spacings). OA62 (8): partial sums, tubes of width
  at most beta^{1/4} spacings. CR59 (3): a fixed spatial side; the gap is exponentially small in
  n^3 beta^{1/4}. TT61 (9): fixed side and period. SW58 (1): physical units of m spacings with
  m^3 beta^{1/4} = o(log S).
- Calibrations: MA63 section 4 (from MA53 section 3) at c beta^{1/4}/log(2+beta) <= m <= C(1+beta)
  spacings per physical unit, and MA62 section 4 at about beta^{1/5} spacings: boxes of a power of
  beta spacings. The return states that at logarithmic running it has no nontriviality result
  (match54.md near line 155).
- No claim reaches the physical scale exp(3 pi^2 beta/11) spacings with a bound that separates a
  gapped from a gapless theory.

## 4. Novelty and strength (step 4)

Classes: (a) proved and new; (b) reduction with an open new input; (c) equivalent to a form, a
neutral excited trace, a twist free energy or another open statement. "Proved" below means it HOLDS in
my check at the stated scope; the return's label stays "argued". Any verdict here that would deny
credit or park a route needs the two other-provider highest-effort checks of rule 14 (b) first; this
check is one check by one provider (Anthropic).

N1. MA63 (rows 1-3), with MA53 (2) and MA54. Not new as a result; derivation differs.
- CITED (read): Sussman and Alpoge, YM4_sketch_500.tex, commit 31a47c543775 (read by the lane on
  2026-11-04, row 244), Theorem "Uniform plateau bound" (thm:lattice-plateau, (PL3), lines
  3238-3254): for every translation-invariant law reflection positive at all coordinate mirrors and
  all diagonal mirrors x_mu +- x_lambda = c ("sixteen families"), |nu(A-bar tau_y B) - Pl(A,B)| <=
  C[(r/n)^2 + (r/n)^3] N(A)^{1/2} N(B)^{1/2}, C independent of the measure, the support and any
  coupling. The same chapter has the lattice cone (PL5, cosh E + cos eta >= 2, lines 3311-3318),
  a bounded momentum density from a positive time filter (line 3478) and the identification of the
  zero-energy plateau with the invariant field (line 3429). Its all-mirror theorem
  (thm:amrp-all-periodic, lines 2749-2763) puts every periodic positive-coupling Wilson DLR state in
  that class.
- On file: the lane ported these as LG1 (library/lg1.md, Theorem 13 clause 5: every
  translation-invariant Wilson DLR state is invariant and RP at all coordinate site, coordinate bond
  and diagonal mirrors) and PH1 (library/ph1.md: lattice plateau law, ergodic decomposition,
  inverse-square clustering, vacuum), frozen in FINISH row 279, each checked line by line by Claude
  (gates/lg1-gate.md, gates/ph1-gate.md).
- Comparison (CHECKED by reading both): on an ergodic law the plateau of centered readings is zero,
  and N(A) <= ||A||_2^2, so (PL3) in the time direction is MA63 (2)'s inverse-square decay; MA63 (2)'s
  band bound follows from that decay by a Laplace-transform step. MA63 (1) is a spectral density form
  of the same statement. MA53 (2) is (PL5). MA54 (one law per beta) is weaker than LG1 clause 5
  (every translation-invariant law), which would also discharge the return's open audit of MA54 if
  LG1 is accepted. The return's route differs: stride-w Fourier density by parity splitting, Poisson
  smoothing and the cone, versus a positive time filter and a polynomial-measure lemma. The return
  does not cite the SA outline; its literature screen (match54.md line 156) names Biskup-Kotecky and
  Fialho only.
- Strength: no input toward the gap; it holds for gapless theories (row 1).

N2. CR62 (1)-(2) and AR60 (rows 6-7, 27-28): (b) with the open input of class (c).
- The input (fixed beta: G <= S^{delta+o(1)}, delta < 3, at period C_* log S, volume first) fails for
  the free massless field and Maxwell (G of order (S/log S)^3, so delta = 3) and holds for a massive
  free field of mass g with delta = 3 - g C_* (the authors state both; I agree). The implication's
  rate (3-delta)/C_* then equals g: the criterion is sharp. ARGUED: at fixed coupling the input says
  that the thermal pressure density at period 2u decays like e^{-2u g}, which is the decay of the
  team's excited trace (thermodynamic form, logarithmic period). It is not weaker than the gap.
- Not shown equivalent or comparable to E(r), N(r), the two numbers or (2567) verbatim: those are
  estimates at one physical size uniformly in the cutoff on a family; this is a fixed-coupling
  thermodynamic statement. To serve a family it is needed with liminf m(3-delta_beta)/C_beta > 0
  along the family's couplings (gap.md line 53), which is a physical-scale excited-trace estimate.
- Same kind as the outside one-bound criteria that outside-port-2026-12-12 found equivalent to the
  seed up to side factors (BBLR v4, Rayn-McLean), but in thermodynamic form at logarithmic period.
- Repeats in kind: row 2459 (two-slab astra63 run, 2026-12-13 to 12-16) (721) J_eta(j) <= a(2j)
  bounds the mutual information rate of two time slices by the thermal pressure term, like CR62's
  core I(X;Y) <= 29 G (PE55 (6)). Derivations differ: entropy rates in infinite volume versus a
  finite-volume Jensen bound.
- AR60 is superseded by CR62 (2) (delta < 1, rate 3(1-delta)/C_*, then delta < 3).

N3. FR62 (1)-(2) and CI62 (1)-(2) (rows 9-11, 13, 16-17): (a) as tools; no progress on a form.
- FR62 (1) (de Bruijn-type dissipation identity for D_B under heat flow on (S^3)^N) and CI62 (1)
  HOLD and I found no copy on file (lane greps for "de Bruijn", "Bhattacharyya", "affinity" show
  other uses). The zero-noise end A(0) = e^{-D_B} is on file in substance: D_B = -log purity of
  T^B/Tr T^B, purity as an expected squared Hellinger affinity (library/cmtew-crux-fable-5-2.md
  (1.1), (1.4); row 2325 (A)).
- FR62 (2) HOLDS and is new as far as I found, but with (3) it gives only D_B/s^3 <= C(1+log beta):
  no decay in B, and it holds for gapless theories. It moves no form.

N4. FR62 (5)-(7), CI62 (3) (rows 14-15, 18): (b) whose open input is (c).
- Repeats in kind row 2459's (750) (ym4d-two-slab-astra63/solution.md line 13245, labelled PROVED
  by that run; I found no check of it in FINISH): for a state attaining (722),
  ||K(I-Pi)|| <= e^{-gamma_*}, gamma_* = -liminf_j j^{-1} log[a(j) - a_inf], a(n) the thermal
  pressure term of (721), that is lim_s G_n/s^3. ARGUED: h_beta(B) = 2a(B) - a(2B) when the limits
  exist; if a_inf = 0 then a(B) <= h_beta(B) <= 2a(B) and g_beta = gamma_*; if a_inf > 0 then
  g_beta = 0. So gamma_* >= g_beta always. FR62 (6) covers every jointly ergodic volume-first law
  under ET54; (750) covers states attaining (722). Derivations differ (CR62's information bound
  versus an entropy estimate on exterior-dependent tests).
- The open input (exponential decay in B of lim_s D_B/s^3 at a rate positive in physical units) is
  the thermodynamic form (side to infinity first) of the team's one-torus quantity h(D) (row 2431),
  which is D_B at s = 2D, B = D. Free fields: massless fails (D_B/s^3 of order B^{-3}), massive passes.
  ARGUED relation: a version uniform in s would give h(D) <= C(2D)^3 e^{-gamma D} <= 1/100 at D of order gamma^{-1} log(C/gamma); the
  limsup-in-s version does not give it directly; no converse is shown. Class (c):
  of gap strength on its scope, not strictly weaker than any form.

N5. MA62 (rows 19-21): (b); the premise (pressure margin below log 2 at unbounded fixed physical
widths) is open; the conclusion (simplicity) is already given by MA63 and by PH1. No gap content.

N6. OA62 (rows 22-23): partial bounds on one class of terms of the expansion of D_B; the rest has no
bound. Not compared further with the lane; no consumer.

N7. TT62, PE62 (rows 24-26): TT62 (3) is a consumer of the CR62 type with the same open heat input
(class (c)); PE62 (1) is a two-sided reformulation of G; its middle estimate is open.

N8. OA60 (1) (row 29): a strong-coupling lattice gap. Not band progress. Its range 0.72 exceeds the
outside range recorded by outside-port-2026-12-12 (at most 0.3626 in the team's beta, BBLR v4, whose
straight-line prescription OA60 uses and credits) but lies inside the lane's full Kotecky-Preiss
region |beta| <= 0.816009490. Not rechecked; at most (a) as a new derivation inside the strong end.

N9. TT61 (9) (row 30): fixed-volume weak-box size of the heat trace with the SU(2) power
beta^{3/2} log beta (four holonomies with commutator penalties). Not rechecked. Weak-box bounds are
on file in kind (outside-port: BBLR's weak-box bound and S2/S3/S4; the brief: weak small-box lower
bounds are expected and are not counterexamples to E(r)). No consumer.

N10. CR59 (1)-(3), SW58, CR60, MA59, MA60, MA61, PE60, PE61, TT60, CR61, OA61 (rows 31-35):
finite-volume contraction bounds (CR59 (3) is the Birkhoff-Hopf contraction), criteria with open
inputs, or negative findings about specific tests. None is an input toward a form.

Summary of strength: no new input in the return is both proved and on the path to a form, and no
check here shows a new input strictly weaker than E(r), (2567) or the gap: the open inputs (CR62 (2)'s
heat upper, FR62 (7)'s decay in B) fail for the massless free field and pass for massive fields,
like the gap itself. (Rule 14 (b): this is one check by one provider.)

## 5. Band statement (step 5)

- The only decaying estimate at a named coupling is OA60 (1), at 0 <= beta <= 0.72: strictly below
  0.816009490 in the same normalization. Not in the band.
- Statements valid at band couplings exist: FR62 (1)-(2) at every beta > 0 (both HOLD), CI62 (2) at
  beta >= 2 (HOLDS given its import), and, not rechecked, FR62 (3), TT61 (9), CR59 (1)/(3a) at
  beta >= 2 and OA62 (8) at beta >= H^4. None tells SU(2) apart from a listed theory, and none has a
  consumer: FR62 (2) and CI62 (2) do not decay in B and also hold for gapless theories; TT61 (9) and
  CR59 are fixed-volume bounds with constants exponential in the volume; OA62 (8) leaves the other
  supports without a bound.
- Nothing is proved at the physical scale. The strong endpoint 0.816009490 does not move.

## 6. Selectivity (step 6)

The return claims no step that separates SU(2) from weak compact U(1), weak 5D SU(2), finite
subgroups (rows 780, 783, 843), the coexistence twins (rows 1948/1953), a thin slab or a decoupled
spectator, and I found none. ARGUED:
- MA63, CR62 (1), FR62 (1)-(2), CI62 use positive transfer, axial and diagonal reflection, the heat
  flow on S^3 (Ric = 2) and the Wilson force. Each step holds verbatim for weak 5D SU(2) and for thin
  slabs; MA63 also holds for the free massless field and Maxwell. FR62 (2)'s Bochner step uses
  Ric >= 0 in its comparison and its conclusion is not decay, so it separates nothing.
- TT61 (9)'s power beta^{3/2} log beta uses SU(2) commutators of four holonomies; for compact U(1)
  the holonomies commute and the power differs. This is a fixed-volume difference with no consumer.
- OA60 and OA62 use SU(2) characters (U_m, Bessel coefficients). OA60 sits at strong coupling, where
  compact U(1) and the finite subgroups also have a gap; nothing is separated there.
- The separating burden sits in the open inputs (CR62 (2)'s heat upper; FR62 (7)'s decay in B). They
  fail for Maxwell, weak compact U(1), the free massless field and a per-site massless or static
  spectator (G of order S^3); they are expected to fail for weak 5D SU(2) (deconfined, heuristic);
  massive fields pass. A decoupled static two-state factor per torus changes G by O(1) and does not
  affect G <= S^delta. Finite subgroups at weak coupling (ordered, gapped) would pass a gap criterion;
  that is consistent, as these are gap criteria, not confinement criteria. For the coexistence twins:
  MA63, CR62 (2) and FR62 (6) are stated per jointly ergodic law, so they act per pure phase and say
  nothing about the number of phases; the twins' Phi_2 > 1/100 does not contradict them.

## 7. Consumer (step 7)

- CR62 (2) and FR62 (6): (heat upper, or decay of the thermodynamic doubled-period defect) at one
  fixed beta on a jointly ergodic volume-first law => lattice edge >= (3-delta)/C_*, or >= g_beta, on
  the centered local gauge-invariant completion, with a simple vacuum there. Family: none named; no
  coupling path. Phase: the selected ergodic law. Field domain: bounded buffered local readings.
  Imports: PE55 (1)-(2), ET54 (1), and for simplicity MA63's MA54 law (or the lane's LG1).
- MA63 (7): simple vacuum on the specified normalized buffered completion; no gap.
- To reach the conclusion of row 2245 (October: simple vacuum and spectrum in {0} u
  [log(10/7)/(2r), oo) on all registered fields), row 2281 (one gapped October phase), row 2344 (SA
  kernel consumer: gap of the selected scalar) or row 2468 (November: gapped Wightman theory under
  H1-H5), the return still needs, ARGUED: (i) its input on the family's own couplings with a rate
  positive in physical units (liminf m_beta g_beta > 0, or liminf m(3-delta_beta)/C_beta > 0), which is
  a physical-scale excited-trace estimate; (ii) a nontrivial matched construction identified with
  that family's limit (the return's calibrations live at power-of-beta scales; at logarithmic running
  it has no nontriviality result); (iii) identification of the fields and totality on the family's
  theory; (iv) the imports above. Row 2459's (750) gives the same kind of consumer with a rate
  gamma_* >= g_beta on maximizing states.

## 8. First unproved step

Stated exactly (the return's own, gap.md line 45, which I confirm is the first missing step on its
route): for some fixed a > 0, limsup_{s->oo} J_{s,B} <= e^{-(gamma_beta - o(1)) B} along unbounded
even periods B at each coupling, with liminf m_beta gamma_beta > 0 on a nontrivial total matched
calibration, where J_{s,B} is the noise-time average in FR62 (7). By FR62 (7) this is, up to the
e^{-24aB} tail, exponential decay in B of the thermodynamic doubled-period defect lim_s D_B/s^3 with a
rate positive in physical units. Equivalently for the consumer, by CR62 (2): G <= S^{delta+o(1)},
delta < 3, at period C_* log S with liminf m(3-delta)/C_* > 0.
It is not one of the team's forms verbatim. It is the thermodynamic (side first) form of the
one-torus quantity h(D) (row 2431) at aspect s >> B, i.e. of the excited trace at logarithmic period,
and it is of gap strength: the free massless field fails it, massive fields pass. Uniformity in s
would give h(D) <= C(2D)^3 e^{-gamma D} <= 1/100 at D of order gamma^{-1} log(C/gamma); no converse is shown. (ARGUED.)

## 9. Row 2479's verdicts on TR42/RF42 (read only after sections 1-8 were written)

Read: LANE/library/check-astra-thread-tr42-fable.md (row 2479, Claude Fable 5.2), its RESULT line and
section 4. I did not redo its check. Do the newer items change its verdicts? ARGUED, item by item:
- Task 1 (TR42 (1)-(7), ET41 (3), BF42/QB42/RF42 (1)-(5) HOLD): unchanged. AR60 builds on TR42 (2)-(3)
  (array60.md line 7) and CR62 builds on AR60; my rechecks of AR60 (1) and CR62 (1) agree with them.
- The criterion: TR42 needs delta < 1 on a matched family at finite cutoff; CR62 (2) allows any
  delta < 3, at one fixed coupling on a jointly ergodic volume-first law, with lattice edge
  (3-delta)/C_*. This widens the exponent but changes the order of limits (side first, fixed
  coupling). Row 2479's Lemma S and Lemma X (S1a, (2567), (65*) imply (H-TR42)) concern the matched
  family's order; they do not transfer to CR62's input without a check.
- Strict weakening NOT ESTABLISHED (row 2479): unchanged. The newer inputs are still failed by the
  free massless field (delta = 3) and passed by massive fields; no newer item proves a converse or a
  separating member.
- Consumer not new in kind (row 2479: build.md Theorem 243 with (603)): unchanged. CR62 (2) and
  FR62 (6) are consumers of the same kind; FR62 (6) also repeats in kind row 2459's (750).
- Task 3 negative (the MC35 first crossing has beta_m >= c m, off the asymptotic-freedom trajectory):
  unchanged. The newer calibrations (MA63/MA53 section 4: c beta^{1/4}/log(2+beta) <= m <= C(1+beta);
  MA62 section 4: about beta^{1/5}) are still power-of-beta scales, and the return states that it has
  no nontriviality result at logarithmic running.
- October transport GAP and first unproved step (O1): unchanged; no newer item addresses October.
- First unproved step: unchanged in kind. (H-TR42) on the matched SU(2) family is replaced in the
  newer items by FR62 (7) or CR62 (2)'s heat upper with a physical rate on a matched calibration:
  still a heat (excited-trace) upper at logarithmic period, not proved by any newer item.
- One addition: MA63 gives vacuum simplicity on six-swap laws without a separate input, which CR62's
  simplicity clause asked for (gap.md line 16); this does not touch any row 2479 verdict, and the
  lane already has it as PH1 (section 4, N1).

RESULT: One check by one provider (Claude Opus 5.5), not the rule 14 (b) pair; the return labels nothing PROVED and names no Lean file (none replayed). CHECKED line by line, these HOLD at their stated scope: MA63 (1), (2), (7) given MA53 (2) (rechecked), MA54 and CU52 — inverse-square decay and a simple vacuum on one jointly ergodic six-swap Wilson law, at every beta and cutoff, uniformly, but also true for the free massless field and Maxwell, so no gap; CR62 (1) and FR62 (5)-(6) as implications given PE55 (1)-(2) and ET54 (1), and CR62 (2) — at one fixed coupling, a heat upper G <= S^{delta+o(1)}, delta < 3, at period C_* log S, or exponential decay in B of lim_s D_B/s^3, gives a lattice edge (3-delta)/C_* or g_beta on the centred local completion; the exact identities FR62 (1) and CI62 (1); FR62 (2) (every beta > 0) and CI62 (2), which give only D_B/s^3 <= C(1 + log beta) with no decay in B; MA62 (5), MA62 (6) given (1)-(2), AR60 (1) given PE55, CR59 (3). Not rechecked: FR62 (3), CR62 (3)/(6), OA62 (2)-(8), OA60 (1), TT61 (9), TT62, PE62, CR59 (1)/(3a), SW58 and the round 59-61 criteria. Scale: no claim reaches the physical scale exp(3 pi^2 beta/11) with a bound that separates gapped from gapless; the calibrations sit at power-of-beta spacings; the only decaying estimate, OA60 (1), holds for 0 <= beta <= 0.72 (the one-torus threshold 1/100 from it only at D >= 22658). Progress: none — MA63 with MA53 (2) and MA54 repeats Sussman-Alpoge's plateau theorem (PL3), cone (PL5) and all-mirror theorem (YM4_sketch_500.tex at 31a47c543775), on file as the lane's PH1 and LG1 (row 279), by a different derivation; FR62 (5)-(6) repeats in kind row 2459's (750), whose rate gamma_* >= g_beta (ARGUED); FR62 (1)-(2) are new tools that move no form; the open inputs fail for the free massless field and pass for massive fields, so no new input is checked strictly weaker than E(r), (2567) or the gap (rule 14 (b) two-provider checks are required before any of this is used to deny credit or park a route). Band: no statement proved strictly between 0.816009490 and weak control tells SU(2) apart from a listed theory or has a consumer (FR62 (1)-(2) and CI62 (1)-(2) hold at band couplings but separate nothing); OA60 lies below 0.816009490; nothing at the physical scale; endpoints unchanged. Row 2479's TR42/RF42 verdicts are unchanged (CR62 widens the exponent to delta < 3 in a different order of limits; the consumers are still not new in kind; the calibrations are still off asymptotic freedom). First unproved step: FR62 (7) — for some fixed a > 0, limsup_s J_{s,B} <= e^{-(gamma_beta - o(1)) B} along unbounded even periods B at each coupling with liminf m_beta gamma_beta > 0 on a nontrivial total matched calibration, i.e. exponential decay in B of the thermodynamic doubled-period defect lim_s D_B/s^3 at a rate positive in physical units (equivalently for the consumer, CR62 (2)'s heat upper at period C_* log S with liminf m(3-delta)/C_* > 0); it is not one of the team's forms verbatim but the side-first form of the one-torus quantity h(D) at aspect s >> B, of gap strength.
