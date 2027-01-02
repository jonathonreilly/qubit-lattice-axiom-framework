# Check 2495: targeted check of the row 2485 return (cmtey-crux-astra63.md)

Checker: Claude Opus 5.5 (claude-opus-5-5), laptop session, 2026-12-18.
Brief: ~/ym4d-lead/check-2495/BRIEF.txt (FINISH row 2495).
Status: complete. Sections 2-9 (the verdicts) were written before reading any committee file other than the named BRIEF-2485.txt, and without reading any other check of this return.

## 0. Sources and revisions


- INPUT: LANE/library/cmtey-crux-astra63.md (655 lines), the return of row 2485 (OpenAI gpt-6.3-astra max). Read in full.
- BRIEF: LANE/committee-Y/BRIEF-2485.txt (325 lines). Read in full, including the section "THE MEASURE, THE FAMILIES AND THE FORMS OF THE ESTIMATE".
- LANE = ~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030 at clone HEAD 17f4ff74cb (8bfb62294 is an ancestor).
- Lean files of the return: LANE/ym4d-cmtey-crux-astra63/Band.lean (SHA-256 3a59bda4a778576e...), Consequences.lean (SHA-256 5c21181c7c2deddd...).
- Rows read in FINISH.md: yardstick line (line 73), 780, 783, 825, 828, 831, 834, 843, 857, 1896, 1909, 1948, 1953, 2097, 2101, 2120, 2121, 2132, 2133, 2138, 2139, 2245, 2252, 2263, 2281, 2297, 2344, 2348, 2420, 2431, 2433, 2434, 2437, 2441, 2443, 2444, 2445, 2447, 2466, 2468, 2475, 2485, 2495; row 2486 launch text only (a second crux attempt on row 2485's brief by the same model, still running; not a check of this return). Propagation (row 2080, checked row 2206) is CITED from BRIEF-2485 line 92.
- Library files read: the return (full); library/cmtew-crux-fable-5-2.md sections 2.1 and 4 (Theorem OF, Cor 4.1-4.3); library/gap-consumer-fable-2138.md (full); library/gap-consumer2-astra62.md lines 1-20, 45-125; library/prior/external-watch-2026-12-12.md (full); library/prior/outside-port-2026-12-12-check.md lines 130-174; Lean source lines Stage0.lean 151, SeedStatement.lean 23-37, PurIo.lean 348-405.
- Not read before the verdict section (brief): committee reports, other files in the committee folders, any other check of this return.

## 1. Lean replay (process appendix 2)

Replayed by this checker on the Mac mini in my own folder "(SSD)/lean-replay/r2495", memory 69-70 percent free before the jobs (memory_pressure). Toolchain: Lean (version 4.36.0, arm64-apple-darwin24.6.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release). Command: `~/.elan/bin/lean +leanprover/lean4:v4.36.0 -j1 -M 4000 <file>`. Both files byte-identical to the lane copies (same SHA-256). Both exit 0; peak RSS about 0.64 GB each. Axiom output, verbatim:

```text
== Band.lean
rc=0
'Band.visit' does not depend on any axioms
'Band.cutoff' does not depend on any axioms
'Band.r19' does not depend on any axioms
'Band.u19' does not depend on any axioms
'Band.rate19' does not depend on any axioms
'Band.tree' does not depend on any axioms
'Band.failsOne' does not depend on any axioms
== Consequences.lean
rc=0
'Consequences.cube' does not depend on any axioms
'Consequences.fraction' does not depend on any axioms
'Consequences.folded' does not depend on any axioms
'Consequences.dimension' does not depend on any axioms
'Consequences.haar' does not depend on any axioms
```

What the kernel checked: Nat arithmetic only (plain `decide`): the visit constant 527*133 > 576*120; 0.816009490 < 19/20; continued-fraction truncations of I_2/I_1 at 19/20 (5 denominators, < 0.2292), at 114/20 (11 denominators, < 0.753), at 411/500 (3 denominators, < 1/5), and at 1 (2 denominators, the lower test 5 r(1) sqrt(3/4) > 1); the rate test (5*0.2292)^2*0.753 < 0.995^2; the (32) integer thresholds; 30 = 2*15 and 144 = 18*8; the U(1) and 5D lower tests at 19/20; the Q_8 and binary tetrahedral moment identities. No analytic step, and not the claim that an odd (even) truncation is an upper (lower) bound, is in the kernel. My own rebuild of these constants is in section 1b.

### 1b. My own rebuild of the constants (independent encoding)

File: ~/ym4d-lead/check-2495/work/Check2495.lean (SHA-256 1bc8f3cae30e0220...), written by this checker. The continued fractions use the forward Wallis recurrence on integer numerators and denominators, not the return's backward nesting. Replayed on the Mac mini, same folder, toolchain and flags as above, memory 70 percent free. Exit 0, peak RSS about 0.41 GB. Axiom output, verbatim:

```text
'Check2495.sanity1' does not depend on any axioms
'Check2495.sanity2' does not depend on any axioms
'Check2495.r19_upper' does not depend on any axioms
'Check2495.r57_upper' does not depend on any axioms
'Check2495.rate_direct' does not depend on any axioms
'Check2495.tree_upper' does not depend on any axioms
'Check2495.fails_one' does not depend on any axioms
'Check2495.five_d' does not depend on any axioms
'Check2495.circle' does not depend on any axioms
'Check2495.poly_expand' does not depend on any axioms
'Check2495.g_expand' does not depend on any axioms
'Check2495.visit_const' does not depend on any axioms
'Check2495.thirtytwo' does not depend on any axioms
'Check2495.consumer' does not depend on any axioms
'Check2495.six_log_two' does not depend on any axioms
'Check2495.moments' does not depend on any axioms
```

What these state (all plain `decide` on Nat/Int; no native_decide, no sorry):
- r19_upper: the 5-denominator convergent of I_2/I_1 at 19/20 is < 2292/10000. r57_upper: the 11-denominator convergent at 114/20 is < 753/1000 and >= 3/4. rate_direct: 25 A5^2 A11 200^2 < B5^2 B11 199^2 with the exact convergents (no decimal rounding), i.e. q_*(19/20) < 199/200. tree_upper: 5 times the 3-denominator convergent at 411/500 is < 1. fails_one: the 2-denominator (lower) convergent at 1 is 6/25 and 5 (6/25) sqrt(3/4) > 1. five_d, circle: 7 r(19/20) sqrt(3/4) > 1 and 5 (I_1/I_0)(19/20) sqrt(3/4) > 1 from 2-denominator lower convergents.
- poly_expand, g_expand: 16(1 - (3/4)(1-t) + (3/16)(1-t)^2) = 7 + 6t + 3t^2 and 576 - (1-e)(24+e)^2 = 528e + 47e^2 + e^3 (polynomial identities of degree 2 and 3, checked at 3 and 4 integer points). visit_const: integral of t^2(7+6t+3t^2)/16 over [0,1] is 133/480, and (527/576)(133/480) >= 1/4 (also with 528).
- thirtytwo: (2^16 - 1) >= 200*64, 240*8*(2^16)^2 <= 2^64, p_* <= 1/14 from Q <= 1/8, 3/14 < 1/4. consumer: 2/2^16 <= 1/200. six_log_two: 2^6 > (2.72)^3, so 6 log 2 > 3. moments: the 24 real parts of 2T and the 8 of Q_8, with E x0^4 = 1/8 (2T), E x0^6 = 3/32 (2T), E x0^4 = 1/4 (Q_8), and the SU(2) Haar values 1/8 and 5/64.

Negative controls (file Check2495neg.lean, same toolchain): three false variants (r(19/20) < 0.2290; 5 times the 4-denominator convergent at 411/500 > 1; 5 r_3(1) sqrt(3/4) < 1) are each rejected by `decide` with "proved that the proposition ... is false" (rc 1). So the encoding is not vacuous.

Written step that the kernel does not check, re-derived by me: for x > 0 the map t -> x/(2(j+1) + x t) is decreasing, and the true tail ratio is positive. Setting the deepest tail to zero raises that level, and each level above reverses the direction. So an odd number of denominators gives an upper bound and an even number a lower bound. This needs no convergence argument. Monotonicity of r(c) = I_2/I_1 in c then carries the 19/20 bounds to all 0 < beta <= 19/20.

GUIDE only (floating point and exact partial sums, ~/ym4d-lead/check-2495/work/py/guide_constants.py, output guide_constants.out; one thread, nice): r(0.816009490) = 0.198568, r(411/500) = 0.199948 (5r = 0.99974), r(19/20) = 0.229044, r(5.7) = 0.751136, q_*(19/20) = 0.99254; tree threshold 5r(beta) = 1 at beta = 0.822225 (agrees with row 2120's beta_* in (0.822, 0.8226)); q_*(beta) = 1 at beta = 0.95659, q_*(1) = 1.0489; the crude (32) bound 240 d^2 e^{-(d-1)/200} drops below 1/8 at even d = 4914. Alternation of the truncations confirmed at seven points. None of these floats is used as a proof step.

## 2. Faithfulness: what the return claims PROVED (my words, quantifiers in order)

Notation as in the brief: Wilson SU(2), weight prod_p exp(-beta(1 - Re tr U_p/2)), Haar probability, beta = beta_W. The return uses the same normalization: one plaquette has mean Re tr U/2 = r(beta) = I_2(beta)/I_1(beta) and H(c) = 2I_1(c)/c (return section 2, line 80; checked by me). zbar(h) is the mean of the eight twist ratios Z^v/Z of the torus h x B, all multiplicities (full trace). 1 - zbar = Tr((1-P_0)T^h)/Tr T^h.

(A) Band theorem (13), with (14) and (32). For every bare beta with 0 < beta <= 19/20, for every torus whose three spatial periods are even and at least four (side d = the smallest period in the twist directions, V the spatial volume) and every time period h >= 3: (1 - Z^v/Z)/2 <= p_*^{floor(h/2)} for each nonzero twist v, and 1 - zbar <= 3 p_*^{floor(h/2)}, where q_* = 5 r(beta) a_*, a_* = sqrt(max(3/4, r(6 beta))), Q_* = (6 beta V a_*/(5d)) q_*^{d-1}/(1 - q_*), p_* = (e^{Q_*} - 1)/2. (14): q_* < 199/200 on that whole interval. (32): on cubes with even d >= 2^16, for every u >= 3, Q_* <= 1/8 and 1 - zbar(u) <= 3(1/14)^{floor(u/2)} < 1/4. Family: none (one fixed bare coupling). Side: all even sides; the 3/4 threshold from d >= 2^16. Cutoffs: none. Sector: electric (twist sectors) of the full trace. Multiplicities: all. Field domain: bare lattice links.

(B) The simpler estimate (6): for 5 r(beta) < 1 (proved through beta = 411/500) on cubes of period >= 3: (1 - Z^v/Z)/2 <= ((e^Q - 1)/2)^h, Q = (6 beta V/(5d)) q^{d-1}/(1-q), q = 5 r(beta); the charged energies are >= (d-1) log(1/q) - 2 log d - O(1).

(C) Area bound (27): for 0 < beta <= 19/20, on the tori of (A), for a planar rectangle with temporal height 1 <= H_0 < h and spatial separation R_1 >= 1 (graph distance of its two temporal sides): |E (1/2) Tr U_rect| <= min{1, [6 q_*^{R_1}/(5(1 - q_*))]^{floor((H_0 - 1)/2)}}.

(D) (33): for 0 < beta <= 19/20, every even D >= 4 with x_D < 1: |Phi_2(D; beta) - Phi^0(D)| <= 30[-log(1 - x_D)], where Phi^0 is the fold sum with each transfer restricted to its neutral subspace, U_D = (48/5) D^2 q_0^{D-1}/(1-q_0), q_0 = 199/200, x_D = 3((e^{U_D} - 1)/2)^{D/2}.

(E) Truncation of the full heat at every beta > 0, including the SA physical sides: the positive rank-one list expansion (15), the exact readout (16) 1 - zbar = P_h(odd total winding parity), the moment bounds (17), (21), (28), the error bounds (18)-(20), (22), and the fold comparison (23): |Phi_2(D; beta) - Phi_A| <= 30 D[-log(1 - eps_D)] for the four retained transfers A_j. With (29)-(31) for large beta, on D = r_phys L^k at the SA couplings beta_k, the loss is o(D^{-p}) for every fixed p. Family: SA, one admissible common (L, M, g_0), even r_phys >= 2, the cutoffs k of the SA quantifiers (Stage0.lean betaAt, line 151; SeedStatement.lean Phi2, entranceSet, SeedSA, lines 23-37; read by me and consistent with the brief). Sector: all, and separately the neutral block (8 eps). This bounds what the truncation removes. It does not bound Phi_A.

(F) K3 (24)-(26), and its strengthening in section 11: on the SA cubes at the SA couplings, the absolute single-word odd-winding price sum_{w_1 odd} (2/|omega|)(K_omega 1)(1) is at least exp[(1/2 - o(1)) V log beta], also after the segment and length pruning of (22)-(23) and (30). This is a lower bound on a proposed upper bound, not on Phi_2.

(G) Consumption (section 12): Perron-Frobenius simplicity of the top eigenvalue, neutrality of its vector, and: if theta^neu(u) <= 1/2 and zbar(u) >= 3/4 on u x d^3, then the full excited trace at D = d/2 >= 16u is <= a^16 + c^16 <= 1/200, with c = (1 + a)(1/zbar - 1). The passage to Phi_2(2D) <= 1/100 is CITED from row 2431 (not replayed by the return).

(H) Scope of discrimination (section 12): non-transfer statements with integer tests (U(1) multiplier, 5D degree, Q_8 and 2T moments). No separation of theories is claimed.

(I) First unproved step (34), labelled ARGUED by the return. The RESULT line of the return matches (A)-(F) at these scopes. I found no claim stated at a wider scope than its proof covers. The headline sentence "decays exponentially in spatial side times time for large side" is (13) read as log(1 - zbar) <= -floor(h/2)[(d-1) log(1/q_*) - 2 log d - O(1)]; this is faithful.

## 3. Load-bearing steps: one row per PROVED claim

Depth code (who: this checker, Claude Opus 5.5, laptop, 2026-12-18; one cross-provider checker, the author is OpenAI gpt-6.3-astra): L = re-derived line by line from the definitions; O = outline depth (structure, constants and the key inequalities re-derived; routine sub-steps accepted as written); K = finite arithmetic in my own Lean file (section 1b). "Line" is the line of the PROVED label in library/cmtey-crux-astra63.md.

| # | Return item (line) | Claim, in short | Scope | Scale reached (lattice units) | Verdict | Correction, first failing line, depth |
|---|---|---|---|---|---|---|
| 1 | (1) radial tree inequality (21) | Walk sums of the radial operator K are dominated by the nonbacktracking word tree; sphere-to-ball identity, rho^3 d rho = u du/2 | any finite simple graph, radii in [0,1], strengths b >= 0, summable tree series | no size limit | HOLDS | L |
| 2 | range of (1) (54) | hypothesis of (1) holds for degree <= 6, b <= beta, 5 r(beta) < 1 by 6*5^{k-1} words | as stated | unbounded; beta below the tree threshold (guide 0.82222) | HOLDS | L |
| 3 | terminal refinement, (2) (56) | nonzero-winding closed walks from i: sum (K_omega 1)(s) <= (beta/4)(6/5) q^{d-1}/(1-q), uniform in s | 3-torus, periods >= d >= 3, q = 5r(beta) < 1 | unbounded | HOLDS | L. Remark: the closing step lowers the radius at its departure label (the prefix end). This is what (11) needs for "the k cyclic occurrences"; read (11)'s "A_i" that way. Notation only |
| 4 | (3) normalized comparison (65) | lowered radii in marked layers compare to the full Wilson trace by W(s)/W(1); character eigenvalues I_m/I_1 monotone in c; Schatten-Hoelder and eigenvalue monotonicity | periodic spatial graph, h >= 3, isotropic Wilson transfer | any | HOLDS | L |
| 5 | (4) loop identity (90) | Laplace transform of L J_R is det(P - B)^{-1/2}; log expands in closed walks with Tr(R_omega)/(2n), D_i <-> p_i^{-1} | as stated | any | HOLDS | L |
| 6 | marked loop vs open walk, (5) (110) | conjugating (b/2) D_i by LW gives the i->j summand of K; Q = (6 beta V/(5d)) q^{d-1}/(1-q) | as stated | any | HOLDS | L (4V/d from abs(tr R' - tr R) <= 8 and n >= d) |
| 7 | (6) electric estimate (118) | (1 - Z^v/Z)/2 <= ((e^Q - 1)/2)^h; 1 - zbar <= 3((e^Q - 1)/2)^h | 5r(beta) < 1, i.e. through 411/500 (K); cube periods >= 3; h >= 3 | every side; fixed coupling | HOLDS | L (P_v^- kernel (J_R - J_{eta R})/2; seams meet spatial plaquettes in 0 or 2 links; 1 - P_0 <= sum_j P^-_{e_j}) |
| 8 | energies (130) | charged energies >= (d-1) log(1/q) - 2 log d - O(1) | fixed cube, h -> infinity, then d large | asymptotic in d | HOLDS | L |
| 9 | (7)-(10) multiple paths (140) | visit penalty: (U_{pi_1}...U_{pi_m} 1)(s) <= (3/4)^D prod F_pi; Pr(T_* <= t) >= t^2 e^{-3(1-t)/4}; E g(T_*) <= 3/4 | 0 < beta <= 1, degree six | any | HOLDS | L + K (133/480, 527/576). Shared-radius lowering, both cases of the supersolution step (label repeated or not), induction on transitions |
| 10 | (11) list of winding loops (187) | sum over erased decorations <= (beta/4)^m r(beta)^{K_tot - m} (3/4)^D at all ones | as (7), even periods not needed | any | HOLDS | L; notation as in row 3 |
| 11 | (12) spatial saving (195) | per fixed word list, extra factor prod r(6 beta)^{S/2} | spatial periods even and >= 4 | any | HOLDS | L. The good colour assignment is chosen per fixed word list (existence from the mean 1/4 per copy). This is valid because each term is bounded separately with its own order of integration. Averaging a per-assignment bound over assignments would NOT give r^{S/2}; the return does not do that (line 209). Conditional tilt <= 6 beta (six staples) after undoing the temporal integrals |
| 12 | (13) band theorem (221) | (1 - Z^v/Z)/2 <= p_*^{floor(h/2)}, 1 - zbar <= 3 p_*^{floor(h/2)} | q_* < 1, 0 < beta <= 1; spatial periods even >= 4; h >= 3 | every side at fixed coupling | HOLDS | L (S >= 2E_* - K_tot >= K_tot - 2D; (3/4)^D r(6 beta)^{S/2} <= a_*^{K_tot}; per-loop sum equals Q_* exactly) |
| 13 | (14) endpoint (244) | q_* < 199/200 on 0 < beta <= 19/20; (6) through 411/500; 5 r(1) sqrt(3/4) > 1, so the q_* sum fails at beta >= 1 | as stated | - | HOLDS | K (my independent file) + L (alternation lemma). The beta >= 1 part is a K3 of one geometric price only; rule 14 (b) applies before it is used to park anything |
| 14 | (15)-(16) positive one-layer law (267) | T = sum_L c_L f_L f_L^*, c_L = (beta/2)^l/(m! prod(2n_a) prod(k_i+1)!); P_h law; 1 - zbar = P_h(sum w odd) | every beta > 0, every finite torus, h >= 3 | any, including SA sides | HOLDS | L (D^k s at 1 = 1/(k+1)!; tr_{R^4}(g -> x g y^{-1}) = 4 Re x Re y; definite charge of f_L) |
| 15 | (17) factorial moments (290) | E prod (N(omega))_{a} <= prod (2/abs(omega))^{a} [prod K_omega^{a} 1](1) | as (15) | any | HOLDS | O (same marking mechanism as (6) and (21); the factor 2/n = 4/(2n)) |
| 16 | (18)-(19) (300) | fast crossings <= 12 V (1 + log N) exp(delta N - d^2/(2N)); P(l >= R) <= inf exp{3 beta V (e^lambda - 1) - lambda R} | every beta > 0, cube side d | any | HOLDS | L ((K_omega 1)(1) <= (beta/(6B))^n by log-convexity of H; Chernoff with cosh t <= e^{t^2/2}; pointwise J^{beta'} <= e^{3V(beta'-beta)} J^beta) |
| 17 | (20) exact loss on SA sides (328) | abs((1 - zbar) - P_h(B_mid)) <= 12 d^3 (1 + log N) e^{-d sqrt(delta)/2} + e^{-(6 log 2 - 3) beta d^3} | SA: d = r_phys L^k, h = floor(d/32), beta_k | physical SA sides | HOLDS | L |
| 18 | scale of the loss (346) | B_beta = log H(beta) = beta - (3/2) log beta + O(1), delta_beta = log(beta/B_beta) | large beta | - | HOLDS | L |
| 19 | (21) prefixes of long words (359) | E N_gamma^seg <= 3 B_beta (beta/(6 B_beta))^m | every beta > 0 | any | HOLDS | L (rotation cancels 1/n; covariance (P - B)^{-1}/2; abs(q_i . R_gamma q_j) <= 1) |
| 20 | (22) operator and heat error (375) | 0 <= B <= T; trace and top ratios of A against T in [(1 - eps)^h, 1] and [1 - eps, 1] | every beta > 0 | any, including SA sides | HOLDS | L |
| 21 | (23) explicit full seed comparison (407) | abs(Phi_2(D; beta) - Phi_A) <= 30 D[-log(1 - eps_D)] | every beta > 0 with N_0 >= 1, eps_D < 1 | SA sides; loss -> 0 faster than any power of D | HOLDS | L (fold telescoping by axis permutation; both log losses have one sign; 2D x 15 = 30 D) |
| 22 | K3 (24)-(26) (425) | the absolute odd-winding price is >= exp[(1/2 - o(1)) V log beta] | SA cubes, SA couplings | physical SA sides | HOLDS | L for the bulk exponent (per bulk site 6m log(beta/2) - 6 log m! - log(6m+1) - 3 log H(beta) = (1/2) log beta + O(1) at m = beta/2, using log H(beta) = beta - (3/2) log beta + O(1)) and the Eulerian count; O for the boundary and winding insertion. Rule 14 (b) applies before this is used to park the absolute-sum method |
| 23 | second derivation (455) | S^3 moments sum_pairings/(2^k (k+1)!); n! = m! prod(2n_a) x labellings; marked segment identity | every beta > 0 | any | HOLDS | L for the moment formula (Gaussian radius moment 2^k (k+1)!) and the list count; O for the segment part. Same author, so not an independent check of (15) |
| 24 | (27) area bound (467) | abs(E (1/2) Tr U_rect) <= min{1, [6 q_*^{R_1}/(5(1 - q_*))]^{floor((H_0-1)/2)}} | 0 < beta <= 19/20; spatial periods even >= 4; 1 <= H_0 < h; R_1 >= 1 | every side; nontrivial for R_1 above about 1100 at 19/20 (guide) | HOLDS | O for the steps special to (27): alternate internal layers avoiding both horizontal sides, nested contraction norm sum_{alpha,gamma} e_alpha Z conj(e_gamma) R_{alpha gamma} <= 4 abs(Z) for orthogonal R, selected links absent from the loop; L for the shared chain (1)-(12) and the final sum (6/5) q_*^{R_1}/(1-q_*) |
| 25 | (28) joint marking (491) | E prod C_a <= prod (beta^{m_a}/2^{m_a - 1}) prod_x I(l_x) | disjoint label sets, distinct endpoints | any | HOLDS | O (auxiliary edges; H(beta sqrt(uv)) <= sqrt(H(beta u) H(beta v)) splits the radial integral with power three) |
| 26 | (29) local comparison (507) | I(k) <= (3B)^{-k}; I(k) <= (3 beta)^{-k} e^{Ck/beta} for k <= (log beta)^3 | large beta | - | HOLDS | L (1 - r(x) <= C_1/x; split at u = 1/2) |
| 27 | random walk limit (515) | the next m steps converge in total variation to independent uniform steps, m = o(beta), m < d | large beta, uniform in h >= 3 | - | HOLDS | O (3 V beta r(beta) <= E l <= 3 V beta by one-sided derivatives at beta; upper density 6^{-m} e^{Cm/beta}/r(beta)). Not load-bearing |
| 28 | (30)-(31) fast segments (529) | discarding any segment with displacement b in <= c_A b sqrt(beta) steps costs <= C_A V e^{-A b/sqrt(beta)} | large beta, SA cubes, 4 ceil(sqrt(beta) log beta) + 4 <= b <= d | SA sides | HOLDS | L (disjoint slab crossings, at least ceil(J/2) short ones, entropy e^{J/2}(1 + 2H_c)^{3l}, P_beta <= beta^{-B}, c_A = alpha/16); constants existential |
| 29 | consequences (557) | improved (20), (22), (23) with b_0 = ceil(C_0 beta^{3/2}); loss o(D^{-p}) on SA for A C_0 > (p+4) 3 pi^2/11 | SA | physical SA sides | HOLDS | L |
| 30 | strengthening of section 9 (565) | K3 lower bound survives the pruning at b_0 = ceil(C_0 beta^{3/2}) | SA | physical SA sides | HOLDS | O (tours in p^3 open cubes of side s = floor(b_0/10); a short segment sees at most one connector, displacement <= 5s < b_0; connector cost o(V)). Rule 14 (b) as in row 22 |
| 31 | (32) (575) | Q_* <= 240 d^2 e^{-(d-1)/200} <= 1/8; 1 - zbar <= 3(1/14)^{floor(u/2)} < 1/4 | 0 < beta <= 19/20; even cube d >= 2^16; u >= 3 | every even d >= 2^16 | HOLDS | L + K |
| 32 | consumption (582) | Perron-Frobenius simplicity, neutral top vector; a^16 + c^16 <= 2/2^16 <= 1/200 at D = d/2 >= 16u | any beta > 0 on u x d^3 | any | HOLDS | L + K. Repeats row 2431 Cor 4.2's numerical step (checked by row 2434); T >= 0 is needed for the 16th-power step and holds (reflection positivity, positive character coefficients) |
| 33 | scope of discrimination (594) | U(1): 5(I_1/I_0)(19/20) sqrt(3/4) > 1; 5D: 7 r(19/20) sqrt(3/4) > 1; Q_8 E x0^4 = 1/4 vs 1/8; 2T E x0^6 = 3/32 vs 5/64 | as stated | - | HOLDS | K. The bullets claim non-transfer of the method only, not a separation of theories |
| 34 | (33) electric part of the defect (616) | abs(Phi_2(D; beta) - Phi^0(D)) <= 30[-log(1 - x_D)] | 0 < beta <= 19/20, even D >= 4, x_D < 1 | x_D < 1 needs D of order 5500 at q_0 (guide) | HOLDS | L (per fold 2[-log zbar(D)] - [-log zbar(2D)], weights 15; V <= 8D^3, d >= D on every fold box) |
| 35 | neutral truncation (628) | zbar >= 1/8 at every beta > 0; neutral discarded fraction <= 8 eps | every beta > 0 | any | HOLDS | L |
| 36 | ledger (634) | the reach table | - | - | HOLDS | consistent with section 4 below |

No item FAILS. No item needs a corrected statement. The only remark is notational (rows 3, 10).

## 4. Scale reached

Physical scale on Oct/SA means sides of order exp(3 pi^2 beta/11) at the family's own coupling beta_k, which tends to infinity along the cutoffs (SA late cutoffs have beta >= 2^1600 by the brief's weak-control note). A fixed bare coupling is a point on no family trajectory at late cutoffs.

| Estimate | Coupling | Largest side | Reaches physical scale of a family? |
|---|---|---|---|
| (1)-(6), energies | fixed 0 < beta with 5 r(beta) < 1; proved through 411/500 = 0.822 (threshold about 0.82222, guide; row 2120) | unbounded; periods >= 3 | No. Fixed coupling just above the strong endpoint 0.816009490 |
| (7)-(14), (13), (32) | fixed 0 < beta <= 19/20 (q_* < 1 up to about 0.9566, guide) | unbounded; even spatial periods >= 4, any h >= 3; zbar > 3/4 needs d >= 2^16 (proved), about 4914 at 19/20 (guide, same crude bound) | No. Strong-coupling side of the band, fixed coupling. At beta = 19/20 the formula exp(3 pi^2 beta/11) gives about 13 spacings, but that number has no family meaning at a fixed coupling |
| (27) | fixed 0 < beta <= 19/20 | unbounded; decay rate per unit area at least about (1/2) log(200/199) once R_1 log(1/q_*) exceeds log(6/(5(1-q_*))) (about R_1 > 1100 at 19/20, guide) | No, same reason |
| (33) | fixed 0 < beta <= 19/20 | needs x_D < 1, about D >= 5500 (guide) | No, same reason |
| (15)-(23), (28) | every beta > 0 | no limit; includes D = r_phys L^k at beta_k | Yes, as an error bound on a truncation only. It does not bound Phi_A, P_h(B_mid) or theta^neu |
| (29)-(31), improved (23) | large beta (SA) | SA sides d = exp((3 pi^2/11 + o(1)) beta) | Yes, error bound only |
| (24)-(26) and its strengthening | SA couplings | SA sides | Yes, as a lower bound on a proposed absolute upper bound (method obstruction) |

No estimate is restricted to short times (all h >= 3), to power-of-beta boxes (except the segment scales b ~ beta^{3/2} of section 11, which concern the truncation), or to thin geometries (the band results need all three spatial periods even and >= 4 and give nothing useful in a direction with a short period).

## 5. Novelty and strength of each new input

Greps of the lane at 17f4ff74cb (all .md, excluding the return): "radial (tree|walk|lower)" 4 files, none with this inequality (contexts read: gap-invent-selective-max.md:130, cmtev-crux-grok-4.7-check.md:118, ym4d-fresh-attack-astra63/build.md:49208, ym4d-method-transfer-astra63/transfer.md:42791); "shared.radius" 0; "411/500" 0; "positive one-layer" 0; "visit penalty" 1 file, ym4d-exercise-1208/committee-snapshot/carbon/B-carbon.md, inside a committee folder, so NOT read (brief); "rank-one (expansion|sum|decomposition)" 3 files, different objects by their matched lines (gap-unit-check-astra.md:126, ym4d-two-slab-b-astra63/solution.md:9890, transfer.md:529). FINISH rows with "twist/electric/flux" and an in-band number were listed and their matched context read; the electric results on file are below the band or are not twist bounds: row 2097 (checked row 2101: one-cut electric component bound at beta = 4/5, one colour class integrated), row 1896/1909 (a local temporal electric sub-unitarity constant kappa_el, not a twist ratio), rows 2120, 2133, 2138, 2139 (walk lines, killed K3 at 1, 0.931, 9/10, 4/5).

N1. Band electric estimate (13), (14), (32). Class (a): PROVED (section 3, rows 1-13, 31) and new on file. Ingredients already on file and credited or traceable: sphere-to-ball walk and u(6 beta) damping (row 2138, credited at line 19), four-colouring with one class integrated (rows 2097/2101 and 2138, credited at line 203 via row 2138), the tree threshold 5 r(beta) = 1 at about 0.8222 (row 2120's separate-series test value; not cited by the return), the covering tree (row 2139, credited). New here: the normalized comparison (3), which removes row 2138's binding step Z^k/Z <= 1; the radial tree inequality (1); the shared-radius visit penalty (7), which supplies the "Gibbs-mean lower-tail bound" that row 2138 named as missing; and the per-term annealed selection (12) combined with (7) into q_* < 1 up to about 0.9566 (guide). Consistency with row 2133: its kill (beta >= 0.931) covers per-colouring bounds uniform in the exterior; its Remark (a) leaves the annealed form undecided. The return integrates the selected links, so it is of the annealed kind and does not contradict row 2133. Strength: it is the electric number of row 2431 Cor 4.2 (checked row 2434) at a fixed bare coupling. Free-field test of that number (form on file): a free massive field without centre has zbar = 1 and passes; for free Maxwell the analogous electric flux sectors cost about g^2 u/(2d) per unit flux at time u <= d/32, so their weight stays of order one and the number fails (ARGUED, standard Coulomb estimate; same verdict as row 2431 Remark (i) for weak Z_2). So the number carries gap information, and the return proves it only for SU(2) at fixed beta <= 19/20. It is not progress on the seed: it is not an input on any family (sections 6 and 8). [Rule 14 (b): the "not progress on the seed" part needs two other-provider top-effort checks of this exact text before it is used to deny credit.]

N2. Area bound (27). Class (a): PROVED (row 24, outline depth for its own steps) and new against the lane record: row 825 Theorem A (beta_W < 2/3; checked HOLDS AFTER CORRECTION by row 828), row 831 (the lane reads Durhuus-Froehlich 1980 as already stating beta_W < 2/3; Cao-Nissim-Sheffield arXiv:2509.04688 recorded at 1/6 in Wilson normalization), rows 834/857 (no extension past 2/3; background-uniform slab routes recalled to stop near 0.94). The return's bound is not background-uniform. Not checked by me: the outside literature beyond the lane files and the return's own citation of CNS p. 1. If an outside area law for 4D SU(2) above 2/3 exists, (27) is not outside-first; I found none in external-watch-2026-12-12.md, outside-port-2026-12-12.md, -check.md, -check2.md (grep "area law|Wilson loop|string tension|confine": no in-band item). Not a form of the estimate. Free fields: free Maxwell has a perimeter law and fails it; it says nothing about the neutral spectrum. No consumer on file turns an area law into E(r) (row 825 scope; row 2139 ends at the neutral wall S2).

N3. Neutral reduction (33) at band couplings. Class (c). With (33), "Phi_2(D; beta) <= 1/100 at a fixed band coupling" is equivalent, up to 30[-log(1 - x_D)] (super-exponentially small in D), to "Phi^0(D) <= 1/100", a statement about the neutral excited trace only (the neutral number of the pair, N(r) type). Not strictly weaker: each implies the other with a vanishing change of the threshold. Free fields: without a centre Phi^0 = Phi_2, so it passes for the massive field and fails for the massless field exactly as the seed (rows 2252/2263). [Rule 14 (b).]

N4. Retained truncation and (34). Class (c): equivalent to SeedSA (row 2344, checked row 2348) up to a vanishing additive change of 1/100. (34) implies SeedSA by (23). SeedSA with any fixed slack eta > 0 implies (34) on all but finitely many of its cutoffs, since 30 D[-log(1 - eps_D)] = o(D^{-p}) on SA (rows 21, 29). Not strictly weaker. Free fields: the list expansion exists only for Wilson SU(2); through the equivalence it inherits the seed's behaviour (massive passes, massless and Maxwell fail; rows 2252/2263, 2420). The return says the same (line 646). [Rule 14 (b).]

N5. One-cube route at physical coupling (section 12, lines 582-592). Class (c): by the exact readout (16) and (20)/(30), "zbar(u) >= 3/4 at the SA couplings" is equivalent up to a vanishing error to "P_h(B_mid) <= 1/4 minus that error"; together with theta^neu(u) <= 1/2 these are the two numbers of row 2431 Cor 4.2 (checked row 2434) at the physical scale. Neither is weaker than before. [Rule 14 (b).]

N6. The positive one-layer law (15)-(16) and the moment bounds (17), (21), (28). A tool (exact identity plus moment bounds). New as written on file (greps above). As an input it changes no target: any estimate phrased through it is class (c) with the original.

N7. K3 (24) and its strengthening. Not an input. A proved obstruction to one proposed upper bound (absolute winding prices). The return correctly states that it is not evidence against the seed (line 646). [Rule 14 (b) before it is used to park the absolute-sum method.]

Results the return repeats from the file: the consumption step (row 2431 Cor 4.2, checked row 2434) and its Perron-Frobenius facts (row 2417 as cited by row 2431); the union bound 1 - zbar <= sum_j (1 - z_{e_j})/2 (row 2431 Cor 4.1 (b)); the tree threshold 5 r(beta) = 1 (row 2120); zbar >= 1/8 (trivial). Outside-first: none of the return's band results appears in the outside files on record. external-watch-2026-12-12.md lists nothing in the band; the outside-port check (row 2444 P8) records only S1's conditional family continuation at b = 0.866528 and proved outside ranges up to 0.3626 (Bhattacharjee, Bhattacharya, Lockwood, Romanov, Sessford, Singha Roy, v4, as recorded there). The return's framework credits (OpenAI sigma-model doubling, Grover's crossing identity, Sessford, the Bhattacharjee group, Rayn-McLean, 't Hooft) concern the consumer interface, not its band proofs.

## 6. Band statements (brief step 5)

The return has proved statements at named couplings strictly above 0.816009490: (6) at 411/500 = 0.822, and (13), (32), (33), (27) at every 0 < beta <= 19/20 (816009490 * 20 < 19 * 10^9 is Band.cutoff, replayed). All are far below the weak control (y_F > 2^2800; SA beta >= 2^1600).

- Coupling: bare Wilson beta_W, fixed. Checked (section 3).
- Scale: one fixed coupling, every even spatial side (zbar > 3/4 from d = 2^16), every time >= 3. Not on any family, not at a family's physical scale (section 4).
- Scope: electric twist sectors of the full trace, and planar Wilson rectangles. The neutral sector, and so Phi_2 itself, is not controlled; (33) says exactly that the remaining part of Phi_2 is the neutral fold sum Phi^0.
- Theory told apart, with the Wilson property used:
  - The centre gauge theory Z_2 (a finite subgroup with the same centre) with the same weight exp(beta Re tr U/2): its one-plaquette ratio is tanh(beta) = 0.7398 at 19/20, against r(19/20) = 0.2290 for the SU(2) Haar law (GUIDE, work/py/subgroup_ratios.out). Above its transition (the self-dual point 0.4407 of 4D Z_2; recalled from the literature, not checked in this run) its electric sectors are expected to be nearly degenerate, so zbar near 1/8 (row 2431 Remark (i); row 2281 for weak Z_2). (32) proves zbar > 3/4 for SU(2) at the same beta on cubes with d >= 2^16. So for beta in (0.4407, 19/20] the conclusion of (32) is expected to separate SU(2) from Z_2, and the property that separates them, the small fundamental ratio r(beta) of the Haar law inside q_* < 1, is used in the proof. The Z_2 side is ARGUED, not proved here. This separation is not new in kind: the strong-coupling Kotecky-Preiss result should already give zbar -> 1 up to 0.816009490 (ARGUED: KP bounds absolute activities, so the twisted activities are covered, and polymers that wind cost e^{-cd}); (13)/(32) extend it to 19/20.
  - Q_8 and 2T with the same weight: one-plaquette ratios 0.2451 and 0.2291 at 19/20 (GUIDE; 2T matches SU(2) to four digits because its moments agree through order four). No separation is expected or claimed at these couplings (ARGUED).
  - Weak compact U(1), weak 5D SU(2), thin slabs, coexistence twins: these differ from SU(2) only at weak coupling (brief list). A statement at fixed beta <= 19/20 does not engage them. Spectator: twist ratios are blind to it (return line 594; rows 2214, 2334, 2434).
- Consumer or path: the pair test (row 2431 Cor 4.2 with Theorem OF, checked by row 2434) at the same fixed coupling. With theta^neu(u) <= 1/2 on u x (2D)^3 (open in the band) it would give Phi_2(2D; beta) <= 1/100 at that fixed beta, and propagation (row 2080, checked row 2206) would carry it to all larger dyadic sides at that beta: a seed-type lemma inside the band. Even that has no consumer on a family: rows 2245, 2281, 2344 and 2468 need statements at the family couplings at late cutoffs. The q_* summation stops below beta = 1 (proved 5 r(1) sqrt(3/4) > 1, the return's own K3 for that price only; rule 14 (b) before any use to park it), q_* >= 1 above about 0.9566 (guide), and the SA couplings at late cutoffs exceed 2^1600.

Reading against the brief of row 2485 (BRIEF-2485 lines 295-299, useful results (i)): (13)/(32) are proved statements about the actual SU(2) measure at a named coupling strictly inside the band, partial (electric only), not on a family, with a stated path that still needs the neutral half and has no family consumer. Against the yardstick line ("Lemmas proved inside the band: none strictly above 816009490/10^9. Outside partial in-band results exist (row 2444 P8; row 2447); none is a seed estimate"): if accepted after the team's checks, these are the first proved in-band results on file (partial, electric and Wilson loop), none a seed estimate. Whether that changes the yardstick wording is the lead's decision; one cross-provider check (this file) does not by itself meet rule 12 (b).

## 7. Selectivity (brief step 6)

The return claims no separation of theories (line 594 says, for U(1), Maxwell, 5D, finite groups, mixtures, spectators and power-tuned theories, that no assertion follows). I checked its integer tests (section 1b) and that each bullet claims only non-transfer of the method. So there is no claimed separating step whose use must be checked. The one separation I find (Z_2 above its transition, section 6) is not claimed by the return, is ARGUED on the Z_2 side, and extends one already implied below 0.816009490. [Rule 14 (b): "tells apart none of the listed theories at its couplings" must not be used to deny credit without the two other-provider checks.]

## 8. Consumer (brief step 7)

The return states no sufficient estimate other than the forms, and uses no outside heat criterion (GA30, TR42, RF42 are not used; line 632: no theorem of the December thread is used). Its consumer paths:
- Pair test at fixed coupling: the numerical step is re-proved (row 32 of section 3, HOLDS; it repeats row 2431 Cor 4.2). The passage from theta_3(D) <= 1/200 to Phi_2(2D) <= 1/100 is CITED from row 2431 (Theorem OF, Lean OneFoldSA.lean lines 69-81) and was not replayed by the return or by me; it is checked on file (row 2434). Family: none (fixed beta). Phase and field domain: bare Wilson lattice. Still needed: theta^neu(u) <= 1/2 at the same coupling and torus; and, for rows 2245/2281/2344/2468, the same pair at the family couplings on infinitely many cutoffs.
- Direct entry to SeedSA through (23): needs (34), which is the seed (section 5, N4). The SA consumer (SeedConsumer.lean lines 130-163) is CITED by the return and not replayed by me.
- One-cube route at physical coupling: needs P_h(B_mid) + error <= 1/4 and theta^neu(u) <= 1/2 (N5), the two numbers at the physical scale.

## 9. First unproved step

Exactly as the return states it (line 646), and I agree that it is the first unproved step toward the seed: for one admissible common SA choice (L, M, g_0) with the fixed-observable witnesses of Stage0.lean lines 298-326, an even fixed r_phys >= 2, D = r_phys L^k and the four retained transfers A_j of (22)-(23) (or the section 11 improvement), there are infinitely many k with

  Phi_A(D; beta_k) <= 1/100 - 30 D[-log(1 - eps_D)].   (34)

This is an equivalent restatement of SeedSA (row 2344): (34) implies SeedSA, and SeedSA with any fixed slack implies (34) on all but finitely many of its cutoffs (section 5, N4). It is not weaker. [Rule 14 (b).]

On the band line the first unproved step is the neutral number theta^neu(u) <= 1/2 on u x (2D)^3 at one coupling in (0.816009490, 19/20] (the neutral half of row 2431 Cor 4.2; an N(r)-type form). Even if proved, it would give a fixed-coupling in-band seed lemma with no consumer on any family.

## 10. What this check did not do

- Depth: (17), the steps special to (27), (28), the random walk limit, the segment part of section 10, and the strengthening of section 9 were checked at outline depth only (section 3). Everything else load-bearing was re-derived line by line by me.
- Not replayed: OneFoldSA.lean, SeedConsumer.lean, and the GapChain files the return cites (I read Stage0.lean line 151 and SeedStatement.lean lines 23-37 only).
- Not read: the December outside thread; the primary texts of Durhuus-Froehlich and Cao-Nissim-Sheffield (lane records only); any outside area-law literature beyond the lane files; the committee folders (including the one file "visit penalty" matched) and any other check of this return (row 2486 was not waited for).
- The return's preliminary Python guide was not rerun (the return uses none of its values).
- One checker (Anthropic) against an OpenAI author. This is one cross-provider check, not an audit, and not the two other-provider checks that rule 14 (b) requires before any verdict here is used to reject, park or deny credit.

## 11. Verdict summary

1. Correctness: all 36 PROVED items HOLD as written. No line fails and no statement needs correction. One notation remark: in (11) read "A_i" as the stop operator at the departure label of the closing step.
2. Lean: both return files replay on Lean 4.36.0 (12 theorems, no axioms). My independent rebuild of every constant (16 theorems, no axioms, forward Wallis encoding) agrees, and three false variants are rejected.
3. Scope and scale: (13), (27), (32), (33) hold at every fixed bare 0 < beta <= 19/20 (and (6) through 411/500), strictly inside the band, on every even side, for the electric sector and Wilson loops only. Only the truncation bounds (15)-(23), (30) and the K3 obstruction (24) reach the SA physical sides.
4. Novelty: the band electric bound and the area bound are new on file (class (a)). No claimed step tells SU(2) apart from a listed theory, and no family consumer exists without the neutral half. (33), (34) and the one-cube route are class (c).
5. First unproved step: (34), which is SeedSA up to a vanishing change of 1/100. On the band line it is theta^neu(u) <= 1/2. Rule 14 (b) applies before any class (c), K3 or no-consumer verdict here is used to reject, park or deny credit.

RESULT: All 36 PROVED items of the row 2485 return HOLD at their stated scopes, with no failing line and no corrected statement (checked by Claude Opus 5.5, one cross-provider checker: line by line for the band chain (1)-(14), (32), (33), the consumption step and the truncation chain (15)-(23), (29)-(31); outline depth for (17), the steps special to (27), (28), the random walk limit, the segment part of section 10 and the strengthening of section 9). Both return Lean files replay on Lean 4.36.0 with no axioms, and my independent Lean rebuild of every constant (16 theorems, no axioms) agrees. Proved strictly inside the band: (13), (32), (33) and the area bound (27) for bare Wilson SU(2) at every fixed 0 < beta <= 19/20 (and (6) through 411/500), on tori with even spatial periods >= 4, every time >= 3 and every side (zbar > 3/4 from d = 2^16), electric sector and Wilson loops only. Nothing reaches the physical scale of a family except the truncation-error bounds (15)-(23), (30) and the K3 obstruction (24) on the SA sides. The band electric bound and the area bound are new on file (class (a)) but are not seed inputs: no claimed step tells SU(2) apart from a listed theory, and there is no consumer on a family because the neutral half theta^neu(u) <= 1/2 is missing. (33), (34) and the one-cube route are class (c), so no new input is progress toward the seed in the rule 13 (d) sense; rule 14 (b) applies before this or the K3 verdicts are used to reject, park or deny credit. First unproved step: (34), Phi_A(D; beta_k) <= 1/100 - 30 D[-log(1 - eps_D)] on infinitely many SA cutoffs, which is SeedSA (row 2344) up to a vanishing additive change of 1/100.
