# Check of gap-strong-edge-neon.md (Neon, row 1840)

Checker: Claude Opus 5.5 (laptop subagent). Source checked: library/gap-strong-edge-neon.md as committed in 6ab9ef9b7 on the local checkout branch lead-wmix (the brief named claude/ym4d-hard-route; the file is the committed copy here).

## Plan

1. Read the note in full. List each lemma, GF2, Theorem R-W and the corollaries.
2. Read row 1854 (bigblock-astra62 and its Opus check) and row 1843 (strip-astra62) only where needed to compare scope and method.
3. Check each lemma line by line. Focus: (a) joint influence of a sub-block versus marginals; (b) period >= 10 and twisted sectors; (c) the constants 2^(-1155)/87 and 2/5001.
4. Redo the 39-orbit certificate in exact rationals, with proved rational bounds on any Bessel ratio.
5. Verdicts per item, then one VERDICT line.

## Findings (written as the check proceeds)

### 0. Scope of what I read, and provenance

- Read in full: the target note (409 lines). Read for scope only: row 1854's check (`gap-strong-bigblock-astra62-check-opus.md`) and the header, statement and RESULT of row 1843 (`gap-strong-edge-astra62.md`; the brief's name `gap-strong-strip-astra62.md` does not exist in this lane, and row 1843's note is `gap-strong-edge-astra62.md`). Read Theorem V's statement in `gap-vmf-lip.md` lines 59-78.
- The note gives no verifier script. Neon's run log keeps only truncated command text. So the forests, the partitions, the weight vectors v and the Pareto tables S_2, W_2, W_3 behind the 39-orbit table are not in the note. I rebuilt them myself from the definitions in the note (Section 4 below).
- All scripts of this check are inline in this file. Floats are used as guides only and are marked so.

### 1. Lemma B (Neumann-Bessel inequalities)

I checked every coefficient identity in exact rationals (`lemB.py`, inline in Appendix A), for m up to 39 and n up to 14.

- B(1), B(2) on S^3: the identity for the numerator coefficient, the ratio (2m+1)/(2(m+1)(m+2)^2(m+3)), its value 1/48 at m = 1 and its strict decrease all hold. PROVED (the coefficient algebra is general; the finite range is a spot check of the closed forms, and the closed forms follow by direct factorial algebra).
- B(2) on S^1: the coefficient identity m/(m+1) (2m)!/(m!^3 (m+1)!) holds. The stated ratio (2m-1)/(2m(m+1)^2) is WRONG for m >= 2 (m = 2: true 1/24, stated 1/12). The true ratio is (2m-1)/(2m^2(m+1)^2). It is still 1/8 at m = 1 and strictly decreasing (ratio of consecutive terms (2m+1)m^2/((2m-1)(m+2)^2) < 1). So the conclusion (sup 1/8, convexity of a_{S^1}(sqrt s)) stands. HOLDS WITH CORRECTION (typo in the ratio).
- B(3), B(4), B(5): all identities and the values 1/192 and the range (2/3, 1) hold. PROVED.
- Verdict Lemma B: HOLDS WITH CORRECTION (S^1 ratio formula).

### 2. Lemma V-Var (Poincare constant 1/3 on S^3, 1 on S^1)

- I checked with sympy the three ground-state identities: l = 1 potential 3 + (5 alpha + k)c + (-alpha^2 - k alpha)(1 - c^2), equal to 3 + (4/25)k^2(1-c^2) at alpha = -k/5; l = 0 bracket 3 + (5 alpha_0 + 2k)c + ..., equal to 3 + (6/25)k^2(1-c^2) at alpha_0 = -2k/5; the S^1 even and odd potentials 1 + (2/9)k^2(1-c^2) and 1 + (2/9)k^2 sin^2. All are exact identities (sympy returns 0).
- The l = 0 step uses the integrated identity int (L g)^2 dq = int (1-c^2)(u')^2 dnu + int (3 + 2kc) u^2 dnu. This is the one-dimensional Bochner formula for the weight e^{kc}(1-c^2)^{1/2}. I checked it as a float guide for a polynomial g at k = 1.7 (both sides 15.1576231212039). The duality step (Var <= sqrt(E) sqrt(Var/3)) is correct.
- The sector split, the l >= 2 bound (l(l+1) >= 6) and the reduction from chord-1-Lipschitz to |grad| <= 1 are correct.
- Float guide (Rayleigh-Ritz): the vMF gap on S^3 is 3.0, 3.05, 3.20, 3.79, 4.77 at k = 0, 0.5, 1, 2, 3 (l = 0 sector), and grows with k. This agrees with lambda_1 >= 3.
- Verdict Lemma V-Var: HOLDS. PROVED.

### 3. Lemma 2L-W (chord-path marginal bound, two links)

I read the proof line by line.

- The exact marginal rho_1 proportional to exp(<F_1,U_1> + psi(|F_2 + s W(t)^* U_1|)) is correct. The second c-derivative of psi(sqrt(S)) is r_2^2 beta~^2 a'(R)/R, so the linear-interpolation remainder on [-1,1] is at most (1/2) sup(-g''). With Lemma B(2) and R >= max(0, r_{q2,-} - beta) this gives w in [1, e^{2 eps_q2}]. Correct.
- The covariance identity for d rho = Z^{-1} w d mu_F with the midpoint split is correct. The bound a(|F|) c_mid + (d_rad + d_rad^2) sqrt(a/3) uses Theorem V (CITED, checked row 790), Var_{mu_F}(<U,v>) <= a(|F|) (true: the parallel variance is 1 - A^2 - 3A/k, and this is <= a exactly when a'(k) <= 0, Lemma B(1)), Lemma V-Var, Cauchy-Schwarz and Z >= 1. Correct.
- Part (2): the derivative (1/d) d/dt E[phi] = s r_2 Cov(phi, a(|R|)<U_1, Delta^ F^_2>) + s^2 (u d) Cov(phi, a(|R|)) is correct (I rederived d/dt psi(|R|) = s a(|R|) <R, Delta^* U_1> and <W(t), Delta> = u d^2). Main term, first residual (t-integral 1/sqrt 2) and second residual (exact t-integral (1 - (1-x^2)^{3/2})/(3x), at most 1/3 <= 3/8) are correct. Var_rho(phi) <= e^{2 eps} Var_mu(phi) is correct.
- Scope remark (correction, not an error): the lemma is written for two adjacent links with one exterior product W. Two opposite links of a plaquette couple through s<U_2, X U_1 Y> with two exterior links X, Y. The same proof applies (the map U_1 -> X U_1 Y is an isometry and the chord path in X keeps |X(t)| = tau(t)), and a change of both X and Y is two steps of the triangle inequality. The partitions in Lemma GF2 and Lemma 3L-J use this case. HOLDS WITH CORRECTION (state the opposite-link case).
- Float guide: my independent implementation of sl_q, M_a(q), eps_q, a_11, b_W at beta = 219/500 reproduces s_3 (below) and |S_2| = 9.
- Verdict: HOLDS WITH CORRECTION (opposite-link case to be stated). PROVED as an argument.

### 4. Lemma 2L-J (joint coupling, two links)

- Part (1): couple U_1 by Lemma 2L-W(1), then couple U_2 given (U_1, U_1') by Theorem V along the segment of fields F_2 + s W^* U_1. This is a true joint coupling (gluing), and the cost is v_1 E|dU_1| + v_2 E|dU_2|. The minimum field norm on the segment is at least max(0, r_{q2,-} - beta). Correct.
- Part (2): the law of total covariance split into Term A (conditional covariance given U_1) and Term B (covariance of the conditional mean) is exact, because E_{mu_R}[s<U_2, Delta^* U_1>] = d/dt psi(|R(t)|). Term B uses Lemma 2L-W(2) at each t for the chord-Lipschitz function Phi-bar_t (Lipschitz constant v_1 + v_2 beta a(R_lo) by Theorem V). Term A uses Theorem V and the convexity bound on E[a(|R|)] (Lemma B(2): s -> a(sqrt s) convex and decreasing; the lower bound on E[S] uses |E_rho c| <= mu_max). All steps are correct.
- The "min of C^(1).v and C^(2).v is at most any convex combination" step is correct for every v > 0, so a v-independent choice of C* gives a bound valid for all v. Pareto pruning is valid because v > 0.
- So this lemma does control the JOINT influence on the pair (point (a) of the brief), not only the marginals: the bound is a Wasserstein bound for the weighted l^1 metric on the pair, built from an explicit coupling (part 1) or from the derivative of the expectation of a jointly Lipschitz Phi (part 2, Kantorovich-Rubinstein).
- Verdict: HOLDS (with the opposite-link remark of item 3). PROVED.

### 5. Lemmas 3L-W and 3L-J (three links)

- The Peter-Weyl marginal Z_2 = 1 + sum (n+1) u_{n/2}(beta~) P_n U_n(c) follows from the character expansion and the convolution rule (n+1)^3/(n+1)^2 = n+1. Correct.
- The log expansion: I checked that B~ - A~^2/2 = -(1/2 - rho(1 - 3c_2)) A~^2 with rho = B/A^2 = (3/4) q q q, and that the coefficient is nonnegative under the hypothesis rho <= 1/2. The half-oscillations used are upper bounds (for c^4 the note uses 1/2 B~^2 where 1/4 B~^2 suffices; conservative). Correct.
- The W-derivative: I rederived the n = 1 split (T_1 plus radial part), the identity "n = 2 cross term = 2 rho T_1 A c" (exact: 24 s P_2 f_2 = 2 rho 16 s P_1^2 a^2), the K(t) term, the radial f_2' term and the n >= 3 bound G_3. All pieces are divided by Z_2 >= Z_min and bounded in sup norm, and Cov(phi, Y) <= sqrt(Var phi) sup|Y|. Correct.
- 3L-J(1) and 3L-J(2): sequential couplings (one link by 3L-W, then the pair by 2L-J(2) with exterior shift |dW| + |dU_i|). The middle link and the pair of opposite end links are covered by the cyclic symmetry of the 4-cycle and the opposite-link remark of item 3. The minimal-sum permutation per coarse cube is a v-independent choice, so the bound holds for all v. Correct.
- Hypotheses: my exact evaluation (Section 7) asserts 2(3/4) q(beta) q(r_2+) q(r_3+) <= 1, A~ + B~ < 1 and Z_min > 1/2 on all 64 coarse cubes and for s_3 at beta = 219/500. They hold.
- Value: s_3 <= 109914641747/10^12 = 0.1099146 (mine, exact upper bound), against the note's 687/6250 = 0.10992. Consistent.
- Verdict: HOLDS (same opposite-link remark). PROVED as an argument; the proof is dense and I checked each algebraic step, not every constant twice.

### 6. Lemma GF2 (block criterion)

- The coupled transition (same sub-block c for both chains, coupling of the two sub-block kernels by the triangle inequality along a path that changes one outside coordinate at a time, then the exterior link b) is valid. Each step uses a bound that is uniform in all other coordinates, which the sub-block lemmas give (box maxima). So the joint influence of a sub-block is controlled (point (a)).
- Drift: (K-1)v_i + sum_{c not containing i} M_c(i; v) <= K v_i - 1 under (GF2). The Cesaro limit of the coupled laws is a coupling of nu, nu' (P_sub contracts W_{d_v} strictly, so its invariant law is unique), and E_pi d_1 <= R_b(v)|dU_b|. Correct. Measurable selection of optimal couplings is a standard detail not written.
- Gauge fixing (Lemma F, CITED, row 836/841): I rechecked the mechanism. With a spanning tree of Q_0 plus one outward link, the Q_0 gauge is fixed uniquely, the gauge-fixed law is the Wilson weight with forest links set to I, and the same Haar gauge for both chains gives zero cost on the forest and the same chord cost on free links. Correct.
- Centre twists: a sign sigma_p replaces W by -W (or a staple by its negative). Norms and chord distances do not change, so every bound is the same for both signs. Correct.
- Verdict: HOLDS. PROVED.

### 7. The 39-orbit certificate on Q_8x8 at beta = 219/500

**7.1 The note's table, as written.**
- Arithmetic of the table is consistent: the multiplicities sum to 1252 = |Ev|, and (1/400) sum m_o R_o equals 498080871661/500000000000 exactly (`downstream.py`, Appendix A). The block sizes |B| = 400, |P| = 913, |Ev| = 1252 and the six smaller-shape sizes in the progression table agree with my enumeration.
- The orbit structure agrees with mine: 39 orbits with sizes 4 (once), 8 (four), 16 (four), 32 (28), 64 (six). These sizes need the symmetry group of order 64 (D4 in the plane times the order-8 group of the two normal directions). The note says "order 32 for L >= 2". That is wrong: an orbit of size 64 cannot exist under a group of order 32. Correction: order 64.
- The certificate itself is NOT CHECKABLE AS WRITTEN. The note gives no forest, no partition, no weight vector v and no Pareto tables S_2, W_2, W_3 (only their sizes and s_3). So no one can recheck the 39 values R_o from the note.

**7.2 My independent redo (PROVED, exact rationals).** I rebuilt everything from the definitions in the note, with my own code:
- Tables (`tables()` in `cert8.py`): every Bessel value is a two-sided rational enclosure (series to 45 terms plus a geometric tail bound); log by the atanh series with a tail bound; exp by Taylor with remainder; square roots by `math.isqrt`. Every table entry is an upper bound, rounded up. Results at beta = 219/500: |S_2| = 9, |W_2| = 65, |W_3| = 19, s_3 <= 0.109914641747 (note: 9, 33, 16, 0.10992). The sizes of W_2 and W_3 differ from the note's because my candidate list is not merged before pruning; any valid upper-bound list works.
- Structures: for each orbit representative b, I chose a spanning tree of Q_8x8 plus one outward link (admissible, asserted exactly) and a partition of the 336 free links into 1-, 2- and 3-link sub-blocks inside single plaquettes (asserted exactly). A float search proposed them: breadth-first trees rooted at the vertices of b's plaquettes, the outward link taken in b's plaquette, random partitions, then local moves on sub-blocks and tree edges. Floats only proposed the structures and the vector v.
- Exact check (`cert8.py`): for each orbit, v is the float fixed point times (1 + 10^-7), rounded up to denominator 10^9. The script asserts the inequality (GF2) at all 336 free links in exact `Fraction` arithmetic and evaluates R_b exactly (rounded up to denominator 10^10). R_o for the whole orbit follows by lattice symmetry (the tables do not depend on position). Run time 94 s, one process.
- Result: **alpha_2L(Q_8x8; 219/500) <= 985317897803/10^12 = 0.985318 < 1.** This is below the note's alpha_0 = 0.996162. All 39 orbits pass.
- Cross-checks: (i) a second implementation (vectorised float, written separately, used in the search) gives R_o within 4e-8 below the exact bounds on all 39 orbits (the gap is the 1e-7 slack in v); (ii) with all sub-blocks of size 1, my exact verifier on the star reproduces row 836's closed form alpha_* = 6x(1+x)/(1-4x-6x^2) (0.9952656 against 0.9952655 at beta = 9/25, the difference is the 1e-7 slack in v); (iii) my float guide on the star at 181/500 gives alpha = 0.99322 (note: 0.994333) and crosses 1 near beta = 0.363.
- GUIDE (float): with the same 39 structures, alpha = 1.0027 at beta = 0.44 and 1.021 at 0.442. So 219/500 sits just under this method's edge (about 0.4397 with these structures).

Per-orbit exact upper bounds (my structures; counts are (1L, 2L, 3L)):

| Orbit | Representative b (base point, direction) | m_o | (1L,2L,3L) | R_o (exact upper bound) | Decimal |
|---:|---|---:|---|---|---:|
| 1 | ((-1,-1,0,0),0) | 8 | (23,83,49) | 6679981/25000000 | 0.267199 |
| 2 | ((-1,0,-1,0),0) | 32 | (23,83,49) | 2696936283/10000000000 | 0.269694 |
| 3 | ((-1,0,-1,0),2) | 32 | (21,84,49) | 168463193/625000000 | 0.269541 |
| 4 | ((-1,0,0,0),1) | 8 | (16,88,48) | 2833381247/10000000000 | 0.283338 |
| 5 | ((-1,1,-1,0),0) | 32 | (15,87,49) | 2819756839/10000000000 | 0.281976 |
| 6 | ((-1,1,-1,0),2) | 32 | (22,85,48) | 1412634687/5000000000 | 0.282527 |
| 7 | ((-1,1,0,0),1) | 8 | (23,83,49) | 2950046947/10000000000 | 0.295005 |
| 8 | ((-1,2,-1,0),0) | 32 | (21,84,49) | 1432785717/5000000000 | 0.286557 |
| 9 | ((-1,2,-1,0),2) | 32 | (27,81,49) | 2863810461/10000000000 | 0.286381 |
| 10 | ((-1,2,0,0),1) | 8 | (19,85,49) | 2999007081/10000000000 | 0.299901 |
| 11 | ((-1,3,-1,0),0) | 32 | (26,83,48) | 574794343/2000000000 | 0.287397 |
| 12 | ((-1,3,-1,0),2) | 32 | (23,83,49) | 2873783131/10000000000 | 0.287378 |
| 13 | ((-1,3,0,0),1) | 4 | (24,84,48) | 3008834521/10000000000 | 0.300883 |
| 14 | ((0,0,-1,-1),2) | 32 | (23,83,49) | 2827697267/10000000000 | 0.282770 |
| 15 | ((0,0,-1,0),0) | 32 | (23,83,49) | 1416753283/5000000000 | 0.283351 |
| 16 | ((0,1,-1,-1),2) | 64 | (15,87,49) | 1535329461/5000000000 | 0.307066 |
| 17 | ((0,1,-1,0),0) | 32 | (20,86,48) | 2896082069/10000000000 | 0.289608 |
| 18 | ((0,1,-1,0),1) | 32 | (21,87,47) | 96966697/312500000 | 0.310293 |
| 19 | ((0,2,-1,-1),2) | 64 | (18,87,48) | 63044729/200000000 | 0.315224 |
| 20 | ((0,2,-1,0),0) | 32 | (13,88,49) | 733682683/2500000000 | 0.293473 |
| 21 | ((0,2,-1,0),1) | 32 | (16,88,48) | 193237227/625000000 | 0.309180 |
| 22 | ((0,3,-1,-1),2) | 64 | (24,84,48) | 1567001529/5000000000 | 0.313400 |
| 23 | ((0,3,-1,0),0) | 32 | (19,85,49) | 1476206701/5000000000 | 0.295241 |
| 24 | ((0,3,-1,0),1) | 16 | (23,83,49) | 1551968971/5000000000 | 0.310394 |
| 25 | ((1,1,-1,-1),2) | 32 | (30,87,44) | 1695427629/5000000000 | 0.339086 |
| 26 | ((1,1,-1,0),0) | 32 | (25,85,47) | 3324758109/10000000000 | 0.332476 |
| 27 | ((1,2,-1,-1),2) | 64 | (32,95,38) | 1698108279/5000000000 | 0.339622 |
| 28 | ((1,2,-1,0),0) | 32 | (33,93,39) | 3261670897/10000000000 | 0.326167 |
| 29 | ((1,2,-1,0),1) | 32 | (16,100,40) | 1632668671/5000000000 | 0.326534 |
| 30 | ((1,3,-1,-1),2) | 64 | (20,92,44) | 3462122213/10000000000 | 0.346212 |
| 31 | ((1,3,-1,0),0) | 32 | (32,92,40) | 3310984841/10000000000 | 0.331098 |
| 32 | ((1,3,-1,0),1) | 16 | (25,91,43) | 82522139/250000000 | 0.330089 |
| 33 | ((2,2,-1,-1),2) | 32 | (29,98,37) | 1756378293/5000000000 | 0.351276 |
| 34 | ((2,2,-1,0),0) | 32 | (16,91,46) | 3437410607/10000000000 | 0.343741 |
| 35 | ((2,3,-1,-1),2) | 64 | (36,90,40) | 897946691/2500000000 | 0.359179 |
| 36 | ((2,3,-1,0),0) | 32 | (21,102,37) | 422772277/1250000000 | 0.338218 |
| 37 | ((2,3,-1,0),1) | 16 | (29,92,41) | 3344600143/10000000000 | 0.334460 |
| 38 | ((3,3,-1,-1),2) | 32 | (29,95,39) | 367376897/1000000000 | 0.367377 |
| 39 | ((3,3,-1,0),0) | 16 | (33,90,41) | 430718779/1250000000 | 0.344575 |

Sum: (1/400) sum m_o R_o <= 985317897803/1000000000000.

Verdict on the certificate: the note's own table is NOT CHECKABLE AS WRITTEN (missing data), but its claim alpha_2L(Q_8x8; 219/500) < 1 is PROVED by my independent exact certificate, with the smaller value 0.985318 <= alpha_0. Every Section 5 constant that the note derives from alpha_0 therefore holds with my certificate as well (they only need alpha <= alpha_0).

### 8. Theorem R-W

- (a) Weighted contraction. The per-link count is right: a link of direction mu lies in 3 x 72 + 3 x 128 = 600 blocks, and the event sum over the six plane orientations is (3/2) sum_b R_b = 600 alpha_0, because the square's symmetries exchange the two in-plane directions and the two normal directions. The weight condition needs max d_inf(e in B, j in Ev) = 17/2, which I confirmed by enumeration (`geom8.py`). The torus distance is at most the Z^4 distance, so the condition holds on every torus. HOLDS. PROVED.
- (b) Block gap: gap(I - P) >= 600(1 - alpha_0)/|A| > 200/(87|A|). Correct (self-adjoint P plus W_1 contraction). Note |A| = 6|Lambda|: this is the gap of one random block update; the rate per block is uniform, the discrete-time gap is not. HOLDS. PROVED.
- (c) Langevin gap >= c_*(1 - alpha_0) > 2^-1155/87, with c_* = 3 e^{-2 s |P|} from Holley-Stroock on the 400-link block. The arithmetic holds (2 beta |P| = 799.788 < 800; (271828183/10^8)^800 < 2^1155, checked exactly). The bound is true and volume-uniform but near vacuous (about 10^-350). HOLDS. PROVED.
- (d) Defect comparison: the telescoping and the cancellation of |A| are correct. HOLDS. PROVED.
- (e) Clustering: |Cov| <= 3,600,000 |Y| ||g|| delta(f) exp(-(2/5001) d). I checked 1600 (5001/5000)^16/(1 - lambda^{17/2} alpha_0) = 3599891.76 <= 3599892, lambda^{17/2} alpha_0 < 1 with margin 4.4588e-4 > 1/2245, and 2 ln(5001/5000) > 2/5001. diam_inf(B) = 8 confirmed. The rate 2/5001 = 4.0e-4 per lattice unit is valid but slow. It needs alpha_0 < (5000/5001)^17 = 0.99661; my certificate gives 0.98532, so it holds. HOLDS. PROVED.
- Periods (point (b) of the brief): the image of B u Ev on a torus is injective exactly when every period is at least 10 (period 9 fails; `geom8.py`). Since the family uses all six plane orientations, every period must be at least 10. So "all periods >= 10" is the right condition for this 8 x 8 block. The huge periods of row 1854 came from its block size (squares of side about 2^72), not from a general obstruction; with a fixed 8 x 8 block the criterion is local. HOLDS.
- Twists: GF2 and every sub-block bound are sign-blind (item 6), so (a) to (e) hold for every fixed choice of centre signs sigma_p. HOLDS. This matches row 1854's Theorem R scope ("any fixed centre signs"); neither result gives a twisted transfer or seed.

### 9. Corollary SEED-2L and Corollary PUR-SC

- (1) Free-energy comparison. I rechecked the fold: non-defect space-time blocks need 1 <= t_0 <= a - 9 and spatial blocks 1 <= t_0 <= a - 2; defect links lie at temporal positions [a - 17/2, a) u [0, 15/2], which is 16 spatial slices and 17 temporal slices, 65|B| links. Lip(f-bar) <= 1/|B| and the distance j_0 - 17/2 are correct. So |abar_(2a) - abar_(a)| <= 130/(1 - lambda^{17/2} alpha_0) lambda^{-(j_0 - 17/2)}. PROVED given CITED Lemma M* (row 836, check 841) and the CITED identities of `gap-vmf-lip.md` lines 501-520.
- (2) Seed and mass gap: the bound at a_0 = 376000 is 5.43e-4 <= 3/5000 (exact), and e^{3/5000} - 1 <= 3/4997 < 1/1650. The mass gap m(L^3) >= 3/18,800,000 for L >= 24,064,000 is CITED (Theorem SH, rows 705/707; Theorem S, rows 1508/1525). Untwisted only. HOLDS (PROVED given CITED).
- (3) Purity: the bound at u_0 = 434000 and u_0 + 1 is 0.14847 <= 3/20 (exact); ((u_0+2)/u_0)^4 < lambda gives monotone decay in steps of 2; e^{3/10} < 625/457. purity >= 457/625 for cube sides N >= 222,208,000 with 512 | N. Untwisted only. HOLDS (PROVED given CITED `Purity.lean` lines 60-69 and `gap-vmf-lip.md` lines 517-545).
- Scope remark: the note writes "On untwisted periodic boxes" for these corollaries, which is correct. The RESULT line puts "both centre-twist signs" next to the gap and clustering only. That is also correct.

### 10. Twins and readings

- U(1) twin (53/250 on Q_4x4): NOT CHECKABLE AS WRITTEN. No certificate data is given. The S^1 version of Theorem V (|Cov(phi, <h,e>)| <= a_{S^1}(|F|)) is used but neither proved nor cited; only Lemma V-Var and Lemma B are given for S^1. ARGUED: the S^1 bound is plausible (it is sharp at F = 0, where Var(cos) = 1/2), and a strong-coupling input of this kind is expected to hold for U(1) at small beta (as check 1853 says for row 1843). The Coulomb-phase failure statement rests on CITED Theorem U for Villain U(1); as a statement about this Wilson-vMF method it is ARGUED.
- 5D SU(2) reading (3/10 on Q_4x4 in Z^5): NOT CHECKABLE AS WRITTEN (no data; my geometry code is 4D). ARGUED: the lemmas transfer with 5 beta replaced by 7 beta.
- K7 reading: the moment bound E[h_1^2] >= 763931/10^6 > 3/4 for density exp((36/5) h_1^2) on S^3 holds (`k7.py`, exact, 60 terms plus tail: 0.76393161). The exponent 6 x (4/3) x (9/10) = 36/5 is right. HOLDS, with a wording correction: this does not "refute Theorem V" (a vMF theorem); it shows that Theorem V's bound 1/4 does not extend to the K7 single-link law, so the method does not apply there.

### 11. Scope and comparison with the checked edges

- Row 1843 (88/201 = 0.43781, check 1853): untwisted, spatial boxes with one side >= 512 and two >= 6, transfer gap 1/150. Row 1854 (0.50212, check of 1854): block criterion on tori with two planar periods >= 2^72 + 2, near-vacuous rates.
- This note: 219/500 = 0.438, only 0.00019 above 88/201 and below 0.50212. Its gain is scope, not height: the block criterion, block gap, Langevin gap and clustering hold on every 4D torus with all periods >= 10 and every fixed set of centre signs; the seed, mass gap and purity hold on untwisted boxes with all sides >= 10 (seed at a_0 = 376000, purity for N >= 222,208,000). Of the edges compared here, 219/500 is the only one proved on tori with all periods >= 10 and for every fixed set of centre signs. (I did not survey other rows, such as the Lean block certificates of rows 1845, 1849 and 1852, for their torus scope.)
- The note's headline compares only with 0.36092 (row 836) and 69/250. That comparison is stale: rows 1843 and 1854 had moved the edge before this check. The note was written at 97d13a91d, before those rows landed, so this is a dating issue, not an error in the mathematics.
- Sizes (point (c)): 2^-1155/87 and 2/5001 are correct as stated and follow from alpha_0 (or from my smaller alpha). Both are near vacuous. The block gap 200/(87|A|) scales as 1/volume per random update.

### 12. Corrections the note needs

1. Lemma B(2), S^1 case: the ratio is (2m-1)/(2m^2(m+1)^2), not (2m-1)/(2m(m+1)^2). Conclusion unchanged.
2. The symmetry group of Q_LxL (L >= 2) has order 64, not 32.
3. Lemmas 2L-W/2L-J/3L-J: state the opposite-link case (coupling through two exterior links); the same proof covers it.
4. The 39-orbit table needs its data (forests, partitions, v, S_2, W_2, W_3) or a verifier in the repo. As written it cannot be rechecked. My certificate (Appendix A) replaces it and gives alpha <= 0.985318.
5. K7: "refutes Theorem V" should read "Theorem V's bound does not extend to K7 single-link laws".
6. Headline and RESULT: compare with rows 1843 (88/201) and 1854 (0.50212), and state that the gain is the scope (all periods >= 10, any fixed centre signs) at nearly the same height as 88/201.
7. U(1) and 5D twins: give the certificate data and a proof or citation of the S^1 covariance bound, or relabel them ARGUED.

## Summary of verdicts

| Item | Verdict | Label |
|---|---|---|
| Lemma B | HOLDS WITH CORRECTION (S^1 ratio typo) | PROVED |
| Lemma V-Var | HOLDS | PROVED |
| Lemma 2L-W | HOLDS WITH CORRECTION (state the opposite-link case) | PROVED |
| Lemma 2L-J | HOLDS (joint coupling, not only marginals) | PROVED |
| Lemmas 3L-W, 3L-J | HOLD (same remark) | PROVED |
| Lemma GF2 | HOLDS, both centre signs | PROVED (Lemma F CITED) |
| 39-orbit table of the note | NOT CHECKABLE AS WRITTEN (no forests, partitions, v, tables); internal sum consistent; group order is 64, not 32 | - |
| alpha_2L(Q_8x8; 219/500) < 1 | HOLDS by my independent exact certificate: alpha <= 0.985318 | PROVED |
| Theorem R-W (a)-(e), periods >= 10, any fixed centre signs | HOLDS; constants 200/(87 abs(A)), 2^-1155/87, 2/5001, 3,600,000 correct and near vacuous | PROVED (Theorem R, Lemma SYM CITED) |
| Corollary SEED-2L (a_0 = 376000, S < 1/1650, mass gap 3/18,800,000 for L >= 24,064,000) | HOLDS, untwisted | PROVED given CITED SH/S |
| Corollary PUR-SC (purity >= 457/625, N >= 222,208,000, 512 divides N) | HOLDS, untwisted | PROVED given CITED Purity.lean chain |
| U(1) twin, 5D reading | NOT CHECKABLE AS WRITTEN (no data; S^1 covariance bound unproved) | ARGUED |
| K7 reading | HOLDS WITH CORRECTION (wording: does not refute Theorem V, shows it does not extend) | PROVED (number) |
| Headline comparison | Stale: rows 1843 (88/201) and 1854 (0.50212) predate this check; 219/500 is 0.00019 above 88/201 | - |

## Appendix A. Scripts (all inline; run from an empty folder)

Outputs recorded on this check's run. `python3 -I` for all exact scripts. The two sympy checks need the user site packages, so they run as plain `python3`; they verify algebraic identities only.

The float search that proposed the forests and partitions (breadth-first trees, random partitions, local moves; numpy) is not inlined. It proves nothing. Its output is the data blob of A.7, and `cert8.py` checks that data exactly.

### A.1 `lemB.py` (Lemma B identities). Output: `B12 SU2 True R1= 1/48`, `B2 S1 False` (the stated S^1 ratio; the coefficient identity holds, see item 1), `S1 m0 0`, `B3 True`, `B4 R0 1/192`, `B4 True`, `B5 True`.

```python
from fractions import Fraction as Fr
from math import factorial as f
def F(n,m,k):
    if k<0: return Fr(0)
    return Fr(f(2*k+n+m), f(k)*f(k+n)*f(k+m)*f(k+n+m))
ok=True
# B(1)/(2): coefficient identity and ratio
for m in range(0,40):
    lhs=F(2,2,m-1)+2*F(1,2,m)-F(1,1,m)
    rhs=Fr(m,m+2)*Fr(f(2*m+2),f(m)*f(m+1)*f(m+1)*f(m+3))
    ok&=(lhs==rhs)
    if m>=1:
        R=rhs/(4*F(1,1,m-1)); ok&=(R==Fr(2*m+1,2*(m+1)*(m+2)**2*(m+3)))
        if m>=2: ok&=(R<Rprev)
        Rprev=R
print("B12 SU2",ok, "R1=",Fr(3,2*2*9*4))
ok=True
for m in range(1,40):
    lhs=F(1,1,m-1)+F(0,1,m)-F(0,0,m)
    rhs=Fr(m,m+1)*Fr(f(2*m),f(m)**3*f(m+1)); ok&=(lhs==rhs)
    R=rhs/(4*F(0,0,m-1)); ok&=(R==Fr(2*m-1,2*m*(m+1)**2))
    if m>=2: ok&=(R<Rp)
    Rp=R
print("B2 S1",ok)
# m=0 coefficient for S1 vanishes
print("S1 m0", F(0,1,0)-F(0,0,0))
ok=True
for n in range(1,15):
  for m in range(0,25):
    lhs=F(n,1,m)-F(n+1,0,m)+F(n+2,1,m-1)-F(n+1,2,m-1)
    rhs=n*(n+2)*Fr(f(2*m+n+1),f(m)*f(m+1)*f(m+n+1)*f(m+n+2))
    ok&=(lhs==rhs)
print("B3",ok)
ok=True
for n in range(1,15):
  for m in range(0,25):
    ok&=(F(n+2,1,m)/F(n+1,2,m)==Fr(m+2,m+n+2))
for m in range(0,30):
    d=F(2,3,m)-F(1,4,m); ok&=(d==2*Fr(f(2*m+5),f(m)*f(m+2)*f(m+4)*f(m+5)))
    # ratio to coefficient of 8 (r/2)^3 I1^2 : (r/2)^{2m+5} coefficient of I2I3 vs 8*(r/2)^3*F(1,1,m)(r/2)^{2m+2}
    R=d/(8*F(1,1,m)); ok&=(R==Fr((2*m+3)*(2*m+4)*(2*m+5),4*(m+2)**2*(m+3)**2*(m+4)**2*(m+5)))
    if m==0: print("B4 R0",R)
    if m>=1: ok&=(R<Rp)
    Rp=R
print("B4",ok)
ok=True
for m in range(0,40):
    ok&=(F(1,3,m)/F(2,2,m)==Fr(m+2,m+3))
print("B5",ok)
```

### A.2 `vvar.py` and `s1.py` (Lemma V-Var identities; plain python3 with sympy). Output: all four identities 0; Bochner check `15.1576231212039 15.1576231212039` (float guide).

```python
import sympy as sp
c,k,al=sp.symbols('c k alpha',real=True)
L=lambda g:(1-c**2)*sp.diff(g,c,2)+(k*(1-c**2)-3*c)*sp.diff(g,c)
psi=sp.sqrt(1-c**2)*sp.exp(al*c)
expr=sp.simplify((-L(psi)+2*psi/(1-c**2))/psi)
target=3+(5*al+k)*c+(-al**2-k*al)*(1-c**2)
print("l=1 identity:",sp.simplify(expr-target))
print("at alpha=-k/5:",sp.simplify(target.subs(al,-k/5)-(3+sp.Rational(4,25)*k**2*(1-c**2))))
# l=0: measure nu = (1-c^2) q, generator L' u = (1-c^2)u''+(k(1-c^2)-5c)u'
Lp=lambda u:(1-c**2)*sp.diff(u,c,2)+(k*(1-c**2)-5*c)*sp.diff(u,c)
p0=sp.exp(al*c)
e0=sp.simplify(3+2*k*c+(-Lp(p0))/p0)
t0=3+(5*al+2*k)*c+(-al**2-k*al)*(1-c**2)
print("l=0 identity:",sp.simplify(e0-t0), " at -2k/5:",sp.simplify(t0.subs(al,-2*k/5)-(3+sp.Rational(6,25)*k**2*(1-c**2))))
# Bochner-type identity: int (L g)^2 dq = int (1-c^2) (g'')^2 dnu + int (3+2kc) (g')^2 dnu ; test numerically
import mpmath as mp
kk=mp.mpf('1.7')
g=lambda x: x**3-0.4*x**2+0.3*x**5
gp=lambda x: mp.diff(g,x); gpp=lambda x: mp.diff(g,x,2)
w=lambda x: mp.e**(kk*x)*mp.sqrt(1-x**2)
Lg=lambda x:(1-x**2)*gpp(x)+(kk*(1-x**2)-3*x)*gp(x)
lhs=mp.quad(lambda x: Lg(x)**2*w(x),[-1,1])
u=gp; up=gpp
rhs=mp.quad(lambda x:((1-x**2)*up(x)**2+(3+2*kk*x)*u(x)**2)*(1-x**2)*w(x),[-1,1])
print("Bochner l=0 (float guide):",lhs,rhs)
# ---- s1.py ----
import sympy as sp
t,k=sp.symbols('theta k',real=True)
p=sp.sin(t)*sp.exp(-k*sp.cos(t)/3)
L=lambda g: sp.diff(g,t,2)-k*sp.sin(t)*sp.diff(g,t)
print("odd:",sp.simplify(-L(p)/p-(1+sp.Rational(2,9)*k**2*sp.sin(t)**2)))
c,al=sp.symbols('c alpha',real=True)
Lp=lambda u:(1-c**2)*sp.diff(u,c,2)+(k*(1-c**2)-3*c)*sp.diff(u,c)
p0=sp.exp(-2*k*c/3)
print("even:",sp.simplify(1+2*k*c-Lp(p0)/p0-(1+sp.Rational(2,9)*k**2*(1-c**2))))
```

### A.3 `downstream.py` (orbit sum and Section 5 constants, exact). Output: orbit sum equals alpha_0 exactly; all inequalities True; seed bound 5.4327e-4; purity bounds 0.148468 and 0.148469.

```python
# Exact rational checks of the note's Section 4 orbit sum and Section 5 constants (python3 -I).
from fractions import Fraction as Fr
import re
tab="""8 54071319/200000000
32 2717062351/10000000000
32 2717062351/10000000000
8 568068551/2000000000
32 1421991873/5000000000
32 1421991873/5000000000
8 595694403/2000000000
32 1442077031/5000000000
32 1442077031/5000000000
8 3028541461/10000000000
32 2898248459/10000000000
32 2898248459/10000000000
4 762114589/2500000000
32 22434689/78125000
32 2849868771/10000000000
64 776636323/2500000000
32 3131221849/10000000000
32 1454791/5000000
64 3183961667/10000000000
32 15646983/50000000
32 295015419/1000000000
64 3187576093/10000000000
16 1563233589/5000000000
32 594285819/2000000000
32 3463693653/10000000000
32 3327874539/10000000000
64 3466148683/10000000000
32 65835899/200000000
32 685494519/2000000000
64 3455998497/10000000000
16 659040879/2000000000
32 69227221/200000000
32 357748307/1000000000
32 870879603/2500000000
64 3565638179/10000000000
16 678076589/2000000000
32 3521352407/10000000000
32 3595841323/10000000000
16 5641869/16000000"""
rows=[(int(m),Fr(r)) for m,r in (l.split() for l in tab.splitlines())]
print("orbits",len(rows),"sum m",sum(m for m,_ in rows))
a0=sum(m*r for m,r in rows)/400
A0=Fr(498080871661,500000000000)
print("table sum / 400 =",a0, " equals note alpha_0:",a0==A0)
a0=A0
print("1-a0 > 1/261:",1-a0>Fr(1,261))
q=Fr(5001,5000); lam=q*q
p=q**17*a0; m=1-p
print("lam^(17/2) a0 < 1:",p<1," margin > 1/2245:",m>Fr(1,2245), float(m))
C=1600*q**16/m; print("1600 lam^8/(1-..) =",float(C)," <= 3599892:",C<=3599892)
print("2 beta |P| < 800:",2*Fr(219,500)*913<800, "(e<271828183/1e8)^800 < 2^1155:",Fr(271828183,10**8)**800<2**1155)
print("600/261 == 200/87:",Fr(600,261)==Fr(200,87))
beta=Fr(219,500)
def seed(a): return 12480*Fr(a)**4*beta/m*(1/q)**(2*(a//2)-17)
s=seed(376000); print("seed bound at a0 =",float(s)," <= 3/5000:",s<=Fr(3,5000))
# e^(3/5000)-1 <= 3/4997 : upper Taylor bound
x=Fr(3,5000); eu=sum(x**k/ __import__('math').factorial(k) for k in range(0,8))+x**8  # crude tail bound x^8 > remainder
print("e^(3/5000)-1 <= 3/4997:",eu-1<=Fr(3,4997)," 3/4997<1/1650:",Fr(3,4997)<Fr(1,1650))
def pur(u): return 1560*Fr(512)**3*Fr(u)**4*beta/m*(1/q)**(2*(u//2)-17)
u0=434000
print("purity Phi bound u0, u0+1:",float(pur(u0)),float(pur(u0+1))," <= 3/20:",pur(u0)<=Fr(3,20),pur(u0+1)<=Fr(3,20))
print("((u0+2)/u0)^4 < lam:",(Fr(u0+2,u0))**4<lam)
x=Fr(3,10); eu=sum(x**k/__import__('math').factorial(k) for k in range(0,12))+x**12
print("e^(3/10) <= upper",float(eu)," < 625/457:",eu<Fr(625,457))
print("(3*219/500+5)^2 =",(3*beta+5)**2, ">37:",(3*beta+5)**2>37)
print("3/(50*376000) =",Fr(3,50*376000)," 64*376000 =",64*376000," 512*434000 =",512*434000)
# smallest a with seed bound <= 3/5000 (to see whether a0 is tight); and smallest u
lo,hi=100000,376000
while hi-lo>1:
    mid=(lo+hi)//2
    if seed(mid)<=Fr(3,5000) and seed(mid+1)<=Fr(3,5000): hi=mid
    else: lo=mid
print("first a (approx, pairs) with seed bound <= 3/5000:",hi)
```

### A.4 `k7.py`. Output: `E[h1^2] >= 0.7639316137310687 >= 763931/1000000: True > 3/4: True`.

```python
# Exact lower bound for E[h1^2] under density exp(a h1^2) on S^3 (uniform base), a=36/5.
from fractions import Fraction as Fr
from math import factorial as f
a=Fr(36,5)
def m(n): return Fr(f(2*n),f(n)*f(n+1)*4**n)   # E_sigma[h1^(2n)]
N=60
num=sum(a**n/f(n)*m(n+1) for n in range(N))      # lower bound of numerator (positive series)
den_lo=sum(a**n/f(n)*m(n) for n in range(N))
t=a**N/f(N)*m(N); r=a/(N+1)                         # m(n) decreasing, ratio of a^n/n! terms <= r
den_hi=den_lo+t/(1-r)
lb=num/den_hi
print("E[h1^2] >=",float(lb)," >= 763931/1000000:",lb>=Fr(763931,1000000), " > 3/4:", lb>Fr(3,4))
```

### A.5 `geom8.py`. Output: `|B|,|P|,|Ev| = 400 913 1252`, `diam_inf B = 8 ; max d_inf(B,Ev) = 17/2`, period 9 False, period 10 True.

```python
# geom8.py -- python3 -I geom8.py : block sizes, l-infinity ranges, smallest torus period with an injective image.
from fractions import Fraction as Fr
E4=[tuple(1 if i==m else 0 for i in range(4)) for m in range(4)]
def add(x,y): return tuple(a+b for a,b in zip(x,y))
def sub(x,y): return tuple(a-b for a,b in zip(x,y))
def ends(l): x,m=l; return x,add(x,E4[m])
def plaq(x,m,n): return frozenset([(x,m),(add(x,E4[m]),n),(add(x,E4[n]),m),(x,n)])
L=8; Q=[(i,j,0,0) for i in range(L) for j in range(L)]
B=set()
for x in Q:
    for m in range(4): B.add((x,m)); B.add((sub(x,E4[m]),m))
P=set()
for (x,m) in B:
    for n in range(4):
        if n!=m: a,b=min(m,n),max(m,n); P.add(plaq(x,a,b)); P.add(plaq(sub(x,E4[n]),a,b))
Ev={l for p in P for l in p if l not in B}
print("|B|,|P|,|Ev| =",len(B),len(P),len(Ev))
mid=lambda l: tuple(Fr(a+b,2) for a,b in zip(*ends(l)))
d=lambda l,m: max(abs(x-y) for x,y in zip(mid(l),mid(m)))
print("diam_inf B =",max(d(e,f) for e in B for f in B),"; max d_inf(B,Ev) =",max(d(e,j) for e in B for j in Ev))
for N in (9,10):
    red=lambda l:(tuple(x%N for x in l[0]),l[1])
    print("period",N,": links of B u Ev injective:",len({red(l) for l in B|Ev})==len(B|Ev))
```

### A.6 `cert8.py` (exact certificate). Run: `python3 -I cert8.py cert8_blob.txt` with the blob of A.7 saved as `cert8_blob.txt`. Output head: `tables: |S2| 9 |W2| 65 s3 109914641747/1000000000000 |W3| 19`, `|B|,|P|,|Ev| = 400 913 1252`, `group order 64 orbits 39 sum sizes 1252`, then the 39 rows of Section 7, then `alpha <= 985317897803/1000000000000 = 0.985317897803  alpha<1: True`. 94 s.

```python
# cert8.py -- run: python3 -I cert8.py cert8_blob.txt
# Exact check of Lemma GF2 on Q_8x8 at beta=219/500 for 39 orbits. Floats only propose v.
import sys, zlib, base64, itertools
from fractions import Fraction as Fr
from math import factorial, isqrt
import itertools
DEN=10**45
def dn(x): return Fr((x.numerator*DEN)//x.denominator, DEN)          # round down
def up(x): return Fr(-((-x.numerator*DEN)//x.denominator), DEN)      # round up
def besselI(n,x,N=45):
    # enclosure [lo,hi] of I_n(x), x>=0 rational
    x=Fr(x); h=(x/2)**2; t=(x/2)**n/factorial(n); s=Fr(0)
    for k in range(N):
        s+=t; t=t*h/((k+1)*(k+1+n))
    r=h/((N+1)*(N+1+n)); assert r<Fr(1,2)
    return dn(s), up(s+t/(1-r))
def a_iv(x):
    x=Fr(x)
    if x==0: return Fr(1,4),Fr(1,4)
    l1,h1=besselI(1,x); l2,h2=besselI(2,x)
    return dn(l2/(x*h1)), up(h2/(x*l1))
def u_iv(n,x):   # u_{n/2}(x)=I_{n+1}/I_1
    x=Fr(x)
    if x==0: return (Fr(1),Fr(1)) if n==0 else (Fr(0),Fr(0))
    l1,h1=besselI(1,x); ln_,hn=besselI(n+1,x)
    return dn(ln_/h1), up(hn/l1)
def log_iv(y):
    # enclosure of log(y), y>0 rational, via atanh series
    y=Fr(y); k=0
    while y>2: y/=2; k+=1
    while y<1: y*=2; k-=1
    def L(m):
        z=(m-1)/(m+1); s=Fr(0); zp=z; N=60
        for j in range(N): s+=zp/(2*j+1); zp*=z*z
        tail=zp/(2*N+1)/(1-z*z)
        return 2*s, 2*(s+tail)
    l2lo,l2hi=L(Fr(2))
    lo,hi=L(y)
    if k>=0: return dn(lo+k*l2lo), up(hi+k*l2hi)
    return dn(lo+k*l2hi), up(hi+k*l2lo)
def psi_iv(x):
    x=Fr(x)
    if x==0: return Fr(0),Fr(0)
    l1,h1=besselI(1,x)
    lo,_=log_iv(2*l1/x); _,hi=log_iv(2*h1/x); return lo,hi
def exp_up(x):
    x=Fr(x); assert 0<=x<=1
    s=Fr(0); t=Fr(1); N=40
    for k in range(N): s+=t; t=t*x/(k+1)
    return up(s+3*t)   # remainder <= x^N/N! * e^x <= 3 t
def sqrt_up(x):
    x=Fr(x); assert x>=0
    p,q=x.numerator,x.denominator; S=10**45
    r=isqrt(p*q*S*S)
    if r*r<p*q*S*S: r+=1
    return Fr(r,q*S)
def sqrt_dn(x):
    x=Fr(x); p,q=x.numerator,x.denominator; S=10**45
    return Fr(isqrt(p*q*S*S),q*S)
def pareto(vs):
    vs=list(set(vs)); out=[]
    for v in vs:
        if any(w!=v and all(w[i]>=v[i] for i in range(len(v))) for w in vs): continue
        out.append(v)
    return sorted(out)
def ceil_to(x,D): return Fr(-((-x.numerator*D)//x.denominator),D)
def tables(beta,K=12,Kc=4,Dout=10**12):
    beta=Fr(beta)
    rm=[5*q*beta/K for q in range(K)]; rp=[5*(q+1)*beta/K for q in range(K)]
    A=lambda x: a_iv(x)[1]          # upper value of decreasing a at a point
    AL=lambda x: a_iv(x)[0]
    U=lambda n,x: u_iv(n,x)[1]
    sl=[]
    for q in range(K):
        hi=psi_iv(rp[q]+beta)[1]; lo=psi_iv(abs(rp[q]-beta))[0]
        sl.append(up((hi-lo)/2))
    Ma=[]
    for q in range(K):
        R=max(Fr(0),rm[q]-beta)
        if R==0: Ma.append(Fr(1,48)); continue
        ah=A(R); val=up((R*R*ah*ah+4*ah-1)/(R*R)); Ma.append(min(val,Fr(1,48)))
    eps=[up(Fr(1,4)*rp[q]**2*beta**2*Ma[q]) for q in range(K)]
    E2=[exp_up(2*e) for e in eps]; E1=[exp_up(e) for e in eps]
    S3=sqrt_up(Fr(3)); S6=sqrt_dn(Fr(6)); S3d=sqrt_dn(Fr(3)); S2d=sqrt_dn(Fr(2))
    def a11(q1,q2):
        km=max(Fr(0),rm[q1]-sl[q2]); am=A(km)
        cm=(E2[q2]+1)/2; dr=(E2[q2]-1)/2
        return up(am*cm+(dr+dr*dr)*sqrt_up(am/3))
    A11={(q1,q2):a11(q1,q2) for q1 in range(K) for q2 in range(K)}
    U1rp=[U(1,rp[q]) for q in range(K)]
    def bW(q1,q2):
        r=rp[q2]
        return up(beta*U1rp[q2]*A11[q1,q2]+E1[q2]*(beta**2*r**2/S6+3*beta**3*r/(8*S3d))*Ma[q2])
    BW={(q1,q2):bW(q1,q2) for q1 in range(K) for q2 in range(K)}
    ARlo=[A(max(Fr(0),rm[q]-beta)) for q in range(K)]
    S2=pareto([(ceil_to(beta*A11[0,q2],Dout),ceil_to(beta**2*A11[0,q2]*ARlo[q2],Dout)) for q2 in range(K)])
    def Ea(q1,q2):
        Rlo=max(Fr(0),rm[q2]-beta); Rhi=rp[q2]+beta
        mu=min(Fr(1),U(1,rp[q1]+sl[q2])+(E2[q2]-1)/4)
        if rm[q2]<=beta*mu or Rhi<=Rlo: return ARlo[q2]
        bs=min(beta,rm[q2]*mu); Es=rm[q2]**2+bs**2-2*rm[q2]*bs*mu
        t0=max(Fr(0),min(Fr(1),(Es-Rlo**2)/(Rhi**2-Rlo**2)))
        return up((1-t0)*ARlo[q2]+t0*A(Rhi))
    C1={}
    for q1 in range(K):
        for q2 in range(K):
            b=BW[q1,q2]; C1[q1,q2]=(b, up(beta*Ea(q1,q2)+b*beta*ARlo[q2]))
    cands=[]
    for q1 in range(K):
        for q2 in range(K):
            x=C1[q1,q2]; y=(C1[q2,q1][1],C1[q2,q1][0])
            if q1==q2: c=((x[0]+y[0])/2,(x[1]+y[1])/2)
            else: c=x if x[0]+x[1]<=y[0]+y[1] else y
            cands.append((ceil_to(c[0],Dout),ceil_to(c[1],Dout)))
    W2=pareto(cands)
    # ---- 3L ----
    def q_up(x):
        l1,h1=besselI(1,x); l2,h2=besselI(2,x); l3,h3=besselI(3,x)
        return up(h1*h3/(l2*l2))
    NT=30
    def b3(r1m,r2p,r3p,want_a11=False):
        P=[U(n,r2p)*U(n,r3p) for n in range(NT+1)]
        ub=[U(n,beta) for n in range(NT+1)]
        Am=up(4*ub[1]*P[1]); Bm=up(12*ub[2]*P[2]); c2=Bm/12; rho=Fr(2,9)
        assert 2*Fr(3,4)*q_up(beta)*q_up(r2p)*q_up(r3p)<=1
        # tail of sum_{n>NT} (n+1)^2 u(beta)P_n with u_{n/2}(r)<=(r/2)^n/(n+1)!
        def tailterm(n,pw): return Fr((n+1)**pw)*(beta/2)**n*(r2p/2)**n*(r3p/2)**n/Fr(factorial(n+1))**3
        t=tailterm(NT+1,2); ratio=tailterm(NT+2,2)/t; assert ratio<Fr(1,2)
        R3=up(sum((n+1)**2*ub[n]*P[n] for n in range(3,NT+1))+2*t)
        Z0=1-3*c2-Am; Zmin=Z0-R3; assert Zmin>Fr(1,2)
        At=up(Am/(1-3*c2)); Bt=up(Bm/(1-3*c2)); assert At+Bt<1
        lg=log_iv((Z0+R3)/(Z0-R3))[1]
        eb=up(Fr(1,2)*(Fr(1,2)-rho*(1-3*c2))*At**2+At*Bt+Fr(1,2)*Bt**2+(At+Bt)**3/(3*(1-At-Bt))+lg/2)
        km=max(Fr(0),r1m-At); am=A(km); e2=exp_up(2*eb)
        cm=(e2+1)/2; dr=(e2-1)/2
        A11=up(am*cm+(dr+dr*dr)*sqrt_up(am/3))
        if want_a11: return A11
        def g3(n): return Fr(n+1)*P[n]*beta**(n-1)/(2**n*factorial(n+1))*(n*(n+1)+Fr(n*(n+1)*(n+2),3))
        # tail for G3 with P_n <= (r2/2)^n (r3/2)^n/((n+1)!)^2
        def g3t(n): return Fr(n+1)*(r2p/2)**n*(r3p/2)**n/Fr(factorial(n+1))**2*beta**(n-1)/(2**n*factorial(n+1))*(n*(n+1)+Fr(n*(n+1)*(n+2),3))
        tg=g3t(NT+1); assert g3t(NT+2)/tg<Fr(1,2)
        G3=up(sum(g3(n) for n in range(3,NT+1))+2*tg)
        Rn=(P[1]**2*(1-2*rho)*beta**2)/S2d+P[1]*beta*(9*c2+R3)+P[1]*beta**3/32+Fr(3,64)*P[2]*beta**4+P[2]*beta**2*(Am+9*c2+R3)/8+beta*G3
        return up(P[1]*beta*A11+exp_up(eb)/S3d*Rn/Zmin)
    s3=ceil_to(beta*b3(Fr(0),5*beta,5*beta,want_a11=True),Dout)
    m=K//Kc
    def C1max(bj,bk):
        xs=[C1[qj,qk] for qj in range(bj*m,(bj+1)*m) for qk in range(bk*m,(bk+1)*m)]
        return (max(x[0] for x in xs),max(x[1] for x in xs))
    CM={(i,j):C1max(i,j) for i in range(Kc) for j in range(Kc)}
    W3c=[]; cache={}
    for cube in itertools.product(range(Kc),repeat=3):
        best=None
        for (i,j,k) in itertools.permutations(range(3)):
            key=(cube[i],cube[j],cube[k])
            if key not in cache:
                cache[key]=b3(5*cube[i]*m*beta/K,5*(cube[j]+1)*m*beta/K,5*(cube[k]+1)*m*beta/K)
            ci=cache[key]; mj,mk=CM[cube[j],cube[k]]
            d=[0,0,0]; d[i]=ci; d[j]=(1+ci)*mj; d[k]=(1+ci)*mk
            if best is None or sum(d)<sum(best): best=d
        W3c.append(tuple(ceil_to(x,Dout) for x in best))
    W3=pareto(W3c)
    return dict(S2=S2,W2=W2,s3=s3,W3=W3,beta=beta)
E4=[tuple(1 if i==m else 0 for i in range(4)) for m in range(4)]
def add(x,y): return tuple(a+b for a,b in zip(x,y))
def sub(x,y): return tuple(a-b for a,b in zip(x,y))
def ends(l): x,m=l; return x,add(x,E4[m])
def plaq(x,m,n): return frozenset([(x,m),(add(x,E4[m]),n),(add(x,E4[n]),m),(x,n)])
def block(Q):
    Qs=set(Q); B=set()
    for x in Qs:
        for m in range(4): B.add((x,m)); B.add((sub(x,E4[m]),m))
    P=set()
    for (x,m) in B:
        for n in range(4):
            if n==m: continue
            a,b=min(m,n),max(m,n)
            P.add(plaq(x,a,b)); P.add(plaq(sub(x,E4[n]),a,b))
    Ev={l for p in P for l in p if l not in B}
    return B,P,Ev
def admissible(Q,forest):
    Qs=set(Q); par={}
    def f(x):
        par.setdefault(x,x)
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    for l in forest:
        a,b=ends(l); ra,rb=f(a),f(b)
        if ra==rb: return False
        par[ra]=rb
    comps={}
    for v in Qs: comps.setdefault(f(v),set())
    for l in forest:
        for u in ends(l):
            if u not in Qs: comps.setdefault(f(u),set()).add(u)
    # every Q vertex covered; every component meeting Q has exactly one outer vertex
    return all(len(s)==1 for r,s in comps.items() if any(f(v)==r for v in Qs))
class Cert:
    def __init__(s,Q,forest,part,T):
        s.B,s.P,s.Ev=block(Q); s.T=T; s.beta=T['beta']
        s.pl={}
        for p in s.P:
            for l in p: s.pl.setdefault(l,[]).append(p)
        assert set(forest)<=s.B and admissible(Q,forest)
        free=s.B-set(forest); s.free=sorted(free); s.forest=set(forest)
        cover=[l for c in part for l in c]
        assert len(cover)==len(set(cover)) and set(cover)==free
        s.part=[tuple(c) for c in part]; s.pc=[]
        for c in s.part:
            assert 1<=len(c)<=3
            if len(c)==1: s.pc.append(None); continue
            com=set(s.pl[c[0]])
            for u in c[1:]: com&=set(s.pl[u])
            assert len(com)==1; s.pc.append(next(iter(com)))
        s.blk_of={l:k for k,c in enumerate(s.part) for l in c}
        s.terms={}
        for k,c in enumerate(s.part):
            for u in c:
                for p in s.pl[u]:
                    for l in p:
                        if l not in c and l not in s.forest: s.terms.setdefault(l,set()).add(k)
    def inc(s,j,u):
        return len(set(s.pl.get(j,[]))&set(s.pl[u]))
    def M(s,k,j,v):
        c=s.part[k]; pc=s.pc[k]; T=s.T
        if len(c)==1: return s.inc(j,c[0])*s.beta/4*v[c[0]]
        if j in pc:
            if len(c)==2: return max(a*v[c[0]]+b*v[c[1]] for a,b in T['W2'])
            return max(a*v[c[0]]+b*v[c[1]]+d*v[c[2]] for a,b,d in T['W3'])
        tot=Fr(0)
        for ur in c:
            n=s.inc(j,ur)
            if n==0: continue
            o=[x for x in c if x!=ur]
            if len(c)==2: tot+=n*max(a*v[ur]+b*v[o[0]] for a,b in T['S2'])
            else: tot+=n*T['s3']*(v[ur]+max(a*v[o[0]]+b*v[o[1]] for a,b in T['W2']))
        return tot
    def Mf(s,k,j,v):   # float twin, for proposing v only
        c=s.part[k]; pc=s.pc[k]; T=s.Tf
        if len(c)==1: return s.inc(j,c[0])*float(s.beta)/4*v[c[0]]
        if j in pc:
            if len(c)==2: return max(a*v[c[0]]+b*v[c[1]] for a,b in T['W2'])
            return max(a*v[c[0]]+b*v[c[1]]+d*v[c[2]] for a,b,d in T['W3'])
        tot=0.0
        for ur in c:
            n=s.inc(j,ur)
            if n==0: continue
            o=[x for x in c if x!=ur]
            if len(c)==2: tot+=n*max(a*v[ur]+b*v[o[0]] for a,b in T['S2'])
            else: tot+=n*T['s3']*(v[ur]+max(a*v[o[0]]+b*v[o[1]] for a,b in T['W2']))
        return tot
    def propose_v(s,iters=3000):
        s.Tf={k:([tuple(float(x) for x in t) for t in s.T[k]] if k!='s3' else float(s.T[k])) for k in ('S2','W2','W3','s3')}
        v={l:1.0 for l in s.free}
        for it in range(iters):
            nv={l:1.0+sum(s.Mf(k,l,v) for k in s.terms.get(l,())) for l in s.free}
            d=max(abs(nv[l]-v[l]) for l in s.free); v=nv
            if d<1e-13: break
        return v
    def check(s,b,D=10**9,slack=1e-7):
        vf=s.propose_v()
        v={l:Fr(int(vf[l]*(1+slack)*D)+1,D) for l in s.free}
        for i in s.free:
            rhs=1+sum((s.M(k,i,v) for k in s.terms.get(i,())),Fr(0))
            assert v[i]>=rhs, ("GF2 fails at",i)
        Rb=sum((s.M(k,b,v) for k in s.terms.get(b,())),Fr(0))
        return Rb,v
def orbits8(S,L=8):
    G=[(sx,sy,sw,s3,s4,sw2) for sx,sy,sw in itertools.product((1,-1),(1,-1),(0,1)) for s3,s4,sw2 in itertools.product((1,-1),(1,-1),(0,1))]
    def ap(g,p):
        sx,sy,sw,s3,s4,sw2=g; x,y,z,w=p; X,Y=sx*(2*x-L+1),sy*(2*y-L+1)
        if sw: X,Y=Y,X
        z,w=s3*z,s4*w
        if sw2: z,w=w,z
        return ((X+L-1)//2,(Y+L-1)//2,z,w)
    def al(g,l):
        a,b=ends(l); a,b=ap(g,a),ap(g,b)
        if sum(b)-sum(a)==-1: a,b=b,a
        return (a,[i for i in range(4) if b[i]!=a[i]][0])
    seen=set(); out=[]
    for l in sorted(S):
        if l in seen: continue
        o=sorted({al(g,l) for g in G}); out.append(o); seen|=set(o)
    return out, len(set(G))
if __name__=="__main__":
    beta=Fr(219,500); T=tables(beta)
    print("tables: |S2|",len(T['S2']),"|W2|",len(T['W2']),"s3",T['s3'],"|W3|",len(T['W3']))
    Q=[(i,j,0,0) for i in range(8) for j in range(8)]
    B,P,Ev=block(Q); Bs=sorted(B); print("|B|,|P|,|Ev| =",len(B),len(P),len(Ev))
    orbs,gs=orbits8(Ev); print("group order",gs,"orbits",len(orbs),"sum sizes",sum(len(o) for o in orbs))
    raw=zlib.decompress(base64.b64decode("".join(open(sys.argv[1]).read().split())))
    assert len(raw)==400*len(orbs)
    tot=Fr(0); counts=[]
    for k,o in enumerate(orbs):
        lab=raw[400*k:400*(k+1)]; b=o[0]
        forest=[l for l,t in zip(Bs,lab) if t==0]
        blocks={}
        for l,t in zip(Bs,lab):
            if t: blocks.setdefault(t,[]).append(l)
        part=list(blocks.values())
        C=Cert(Q,forest,part,T); Rb,v=C.check(b)
        Rb=ceil_to(Rb,10**10); tot+=len(o)*Rb
        cnt=tuple(sum(1 for c in part if len(c)==s) for s in (1,2,3))
        print(k+1,b,len(o),cnt,"R_o <=",Rb,float(Rb),flush=True)
    alpha=tot/len(B)
    print("alpha <=",alpha,"=",float(alpha)," alpha<1:",alpha<1)
```

### A.7 `cert8_blob.txt` (zlib + base64; for each orbit in the order of `orbits8`, one byte per link of sorted B: 0 = forest link, k >= 1 = sub-block label k)

```text
eNo1u1V3W1vTtF1ilixmiyWLLZnZMsnMzMzMzMxMSXY23M/7O79WxvhOrrMesebsrqpea6W9fSsrt7OrCxcrwMrmxTBwNbpF3BjN
+gJG4rnlwFS8c4ZYXJAJZBYXVKFqfr6GkwbO0SbRfeS25sG6kaBkRNJUDqFQ0lQNl9BVVA2fz1V0ghPfbY23H977Ma8W2t6xJy24
vdxxMcTf3GUxmMzmxkqomWpFJRSFasUHOgo7ztv6Ybe3tTzAZDe1sMHuNo2zkZy8s+yAI7m50QGN5sfdPjwaz+oqXq8959PTEGQI
ZnngZQiUPCi7h5TPMJt3zlohNUuJgYA0dR+pgbLUdKRfl+3VzsG55ySyWE7DOwysIUMF/BX+Oh10x/6gDsHj0uAaUkpSltaQX5Ky
+LKIUH1IdQDVZ4JJSQvrYYSTFurCYDAeLVFYGKUWOeQ3h0ty5N8cDop6ekT1g6KBbf4APyablE0SdyO7kYaGU70+0hfNMeqNfbYc
25sx23aZPTEx8NgbS08vb6zFANB9njH4/7P3+ykGdHQUrgLVawl+fNzR3ezcNX6haaepdqkN3A3ukhPODe6+E6JnUeotUm9FqUEE
q9dmgxAIZj1V8AjyiZub+SOdbVAoCjr54CsKwnyEl5fDXWB1sc5KIJWyGC9gSHMZ95C9yt7uUVwsGxqiH9bQUC+HZEEi/gExcQaW
GUtfCQwGS58bbkPup5sO+WBiEhOBg5a5FvDqePUaaOp4WRpEaiJZJphqIskmJLe2Jk9Dp7sumoZdZ5+fRFqavdS6AuvwMNHrfT85
gcPrEOZAeJOgNqqtVEEV1RapYDu2zR/h6NhWGh+n+23PNMJo3iWGKkLNKUj5w6Skw8oHsJPYynUo19nKK/T3L/bEx3t8vvZLzjbH
t0tkXjBdo6euUaYrL8/vP9xSj6n9Y1PqKX22vqxsby9bPx1britaXHzeRmICpmPEtLSeI2C5JyMDGK8rqgKq3js7gdnZ4mLgNp6T
g72N+PZQOj6nPokMxqeuHTrGoO4ctnHbbgX1rU1YAaFmQZgLS67l6ooKLJFIE/RN+oICKJX6cDvCysHwN9TqwjE//OrCLj9SUxe6
HuFOdVdWoqXFPfKQDcm9hKjVSkQfEGkniVbr5JgCCutxtQLeCe9lH8TiBPPEeSOvXHBHR1lcsO7eWF/g3fHKr2lAE3T4HNU0YhMO
KRvS1VVpG9pKdrJqOhAK1dRywAnV3nCgqlc1Un/NJxicD5ouYLoImjYheBKsbWKtRJDl6oCrt9W1D34vf8UDT32CyclzxlMYk5eM
mYlJl71ARowi2t3dcHLSkJLSOjx8Zk4xG9bzDetmw0B+UtKcfaDMnrRkzywL9AfkB4fyBEtLt7au8Jrd0bH6dn/VD/Sv2zZseP9g
HjPx/NqZbYa5s4TGP8ardrsRq9aualFW9hYMThcW3j8+Ap9U8IL3F+bxE577zkfEMItLRqSQ8s7cSmwqtaEQNovqgtxubl3lSSXQ
2HjrcuHgxdBiwFPfucWCPfHEhB1Su6BWgFrlUSiAQFFyRXI3d6f9JAdoa7t1KXCgMLT44HvIt1A35sfjIojsggU6xuZMFguBzOQK
fVS/015OBbnz5VYrchU9bDZ8VcJWIVKGa/x+iIZlgzIqWGRJINnu7fVE9Z6CmQIgfV5j1SD9sIdNykMFdCH1NX45UuWywSSkJi2q
VJBsmUpNpRme65mEqu9qHA5MHjKWGQh36ZZ1VMAf42NMPjCghjrJqDLidMtU7C3O8DY1paXhcnfJcYfJJcZ4BFNdugQb+KOjmGu4
uMiD+sY4lIehm7Wstax979vr1dlZUXfhye0bcHKLV+DmpvUKKChovQcWFo5pYq6vjyuAiqLExDx37/ejv3B/ZIQOqLd30weHI7pJ
euuIXuogl19WzsApd2bTSD8454wIh+e2t7ER3khTl0H9NErk80f9y/DzX4g83nhl4v7Gs6Ww1djWrbD+4eRkTloDHX5xcW4KGFuM
ebqCdMaKCN5078oAZDJvxynEMrElDktcbKlFeXnOdIMSyvzpXCUUW4p56t4jhdsDd3OLewCGekOHEMJ6g10I++CgvRZ9fWvDnEZw
8oc5VWBXsRdJ5o7YKg1UzS2qKTDvmMEpBImPpLyxvCzkCWLVe42QVEvq6miWJT3Urqk9B2Zoh7TcJXCJyUguLV1NRuAw0JZFExiY
bRqb1Y/pm3Z2IhH97u6FKWI66OpyuUxJE+9JrkxiKJTZzvpghdrPWZ3nJZ3L+TWXrcXZuR3LDcCPDnwA3/ntCdZcFgITr9EosbV4
D7i4mCFmzwwM4CEv93CnAcx95g6d+z6z3QiX6+m5EG9EAQQjI2oB1HV16i74T/wVXVTgf/+aJtkfvpuGyqAaYoG1nqCuWpfZR/Kt
a2mB0qvMyoJIpKw4wIHoeiW0glDBcIhEqKAklYvU9ZLUbaRUp2RSDNhK4YvB3+rm95AgdXf2oNM32LtKrd9b2yShGFA7VwS2nS0r
gizClj0iGAle0V33Bz1WePpPPeN4aRwsT0+nfjluomMMj2Ukw73klt5ASqTQcV+2q4XNVsb5BMdWyUkUVJYzpsCYOmbQDG2OZTjJ
D49Gk5D0h/oc/S4FjRz9QiJoLMyuYU1TP39mLjXPn8XNpUJh/Pb8XC6UW9oWLYvEGI8XM21UmXhVpkBaYDJtNtDcPFn/9oZ3GoVY
/Xw9+cd8by8lq42Bb7qPHwN0Kx/v1Au4ykrrJp9fSxsBylpjjVgvW88cJred+hyVkx18jj7DpXS9PCMYdMm+IAtmEUOhKt8IfMRG
pB+nZw6fQZ2v3rTAsqzOtdCZ5TYVJ85sUg99doLSbGlhIdmRdG4OR4yH+7Y2mPJNXfTjexLU9eiowO/XRUoQ8XcSPfseVR5UeR7V
DY5WV1ui1Aot0RQBUiovUyYgrBQaJ2DsFxoX6OQ6E6eluG1wINAeaJjFbHtgZnyQ3GdmjCZDfJmhAXOJ6Z6Gu5/pptY/PNw1U+7a
tp3ARtxD6V5pBRWEK8JjQzQf4YwncFO5r9Nkb9w+0k5tn5UD60XcekJTf117inLewRb/fIufk8Mfqk66Syqi0doh1hh2DIuLNSKR
IbmjI1kUT/Y2e1dWar3N5Y8HpdnPb4VdC0PN7c1AaUZ2GU1DBhJ8/qAbqn8rzAPyGrv2gbv+BeJS/9AFxsena2oofXz1pauoP/te
XqD1aT8rKWRoGZVgJDUy7LBnZl7awVvilZfj4YH3HSMbfo+lKxB5j1TTERQnKOoQnZGOdIgOhBDMCQ5IZeYEtx6MtIzk5mbBEXWs
ueCKOpguMItHmcukiKPHqSTum0SjsXeAwoCxd9CPtpa2oqIsOsBFXQV0fxgsCMpyIPtDsXiTMolELBkgEXyVDKbg8PWwdp70vraV
aLVOJe8g+Q+53KO9Xei5eukupOt6CgDsePyEjaqxqjTnOZwzrc4r8Gf4DRTwuhPkcI6UK1Bynojh9fDkJOlAuOQas4bZtKbz+0Cg
yXS1YQpsmLa2Qt2hHm+Pty407B221dksq9uWVZslf9tsfizJvzk1n/b8HCpqPas57Hkkh6iN/iL+jGIIJK/7RUDGfhXlq8/WsSag
aaxxE6hpjG8inpe3unqCSG2k+oQCYKSaJt48WJgMW4atkI7908ZUgLlczKRhXi4eSMJC6UB2tgyy9BudDDpiHdx17inqqqwEpVfS
V5qbKynPAl5aGm8b06XTvYmGfhglpqa+T0wgkBpYolvOCgjtEHZ1CdtJFvZ8O/AR85GZn9lr+gFT26gpBkGHQB6DnEge3Z1zF4ZE
kpPSjhTJaUoLTeBK5SQqGSvl/XTWbeXXbLK0xU7qrz9kdbPElxDPs8QjcD45uS3gXji5k3i7GP7uLyEJyFWXQE18oYb4uqd2MW7p
XdDP3+pH4H/yr3vhXfM3eDGzNtxsLSiwNj9bQ2Whj7Lx0IHHM649OtB6trRHswbD7IZyTmmYW1fWi0TnDcf1M6Lz8tozXFeNj7ce
5QKt5R+1lHRvFw6JZwm+vzfRTby97dMNDVW1pZNeNRO/ypp3qSAY3GXtgBW8ZdFR3w0YZDAQadaPLy1mWIh1oC6gufmstPUf9IPN
rtaWQkvcgiBbsEYHni1YJAUJXGheoSEywSwoWGciP74+cjACj6f+pRRSj1QYhTAqFW6Q1fQsUot7n1fI5xljkXlE/jA/3nmqP4V+
tV6fBueqU5kG5aNTuQGVqodyulVlXaEAMmtt99Epthf1ocjYOTOTCf4gX5IDyRJfQr2zlDeRREtKHvcEXF0vl6ZntndbDbd7+6EP
De6G6XAmwoPT4RxqkZtuasLU7olkiBpFcyc0gaK5LsjF8hbaR+8TzIplbbo2J12T566nQoWicHg4w6/w2ysy7BV++1QHZ4pz1dUR
CnFKTKOm0GiJqaYmtndytTW9ch6Pb9MGgpuT/lHi1RFxK4JpoDiSSwmveCGXfKV3YXUOWF9fnqMws9yVVUl/VFZ/Jfip/Baaic0E
kzeTtXfQZidrqTGzX1dpbY0yxkpRGmV01eXBlmerS0R+m7kD5lCZ+Z7kp+z2FkK5sJOmv164Q9NfzxlrR/sF55h9DPZlI/ua1OSz
7Roeq8eeAft+goHAUie1YSDH6YXzvcH5gp6evp81JF4/GomaH5q2cVgsmnnqXssHkcsdEA9BzM0R04ZY2/BmwmRtXyxG1nVWWKSn
Nei0aBw+tS9pD0l7vqRHGqgBaTOkkm5pYmEa3C3ApHKwRDUBVUkh0fBkqGilqzNUUHPoDjZSqDk3jM0wBruN+ZDly3arkZkpGxlh
VjFnZg6ZVQLBIa+1iSdo4q3NOmYdv9bSfqU5vkWLosUvluiBlZ7Oqh6emhou2Fmc6H9ZWh8uIA+vGW5tpQ28Y5H8o6wDE6RRXz/6
E+yju8ksX/rDymccPa/nPObAWGNsv6JbMbZHEEn91EWgu/nUNUB2I+troKOWndAyLs+u5OMonj0yu4DgSHCWuuo9GKBM+P4RoPQo
aTY1wkRcplhZZBmFRbBmeUNJfK14qpj8qEs4DyGxG6GN0BDZzkZIr4E+/UK/jJSUooxRuFJcGVGURF2xqUmoYirvJLwDKm83DAMG
7hm49wna0+0PlKu37W4p3Nv77ktUV+8fssfBHj9kr8Cx4iido3NPkKPk0NJgs3GyKMfZsjxieA4OPDOYqd+qO60j9+717cH3h37/
0xgDDH9emFaR47zwXSI3VJBAKDrPzbiu3+rJV/eoa/Or1FXWWquocFBUaBW1DDJbmK/OTecms83ZxtvlVeSusli889zVa9btTN/+
EXJ7trqKuoCZonry8L7TKPn20FBxHDiqSzCvbpxuJS93nO5jumd3F6/XWxFFBIrMCgVZwENFlEM6srpBP/gPTT9N2/348dNUQr/r
hy07DdnXtsphGpnMBM1LZt8XfFNmH6Xeqkk3C27iPdjH7JJ7alX2wgLe1Ie38/PgnnD53+AvcfkkZFMZN0zadjIaGsBz8OSNkB/z
5GsU1J7m1jBnP7w1rMNw8m7ohKXTErukjrUkjC1YTT2g1c6KGmnF3xTRDA00P/pRW9vcrlqHqr1NdUUSNhqjKGEc/fQgUBpIL6eZ
DKRngWFlPGfRQDMKCkD5u+WiiVqkjShJkgh3INyRCPOhLFV2l9NKpEy5Q4psMWWEtGssZwI54rEW596e8+DD6Tp3HZx3uMo0mrLU
/JdUTWGqblA3WLisWxYIFltHWvUC/VlNb2+NvrxyZKQ3XpJzUA5SqntHpQM3schzBPOxhgb6C1ftvXasrIgXxFiIh8fDKPnOGdee
LmoPaFXAxr2jW48hfeSZi3nuZZ0AHoH9kya4SJyaipOi8JISGUpVm6ptUZtfnE8FxZZuCxXk5lJbcZPrknEk2JVIkLLblRpCqEu6
JE0UnHtHR72za2vA7LJFJsPkDv+aD8ZOslCIo7mChNTPFUy5EHJJp0h/Ot98vo5H7/Q09dH+8rbMjEkzn7b0iop2ISnpWXutEUlG
97ob664Lm40K/D5/x8BAUyaZ49W7rlGHNPMtbelpGlGfiAqYtUzcGd0f5ATZcpsc6dn+r2BrerAmc4sKanSN1IWHgYcAohqRwYBo
NdPpJMWselWDp5YPsjHIZpWxWjeDe/1bNFh7/S0/EgUtwzgeLjUU4ri61FmIvLyq1xe8qMea69FMBfVPExNLn0O9D7tVheMlS7QP
lnzQzvHjc+gWiMUKyDOmpwsGgIHR3SnaTkYPaGOvOqAEnNfaOo4+8L546j6oiZRNzs5CKoQqZ0IdYHQwxN8QfzPEwzAOG/Pz8fxs
rK0tgvnInFFEJm3OoIXLExVqaUeYEW5BciORP0E+K5HXgMnsWqtBJ7NzMpPUvSyzRU9C1iI7hEwQJRoMl7ot6AzdOhq32W5rGNbq
ZusV6qubc0w5MJWtm/aQkpuySsP6h6mNqQvFNFapmmJoHIuaZbLnxdM51LtP93ey4c/2X+zB6fTb62B3vhLZ7IoFGit2hYisOitL
1ANWD6tpDk13rIYd6oSGeVsSbC+btkFKupsTgwhwAsETBK8T5G/z22mB/cP+0tLy8/Nyn28+3XXs8qVvuFYUio0J5YpS8R5RvkXi
8cjjo6XN4h0b8f5hf1ra9NvbfH19wXXRNKXbzjKk0Q5Y1pvgTNM87eQzjcXk509r4+QuNWt9QMHRbh8qK4+yOFngdK5zaFtLX+91
wpZua6I80mFrVMPV4QqPI9zqClfD0+rZHcPhmGd19QCWUYviAAriMfgxvvAYQiIZc3n+she+Ut9yNdmRr+Iei6mLmeeZ5BDnddSk
KXVzPJKcuREKZNoRgwOG8nwDzVPp0E6Izm+HClrYLWenFIu4p/ET6Li6eJT0SjcQhTwoN7/D/JigVDrU0wO31L21haUl99nGBl3/
VQ7dOzOPaL+0D9CKf2mXSSBbWZE9kPBsGx9gJNaiZK9kopk2zpcEGYy8pCkkMfqTqBVv+gtVCNwEKPAntwdYyWDtd7NqkZvb3XDb
MGm1Trb52/zWuyp/lenZpBwcVg6alAvDmgXNrGhT1E7sinRFMjKyX7Mjn01NxV1DQ61Zn5R0a7N2SFPydxJTUnVTfAIUFqbT3Cx1
JZ5crazQpoPLtvFxvLS2VW/Vkeq+og4+o491QEaQoEBQkk7nJCjZDEHbqzWfwXymNUewtrZRvbUP17BLvg85cQz+MX92NiUUf/cD
1Dq1lSS7N0Gp9LwgghZpS3tpKVQNqtRmpDarUnOoxSuPlFA6KruV4ExzVkUQrSdon7IX0Lo9ZW/PpatrWCaaKkzMHDCJPRD3iG+D
CE6LR4K0ZmyPBBDgT9wFEI/fLe6Sai4uDzKQdJ80SJl9IelNBv2C/uodQmGC38Ltsm8kJ0+cnmIgeSBz9xDOTCe7D+w+JzsK96N7
Zoaaxu39gjcl5qW4cR0r01BKydt7xp4kr7//sFHRqOjoqPd4FEXRepvHVvQ0ajDY5udHw4bwRWcnlxu2pKVZuHOWmuPjmrn8oVh3
d338tCi/KAlZSZhXYUgVo8mYmOBRZ652+K58dBMN9fQzGjIyOIhzutYF64Kug5SDFCoYrqKeUH3Q0pj5yqujv6fDx2Bge3tkRIuA
dotWLTZnt5PfKeDnpCgUyPkxrFYj+fujlApyhaVCaHJLGHIcyUsST5O1W9nU76HCQkuThT8woLDhzHaufsfZ9/kGmc+j8JmFaVYl
ifWRvNLthvnws+0LbaEKsbjJUpEe3Asi3Va7Rz3+XlwNVBdfejxUIHPK0Dq56SYrT/uSSrGYdi8Ot4RbToJGI04itSIRJJH9Zgo0
a/seSshrsmUHWh1Ty1b4rVNSJhaZyl7lQnhhdsyox6x+TEQj3XeXKOjTHevgurEf2/HiGC8gM7OOc7nIowLDheGi562nDGX6wYcl
eJcG50ZRPqqbi6I8au/vR3v7bUEqTDW33FTk1ew8Ne4YGte+mp67M3fy1h5uyM8/vj5pG//AC/DSRLKPlpb+EaD7eDqRdMd3hoHh
+rwSnJTUl7WX0Z541m6A4S3OMYAzFOeUQzWkogKpVHW/jXvp+D3l3a6uGT5mwuHZxSgsG5bFW9wuWFZvE22YUo6UHn0KaUDPU6+A
EspTrxBC2VyOEDm5ubOeKDwblZ4smEx1qyTcpiMycklbm4Q8uvgxmbYd4i6l1NbXWtQqWw8OEtmpUuuHdqBOG4LLdVRNQ+Ta8org
rdmiHEwBnYZOozG+jmJUkz41VUWitrRZBWfQSRPNZDoTL0mY53Y27Ht79klKWZ1jNtisY+82FBWlp16n4rpv6Y42y6sYUSyOVVRA
LVbr9qEbVOtoPgc7T3ngrnAjHehY4TYfNh86+hysy2xWtoPlXnanpV24JxiMiXV5g5yxHpA3BAoKAo2NZnNhJGM+w1xYsz401N9/
VV1ac0laVEoRE73rm8vEzWLifvHOe+LZe14i6eZNkouMV0weITu7eniBdo6OBK0dVtBgbFnbNODUcXZIA+o4QgaENzfCBzLPipkj
Ms+ZotYeCsVjRIVXcUzxdUvRxkRqVapoESJiLond47UOOkELsT6/pYhbBm7tGFFcKz5uAoslnmtCkBWcW6QbD4ZyEZI+hgbo8LVv
OcjJ13Z2LtEdlMuXIHdlJJ6U9I3ehuHv869RUOxO0Lftiw2S/PimBjGVvJue/kSaW65/gt6YoZ9NvAi4nYWNb2Ofgt1tYzdCua2M
NVLEVcbj2EvabUi8AmhvT0uhFnlJ6wLPxIt2UR/xJKeQyA4k5CUTEyMqmM1ZI4fYM18Urp6tOgud52fndrvzPjPTYXdEAyeBFcdz
4MSwYtjYuLNYDOrXSrUlS11S2VzSfL+x8Vq9UHJ6n15vQL0h9SMVH594s+LJ+v4KPL2zM9movmqiuV+4KtFqMTRyOqGeUM/kpOdQ
mxpSk5PR33gtECDbGotRPo2zM5W4UDZ5yHozkrRJVOBt9jarZ/IYeQwozqXJUiowC8zIHhsuShQMm0xU0EFRlgpYLEx1em94VVW8
R8aJHSd26WoANQHzKh81/AoqOGgbN1lgGe8Q+jDn07F0VNB1Y9w08rJ6KRpn2Xufn7EYWCLVKORXDCYKVgbFsIhXKOlW+nTd1Ap7
Xd2uTaPr9lamJzUpfZFgUdLKDaIwmMjYadsNl3Sb4gYbB5WcSMQPpv9hwDngdOVqcjWJgjM6eElrOzll8K49USCqFSG8s1zrhpuz
LCf99e/vp2w5U0Y1o5PUztN9PVBNzxND89HoLlp2RcXlaNmpI7rr1uXHOFrPzz/cOkyZm7x52fiqrsxn5jMxOzs8SUF0+MbnAzk4
3cfryzsd9cYHb5qH+p+jj9Qe1fdeb1VV5TZzmwR/ta1NCa2y1EeyVUqLIg6i7wJaawt40xLUS0ZpCUi5iHj1HR36gQG6U/PqWDCI
Y2VmphAGIfk5FYhGRFQgG5GhXTJF+TV8EfH7v3/o87geLpbyWoJ0s6ctSUnYEpaQZNeViGi3qSuSkYu0F00FAgjPsPys7x8zudxc
Crlnm3w+HFnqJDUlwrQGoCFtJZXOaaXYScNXVhxIxlUya58RY8QqEkcnPevmJx5TqjUatLZS/MJdl+vWBXdX6DZEBROLJGHJ6Yuc
dAaHCqgVhrpVKtiHnjWfeHhbOwfO11yXRlwaQ3TjnX0TvQqwFSe9phMTp3+wfx6WwWvVPHJy9sb3UPgWH39CYXynqRFNxh1bIxUc
lpfjSFG7sL5gqi08aN0qG36c7Ei8fTo5OaD2aI61El9ezs5oV98qKyGuDhP39g53gMfDykpMlpd3WEZgGRm1UHRpjrUHIbmWgAbm
WqJXQH+xql+E6kLF3gG7S8XewGdBQZOwE8LdUSH99t3ldjup+PIgHZBm8ElHUTZTsAiBtluwBGeXs38D/Q/OJlMnmV2Nia43LW1b
DO+8N2kfSfXeJLr8+sxGA3zvvkYSJ7kv4xUZ8t78CmrY8zwi/5zvyoIri+8iUa2qikcoRccZN2CkDjGMMF4tHBkxNdWbb6aVqCjP
TBNTV3fLBK+Yx1kH5w/V6pxcSlzqIWI4vHDUgs3w5vHpMSXqOeUHlMQGSCekdw0QiaSOWThEOY5n2EptrC+wiC2IvkWrV6pXrNa2
lLH0lD/0+wfusrPdfvf07LTH4w489wQ844HknuSZ8drk+/uZ2raFwc31zPn5th8kPA8PC+MujLtmKAMNzmBTgWVFI+0cfeu6XR0y
91JaUnBR3r9j77eX11wmk2lcRkYjaHeZ1Wa075/SKFHBEZnPlW43Fd2pKS1sdLPzHI5p+3RNPU2GJhYZTcJIkvndgxFPk4Dmvin+
pyBO+nKS6l/y44QKOLWcr+H6IA1LrIIk7DZJmiXFtseWZaO0X0zhO6NYxpUh/9C/pEWhNleprOXkDmdnMxFmVrAoCx5I14zYNtrW
QpgILXZRXtyQnYmQL+IX8akgXSkuE5elpT3JIWeWlHgR8Fqrrfg2nleTJ/8pWNm4OyPfpgK6/uf0KCMqZnQ6n5yQdw4MUI7yWklh
O2ZXJRLwSlcpB618jI3p4dNvvVhgsORcu6/djGPn0BAt7s0NDTDNNQsrqaBKUonX0qrWVtTVTb5N4k2/VfCIAkvO/f2Ueyonp/vj
rba25ffvL5yerim/oCR2U8r6vPr4icD+w9u9y9VECuFwOVZIzCodc1qkp7dcH90e4fKadhT8dfL9g9b6759/A4FfD7TEFzQ9Pm6i
IH+Fglplfpiixlh45+iJEsOdcwPOxQTfF4vfaT72im90B9i6aR4Bc5PZnEUGy4xmIWpsXQqegbXE8j7Du8ryZsOQbYgkXgQY5AeQ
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
lFBOn5XRBU67F4whvjEcXqbJKUh/t+GHLf0UvylckMb/XtO8aiC9r6v7G8qfB5VssNjaXG0o1+jtvQMeC0x9JmzbEh+abY/azXZ4
RjWviWmtJRWuoQKSWbY201KcafH23jJvmVOmf/fR3Oz0A6VOe4kKTSp9iR5ZVED31J50kQRR0WK3vFhuyY9XVICZH9+PIjqQ4k9B
6cAEKRwVDLYhq9XnawOvNemCfKoorbuxkUy/cnh4bm55Iq3+5RVHR/UvcFY6UxMPIRLkyDmJ1+SPnDbHg+MhvuygFBXvm0DRVd/4
28Y7NsbfyinM5H6V44t4C9O1qfSWVjpT2x2YRqauA7pjpq4LRQ0LN++Jb7JvEkn3aWpxERiZOiX9Gzkt3U+8F86oA+oydjqA7Oyd
LnQ2LJw8n0CzpnmmbTuqQQDmqFl2D1ksQWFMOJh4UCtUlECRPEnsrKnpv+gHf40vmYVkli+he9rd/WRREvqMROBOcrfS/a0n6PV2
F6yi0FvY00PuHApaVLCcBy2NEDQLDI0wEGlvKs5PsSOFmHhr3F2gx2HZ4fz2PLgh7jb1QzrXL4U/fcif+Kw8c9MHda+aUhaDoRYP
QMyYIYbDM2dbW1W8Kp61fczazrOKxkR5eXuiPZsts8lz4LE1tXhatNpa18qlK0Eaiuq80cu+//2vfzXPM2aBxcMqYaFk9IjG+OG4
rwIfj9Uf9bjzNdzVA77UFtKa/tSWIm6UG+0tI1e19LKWSLMLztRneCi4SXzcWP1OMtfc8P9kMlRWniQsb09bpH3j7s2VMc2YM2+V
y6GQn/19iPPPG5qS37/ZSWw0/9sjox/5f+FpDfgaLY+XmTkfWCctyjW7y93YlR/+/YMK/qMI3nbA/vrCP//2ZFshtYYpblRpdDxd
MDgfEBlFyF10U/CK1f14uof/9b/E9nlw8UXRfICTzUGKVcKQoKpUtyHYEJR6RSYT8r23FLxidb9IcvxXUyGcFhaertHdDXBI+Cay
JOmki1m1YnGtYCYuNAmRH79uf77efv7lcPzVObQfSvwvgFnKIcpItz4ZyZPd6TY4bV1iQ9e3oVXY1ISV1uX2EYy8FDuKQQWDOxjc
yVB1oCOSMTxMBZvjjRi3pdU0ptUYqq8vDksq62vzJ/MxOVU9mfhI+vJCTmpyWbT8onhRFFGwKlF8C4FK/y/mL2a9P5uJ7InazrlM
zGd65qgNlzyrLLLwH7+X8fuvH78XsfjXPmMRjIN9ilq0XcV3drq74zkPdXgozvm7Dn8/363Snvt8BzNWnlZ2T7D7h3z+KUnvNP+0
PUo9PN1aQcZSXNFiOcZni9MCfDrTjhJ7ToI/f/b0PGKrI/F8PLUjFsV96n2XJBmSoQQxdGzIgyHv1jCK16/b11Hga+aRdGd25kZE
a8ZNLAKH1JGSbgc3hau3Q1/I1QsgKDzPEtC8n2UtYIN9trGAj+EP3Tp06x+6CAZGRko3x7Fd2rb5jveamqR3JI01J5VDo2nWlkOr
CWmNMA6H+oxQD6rJagcG1f2ycIas30pUqawuV6NYJeY1NPByxTxTrym3KWAKKJVNZcEgR8kpK3C7CzjpHk9LqKcgs7V1jMJduvtf
C1It7nOy55qilh3c7oTIC/+6+QgeoOfAPmrHaIF6Tt2V2TWSMHfTNmuXRQW951JcSouOjnDy9+M97v65uaNu++fAnkUNM6+eM05M
GEcabWQ4VPCA8gfRswivUrKQRMGvxJQcHx7jqcyR5aCCJvoj48ZY43jCcKgn/hRQp+RMvv3A+vf1NbBeevyORAGF2JVOtpK9FO+M
5eZS2BEq1njY4Onb9VTwY/AnSr6jg/gqKf16p3BUvycwIM/AXkXKVUpDgGY8KbC5RjGLChIv0H/WSeCVREk8vVOftVxwuHu1uMgz
mPfNWxdbPjFTDF8kjXKINlJNMyGrdrqcyJCQ+ZwNDBSTB3dwT3U6zAyb9zXT05qwuK8NfeE0fhsZTqGqEpWFTlc3Mrrz8yma9xdb
h9DRP6sbQsVwdvbiYoWmdy6jMVTZ3Z0ZODxEam/g6ApzV4wmMDLOiCJRY4jOQdTygyamsuVr8Av7adXVe0t7aZkVFadIPU0pBodz
pSqGirOroqg13sHngk8kBS4qqiUluK8tLHspuy30+agB//orRYDNzbaGxP+g2CWazeeKMBR/qF3X5j4Da8S71/T0/hpK1L/7a04S
r5R+fl7gYAOfwPfbTX2C28T19+kCKmiuq8Nrj4cyPGxB269FWtltPy8A1obuErp//9X9A+YTU/gPhMQCGoDm6Mh/JWzPmHsHO1Vj
ri0KxR9EmUM2JYEkW2aSwJT9YMrCY9ZDaSnw92N0BCV/L8fcBhiqZvIN4OXw8imt5/BWrORQqyukb0mrXUqoR9VdtNKOqhc0OD5e
iLXHI3p9qzQekRKH8yhFXw8NXYsHrmcnLJYB4+yE0TJvTO5L9veVJ3vL/d5WT1XV/0ZGKgpDzZto3tipxbZnYzsxd/9ZjfTv5Vv/
oTaTu/6B67fcVQdRmmiqDhVposJQNUymCWEthMQtEpv/euiP5eerDFA9vajoj3pqZGrAfG1kTmJ0cjQ8X01XF84dBJfDzd3CxQW3
pgbqS7XyEMpDtbKezmlVVw8du1y3RNGi/PtrCM4h59cg7qadd9S8gQBk+Pf833s6sz9kFbGWaXxvWJGB24EbX8Zs1hVm2vLWHzCd
mreOxHMAf0LaEjw97XoDirpKqGCsJPF2e8yXcUZh5aTtjG75ONXxCcfxs+MXfv2VIv0FKZEaKBbrF4AxzuiMo3OcUbpQ+mH5YVkg
tf3bojdD/3e2PvHFYra7mBJDlKhQRO0tsCva7XEUFLSvvXv78CNBW6atl9fLy7Tt8w5253b308u02t299LJkbbK4slu8mGBDw8r/
B9iZphU=
```

VERDICT: HOLDS WITH CORRECTIONS. The strong edge 219/500 = 0.438 survives for bare 4D SU(2) Wilson at every beta in (0, 219/500]: block criterion, block gap >= 200/(87|A|), Langevin gap > 2^-1155/87 and clustering at rate 2/5001 on every 4D torus with all periods >= 10 and any fixed centre signs; seed, mass gap and purity >= 457/625 on untwisted boxes only (given the CITED SH/S/Purity.lean chain). The note's 39-orbit table is not checkable as written, but my independent exact certificate gives alpha_2L(Q_8x8) <= 985317897803/10^12 = 0.985318 < alpha_0, so every stated constant holds; corrections: S^1 ratio typo, group order 64, opposite-link case, K7 wording, stale headline (only 0.00019 above row 1843's 88/201, below row 1854's 0.50212; the gain is scope), U(1)/5D twins not checkable.
