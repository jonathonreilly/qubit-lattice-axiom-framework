# Check of row 2500 (plan-A-astra63.md) against brief A (row 2501)

Checker: Claude (Opus 5.5), laptop session, 2026-12-18.
Status: DONE 2026-12-19 (UTC). Written as the check proceeded; final verdict in sections 1-9 and the RESULT line.

Sources (all paths relative to LANE = ~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030):
- INPUT: LANE/library/plan-A-astra63.md
- BRIEF: LANE/ym4d-plan-2498/A.txt
- PLAN: LANE/library/next-plan-astra63.md; PLAN check: LANE/library/next-plan-astra63-check.md
- BUILD: LANE/ym4d-fresh-attack-astra63/build.md
- Supporting files of INPUT: LANE/ym4d-plan-A-2500/

Order of work: primary files first; no verdict on INPUT read before my own verdict is written.

## Log of work (kept as the check proceeds)

- Read BRIEF A (A.txt, 19 lines) and the full sent brief BRIEF-2500.txt (41 lines) in full.
- Read INPUT plan-A-astra63.md lines 1-1001 in full.
- INPUT's own status (INPUT:9, 29-35, 1001): (A) not proved; main result is the two-sided comparison (44); INPUT states "I claim no strict weakening from this restatement" (INPUT:35).

- Read PLAN (next-plan-astra63.md, 510 lines) and its check (next-plan-astra63-check.md, 595 lines) in full. PLAN check is a check of PLAN, not of INPUT.
- Read BUILD at: 8060-8130 (sec 62 hypotheses, (493)-(497)), 8408-8440 (sec 67, (509), Cor 185: S from cited release declarations, "I did not run this Lean project"), 8896-9100 (secs 77-81: Lemmas 205-208, Thm 209, Thm 210 (540), (541), Thm 212 (542), (543), Lemma 213, Thm 214 (545), Cor 215 (546)), 16030-16240 (sec 209 (974), Lemma 458 (979), Cor 459, sec 212 Lemma 460 (981), Thm 461 (982), Cor 462, Lemma 463, Thm 464), 18270-18400 (Thm 537 (1119)-(1120), Lemma 538 (1124), Thm 539 (1126)).

### Provisional reading after the first pass (to be confirmed below)
INPUT proves no part of (A). Every main statement it makes is either an equivalent restatement of d(C) (with d preserved: (13) one direction, (21), (32), (44)) or a bound on a sub-part of the doubled-period cost by a constant or by o(C_j) ((35)-(38)). None reaches any tolerance epsilon<1 with a ceiling. The first unproved step INPUT names (INPUT:29-35) is (A) itself, restated; INPUT says so.


- Read BUILD further at: 26655-26720 ((1689) Theorem 794, (1691), (1692) Theorem 795), 30225-30290 (sec 500, Thm 913 (1939), (1940), Thm 914 (1941)), 32247-32275 (sec 550, (2066), (2067)), 17281-17295 (Lemma 502), 17745-17778 (Prop 519, (1082), (1083)), 29530-29600 (Lemma 887, Thm 888 (1889)), 52497-52512 (sec 993, (3459)), 18212-18222 (sec 256 setting, (1114)), 34500-34515 (sec 592, (2216), (2217)), 53085-53127 (sec 1004, Prop 1659, (3499)), 18024-18031, 18410-18412, 30971, 31283, 31616, 31632-31636, 31741-31747 (conventions INPUT cites for its common choice), 27018-27044 and 27138-27166 (secs 425-426: Props 805-806, Thm 810, the crossed model and its scope paragraph).
- Read FR62 (outside thread at the pinned commit, research/mass-gap/ym4d-20261215/followup/force62.md) lines 1-45 and the row 2487 check of FR62 (1) (check-astra-thread-r63-opus.md:132-147). INPUT uses FR62 only for the expression C(t)=2P(t)-P(2t)/8 (INPUT:53); FR62 (1) is an identity on a finite torus; not load-bearing for any INPUT bound.

### Unexamined dependencies (search of LANE/library and FINISH rows before 2500)
A search of LANE (all .md files, excluding BUILD and INPUT) and of FINISH rows up to 2499 for the BUILD results INPUT imports gave:
- (1689) Theorem 794 and (1692) Theorem 795, with (542) Theorem 212 and Lemma 502: listed in check-november-pressure-carbon.md:151 (row 2480, Carbon) as package H2, "CHECKED in row 2469 as Category (a) - mathematically valid, missing only Lean replay". Row 2469 (FINISH:2577) checked the witness re-selection behind (524)-(542); it re-derived (528)-(542). I found no row that re-derives the proofs of (1689) or (1692) themselves; row 2480 lists them as used inputs. Status for this check: CITED, with a recorded upstream check of their witness basis only; not re-derived here.
- Theorem 539 (1126), Theorem 537 (1119)-(1120), Lemma 538 (1124), Lemma 458 (979), Lemma 460 (981), Theorem 461 (982), Theorem 464 (983), Cor 215 (546) and its proof, (2066) with Theorems 913-914, Theorem 888 (1889), Proposition 519 (1082): no check of any of these is on record in LANE/library or in FINISH rows before 2500. They are UNEXAMINED dependencies of INPUT. Every one of them was written by the same author model family as INPUT (BUILD = OpenAI GPT-6.3 Astra build).
- BUILD sec 67 Cor 185 (schedule condition S from (509)) rests on cited Lean declarations of the November release that BUILD itself says it did not run (BUILD:8412-8423). Row 2480 lists this as H1, "CITED ... un-replayed in Lean".
- Re-read INPUT lines 1-1001 in full after a context compaction of this session (INPUT unchanged; sha256 prefix 80f3e65e614a34fb). BUILD sha256 0632697f...d846d equals the value INPUT records (INPUT:39). Other sha256 prefixes: A.txt c078bf8699b8993a, PLAN 2b9a5d5049dd3eaf, PLAN check bbe0b2f8886bdb02, Row2500.lean 149a1e3841540be0.
- Verified INPUT's public citations on the staged release on the Mac mini (~/ym4d-runs/astra-A-2500/_releases/OpenAI-YM-20261104): lean/Comparators/Matching/Solution.lean:8-12 (theorem perturbativeMatching), lean/YM/Gauge/MatrixGroup.lean:116-121 (price u = 1 - Re tr(mat u)/repDim; chord^2 = 2 price), lean/YangMills/WilsonLattice.lean:20-33,48-57 (plaquette, wilsonEnergy, Haar-prior wilsonLaw, family moments). They say what INPUT uses them for (INPUT:41, 608).
- Wrote my own Lean file work/Check2501.lean (34 theorems) before opening Row2500.lean. Ran it on the Mac mini (section 8). Only then read Row2500.lean and its logs, for coverage only.
- No Python or other numerics were used. No repository was edited.

## 1. Verdict in brief

INPUT does not prove (A) and does not claim to (INPUT:9, 29-35, 1001). I found no counterexample and no proof error in the steps I re-derived. Each main result either transports the escape frequency d(C) unchanged in both directions ((21), (32), (33), (37), (38), (44)), or bounds it by the escape frequency of another uncontrolled sequence in one direction ((13)). The remaining results subtract parts of C_j that are bounded ((35)-(37)) or o(C_j) off a set of upper density zero ((38)). No result reaches a fixed tolerance eps < 1 for C with a finite ceiling. The first unproved step is (A) itself, in the equivalent form INPUT:29-35. INPUT's statement "I claim no strict weakening" (INPUT:35) is correct. Most conclusions rest on BUILD results that no check on record covers (section 7).

## 2. The target and the quantifier check for A

Target (A.txt): inf_{M>0} liminf_J rho_J((M,inf)) = 0, rho_J(E) = #{0<=j<J: C_j in E}/J, C_j = 2P(t_j) - P(2t_j)/8, P = t^4 p_1, t_j = 2^j t_*, on one common extraction.

CHECKED by Claude Opus 5.5 (row 2501): (A) holds iff for every eps > 0 there is M < inf with #{j<J: C_j > M} <= eps J for infinitely many J. The ceiling M may depend on eps; the good prefixes may depend on M. Each C_j is taken after refinement and spatial opening, so every ceiling here is cutoff-independent. INPUT's restatement INPUT:31-33 (with D_j in place of C_j) has exactly these quantifiers. CHECKED.

What INPUT proves about prefixes:
- Every-prefix bounds with a fixed finite ceiling exist only for the paid remainder r_j of (8) (fraction above M at most K_3/M on every prefix, INPUT:166), for the averaged excess in (10) (INPUT:181-183), and for the bounded parts in (35)-(37). None of these is C_j.
- Every-prefix transfers: (13) INPUT:203-208, (21) INPUT:465-469, (32) INPUT:635-639, (37) INPUT:726, (38) INPUT:736-740, (44) INPUT:852-860. Each bounds the count of C above a dilated ceiling by a fixed multiple of the count of another sequence above a ceiling, plus a fixed number of endpoints, on the same prefix. INPUT takes the lower limit at a fixed ceiling first and then lets the ceiling grow. This order is correct (it gives inf_M liminf_J). INPUT never assumes one set of good prefixes for different ceilings (INPUT:469). CHECKED.
- Does any result reach a fixed tolerance eps < 1 for C with a cutoff-independent ceiling? No. The only absolute bound on C_j is C_j <= 2P_j = O(t_j^2) from (1689). That bound is pointwise and controls no frequency. The sequences T_j, U_j, C_j - S_j, Y^loc_j and t_j^3 log(t_j) D_j have the same escape frequency as C; m_j has escape frequency at least d(C)/2. No result bounds any of them in frequency.

## 3. Claim table

Format per entry: lines; claim; inputs (U = no check on record, see section 7); my check; verdict. "Re-derived" means I derived the step myself from the stated inputs, CHECKED by Claude Opus 5.5 (row 2501). "Lean" names theorems of my file Check2501.lean (section 8).

C1. INPUT:47-51. Opening identity abcd p_4(a,b,c,d) = abcd p_3(b,c,d) + g(a;b,c,d); refine-first equals open-first; volume normalization of (3459). Inputs: finite-mesh transfer, (541)-(543). Check: re-derived (log trace = power of the top eigenvalue + log normalized power sum; opening cost CQ/L by (541)-(542); then g/(tL^3) -> p_1(t) as L -> inf). Same result as the PLAN check (next-plan-astra63-check.md, 6CQt^4/L). Verdict: HOLDS given (541)-(543).

C2. INPUT:53-59. C(t) = 2P(t) - P(2t)/8 (ground power cancels at one coupling); 3P/2 <= C <= 2P; P = O(t^2); the scalar p_1 = c/t^2 passes (1689) and violates (A). Inputs: (1689) j = 0. Check: P(2t) <= 4P(t) from (2t)^2 p_1(2t) <= t^2 p_1(t); then 3P/2 <= C <= 2P. For p_1 = c/t^2, C = (3/2)c t^2 -> inf. Lean: C_bounds, doubling, scalar_checks. Verdict: HOLDS given (1689).

C3. INPUT:63-74. Identity (1); for y = 2x, z = 4x the left side is >= x kappa(x)/2. Inputs: symmetry of the four-length log mass; (1689) j = 2 (a kappa(a) nonincreasing); kappa >= 0 (monotonicity). Check: pair relation x kappa(a) + g(x;a) = a kappa(x) + g(a;x) re-derived from the opening identity in two orders; (1) is (xz) - (xy) - (yz) of the pair relations. Lean: crossing_poly, crossing_from_pairs (any commutative ring), twoDrop_lower_4. Verdict: identity (1) HOLDS (algebra); the bound HOLDS given (1689).

C4. INPUT:78-97. (2): (1/2)C(4R) <= P(4R) <= W(4R) <= 224 R kappa(R;2R,4R) <= (448/5)(H^late_R + H^early_2R). Inputs: (1), (1689) for j = 2,1,0 with all lengths R, 2R, 4R > Q (inside the scope of BUILD:26665-26671). Check: coefficients 6R, -7R, R; kappa(2R) <= kappa(R)/2 gives (5/2)R kappa(R); the two positive terms are G_{2R}(1/2) - G_{2R}(1) and G_R(2) - G_R(8) by spatial permutation; the minus term (drop R -> 8R on (2R,2R,4R)) is >= 0. Opening chain: each step drop <= b_0 - a, re-derived for the three steps (spectators (2R,4R), then (4R), then none; densities after shortening to R are <= b_0 by monotonicity), so x_{k+1} <= 2 x_k and a_0 <= 7(b_0 - a_0). b_0 - a_0 <= kappa/(8R^3) since a_0 >= p_2(2R,4R). Lean: crossing_coeffs, twoDrop_lower, opening_step, opening_chain, four_pow, shape_chain, const_224. Verdict: HOLDS given C1 and (1689).

C5. INPUT:99. A time-independent multiplicity costs zero in both H's. Check: immediate (differences of log traces at two times on one section). Verdict: HOLDS. It is a remark, not an advance.

C6. INPUT:103-107. (3) |k_T| <= K T [E + kappa(delta_0 T; b,d)] on limiting lists. Inputs: (1889) Thm 888 (BUILD:29553-29559), (1082) Prop 519 (BUILD:17755-17774), both U. Check: INPUT's (3) is the statement I read at BUILD:29553-29559; use is on limiting lists only. Verdict: CITED at correct scope; first unsupported line for everything that uses momenta is INPUT:103.

C7. INPUT:109-118. (4) M_{R,k}(s) <= M_{R,0}(s); a ground occurrence lies in the zero sector. Inputs: (1082) (nonnegative translated traces, continuity in real fractions). Check: re-derived (Tr(T^n U(x)) = integral of a pointwise nonnegative kernel; Fourier coefficients of a nonnegative absolutely summable series are bounded by the zeroth). Verdict: HOLDS given (1082).

C8. INPUT:120-142. (5), (6). Inputs: (3), (4), Hoelder convexity of log M_{R,0}. Check: T kappa(delta_0 T;b,d) <= delta_0 T^2 b d p_3(eta R,eta R,eta R) <= 256 delta_0 eta^{-4} W(eta R) for eta <= delta_0, T in {R,2R,4R}; the k-sum costs K_a(1+W)^3; (6) by G_R(v) >= G^0_R(v) and convexity of G^0_R. Verdict: HOLDS given (3), (4).

C9. INPUT:145-166. (7), (8): C_j <= 2W_j <= K_1(B_{R_j} + B_{R_{j+1}}) + r_j with bounded prefix averages of r_j. Inputs: (2), (6). Check: eta R_j = t_{j-q}, 2 eta R_j = t_{j-q+1}; W_{i+1} <= 16 W_i; b_{j-q}, b_{j-q+1} <= b_j + V_j; 2K b_j <= W_j/2 + K'; sum_{j<J} V_j <= q[b_{-q} + (J+q) log 16] (each decrease is charged in at most q windows; total decrease <= initial height + total rise). Lean: W_doubling, downVar_le, downVar_le_nonneg. Verdict: HOLDS given (2), (6).

C10. INPUT:168-208. (9)-(13) and m_R <= K_s R^2; d(C) <= 2 d(m). Inputs: (4), (8), (1692) (time sR/2 on sides >= R: inside the scope of Thm 795). Check: B_R <= (1/2 - s) m_R + O(1) from the two displayed inequalities; (11) by summing (9) over bins through floor(u); (12) by pigeonhole over ceil(e^{gamma m}) <= 2 e^{gamma m} pieces; N_m >= e^{s m} gives M_{R,0}(s/2) >= e^{s m/2 - s/2}; (13) from the pointwise step, one shifted endpoint and Markov; inf over M of 2f(M) + A_2/M with f nonincreasing gives 2 d(m). Lean: step13, cnt_union3, cnt_shift1, markov, prefix13 (the full prefix inequality (13) from the pointwise hypotheses and (10)). Verdict: HOLDS given (4), (8), (1692). Note: one-way; no converse d(m) <= c d(C) is proved.

C11. INPUT:210-316. (14), (15) with proofs (16)-(18). Inputs: (2066) (BUILD:32251-32262; h > 16Q, sides >= 8h, slot clearances, all imposed at INPUT:214, 238), (1692) (times zeta h, ch/2 on side 2h': in scope). Check: compression costs e^{h'E}; (17) by the gap expansion with energy cut D/h and heat sums bounded by (1692); sampling interpolation E||V_a f||_1 <= b||f||_1 (volume-sampling identity) and the telescoped error (1+r+r^2+r^3)(1+r)d; annihilating the separated tests kills the approximant's integral, giving (18); w = 32z with 128 lambda <= eps and 32((1-4 lambda)/16 - 4 lambda) >= 1 gives (14); rank-n Auerbach bound gives (15). Verdict: HOLDS given (2066) (U) and (1692).

C12. INPUT:318-358. (19), (20), scalar compression D/(n+1)^3. Inputs: (12), (14), (20), (1082) label transfer (U), m <= K_s R^2. Check: greedy orthogonal choice gives L >= D/(n+1); Helly-type intersection plus Caratheodory gives >= L/(n+1)^2 disjoint representations; parameters h = alpha sqrt(m), E = (m+2)/R, z = ceil(bm) with 3 eps b < d/4, 3 C_eps h^2 < dm/4 give log-dimension loss <= dm/2 + O(1) and error e^{-c_2 m}; zero momentum gives translation invariance. The scope paragraph INPUT:358 is accurate. Verdict: HOLDS given (2066), (1082).

C13. INPUT:360-469. (20a)-(25): 0 <= Y^loc <= Y^all <= P + 2, Y^all - Y^loc <= K, Y^all <= K't, d(Y^loc) = d(Y^all) <= d(C) <= 3 d(Y^loc). Inputs: (3), (4) (U via (1889), (1082)), (1689), (1691), (3459), and C14 for the additive part. Check: D_all <= e^{2 Lambda} Tr e^{-tH_L}; inverse time t^2 gives 2t + t^3 F(t^2) = O(t); zero-sector log density -> F(u) (labels <= C(LE + L^2) by (3) and kappa(delta_0 L;L,L) <= CL from (1691)); (22) by exponential Markov at a differentiability point; (23) e >= F/u = p_1, e <= 2F(u/2)/u; (24) e(v) <= 4(u/v)^2 e(u); i <= j and at most three j per i (j' >= j + 3 gives factor <= 1/16); i >= j/2 - O(1) since e(u_j) <= C/u_j^2; window [3e/4, 5e/4] inside [e_t/32, 2e_t]; (25) with c = alpha/16. Lean: density_consts, window_consts. Interpretive sentence INPUT:409 ("cannot by itself account for failure of (A)") is an ARGUED reading of Y^all - Y^loc <= K, not a theorem. Verdict: HOLDS given the inputs; two-sided.

C14. INPUT:471-536. (26), (27), random-subspace lemma, cost of imposing (20a). Inputs: (2066) product form for k separated patches (U). Check: number of matrices e^{C k h^2 + 2z}, norm sum e^{C k h^2 + 2hE}, error e^{C k h^2 + 2hE - 2z}; k h^2 <= C Lambda and 2hE <= 6 Lambda on both grids; log #matrices <= CV + B Lambda; condition log(2N) + 1 <= c' D delta^2 holds at fixed t as L -> inf because D delta^2 >= e^{(K_0 - 2B - 6) Lambda} while V = t^3 Lambda; zero-momentum compression makes translates add no matrices; random-subspace lemma (exponential coordinates, 9^{2d} net, factor 2 on the net for Hermitian forms) re-derived. Verdict: HOLDS given (2066).

C15. INPUT:554-568. (29): 2 log M_L(t) - log M_L(2t) <= 2 I(X:Y). Inputs: positivity and symmetry of the transfer. Check: A = M(2t)/M(t)^2 by composing four half-period kernels; A = E[(int sqrt(q_x q_x'))^2] >= (E_p f^{-1/2})^4 >= e^{-2I} (Jensen, Cauchy-Schwarz with sqrt(p_Y)). Verdict: HOLDS (no BUILD input).

C16. INPUT:540-552, 570-603. (28) first inequality before rounding, (30), (31), the level sum. Inputs: (1126) incl. shorter distances (U), (546)-proof log-density bound (U), (493), (509) (S unreplayed), §212 ranges (U). Check: (30) re-derived from the chain rule; each summand is E D(law with opposite lists || law without); symmetric KL <= 4 b_i^2 TV under |log density| <= b_i^2; (1126) at r = s_i = H d_{i-1}^{-delta/2} log t gives TV <= C t^{-cH d_{i-1}^{delta/2}}; counting C V (1 + H log t)(1 + d_i)^4 coordinates and d_i <= d_{i-1}^2, b_i = O(log d_i), splitting the exponent, gives O_a(V t^{-3-a}) uniformly in N. First unsupported line: INPUT:572 (the cited local estimates). Verdict: HOLDS as a deduction from these inputs; OPEN unconditionally.

C17. INPUT:606-624. Quantization at eps = t^{-4-a} and the slab bound I(B'_1:B'_2) <= 2 log M_L(t/4). Inputs: last-noise log-Lipschitz bound (price is affine in matrix entries: OpenAI MatrixGroup.lean:116-121, verified), bounded forward scopes at fixed m (BUILD:16162-16170, U). Check: rounding cost 2 C_m n eps with n <= C V(1 + log t) is O(V t^{-3-a}); slab: density K_g(y,x')K_g(y',x)/M_L(t) dominated via |K_g(b,c)| <= sqrt(K_g(b,b)K_g(c,c)), integral <= M_L(g) since ||K_w|| = 1, divergence <= 2 log M_L(g) - log M_L(t) <= 2 log M_L(t/4). Verdict: HOLDS (slab part needs only positivity and the scope bound).

C18. INPUT:626-641. (32) C_j/2 - C_a t_j^{-a} <= T_j <= 128 P_{j-2} <= 128 C_{j-2}, d(T) = d(C); independence of the reference length. Inputs: (28), (29), (3459), (1689). Check: (t^3/V)[2 log M(t) - log M(2t)] -> C_j; (t^3/V) log M(t/4) -> 64 P(t/4); two shifted endpoints. Reference change: u <= t < 2u gives P(t) <= 4P(u) and P(2u) <= 4P(t). Lean: thermal_consts, cnt_shift2, refIndep_up, refIndep_down. Verdict: HOLDS given (28); two-sided.

C19. INPUT:643-651. (33) single-bond form; the restated first unproved estimate. Inputs: last-noise ratio bounds at fixed m. Check: chain rule; KL comparable to the chi-square form with constants depending on m only. The restatement at INPUT:651 is equivalent to (A). Verdict: HOLDS; equivalence.

C20. INPUT:653-691. One fixed finite alphabet; base cost (34); amplification. Inputs: (974), (979), (981) with its proof's choice of cost and the fixed-pin version, Lemma 463, (1119)-(1120) (all U). Check: outline only. Binning inside the last noise step keeps a product of positive local factors of the same scopes; the TV change e^{2 C_m n_0 tau} - 1 from a pointwise likelihood-ratio bound; (34) small by fixing m then tau; amplification by (979) at unit separation and a connected-set count, then (1120). I did not re-derive (981)'s base cost for the binned conditionals. Verdict: CHECKED at outline depth only; conditional on unexamined inputs; OPEN unconditionally.

C21. INPUT:693-728. (35)-(37). Inputs: (36), which needs (1126) per level at fixed separation (U) and last-noise density bounds. Check: (36) re-derived: pi_l <= e^{D_l} pi^x; pi(E_l) <= 2 TV; I <= D_m + log 2 + 2C sum D_{l+1} e^{-c d_l^delta} < inf; chain rule over patches gives I(X:Z) <= Ck; affinity increases under a channel on the second argument, so -log A(X,Z) <= -log A(X,Y). (37) is a bounded subtraction, so d(U) = d(C). Verdict: HOLDS given (1126); (37) changes no frequency.

C22. INPUT:730-765. (38) S_j <= min{C_j, K_1 + 32(h_j/t_j) P_{j-1}}, d(C - S) = d(C), upper-density statement. Inputs: (2066) flanked form (U), (1689), convexity of G = log M_L. Check: secant bound (1/2)[G(t'-2h_-) + G(t'-2h_+)] - G(t') <= (2h'/t')[G(t'/2) - G(t')]; normalization 4 x 8 = 32; a_j = log(1 + P_j) rises by at most log 4, so drops above (1/2) log(t_j/h_j) have upper density zero; 1 + P_j <= 2C_j when C_j >= 1. Lean: secant38, onePlusP, thermal_consts, downVar_le. Verdict: HOLDS given (2066); changes no frequency.

C23. INPUT:768-816. Cylinder law mu_t; (39) |T_j - (t^3/s^3) I(A_1(Q_s):A_2(Q_s))| <= K t^4/s; (40) I(D:Z) <= CM; (41) I(W_D:W_earlier) <= C t s^2. Inputs: (1126) and the coordinate log bounds (U) for (40); Markov property of the Wilson product density across a closed shell (direct factorization); translation invariance. Check: (40) via one side of (30) with Z fixed; (41) by trimming a fixed strip (entropy C(1 + log t)s^2), shell separation and (40) with the shell first; entropy tiling 0 <= s^{-3} H(W_{Q_s}) - V^{-1} H(W_torus) <= Ct/s; three entropies give (39). Verdict: HOLDS given (40).

C24. INPUT:818-842. (42) T_j = t^3 I(A_1(0):A_2(Z^3) | A_1(past)); (43) |T_j(s) - T_j| <= K t^4/s. Check: lexicographic chain rule, both conditional entropies bounded separately (INPUT's warning about non-monotone conditional information is correct). Verdict: HOLDS given (39), (41).

C25. INPUT:844-862. (44) c_* C_j - C_*/t_j <= t_j^3 log(t_j) D_j <= C_* C_{j-2} + C_*/t_j; D_j = O(1/(t_j log t_j)); d(t^3 log t D) = d(C). Inputs: all of C16-C24, a = 1, s_j = ceil(t_j^5). Check: boundary error K t^4/s <= K/t; n_j comparable to log t_j; the rate follows from P = O(t^2). Verdict: HOLDS given the inputs; two-sided; equivalent to (A) in frequency.

C26. INPUT:29-35. First unproved step: for all eps there is K with #{j<J: D_j > K/(t_j^3 log t_j)} <= eps J for arbitrarily long prefixes; "equivalent to the target"; "no strict weakening". Check: by C25 this is d(t^3 log t D) = 0, which equals d(C) = 0. Verdict: HOLDS (the equivalence); the statement itself is OPEN.

C27. INPUT:864-872. Necessary conditions for failure; scalar check P = p gives C = 15p/8. Check: items 1-3 follow from (44), (37)/(38), (13)/(21). Lean: scalar_checks. Verdict: HOLDS given the inputs. These are restatements of failure, not exclusions.

C28. INPUT:874-901. Lean record. Check: Row2500.lean is at LANE/ym4d-plan-A-2500/Row2500.lean; INPUT's link "./ym4d-A-2500/Row2500.lean" (INPUT:876, 880) does not resolve from library/. Its 18 theorems are integer or natural-number specializations, as INPUT says (INPUT:876). Section 8 compares coverage. Verdict: presentation defect only; not counted as independent evidence.

Target (A): not claimed by INPUT. OPEN.

## 4. Reduction analysis on one class

Class and retained hypotheses B0 (the same for every N below): the OpenAI 4 November matched pure SU(2) Wilson family, product probability Haar, one coupling per refinement, with BUILD's common extraction (BUILD:8412-8425, 8727-8743, 8990-8998) and its lists and pressures (BUILD:9000-9015, 9025-9047, 18212-18219, 52501-52507); (541)-(543); (1689); (1691); (1692); (3459). Spectral route adds (1082), (1889), (2066). Direct route adds S through (493), (509), (1126) with shorter distances, the (546)-proof log bound, the §212 ranges, and for the fixed alphabet (974), (979), (981) with Lemma 463 pins and (1119)-(1120).

Old input O: (A), d(C) = 0. Conclusion C0: (A) on the same extraction and reference length.

New obligations and implications (each on B0):
- N44: d((t_j^3 log t_j D_j)_j) = 0 (INPUT:29-35). N44 => C0 by the left side of (44); O => N44 by the right side. Two-sided, so not strict.
- N32: d(T) = 0, and N33, its single-bond form. Two-sided by (32), (33). Not strict.
- N21: d(Y^loc) = 0. Two-sided by (21). Not strict.
- N37: d(U) = 0; N38: d(C - S) = 0. Two-sided. Not strict.
- N13: d(m) = 0. N13 => C0 by (13). O => N13 is not proved, and nothing shows that it fails. N13 is a different sufficient condition of unknown relative strength (it may be stronger than O). A.txt says such a condition does not advance the task without a proof; INPUT gives none.
For no N is there evidence that N => O fails; for the two-sided ones both directions hold. Result: no strict weakening on the same class. INPUT says the same (INPUT:35, 651).

A and B: INPUT claims neither A nor B. Witness compatibility and the verified counting implication of PLAN (next-plan-astra63.md:66-72) do not apply.

Spectral consequences versus the construction and S: the spectral bounds in INPUT's RESULT ((10), (19), (21)) are conditional consequences of BUILD's construction (common extraction with full lists, (1082), (1889), (2066)). INPUT verifies neither the construction nor the schedule condition S (INPUT:39: upstream results taken as hypotheses, no replay). This check verifies neither.

## 5. Full trace, aspect ratios, matching, cancellation, dimension, order and uniformity of limits

- Full trace: C uses ordinary heat sums with every multiplicity (INPUT:53). The zero-momentum restrictions are paid: (5) pays the momentum sum with K_a(1 + W)^3; in (21) the denominator N_- counts all momenta; (25) compares against the full trace. CHECKED.
- Aspect ratios: (2) uses fixed shapes (R,2R,4R) and times R/2 to 8R; P uses cubes with L/t -> inf at fixed t. The information route uses a torus of time t and side L -> inf. No hidden aspect-ratio limit. CHECKED.
- Matching: all comparisons at one refinement use one coupling (INPUT:39); the doubled period is evaluated at the same coupling (C1, C15). CHECKED.
- Same-coupling cancellation: 2 log Z(t) - log Z(2t) cancels the ground power before any estimate (INPUT:53); (1) cancels time-independent multiplicities (INPUT:97-99). CHECKED.
- Dimension: 4D normalizations (t/L)^3 and Lambda = V/t^3; factor 1/8 = 2^{-3}; 64 = 4^3 and 8 = 2^3 in (32), (38). Lean: thermal_consts. CHECKED.
- Order of limits: refinement, then spatial opening, then j; inf_M liminf_J with M fixed while J -> inf (INPUT:18, 208, 469, 534, 639, 772). CHECKED.
- Uniformity: the constants of (13), (21), (32), (39), (44) are claimed independent of j, L and the mesh. This holds as deduced provided the constants of the cited BUILD estimates are uniform as BUILD states; I did not check BUILD's uniformity claims.

## 6. Controls

INPUT has no discriminatory step: no statement in it is true for the Wilson family and false for a model in which (A) fails. Its pressure-level and information-level inequalities are generic for positive transfers with the stated monotonicity. This is consistent with their being equivalences. Each control below is a scope test. ARGUED by Claude Opus 5.5 (row 2501), using standard free-field thermodynamics where stated.

- Maxwell (free photon gas): p_1 = (pi^2/45) t^{-4}, so P is constant and C = 15P/8 (Lean scalar_checks); (A) holds. t^2 p_1 decreases, so the (1689)-type steps (1)-(2), (29) and the slab bound would go through. First failing hypothesis: the object (BUILD's nonabelian matched family; for the direct route the running calendar of BUILD:8087-8093). No conflict.
- Weak 4D U(1) (compact lattice, Coulomb phase): large-t pressure is that of the photon gas; (A) holds. First failing: BUILD §62 needs a compact group with simple nonabelian Lie algebra and b = beta-bar + g_G log d_m with g_G > 0 ((493)); (1126) and the (546) bound are proved only there. No conflict.
- Weak 5D SU(2): 5D radiation gives p_1 ~ t^{-5}, so the 4D quantity P = t^4 p_1 -> 0 and (A) holds trivially. First failing: the 4D normalization (3459), BUILD's 4D matched family, and the R^2 area law of (1692) (it becomes R^3). No conflict.
- Coexistence twin (gapped phase coexisting with a radiative phase; next-plan-astra63-check.md:152-156): the full-trace P tends to a positive constant; (A) holds. First failing: single-phase screening (1126) and BUILD's construction. Bounded-information statements such as (35)-(36) survive with at most log 2 from the phase label. No conflict.
- Spectator: a decoupled massless sector adds a constant to P (no change to (A)); a decoupled gapped sector adds O(e^{-mt}); a time-independent multiplicity cancels in both H's (INPUT:99). An extensive zero-energy degeneracy e^{sigma V} adds sigma t^3 to P and violates (1689) (t^2 p_1 = sigma t increases): (1689) fails first. No INPUT statement changes.
- Thin slab (one spatial side fixed at l, radiative theory): P_slab(t) ~ c t/l -> inf, so the (A)-analogue fails with escape frequency one, while t^2 p ~ c/(l t) decreases, consistent with (1689). First failing: cube geometry, namely (3459) with cubes of side L -> inf and (2), whose shapes must scale in all three directions (the opening chain INPUT:90 opens all three sides). INPUT's necessary conditions for failure (INPUT:864-872) are what such a slab would show (large D_j through (29), which holds for any positive transfer). No conflict.
- Matter with weak infrared fixed point (Banks-Zaks type): conformal large-t pressure keeps P bounded; (A) holds. First failing: the pure-gauge hypotheses (BUILD's pure SU(2) Wilson family; (493)). No conflict.
- Crossed model of BUILD:27020-27042 (p_1 = 8a/t^2): satisfies (542) and the scalar (1689) test, violates (A); BUILD's Theorem 810 (BUILD:27138-27165) excludes it as a Wilson list only through shifted-trace requirements. INPUT cites it correctly as a scope test (INPUT:59).
Which hypothesis fails first, by control: Maxwell and weak U(1): the nonabelian matched family and running calendar; 5D SU(2): the 4D normalization; twin: single-phase screening; extensive spectator: (1689); thin slab: cube geometry in (3459) and (2); infrared fixed point matter: purity. No control contradicts a statement of INPUT.

## 7. Imported claims at the scope used, and unexamined dependencies

- (541)-(543), Thms 210, 212 (BUILD:8994-9045): opening cost CQ/L (INPUT:51). In scope. Upstream: witness basis checked by row 2469 (FINISH:2577), deductions to (542) re-derived there. CITED.
- (1689), Thm 794 (BUILD:26662-26693): scope j = 0,1,2, compact spectators, Q < u <= T, all compact lengths > Q. Uses: C2, C3, C4 (j = 2,1,0 at R, 2R, 4R > Q), C13 ((23)-(24)), C18 (reference), C22 (rises <= log 4). All in scope. Row 2480 (check-november-pressure-carbon.md:151) lists (1689) and (1692) inside package H2, which it reports as checked in row 2469. Row 2469's own record (FINISH:2577) re-derives the deductions to (542) and does not mention Theorems 794-795. I found no check that re-derives the proof of (1689) (BUILD's proof uses (1017), (644), Thms 482-483, (542), (543), §161). CITED; proof unexamined.
- (1691) (BUILD:26695-26700): kappa(delta_0 L;L,L) <= CL (INPUT:419). In scope (R >= 2Q). CITED.
- (1692), Thm 795 (BUILD:26702-26717): INPUT:201 and INPUT:267. In scope (times and sides >= R'). Same record situation as (1689). CITED; proof unexamined.
- (3459) (BUILD:52501-52507): the pressure; INPUT supplies its volume normalization (C1). CITED.
- (1082), Prop 519 (BUILD:17755-17774); (1889), Thm 888 (BUILD:29553-29559): C6-C8, C12, C13; on limiting lists, finitely many shapes per scale. In scope. UNEXAMINED.
- (2066) (BUILD:32251-32262), from Thms 913-914 ((1939)-(1941)): C11, C12, C14, C22; h > 16Q, sides >= 8h, slot clearances imposed. In scope as stated. UNEXAMINED.
- (1126), Thm 539 with shorter distances (BUILD:18381-18393): C16, C21, C23. r = s_i is far above the small-cell size s_j ~ d_j^{-delta} (the proof subdivides unit cells into C M d_j^{4 delta} cells); remote data and prescribed pins are allowed. In scope as stated. UNEXAMINED.
- (546)-proof log-density bound (BUILD:9083-9091): C16 (two adjacent levels, survives sublists). In scope. UNEXAMINED.
- (493), (509), §67 Cor 185 (BUILD:8087-8093, 8408-8425): d_i <= d_{i-1}^2, b_i = O(log d_i); S rests on cited release declarations that BUILD did not run. Row 2480 lists this as H1, un-replayed. CITED, unreplayed.
- (974), (979), (981), Thm 461, Lemma 463, Thm 464, (1119)-(1120) (BUILD:16043-16212, 18282-18350): C20. UNEXAMINED.
- §212 ranges and forward scopes (BUILD:16157-16226): C17, C20. UNEXAMINED.
- FR62 (1) (force62.md:9-40 at 45d75281d): only the expression for C; checked by row 2487 (check-astra-thread-r63-opus.md:132-147, read). Not load-bearing.
- OpenAI 4 November release: lines verified (log). Public work named by INPUT: this release only. I used no other outside source; the standard tools in my re-derivations are textbook facts (Cauchy-Schwarz, Jensen, chain rule for mutual information, Helly and Caratheodory, Kolmogorov extension, Gaussian concentration).
Unexamined dependencies of INPUT: (1082), (1889), (2066), (1126), the (546)-proof bound, (974), (979), (981), Lemma 463, (1119)-(1120), the §212 ranges and forward scopes, and the unreplayed S; also the proofs of (1689), (1691) and (1692), for which I found no re-derivation on record. All are from BUILD, written by the same model family as INPUT. Free of every BUILD input: the algebra of (1) (C3), C5, (29) (C15), and the arithmetic and counting steps. C1-C4 and the reference independence in C18 need only (541)-(543) and (1689). The slab part of C17 needs only positivity and the bounded forward scopes of the band kernels. Every other conclusion uses at least one of the unexamined inputs.

## 8. Lean record (my own file)

File: ~/ym4d-lead/check-2501/work/Check2501.lean (369 lines, sha256 affbcb4d97741b070d82ce9b097219c61d8d85667c3b6c10b847ffd90d45395a), written before I opened Row2500.lean. Copy and logs on the Mac mini in "(SSD)/lean-replay/check-2501/" (lean-toolchain pinned to leanprover/lean4:v4.36.0). Core Lean only (Init). Tactics: grind, simp, simp only, split, constructor, refine, by_cases, rcases, exact, plain decide (Nat equalities only); core lemmas Rat.mul_nonneg and Rat.mul_le_mul_of_nonneg_left. No native_decide, no sorry, no axiom declarations (scan in the log). Probe files Probe2501.lean and Probe2501b.lean (capability tests; one probe line with plain decide on Rat failed to reduce, as expected) and trial logs trial1.log (3 errors, fixed) and trial2.log (clean) are not part of the check.

Scope of the kernel check. Ring identities are proved over an arbitrary Lean.Grind.CommRing, so they hold in the reals. Statements whose atoms enter linearly are proved over Rat; a linear implication with rational coefficients that holds over Rat holds over the reals (a rational linear system with a real solution has a rational solution). Statements with products (twoDrop_lower, twoDrop_lower_4, doubling, W_doubling, refIndep_up, refIndep_down, step13) are kernel-checked over Rat; their proofs use only ordered-field laws, so the same proofs apply in the reals, but the kernel check itself is over Rat. Analysis, probability and limits are outside the kernel check.

What each theorem checks: crossing_poly, crossing_from_pairs, crossing_coeffs: identity (1) and its coefficients 6R, 7R, R. twoDrop_lower, twoDrop_lower_4: the bounds (5/2)R kappa(R) and x kappa(x)/2. opening_step, opening_chain: one opening step and a_0 <= 7(b_0 - a_0). four_pow, shape_chain, const_224: (4R)^4 = 256R^4, W(4R) <= 224 R kappa <= (448/5)H, 256*7/8 = 224, 224*(2/5) = 448/5. C_bounds, doubling: 3P/2 <= C <= 2P and P(2t) <= 4P(t). W_doubling: W(2t) <= 16W(t). refIndep_up, refIndep_down: P(t) <= 4P(u) and P(2u) <= 4P(t) for u <= t <= 2u. downVar_le, downVar_le_nonneg: total decrease <= initial height + n times the rise bound. cnt_* , markov, step13, prefix13: the full prefix inequality (13), one-endpoint and two-endpoint shifts, Markov on prefixes. density_consts, window_consts: 4(1/8)^2 = 1/16, 16^3 = 8^4, c = alpha/16, the window placement in (25). thermal_consts: 64 (t/4)^3 = t^3, 8 (t/2)^3 = t^3, 2*64 = 128, 4*8 = 32. scalar_checks: C = 15p/8 for constant P, C = (3/2)c t^2 for p_1 = c/t^2. onePlusP, secant38: the two steps of (38).

Run: Mac mini, preflight "System-wide memory free percentage: 71%" (at least 40 percent required), command `nice -n 10 ~/.elan/bin/lean -j1 -M 4000 Check2501.lean`, Lean (version 4.36.0, arm64-apple-darwin24.6.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release), exit 0. Full log: work/Check2501-run.log. Verbatim #print axioms output:

```text
'Check2501.crossing_poly' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.crossing_from_pairs' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.crossing_coeffs' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.twoDrop_lower' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.twoDrop_lower_4' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.opening_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.opening_chain' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.four_pow' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.shape_chain' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.const_224' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.C_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.doubling' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.W_doubling' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.refIndep_up' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.refIndep_down' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.downVar_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.downVar_le_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.cnt_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.cnt_le_succ' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.cnt_succ_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.cnt_mono' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.cnt_union3' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.cnt_shift_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.cnt_shift1' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.cnt_shift2' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.markov' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.step13' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.prefix13' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.density_consts' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.window_consts' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.thermal_consts' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.scalar_checks' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.onePlusP' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2501.secant38' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Comparison with INPUT's Lean (coverage only, not evidence). Row2500.lean (158 lines, 18 theorems, read after mine) proves integer or natural-number specializations with omega and decide; INPUT says so (INPUT:876). By inspection the inequalities in crossedTriangle, opening, twoDrops, densityWindows, separation, informationTail, subsetThreshold, rankLoss and compression also hold over the reals at the use made; interpolationSlack matches 32((1 - 4/n)/16 - 4/n) >= 1 iff n >= 136; arraySlack matches lambda = 1/4096, w = 128n. My file adds the general identity (1), Rat versions of the real-valued steps, the full prefix inequality (13), the variation lemma and the reference-length bounds. Its final run (Row2500-5.log) reports standard axioms only; runs 1 and 3 failed and INPUT does not use them (INPUT:878).

## 9. Outcome classification, usable fragment, first remaining obstruction

- Counterexample to the target: none.
- Proof error: none found in the steps I re-derived (C1-C19, C21-C27). C20 was checked at outline depth only. One presentation defect: the Lean link at INPUT:876, 880 does not resolve.
- Failure of one method: none established. Neither route is shown unable to reach (A). Each ends at an open estimate equivalent to (A) (spectral route at (21), information route at (44)).
- Open step: (A) itself, in INPUT's form INPUT:29-35, equivalently a frequency ceiling for T_j, U_j, C_j - S_j or Y^loc_j.

Exact usable fragment, by inputs:
(a) Needing only (541)-(543), (1689), (3459) and positivity: 3P/2 <= C <= 2P; independence of d(C) from the reference length (INPUT:641); identity (1); (2), (1/2)C(4R) <= P(4R) <= W(4R) <= 224 R kappa(R;2R,4R) <= (448/5)(H^late_R + H^early_2R); (29), C_j <= 2 LimInf I(X:Y)/Lambda. With bounded forward scopes of the band kernels: T_j <= 128 P_{j-2}.
(b) Adding (1082), (1889), (1692): (3)-(13), including every-prefix (13) and d(C) <= 2d(m).
(c) Adding (2066): (14)-(27) with (19) and d(Y^loc) = d(Y^all) <= d(C) <= 3d(Y^loc); (38).
(d) Adding (1126), the (546)-proof bound and S: (28) first inequality, (32), (33), (35)-(37), (39)-(43); adding (974), (979), (981), (1119)-(1120): the fixed alphabet and (44).
None of (a)-(d) bounds C, or any sequence equivalent to it in escape frequency, in frequency.

First remaining obstruction: a finite ceiling K(eps) for C_j (equivalently t_j^3 log(t_j) D_j) outside an eps-fraction on arbitrarily long prefixes of one common extraction. INPUT's only rate, D_j = O(1/(t_j log t_j)) from P = O(t^2), is two powers of t short of the scale and is pointwise, not a frequency statement (INPUT:862).

Scope of these findings. This check says nothing about whether the spectral or the information route can reach (A) with further estimates; it records only that INPUT's estimates do not. For the lead's return rules: PLAN rule 2 (next-plan-astra63.md:252) needs "a proved input the next inference can actually use, or a checked strict weakening". Section 4 shows there is no strict weakening. Whether some part of the usable fragment counts as an input that a next inference can use depends on that inference, which is not specified; I make no such call.

## 10. Provenance and limits of this check

- Checker: Claude Opus 5.5 (claude-opus-5-5), one laptop session. INPUT's author is OpenAI GPT-6.3 Astra max (row 2500), a different provider. The derivations in sections 2-7 are my own re-derivations from INPUT's statements and the cited BUILD text; the Lean file is my own. This is one check, not an audit.
- Not done: re-derivation of any BUILD input listed in section 7; replay of the OpenAI release or of S; reading BUILD:14970-14976 (an alternative route INPUT mentions, not needed); INPUT's transcript ym4d-plan-A-2500/run-1.jsonl (not read). I read no verdict on INPUT before writing mine. From FINISH I read parts of the bodies of rows 2469 and 2480 and only the first 80 characters of the lines of rows 2487-2501.
- Files written: ~/ym4d-lead/check-2501/check.md, ~/ym4d-lead/check-2501/work/{Check2501.lean, Check2501-run.log, lean-toolchain, Probe2501.lean, Probe2501b.lean}, and the same Lean files plus logs in the Mac mini folder above. No repository was edited; nothing was committed, pushed or posted. The appendix asks for records in the lane folder and in ~/Projects/Physics; the user's instruction for this run forbids repository edits, so the records stay in the output file for the lead to place.

RESULT: Row 2500 (plan-A-astra63.md) checked against brief A by Claude Opus 5.5 (row 2501): (A) is not proved and INPUT does not claim it; nothing FAILS: no counterexample and no proof error found in the re-derived steps; HOLDS as deductions from the named inputs: 3P/2<=C<=2P, identity (1), (2) [(1/2)C(4R)<=P(4R)<=W(4R)<=224R kappa(R;2R,4R)<=(448/5)(H^late_R+H^early_2R)], (4)-(13) [d(C)<=2d(m)], (14)-(27) [(19); d(Y^loc)=d(Y^all)<=d(C)<=3d(Y^loc)], (28)-(33), (35)-(44) [c C_j - C/t_j <= t_j^3 log(t_j) D_j <= C C_{j-2} + C/t_j], the fixed-alphabet step (34) only at outline depth; my 34 Lean 4.36.0 theorems (identity (1), opening chain, constants 224 and 448/5, 3P/2<=C<=2P, prefix inequality (13), endpoint shifts, variation bound) pass with axioms [propext, Classical.choice, Quot.sound]; no result reaches a fixed tolerance eps<1 for C with a finite ceiling, and every reduction is two-sided (no strict weakening, as INPUT says) except the one-way (13); these conclusions rest on BUILD inputs with no check on record ((1126), the (546)-proof bound, (974)-(981), (1119)-(1120), (2066), (1082), (1889), and the proofs of (1689), (1692)) and on the unreplayed schedule condition S; first unproved step: (A) itself, a finite ceiling K(eps) for t_j^3 log(t_j) D_j (equivalently C_j) outside an eps-fraction on arbitrarily long prefixes of one common extraction.
