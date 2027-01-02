# Line-by-line check of `gap-band-carbon.md` (Carbon round 5)

Checker: Claude Opus 5.5 (one reader). Source: `library/gap-band-carbon.md`
and `carbon5/` at lane commit ce0724f66.

## Plan

1. Read the note in full. Read `carbon5/BandStrongEdges.lean` theorem
   statements, the generator script and the JSON certificates.
2. Priority (1): Lemma 2.1, Theorems 2.3 and 2.4. Check the block criterion,
   the cited inputs (rows 836/841, 1840/1871, 1843/1853) against their
   source notes, the Delta W = 0 corner-pair geometry, and the exact
   certificates. Run the generator in a scratch copy with `python3 -I`.
   Recompute the key certificate values with exact rationals and proved
   Bessel enclosures by my own script.
3. Priority (2): Theorem 1.1 against `lean/gapchain/` (Offset.lean,
   PurIo.lean); Theorem 1.3.
4. Priority (3): Theorem 2.5, Theorems 3.1-3.3, Propositions 4.1-4.2.
5. Verdict line.

## Findings (written as I go)

### F0. Sources read (in progress)

- Note: all 460 lines read.
- Generator `carbon5/generate_and_verify_strong_edges.py`: all 808 lines read.
- Row 1840 note (`gap-strong-edge-neon.md`) lines 85-175: Lemmas 2L-W and 2L-J.
- Row 1854 note (`gap-strong-bigblock-astra62.md`) lines 1-200: §1-§5.1.

### F1. Lemma 2L-J(1) as cited (priority 1, input)

CITED, and the citation is faithful with one generalisation.
Row 1840 states Lemma 2L-J(1) with K = 12 staple intervals. The note uses
K = 64. The proof in Row 1840 does not use the value of K: it fixes the
interval of r_2 = |F_2| and maximises over intervals. A finer partition is
therefore the same lemma. Formula (2.2) equals Row 1840's a_11(0, q_2) with
a(0) = 1/4, c_mid = (e^{2 eps}+1)/2, d_rad = (e^{2 eps}-1)/2. The note
splits the joint bound into two separate maxima (c_self, c_cross). This is
an upper bound for each coordinate of the same coupling, because q_2 is
fixed by the conditioning field F_2. So the split is valid.

The formula M_a(R) = (R^2 a^2 + 4a - 1)/R^2 is the exact value of -a'(R)/R.
I derived it: with rho = I_2/I_1, rho' = 1 - 3 rho/R - rho^2, a = rho/R,
so -a'/R = a^2 + (4a - 1)/R^2. The numerator increases in a, so an upper
enclosure of a gives an upper bound. Taking the value at R_- as the sup over
R >= R_- uses Row 1840 Lemma B(2) (convexity of s -> a(sqrt s)), which is
CITED and checked in Check 1871.

The gluing step (2.7) for a rung that meets both members of a pair is a
correct triangle-inequality composition of two applications of 2L-J(1).
HOLDS.

### F2. Replay of the generator (priority 1)

I copied `carbon5/generate_and_verify_strong_edges.py` to a scratch
directory and ran it there with `python3 -I`. Result: rc = 0 in 19 s. It
printed the six values in the note: Q_4x4 1L 0.98417 at 91/200, Q_4x4 2L
0.99876 at 229/500, Q_8x8 1L 0.99182 at 239/500, Q_8x8 2L 0.99505 at 12/25,
bulk 0.504 q_upper 0.99974, bulk 0.5041 q_upper 0.99974. So the replay
matches the note. A replay is not an independent check; see F4-F6.

### F3. What the Lean file states (priority 1)

I read the six theorem statements and the definitions they unfold.
- `besselEnclosures_valid`: the K = 64 upper bounds on c_self, c_cross at
  12/25, 63/125, 5041/10000, and the abs bounds at 51/100. It does NOT
  cover 229/500 (the period-6 2L edge).
- `section2Majorant_valid`: a conjunction of numeric inequalities chosen by
  the author. Lean checks the arithmetic only. It does not check that these
  are the right inequalities for the 2L walk system. See F7: some are not.
- `bandStrongEdge_504`, `bandStrongEdge_5041`: the bulk profile rows
  (2.13)-(2.14) on a folded cycle of 192 sites, the totals, and
  q_circ + eps_fin < 1 with eps_fin as in (2.16). They do not check the
  block criterion, the finite-square passage, or the majorant constant 20
  that enters eps_fin.
- `slab3DObstruction_valid`: only the root bracket of the cubic. It does not
  check the claim that q > 1 at 23/50.
- `ternaryStripAndU1Scheme_valid`: only 8^3 > 16*27, 5*3328 >= 256*64 and
  239*16 > 1296. The docstring calls this an "exact rational coercivity
  check at t = 5/64". That is an overstatement. No coercivity is checked.
- The receipt states the same scope limits for the block criterion and the
  12/25 edge. The note's §5.1 table still says the Lean run "awaits" the
  Mac mini; the receipt shows it ran (rc = 0, no axioms). The note is stale
  there.

### F4. BUG in the finite-square root step (Theorem 2.3) - FOUND

I wrote my own implementation of the nested-row rule of Row 1854 §1 with
the 2L corner pairs. It does not reuse Carbon's code. It works on the
explicit torus with periods (N+2, N+2, 3, 3) and asserts that each exterior
link lies in exactly one block face. It solves the root in the PRIMAL form,
one system per exterior event. Its child responses agree with Carbon's
child tables to 1e-6 (Carbon adds a 1e-8 rounding slack). Its root costs
disagree on every one of the 372 exterior events of Q_4x4.

Cause. In `certify_finite_square_exact`, `get_root_dual` intends to solve
the dual system z >= term + L^T z. The line

    LT_cols = [[L_cols[i_out][i_in] for i_in in range(m_dim)] for i_out in range(m_dim)]

builds a COPY of `L_cols`, not its transpose. So the code solves
z >= term + L z and returns b . (I - L)^{-1} term. The response cost is
term . (I - L)^{-1} b = b . (I - L^T)^{-1} term. The two agree only when L
is symmetric. Here L is not symmetric: (i) the per-input child pins make
the child-return coefficients depend on the launching link, (ii) the
terminal weights differ by link, and (iii) in 2L a singleton feeds a pair
at c_self/c_cross while the pair feeds the singleton at x.

Confirmation by a second path. I changed only that line in a copy of
Carbon's script to a true transpose. Its ratios then match my independent
primal values to 1e-6:

| block, rule, beta | note (buggy) q_max | corrected q_max (transpose fix) | my primal code (float) |
|---|---|---|---|
| Q_4x4 1L 91/200 | 0.984168 | 0.984504 | 0.984503 |
| Q_4x4 2L 229/500 | 0.998755 | 0.996132 | 0.996131 |
| Q_8x8 1L 239/500 | 0.991818 | 0.992117 | (exact run, F6) |
| Q_8x8 2L 12/25 | 0.995054 | 0.994960 | (exact run, F6) |

So the four certificates printed in (2.8), (2.10) and §2.2.2 are values of
the wrong functional. They are NOT certificates as written. The corrected
values are still below 1 at the same couplings and the same v_P. So the four
endpoints survive the correction, with the corrected q_max values above.
The margins change: 1L 0.478 has margin 7.9e-3 (not 8.18e-3); 2L 0.480 has
margin 5.04e-3 (not 4.94e-3).

The bulk equations (2.13)-(2.14) of Theorem 2.4 do not have this bug. I
derived the dual of the bulk root by hand: z_i = 1 + sum_o M[o][i] z_o with
M[o][i] the kick of input i on output o gives exactly
W_i(t-1) + W_i(t+1) + W_{i xor 3}(t) + 2 (m * W)_i(t) with
W_j = c_self z_j + c_cross z_{j xor 1}. That is (2.14). The child rows
(2.13) are in primal form and are also correct.

### F5. Bessel enclosures (priority 1) - HOLDS

I wrote a separate enclosure script: 40-term series for I_1, I_2 with a
geometric tail bound, exact Fractions with no intermediate rounding, upper
bound a(R) <= I_2^hi/(R I_1^lo), exp by series with tail, and an upper
rational for sqrt(1/12). My rigorous upper bounds are at or below every
claimed constant:

| beta | my c_self upper | claimed | my c_cross upper | claimed |
|---|---|---|---|---|
| 229/500 | 0.115491466136695 | 0.1154914661367 | 0.013118134977033 | 0.01311813497704 |
| 12/25 | 0.121215947920780 | 0.12121594792079 | 0.014410568872916 | 0.01441056887292 |
| 63/125 | 0.127499874001857 | 0.127499874001858 | 0.015890316114889 | 0.01589031611489 |
| 5041/10000 | 0.127526146741150 (below) | 0.12752614674115 | 0.015896634384473 | 0.015896634384474 |
| 51/100 abs | 0.129953077406358 | 0.129953077407 | (beta'/4) c_self^abs | 0.01656901737 |

So (2.9), (2.12) and the §2.2.2 constants are valid upper bounds. PROVED
(my enclosure, different code path).

Monotonicity in beta (§2.2 "WAIT - CHECK MONOTONICITY"). The note's own
argument is muddled. Step (2.11) is correct: d/dR (R I_2/I_1) =
R (I_1^2 - I_0 I_2)/I_1^2 > 0 by the Turan inequality, so beta^2 a(alpha beta)
increases. The claim that R^3(-a'(R)) increases on [0, 2.1] is argued from a
truncated Taylor series with no remainder bound. That part is ARGUED, not
PROVED. It is not needed. Row 1840 states Lemma 2L-W and 2L-J for ALL
couplings s in [0, beta], with the partition fixed by beta. So the
constants certified at beta_* bound the coupling constants at every
s <= beta_*. With x = s/4 <= beta_*/4 and walk sums monotone in the
coefficients, the edge covers all 0 <= s <= beta_*. HOLDS, by the cited
lemma's uniformity, not by the note's argument.

### F6. Independent exact finite-square certificates (Theorem 2.3) - HOLDS WITH CORRECTION

My code (F4) also runs in exact mode. A float solve proposes each child and
root response. The code rounds it up on a 1e-13 grid and checks
h >= src + K h in exact Fractions at every coordinate. It also checks
u >= 1 + K u for a positive u (spectral radius below 1) for every unit. It
uses the constants of F5. I ran it on two tori per case: periods
(N+2, N+2, 3, 3) and (N+2, N+3, N+2, N+2).

| case | exact q_max (my code) | below 1 |
|---|---|---|
| Q_4x4 1L, beta 91/200, v_P 307/200 | 0.984503097 (= 880560398553699/894421156508272, rounded up) | yes |
| Q_4x4 2L, beta 229/500, v_P 311/200 | 0.996131170 | yes |
| Q_8x8 1L, beta 239/500, v_P 173/100 | 0.992113653 | yes |
| Q_8x8 2L, beta 12/25, v_P 349/200 | 0.994956777 | yes |

Both tori give the same values (all four cases rerun on both tori; Q_8x8 2L gives 0.994956777 on both). The code asserts that each exterior link
lies in exactly one block face, that each link has six distinct faces, and
that each bridge face meets one row once its internal bond is pinned. So
the incidence claims of Lemma 2.1 hold on the smallest allowed tori.

Verdict on Theorem 2.3: HOLDS WITH CORRECTION. The four edges 0.455,
0.458 (periods >= 6) and 0.478, 0.480 (periods >= 10), both centre-twist
sectors, survive under the cited block criterion. The printed q_max values
and the JSON certificates must be replaced by the corrected values above,
and the generator's transpose line must be fixed. Scope as the note says for
the block criterion. The transfer-gap, seed and purity consequences in
§2.2.3 are CITED from Rows 1843/1865; I did not recheck them. The 229/500
constants have no Lean check; my enclosure (F5) covers them.

### F7. Section 2 majorant of Theorem 2.4 - wrong inequalities, conclusion survives

The note's walk majorant (2.12) and the Lean `section2Majorant_valid` use
x' = beta'/4 where a singleton or a rung feeds a PAIRED normal. In the 2L
rule such a kick costs c_self on that normal and c_cross on its partner,
so its dual value is c_+ = c_self + c_cross, not x'. Three rows are wrong:
- end axial spoke: needs 1 + 4 c_+ A + x'(P + O) <= A. With the stated
  A = 17/2, P = 14, O = 15/2 the left side is 8.723 > 8.5. FAILS.
- parent rung: needs 5 + (4 c_+ + x') A + 2 x' P <= P. Left side 14.64 > 14.
  FAILS.
- outer rung: needs (4 c_+ + x') A + 2 x' O <= O. Left side 7.98 > 7.5.
  FAILS.
The unit-cost rows "1 + 6x'U", "1 + 7x'U" and the root rows have the same
error.

Repair. I wrote the corrected system with separate classes: interior and
end normals, end axial spokes, parent rungs, outer rungs, deeper-child
return sums r_n = c_+ A_n and r_e = x' A_e, launch costs, and the root with
0, 1 or 2 children and outer rungs on missing sides. Its least fixed point
at beta' = 51/100 exists. I took the fixed point of the system with slack
1e-3, rounded up to 1e-3, and checked every inequality in exact Fractions.
Table: A_n = 6.109, A_e = 7.002, P = 12.717, O = 6.006, U_n = 7.446,
U_e = 8.531, U_p = U_o = 8.661, R_n = 19.158, R_e = 22.733, R_o = 24.539.
The event cap is 3 max(c_+, x') max R = 10.79 < 20. So the note's
statement "histories of >= l steps cost at most 20 (beta/beta')^l" holds,
with a different proof. The per-step ratio checks (85/84)^60 > 2 and
(5100/5041)^60 > 2 and c(beta) <= (beta/beta') c^abs hold (Lean and my
F5 constants). HOLDS WITH CORRECTION.

Caution for later rows: at 0.504 with N >= 2^34 the margin allows an
event cap only up to 24.98. A future majorant with a larger cap would break
that scope.

### F8. Bulk tables of Theorem 2.4 - HOLDS (independent arithmetic)

I verified the committed tables in `carbon5/strong_edge_certificates.json`
with my own code: exact Fractions on the full cycle, convolution by a
near/far split (not by Kronecker packing, not by the Lean fold). Zero row
failures in (2.13), the rung rows and (2.14), at both couplings.

| beta | H | B | v | q_circ | eps_fin | q_circ + eps_fin |
|---|---|---|---|---|---|---|
| 63/125 | 0.294686 | 0.016266 | 1.99982 | 0.998708900952 | 1.03369e-3 | 0.999742594504 |
| 5041/10000 | 0.294859 | 0.016286 | 1.99983 | 0.999714455883 | 2.14833e-5 | 0.999735939167 |

I also derived the bulk dual (2.14) from the primal kick matrix by hand
(F4). It is correctly transposed, unlike the finite-square code.

### F9. Lemma 2.1 and the Delta W = 0 geometry (priority 1) - HOLDS

I checked the incidences by hand and by the asserts in my code (F6).
- A normal spoke has six faces: the pair face, one cross face, two
  axial bridge faces and two (1, mu) faces. The two complement links of the
  pair face p_{++}(v) = plaq(v, 2, 3) have no endpoint in Q. So during any
  update inside B(Q), and for any change of a link in B(Q), the pair's W is
  frozen. HOLDS.
- An exterior link lies in exactly one block face (asserted on the tori of
  F6). If that face is a pair face, the rule pins one member and treats the
  other as a singleton at x. If it is a cross face, the survivor stays
  paired and its W is not touched. HOLDS.
- A face over an internal rung meets three links in two rows. The note's
  phrase "two links touching a single active row" is true only after the
  axial direction is chosen parallel to that rung, as Row 1854 §1 does.
  Carbon's code does this by the 0<->1 swap. My code uses axis 1 directly.
  Both give the same costs. HOLDS WITH CORRECTION (state the axis choice).
- A rung meets both members of a corner pair, through plaq(v, 1, 2) and
  plaq(v, 1, 3). The glued coupling (2.7) gives c_self + c_cross on each.
  HOLDS.
- The pair-block mixture in item 2 is standard block Dobrushin: resampling a
  pair zeroes both coordinates, and the joint 2L-J coupling bounds the
  response on each member. HOLDS, given CITED Rows 836/841 (Lemma GF,
  Theorem R), Row 1854 §1 with Check 1865 Ruling (a).2 (per-input pins),
  and Row 1840 Lemma 2L-J(1).
- The V_4 labelling (2.4)-(2.5) is right: i xor 1, i xor 2, i xor 3 are
  the reflections of the (2,3) plane that map the pair partition to itself.
  The cyclic Z/4 rotation of Row 1854 does not preserve the pairs, so XOR
  convolution is the correct group for the 2L bulk. HOLDS.

Per-event pin choice. Carbon takes the cheaper of the two pins for each
exterior event. Row 1854 asks for translation-covariant choices. A choice
made per exterior link of Q and moved by translation is covariant. HOLDS.

### F10. Theorem 2.4 (height edges) - HOLDS WITH CORRECTION

Survives: beta <= 63/125 on 4D tori with two planar periods >= 2^34 + 2
and the others >= 3; beta <= 5041/10000 with planar periods >= 2^40 + 2;
both centre-twist sectors for the block criterion. Corrections: replace the
Section 2 majorant (2.12) by the corrected one of F7, and relabel
`section2Majorant_valid` as arithmetic of the wrong inequalities. Inputs
CITED: Row 1854 §4 finite passage and Check 1865; Row 836 block criterion.
Untwisted transfer, seed and purity consequences are CITED, not rechecked.
Exceeding the 1-link ceiling 0.502124603356 is consistent: that ceiling
belongs to a different update rule.

### F11. Theorem 1.1 (carry-free single-lattice reduction) - HOLDS WITH CORRECTIONS

What the consumer accepts. I read `PurIo.passingCutoffs` (PurIo.lean L25-28)
and `Offset.su2_fixed_observable_gap_of_infinite_passing` (Offset.lean
L701-774). For odd L >= max(L_0, 13), its calibration (M, delta) and
g_0 in (0, delta), the theorem takes ANY l > 0 with 1024 | l and ANY infinite
A inside `passingCutoffs L M g_0 l`, and returns HasMassGap (gapRate l) and
a unique vacuum. A cutoff k passes when the cube of side l L^k has
purity >= 457/625 at betaAt L M k g_0 and time side/512. Theorem 1.1(2)
concludes J(l L^K, beta_K) <= h_0 <= log(625/457) for every K in A, with
l = l_mid L^{mN} and 1024 | l. That is exactly A inside passingCutoffs. So
the consumer accepts the conclusion, if the identity J = -log purity holds
with Lean's normalisation (Check 1884 F7 (d), (e): beta normalisation and the
Z_+ relation, still open).

The proof. I rederived it.
- (1.2) left: sum Theorem 3.3(2) of Run 4 over m strides. Right: Theorem
  3.2 of Run 4 at (l_mid, K + mN), since l_mid L^{K+mN} = s_{K,m}. Correct.
- (1.3) is the fundamental theorem of calculus on one finite torus, with
  d/dbeta J = <A>_{2u} - 2 <A>_u. Correct sign.
- Part 2 is a comparison argument. If J(beta_K) > h_0 and J stays above
  h_0, then log J grows by at least kappa m Delta_- > log(M_*/h_0), against
  J <= M_* at the top. If J returns to h_0, it must rise on the way, since
  E >= kappa h_0 > 0 there. Both cases give a contradiction. Correct.

Corrections.
1. Label. The note says "PROVED - conditional ONLY on (REL-PCAE)" and calls
   BND a YM4 Lean release declaration. Check 1884 (F7, F8) found: BND is the
   hand Lemma BND of row 1451; Theorem 3.2 is ARGUED with five hypothesis
   checks (a)-(e) open; Theorem 3.3 needs `tuned_branch_of_le` and
   runFloor <= H. So the correct label is: PROVED as an implication, given
   (REL-PCAE) and Run 4 Theorems 3.2 and 3.3 (ARGUED).
2. "Correcting row 1832". Row 1832 (L98, L194) says its stride-1 form
   (E-beta) needs CARRY (A1). That statement is about chaining one stride at
   a time across cutoffs. Theorem 1.1 uses a different form: one lattice, m
   strides, a relative slope only on {J >= h_0}, and the K-free cap of Run 4
   Theorem 3.2 at the top. The cap replaces the carry. So Theorem 1.1 adds a
   carry-free sufficient condition. It does not show row 1832's remark
   false. Row 1832 R4 itself says that without a carry "the same statement
   is needed uniformly in K", which is what the cap supplies.
3. "No weak-side STEP-1 prerequisite". True for the implication. But
   (REL-PCAE) must hold on [beta_K, beta_{K+mN}] for K in an infinite set, so
   at bare couplings beta_K -> infinity on lattices of side l L^K. It is a
   weak-bare-coupling, K-uniform statement. By Check 1884 F9, integrated
   PCAE is inter-reducible with stride-N uniform STEP, and the pointwise form
   is stronger. (REL-PCAE) is pointwise and relative, so it is at least as
   strong as the integrated statement the proof needs. The note's
   Proposition 1.2(2) concedes this. The reduction trades (PUR-io) for a
   stronger, open hypothesis.
4. Physical reading (ARGUED, mine). The box s^3 x s/512 is a thermal box
   with (spatial side) x T = 512. In the plasma region J is close to
   2 * 512^3 * (p(T) - p(T/2))/T^4, which varies only slowly with T. So
   (REL-PCAE) needs a uniform positive log-slope of a thermodynamic ratio
   through the plasma side of the crossover. Lattice data suggest the sign;
   no proof exists. This is not a counterexample.

Label summary: PROVED (implication) given ARGUED inputs; (REL-PCAE) OPEN.

### F12. Proposition 1.2 - HOLDS WITH CORRECTION (relabel)

Item 2 (non-equivalence) is correct and honest. Item 3 (twin readings) is
ARGUED, not PROVED: the U(1), 5D, Z_2, K7 and 3D U(1) statements are
physical readings with no proofs given. The 3D U(1) line ("E_1 decreases
with bare beta, satisfying d log J/d beta > 0") is GUESSED.

### F13. Theorem 1.3 (order 4u, positive leading term) - HOLDS

I rederived both parts.
- (1.6). A nonzero joint cumulant is invariant under every Haar-preserving
  link sign change (-1)^eta, so the product of twist signs over a nonzero
  term depends only on the twist class. For |set(T)| < s tau, pigeonhole
  gives a slab t_* with at most s - 1 temporal plaquettes, and for each
  twisted axis i a position y_i* with no (0, i)-plaquette of T there. Move
  the defect there. All signs on T become +1. Correct. Then Z^(z) agree to
  order s tau - 1, so log Z_+ agrees with log Z^(0) to that order.
- Vanishing below 4u: the Row 683 covering argument applies. For n = 4u, a
  good tuple of Lambda_{2u} cannot meet all u residues (the note's
  degree-one spatial link argument is right), so the non-wrapping terms
  cancel 2 to 1.
- Leading term: tubes 1 x 1 x u around the 3 s^3 spatial plaquettes. For a
  closed surface of genus g with F faces, the integral of the product of
  chi_{1/2} equals 2^{2 - 2g - F}. For the tube, g = 1 and F = 4u, so
  E[prod s_p] = 2^{-4u} * 2^{-4u} = 4^{-4u}. Then J = 6 s^3 (beta/4)^{4u}
  + O(beta^{4u+2}) and E = 6 u s^3 (beta/4)^{4u-1} + O(beta^{4u+1}). I
  cross-checked with the character expansion: tube amplitude
  u_{1/2}^{4u} = (beta/4)^{4u}. The order 4u+1 term vanishes: one extra copy
  of a tube plaquette leaves its links with odd multiplicity. Correct.
- s >= 5 is needed: for s = 4 wrapping 4-cycles exist and change the count.

Corrections. (a) The note says the theorem is "verified on finite tori" by
`verify_polymer_and_pcae.py`. Part I of that script only expands
u_{1/2}(beta)^{12} for s = 5, u = 3 and then asserts the formula 6 s^3/4^{12}
that it was given. It computes no torus quantity. So the cross-check is
circular; it verifies nothing beyond the series of I_2/I_1. (b) The u = 2
parenthetical in Theorem 1.3 is garbled; the theorem as stated (u >= 3) is
fine, and late cutoffs have u >= 26. (c) Relevance: the theorem gives
(REL-PCAE) only where J ~ 6 s^3 (beta/4)^{4u} is far below h_0. It says
nothing on {J >= h_0}. The twin table's "(REL-PCAE) holds at small beta
(Thm 1.3)" should say "vacuously".

### F14. Cited inputs and the criterion normalisation (priority 1) - HOLDS

- Rows 836/841: Corollary V1 (price beta/4 per shared face, chord metric),
  Lemma GF, BC-gen and Theorem R are on file in `gap-blockcrit-opus.md`
  (L30, L84, L116-118, L130) and were checked (Check 841, and again inside
  Check 1865 F(a)).
- Rows 1840/1871: Lemma 2L-J(1) is on file (Row 1840 L156-167); Check 1871
  ends HOLDS WITH CORRECTIONS and keeps 2L-J. See F1.
- Rows 1843/1853 and 1854/1865: the direction-ratio to left-weight step is
  in Check 1865 F(a). BC-gen is an output-indexed condition. The note and
  Carbon's code compute input-indexed ratios: for input direction mu,
  sum over exterior j of direction mu of sum_e v_e K_je, divided by
  n_mu v_mu. I checked that this is enough: with M the 4x4 direction matrix
  of BC-gen and u = diag(n) v, it says u^T M <= q u^T, so rho(M) <= q, and a
  positive right vector w with M w <= q' w (q' just above q) gives BC-gen.
  This is the Check 1865 step. HOLDS.
- The note's claim that Rows 836/841 give BC-gen "for every fixed choice of
  Z_2 centre signs": centre signs enter only through |staple| = 1 and the
  gauge lemmas. HOLDS (as in Checks 1865, 1871).

### F15. Priority 3 (brief checks)

Theorem 2.5 (3D slab obstruction). I checked the front adjacency A_3D by
hand from the 4D faces: rows (4,0,2,1), (0,4,2,1), (2,2,2,2), (1,1,2,4) are
right, and the characteristic polynomial and root bracket are right (Lean
checks the bracket). The script's lower iteration on a 9 x 9 window shows
the child launch sum reaching spectral radius 1 at step 22 at beta = 23/50.
I did not check the script's return-map model line by line. Verdict: HOLDS
for that one rule (one-link updates, axial forest, slab children with
per-input pillar pins), given the script model. The sentence "planar 2D
squares are dimensionally optimal for acyclic forest-pinned nested Dobrushin
criteria in d = 4" is GUESSED: one 3D rule failing does not exclude other
3D rules (2L pairs, other forests, other children). The Lean theorem
`slab3DObstruction_valid` checks only the cubic bracket.

Theorem 3.1. Part 2 (peeling, |I_X| <= prod d^{2/3}): I rederived it. Each
step bounds the m - 2 smallest-dimension faces on a link by d, integrates
the link against the two largest by Cauchy-Schwarz, and later steps work
with absolute values. The geometric-mean step and m <= 6 give the 2/3.
HOLDS. Part 1 (bipartite factorisation): ARGUED; the vertex values 1/2,
1/4, 73/324 are computed by the script; I did not recheck them.

Theorem 3.2. (3.5) needs one remark the note omits: the pop type (A or B)
is a function of the state, so the pair (sequence of A-subsets, sequence of
B-subsets) decodes the history. That makes the map injective and (3.5)
valid. (3.6) follows (and also from a sub-stochastic tree argument without
the 2 n^2 factor). The exhaustive search gives N_1..N_8 = 0,0,0,0,0,4,0,0.
HOLDS WITH CORRECTION (add the decoding remark).

Theorem 3.3. The script replays: eta_hi = 0.0321803, mu_hi = 0.018211,
Dobrushin ratio 1.03105, C_0 = 0.0067. Inputs CITED: Row 683 Lemma 3.4,
Corollary 3.5 and the Schwarz step (Check 694). I did not recompute these
constants independently. HOLDS on the author's arithmetic; independent
recomputation not done.

Proposition 4.1. (4.1) HOLDS: sum_m w(q_m)^2 = 1, max (w_1^4 + w_-1^4)/w_0^4
= 17/16 at q_0 = pi/3. The coercivity bounds at t = 1/32 and 5/64 are
computed by the script (0.9706 and 0.8152); not rechecked. The claim that
every downstream bound of Row 1880 (||X|| < 2^60, |f| < 2^320) holds
"verbatim" on the wider strip is asserted, not shown, so (4.2) is NOT
CHECKABLE AS WRITTEN. The Lean theorem `ternaryStripAndU1Scheme_valid`
checks three integer inequalities only (F3).

Proposition 4.2. (4.4) HOLDS (two-line induction; I rederived both ends).
Item 1 is an interpretation of CITED numbers (Row 1868 (12)-(13)): ARGUED,
not PROVED. The proposition does not reduce any open weak-side obligation;
the note lists them as still open, which is right.

## Summary table

| Claim | Verdict | Label |
|---|---|---|
| Lemma 2.1 (Delta W = 0, pair mixture) | HOLDS WITH CORRECTION (state per-event axis choice) | PROVED given CITED 836/841, 1840/1871, 1854/1865 |
| Theorem 2.3 wide 12/25 (periods >= 10), 239/500 1L | HOLDS WITH CORRECTION: printed q_max are values of a wrong (untransposed) functional; corrected q_max 0.994957 and 0.992114 < 1 | PROVED (my exact code) given CITED criterion |
| Theorem 2.3 period-6 229/500, 91/200 1L | HOLDS WITH CORRECTION: corrected q_max 0.996131 and 0.984503 < 1 | PROVED (my exact code; my Bessel bound) |
| c_self, c_cross enclosures (all five) | HOLDS | PROVED (independent enclosure) |
| Monotonicity to all beta <= beta_* | HOLDS by Row 1840's uniformity in s; note's own argument ARGUED | PROVED via citation |
| Theorem 2.4 bulk tables 0.504, 0.5041 | HOLDS | PROVED (Lean + my near/far exact check) |
| Theorem 2.4 Section 2 majorant | wrong inequalities; corrected majorant gives cap 10.79 < 20 | PROVED (my exact table) |
| Theorem 2.4 edges 63/125 (2^34+2), 5041/10000 (2^40+2) | HOLDS WITH CORRECTION | PROVED given CITED Row 1854 §4 and criterion |
| Theorem 1.1 | HOLDS WITH CORRECTIONS (relabel inputs ARGUED; not a refutation of row 1832; REL-PCAE stronger than target) | PROVED implication; inputs ARGUED; REL-PCAE OPEN |
| Proposition 1.2 | HOLDS WITH CORRECTION (item 3 ARGUED/GUESSED) | ARGUED |
| Theorem 1.3 | HOLDS (script cross-check circular; relevance only where J << h_0) | PROVED by hand, CITED Row 683 |
| Theorem 2.5 | HOLDS for one rule; optimality GUESSED | PROVED (rule) / GUESSED (claim) |
| Theorems 3.1-3.3 | 3.1(2) HOLDS; 3.1(1) ARGUED; 3.2 HOLDS WITH CORRECTION; 3.3 HOLDS on author arithmetic | mixed |
| Propositions 4.1-4.2 | 4.1 (4.1) HOLDS, (4.2) NOT CHECKABLE AS WRITTEN; 4.2 (4.4) HOLDS, item 1 ARGUED | mixed |

Not verified by me: the Run 4 inputs of Theorem 1.1 beyond Check 1884; the
transfer, seed and purity consequences of Part II; Theorem 3.1(1) values;
Theorem 3.3 constants; Proposition 4.1 coercivity chain. Scratch code for
F4-F8 (fsq.py, bessel.py, bulk.py, majorant.py) is outside the repo and is
not committed.

VERDICT: HOLDS WITH CORRECTIONS - the wide-scope edge 12/25 = 0.480 (and 1L 239/500) survives on all 4D tori with periods >= 10, either centre twist, and 229/500 (1L 91/200) on periods >= 6, but only after replacing the printed q_max certificates, which come from an untransposed root system in the generator, by corrected values (0.994957, 0.992114, 0.996131, 0.984503, my independent exact code); the height edges 63/125 (planar periods >= 2^34+2) and 5041/10000 (>= 2^40+2) survive, with the Section 2 majorant replaced (its 2L inequalities are wrong; a corrected majorant gives event cap 10.79 < 20); Theorem 1.1 holds only as an implication from (REL-PCAE) plus Run 4 Theorems 3.2-3.3 (ARGUED), does not refute row 1832, and (REL-PCAE) is a stronger open weak-coupling hypothesis; (PUR-io) stays open.
