# Check 2529: one check of run D (row 2528) of plan 2524

Checker: Claude Opus 5.5 (claude-opus-5-5), max reasoning effort, laptop session.
INPUT: LANE/library/plan-2524-D-astra63.md (row 2528, gpt-6.3-astra max, Mac mini).
BRIEF: LANE/committee-Y/BRIEF-2528.txt.
Lane tip read: 1f63562ea. LANE = ~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030.
Later lane tip b249481f5 (rows 2529-2531 launched or landed) leaves INPUT, BRIEF-2528, PLAN, check 2525 and FINISH:69-71 unchanged
(git diff 1f63562ea b249481f5 touches only FINISH rows 2529-2531, BRIEF-2529/2530/2531, wait-2530.sh, plan-2524-U-astra63.md, U-2530/).

Status: complete (see the end of the file).

## 0. Method and order of work

1. Read BRIEF-2528 (42 lines) and INPUT (580 lines) in full; read PLAN (571 lines) in full; read ym4d-plan-2524/{0,P,D,I,U,C}.txt.
2. Derive my own verdict on each claimed result of INPUT from the definitions (BRIEF lines 23-29; PLAN 31-62) and INPUT's
   text. No other verdict on INPUT exists. Check 2525 bears on PLAN's premises, which INPUT cites; I use its verdicts only
   for those cited premises (section 4). My re-derivations are in section 2.
3. Read the cited checked premises (PLAN 320-338 / CHECK 114-146; PLAN 398-453 / CHECK 253-313; T-astra63 29-77 /
   its check 194-200; R-astra63 train argument and its check) to confirm the scope of what INPUT cites.
4. Independent kernel work on the Mac mini in ~/ym4d-runs/check-2529/ (my own Lean file, written from my own derivations,
   not a re-run of Dip.lean or Strip.lean).
5. Register, adverse-use tests, rule pins, RESULT.

## 1. Verdict in brief

- No FAIL. I found no false step in INPUT (no K2). Every claimed result and every negative finding that I tested holds
  at the scope INPUT states. Register: 63 rows, HOLD 59, OPEN 4, FAIL 0 (section 5).
- D stays OPEN on the Wilson class, as INPUT says. E (one late Euclidean dip), I_1 and the first unproved step (22) are OPEN.
- The main new content, now checked: the clearance bound (4) on every matched witness, and the implication (11):
  I_1 (logarithmic gain with lambda > 5+M) together with E gives a hole in the curl spectrum through a/2, hence a full gap
  >= a/16 by PLAN section 5.7 (check 2525 section 3.6). Since D implies E, I_1 together with D also suffices. So the bound
  lambda > 2(5+M) in text I is not needed for the joint route.
- This is not a crux advance under PLAN section 3 item 3 and rule 13 (d): the packages I_1+E and I+D are equivalent on the
  witness class, the new hypotheses are unpaid, and no strict weakening is shown on the Wilson class. INPUT says the same
  (INPUT:219).
- Counts and labels: this is round one on D (PLAN:214). No K4. The main estimate is unresolved (neither K2 nor K3). The five
  failed comparisons are K3 at their exact scopes. The section 2 example is a K1 only against the method inference
  "E implies D from positive two-point data". No stop is proposed or authorized. These facts name no concrete change, so
  they make no repair (P) on D eligible under PLAN:216.
- No dispatch-changing correction. Next branch: finish 3c (row 2531, launched) and then take the P decision of PLAN:216.
  No automatic second D round. Caveat for any later use: E replaces D only in the joint route with I_1. E has not been
  shown to pay the conditional consumer that a D-type discounted dip has under Q and V
  (plan-2514-repair-T-fable-check.md:218-223; line T has ended).
- Lean: my own file (14 theorems, a different formulation from Dip.lean and Strip.lean), kernel 4.36.0, exit 0, standard
  axioms only (section 3).

## 2. Independent reconstruction

Labels: CHECKED (this checker) means I re-derived the step myself. CITED means I read the source line but did not re-derive
it. My own arguments that differ from INPUT's are marked "checker's argument"; they are unapproved for use pending their own
check (PLAN:211).

### 2.1 Rejection rule (INPUT:6). HOLD
If F(b) >= c b^10 for small b, then V_d(a) >= v(a) >= sqrt(c) for every d and small a, so D fails. A hypothesis that also
holds there cannot be sufficient. Conversely V_d(a_n) -> 0 forces v(a_n) -> 0, i.e. F(a_n)/a_n^10 -> 0. Only the necessary
direction is claimed. CHECKED.

### 2.2 The curl measure (1) (INPUT:20-28). HOLD
Checker's argument (different route). INPUT boosts from the rest frame with k on axis 1. I contracted the covariant spin-two
projector for arbitrary k. With pi_{mu nu} = g_{mu nu} - p_mu p_nu / s, metric (+,-,-,-), n = |k|^2:
s pi_00 = -n, s pi_0i = E k_i, s pi_ij = -s delta_ij - k_i k_j, and 6 s^2 Pi_{0a,0b} = 3 (s pi_00)(s pi_ab) + (s pi_0a)(s pi_0b).
The curl pair (i,j) reads k_i^2 Pi_{0j,0j} - 2 k_i k_j Pi_{0i,0j} + k_j^2 Pi_{0i,0i}. In each pair the E^2 terms and the
k_a k_b terms cancel; only -s delta_ab survives. The three pairs sum to n^2/s. Hence d nu = s^2 (n^2/s) d rho d^3k/(2E)
= |k|^4 s d rho d^3k/(2E). Kernel: curlSpinTwo (all integers E, s, k1, k2, k3). The scalar structure pi pi and the null
structure pppp give (0a,0b) entries proportional to k_a k_b, which every curl pair kills (curlKillsLongitudinal). The
time-time numerator is s^2 Pi_{00,00} = (2/3)|k|^4 (timeTime), as INPUT:20 uses for rho((0,1]) < infinity.
Bounds: E >= |k| and E <= b give s <= b^2 and |k| <= b, and the integral of |k|^3/2 over |k| <= b is pi b^6/3. For the
lower bound, s <= b^2/4 and b/4 <= |k| <= b/2 give E <= b/sqrt2. The consequences at INPUT:28 hold: d rho >= c ds gives
F >= c' b^10 (rejection rule); a gap gives D; the density e^{-1/s} gives v^2 <= C e^{-1/b^2}, hence D.
Premise: the stress two-point representation (T-astra63:29-77, CITED; checked by row 2519).

### 2.3 E, (3) and the two directions with D (INPUT:33-48). HOLD
(3) is Chebyshev: e^{-tu} F(u) <= C(t), so v(u)^2 <= (a/u)^10 e^{u/a} Y(1/a). D implies E on its own sequence: on the
shell 2^{j-1}a < E <= 2^j a the contribution to Y(1/a) is at most 2^{10j} e^{-2^{j-1}} 2^{2dj} V_d(a)^2, a summable series;
the part above 1 is smaller than any power by polynomial growth. E is equivalent to a vanishing liminf of
sup_{a<=u<=1} e^{-gamma u/a} v(u) for each gamma > 0: one direction uses (3) at the time K/a with K < 2 gamma
(the sup is at most K^{-5} sqrt(Y(K/a))); the other uses INPUT's shells at K > 4 gamma. CHECKED.
The identification of C(t) with the Euclidean reading of the grade-five labels at -t/2, +t/2 (INPUT:39-42) uses N's
derivative rule (StressTensor.lean:59-65, `derivativeInsertion`; I read the structure fields) and the Laplace reading of
T-astra63:29-77 (CITED). HOLD as a cited deduction; no later conclusion of INPUT depends on the sign remark at INPUT:42.

### 2.4 E without D for every d, on positive spectral data (INPUT:50-58). HOLD at that scope
With m_j = e^{-x_j}, a_j = m_j/x_j^2, t = 1/a_j: masses m >= m_j cost e^{-t m_j/2} = e^{-x_j^2/2} times a bounded reading,
and a_j^{-10} e^{-x_j^2/2} -> 0. Each smaller atom contributes at most m_i^3 C t^{-6}, so its share of Y is at most
C a_j^{-4} sum_{i>j} m_i^3 <= C x_j^8 e^{4x_j - 3x_{j+1}} = C x_j^{-4}. For a = e^{-x} in (2m_{j+1}, 2m_j): the atom m_j
gives v(2m_j)^2 >= c e^{x_j}, so V_d(a)^2 >= c exp(x_j - 2d(x - x_j + log 2)), which diverges uniformly up to
x = x_j + 3 log x_j; beyond it b = a and the atom m_{j+1} give v(a)^2 >= c e^{4x - 3x_{j+1}} >= c. The two ranges meet:
3(x_{j+1} - (x_j + 3 log x_j)) = x_j + 3 log x_j. Kernel: counterexample (log-unit arithmetic). This is a positive spectral
measure, not a stress field or a Wilson theory; INPUT says so (INPUT:28, 58, 219).

### 2.5 The clearance bound (4) (INPUT:65-167). HOLD, checked in outline at the level of constants
(a) Ward input: PLAN (5.6) (check 2525 section 3.1 HOLD). Scaling by b divides triple pairings by b^15 and two-point
readings by b^10; the charge test P g H has length power 2 + 4 - 1 = 5. The bra cutoff psi >= 0 equals 1 on the cone
through energy 1, so the sum over K of the two-point pairings is at least v(b)^2.
(b) (5)-(6): R sqrt(tau^2 + u^2) = sqrt(t^2 + R^2 u^2) > |t|, so H = 1 near the causal support |x| <= |t|. The charge test
is Schwartz; its transform K_R is real, even and radial, and |d^l K_R| <= C_l R^{5+l}.
(c) (7): h is a Gevrey density of index zeta (convolved boxes); the step f(s) and f(|X|^2 - tau^2) keep index zeta with
weight (1 + |tau|)^n; the time factor costs (n!)^{1/(2p)} against e^{-c tau^{2p}}; n integrations by parts with
n ~ (R(w+k))^{1/(zeta + 1/(2p))} give exp(-c (R(w+k))^alpha) since zeta + 1/(2p) < 1/alpha.
(d) (8): shift tau to z = tau + i sign(lambda_0) eta(tau), eta = eps H_0 / R, H_0 = sqrt(1 + tau^2). On the whole swept
region Re(z^2 + u^2) >= tau^2 (1 - eps^2/R^2) + u^2 - eps^2/R^2 > 0, so the principal root is analytic; for eps small given
p, e^{-z^{2p}} keeps decay in the thin sector; the closing segments vanish. The waves cost |e^{i R lambda_0 z}| = e^{-eps w H_0}
and |e^{i R S lambda.Z}| <= e^{eps H_0 q k}, S = sqrt(z^2 + u^2) = alpha + i beta, beta = eta q. From alpha^2 - beta^2 =
tau^2 + u^2 - eta^2 and alpha beta = tau eta: (1 - q^2)(tau^2 + u^2 + eta^2 q^2) = u^2 (kernel: contourElimination, stated
times eta > 0). From |z^2 + u^2| <= |z|^2 + u^2: q <= 1 (imaginaryBound). With u in [1,2] and eta <= H_0:
1 - q^2 >= 1/(2 H_0^2), so 1 - q >= 1/(4 H_0^2). INPUT's 1/(8 H_0^2) is weaker and also true. The exponent is at most
-eps[(w - k) H_0 + k/(4 H_0)]; the time decay pays e^{eps (1 + C_0) H_0}; with D = 1 + (w - k)_+ and 1 + w <= D + k:
D H_0 + k/(4 H_0) >= max(D, sqrt(D k)) >= (1/2) sqrt((1 + w) D). This gives (8) with c = eps/2.
(e) Section 3.3. G is invariant under proper rotations. On a simultaneously invariant test each distinct ordered triple
of U equals eps_abc G. Checker's argument: the invariant 3-tensors of SO(3) on R^3 are the multiples of eps (one trivial
summand in 1 x 1 x 1); INPUT's signed-permutation proof suffices for distinct triples. Conjugation: for real phi,
conj<G, phi> = -<G, phi o swap>, since reversing three letters is a transposition. So Im<G, phi> = Im<G, phi o swap> and
symmetrization does not change Im. Rotation averaging does not change <G, phi>. Hence Im G is controlled on arbitrary real
tests at cost C_M B_M. The reduction is taken on the whole invariant test psi(q) K_R(lambda) before any partition.
(9): f(z) = <G, phi o L_z> is a Laurent polynomial with exponents in [-9, 9] (nine Lorentz factors with entries in
span{1, z, 1/z}; determinants one). The pairings on the right of (9) are f(1/z_i). Interpolating x^9 f(x) (degree <= 18) at
the 19 nodes x_i = 1/z_i gives c_i = x_i^9 l_i(1), real, |c_i| <= C Z^9. Kernel: interpolationExact (Z = 2, exact
rationals): sum_i l_i(1) x_i^j = 1 for j = 0..18, which is exactness on every monomial x^k, -9 <= k <= 9. Premise:
tensor covariance of the stress and of derivative labels (VacuumReconstruction.lean:56-59 `ContinuedStress.tensor`;
Wightman W2 `fieldCovariance`; read on the Mac mini).
(f) Section 3.4. Near pieces: r_0 >= 1 + (l - 1/2) delta and q_0 <= 1 + delta/4 give w >= (l - 3/4) delta >= l delta/4
for l >= 1, hence the gain e^{-c l^alpha}; C^M cost delta^{-5-M}; the supports fit the box at scale (1 + (l+1)delta) b.
Far region: r_0 >= 1 + (J + 1/2) delta >= 1 + 7/16 on the cone, so w >= 1/4 - delta/4 and (7) gives e^{-c delta^{-alpha}}.
On a cube near p: (1 + w)(1 + (w - k)_+) is comparable to U^2 = H D_0, k <= w + C_0 with C_0 independent of delta, so (8)
gives e^{-cU}. After L_z, z in [Z, 2Z]: r_+/z <= 2H/Z = 2U, z r_- = O(Z D_0) = O(U), q moves by O(Z) and Z <= U. The
cube count, the interpolation coefficients, the 15-power ratio and derivatives through M' cost a fixed power of 2^j.
Convergence uses temperedness of B_{M'}. HOLD.

### 2.6 The joint implication (10)-(12) and its consumer (INPUT:170-219). HOLD
(3) at t = eta/a gives v(u) <= 2^5 e exp(eta u/(2a)) for u >= a/2, e = eta^{-5} sqrt(Y(t)) + a. Since B_{M'} <= B_M (more
derivative caps make a smaller test class; INPUT:190 uses this without saying it), (10) gives
B_{M'}(u) <= C e^2 exp((2 + P) eta u/(2a)) through u_0; above u_0 temperedness and e >= a give the same form. With
(2 + P) eta A/2 < c/2 the far sum of (4) is at most C e^2 for a/2 <= b <= a. Induction (12): the function
x -> x^2 (1 + x)^P L_*(x)^{-lambda} increases; (1 + (l+1) delta_n) b <= (1 + delta_n)^{l+1} a_{n+1} <= a_{n-l}; subadditivity
(n+1)^beta <= (n-l)^beta + (l+1)^beta; n + 1 <= (l+1)(n-l+1) (kernel: indexIdentity); the near ratio is
O(R_0^{sigma m/beta - lambda}), which tends to zero iff sigma m < beta lambda; the l > n terms and the far term are C B^{-2}
times quantities bounded uniformly in n (beta < alpha and beta < sigma alpha). Choose eta, then B, then e. Exponents with
0 < beta < alpha < 1 < sigma and sigma m < beta lambda exist iff lambda > m (kernel: exponentGeneral; exponentInstance shows
lambda = 11 at m = 10 is allowed, below PLAN's 2m = 20). The radii stay above a/2 (product of 1 + delta_n below e^{1/4}).
So F(a/2) = 0. The hole feeds PLAN section 5.7 (check 2525 section 3.6 HOLD): full gap >= a/16. Converses: gap gives I
and D (check 2525 section 3.7 HOLD), and I implies I_1 since PLAN:61 has the same form with L_* = 1 + log^+(1/v).
The scope statements at INPUT:219 hold: the packages are equivalent on the class; with I_1 fixed, E and D are equivalent;
with E fixed, I_1 and I are equivalent; no strict separation on Wilson vacua is shown.

### 2.7 Section 5 (INPUT:224-332). HOLD, with (13) and the token bound CITED
Conditional independence of the two open halves given a diametric pair, with Haar and plaquette locality, gives
Q_X = E[Q | O, row 0] and Q_Y = E[Q | O, row L-H] (the extra outer row lies outside the relevant half), hence (14) by the
tower property. (15): at fixed s, t^6 times the spatial integral is a decreasing function of t^2 s, so C(2t) <= 2^{-6} C(t);
the ratio limits follow from (13) (kernel: gainRatios). (16): the two sign posteriors give increments
+-Cov(Q, e.U | A)/(2 +- d), mean square |Cov|^2/(4 - d^2) (my own algebra). E[8 sigma e | U] = U (E e e^t = I/4).
(18): six plaquettes, each the scalar part of a quaternion product linear in U, give |a(y)| <= 6 beta. (19): on
|Im theta| <= c/(1 + beta) the density keeps real part >= c' e^{-C beta}; g = sqrt(D) f is holomorphic with polynomial sup;
coefficient decay e^{-c'|n|/b_*} forces n_* of order b_*^2 to reach m_0^{-A_0}, hence the factor b_*^4; the product rule
with |grad log D| <= 6 beta closes it. Recovery: |w - U| >= |w/|w| - U|/2 >= theta/pi, Hoeffding, equivariance, and
D(u) <= e^{6 beta s} D(gamma(s)) give residual <= (C/B)(C b_*^4 V + m_0^{-A_0}); summing O(m_0^3) links with A_0 > 3
gives (17); B = b_*^{4+eps} gives (20). (13) is CITED: the train and selection argument of plan-2514-R-astra63.md:43-68
(its check C4, HOLD given N) with the Laplace reading of T-astra63:29-77 (row 2519). The size input at INPUT:302 is CITED
(plan-2514-R-astra63.md:297-302; its check C15 holds it as a deduction from cited release statements; D01 not re-verified).

### 2.8 Section 6 (INPUT:337-364). HOLD
With (20), l_n = 1 - C(2t_n)/C(t_n) and x_{n+1}/x_n = 2^{10} C(2t_n)/C(t_n) = e^{-r_n}; r_n >= -log 16 by (15). (22): by
the grid comparison (monotone F costs 2^10; a non-grid a costs 2^{2d}; the shells of section 2 in the other direction),
D is the vanishing liminf of max_j 2^{-2d(n-j)} x_j, and logs give (22) with kappa = 2d log 2. It is an equivalence,
as INPUT says. (23): F = o(b^8) because rho((0, b^2]) -> 0; then C(t) = o(t^{-8}). Localization: masses
sqrt(s) <= t^{-2-eps} add O(t^{-2 eps}) to Y; masses sqrt(s) > B log t / t add o(t^{2 - B/2}). The sufficient route (a
uniform multiplier above every floor gives x_n -> 0) and the holes example (D without that property on positive data) hold.

### 2.9 Failed comparisons (INPUT:368-374, 462, 521). HOLD at their exact scopes
(i) Q = y_1^2 - 1/4 with a(y) = b y: Haar U marginal, even regression, zero covariance with every linear probe, nonzero
gain. (ii) Q = sqrt(1-l) Z + sqrt(l) A gives any loss in [0,1]; product of k signs with flip probability p gives
(1 - 2p)^{2k}. (iii) d rho = s^{-theta} ds gives C(t) = C(1) t^{-10 + 2 theta}, r_n = -2 theta log 2 for all n.
(iv) INPUT:462: a perfectly observed binary X has zero conditional covariance but full forecast covariance.
(v) INPUT:521: two disjoint shell choices give predictions with overlap -> 1 at fixed t; no claim for distances growing
with t. Each is a counterexample to an inference at the stated scope (a failed style), not to D or E.

### 2.10 Section 7 (INPUT:377-462). HOLD, (24) and (26) in outline, (25) in full
(24): one-site variance C/b from the polar density sin^2 theta e^{-b(1 - cos theta)} on S^3; response bound
C Lip |Delta h|/(R - 6 beta); sum_j c_ij <= 18 C beta/(R - 6 beta) < 1/2 for R = K(1 + beta), K large; Dobrushin row
contraction; mixed log-difference C beta (side)^3 e^{-cw} through w - 2 plaquette steps; density within e^{+-2 eps_I} of a
product law. (25): each of H, A_1, B_1 solves Delta f = f on R^4; (Delta - 1)(H f g) = 2 H grad f . grad g;
d_j f = Cov_x(A, U_j); the spherical average of H is Z; r^3 Z [(Zm)'' + 3(Zm)'/r - Zm] = (r^3 Z^2 m')' (kernel:
radialReduction); M = r Z' solves (Delta - 1) M = 2Z (kernel: radialMass, from differentiating Delta Z(lambda r) =
lambda^2 Z(lambda r)); so the total weight is R Z'(R)/Z(R) <= R. (26)-(27): telescoping of posterior-mean products plus
(24); the reflected product at X equals S_X because the reflection fixes rows 0 and L.

### 2.11 Section 8 controls (INPUT:465-483). HOLD at their scopes
Maxwell: F = c b^10, E and D fail; a homogeneous triple has B_M constant (pairing scales as u^15), so I_1 (and I) can hold;
consistent with (11). The thin density e^{-1/s} has D, hence E; a witness with it would have to fail I_1. Hidden spectator:
violates N's implementation on all fields (VacuumReconstruction 65-87, CITED). Coexistence twins: the partition bounds are
CITED (plan-2514-R-astra63.md:190-200, its check 119-124); the remaining steps are at comparator scope. Weak U(1), weak 5D
SU(2), thin slab and gapped control: correct at their stated scopes; none is used to reject a Wilson claim.

### 2.12 Section 9 (INPUT:486-521). HOLD in outline
(29): E[(A - b_A) B] = E[Cov(A, B | v)] because E[b_A B] = E[g_A(v) B]; then the step-3 estimate of section 7.1 with an
inner boundary of O((1 + w)^3) links. (30): Bayes and (25) telescope; the norm price 2R per link holds. (31): the shell
replacements stay in the open half for fine mesh, so positivity at X survives. The last contraction fails at fixed t only.

## 3. Kernel work (my own file)

File: ~/ym4d-runs/check-2529/Check2529.lean on the Mac mini; copy and logs in ~/ym4d-lead/check-2529/work/
(Check2529.lean, run-check.zsh, run1.*, run2.*). Written from my derivations in section 2. It is not a re-run of Dip.lean or
Strip.lean, and its statements are formulated differently (covariant projector for arbitrary k instead of a rest-frame
check; elimination identity with an explicit certificate instead of the T,U,E,Q form; exact Lagrange weights at Z = 2
instead of budget inequalities; the radial ODE identities in cleared form).
Command: ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 nice -n 10 ~/.elan/bin/lean -j1 -M 4000 Check2529.lean
Memory before each run: 78 percent free (memory_pressure); no other lean or lake process (pgrep).
Tactics: grind, omega, decide +kernel, rw, simp. No native_decide, no sorry.

run1 (sha256 104e0cfd...) FAILED: a type error in the definition of the interpolation nodes (Nat to Rat cast), so
interpolationExact elaborated with an error and depended on sorryAx; one unused-variable warning. I fixed the cast and
removed the unused hypothesis. run2 is the final run.

run2: sha256 f14566352ef5d92704bbc8c85b4d0e97e3d5aa81fdd79aa2061d2eb32e18631e, 0.70 s, peak RSS 750583808 bytes. Verbatim log:

```text
'Check2529.curlSpinTwo' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2529.curlKillsLongitudinal' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2529.timeTime' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2529.curlInstances' does not depend on any axioms
'Check2529.counterexample' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2529.contourElimination' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2529.imaginaryBound' depends on axioms: [propext, Quot.sound]
'Check2529.radialReduction' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2529.radialMass' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2529.exponentInstance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2529.exponentGeneral' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2529.indexIdentity' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2529.gainRatios' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2529.interpolationExact' depends on axioms: [propext, Classical.choice, Quot.sound]
exit 0
```

What the kernel checked (and only this):
- curlSpinTwo: the polynomial identity sum over the three curl pairs of 6 s^2 Pi_{0a,0b} contractions = 6 s n^2,
  n = k1^2 + k2^2 + k3^2, for all integers E, s, k (hence over the reals by the same ring identity).
- curlKillsLongitudinal, timeTime: the two identities in 2.2. curlInstances: two numerical instances off the axes.
- counterexample: the four log-unit relations of 2.4 under 3Y = 4(X + 3L), L >= 0.
- contourElimination: eta [(1 - q^2)(tau^2 + u^2 + eta^2 q^2) - u^2] = 0 from the real and imaginary parts of S^2.
  imaginaryBound: B <= E2 from A + B <= T + E2 + U and A - B = T - E2 + U.
- radialReduction, radialMass: the cleared radial identities of 2.10 (with the derivative of the radial equation as a
  hypothesis for radialMass).
- exponentInstance, exponentGeneral, indexIdentity: the exponent bookkeeping of 2.6.
- gainRatios: 63/64, 16, 1023/1024 and their order.
- interpolationExact: exactness of 19-node Lagrange interpolation at x = 1 on x^0..x^18 for the nodes 19/(2(19+i)).
The kernel did not check any analytic estimate, contour deformation, Gevrey bound, distribution, spectral or field
statement, probability inequality, limit or physical hypothesis.
The integer statements are ring identities or linear deductions; the same derivations hold over the reals.

## 4. Cited premises: scope checked (verdicts used only for these premises)

| Premise used by INPUT | Source and its check | Scope match |
|---|---|---|
| Ward identity for I = ij, J = ik, K = jk (INPUT:86-87) | PLAN:320-338; check 2525 section 3.1 HOLD | exact: distinct i, j, k; distribution identity in differences |
| Hole through a/2 gives gap >= a/16 (INPUT:217) | PLAN:398-453; check 2525 section 3.6 HOLD | exact: (12) produces F(a/2) = 0, the hole PLAN:62 names |
| Converses: gap gives I and D (INPUT:217) | PLAN:66, 234; check 2525 section 3.7 HOLD | exact |
| B_M, L_*, test class (INPUT:69, 172-176) | PLAN:45-61; check 2525 register rows 9-10 HOLD | same caps, support, symmetry, same L_* |
| Stress two-point representation, Laplace reading (INPUT:20, 42) | T-astra63:29-77; T check section 7 item N1 (line 196) | "on any matched witness"; used only at that scope |
| Train and selection argument for (13) (INPUT:242) | plan-2514-R-astra63.md:43-68; its check C4 (line 87) "HOLD given N" | INPUT adds the Laplace reading N1 in place of R's assumed spectral reading V (R check line 27, O2), so (13) needs no V |
| Token size bound (INPUT:302) | plan-2514-R-astra63.md:297-302; its check C15 (line 134), deduction CHECKED, D01 CITED | polynomial bound only is used |
| Partition bounds for the twins (INPUT:474) | plan-2514-R-astra63.md:190-200; its check lines 119-124 | comparator control only |
| Tensor covariance of stress and derivative labels (INPUT:143) | N VacuumReconstruction.lean:56-59, Wightman.lean W2 (read on the Mac mini) | hypothesis, not verified |
| Derivative rule (INPUT:39-42) | N StressTensor.lean:59-65 `derivativeInsertion` (read) | hypothesis, not verified |
| Clay scope (INPUT:12) | author's extract clay/section4.txt:6-24 on the Mac mini (read as data) | INPUT's paraphrase matches that extract |

## 5. Register

Columns: row | INPUT lines | claim | premises | verdict | where checked | first unsupported step.

| # | Lines | Claim | Premises | Verdict | Sec. | First unsupported step |
|---|---|---|---|---|---|---|
| 1 | 4 | Keep the Clay goal; a dip is a diagnostic | owner frame | HOLD (ARGUED) | 2, 9 | none |
| 2 | 6 | Cheap rejection rule, necessary direction | V_d definition | HOLD | 2.1 | none |
| 3 | 8 | Finding: D OPEN; (4)-(11) most useful; base untested | - | HOLD | 1 | none |
| 4 | 12 | Clay scope includes fields, identification, stress, OPE, gap with m finite | JW section 4 | HOLD (CITED) | 4 | publisher PDF not compared |
| 5 | 14-17 | Quantified witness; order of limits; SU(2) Wilson data | N as hypotheses | HOLD | 2.7 | N not verified (by instruction) |
| 6 | 18 | Conventions; nu, w, v, V_d, D; unit changes cost O(a^d) | BRIEF D text | HOLD | 2.3 | none |
| 7 | 20 | Representation; no atom at 0; rho((0,1]) finite via numerator 2|k|^4/3 | T N1 (row 2519) | HOLD | 2.2, 4 | none |
| 8 | 22-28 | (1); only rest shear contributes; scalar and pp vanish; consequences | row 7 | HOLD | 2.2, 3 | none |
| 9 | 33-42 | (2): C(t) as Euclidean point readings; C_chi continuous | N StressTensor, CorrelationHierarchy | HOLD (cited deduction) | 2.3 | none |
| 10 | 44-46 | (3) | positivity | HOLD | 2.3 | none |
| 11 | 48 | D implies E; E equals an exponential-discount condition, any gamma | (1), (3) | HOLD | 2.3 | none |
| 12 | 50-58 | E without D for every d | positive spectral data | HOLD at that scope | 2.4, 3 | none |
| 13 | 60 | Consumers compared under the same I; I not used for (2) or D | - | HOLD (ARGUED) | 2.6 | none |
| 14 | 65-82 | (4) statement and its two ingredients | witness, PLAN (5.6) | HOLD | 2.5 | constants in outline |
| 15 | 86-87 | Ward identity; compact implementation acts on all fields | PLAN:320-338 | HOLD (CITED) | 4 | none |
| 16 | 89 | Scaling; bra cutoff; lower bound v(b)^2 | row 15 | HOLD | 2.5(a) | none |
| 17 | 91-102 | (5), (6); smooth, one near the cone, Schwartz | - | HOLD | 2.5(b) | none |
| 18 | 106-113 | (7) Gevrey decay | - | HOLD (outline) | 2.5(c) | constants of the composition bound not re-derived |
| 19 | 115-132 | (8); legal contour; q identity, q <= 1, 1 - q >= 1/(8H_0^2) | - | HOLD | 2.5(d), 3 | none (4 H_0^2 also true) |
| 20 | 136 | Im G controlled on arbitrary real tests | covariance, Hermiticity | HOLD | 2.5(e) | none |
| 21 | 138-150 | Boost Laurent polynomial in [-9, 9]; interpolation (9) | N tensor law | HOLD | 2.5(e), 3 | none |
| 22 | 155-156 | Near pieces: gain e^{-c l^alpha}, cost delta^{-m} | (7) | HOLD | 2.5(f) | none |
| 23 | 158-167 | Far pieces: cubes, U, boost to scale A 2^j b; author's scale checks | (7)-(9) | HOLD | 2.5(f) | none |
| 24 | 172-184 | I_1 (10); (11); I and D imply I_1 and E | PLAN:61-62 | HOLD | 2.6 | none |
| 25 | 186-190 | v bound from (3); far sum at most C e^2 | (3), (4), (10) | HOLD | 2.6 | B_{M'} <= B_M left implicit |
| 26 | 192-215 | Induction (12); F(a/2) = 0 | (4), (10) | HOLD | 2.6, 3 | none |
| 27 | 217 | Gap >= a/16 from the hole; nontriviality; converses | check 2525 3.6, 3.7 | HOLD (CITED consumer) | 4 | none |
| 28 | 219 | Package and pairwise equivalences on the class; no strict separation | (11), converses | HOLD | 2.6, 6 | none |
| 29 | 224-242 | Strategy; marks, trains, adjoints, diametric cuts | N, R:43-68 | HOLD (cited deduction) | 2.7 | train argument CITED |
| 30 | 244-249 | (13) with the stated order of limits | row 29, T N1 | HOLD (CITED) | 2.7, 4 | not re-derived |
| 31 | 251-257 | (14); the far gain subtracted | Markov property | HOLD | 2.7 | none |
| 32 | 259-268 | (15); constant density gives 1 - 2^{-10} | (1), (13) | HOLD | 2.7, 3 | none |
| 33 | 273-300 | (16); (17) statement; gain formula; tree remark | - | HOLD | 2.7 | none |
| 34 | 302 | Polynomial token bound | R:297-302, C15 | HOLD (CITED) | 4 | D01 not re-verified |
| 35 | 304-310 | (18) exact one-link tilt, |a| <= 6 beta | - | HOLD | 2.7 | none |
| 36 | 312-318 | (19) | (18), beta = O(b_*) | HOLD (outline) | 2.7 | constants in outline |
| 37 | 320-332 | Probe recovery; (17); (20) | (19) | HOLD | 2.7 | none |
| 38 | 337-347 | (21) | (13)-(20) | HOLD | 2.8 | none |
| 39 | 349-356 | (22) is equivalent to D; (2) is limsup R_n infinite | (3), shells | HOLD | 2.8 | none |
| 40 | 358-362 | (23); mass-range localization | (1) | HOLD | 2.8 | none |
| 41 | 364 | Sufficient route; holes example | (21), (1) | HOLD at scope | 2.8 | none |
| 42 | 368 | First failed comparison (linear probes, even regression) | (18) | HOLD at scope (K3) | 2.9 | none |
| 43 | 370 | Second failed comparison (projection positivity; rounding) | - | HOLD at scope (K3) | 2.9 | none |
| 44 | 372 | Third failed comparison (iterating (23)) | (1) | HOLD at scope (K3) | 2.9 | none |
| 45 | 374 | Where the dynamical proof stops | - | HOLD (ARGUED statement of the stop) | 7 | the estimate itself: row 60 |
| 46 | 379-427 | Section 7 setup; (24) | - | HOLD (outline) | 2.10 | constants in outline |
| 47 | 431-448 | (25) and weight at most R | - | HOLD | 2.10, 3 | none |
| 48 | 450-460 | (26), (27); single-time use with (10) | (24), (25), (13) | HOLD (outline) | 2.10 | none |
| 49 | 462 | Failed continuation of the pinning bound | - | HOLD at scope (K3) | 2.9 | none |
| 50 | 469-481 | Seven controls | various | HOLD at their scopes | 2.11 | twins' partition bounds CITED |
| 51 | 483 | G2: one vacuum two-point measure throughout | - | HOLD (ARGUED) | 7 | none |
| 52 | 488-500 | (28), (29) | section 7.1 | HOLD (outline) | 2.12 | none |
| 53 | 502-509 | (30); norm price 2R per link | (25) | HOLD (outline) | 2.12 | none |
| 54 | 511-517 | (31) positive consumer | (29) | HOLD (outline) | 2.12 | none |
| 55 | 519 | (31) against D and E | section 6 | HOLD | 2.12 | none |
| 56 | 521 | Last attempted contraction fails at fixed t | (31) | HOLD at scope (K3) | 2.9 | none |
| 57 | 526-576 | Verification record; 36 theorems; axiom outputs | - | HOLD (I did not re-run the author's files) | 3 | none |
| 58 | 578 | Next decision | - | HOLD (ARGUED); not an authorized dispatch | 9 | none |
| 59 | 580 | RESULT line | - | HOLD (accurate summary) | 1 | none |
| 60 | 8, 374, 580 | D on the selected Wilson vacuum; equivalently (22) | - | OPEN | 6, 7 | the long-distance size of the selected response, (22) |
| 61 | 580 | E on the selected Wilson vacuum | - | OPEN | 6 | a single late dip of Y, equivalently of t^10 P(t) |
| 62 | 580 | I_1 (10) on the same witness | - | OPEN | 6 | the gain lambda > 5+M itself |
| 63 | 580 | Mass gap on the Wilson vacuum | - | OPEN | 6 | rows 61 and 62 together |

Totals: 63 rows; HOLD 59 (8 of them at their stated scopes, 5 of these the K3 failed comparisons; 7 checked in outline); OPEN 4; FAIL 0.

## 6. Old premises against the replacements, both directions

Class W: matched witnesses with N's statements as hypotheses (INPUT:16). Wilson class: the defining SU(2) Wilson vacuum
on the November trajectory with its selected character.

| Pair | Old => new | New => old | Status |
|---|---|---|---|
| I vs I_1 | I implies I_1 (same form, same L_*, lambda > 2(5+M) > 5+M) | not shown on any class; on W with E (or D) both hold iff the gap holds; a separation needs a witness with I_1, without I and without E; none exhibited | I_1 weaker or equal; strict weakening NOT demonstrated |
| D vs E | D implies E for every d (2.3) | fails on positive spectral data for every d (2.4); on W with I_1, E implies the gap, hence D | strict on a toy only; PLAN:212 says a toy cannot supply the separation on the Wilson class; NOT demonstrated there |
| I+D vs I_1+E | I+D implies I_1+E | I_1+E implies the gap, hence I+D (11) | exact equivalence on W (both are equivalent to the gap) |
| Mixed | I_1+D and I+E each imply the gap (D implies E; I implies I_1) | - | either relaxation can be used alone in the joint route |
| Consumers | a D-type discounted dip also has a conditional consumer under Q and V (plan-2514-repair-T-fable-check.md:218-223; line T has ended) | E is not shown to pay it; I_1's only consumer is (11) | E replaces D only in the joint route |

New proved input that survives at its scope: the clearance bound (4) on every witness in W (given N and the checked Ward
identity); the implication (11); the positive-data separation of E from D (section 2); the partial payment (23); the
finite-lattice SU(2) estimates (13)-(20), (24)-(31) on the fine tail of the running family, with (13) and the token bound
CITED. Strict weakening on the Wilson class: none demonstrated. Open: D, E, I, I_1 on the Wilson vacuum, (22), the gap.

## 7. Labels, counts, adverse uses and the tests pinned

### 7.1 What kind of result each negative finding is
- Counterexample to a target: none. Nothing here refutes D, E, I or I_1 on any witness.
- K1 against a method input (rule 13 (g); PLAN:214): section 2 shows that "E implies D from positive two-point data
  alone" is false, for every d (INPUT:50-58; also INPUT:58, a fixed power cannot replace the exponential in (3)).
  Scope: positive spectral measures with local finiteness and polynomial growth. PLAN:214: "K1 against a method input
  alone does not close its parent theorem."
- False step (K2): none found.
- Failed styles (K3), exact scopes: (i) INPUT:368, linear probes need not capture a uniform fraction of one-link variance
  under the kernel information (18), at any positive strength; (ii) INPUT:370, positivity of the projections in (14) fixes
  no loss in [0,1], and simultaneous rounding from (17) alone fails ((1 - 2p)^{2k}); (iii) INPUT:372, (23) cannot be
  iterated into (22) with a favourable slope inside positive spectral data with local finiteness and polynomial growth;
  (iv) INPUT:462, the pinning bound of section 7.1 does not control correlation already stored in conditional means;
  (v) INPUT:521, disjoint noisy shells at fixed t give no uniform strict contraction in the reflected norm.
  INPUT:364 is a scoped negative of the same kind: D need not give the uniform-multiplier property on positive data.
- Unresolved estimates, neither K2 nor K3 (PLAN:214, "An open estimate with no failed inference is neither"): (22) for D;
  a late dip for E; I_1.

### 7.2 Counts
This return is round one on D (PLAN:214, "Count §5 and I as rounds one and two on I, D as one"; "Checks do not count").
K4 does not apply. INPUT is not an I round: PLAN:214 assigns the D run to D, and its I-relevant result (4)+(11) is a checked
analytic ingredient usable at its premises (PLAN:212). (4) and (11) are continuum results, so by PLAN:214 they are not
named-coupling lemmas. Whether the finite-lattice estimates (17), (24), (26), (29)-(31), which hold uniformly in beta on the
fine tail of the running family, count as "a proved lemma at a named coupling in the band" matters only at a second D
round. My view: they do not, because none bounds a quantity at a named coupling that pays a crux consumer. Any K4 use must
pin this and get its own check first (check 2525 register row 30).

### 7.3 Decisions that would use this return adversely

| # | Possible use | Verdict |
|---|---|---|
| A1 | Close D by K1 | Not supported. No counterexample to D on any witness. The section 2 measure is not a witness (no field, no three-point structure); INPUT:219 says it could not satisfy both the witness laws and (10). |
| A2 | Exclude E-based routes to D | Only the bare inference "E implies D from positive two-point data" is excluded. E together with I_1 gives the gap, hence D (11). E with other dynamical input is untouched. |
| A3 | Exclude the probe, strip or shell methods | Not supported. The five K3 results exclude exact inferences listed in 7.1, not the estimates (17), (24), (29)-(31), which HOLD, and not a contraction over physical distances that grow with t (INPUT:521). |
| A4 | K4 on D now | Not applicable: one round. |
| A5 | Count INPUT as a third I round | Not supported by PLAN:214. A different count is a new adverse use: it needs a pinned text and its own check (PLAN:211). |
| A6 | Record (11) as progress | Not allowed by rule 13 (d) and PLAN:212: exact package equivalence on W, unpaid hypotheses, no checked separation. |
| A7 | Stop D | INPUT proposes no stop and none is authorized. D stays OPEN. The checked negatives may steer only at their exact scopes (rule 12 (g)). |
| A8 | A repair P on D | Not eligible on these facts: PLAN:216 needs a checked K2 or K3, a named surviving bound, a consumer and "a concrete change". The K3s are now checked and surviving bounds exist ((4), (17), (24), (29)), but INPUT names no concrete change for any failed style. |
| A9 | Use the rejection rule (INPUT:6) to reject a hypothesis | Valid as a necessary-condition test, with one proviso: the data with F(b) >= c b^10 must also satisfy the other premises of the sufficiency claim being rejected. It rejects nothing in INPUT. |

### 7.4 Tests pinned
Revision: FINISH.md and PLAN at lane tip 1f63562ea; both unchanged at b249481f5. Exact texts:

| Test | Exact text | Scope and control | Application here |
|---|---|---|---|
| Rule 12 (g), FINISH:69 | "until it passes, the route it bears on stays alive and keeps its share of runs, and no brief uses it to steer; a route is closed only by an obstruction whose truth and exact scope a different provider has checked." | obstructions acted on | This check (Anthropic model; the author ran on gpt-6.3-astra) checks the K1 method result and the five K3 results at their scopes. They may be listed as "must avoid" at exactly those scopes. None closes the D route. |
| Rule 13 (c), FINISH:70 | "two rounds of a line without a proved lemma at a named coupling in the band end that line" | lines of attempts | D has one round. Not applicable now. |
| Rule 13 (d), FINISH:70 | "a reduction is recorded as progress only if its new input is proved, or a check shows it strictly weaker than the old one" | reductions; control: (22), which INPUT itself calls an equivalence | (11) and (22) earn no progress. |
| Rule 13 (g), FINISH:70 | "K1, the target inequality (or the method's own input) is false, shown by a counterexample to it; K2, a proof step is wrong and a corrected step might still work; K3, one proof style fails (a sufficient condition or a necessary test for that style fails) while the target stays open; K4, rule (c) ended the line." "Only a K1 kill or a failed repair round closes a line." | kills | Labels in 7.1. No line closes. |
| Rule 14 (a), (b), (d), FINISH:71 | (a) "A *test* is any text used to reject, discard, kill or park work"; (b) "before a test rejects anything, its exact text and scope are pinned and it is checked once, by a model other than its author, at top effort, deriving its own verdict from the primary sources; it is stated in Lean where it can be."; (d) "every item it rejected is reopened and redone under the corrected test, in registry order" | tests | The K1, K3 and INPUT:6 tests pass this one check. No test fails, so nothing is reopened. test-registry.md (b249481f5) records no rejection for lambda <= 2(5+M), so (11) triggers no redo. |
| PLAN item 2, PLAN:211 | "Each return, including this one, every negative result and any repair gets one different-model top-effort check." "A new adverse use needs a pinned text, revision, exact application and such a check before steering." | returns, negatives | This is that check for row 2528. |
| PLAN item 3, PLAN:212 | "A toy can break a general argument but cannot supply that separation on the Wilson class. An exact equivalence, a conditional theorem with unpaid new hypotheses, an attractive numerical profile or a change in coordinates earns no crux advance." "A checked analytic ingredient may be used at its true premises." | progress | No crux advance; (4) and (11) usable at their premises. |
| PLAN item 4, PLAN:213 | "If both remain open, finish U and at most the earned repair." | branch | Applies if check 2527 leaves I open. |
| PLAN item 5, PLAN:214 | "Count §5 and I as rounds one and two on I, D as one." "A continuum result is not a named-coupling lemma." "Do not extend this allocation automatically even after a named-coupling result." | counts | 7.2. |
| PLAN item 7, PLAN:216 | "Spend at most one P across this decision. Require a checked K2 or K3, including such a last failure at K4, a named surviving bound, consumer and a concrete change. Order by restoration of a common-witness path first, then I, D, U." | repair | A8. |
| PLAN item 8, PLAN:217 | review triggers (checked discriminator with a consumer, checked path, selection contradiction, decision-changing obstruction, row 2340 trigger, exhaustion, reset) | review | None is met by this return. |

INPUT is a return, not a stand-alone test; its internal tests are the rejection rule (INPUT:6), the K1 method result and
the five K3 results, handled in 7.1 and 7.3. Affected rejections: no test fails here, so none. test-registry.md at
b249481f5 cites neither row 2528 nor INPUT, so no recorded rejection depends on this return; if a later check overturned
one of these negatives, the items to reopen would be only the uses made of it after this check.

## 8. Claimed facts I did not verify
- N's construction statements (hypotheses; no base replay, by instruction). I read only StressTensor.lean:50-70,
  VacuumReconstruction.lean:56-59 and Wightman.lean W2 for the covariance and derivative premises.
- The stress representation and Laplace reading (T-astra63:29-77; T check item N1). Not re-derived.
- The train and selection argument behind (13) (plan-2514-R-astra63.md:43-68; its check C4). Not re-derived.
- The token bound (plan-2514-R-astra63.md:297-302; C15) and the release statement D01 behind it.
- The partition bounds for the coexistence twins (plan-2514-R-astra63.md:190-200).
- The checked PLAN premises themselves: (5.6), section 5.7 and the converses (check 2525 sections 3.1, 3.6, 3.7). I
  re-derived only what (4) and (11) add on top of them.
- Fine constants: the Gevrey composition bound in (7), the constants in (19), (24) and (29), the Bayes interchanges in
  (30). Checked in outline only.
- The Clay text: compared only with the author's extract clay/section4.txt:6-24, not with the publisher's PDF.
- The author's Lean files: not re-run by me (a second execution would not be independent). The author's notes on the
  sandbox (denied nice, 79 percent free memory) are not verified.
- Run I (row 2526, same author model) also claims that lambda > 5+M suffices (read at its lines 95-199 for overlap only).
  I did not check it; check 2527 does. The two runs are by the same model and are not independent of each other.

## 9. Corrections, dispatch and the next branch
- Dispatch-changing correction: none.
- Clarifications that change no verdict: (a) INPUT:190 should say that B_{M'} <= B_M; (b) INPUT:126 can use
  1 - q >= 1/(4 H_0^2), as INPUT:128 already says; (c) the release line ranges at INPUT:302 differ slightly from
  plan-2514-R-astra63.md:297 (Insertion 73-87 against 73-89, LatticeFamily 20-26 against 20-30); harmless.
- Facts the lead may need: (1) the joint route needs only lambda > 5+M, with E or with D; any later I text, and the
  decision on run I after check 2527, may use (4)+(11) as a checked ingredient at its premises. (2) E does not replace D
  outside the joint route. (3) No recorded rejection used lambda <= 2(5+M); nothing to redo.
- Next branch authorized by these facts: 3c (row 2531, launched at b249481f5) runs to its verdict. After checks 2527 and
  2531, take the single P decision of PLAN:216 in the order common-witness path, I, D, U. D is not P-eligible on these
  facts. No second D round without a new allocation decision (PLAN:214). No review trigger (PLAN:217).

## 10. My own arguments (distinct; unapproved for use pending their own check, PLAN:211)
- C-a: the covariant contraction for arbitrary k in 2.2 (Lean curlSpinTwo).
- C-b: the invariant-tensor argument in 2.5(e) (only ε is SO(3)-invariant in R^3 x R^3 x R^3).
- C-c: 1 - q >= 1/(4 H_0^2) and the constant c = eps/2 in (8), 2.5(d).
- C-d: the direction "E implies the exponential-discount condition" via the time K/a with K < 2 gamma, 2.3.
- C-e: the statements of Check2529.lean.
Each re-derives a step that INPUT already proves; none is needed for INPUT's conclusions.

Status: complete.

RESULT: CHECKED by Claude Opus 5.5 from primary sources: no claim of row 2528 fails and no step is false; at their stated scopes the rejection rule, (1), (2)-(3), D implies E, the separation of E from D for every d on positive spectral data, the clearance bound (4), the joint implication I_1 + E => hole => gap >= a/16 with lambda > 5+M ((11)-(12)), the SU(2) finite-lattice estimates (14)-(20), (24)-(31) (with (13) and the token bound cited), (21)-(23), the five K3 failed comparisons and the controls all HOLD (63 register rows: 59 HOLD, 4 OPEN); 14 own Lean theorems kernel-checked (ring and linear identities and exact interpolation only); not a crux advance, since (11) is an exact package equivalence on the witness class with unpaid hypotheses and no strict weakening is shown on the Wilson class; D round one, no K4, no P eligibility on these facts; what stays unproved, as INPUT says: D, E, I_1 and the gap on the Wilson vacuum; FIRST UNPROVED STEP: the long-distance size of the selected response on the SU(2) Wilson vacuum, i.e. (22) for D (a single late dip of Y for E), with I_1 separate and open.
