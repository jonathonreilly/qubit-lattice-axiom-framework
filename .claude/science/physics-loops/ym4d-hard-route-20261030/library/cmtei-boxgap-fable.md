# Row 2262: the pressure entrance at one physical size (box-gap probe, Claude Fable 5.2)

Status: complete (see RESULT at the end). Research text. It grants no status. No other model has read it.

Lane: Claude Fable 5.2, laptop subagent, 2026-12-05/06, FINISH row 2262 (committee Phase I probe).
Record read at ~/ym4d-lead/clone (read-only). I did not read the output of row 2261.

Notation (row 2214): F(x) = log Z(x) for periods x; a_i(x) = 2F(x) - F(D_i x) >= 0;
A(x) = 16F(x) - F(2x) = 8a_1(x_0) + 4a_2(x_1) + 2a_3(x_2) + a_4(x_3), x_j = x with the first j periods
doubled; Phi_2(D) = A(D^4). theta_j = full thermal sum (all flux sectors, all multiplicities) at period D
on the spatial box (2D)^j x D^(3-j). W(D) = 8 theta_0 + 4 theta_1 + 2 theta_2 + theta_3.

## 0. Sources read (primary lines)

- library/cmte-pressure-opus.md L1-311 (row 2214): Steps S, W, C; P1-P7; R-E; section 3 (V, N, C); section 4
  (spectator, Z2); section 5; section 7.
- library/cmteh-nexito-astra62.md L100-206 (row 2252): (7), (8), (8a), (9), (10), (11), the multiplicity
  example, T4, T5.
- library/cmteh-fluxbridge-opus.md L1-60, L170-279 (row 2257): Identities 1-2, section 4 ((G-SU2), (FU-B)),
  tests.
- library/cmteh-opencrux-fable.md headings and RESULT (row 2259); FINISH.md rows 1948, 1953, 2243, 2247,
  2258-2263, rule 12, rule 13, yardstick (L72).
- lean/gapchain/GapChain/Stage0.lean L151 (betaAt), Offset.lean L699-713.
Not read: the bodies of rows 2206, 2241, 2243, 2244, 2245, 2246, 2247, 2249, 2251, 2254, 2256, and the two
twin notes. Where I use them I say CITED with the brief's or the FINISH row's wording.

## 1. Mechanism under test

(Sigma) Treat s(D; beta) = Phi_2(D) as a finite-volume running coupling in the box size.
 - (Sigma-E) the entrance is a thermal-sum statement, two-sided: Lemma E below.
 - (Sigma-C) once s <= 1/100, doubling contracts it (row 2206, CITED).
 - (Sigma-2) outside the sublevel, the Wilson action in four dimensions makes s strictly decrease under
   doubling of the box at fixed coupling, at a rate fixed by s itself (a step-scaling inequality).
 - (Sigma-1) at a small physical side r_0 the value s is bounded by a k-independent S_max (ultraviolet
   anchor; the weak-coupling renormalization group).
(Sigma-1) + (Sigma-2) + (Sigma-C) give the entrance at r = 2^J r_0 with J = J(S_max).

## 2. GUIDE: criteria fixed before any computation was run or read

The GUIDE tests the form of (Sigma-2) and the failure steps the tests T2, T3 need. Floating point; a guide,
never a proof step.

- G1 (abelian Gaussian surrogate for T2, four dimensions). Compute, from lattice dispersion sums, the vacuum
  ledger V(D) = 2D [E_0(2D) - 8 E_0(D)] (row 2214 section 3, q = 2) for two free photon polarizations,
  D = 4..32. The mechanism REQUIRES this model to fail (Sigma-2). Criterion: V(D) converges to a positive
  constant (|V(2D)/V(D) - 1| < 5 percent for D >= 8) and V > 1. If V decays in D, my reading of where U(1)
  fails is wrong and T2 is not answered.
- G2 (photon thermal ledger, same model). theta_0 on the cube at period D must converge to a positive
  constant above 1/3000. Same consequence if it does not.
- G3 (positive control for the form of (Sigma-2)). Two-dimensional SU(2) Wilson theory is exactly solvable
  and confines at every coupling: Z(area A) = sum_{n>=1} (I_n(beta)/I_1(beta))^A. Its defect is
  s2(D; beta) = 4 log Z(D^2) - log Z(4 D^2). Criterion: s2(2D; beta) < s2(D; beta) on the whole grid
  beta in {1,2,4,...,256}, D in {2,3,4,6,8,12,16,24,32}; and along the calibrated family beta = D^2/rho^2
  (the two-dimensional coupling has dimension of mass) the value converges as D grows at fixed rho. One
  failure of strict decrease falsifies the FORM of (Sigma-2): a confining Wilson theory in which the defect is
  not monotone under doubling.
- G4 (recorded unknown of row 2214: monotonicity of the defect in beta at fixed D). Report the sign of
  d s2/d beta on the same grid. No criterion; information only.
- G5 (sanity of Lemma E). Random spectra with a_i <= 1/100: check theta <= (5000/9801) a and
  a <= 2 theta. One violation means the lemma or its proof is wrong.

## 3. GUIDE results (cmtei-boxgap-fable/guide.py, guide5.py -> guide.out; floating point)

- G1 PASS (the abelian model fails where required). V(D) = 29.12, 26.51, 25.81, 25.41, 25.28, 25.19, 25.16 at
  D = 4, 6, 8, 12, 16, 24, 32. It converges to about 25.1 = 15 x 1.675. The ratio V(2D)/V(D) is within
  2.1 percent of 1 from D = 8. The vacuum ledger of free photons does not decay with the box.
- G2 PASS. theta_0 = 0.0388, 0.0292, 0.0271, 0.0267 at D = 8, 16, 32, 64. The limit is about 0.0266, which is
  80 times 1/3000 and 42 times the necessary bound 1/1568 of Lemma E.
- G3 PASSES ITS CRITERION BUT IS VACUOUS. No failure of strict decrease on 81 points, and the calibrated values
  converge (rho = 2: 0.00819, 0.00945, 0.00979, 0.00987, 0.00990 at D = 8..128). After the run I saw why: in two
  dimensions Z depends on the area only, f(A) = log sum_n r_n^A is convex, and
  d/dA [4 f(A) - f(4A)] = 4 [f'(A) - f'(4A)] <= 0. The decrease is a one-axis convexity fact. It holds for
  every positive transfer spectrum and says nothing about (Sigma-2) in four dimensions. I chose a control
  that could not fail. It is reported as no evidence.
- G4 (information). s2 is nondecreasing in beta at fixed D on the whole grid (0 failures in 72 steps). In two
  dimensions this is again structural (every ratio I_n/I_1 increases with beta); it does not address the
  four-dimensional unknown of row 2214.
- G5 PASS. 200000 random spectra with a <= 1/100: no violation; max theta/a = 0.50252 (bound 0.51015),
  max a/theta = 2.000000 (bound 2).

## 4. Proved statements

**Lemma E (the entrance is a thermal-sum statement, two-sided). PROVED (hand; arithmetic kernel-checked,
section 8). Not checked by another model.** Let x be any periods (all >= 3) with A(x) <= 1/100. Then

    (9801/5000) W(x) <= A(x) <= 2 W(x),

where W(x) = 8 theta_0 + 4 theta_1 + 2 theta_2 + theta_3 and theta_j is the full thermal sum of the transfer
in direction j+1 at period x_{j+1} on the spatial box of x_j. So, on the cube D^4:
W <= 1/200 implies the entrance at D, and the entrance at D implies W <= 50/9801 < 1/196. The two thresholds
differ by the factor 10000/9801 = 1.0203 only. In particular theta_0 <= 1/1568 on the cube D^3 at
period D is NECESSARY, next to the sufficient theta_j <= 1/3000 of row 2214.

Proof. Fix one term a = a_{j+1}(x_j) = -log P, P = sum_i p_i^2, p_i the normalized weights
lambda_i^t / Tr T^t with multiplicity, p_0 the largest. (i) P >= p_0^2 gives a <= -2 log p_0 =
2 log(1 + theta) <= 2 theta (row 2214 L127-130, CITED and re-derived). (ii) All terms of A are >= 0, so
a <= A <= 1/100. P <= max_i p_i = p_0, so p_0 >= e^{-a} >= 1 - a >= 99/100. Also
sum_{i>=1} p_i^2 <= (1 - p_0)^2, so 2 p_0 (1 - p_0) <= 1 - P = 1 - e^{-a} <= a. Hence
theta = (1 - p_0)/p_0 <= a/(2 p_0^2) <= (5000/9801) a. Weight the four terms by 8, 4, 2, 1 and add. QED

The proof uses only positivity of the transfer weights. It holds for every model of row 2214's class.

**Corollary E1 (flux ledger, necessary). PROVED given the cited identities.** If the entrance holds at D, then
on the cube D^3 at period D: rho <= theta_0 <= 1/1568 (1 + theta = e^X (1 + rho), X >= 0; row 2214 L134-139, L146-148,
CITED). With 1 + rho = 8 Z / sum_tau Z^tau (row 2214 L157-161; ARGUED there, CITED here), the seven temporal
twists obey sum_{tau != 0} (1 - Z^tau/Z) = 8 rho/(1 + rho) <= 1/196.

**Corollary E2 (vacuum ledger, necessary). PROVED given row 2214 section 3 and (2).** If the entrance holds at
D, then V(D) = 2D [8 log lambda_0(D) - log lambda_0(2D)] <= 21/2000.
Proof. Phi_2 = V + N + C exactly, N >= -X_{2D}(2D), C >= -log(1 + rho_{2D}(2D)), so
V <= Phi_2(D) + log(1 + theta_0(2D)). Row 2214 (2) gives A((2D)^4) < 70/10^4, so 8 a_1 <= 7/1000 at 2D and
Lemma E gives theta_0(2D) <= (5000/9801)(7/8000) < 1/2000. QED
In thermodynamic words (ARGUED): V/(16 D^4) is the pressure of the theory at temperature 1/D on the cube,
above its value at temperature 1/(2D). The entrance forces it below 6.6e-4 in units of T^4. Free photons
have 1.675 per U(1) factor (G1).

**Corollary E3 (the neutral half needs h near 1, not "one h"). PROVED given row 2252 (10), CITED, unchecked.**
On the cube, q^D <= theta_0, q the neutral excited ratio. So the entrance at D implies 1 - q^D >= 1567/1568,
hence g(D) >= 1567/1568 in (10) and g_B(D) >= C_delta^{-3} (1567/1568). The neutral part that the entrance
makes necessary is (9) with h at its maximal value up to the comparison constant, at the SAME side r' = r.

## 5. What this says about the brief's "neutral half" (finding for the lead)

The brief accepts "(9) on all four boxes with one h and one r' independent of k". With h and r' free, this
statement is scale-blind. It does not carry the gap.

- ARGUED (from row 2252's own PROVED rotor formula, L200). For the abelian Cartan rotor in s spatial
  dimensions the inertia is I = beta n^(s-2). At s = 3 the reading cos(2 alpha) has ratio exp(-2/beta) at
  time n. This is a constant below one at fixed beta. With G2 (photon ratio e^{-2 pi}) the Gaussian abelian
  model in four dimensions passes (9) with a fixed h at every n. So (9) with a free h does not fail T2 at
  the Gaussian level. A proof for compact Wilson U(1) would need control of monopoles; not done.
- ARGUED, literature from memory (Luescher 1983, van Baal; not re-read in this run). For SU(2) on a box of
  small physical side r', the neutral gap times the side is about c g(r')^(2/3) > 0, with g the running
  coupling at the box scale. It is k-independent. So (9) with a small h is expected to hold at every r' > 0,
  including boxes where the entrance fails by a large factor (flux sectors degenerate, rho near 7; row 2214
  section 5, ARGUED there).
- Consequence. A proof of (9) with some small h at some small r' would not "leave only the charged half".
  It would leave the neutral multiplicities (row 2252's own example, L171), the vacuum ledger, the charged
  half, and the whole distance from h to 1567/1568. The neutral statement that is half of the entrance is
  Corollary E3. I recommend that later briefs fix h >= 1 - 1/1568 (or the trace form theta_neutral <= 1/1568)
  at r' = r. This is a statement about the brief, not a K of any row.

## 6. The mechanism (Sigma): where it stands

- (Sigma-E): Lemma E. PROVED.
- (Sigma-C): row 2206 / row 2214 (2). CITED (row 2206 is checked by Opus per the brief).
- (Sigma-1), the ultraviolet anchor: Phi_2(r_0 L^k; beta_k) <= S_max for all late k at one small r_0.
  GUESSED to follow from ultraviolet stability in Balaban's form, because the volume-proportional vacuum
  counterterm cancels exactly in 16 F(D) - F(2D) (the two sides have the same number of sites, links and
  plaquettes). I did not read the release's stability statement or Balaban's theorem in this run. The
  expected size is S_max ~ 15 [(3/2) log beta_eff + log 8] + 3 x 25 (row 2214 section 5, CITED; G1).
- (Sigma-2), the infrared step: from s <= S_max at r_0 to s <= 1/100 at 2^J r_0 with J independent of k.
  NOT PROVED at any coupling. No new idea for it came out of this run.

Honest position of (Sigma) in the record. It is row 2214 section 5 ("direct crossing") in other words. Row
2214 already showed that no argument from transfer positivity and the defect value bounds J (spectator
model). This run adds Lemma E, E1-E3, the abelian numbers G1-G2, and section 5. It adds no step toward
(Sigma-2).

Two facts any proof of (Sigma-2) must respect (ARGUED):
1. The sign is not structural. In two dimensions the decrease is convexity in the area (G3). In four
   dimensions a scale-invariant model has s(2D) = s(D) (G1, G2), and an infrared-free one has s increasing
   (five-dimensional rotor: inertia beta n^2, row 2252 L200). The decrease is the sign of the beta function.
2. The size of the effect is small at the weak end. With s ~ (45/2) log beta_eff + const, one doubling
   lowers s by about (45/2) g_1 log 2 / beta_eff = 5.8/beta_eff. At order g^0 the SU(2) box is three copies
   of the abelian Gaussian model and does not move at all. A mechanism must resolve a change of order
   1/beta_eff in a free energy difference whose bulk parts are of order D^4 beta. This agrees with the
   record's order-g^0 failures (rows 2244, 2256, CITED from the brief).

## 7. Tests T1-T5 for (Sigma)

- T1 (strong coupling). PASS by the record, not by a new step: for beta <= 0.816009490 and large even D the
  entrance holds (yardstick; row 2252 L187), so s <= 1/100 and (Sigma-C) applies. (Sigma-2) is not needed there.
- T2 (4D compact U(1), weak coupling). FAILS, as required, at (Sigma-2): no decrease under doubling. Named
  ledgers at the Gaussian level (GUIDE): vacuum V -> 25.1 against the necessary 21/2000 (E2); photon
  theta_0 -> 0.0266 against 1/1568 (Lemma E); toron term (45/2) log(2 pi beta) (ARGUED). Not a proof for
  compact Wilson U(1).
- T3 (5D SU(2), weak coupling; heuristic). FAILS at (Sigma-2) with the opposite sign: the toron inertia
  beta n^(s-2) grows with the box for s = 4, so the toron part of s grows like log(beta D).
- T4 (twins of rows 1948, 1953). They fail the entrance at every D >= 3 (CITED from the brief), so by Lemma E
  their W stays above 1/200 on every cube; (Sigma-2) fails for them. T4 also asks for the property of the
  Wilson weight that the mechanism uses and the twins lack. (Sigma) has no proof of (Sigma-2), so it uses no
  such property. I cannot name one. The record's candidate is log-affinity (row 2252). On this test (Sigma)
  does NOT meet the standard of a valid mechanism.
- T5 (inversion-odd word of row 2247). W is a full trace. A state created by the six-link odd word enters
  theta_j with its own weight (lambda/lambda_0)^D, whatever its overlap with single plaquettes. So a proof of
  W <= 1/200 would control it with no separate step. The mechanism has no such proof.

Kill rule. (Sigma) does not pass T2, T3 or T4 by error: it has no proof at all of the step that would
separate them. It is not a K3 of a proof style. It is an unproved reduction, and by rule 13 (d) it is not
progress.

## 8. Lean (Mac mini, folder "/Volumes/SANDISK SSD/lean-replay/r2262")

File R2262LemmaE.lean (copy in cmtei-boxgap-fable/). Lean 4.36.0 (arm64-apple-darwin24.6.0, commit 611c1...),
command ~/.elan/bin/lean -j1 -M 4000 R2262LemmaE.lean, exit 0, free memory 67 percent at start. Init only,
plain decide, no sorry, no native_decide. The kernel checked ONLY these cleared-denominator facts over Nat:
2*99*99*5000 = 9801*100*100; 5000*196 < 9801*100; 5000*1568 < 9801*800; 70*1000 = 7*100*100;
5000*7*2000 < 9801*8000; 2000+100 = 21*100; 8*196 = 1568. Output, verbatim:
```
'e_const' does not depend on any axioms
'e_W_bound' does not depend on any axioms
'e_theta0' does not depend on any axioms
'e_contract' does not depend on any axioms
'e_theta0_2D' does not depend on any axioms
'e_casimir' does not depend on any axioms
'e_twist' does not depend on any axioms
```
The analytic steps of Lemma E and E1-E3 (P <= p_0, the tail square bound, 1 - e^{-a} <= a, e^{-a} >= 1 - a,
the ledger identity) are hand proofs. The kernel did not check them.

## 9. First unproved step

(Sigma-2), exactly: there are a physical side r_0, a bound S_max and an integer J such that, for infinitely
many k, Phi_2(r_0 L^k; beta_k) <= S_max implies Phi_2(2^J r_0 L^k; beta_k) <= 1/100.
Said plainly, as rule 13 (d) requires: given (Sigma-1) this IS the entrance at r = 2^J r_0. It is an
equivalent restatement, not a weaker step. I found no weaker one. I did not attack (Sigma-2) three ways; I
found no way to start that the record has not already closed (structural: row 2214 section 4; coupling
step: row 2259 section 6; order g^0 references: rows 2244, 2256).

## 10. Labels

- Lemma E: PROVED (hand; arithmetic CHECKED by the Lean kernel; G5 guide). E1: PROVED given row 2214 L134-139, L146-148
  and L156-160 (the twist form is ARGUED there). E2: PROVED given row 2214 section 3 and (2). E3: PROVED given
  row 2252 (10) (Codex, unchecked).
- G1-G5: GUIDE (floating point). G3 is vacuous by a convexity argument found after the run (PROVED, one line).
- Section 5 (scale-blindness of (9) with free h, r'): ARGUED; the Luescher small-volume gap is cited from
  memory and was not re-read.
- (Sigma-1): GUESSED. (Sigma-2): OPEN. The thermodynamic reading of E2, the toron coefficients 45/2 and 5.8:
  ARGUED from row 2214's cited one-loop count; not derived here.
- No statement about SU(2) Wilson at a named coupling or scale was proved in this run.

RESULT: The entrance is not proved, its neutral half is not proved, and no inequality for SU(2) Wilson at a named coupling or scale is proved. PROVED by hand (arithmetic kernel-checked in Lean 4.36.0, seven Nat facts, no axioms; not checked by another model): Lemma E, for any positive-transfer cubic model with Phi_2 <= 1/100, (9801/5000) W <= Phi_2 <= 2 W with W = 8 theta_0 + 4 theta_1 + 2 theta_2 + theta_3 the weighted full thermal sums on the four boxes, so the entrance at D is the statement W <= 1/200 up to the factor 1.0203; necessary consequences of the entrance at D: theta_0 <= 1/1568 on the cube, total temporal twist deficit <= 1/196 (given row 2214's twist identity), vacuum (Casimir) ledger V <= 21/2000 (given row 2214 section 3 and (2)), and neutral crossing constant g(D) >= 1567/1568 (given row 2252 (10)). FINDING for the brief (ARGUED): the "neutral half" with a free h and r' is scale-blind (the Gaussian abelian model passes it at fixed beta by row 2252's own rotor formula, and small SU(2) boxes are expected to pass it), so proving it would not leave only the charged half; the half that the entrance needs is h >= 1567/1568 up to the comparison constant at r' = r. GUIDE: free photons keep V = 25.1 and theta_0 = 0.0266 at every box size (T2 fails at the vacuum and thermal ledgers, as required); the two-dimensional SU(2) control passed but is vacuous (one-axis convexity). FAILED: the mechanism (Sigma) (Phi_2 as a running coupling, ultraviolet anchor plus a k-uniform number of doublings) is row 2214 section 5 again; it has no proof of its infrared step, names no Wilson property against the twins (T4 not met), and is not progress under rule 13 (d). First unproved step: (Sigma-2), from Phi_2 <= S_max at r_0 L^k to Phi_2 <= 1/100 at 2^J r_0 L^k with J independent of k on infinitely many k; given the ultraviolet anchor this is the entrance itself, an equivalent restatement, and I found no weaker step.
