# Check 2503: independent check of plan-B-astra63.md (row 2502, question B) against its brief B.txt

Checker: Claude (model id claude-fable-5-2), one session, 2026-12-18/19. Not the author of INPUT (author: gpt-6.3-astra, max effort, row 2502).
Status: DONE. This file was written as the check proceeded. The RESULT line is last.

Labels: PROVED (complete written proof in this file), CHECKED (by this checker; the method is stated), ARGUED, GUESSED, CITED (file and line).
Verdict words per claim: HOLDS, FAILS, OPEN. "HOLDS" always means "at the stated scope and conditional on the named inputs".
A float computation is a guide only and is marked GUIDE.

Names. LANE = ~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030. INPUT = LANE/library/plan-B-astra63.md (856 lines).
BRIEF = LANE/ym4d-plan-2498/B.txt. PLAN = LANE/library/next-plan-astra63.md. BLD = LANE/ym4d-fresh-attack-astra63/build.md.
"INPUT:n" is a line number of INPUT; "(n)" is an equation number of INPUT unless a file is named.

## 0. Sources read (primary files)

Pins. Lane clone tip 6b5b0ef8c (row 2501 commit). BLD SHA-256 recomputed by me: 0632697f3404976c0d5ceb8c90bfcf9053f34d29fe43932c33266d7ef00d846d
(equal to the value at INPUT:13 and PLAN:46). Outside thread read with git show at 45d75281d24b796f54f64a754a2e62fda690f4b4.

Read in full: my brief (check-2503/BRIEF.txt); BRIEF (B.txt, 21 lines); committee-Y/BRIEF-2502.txt (43 lines); INPUT (all 856 lines);
PLAN (all 510 lines); the four Lean files and logs in LANE/ym4d-plan-B-2502/.
Read in part: the check of PLAN, library/next-plan-astra63-check.md (row 2499): lines 1-172, 271-322, headings, RESULT line.
BLD ranges read: 8044-8062 (Lemma 172), 8085-8115 (history hypotheses, (493)-(496)), 8405-8430 (sec. 67, (509)), 8984-9050 (Theorems 210, 212, (540)-(543)),
16030-16075 ((974), Lemma 455), 16120-16215 (Lemma 458 (979), Lemma 460 (981), Theorem 461 (982), Lemma 463), 18200-18225 (sec. 256),
18276-18400 (Theorem 537 (1119)-(1123), Lemma 538 (1124), Theorem 539 (1126)), 26640-26700 (Theorem 794, (1689)), 34500-34540 (sec. 592),
45670-45690 ((2983) slope), 52470-52530 ((3459)), 55119-55160 (Theorem 1731, (3615)). More ranges are listed where they are used.
Record: FINISH.md rows 2453, 2468, 2469, 2471 (status of BLD and of the witness re-selection); library/check-november-pressure-carbon.md:300-376 (row 2480).
Outside thread: followup/force62.md:1-45; followup/rare55.md:55-90. Lane: library/cmtey-crux-astra63-mini.md:487-516.

Not read before my verdict was fixed: FINISH.md rows 2502 and 2503, and any other file that judges INPUT. (One exception, unavoidable in a search:
a grep for the check status of BLD inputs showed a fragment of row 2501, the check of run A, a different return. It lists BLD inputs
"with no check on record". I verified that list myself in section 9 below; I do not rely on the fragment.)

Further sources read while the analytic sections were written. INPUT was read a second time in full (all 856 lines) for the line
references. BLD: 1634-1646 ((104)), 3178-3187 (Lemma 62), 8085-8115 and 8405-8428 (hypotheses, S, (509), Corollary 185) again,
8984-9050 again, 12195-12202 (symmetries on rectangles), 16155-16214, 18205-18222 (section 256 setting), 18352-18396,
26640-26700, 45668-45690, 52485-52512. Record: FINISH.md lines 2576, 2577, 2578, 2583, 2588 (rows 2468, 2469, 2471, 2476, 2480).
PLAN:9-20, 188, 252, 254, 429. Check of PLAN: lines 146-160, 208-218, 281, 286, 398-416. B.txt again in full.
Release copy on the Mac mini: OpenAI-YM-20261104/lean/YM/RG/History.lean:105-128.
After the verdict of section 2 was written I read FINISH.md rows 2502 and 2503. Row 2502 repeats INPUT's own RESULT line and says
"Unchecked until row 2503". It contains no verdict on INPUT. It changed nothing in this file.

## 1. Exact finite computations (done first; analytic sections follow)

### 1.1 Lean 4.36.0 kernel, checker's own statements

File: ~/ym4d-lead/check-2503/work/lean/Check2503.lean (SHA-256 prefix d1edbb3023b612c1), run on the Mac mini in
"(SSD)/lean-replay/check-2503/". Command: `ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 Check2503.lean`
(the machine default is 4.37.1, so the 4.36.0 toolchain was selected by name; `lean --version` printed 4.36.0).
Memory before each job: 71 percent free. No other Lean job was running. No native_decide, no sorry.
The statements were written by me from INPUT's text (equations (8), (13), (29), (32), sections 7.4, 7.5, 8.1, 10, 12), not copied from
INPUT's Lean files. Polynomial identities are over an arbitrary commutative ring and are closed by `grind` (a proof term, kernel checked);
arithmetic is cleared of denominators and closed by plain `decide` or `omega`.

Run 1 failed at one theorem, by my own error: I had typed a wrong integer (354) for the value of (a x b).(c x d) at a test point.
`decide` reported the proposition false. The correct value is -116. Run 2, after that one correction, exited 0. Verbatim output of run 2:

```text
'Check2503.eq8_commutator' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2503.commutator_vector' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2503.eq13_alternating' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2503.eq13_anchor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2503.eq13_trace' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2503.square_im' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2503.square_probe' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2503.eq29_dot' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2503.product_im' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2503.eq32_first' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2503.eq32_polarization' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2503.eq32_constant_at_point' depends on axioms: [propext]
'Check2503.cofactor_det' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2503.even_average' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2503.labels_27' does not depend on any axioms
'Check2503.pressure_factors' does not depend on any axioms
'Check2503.times_23' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2503.exponents_39' does not depend on any axioms
'Check2503.exponents_45' does not depend on any axioms
'Check2503.margins_10' does not depend on any axioms
'Check2503.counts_24' does not depend on any axioms
'Check2503.constants_47' does not depend on any axioms
exit=0
```

What the 22 theorems say (CHECKED by the Lean 4.36.0 kernel, statements by me):
- eq8_commutator: |A|^2 |B|^2 - phi(A B conj(A) conj(B)) = 2 |a x b|^2. For unit quaternions this is (8), INPUT:110-113.
- commutator_vector: AB - BA has scalar part 0 and vector part 2 a x b (INPUT:206).
- eq13_alternating, eq13_anchor, eq13_trace: the three identities of (13), INPUT:199-205, with the factor 1/2 cleared.
- square_im, square_probe: Im(W^2) = 2 phi(W) Im W and |Im(W^2) x v|^2 = 4 phi(W)^2 |Im W x v|^2 (the subroutine at INPUT:420).
- eq29_dot: phi(conj(D)E)^2 - phi(DE)^2 = 4 phi(D) phi(E) Im D . Im E. This is (29), INPUT:427-431, cleared of its denominator.
- product_im: Im(AB) = a0 b + b0 a + a x b (INPUT:206, 432, 485-489).
- eq32_first, eq32_polarization: both lines of (32), INPUT:476-483, including the constants 8 and 24. eq32_constant_at_point: one integer evaluation.
- cofactor_det: det(a1 x a2, a2 x a3, a3 x a1) = det(a1,a2,a3)^2 (INPUT:469). even_average: the cancellation of odd errors at INPUT:485-489.
- labels_27: (2^3 * 2^3)^4 = 2^24 (the factor in (27), INPUT:403-407). pressure_factors: 15/8, 3/2, 128 = 2*4^3 (INPUT:36, 40, 231).
- times_23: g + b/2 + 2w = b and 2g = b - 4w for g = b/2 - 2w (INPUT:315-321). exponents_39, exponents_45, margins_10: the exponent
  bookkeeping of (38)-(39), (45) and section 10.1 with R = beta^(1/200) (INPUT:604-612, 653-655, 720-725).
- counts_24, constants_47: the counts 6, 6, 18 (INPUT:347, 385) and the constants in the proof of (47) (INPUT:782-788).
The kernel checks these finite statements only. It does not check any limit, probability estimate or imported theorem.

### 1.2 Second data path for the identities: exact symbolic expansion

work/algebra_exact.py (sympy 1.14, integer and rational arithmetic only, log work/algebra_exact.log). CHECKED by me: all fourteen identities
(the twelve polynomial ones above, plus S(a,c;b,d) = 8[...] and the ratio 24 at an integer point) expand to zero identically.

### 1.3 Replay of INPUT's four Lean files (a replay, not an independent check)

I ran LANE/ym4d-plan-B-2502/{Frames,Gram,Margins,Sparse}.lean unchanged with the same command in
"(SSD)/lean-replay/check-2503/input-replay/". All four exited 0. The 17 axiom lines are identical to INPUT:835-851
(diff of the axiom lines against FramesFinal.log, Gram.log, Margins.log, Sparse.log is empty). INPUT's files use `grind` and `decide +kernel`,
which its footer allowed. Their statements are the same kind as mine: polynomial identities and arithmetic. INPUT:830 says so correctly.

### 1.4 GUIDE numerics on toy models (floating point; no proof role)

work/guide_exact_identities.py, log work/guide_exact_identities.log, one thread, nice 10. Expectations were written in the script before the run.
- (1) and A(p_X) = M(2b)/M(b)^2 on 200 random positive transfers: all held; max |A - e^(-D)| = 1e-15.
- (3) on 600 random two-slab configurations of a finite time circle: no violation (smallest slack 0 to rounding: the bound is attained).
- (27) on 2000 random labelled laws: A(labelled) <= A(labels dropped) <= (r0 r1)^4 A(labelled), no violation.
- (37) on 40 random finite laws: d/dz log A(p_z) equals the cosh expression to 3e-9 (finite difference), and log A -> 0 as z -> infinity.
- (47) on 3000 random laws: e = (1/2) e^(-D) E_W e^(-|h|) and e^(-D)/(8 e k) <= e <= e^(-D)/2, no violation.
- Bessel inputs of (24): I_{l+1}(z)/I_1(z) increasing in z for l < 60 at the tested z; scalar ratio m0(beta/2)/m0(beta) between 1.93 and 2.83 for beta >= 2.

### 1.5 GUIDE numerics for the reading recipes and for the chain behind (23) (floating point; no proof role)

work/guide_recipes.py (log guide_recipes.log), work/guide_strip23.py and guide_strip23_debug.py (logs of the same names).
- Section 7.5 recipe, end to end, 300 Haar samples: the framed link rotation is recovered from commutator readings alone
  (max error 2.7e-9) and the output does not change at all when any link or square lift changes sign.
- Section 8.1: the order-averaged readings equal q(a + s c, b + t d) up to an error that scales as 1/beta (beta = 1e2 ... 1e5), and (32)
  recovers (a x b).(c x d) with an error that scales as 1/beta.
- Chain behind (23) on finite toy transfers. First run: 7 cases, one comparison failed. In that case M(b-4w) - M(b) was below 1e-16,
  so the comparison was at the rounding floor and says nothing. Second run with spectral ratio 0.62 to 0.86: 30 cases. The three
  inequalities A(p_S) <= e^(-D), |A(p_S) - e^(-D)| <= 2 sqrt(2 l1), l1 <= 2 sqrt(M(b-4w)-M(b)) sqrt(M(b-4w))/M(b) held in all 30.
  The identity "squared L2 difference of one gap factor = M(b-4w) - M(b)" agreed to relative 1e-9 in 28 cases and to 6e-9 in 2 cases;
  in those two the right side (5e-8) is a difference of numbers near 1, and the discrepancy is one unit of double rounding (2.5e-16).

## 2. Verdict (fixed from the primary files before I read any verdict on INPUT)

1. B is OPEN. INPUT does not prove B and says so (INPUT:7, 708-716, 856). I confirm that statement.
2. I found no false statement in INPUT. One display omits a term that its own bound absorbs (section 4, item 18). No proof error found.
3. INPUT's main route (sections 1 and 7 to 13) gives exact representations of the same number C(t). Its inputs are the fixed-box heat
   bound (540), beta ~ log d_N on the matched family, positivity of the Wilson transfer, and the existence of the limits that define C(t).
   I re-derived the decisive steps (1), (3), (23), (24), (26), (27), (28), section 7.5, (37), (47), (16), (48), (49). They HOLD.
4. INPUT's other route (sections 2 to 6, result (15)-(16)) is a correct chain of deductions as far as I checked it, but it rests on
   upstream statements of BLD that have no check on record ((1126), (974), (979), (981), (1120), (1124), the one-coordinate bound at
   BLD:9083-9091, and the schedule condition S, which is cited from the release and not replayed).
5. The step that INPUT calls the first unproved step, (44), is B itself. I PROVED both implications (section 8). It is an equivalent
   form on the same class. It is not a reduction and not a weakening. INPUT says the same (INPUT:716).
6. What the result buys on the common construction: it fixes WHERE the thermal coefficient is carried, and it gives no inequality on
   HOW LARGE it is at any scale. The main-route theorems are identities for C(t), whatever its value. Their finite-lattice steps
   hold verbatim in a 5D nonabelian comparator that is expected to radiate (scope test, 7.3). So nothing here moves either
   endpoint of B.
7. No hidden assumption of INPUT excludes massless radiation (section 6.7).
8. One simplification that I found: (1689) is not needed for (16), for the independence of the reference length, or for (48)-(49)
   (section 5.2). The main route and these quantifier results therefore do not depend on that unchecked theorem.

## 3. The target and INPUT's top-level claim

Target B (BRIEF, B.txt): on the OpenAI 4 November matched SU(2) Wilson family with BLD's selection and common limits, put
P(t) = t^4 p_1(t) = lim_{L->inf} (t/L)^3 log Tr exp(-t H_L), t_j = 2^j t_*, C_j = 2 P(t_j) - P(2 t_j)/8,
rho_J(E) = #{0 <= j < J : C_j in E}/J. Prove sup_{0<l<M<inf} limsup_J rho_J([l,M]) < 1.
A constant positive coefficient (radiation) must fail B. A coefficient that tends to infinity, or to zero, passes B.

INPUT's top-level claim (INPUT:7): "B remains open." It claims conditional theorems, an obstruction for one class of experiments, and
one open estimate (44). It claims no A witness, no reduction and no strict weakening (INPUT:7, 716).
Since B is not claimed and A is not claimed, the implication "A and B give the hypotheses of Theorem 1731" (PLAN, checked in row 2499)
does not apply to this return, and there is no witness compatibility to check.

## 4. Claim table

Format: number. INPUT lines. Claim. Assumptions. What I did. Verdict (label of my own statement).
"B0" means the retained background of section 8. "U-list" means the unchecked upstream list of section 9.2.

1. INPUT:19-32, (1). G(b) <= D(b) <= 2G(b) and G(b) <= I(X_0;X_1), with M(b) = Tr R^b, G = log M, D(b) = 2G(b) - G(2b), and
   opposite-slice density R^{b/2}(x,y)^2/M(b). Assumptions: symmetric positive transfer with strictly positive kernel (BLD:1637-1645).
   Complete proof in 5.1. HOLDS (PROVED).
2. INPUT:34-40, (2). C(t) = 2P(t) - P(2t)/8; 3P/2 <= C <= 2P; P(v) <= (v/u)^2 P(u); a constant p gives 15p/8 and fails B.
   Assumptions: existence of the limits on one extraction; (1689) for the constants 3/2 and the exponent 2.
   Proof in 5.2. HOLDS given (1689) (PROVED as a deduction). Without (1689) the weaker facts P <= C <= 2P and
   P(v) <= (v/u)^3 P(u) hold (PROVED in 5.2), and they suffice for every later use.
3. INPUT:44-55, (3). I_read <= G(g_0) + G(g_1) - G(b) for two slabs on one time circle. Assumptions: as item 1.
   Complete proof in 5.3. HOLDS (PROVED).
4. INPUT:59-67, the imported form (4). Faithful to BLD Theorem 539 with Lemma 463 pins and the "shorter distances" version
   (BLD:18356-18393, 16157-16212): compared by me line by line, scope matches (stopping level i-1 >= k, aligned rectangles with sides
   >= 2Q, pins on a prescribed subset of D_i, remote exterior coordinates of any level). The imported theorems have no check on record.
   Import is faithful (CHECKED by me). The imported statement itself: OPEN at this check (CITED, BLD author proof only).
5. INPUT:69-87, (5), (6). Removal of the fine levels at a cost C A e^{-c w}. Assumptions: (4); the one-coordinate density bound
   exp(+-C (b_i^cal)^2) (INPUT:67, BLD:9083-9091); S. I re-derived the deduction: chain rule over coordinates; each term is an expected KL
   between two one-coordinate laws; mean TV <= 2 C exp(-c w d_{i-1}^{delta/2}) from (4) at r_i = w d_{i-1}^{-delta/2};
   KL <= (integral of (p-q) log(p/q)) <= 4K d_TV for densities in [e^-K, e^K]; at most C A (1+w)^4 d_i^4 coordinates; the sum over
   i > k is <= C A e^{-c' w} because the d_i grow geometrically. HOLDS as a deduction (CHECKED by me); inputs in the U-list.
6. INPUT:89-99, (7). I(Y_D;Y_out) <= C_k u s^2. Assumptions: (6) at w = 1; the last-noise density bound; plaquette factorization;
   locality of the forward kernels. Deduction read and re-derived (collar, chain rule, separating shell). HOLDS as a deduction
   (CHECKED by me); inputs in the U-list.
7. INPUT:103-164, (8)-(11) and (9). Finite alphabet with a fixed noncommutativity threshold; I(Y_S;Z|V) <= C_k m e^{-c_k r}.
   Assumptions: (974), (981), Theorem 537, (979) of BLD; gauge covariance of the block kernel (release, RG/History.lean:111-119: the
   `gauge` clause of `BlockControl` is there; seen by me on the Mac mini copy); the rectangle version is BLD:12197-12201 and INPUT:107.
   (8) is Lean checked (1.1). The frame coordinates (INPUT:116-124) and the freeze argument (INPUT:136-158) were read line by line.
   I found no gap. I did not verify that argument to proof level, because it modifies BLD's local experiment (974), which I have
   read only in part. First line that I cannot support from primary files that I verified: INPUT:136 ("The only factors in the old
   history that read the last ordinary field are the final noise likelihoods given the input and tags").
   OPEN at this check (ARGUED by INPUT; no gap found by me; inputs in the U-list).
8. INPUT:168-176, section 5. The record R (flags, framed shapes, bridge bins modulo sign, cycle products of signs) has the same
   mutual information as the preliminary alphabet. Assumption: invariance of the law of U_k under vertex gauges of level k.
   Re-derived (gauge averaging gives fresh frames and a uniform Z_2 vertex gauge on the bridge signs; two sign assignments agree on
   all cycles exactly if they differ by vertex signs). HOLDS (PROVED given the gauge invariance, which is CITED).
9. INPUT:180-190, (12). Truncation of cycle data at conditional entropy cost C_k |V| e^{-c_k m}. Assumption: given the last input and
   tags, inactive flags on distinct cells are independent with probability <= p_k(eta) (last-step kernel). Read line by line
   (lattice-animal count; cycles of a rectangular grid are sums of squares; grouping by inactive component). No gap found.
   HOLDS at the depth of a line-by-line reading (CHECKED by me; not re-derived in full).
10. INPUT:194-210, (13) and the reading by trace differences. The three identities are in the Lean kernel (1.1: eq13_alternating,
    eq13_anchor, eq13_trace) and in the symbolic check (1.2). The determinant of the rows a, b, Im(AB) is |a x b|^2 = h. The abelian
    record is constant. HOLDS (CHECKED: Lean 4.36.0 kernel, statements by me).
11. INPUT:214-267, (14), (15), (17)-(19). C_j/2 - O(t_j^-q) <= P(t_j) - O(t_j^-q) <= F_j <= 128 P(t_{j-2}) + O(t_j^-q).
    Assumptions: items 1, 3, 5, 6, 7, 9; (540), (3459) and the common lengths hypothesis for the approximants.
    I re-derived the bookkeeping: I(A,V;B,W) = I(V;W) + I(V;B|W) + I(A;B,W|V) gives (17); (3) with both gaps >= t/4 gives (18);
    the three entropy comparisons give (19); t^3 u/s <= t^-q for s = ceil(t^(4+q)); t^3 w e^{-c_k m} = O(t^-q) for large K_q;
    128 = 2*4^3 and the lag is 2 because t/4 = t_{j-2} (Lean: pressure_factors). The space limit is taken at fixed observation size s.
    HOLDS as a deduction (CHECKED by me); it inherits item 7 (OPEN) and the U-list.
12. INPUT:238-241, 269-274, (16). d(C) = d(F). Lemma: a X_j - e_j <= Y_j <= b X_{j-d} + e_j with e_j -> 0 gives d(X) = d(Y).
    Complete proof in 5.11. HOLDS given (15) (PROVED as a deduction).
13. INPUT:276. A positive finite limit of P forces F_j between two positive constants; an abelian law gives zero for the same
    statistic; this does not exclude a radiative field encoded in the active data. HOLDS (PROVED from (15) and (13); the last
    sentence is a correct statement of scope).
14. INPUT:280-304, (22). C(t) = lim_L Lim^+-_ref (b/n)^3 [-log A(p_com)], and at fixed (t, L) every limiting unscaled cost lies between
    D(b) - 24 log 2 and D(b). Assumptions: (540); beta_N -> infinity; for constant w also liminf beta_N/log d_N > 0; t above Q.
    Parts: (23) INPUT:308-326 (proof 5.4); (24) INPUT:330-347 (proof 5.5); (26) INPUT:351-397 (proof 5.6);
    (27), (28) INPUT:401-414 (proof 5.7); section 7.5 INPUT:418-434 (proof 5.8). HOLDS (PROVED, conditional on (540) and on
    beta ~ log d_N).
15. INPUT:440-560, (30) with (31)-(35). The same limit for the binned table of bare links with one common blank outside
    [eta_0, T_0] and bins of mesh rho/sqrt(beta). Assumptions: as item 14. I checked line by line: (32) (Lean, constant 24);
    the order average (Lean even_average; GUIDE 1.5); (33) (linear combinations, Lipschitz inverse square root); section 8.2
    assertion 1 (one-link conditional density <= C beta^(3/2) re-derived in 5.9; chain rule over boxes; (24) for large coordinates;
    polynomial zero sets); the two realizations of the frames (5.9); the floor (35); the weight bookkeeping of the exchange (5.9).
    No gap found. HOLDS at the stated scope (CHECKED by me line by line; the main steps re-derived; the patch-probability bookkeeping
    of section 8.2-8.3 was read, not rebuilt from nothing).
16. INPUT:566-577, (36). A fixed unflagged replacement probability 1 - e^{-z_0} costs zero density; the remaining cost is C(t).
    Follows from item 15 with one more independent cause per edge, and 0 <= D_0 - D_{z_0} <= 24 log 2 + o(1). HOLDS (CHECKED by me).
17. INPUT:579-596, (37). D_0 - D_{z_0} = integral_0^{z_0} E_N, D_{z_0} = integral_{z_0}^inf E_N, with E_N >= 0.
    Complete proof in 5.10; GUIDE 1.4. HOLDS (PROVED). It is exact at every finite mesh.
18. INPUT:602-696, (38)-(42), (39). (b/n)^3 D_{z_+} <= C beta^{-1/3200}. Assumptions: (24); translation invariance; beta ~ log d_N.
    I re-derived section 10.2 in full (5.12): chi-square bound, posterior ratio exp(+-C u a_beta R^4), no alphabet factor, D <= 2I,
    exponent 1/3200 - 1/1600 = -1/3200 (Lean: exponents_39). Section 10.1 was checked line by line: (41), the width-one strip step
    (Jensen on the spectral moment formula; that formula was checked in row 2499), the projection bound R^(7/2), the placement, the
    conditional Gaussian step, the passage from (42) to (40). The margins are in Lean (margins_10).
    Remark: the per-face expansion at INPUT:651-655 also gives a term O(R^88/beta) (square of the remainder, times R^4 faces). INPUT's
    display C(R^67/sqrt(beta) + R^46/beta) omits it. It is smaller than R^67/sqrt(beta) because R^21 <= sqrt(beta). No effect.
    HOLDS at the checked depth (CHECKED by me; counting bounds such as "O(R^8) unit squares" were accepted as stated).
19. INPUT:700-706, (43). J(t) = lim (b/n)^3 integral_{z_0}^{z_+} E_N = C(t). From (36), (37), (39). HOLDS (PROVED as a deduction).
20. INPUT:708-714, (44). The open estimate. It is equivalent to B (proof 8.2). OPEN. INPUT labels it OPEN.
21. INPUT:716. Scope of the exclusions; "I claim no strict weakening." Accurate. HOLDS.
22. INPUT:720-746, (45). TV between (U_S, Y) and the product is <= C(m R^-2 + m^(3/2) R^(-1/4)) for m <= R^(1/6) predetermined links.
    Checked line by line: random grid, fraction of bad shifts, independence of box interiors given the boundaries (plaquette
    factorization), the O(R^(-1/2)) average of E|H_p|^2 per fixed face, a_e as a sum of at most C m entries, Cauchy-Schwarz m^3 R^(-1/2),
    Gaussian translation cost, gauge averaging at the end. Exponents in Lean (exponents_45). The bound tends to zero for
    m = o(R^(1/6)) = o(beta^(1/1200)); at m = R^(1/6) it is only bounded. INPUT states it this way (INPUT:725).
    HOLDS at the checked depth (CHECKED by me).
23. INPUT:750-765, (46). The same integral with these links revealed. Deduction from (45), section 10.2 and (37). Read; consistent.
    HOLDS at the checked depth (CHECKED by me).
24. INPUT:767. Negative conclusion for predetermined sparse exact links. HOLDS inside its stated class only (see 10.3).
25. INPUT:771-791, (47). lim (b/n)^3 log(1/e_N) = C(t) for the matching test at noise z_0, with e^-D/(8 e k) <= e_N <= e^-D/2.
    Complete proof in 5.13; GUIDE 1.4. HOLDS (PROVED given (36)).
26. INPUT:795-820, section 14, (48), (49). Independence of the reference length; d(C) = inf over limit laws of mu{C_0 in {0, inf}};
    the scale balance. Complete proofs in 5.14. HOLDS (PROVED; also without (1689), with 8 in place of 4).
27. INPUT:824-852, section 15. Lean record. Replayed with identical output (1.3). My own statements pass (1.1). HOLDS (CHECKED).
28. INPUT:856, RESULT line. It claims conditional theorems, 17 Lean lemmas, "I did not prove B", and names (44) as the first unproved
    step. Accurate, with the reading of item 20: (44) is B.

No claim has verdict FAILS.

## 5. Independent reconstructions

All proofs in this section are mine, written from the statements. Notation: R = T/lambda_1 on L^2 of one spatial link slice (product
Haar), R symmetric, R >= 0 as an operator, kernel R(x,y) > 0 continuous, top eigenvalue 1; M(b) = Tr R^b; G = log M; D(b) = 2G(b) - G(2b).
E_i >= 0 are the lattice energies, R = e^{-E}. phi is the scalar part of a quaternion; h(u) = 1 - phi(u); |1 - u|^2 = 2h(u).

### 5.1 (1) and the affinity of opposite rows. PROVED.

(a) M(b) = sum_i e^{-b E_i} >= 1 and M decreases in b. So G >= 0 decreases. D(b) - G(b) = G(b) - G(2b) >= 0 and 2G(b) - D(b) = G(2b) >= 0.
(b) On a time circle of even length b the two opposite rows have density p(x,y) = R^{b/2}(x,y)^2/M(b) (cut the trace at the two rows;
the kernel is real symmetric). Put k = sqrt(p) = R^{b/2}(x,y)/sqrt(M(b)) >= 0. As an operator k has norm M(b)^(-1/2). Let p_0, p_1 be
the marginals. Then <sqrt(p_0), k sqrt(p_1)> = E_p sqrt(p_0(x) p_1(y)/p(x,y)) >= exp(-I(X_0;X_1)/2) by Jensen, and it is at most
M(b)^(-1/2). So I(X_0;X_1) >= log M(b) = G(b).
(c) With the affinity (20), sqrt(p(x,y)p(x',y')p(x',y)p(x,y')) = R^{b/2}(x,y)R^{b/2}(y,x')R^{b/2}(x',y')R^{b/2}(y',x)/M(b)^2, so
A(p_X) = Tr R^{2b}/M(b)^2 = e^{-D(b)}. This uses R^{b/2}(x,y) >= 0 pointwise.
(d) A(p) is the Bhattacharyya coefficient of the two laws f = p(x,y)p(x',y') and g = p(x',y)p(x,y') on four lists. A separate kernel on
each side acts on f and g by one common kernel. The coefficient cannot decrease under a common kernel. So separate processing cannot
decrease A, and reversible processing keeps it. Also |A(p) - A(p')| <= 2 sqrt(2 ||p - p'||_1) (write A = <a, sigma a> with a = sqrt(p x p)
and use ||sqrt(F) - sqrt(F')||_2^2 <= ||F - F'||_1).

### 5.2 (2), and what survives without (1689). PROVED.

(b/n)^3 D(b) = 2 (b/n)^3 G(b) - (1/8)(2b/n)^3 G(2b). Along b/d_N -> t, n/d_N -> L, then L -> infinity, this tends to 2P(t) - P(2t)/8
when the two limits exist on the extraction. The 2b circle has the same coupling and the same n, so lambda_1 cancels exactly at every
mesh. With (1689) (t^2 p_1(t) nonincreasing for t > Q): P(2t) <= 4P(t), so 3P/2 <= C <= 2P, and P(v) <= (v/u)^2 P(u).
Without (1689): G(b') <= G(b) for b' >= b gives (b'/n)^3 G(b') <= (b'/b)^3 (b/n)^3 G(b), so P(v) <= (v/u)^3 P(u) for u <= v, and
P(2t) <= 8P(t), so P <= C <= 2P. Uses of (2) in INPUT and what they need:
- (15), first inequality: only C <= 2P.
- (16): only P <= C (to write F_j <= 128 P_{j-2} <= 128 C_{j-2}) and C <= 2P.
- Section 14, reference length: (lambda/2)^3 P(t_j) <= P(lambda t_{j-1}) <= lambda^3 P(t_{j-1}) replaces the squares. Same argument.
- (49): P_{j+1} <= 8P_j replaces 4. z = log(P_1/P_0) <= log 8, C_0/P_0 = 2 - e^z/8 in [1,2], and z -> log(2 - e^z/8) has second derivative
  -(e^z/4)/(2 - e^z/8)^2 < 0 for z < log 16. Jensen applies unchanged.
So (1689) only improves constants. Nothing in the main route, in (16), or in section 14 depends on it.

### 5.3 (3). PROVED.

Slab i has a_i time steps, incoming row x_i, outgoing row y_i. mu_i is the path measure with weight prod R(z,z') over the slab steps;
its endpoint kernel is R^{a_i}(x_i,y_i). The joint law has density R^{g_0}(y_0,x_1) R^{g_1}(y_1,x_0)/M(b) against mu_0 x mu_1.
Since R >= 0, |R^g(y,x)| <= sqrt(h_g(y) h_g(x)) with h_g(x) = R^g(x,x) and integral of h_g = M(g) (Cauchy-Schwarz for the form of R^g).
Put nu_0 = sqrt(h_{g_1}(x_0) h_{g_0}(y_0)) mu_0 and nu_1 = sqrt(h_{g_0}(x_1) h_{g_1}(y_1)) mu_1. The mass of nu_0 is
<sqrt(h_{g_1}), R^{a_0} sqrt(h_{g_0})> <= sqrt(M(g_1) M(g_0)) because R is a contraction; the same for nu_1. With Q_i = nu_i/|nu_i|,
the joint law P satisfies P <= (M(g_0)M(g_1)/M(b)) Q_0 x Q_1. So D(P || Q_0 x Q_1) <= G(g_0) + G(g_1) - G(b). The left side equals
I + D(P_0||Q_0) + D(P_1||Q_1) >= I. Separate kernels on the two slabs keep the product form of the reference and do not increase
the divergence. This gives (3) for any separate randomized readings. (The special case a_0 = a_1 = 0, g_0 = g_1 = b/2 reads
G(b) <= I(X_0;X_1) <= D(b/2).)

### 5.4 (23): the two full strips have the affinity of the two rows. PROVED, given (540).

Let v > 0 be the normalized Perron function of R (Jentzsch). K_a(x,y) = R^a(x,y)/(v(x)v(y)) is a reversible Markov density for
pi = v^2 dx. Let Q be the stationary K_1 path law on a strip of 2w steps. Its density against prod dz is prod R(z,z') v(first) v(last).
So the true law of the two strips has density f = K_g(X_0^+,X_1^-) K_g(X_1^+,X_0^-)/M(b) against Q x Q, with g = b/2 - 2w.
The comparison law "central rows from p_X, then each strip from Q given its central row" has density
f' = K_{b/2}(X_0,X_1) K_{b/2}(X_1,X_0)/M(b), and its affinity is exactly A(p_X) = e^{-D(b)} by 5.1(d).
For one factor: ||K_g(X_0^+,X_1^-)||_2^2 = M(2g); ||K_{b/2}(X_0,X_1)||_2^2 = M(b); the inner product closes the path and equals
M(g + 2w + b/2) = M(b). So the squared L^2 distance is M(b-4w) - M(b). Then
||f - f'||_1 <= (1/M(b)) sqrt(M(b-4w) - M(b)) (sqrt(M(b-4w)) + sqrt(M(b))).
For a fixed earlier time b' with b - 4w - b' > 0: e^{-(b-4w)E} - e^{-bE} <= 4wE e^{-(b-4w)E} <= (4w/(b-4w-b')) e^{-b'E}, so
M(b-4w) - M(b) <= (4w/(b-4w-b')) M(b'). Take b' = t' d_N with Q < t' < t. Then M(b') is bounded by (540) and 4w/(b-4w-b') -> 0 when
w/d_N -> 0. So A(p_S) = e^{-D(b)} + o(1) at fixed (t, L), t above Q. Temporal links inside a strip are a separate kernel of its rows
and do not change the affinity. Also A(p_S) <= A(p_X) by processing. (GUIDE: 1.5.)

### 5.5 (24): prescribed costly faces. PROVED.

One-bond multipliers. Haar in the angle is (2/pi) sin^2(theta) d theta and the zonal function of degree l is sin((l+1)theta)/((l+1) sin theta).
So the multiplier of convolution by e^{-beta h} on degree l is
(e^{-beta}/((l+1) pi)) integral_0^pi e^{beta cos theta} [cos(l theta) - cos((l+2) theta)] d theta = (e^{-beta}/(l+1)) (I_l - I_{l+2})(beta)
= 2 e^{-beta} I_{l+1}(beta)/beta > 0.
Ratio. F_j(z) = integral_{-1}^{1} e^{zx}(1-x^2)^{j-1/2} dx is proportional to z^{-j} I_j(z), and I_j' = I_{j+1} + (j/z) I_j, so
F_j'/F_j = I_{j+1}/I_j. This is the mean of x under the tilted density, and its derivative is the variance. So I_{j+1}/I_j increases in z,
and so does I_{l+1}/I_1. Hence m_l(beta/2)/m_l(beta) <= m_0(beta/2)/m_0(beta) <= C for beta >= 2 (m_0(z) = 2e^{-z}I_1(z)/z ~ c z^{-3/2}).
So 0 <= L_{beta/2} <= C L_beta in operator order.
Transfer. For a set S of faces of one orientation take one of its two axes as time. Then every face of S is a time-like plaquette.
T = V (tensor product of L_beta over bonds) P V with V the multiplication by the half spatial weight and P the gauge projection, which
commutes with the tensor product. Inserting exp((beta/2) sum_{p in S} h(U_p)) replaces L_beta by L_{beta/2} on the bonds of S.
So the modified step T_i satisfies 0 <= T_i <= C^{m_i} T. Trace Hoelder in the Schatten classes and eigenvalue ordering give
|Tr prod_i T_i| <= prod_i (Tr T_i^B)^{1/B} <= C^{sum m_i} Tr T^B. So E exp((beta/2) sum_{p in S} h(U_p)) <= C^{|S|}.
On the event, h(U_p) > H^2/(2 beta) for every p in S, so the probability is at most (C e^{-H^2/4})^{|S|}.
A general S has an orientation class with at least |S|/6 faces (Lean: counts_24). This gives (24) with c = 1/24, for every H > 0.
The exponent beta/2 enters only this moment. The coupling of the measure is not changed.

### 5.6 (26): conditional exchange in a strip. PROVED.

Setting. O_e = pi(U_e E_e) on the strip links, U_e = s_e o_e E_e^{-1} with a measurable lift o_e. Under product Haar and given O, the
s_e are independent fair signs and the E_e keep their product law (right translation, then disintegration over the two-point fibres).
The Wilson law weights this by the plaquette product. For a face p inside the strip, U_p = s_p V_p(E) with s_p = prod_{e in bdry p} s_e.
Split. f_p(s_p,E) = exp(-beta h(s_p V_p(E))) = m_p(s_p) 1{all four errors <= eps/sqrt(beta)} + residual, m_p the infimum over the four
small balls. Mark p with conditional probability residual/f_p, independently. An unmarked face has four small errors.
If the four errors are small and |1 - U_p| <= H/sqrt(beta), the mark probability is at most
beta [h(u') - h(u)] <= (beta/2) |u - u'| (2|1 - u| + |u - u'|) <= 8 H eps + 32 eps^2, because |u - u'| <= 8 eps/sqrt(beta).
Exceptional faces. Noisy case: marked, or |1 - U_p| > H/sqrt(beta). Noiseless case (no errors, no marks): phi(U_p) <= 0.
For l prescribed interior faces, Pr(all exceptional) <= kappa^l under the true law: each exception has one of three causes; one cause
covers l/3 faces; use (24), the independent errors (an edge lies in 6 faces, so l/18 distinct edges; Lean counts_24), or independent
uniforms below 8 H eps + 32 eps^2. kappa is small for H large, then eps and p_* small. Noiseless: kappa <= C e^{-c beta} by (24) at
H^2 = 2 beta.
Two copies. Fix the earlier readings P (central sign products and central errors already exposed). Draw two independent samples given
(O, P), with marks and exteriors. Each copy alone has the true law after averaging. d_p = s_p^(1) s_p^(2). The union is the set of faces
that are marked in a copy or have d_p = -1. Every face of the union is exceptional in at least one copy: if both copies are unmarked
and d_p = -1, the two unsigned products are within 8 eps/sqrt(beta) and the signed ones have opposite signs, so if neither were costly
then 2 <= (2H + 8 eps)/sqrt(beta), false for large beta; in the noiseless case U_p^(1) = -U_p^(2), so one scalar part is <= 0.
Join faces that share a vertex or lie in a common 3-cube. A prescribed connected set of m faces in the union has at least m/2 faces
exceptional in one copy, so the component of the tested location has size >= m with probability at most C e^{-c m}
(noiseless: C e^{-c beta m}); the count of connected sets is exponential in m. No conditional estimate is used.
The cochain. On a component C that fits in a box inside the strip (m a small multiple of w), let f be the indicator of the faces of C
with d_p = -1. The product of d over the six faces of a cube is 1, because d is the coboundary of s^(1) s^(2). The discrepant faces of
one cube lie in one component. So f is a closed mod-2 2-cochain with compact support on the lift Z^4. Primitive: a_1 = 0,
a_nu(x) = sum_{i < x_1} f_{1 nu}(i, x_perp). Then (da)_{1 nu} = f_{1 nu}, and (da)_{mu nu} = f_{mu nu} by telescoping the cube relations.
Beyond the support in direction 1, a is a closed transverse 1-cochain with compact support in Z^3, equal to dv with v = 0 outside the
transverse box (the exterior is connected). Subtract d(v 1{x_1 in the upper tail}). The result sigma has support in the box plus one
layer and d sigma = f.
The involution. Multiply both sign fields by sigma. Swap the two error values on every edge of a face of C. Swap the two marks on the
faces of C. Check of the weights. (i) A face of C: its sign products are exchanged (if d_p = -1) or equal (if d_p = +1), its four
errors and its mark are exchanged, so the pair of factors is exchanged. (ii) A face outside C that has a swapped edge: it shares a
vertex with C, so it is not in the union; it is unmarked in both copies, d_p = +1, and d sigma vanishes on it; its factor is the
constant m_p(s_p) in both copies before and after, because swapped errors are small in both copies. (iii) All other factors, all
faces that leave the strip, and the exteriors do not change. The union, hence C and sigma, is invariant, so the map is an involution.
It preserves the counting base of the signs and the product base of the errors. It keeps the pins: a pinned sign product has
d_p = +1 and a pinned error is equal in the two copies. It exchanges the target between the copies (a face of C with d_p = -1, or an
error on an edge of C). If the target is an error on an edge that touches no union face, swap that error alone; all its faces are
unmarked in both copies and keep their constant factors. If the target face has d_p = +1 the two answers agree.
Conclusion. For any test g in [0,1] of (target of copy 1, Z of copy 1), replacing the target by that of copy 2 changes the mean by at
most the long-component probability. The pair (target of copy 2, Z of copy 1) has the product of the conditional laws given (O, P).
So d_TV(L(target, Z | O,P), L(target | O,P) x L(Z | O,P)) <= C e^{-c m} in mean. The chain rule for TV over the O(n^3) central
readings gives (26). Z may contain the whole other strip, because the map moves nothing outside a box near the central row.
Dimension: the construction needs H^2 with compact support to vanish and a connected transverse exterior; true in 4 (and in 5) dimensions.

### 5.7 (27) and (28). PROVED.

Labels. For a joint law with labels i, j of at most r_0, r_1 values, let K_{ij} = sqrt(p(x,i;y,j)). A = ||K||_4^4 for the block kernel K
(Schatten 4-norm; A = Tr (K K^T)^2). The law without labels has kernel (sum K_{ij}^2)^(1/2) <= sum K_{ij} pointwise. Tr (K K^T)^2 is
monotone in the entries of a nonnegative kernel. So A(dropped) <= (sum ||K_{ij}||_4)^4 <= (r_0 r_1)^4 A. (GUIDE 1.4.)
Windings. Given O, the central errors and the central plaquette sign products fix the central row up to a flat sign field, that is a
vertex sign gauge and three winding signs. The pair law of the two rows is invariant under independent vertex sign gauges on each row.
So (B_X, three winding signs) and the full row are equivalent by separate kernels, and dropping 2^3 labels per side costs at most
(2^3 2^3)^4 = 2^24 (Lean: labels_27). This is (27).
(28). Lower: p_O is a processing of p_S, so A(p_O) >= A(p_S) = e^{-D} + o(1) by 5.4. Upper: draw from each O its reduced central row by
its own conditional law. By (26) used twice (first with Z = (O^1, B^1), then with Z = O^0), the pair is within TV 2 C n^3 e^{-c w}
(or e^{-c beta w}) of the true pair. So A(p_O) <= A(p_{B_X}) + o(1) <= 2^24 e^{-D} + o(1). The o(1) needs n^3 e^{-c w} -> 0 at fixed L:
w = K log d_N with cK > 3, or constant w with c w liminf beta/log d_N > 3. D(b) is bounded at fixed (t, L) by (540), so the errors stay
o(1) after the logarithm. (t/L)^3 24 log 2 -> 0 when L -> infinity. The order "refinement, then space" is needed and is the order of P.

### 5.8 Section 7.5: the commutator list has the affinity of the projective strips. PROVED.

The readings (21) do not change when a link changes sign. From (8) and Im(W^2) = 2 phi(W) Im W (Lean: eq8_commutator, square_probe),
chi(W) = phi(W)^2 is the ratio of the readings of (W^2, V) and (W, V), divided by 4, for an anchor V not parallel to W.
With positive scalar lifts of the squares, (29) (Lean: eq29_dot) gives a.b, then the signed phi(AB) = a_0 b_0 - a.b, then for each
transported square C the numbers c.a, c.b and c.(a x b) = Im(AB).c - a_0 b.c - b_0 a.c (Lean: product_im). So Im C is known in the
frame of (a, b, a x b). The two transported squares give the rotation Ad(U_e) between the two endpoint frames. The divisors and the
parallel cases are null sets at every finite mesh. So the list determines a representative M of the projective strip in the frames
F_v, and O = F.M. The pair law of the O's is invariant under independent Haar vertex rotations on each strip (gauge invariance;
conjugation-invariant errors). So the pair of O's has the law of independent Haar rotations applied to the two M's. This is a
separate kernel from the two lists. The lists are functions of the O's. So the affinities are equal. (GUIDE 1.5, test A.)
Items 5.4 to 5.8 give (22).

### 5.9 Section 8: the steps that I re-derived. CHECKED by me (see item 15 of the table for the depth).

(a) One-link density. Given all other links, U_e has density proportional to exp(beta <U_e, S>) with S the sum of 6 staples, |S| <= 6.
With kappa = beta |S| >= 1 the normalizer is at least Haar(ball of radius kappa^(-1/2) at the maximizer) e^{kappa - 1/2} >= c kappa^(-3/2) e^{kappa}.
So the density is at most C beta^(3/2) against Haar. Averaging part of the conditioning keeps the bound, so k links have joint
conditional density at most (C beta^(3/2))^k. In the chart U = (sqrt(1 - |x|^2/beta), x/sqrt(beta)) Haar is at most C beta^(-3/2) d^3x.
So a set of chart volume v in each of l disjoint boxes has probability at most (C^k v)^l. With (24) for large coordinates and
the zero-set property of nonzero polynomials this gives assertion 1 of section 8.2 (INPUT:505).
(b) Two realizations. F_v = D_v H_v^(-1/2) turns into g_v F_v under a gauge rotation g_v at v (cross products rotate; Lean
cofactor_det gives det D_v = det(a_1,a_2,a_3)^2 > 0). The tables are gauge invariant. So, given both tables, the F_v are independent
Haar rotations. The channel that uses fresh Haar rotations f_v therefore has the same Z law as the realization that uses the F_v.
In the second one, given the bare field, the Z_e are independent with the local likelihood L_e, which does not see link signs.
(c) Floor (35). If Z on the patch is intermediate and every patch link is close, then U is in the final safe set (assertion 2,
r < r_*), the centre is within alpha/sqrt(beta) of pi U_e, and d(Z_e, centre) <= (r - alpha + alpha)/sqrt(beta). So L_e equals its
floor v_r^(-1) there, and the residual is nonnegative everywhere.
(d) Causes. On a good true patch an edge is not close only if its ball draw lies in the outer shell of relative width 2 alpha/r; the
draw is c_e times a uniform ball element, independent of the field and of other edges. A marked measurement factor needs a bad true
patch at e or a non-close edge of its patch. A discrepant Wilson face is costly or marked in one copy. So prescribed lists of
union members have exponentially small probability under the true law, by assertion 1, the independent draws and (24).
(e) Exchange. Disintegrate Haar at fixed Z into projective coordinates and signs (lift nearest to a fixed lift of Z_e). Swap the
projective coordinates on the link supports of the component, swap its marks, and multiply both sign fields by sigma with
d sigma = the discrepant faces of the component. Weights: a member of the component exchanges its two factors. An unmarked factor
outside the component that touches a swapped link is unmarked in both copies (else it would be joined to the component); its weight
is its floor, which depends on the coordinates only through closeness indicators that hold in both copies; measurement factors
never see signs; a Wilson face outside the component has d sigma = 0 and equal sign products in the two copies. Pins are equal in
the two copies. So the proof of 5.6 applies and gives C n^3 e^{-c w}.
(f) Order of channels. A(p_S) <= A(L(T)) because T is a function of the strip; A(L(T)) <= A(p_Z) because Z is a separate kernel of T
(first realization); A(p_Z) <= 2^24 e^{-D} + o(1) by (e), 5.7 and the second realization. With 5.4 this is (30).

### 5.10 (37). PROVED.

p_z = prod_i [e^{-z} + (1 - e^{-z}) Pi_i] p_0, where Pi_i replaces letter i by a nu_i draw. Pi_i is a projection, so
d p_z/dz = sum_i (Pi_i - 1) p_z, and f_z = p_z(x,y)p_z(x',y'), g_z = p_z(x',y)p_z(x,y') obey the same equation with the sum over the
letters of the four lists. Use densities against the product of the nu_i; then Pi_i is self-adjoint and (Pi_i F)(s) = E_V F(s^{i,V}).
d/dz integral sqrt(f g) = (1/2) sum_i E_{s,V} [ sqrt(g/f)(s) (f(s^{i,V}) - f(s)) + sqrt(f/g)(s) (g(s^{i,V}) - g(s)) ].
The measure of (s, V) is symmetric under the exchange of letter i with V. So the first term equals E sqrt(g/f)(s^{i,V}) f(s), and the
whole is sum_i E_{s,V} sqrt(f g)(s) [ (1/2)(e^{-(h' - h)} + e^{h' - h}) - 1 ] with h = (1/2) log(f/g), h' = h(s^{i,V}).
Divide by A: d log A/dz = sum_i E_{W_z,V} [cosh(h_z(s^{i,V}) - h_z(s)) - 1] = E_N(z) >= 0. A(p_z) -> 1 as z -> infinity (independent draws).
Integrate. All entries are positive for z > 0, so the formula holds on (0, infinity) and at 0 as an improper integral. (GUIDE 1.4.)

### 5.11 The lemma behind (16). PROVED.

Let X, Y >= 0, a, b > 0, d >= 0 an integer, e_j -> 0, and a X_j - e_j <= Y_j <= b X_{j-d} + e_j. Put
out_V(l,M;J) = #{j < J : V_j not in [l,M]}/J and d(V) = inf_{0<l<M} liminf_J out_V(l,M;J). (Then B for V is d(V) > 0.)
(i) Fix l' < M'. For large j: X_{j-d} < l'/(2b) gives Y_j < l'; X_j > 2M'/a gives Y_j > M'. The two Y events are disjoint, and so are the
two X events (use a smaller lower threshold for X if needed; the implication stays true). Shifting an index by d changes a count by at most d. So
out_Y(l',M';J) >= out_X(l'/(2b), 2M'/a; J) - O(d/J), and liminf_J out_Y(l',M') >= d(X). Hence d(Y) >= d(X).
(ii) Fix l < M. For large j: Y_j < a l/2 gives X_j < l; Y_j > 2bM gives X_{j-d} > M. So out_X(l,M;J) >= out_Y(a l/2, 2bM; J) - O(d/J) and
d(X) >= d(Y). No tightness and no exchange of the two tails is used.
Use: X = C, Y = F, a = 1/2, b = 128, d = 2 (F_j <= 128 P_{j-2} + e_j <= 128 C_{j-2} + e_j by 5.2).

### 5.12 Section 10.2 and (39). PROVED as a deduction from (40) and the counts; (40) itself is at the depth of table item 18.

Let u = e^{-z_+}. A reported letter is the ideal letter with probability u and a nu_e draw otherwise, with fresh randomness. So its law
given any data is (1-u) nu_e + u Q, Q the law of the ideal letter given the data. For two data sets, relative entropy
<= sum (P - P')^2/P' <= 2 u^2 ||Q - Q'||_e^2, since P' >= nu_e/2; here ||r||_e^2 = sum r(v)^2/nu_e(v).
No alphabet factor: nu_e >= (1/2)(T_e)_*(q dV), so by Cauchy-Schwarz on each preimage
sum_v (P_F(v) - P_*(v))^2/nu_e(v) <= 2 integral (p_F - p)^2/q dV, which has mean <= C R^(-1/8) by (40).
From (42) to (40): |p_F - p| <= C beta^(3 m_0/2) and 1/q ~ beta^(-3 m_0/2) prod (1 + sqrt(beta)|1 - V_e|)^8, so
(p_F - p)^2/q <= C |p_F - p| W with W that product; then E integral |p_F - p| W <= (E integral |p_F - p|)^(1/2) (E integral (p_F + p) W^2)^(1/2)
<= (C R^(-1/4))^(1/2) C, by (24) for the moments of local loops.
Posterior. Given F (links outside the R-box, its boundary, the tree), reports whose ideal inputs are fixed by F cancel in Bayes'
formula. This includes every report of the other strip (distance > 10R). At most C R^4 reports remain. Each has likelihood ratio
in [1-u, 1+2u a_beta] against nu (nu >= 1/(2 a_beta)). So Q_{F,D}/P_F lies in exp(+-C u a_beta R^4), within exp(+-C/R).
Then E||Q_D - P_*||_e^2 <= 2 E||Q_{F,D} - P_F||_e^2 + 2 E||P_F - P_*||_e^2 <= C R^(-2) E||P_F||_e^2 + C R^(-1/8) <= C R^(-1/8).
Sum. Each of the O(n^3 (1+w)) chain-rule terms is at most C u^2 R^(-1/8). A >= (top singular value)^4 >= e^{-2I} by 5.1(b), so
D_{z_+} <= 2I <= C n^3 (1+w) u^2 R^(-1/8), and (b/n)^3 D_{z_+} <= C b^3 (1+w) e^{-2 z_+} R^(-1/8) = C beta^(1/3200) R^(-1/8) <= C beta^(-1/3200)
(Lean: exponents_39). The bound is uniform in the spatial size. It uses no upper bound on the pressure.

### 5.13 (47). PROVED, given (36).

Two hypotheses f and g with equal priors. The least error is e = (1/2) integral min(f,g) = (1/2) integral sqrt(fg) e^{-|h|}
= (1/2) e^{-D} E_W e^{-|h|}, h = (1/2) log(f/g). So e <= e^{-D}/2. Lower bound. E_W e^{h} = E_W e^{-h} = e^{D}, so with r = D + log 4,
W(|h| > r) <= 2 e^{D - r} = 1/2. Given (x,x') under W, y and y' are independent with the same law proportional to sqrt(p(x,y)p(x',y)),
and h = l(y) - l(y') with l(y) = (1/2) log(p(x,y)/p(x',y)). Take a third independent copy l_3. Let gamma be the conditional mass of
[l_3 - r, l_3 + r]. E gamma >= 1/2. Cut the interval into k = ceil(2r) + 1 parts of length <= 1. Two copies fall in one part with
probability >= gamma^2/k. So W(|h| <= 1) >= (E gamma)^2/k >= 1/(4k) and E_W e^{-|h|} >= 1/(4 e k). Hence
e^{-D}/(8 e k) <= e <= e^{-D}/2. D <= D(b) + o(1) <= 2G(b) <= 2CQ L^3 by (542), so (t/L)^3 log(8 e k) -> 0, and (36) gives (47).

### 5.14 Section 14. PROVED.

Reference length. A second grid is lambda t_j with 1 <= lambda < 2 up to an index shift. By 5.2,
(lambda/2)^3 P(t_j) <= P(lambda t_{j-1}) <= lambda^3 P(t_{j-1}) (squares with (1689)). Lemma 5.11 with lag one gives equal deficits.
(48). Let mu_J be the law of the shifted sequence seen from a uniform index in [0,J), in the compact space [0,inf]^(Z x coordinates),
and M the set of limit laws. Closed K = [l,M]: along a subsequence that realizes limsup_J mu_J(C_0 in K) and converges to mu in M,
limsup <= mu(K) <= mu(0 < C_0 < inf). Open (l,M): mu((l,M)) <= liminf mu_{J_k}((l,M)) <= limsup_J rho_J([l,M]); let l -> 0, M -> inf.
So sup_{l,M} limsup_J rho_J([l,M]) = sup_{mu in M} mu(0 < C_0 < inf), which is (48). It is an infimum; no minimizer is claimed.
Three classes. Each mu is shift invariant. The closed relations P_{j+1} <= 4P_j (or 8P_j) and P_j <= C_j <= 2P_j pass to mu.
{P_0 = 0} is contained in {P_1 = 0} and has the same mass, so zero holds at all shifts almost surely; infinity propagates backward
in the same way. On the finite class the identity C_j = 2P_j - P_{j+1}/8 holds, because the relation is closed among finite values.
(49). On the finite class with the conditional (stationary) law, xi = log(P_1/P_0) <= log 4. For the truncation tau_n to [-n,n],
E[tau_n(log P_1) - tau_n(log P_0)] = 0, and the truncated increment has the sign of xi and increases in absolute value to xi. Monotone
convergence gives E xi^+ = E xi^- < inf, so E xi = 0. The same for C. Then E log(C_0/P_0) = E log(2 - e^{xi}/8) <= log(15/8) by Jensen
(strict concavity, 5.2), with equality only for xi = 0 almost surely, that is P_j constant in j on almost every path.

## 6. Trace, aspect ratios, matching, coupling, dimension, limits, hidden assumptions

6.1 Full trace. M(b) is the trace over the whole slice space. T contains the gauge projection, so Tr T^b is the periodic partition
function with all sectors. INPUT uses no projected partition function (INPUT:436; confirmed: (23) and (28) use the full thermal
lists). The commutator record is blind to the centre, but its law is the pushforward of the SU(2) law, and the centre costs at most
24 log 2 before space opens (three winding signs per side). Consequence: every statement of INPUT is a full-trace statement. INPUT
selects no phase. The exposure of B to a coexisting radiative phase (check of PLAN, next-plan-astra63-check.md:151-157) is unchanged.

6.2 Aspect ratios. (540) covers boxes with all sides in [Q d_N, J d_N] at each fixed J, and (542) gives log M <= CQ L^3 for all sides
>= Q d_N (BLD:8990-8994, 9027-9034). INPUT works at fixed (t, L) with t above Q, then L -> infinity. It never uses a geometry with a
side below Q. The strips have physical thickness w/d_N -> 0, but they are observation windows inside the full torus, not geometries.
In section 6 the cube of side s = t^(4+q) is an observation window inside L >> s; the thermodynamic limit is taken in L at fixed s
(confirmed in the derivation of (19)).

6.3 Matching and same coupling. At each mesh every quantity uses the one bare coupling of the matched family. D(b) = 2 log Z(b,n) -
log Z(2b,n) at the same coupling and the same n, so the vacuum term cancels exactly before any limit. In (17)-(18) all G refer to
one spatial section and one coupling (INPUT:253; confirmed). The exponent beta/2 in (24) is a moment, not a coupling change.
(540) is uniform in the tuning period (BLD:8994). Route 1 uses auxiliary rectangles with the rules and the bare parameter of the
Q-cube (BLD:12197); that use is part of the U-list. No offset is taken (INPUT:17).

6.4 Dimension. Dimension enters as counts only: (b/n)^3; 1/8 = 2^-3; 128 = 2*4^3; 2^24 = (2^3 2^3)^4; six faces per link; six
orientations; H^2 with compact support on Z^4; R^4 faces in an R-box. No step uses a property that separates four dimensions from
five. This is why the scope test 7.3 goes through.

6.5 Order and uniformity of limits. The order is: refinement at fixed (t, L); then L -> infinity; then counting along j. This is the
order in the definition of P. Uses: (23) and (26)-(28) are at fixed (t, L); the error C n^3 e^{-c w} of (26) is not uniform in L and is
used before L -> infinity (INPUT:414 says that TV after opening space would not work; correct). (39) is uniform in L. (45) holds
before space opens. In (15) the errors O(t_j^-q) are after both limits. F_j needs a further common extraction of finite tables, or
the upper and lower limits; (15) and (16) hold for each choice. No exchange of the limits in t, L, N, z is used ((43): z_+ depends
on N and the integral is taken at finite N).

6.6 Compatible extraction. The main route needs the limit of (b/n)^3 D(b) along one sequence b_N and its exact doubles, with
t_j = 2^j t_*. That is the definition of C_j in BRIEF. Section 6 also uses the approximants ceil(t d_N) and floor(t d_N/4); their
admissibility is the common-lengths hypothesis of BLD (section 256 setting, BLD:18214-18219; (3459), BLD:52501-52507). The existence
of these limits is part of B0. It was not verified here. Row 2499 checked the normalization and "open first = refine first".

6.7 Is there a hidden assumption that already excludes massless radiation? No. Test of each input against a constant P = p > 0:
- (540), (542): upper bounds on the heat count. A radiation gas has a finite count per volume. BLD says so itself (BLD:9025).
- (1689): t^2 p_1(t) nonincreasing. p_1 = p/t^4 satisfies it.
- beta ~ log d_N: ultraviolet.
- (4), (1126), (974)-(981): decay of conditional laws of the finer history at fixed level, in units d_j^-delta. "No mixing of the
  retained field is in (4)" (INPUT:66). Correct by the statement of Theorem 539.
- (9), (26), section 8.3: conditional independence of data below the resolution (within-bin residuals, centre signs) given the
  coarse or projective record. These are rare-defect facts at weak coupling. They are not decay of correlations of the field.
- (24): local. (39), (45): Gaussian behaviour inside boxes of side beta^(1/200) lattice units; the Gaussian used is the massless one.
None excludes radiation. This agrees with the form of the conclusions: (22), (30), (36), (43), (47) are equalities for C(t),
whatever its value.

## 7. Controls

INPUT claims no step that discriminates toward B. The only discrimination it claims is this: in a commuting group the commutator
record is constant, while in pure SU(2) it carries all of C(t) (INPUT:194, 210, 276, 304, 716). I tested that step. The comparators
below are outside the matched class, so each is a scope test only. Statements about the phase of a comparator are ARGUED, not proved.

7.1 Maxwell, and 7.2 weak 4D compact U(1) (Coulomb phase: Guth; Froehlich and Spencer). A photon gas has constant P > 0, so B fails
there, as BRIEF requires. (1), (3), and the analogue of (24) hold for the U(1) Wilson transfer. (22) is false there: the record is
constant, the right side is 0, the left side is positive. Hypotheses that fail first: INPUT:432 (the anchors are parallel with
probability one, so the frames do not exist) and the fibre in section 7.3 (the unread part of a link is a continuous abelian
variable, not a centre sign, so the sign cochain argument has nothing to act on). Result: the step separates SU(2) from abelian
laws, as claimed.

7.3 Weak 5D SU(2) Wilson at fixed large beta. The proofs of (1), (3), (24), (26), (27), section 7.5 are valid verbatim on a 5D
torus (ten orientations, four winding signs, 2^32). So on such a lattice D(b) - 32 log 2 - o(1) <= -log A(p_com) <= D(b) + o(1)
whenever n^4 e^{-c beta w} is small and M(b - 4w) - M(b) is small. If that theory is in a Coulomb phase at weak coupling (expected;
no theorem is known to me), its D(b) has a radiation-like positive density, and the commutator channel carries all of it.
Missing hypotheses of the comparator: no matched refinement limit and no (540). Result: (22), (30), (36), (43), (47) do not
discriminate against nonabelian radiation. They cannot, because they are identities for C(t).

7.4 Coexistence twins (row 1953: a balanced two-stiffness law; a gapped phase coexists with a radiative phase). B fails there on
the full trace, while the one-phase target can hold (next-plan-astra63-check.md:151-157). INPUT proves nothing for that law. Its
proofs of (24) and (26) use the single Wilson plaquette weight; that is the first hypothesis that is not available. I did not
analyse the twin beyond PLAN's description. Result: INPUT neither uses nor supplies phase selection.

7.5 A spectator (an independent massless field beside the Wilson field). The full pressure is the sum, and B fails. (22) is false
for the product system: the commutator record reads only the SU(2) links. First failing steps: (23) and (28) need the strips to
contain all fields; INPUT:40 covers only a finite label, whose cost log k has zero density. Result: (22) is a theorem about pure
Wilson SU(2). Its content is that pure SU(2) has no sector outside the commutator data. It does not show that the commutator data
do not behave like a spectator gas.

7.6 A thin slab. (a) A geometry with a side below Q: (540) is not available; the bound on M(b') in (23) and the bound on D(b) in (28)
fail first. INPUT never uses such a geometry. (b) The width-one strip estimate inside section 10.1 (expected squared chord
<= C l/beta) is an exact Wilson estimate; row 2499 checked it; I re-derived its Jensen step. (c) Times t below Q are outside B.

7.7 Matter with a weak infrared fixed point (Banks and Zaks). B must fail there. INPUT has no statement there. Its first failing
hypothesis is the plaquette factorization of the weight (INPUT:361, 372-383, 729-731): the fermion determinant is not a product
of local positive factors, and the transfer in (24) is another operator. Row 2480 found no selectivity against this comparator in
the Theorem 1731 chain; INPUT does not change that, because it proves no bound on C.

Summary of the controls. The discriminating step separates pure SU(2) from abelian laws (7.1, 7.2) and from SU(2) with a spectator
(7.5). It does not separate pure SU(2) from nonabelian radiation (7.3), from a coexisting radiative phase (7.4), or from matter
with an infrared fixed point (7.7). INPUT says this itself (INPUT:276, 716).

## 8. Reduction table

8.1 The four items, on the very same class.
- B0 (retained): pure SU(2) Wilson, fundamental real trace, product Haar, periodic; the OpenAI 4 November matched family with BLD's
  selection; (540)-(543); beta in [b/2, 2b] with b = bbar + g log d_N, g > 0; positivity of the transfer; the limits P(t_j) on one
  extraction with exact doubles. Route 1 adds the U-list of 9.2.
- O (old input): B.
- N (new obligations): (44), a positive lower frequency, uniform over l < M, of scales with J(2^j t_*) outside [l,M], where
  J(t) = lim (b/n)^3 integral_{z_0}^{z_+} E_N(z) dz. Variants: d(F) > 0 by (16) (needs the U-list); the same deficit for the error
  exponents of (47).
- C0 (conclusion): B.

8.2 The implications. PROVED.
By (43), J(t) = C(t) on B0. B says sup_{l<M} limsup_J rho_J([l,M]) < 1, that is d(C) = inf_{l<M} liminf_J out_C(l,M;J) > 0.
N => C0: (44) gives liminf_J out_C(l,M;J) >= delta for every l < M, so d(C) >= delta > 0.
O => N: if d(C) > 0 take delta = d(C)/2; for each l < M, liminf_J out_C(l,M;J) >= d(C) > delta, so the count is >= delta J for all
large J, with a threshold that may depend on (l, M). This is (44).
So O <=> N on B0. The converse N => O is proved, so there is no failure of the converse and the weakening is not strict.
The same holds for the variants, by (16) and (47).

8.3 Reading under PLAN:252. This return is not a reduction and not a strict weakening. It contains proved lemmas on the actual
running family ((24), (26), (30), (36), (39), (45), (47)), each at its own scope. No proved implication toward B consumes them.
The line "what is proved toward the target" does not move. INPUT claims the same (INPUT:716, 856).

8.4 Conditional consequences against verification of the construction and S. All results of INPUT are consequences on B0. INPUT
verifies neither the construction (the release is cited; BLD:8409 "I did not run this Lean project") nor the schedule condition S
((509), Corollary 185, cited from release declarations, not replayed) nor (540) (see 9.1). INPUT says so (INPUT:17, 854).

## 9. Dependencies and their check status

9.1 The main route (sections 1, 7 to 13). Dependencies, each with its status on record.
- Positivity, symmetry and the trace formula of the Wilson transfer (BLD:1637-1645, (104)). A standard public result
  (Osterwalder and Seiler; Luescher). I re-derived the positivity of the one-bond kernel (multipliers 2 e^-beta I_{l+1}(beta)/beta > 0)
  and the symmetry of the kernel. Not an open dependency.
- (540), Theorem 210 (BLD:8990-9015), and (542), Theorem 212. Row 2469 (Gemini 4 Carbon, one session, FINISH.md:2577): the deductions
  (528), (530), (533), (534), (536), (537), (539), (540), (542) "HOLD, re-derived" on the re-selected witness; the re-selection
  (Lemmas 198 and 410; prose edits to about fifteen release files) was judged a missing Lean replay of correct edits; nothing was
  compiled. The Lean replay, row 2471, stopped and is not done (FINISH.md:2578). I did not re-derive (540). Examined once; replay missing.
- beta ~ log d_N. Hypothesis (493) (BLD:8089-8091: the actual parameter lies in [b/2, 2b], b = bbar + g log d_m, g > 0) and
  Corollary 185 (BLD:8411-8425), both from cited release declarations that BLD's author did not run. The exact slope (2983)
  (BLD:45677-45684, g = 88/(24 pi^2)) is needed only to choose the constant w in the noiseless version. No check of (2983) is on
  record (my search: FINISH.md lines 1-2609 do not contain "(2983)"). UNEXAMINED beyond BLD's own text.
- Existence of the limits P(t_j) on one extraction (BLD section 256, section 592, (3459), Theorem 961). BLD author proofs. Row 2499
  checked the normalization and the order of the two limits. Row 2480 used Theorem 961 as a condition. Existence: UNEXAMINED here.
- (1689): not needed (5.2).

9.2 The U-list for route 1 (sections 2 to 6). My own search of the record (FINISH.md lines 1-2609, that is rows up to 2501, and
LANE/library): "Theorem 539", "Theorem 537", "Lemma 460", "Lemma 463", "(979)", "(509)" do not occur in FINISH.md; "(1126)", "(974)",
"(981)" occur only in the line of row 2501, the check of run A, which lists them as not checked; in LANE/library they occur only in
the PLAN and run-A files. So I confirm the list: there is NO check on record of
- Theorem 539 (1126) with its "shorter distances" version, Lemma 538 (1124), Theorem 537 (1119)-(1120) (BLD:18276-18393);
- (974) with Lemma 455, Lemma 458 (979), Lemma 460 (981), Theorem 461 (982), Lemma 463 (BLD:16030-16212);
- the one-coordinate density bound of BLD:9083-9091 and the symmetries on rectangles of BLD:12197-12201;
- the proof of (1689), Theorem 794 (BLD:26662-26693).
The schedule condition S ((509), Corollary 185) is cited from the release and not replayed. All of these have the same author
(row 2453, gpt-6.3-astra) as INPUT. INPUT's use of them is therefore not an independent confirmation of them.
One citation I looked at in the release copy on the Mac mini: YM/RG/History.lean:111-119 does contain the structure `BlockControl`
with a `gauge` clause (density unchanged when the fine field is gauge transformed and the coarse field is transformed by the
restriction to coarse sites). That supports INPUT:107 on the release's own tori. The rectangle version is BLD's argument.

9.3 Dependencies that INPUT adds: none beyond 9.1 and 9.2. INPUT's own long arguments (sections 4.2, 8.2-8.3, 10.1, 12.1) have
this check and no other.

## 10. What the result buys, adverse items with pinned tests, usable fragment, first obstruction

10.1 What it buys on the common construction (all conditional on B0).
(a) Location. At every fixed t above Q, the whole coefficient C(t) is the two-wiring cost, and the error exponent of the matching
    test, of commutator data of bare links in two opposite strips of thickness K log d_N lattice units: with one finite window of
    the scaled reading, a common blank outside it, bins of mesh rho/sqrt(beta), and a fixed unflagged replacement probability.
(b) Two ends that carry nothing. The low-noise interval [0, z_0] and the high-noise end beyond z_+ have zero density; o(beta^(1/1200))
    predetermined exact links tested against the whole other strip carry nothing.
(c) Quantifiers. B does not depend on the reference length. Failure of B forces stationary scale laws with finite-class mass
    arbitrarily close to one and the balance (49).
(d) It buys no inequality for C(t), P(t), F_j or J(t) at any scale, and no bound on any frequency. Both endpoints of B are where
    they were. A radiative sector with constant positive coefficient remains consistent with every theorem of INPUT.

10.2 The four kinds of finding, kept apart.
- Counterexample to the target: none. Nothing here bears on whether B is true.
- Proof error: none found.
- Failure of one method: one proved obstruction, (45)-(46), for one class of experiments (10.3). INPUT also reports that two of
  its own estimates do not close (INPUT:13: summing rounding errors over the microscopic volume; the local law (40) over a growing
  range of noise). Those are statements about those estimates only.
- Open step: B, in the equivalent form (44).

10.3 Adverse items that the lead might act on, each with its exact test and scope.
R1. Do not count (16), (43), (44) or (47) as a reduction or a weakening of B. Test: 8.2 (both implications proved; equivalence).
    Scope: the class B0. This says nothing about other routes to B.
R2. Do not rely on route 1 ((5)-(19), (15), (16) for F) until the U-list of 9.2 has a check and item 7 of the table is verified.
    Test: 9.2 (record search) and table item 7 (first unsupported line INPUT:136). Scope: sections 2 to 6 only. The main route does
    not use them (INPUT:280, 854; confirmed in 9.1).
R3. Do not read (22), (30), (36), (43), (47) as evidence against radiation. Test: 6.7 and 7.3 (the proofs do not use the value
    of C, and their finite-lattice steps go through in a 5D nonabelian comparator). Scope: these five statements. They are
    identities for C(t).
R4. Do not extend (45)-(46) beyond its class. Its class: a predetermined set of at most o(beta^(1/1200)) exact links on one side,
    against the whole other strip, at fixed (t, L), and the letter array at noise z_+. It does not cover choices that depend on the
    field, macroscopic thin loops, or a number of readings proportional to the microscopic volume (INPUT:767 says this). It is not
    a statement that local observables cannot see the pressure: (30) shows that local commutator data see all of it.
R5. The conclusions of the main route hold "at the checked depth" for sections 8, 10.1 and 12.1 (table items 15, 18, 22): I checked
    them line by line and re-derived the main steps, but they have no formal check and no second checker. Scope: use as proved
    lemmas needs that caveat.
R6. Do not carry INPUT's noise statements over to question F (PLAN:160-170, one fixed heat time tau_0 on the bare links of a row).
    INPUT has three noise regimes: heat time tau <= c_0/beta_N on strip links, which keeps all of C(t) ((22), INPUT:296);
    replacement of binned edge letters with a fixed small probability 1 - e^{-z_0}, which keeps all of C(t) ((36); INPUT:575 says
    "It is not heat time for a bare link"); and retention probability e^{-z_+}, which is a negative power of d_N, where nothing
    is left ((39)). A fixed tau_0 lies between these regimes. Test: the hypotheses at INPUT:296, 566, 604-608. Scope: INPUT says
    nothing for or against F.

10.4 The exact usable fragment.
- (1) and (3): G(b) <= I(X_0;X_1) <= D(b/2), and the slab bound. PROVED here.
- (24): uniform bound for prescribed costly faces, for every H and every beta >= 2. PROVED here.
- (26): conditional exchange; the centre signs of a row are recovered from the projective strip up to C n^3 e^{-c w}. PROVED here.
- (27): the label lemma, factor (r_0 r_1)^4. PROVED here.
- (22), (30), (36), (37), (43), (47): the representations of C(t). (22), (37), (47) PROVED here given (540) and beta ~ log d_N;
  (30), (36) and hence (43) at the checked depth.
- (39), (40), (45), (46): the high-noise end and the sparse-link obstruction, at the checked depth.
- (16) lemma, (48), (49), independence of the reference length: PROVED here, without (1689).

10.5 The first remaining obstruction. It is B itself. In INPUT's form: a lower bound, uniform over 0 < l < M, on the frequency of
scales j at which (b/n)^3 integral_{z_0}^{z_+} E_N(z) dz, after the two limits, lies outside [l, M]. The integrand is a sum over all
letters of a refresh response under the tilted law W_z of the two wirings. At z = 0 and on the rows, W is the law of four rows on
the circle of period 2b (5.1(c)). The range of z grows like (3/2) log d_N. INPUT has no estimate of this integral between its
two ends, and neither have I. No statement in INPUT excludes that it tends to a positive constant.

## 11. Public work named

Wilson's lattice gauge theory. Positivity of the transfer matrix: Osterwalder and Seiler; Luescher. Jentzsch's theorem for the
Perron function. Trace Hoelder inequality in Schatten classes and Weyl's eigenvalue ordering. Peter-Weyl expansion of the Wilson
weight and modified Bessel functions (ratio monotonicity as in Amos). Bhattacharyya coefficient, Hellinger distance, data
processing, chain rules for mutual information and total variation, chi-square bound for relative entropy. Doob transform.
Poincare lemma with compact supports on the cubic lattice. Peierls-type counting of connected sets. Portmanteau theorem and
Jensen's inequality for stationary sequences. Controls: Stefan-Boltzmann radiation; Guth, and Froehlich and Spencer (Coulomb
phase of 4D U(1)); Banks and Zaks. The construction: the OpenAI 4 November 2026 release (OpenAI-YM-20261104 at c1bb5a5), used
through BLD; Balaban's block-averaging programme stands behind constructions of this type. The zero-noise identity
A(0) = e^{-D_B} also occurs in the outside thread (followup/force62.md:9-24 at 45d75281). No novelty or credit assessment is made.

## 12. Limits of this check

- One checker, one session, no formalization of any analytic step. The Lean kernel checked finite algebra and arithmetic only.
- Not re-derived: (540); the existence of the limits; the U-list; BLD's Theorem 961.
- Checked line by line with the main steps re-derived, but not rebuilt in full: section 5.1 (cycles), section 8.2-8.3
  (patch probabilities), section 10.1 (Gaussian step and its counting), section 12.1.
- Read line by line only: section 4 (frames and the freeze argument).
- Comparators in section 7 are not constructed; statements about their phases are ARGUED.
- I did not read FINISH.md rows 2502 or 2503 or any file that judges INPUT. During the record search I saw lines of
  library/plan-A-astra63-check.md (row 2501, the check of run A, a different return). I used them only as pointers and repeated
  the record search myself (9.2).
- I edited no repository. I committed, pushed and posted nothing. My files are this file and ~/ym4d-lead/check-2503/work/
  (scripts, logs, lean/), plus the folder "(SSD)/lean-replay/check-2503/" on the Mac mini.

RESULT: Check 2503 (Claude Fable 5.2, one session, not the author) of plan-B-astra63.md (row 2502). B is OPEN: INPUT does not prove B, says so, and I confirm it. No statement of INPUT is refuted and no proof error was found. PROVED here by my own re-derivation, conditional on (540), beta ~ log d_N and the existence of the limits: (1), (3), (23), (24), (26), (27), (28), the commutator-list equality of section 7.5 and hence (22); (37); (47) given (36); the lemma behind (16); (48), (49) and the independence of the reference length, these also without (1689). CHECKED line by line by me with the main steps re-derived but not rebuilt in full: (30), (36), (39)-(42), (43), (45), (46). Lean 4.36.0 kernel on the Mac mini: 22 theorems in my own formulation (quaternion and polarization identities with the constant 24, 2^24, 128, 15/8, the exponent margins), exit 0, axioms propext, Classical.choice, Quot.sound only; INPUT's 17 lemmas replay with identical output. FAILED: nothing in INPUT. Not established: route 1 ((5)-(19), (15), and (16) for F) rests on BLD (1126), (974), (979), (981), (1120), (1124), the one-coordinate bound and the unreplayed schedule S, none of which has a check on record, and its section 4.2 is OPEN at this check (first unsupported line INPUT:136). No reduction: (44) is equivalent to B on the same class (both implications proved), so there is no weakening. The result fixes where C(t) is carried (binned noisy SU(2) commutator data of two thin strips; nothing at the low-noise and high-noise ends; nothing in o(beta^(1/1200)) predetermined exact links) and gives no bound on its size or on any frequency. No hidden assumption excludes massless radiation; the finite-lattice steps of the main route hold verbatim in a 5D nonabelian comparator that is expected to radiate (scope test only); the discriminating step separates only abelian laws and a spectator. First unproved step: B itself in the form (44), a lower bound, uniform over 0 < l < M, on the frequency of scales at which lim (b/n)^3 integral_{z_0}^{z_+} E_N dz lies outside [l, M].
