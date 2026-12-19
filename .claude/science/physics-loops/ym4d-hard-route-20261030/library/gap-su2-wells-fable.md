lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-11-29T14:37Z

# gap-su2-wells-fable (row 1794): the SU(2) second wells with the exterior integrated

Started 2026-11-29T02:37Z (date -u). Pinned commit b03a03265. Worker: Claude Fable 5.2, high, Mac mini.
Research-stage working state. Nothing here is a public claim.

Status of this file: complete at 2026-11-29T03:19Z (date -u). Author only; checked by no one; no Lean. Sections were appended step by step and proofread once; the last section 'Ladder update' and the RESULT line are the verdict.

## 0. Reading log

Read in full (from 02:37Z; this log was written before 03:02Z, both by date -u): the brief (FINISH row 1794); GOAL.md; FINISH.md header, 'How we work', 'Working efficiently', 'Rules'; ladders/SU2.md and ladders/README.md; gap-purity-crux-card.md; check 1785 (gap-purity-directions-check-opus.md); row 1753 (gap-cont-wellsearch-fable.md, Theorems RING and WELL, Corollaries W1-W3, items R1-R6); row 1783 sections 1, 3, 7, 8 (gap-o1step-neon.md, Lemma CHIM-DISJOINT, Theorem CHIMNEY-WELL, repairs 7.3); row 1779 (gap-purity-direction2-astra62.md, the S1 lemma (4), identities (2), (5), (6), (7)).

Facts taken from them (CITED, not re-proved here):
- WELL (row 1753, Lean row 1763): L_c = 2 coarse-plaquette block, 12 fine links, coarse holonomy -1, tuned boundary staples of norm < 0.33 b (cap 5 b). Strict non-global local maximum of the frozen-exterior block action F. Barrier found: about 0.05 b at most (floats).
- CHIMNEY-WELL (row 1783, check 1786): 12-link 1 x 1 x 2 chimney inside one L_c = 4 cell, flat coarse field, frozen bottom ring H^bot = (1,1,1,-1), so one frozen fine plaquette has holonomy -1. Certificate staples: |f_A|, |f_B| < 1.81 b (cap 4 b), |f_M| < 0.032 b (cap 3 b).
- Both are statements about the conditional law of 12 links with ALL other links frozen. Depth scales with beta (Corollary W3). Open on file: p_plaq (CT4f), delta_max (CT4h), larger blocks (R5).
- The purity budget: D_K = 2 log Z_0(u) - log Z_0(2u) <= h = log(625/457) (row 1779, CITED from the crux card).

Prior work found in the lane before deriving anything (grep of library/open-core.md and the FINISH rows; the main-branch and PR search of row 1779, section 'Repo search', is CITED and not repeated):
- "Bad regions must be integrated, not frozen": Lemma GRIF and rung LV5e of row 1746 (library/gap-largen-lv5-fable.md 4.3). This is the frame of the present row. It is on file. It is not claimed here.
- "At fixed (beta, a) the frozen block gap is positive uniformly in the exterior, p >= p_0 exp(-osc F)": check 1757, line 98. On file.
- "An integrated probability bound must also account for the normalization ... Estimating the probability of the exceptional backgrounds is a separate task": check 1757, line 100. This is the open task that this row takes.
- Centre twist identities E exp(Gamma_k) = 1 and the SU(2) tail P(c(U_p) <= -t) <= exp(-2 beta_W t): row 1734 (library/gap-largen-vort-fable.md, Lemma V1, Theorem V2, Corollary V2c), checked by row 1742. Used below as CITED.
- No hit in open-core.md or FINISH.md for: superlevel sets, communication height or barrier bound, CT4h, delta_max, a contraction or uniqueness lemma for regular fine configurations, Dobrushin-Pecherski. CT4g has one FINISH hit (row 1783, refuted in its coarse reading by CHIMNEY-WELL, corrected by check 1786).

## 1. Verdict first

Convention: Wilson weight exp(beta sum_p c(U_p)), c = (1/2) Tr, beta = beta_W = 4y. Unit quaternions. Even periodic torus where a chessboard estimate is used.

| Item | Statement | Label | Section |
|---|---|---|---|
| Frame | A frozen-exterior second well matters to a method only through (i) a block constant taken as a supremum over exteriors, or (ii) the weight of a marked class that is integrated with its surroundings. With the exterior integrated only (ii) is left | CITED (row 1746 GRIF, LV5e; check 1757) | 2 |
| Lemma SUP | For a continuous function on a compact space: "every local maximum is global and the maximiser set is connected" is the same as "every superlevel set is connected" | PROVED | 3 |
| Theorem B (barrier) | L_c = 2 coarse-plaquette block of row 1753, SU(2), every V, a > 0, b > 0, every exterior: any two configurations are joined inside {F >= min - osc G}, G = the boundary-staple term. So every well has escape barrier at most 2 sum over the eight boundary links of abs(f_l). On the class C_x = 1 of rung S1: at most 10 b. Certified WELL: at most 5.3 b. U(1) twin: false (barrier 0.828 min(a, b) at zero staples). Same in 3D, 4D, 5D | PROVED (given Theorem RING, checked 1757) | 3 |
| Lemma REG (regular side, fine level) | Any block, frozen exterior: two different local maxima U, U' cannot both be regular. For the chimney: some link has sum over its six plaquettes of c at most 27/5 at U or at U'. For the L_c = 2 block see 4.3 | PROVED | 4 |
| Theorem TW (weight, exterior integrated) | Centre-frustration marks have exact bounds with no entropy constant, for every beta > 0 and every even torus: P(c(U_p) <= -1 + delta) <= exp(-2 beta (1 - delta)); n plaquettes of one orientation: the n-th power; any n plaquettes: power n/6; one link, every exterior: P(sum of its six c <= -t given the rest) <= exp(-2 beta t) | CITED (row 1734, check 1742) plus PROVED corollaries | 5 |
| Lemma KER | Coarse frustration under any fine law and the kernel of (6.3): P(c(V_P) <= -1 + delta) <= (a e^a / (2 I_1(a))) cap(delta), a = 4 alpha y | PROVED | 5.4 |
| (a) of the brief | PROVED for the classes marked by centre frustration (they contain both certified wells). Size: payable in the activity form of rung S2 (at most 1/8 per plaquette for delta_0 <= 1 - 1.04/beta); NOT payable as an absolute charge on log(625/457) at beta <= 8. For "any second well": NOT PROVED; the staple-cancellation part needs a lower bound on order at beta in [2, 8] (lemma (ORD-S), open, four attacks failed) | mixed | 6, 7 |
| (b) of the brief | NOT PROVED. The naive reading is false: the set of exteriors with a frozen second well is open and has positive Wilson weight per cell at every finite beta (finite energy; Lemma GRIF). What integration removes is the supremum, not the set | PROVED negative for the naive reading (given W2 of row 1753) | 2 |
| (c) of the brief | NOT PROVED. Evidence against it, at beta = 0 only: the eight staple sums are independent and P(all <= rho) <= (rho^4/pi^2)^8 (Lemma H5). At the certified cap rho = 0.33 this is below 4.4 x 10^-24 and the budget pays it at v = 8 with a factor 10^8 to spare. At S1's threshold 5/8 the proved bound 3.3 x 10^-15 gives a charge 0.058, above h/8; the float value gives 8 x 10^-4 | PROVED at beta = 0 (rho = 0.33); GUESSED at rho = 5/8 | 6.3 |
| Proposition CUBE | A rough unit hypercube: P(sum of its 24 c <= x) <= exp(beta x/4 - f_low(beta)), f_low a closed form (24.1 at beta = 8, 4.6 at beta = 4, 0 at beta <= 2). Does not cover a well | PROVED given the chessboard estimate on closed hypercubes (CITED) | 6.4 |
| Proposition CB-S, Lemma (ORD-S) | Staple class: P(all eight boundary staple sums <= rho) <= exp((8 rho/5) tau - 8 I(tau)), I the free-energy gain of one orientation. A bound below 1 needs (ORD-S): the mean plaquette of a one-orientation-lowered model above 1/8 on an interval | CB-S PROVED (conditional on the family chessboard, CITED); (ORD-S) OPEN | 7 |
| Twins | Theorem B reads the group (fails for U(1)). REG, TW, KER hold verbatim for U(1). Nothing here reads the dimension | PROVED | 8 |

## 2. Frame: what "exterior integrated" leaves (CITED, with one PROVED remark)

Notation. B is a finite set of free links (the block). xi is the state of all other links. F_xi(U) is the log of the conditional Wilson density of U on B given xi, in units of b = beta: F_xi(U) = sum over plaquettes p that meet B of c(U_p). W is the set of exteriors xi for which F_xi has a strict local maximum that is not global (a frozen second well).

1. A second well is a statement with two quantifiers: there is xi, and for that xi there are two maxima. A method meets it only if it uses a block constant as a supremum over xi (row 1753 Corollary W3, sup-form (G-k)). CITED.
2. Remark POS (the naive form of (b) is false). PROVED given Corollary W2 of row 1753 (checked 1757, line 72). W contains a nonempty open set O of states of a finite set R of exterior links. For every beta and every state of the links outside R, the conditional Wilson density of the links of R against Haar is at least exp(-2 beta n_R), where n_R is the number of plaquettes that meet R. So P(xi restricted to R lies in O) >= Haar(O) exp(-2 beta n_R) > 0, uniformly in the volume, and disjoint translates are bounded below in the same way given the rest. This is Lemma GRIF of row 1746 for the fine law. So integration does not remove W. Wells occur with a positive density per cell at every finite beta.
3. So with the exterior integrated the wells enter only as (ii): the Wilson weight of a marked class that contains them, when that class is integrated together with its surroundings (the large-field step; LV5e). The three payment forms used below:
   - (P-act) activity form of rung S2: the marked class has weight at most (1/8) exp(-kappa_bad n) per cluster of n marked plaquettes (class B of row 1781, (6.4)).
   - (P-abs) absolute form of rung S1: a mark B_x in [0, 1] with E B_x <= eps at both periods costs at most abs(H) <= 2 N (s/(1 - s)) eps in (5) of row 1779 (from its bound (6); both means lie in [0, eps], so their difference is at most eps). N is the number of cells of the box where the charge is taken. In (5) the charge is H(2v), on the doubled box: N = (2m)^3 (2v) = 16 V, V = m^3 v. With s = 1/2: abs(H(2v)) <= 32 V eps.
   - (P-sgn) signed form: the difference of the mark's mean between the periods v and 2v. Nothing in this row bounds it.

## 3. Theorem B: the barrier of every L_c = 2 well is bounded by its boundary staples

### 3.1 Lemma SUP. PROVED

Let X be a compact Hausdorff space and E: X -> R continuous. Call x a local maximum if E <= E(x) on a neighbourhood of x (not strict). Suppose (i) every local maximum is a global maximum, and (ii) the set M of global maximisers is connected. Then for every real c the set S_c = {E >= c} is connected.

Proof. Let c <= max E; S_c is compact and contains M. M is connected, so M lies in one component K_0 of S_c. Suppose S_c has a second component K. In a compact Hausdorff space components are quasi-components. So K is the intersection of the sets that are open and closed in S_c and contain K. K_0 is compact and disjoint from K. So finitely many of these sets have an intersection C that misses K_0. C is open and closed in S_c, contains K, and misses M. C is compact, so E has a maximiser x on C. Let y be near x with E(y) > E(x). Then E(y) > c, so y is in S_c; C is open in S_c, so y is in C for y near enough. This contradicts the choice of x. So x is a local maximum of E on X. By (i) x is in M. But C misses M. Contradiction. QED

The converse holds too (a strict superlevel component around a non-global local maximum would be a second component). It is not used.

Lemma SUM. PROVED. If g on X and h on Y satisfy the conclusion of Lemma SUP, so does g(x) + h(y) on X x Y. Proof. Let (x, y) be in S_c. The set {g >= g(x)} x {y} is connected, lies in S_c, and contains (x^, y) for every maximiser x^ of g. The set {x^} x {h >= h(y)} is connected, lies in S_c, and contains (x^, y^) for every maximiser y^ of h. M_g x M_h is connected and lies in S_c. So S_c is a union of connected sets that are chained to the connected set M_g x M_h. QED

### 3.2 Statement and proof

Block and notation of row 1753, section 1: F = b sum_i Re P_i + a sum_i Re(conj(V_i) A_i B_i) + sum over the 12 links of <f_l, U_l>. Put F = F_0 + G with G(U) = sum_i ( <f_(A_i), A_i> + <f_(B_i), B_i> ) (the staples of the eight boundary links) and F_0 the rest (ring terms and spoke staples). Put g = sum_i ( abs(f_(A_i)) + abs(f_(B_i)) ). Then osc G = max G - min G <= 2 g.

**Theorem B. PROVED (given Theorem RING of row 1753, checked by row 1757).** SU(2), a > 0, b > 0, every coarse field V (centre frustration included), every exterior. For any two configurations u, v of the 12 links there is a connected set that contains u and v and on which F >= min(F(u), F(v)) - osc G >= min(F(u), F(v)) - 2 g. In particular, if U* is a local maximum of F that is not global, there is a connected set from U* to a global maximiser on which F >= F(U*) - 2 g. The escape barrier of every well is at most 2 g.

Proof. In the variables (Y, X, S) of Lemma RED, F_0 = E_ring(Y, X) + sum_i <f_(S_i), S_i>. E_ring is the twisted ring of eight O(4) spins with couplings a, b > 0. By Theorem RING (i), (ii) it satisfies the hypotheses of Lemma SUP (the proof of RING (i) uses only the non-strict local maximum property: Step 1 needs points with larger E arbitrarily near, Step 3 needs E(s(e)) <= E(s) for small e). A linear function on S^3 has caps as superlevel sets. By Lemmas SUP and SUM every superlevel set of F_0 is connected. Let w in {u, v} have the smaller value of F_0, and S = {F_0 >= F_0(w)}. S is connected and contains u and v. On S, F >= F_0(w) + min G = F(w) - G(w) + min G >= min(F(u), F(v)) - osc G. QED

Corollaries. PROVED.
- B1 (zero boundary staples). g = 0 gives Corollary PLAQ of row 1753 in the stronger form: all superlevel sets of F are connected.
- B2 (the class of rung S1). On C_x = 1 of row 1779 each of the eight boundary staple sums has norm at most (5/8) b in d = 4. So g <= 5 b and every well of the block has barrier at most 10 b, for every V, every stiffness and every spoke staple.
- B3 (the certified WELL). abs(f_l) < 0.33 b on the boundary (Lean, row 1763, staple_cap). So its barrier is below 5.28 b. The float value on file is about 0.002 b to 0.05 b, so the bound is far from sharp.
- B4 (one retained staple per coarse edge). By Corollary PLAQ+ of row 1753 and Lemma LEAF, F_0 may keep, for each i, one of f_(A_i), f_(B_i), if at most one i keeps a boundary staple together with a spoke staple f_(S_i) != 0. Then g is the sum of the dropped staples only. (Lemma LEAF preserves the hypotheses of Lemma SUP: it gives a homeomorphism of local and of global maximisers. PROVED by that line.)

What Theorem B does not give. It bounds a barrier, not a Poincare constant, and not a weight. At order-one coupling a typical exterior has staples of norm 2 b to 5 b, so 2 g is of order 50 b and says nothing there. The theorem controls the wells of the nearly-cancelling class (the class where the certified wells live). It is the first upper bound on file for delta_max of rung CT4h, restricted to that class.

U(1) twin: FALSE. At flux pi and g = 0 the U(1) block has two wells with barrier at least 0.828 min(a, b) (row 1753, section 6, checked 1757). So Theorem B reads the group. The line that reads it is Step 3 of Theorem RING (the second invariant plane). 5D SU(2), and 3D: the block, Lemma SUP and the proof do not see the dimension; only the caps of g change (cap 2(2d - 3) b per coarse edge). Theorem B holds verbatim. It does not read the dimension.

### 3.3 The chimney: exact reduction at zero staples, and the missing one-well theorem

Theorem B needs a one-well theorem at zero staples. For the chimney of row 1783 none is on file. This subsection proves the value of the maximum and states what is missing. Written at 03:18Z (date -u).

**Lemma CHIM-RED. PROVED.** Chimney, f = 0, every H^bot, H^top in SU(2)^4. Let theta_B, theta_T in [0, pi] be the angles of the ring holonomies prod_i H^bot_i and prod_i H^top_i (c = cos theta). Then

  max F_chim = max over phi in [0, pi] of E(phi),   E(phi) = cos phi + 4 cos( abs(phi - theta_B)/4 ) + 4 cos( abs(phi - theta_T)/4 ).

For theta_B = pi, theta_T = 0 this is the function E of row 1783, Step 1.

Proof. (1) Put M~_i = A_i M_i conj(A_(i+1)), C_i = A_i B_i, D_i = C_i H^top_i conj(C_(i+1)), Q = M~_0 M~_1 M~_2 M~_3. Then F_chim = sum_i <M~_i, H^bot_i> + sum_i <M~_i, D_i> + c(Q); the A_i drop out (they are the gauge directions at the four middle vertices). Check: Re(B_i H^top_i conj(B_(i+1)) conj(M_i)) = Re(C_i H^top_i conj(C_(i+1)) conj(M~_i)) with B_i = conj(A_i) C_i. (2) Put P_i = M~_i conj(H^bot_i) and R_i = M~_i conj(D_i); these are the eight side-face holonomies, c(P_i) and c(R_i) are the side terms. Q = P_0 H_0 P_1 H_1 P_2 H_2 P_3 H_3 = P'_0 P'_1 P'_2 P'_3 B_0, with B_0 = prod H^bot_i and each P'_i a conjugate of P_i. The angle theta(g) is the distance from 1 in a bi-invariant metric, so it is subadditive and conjugation invariant: sum_i theta(P_i) >= theta(Q conj(B_0)) >= abs(theta_Q - theta_B). In the same way Q = R'_0 R'_1 R'_2 R'_3 (C_0 T_0 conj(C_0)), T_0 = prod H^top_i (the D_i telescope), so sum_i theta(R_i) >= abs(theta_Q - theta_T). (3) Tangent bound: for x_1 in [0, pi/4] and x in [0, pi], cos x <= cos x_1 - sin(x_1)(x - x_1). (On [0, pi/2] by concavity. On [pi/2, pi] the difference of the two sides has derivative sin x - sin x_1, so its minimum is at x = pi/2 or x = pi; at pi it is 1 + cos x_1 - (pi - x_1) sin x_1, which decreases in x_1 and is 1 + (sqrt 2/2)(1 - 3 pi/4) > 0.04 at x_1 = pi/4; at pi/2 it is cos x_1 - (pi/2 - x_1) sin x_1 >= 0.15.) Sum over four angles with sum at least Delta in [0, pi], x_1 = Delta/4: sum cos theta_i <= 4 cos(Delta/4). (4) So F_chim <= E(theta_Q). (5) The value is attained: take n with B_0 = exp(theta_B n), P'_i = exp(((phi - theta_B)/4) n), which fixes the M~_i and gives Q = exp(phi n); take C_0 with C_0 T_0 conj(C_0) = exp(theta_T n), choose the R_i so that their conjugates in the product are exp(((phi - theta_T)/4) n), and solve C_(i+1) = conj(D_i) C_i H^top_i for i = 0, 1, 2; the fourth relation holds because prod D_i = exp(theta_T n). QED

**(CHIM-1W), OPEN (GUESSED true).** For every H^bot, H^top the function F_chim at f = 0 has connected superlevel sets. With Lemma SUP this would give Theorem B for the chimney: every chimney well has barrier at most 2 sum over the 12 links of abs(f_l).
Evidence (floats, guide only, chim_E.py): E has one local maximum on [0, pi] for all 7381 pairs (theta_B, theta_T) on a grid of step pi/120. Route to a proof, not carried out: (i) a fibre lemma (if every fibre function and the fibrewise maximum have connected superlevel sets, so has the function; the graph of an upper hemicontinuous argmax with connected values over a connected base is connected); (ii) Theorem RING for a ring of four unit couplings with a general SO(4) twist (left multiplication by Q, right by the top holonomy): the two invariant planes carry different angles, and a non-optimal winding sector in one plane has value at most 4 cos(pi/4), which the other plane always reaches, so Step 3 of RING still removes it; (iii) the same for the chain with fixed ends (bottom faces); (iv) unimodality of E for all theta_B, theta_T. Each step is of the size of Theorem RING. What failed here: nothing was refuted; the proof was not written.

U(1) twin: steps (1) to (4) use only a bi-invariant distance and hold on the circle with signed holonomies (the closed formula with abs was not rechecked there). (CHIM-1W) is false for U(1): two wells with barrier above (17/100) b at theta_B = pi, theta_T = 0 (row 1783, 3.4; check 1786). So (CHIM-1W), like Theorem RING, would read the group. 5D: same block, same lemma.

Without (CHIM-1W) only the trivial bound holds for the chimney: barrier at most the oscillation of the nine internal plaquettes, 18 b.

Status at 03:03Z (date -u): sections 1 to 3 written. Next: Lemma REG, Theorem TW, Lemma KER.

## 4. Lemma REG: two wells of one exterior cannot both be regular (fine level)

Check 1785 ends: "Neon's regular side ... is not shown to be one-well." Check 1786 moves the question to fine plaquettes. This section gives the statement that holds, in the form that a large-field step can use: it is about configurations (interior and exterior together), not about exteriors alone.

### 4.1 Statement

Setting. B is a finite set of free links with values in S^3 (unit quaternions). The function is

  Phi(U) = sum over terms T of J_T Re(w_T(U)) + sum_(l in B) <f_l, U_l>,   J_T > 0,

where each w_T is a product of link variables and frozen unit quaternions, and each free link occurs in w_T at most once (as U_l or its conjugate). Wilson plaquettes and the block term a Re(conj(V) A B) are of this form. For l in B write Phi = <U_l, h_l(U)> + (terms without U_l). Then h_l = f_l + sum_(T contains l) J_T s_(T,l)(U) with unit quaternions s_(T,l) that do not depend on U_l. Put N_(l l') = sum of J_T over the terms that contain both l and l' (l != l'), and m_l(U) = abs(h_l(U)).

**Lemma REG. PROVED.** Let U != U' be two local maxima of Phi (not strict is allowed) with h_l(U) != 0 and h_l(U') != 0 for all l. Let w be any vector of positive weights on B. Then there is a link l in B with

  min( m_l(U), m_l(U') ) <= ( sum_(l') N_(l l') w_(l') ) / w_l.

At a local maximum m_l(U) = <U_l, h_l(U)>. For a Wilson block with no linear term this is b times X_l(U), the sum of c(U_p) over the plaquettes at l (all 2(d - 1) of them, frozen neighbours included).

Proof. (1) At a local maximum each U_l is a local maximum of the linear function <., h_l> on S^3, and h_l != 0, so U_l = h_l/abs(h_l). (2) For nonzero x, y in R^4: abs(x/abs(x) - y/abs(y))^2 = 2 - 2 x.y/(abs(x) abs(y)) and abs(x - y)^2 >= 2 abs(x) abs(y) - 2 x.y, so abs(x/abs(x) - y/abs(y)) <= abs(x - y)/sqrt(abs(x) abs(y)) <= abs(x - y)/min(abs(x), abs(y)). (3) The quaternion norm is multiplicative, so by a telescoping sum abs(s_(T,l)(U) - s_(T,l)(U')) <= sum over the other free links l' of T of abs(U_(l') - U'_(l')). (4) So abs(U_l - U'_l) <= (1/min(m_l(U), m_l(U'))) sum_(l') N_(l l') abs(U_(l') - U'_(l')). Let l maximise abs(U_l - U'_l)/w_l, with value D > 0. Then D w_l <= D (sum_(l') N_(l l') w_(l'))/min(m_l(U), m_l(U')). QED

Remark (zero fields). If h_l(U) = 0 at a local maximum then m_l(U) = 0 and the conclusion holds at that link for every w. So the hypothesis h != 0 can be dropped.

### 4.2 The chimney of row 1783 (d = 4, b = 1)

Pairs that share a plaquette: A_i with A_(i+1), A_(i-1), M_i, M_(i-1) (one plaquette each); the same for B_i; M_i with A_i, A_(i+1), B_i, B_(i+1), and with the three other M (the middle face). With weights 1 on A, B and 5/3 on M the right side of REG is 2 + 2(5/3) = 16/3 on A and B, and (4 + 3(5/3))/(5/3) = 27/5 on M.

**Corollary REG-chim. PROVED.** For every exterior of the chimney: if U != U' are two local maxima of the frozen-exterior action, then at U or at U' some chimney link l has X_l <= 27/5, that is, its six plaquettes have total deficit sum_(p at l) (1 - c(U_p)) >= 3/5. The set R = {X_l > 27/5 for all 12 links} holds at most one local maximum. (The optimal weight (1 + sqrt 33)/4 gives 5.372 in place of 5.4.)

Consistency. At the certified second well the fields are c_l between 1.66 and 3.78 (row 1783, 3.3), far below 27/5. At the U(1) wells of row 1783, 3.4 the side faces sit near angle pi/4.

### 4.3 The L_c = 2 block of row 1753 (d = 4)

Shared terms: A_i with S_(i-1), B_(i-1), S_i (through P_(i-1), weight b) and with B_i (block term, weight a); B_i with S_i, A_(i+1), S_(i+1) (weight b) and A_i (weight a); S_i with B_i, A_(i+1), S_(i+1), S_(i-1), B_(i-1), A_i (weight b). With weights 1 on A, B and 2 on S:

**Corollary REG-plaq. PROVED.** If the L_c = 2 block has two different local maxima, then at one of them some boundary link has field abs(h_l) <= 5 b + a (the largest possible value is 6 b + a) or some spoke has abs(h_l) <= 4 b (largest possible 6 b). (Certified WELL: fields 1.84 to 2.02 at a = b = 1.)

### 4.4 What REG gives and what it does not

- It answers the regular-side question at the fine level in the only form that holds for every exterior: a second well always comes with a rough link, at the well or at its partner. So if a large-field step integrates every configuration that has a link with deficit sum at least 3/5 near the block, the remaining regular part of the frozen law has one local maximum. PROVED.
- It is a uniqueness statement for maxima. It is not a lower bound on a Poincare constant of the regular part.
- It is empty at order-one coupling. ARGUED: the regular set needs deficit sums below 3/5 at all 12 links; the one-loop mean of the deficit sum of one link is 6 x 3/(4 beta), which is 0.56 at beta = 8 and 2.25 at beta = 2 (standard weak-coupling formula, from memory, not verified here). So at beta in [2, 8] the regular set of REG is not typical. REG is a weak-coupling lemma (the regime of AN-WSTEP), not an order-one lemma.
- Twins. The proof uses only the unit sphere and multiplicativity of the norm. It holds verbatim for U(1) (unit circle) with the same constants, and in every dimension. It reads neither the group nor the dimension.

## 5. Theorem TW: exact weight bounds for centre frustration with the exterior integrated

### 5.1 Statements

Wilson SU(2), weight exp(beta sum_p c(U_p)), any d >= 2.

**TW1 (one sheet, every exterior). CITED: row 1734 Lemma V1 (PROVED there; checked 1742). Proof repeated, two lines.** Let R be a finite set of free links, k a function from R to {0, 1}, and S(k) the set of plaquettes that contain an odd number of links with k = 1. Given any state of the links outside R,

  E[ exp( -2 beta sum_(p in S(k)) c(U_p) ) | exterior ] = 1.

Proof. U_l -> (-1)^(k_l) U_l preserves Haar measure on R and maps U_p to -U_p exactly for p in S(k). So the integral of exp(beta sum c) exp(-2 beta sum_(S(k)) c) equals the partition function. QED. With R one link: for every exterior, P( sum over the 2(d - 1) plaquettes at l of c(U_p) <= -t | exterior ) <= exp(-2 beta t).

**TW2 (one plaquette, torus). CITED: row 1734 Theorem V2 and Corollary V2c, checked 1742 (chessboard estimate on the mixed unit board CITED there from CA-II 8.7 of Sussman and Alpoge, with Claude and Codex as authors of their text; Froehlich, Israel, Lieb, Simon 1978; Osterwalder, Seiler 1978).** On the periodic torus with even sides, for every plaquette p and every beta > 0: E exp(-2 beta c(U_p)) <= 1.

**TW3 (corollaries). PROVED given TW2; item (b) also needs the family form of the same chessboard estimate (the form of Lemma CB in library/gap-s1-opus.md 3.2, there for another board; for the mixed unit board I did not re-read CA-II 8.7, so (b) and (c) are labelled CITED-conditional).**
(a) For 0 <= tau <= 2 beta: E exp(-tau c(U_p)) <= (E exp(-2 beta c(U_p)))^(tau/(2 beta)) <= 1 (Jensen). So P(c(U_p) <= -t) <= exp(-2 beta t) for 0 <= t <= 1, and

  P( c(U_p) <= -1 + delta ) <= exp( -2 beta (1 - delta) ).

(b) For a set S of plaquettes of one orientation: E prod_(p in S) exp(-2 beta c(U_p)) <= 1 (family f_t = exp(-2 beta c) on the tiles of S, f_t = 1 elsewhere; each norm is at most 1 by TW2's proof). So P(c(U_p) <= -1 + delta for all p in S) <= exp(-2 beta (1 - delta) abs(S)).
(c) For any set S, with m(S) <= d(d - 1)/2 the number of orientations in S (Hoelder over orientations): E exp( -(2 beta/m(S)) sum_(p in S) c(U_p) ) <= 1 and P(c(U_p) <= -1 + delta for all p in S) <= exp(-2 beta (1 - delta) abs(S)/m(S)).

### 5.2 The certified wells lie in these classes

- CHIMNEY-WELL (row 1783; check 1786): the frozen bottom plaquette p_0 has U_(p_0) = -1 exactly. Define the marked class N_delta = {c(U_(p_0)) <= -1 + delta}. It contains the certified exterior for every delta > 0. By TW3 (a), P(N_delta) <= exp(-2 beta (1 - delta)) for every beta and every even torus. This is a bound on the Wilson weight of the configurations near the certified chimney well, with the exterior integrated, with no constant.
- Not shown: for which delta the open set of well exteriors of Theorem CHIMNEY-WELL (2) lies inside N_delta. The persistence radius is not quantified on file (check 1785: "an open set of unknown size"). So the bound is for the marked class, and it covers the certified well; it does not cover every chimney exterior with a second well.
- WELL (row 1753): its frustration is on the coarse plaquette. See 5.4.

### 5.3 Numbers (closed forms; evaluated by /tmp/row1794-wells/consts.py, python3 -I)

| beta | delta = 0 | delta = 1/4 | delta = 1/2 |
|---|---|---|---|
| 2 | 1.8 x 10^-2 | 5.0 x 10^-2 | 1.4 x 10^-1 |
| 4 | 3.4 x 10^-4 | 2.5 x 10^-3 | 1.8 x 10^-2 |
| 8 | 1.1 x 10^-7 | 6.1 x 10^-6 | 3.4 x 10^-4 |

exp(-2 beta (1 - delta)) <= 1/8 exactly when beta (1 - delta) >= (3/2) log 2 (PROVED, one line). On [2, 8] this holds for delta <= 1 - (3 log 2)/(2 beta), that is delta <= 0.48 at beta = 2.

### 5.4 Lemma KER: coarse frustration under the blocking kernel

Setting of (6.3) of row 1781 and of row 1753: given the fine field U, the coarse links are independent and V_c has density exp(a c(conj(V_c) W_c(U)))/z(a) against Haar, a = 4 alpha y > 0, z(a) = 2 I_1(a)/a. Put D(a) = e^a/z(a) = a e^a/(2 I_1(a)) and cap(delta) = Haar{g: c(g) <= -1 + delta} = (theta - sin theta cos theta)/pi with cos theta = 1 - delta.

**Lemma KER. PROVED.** For every law of the fine field (any action, any volume, any boundary condition), every coarse plaquette P and every delta in (0, 2]: P(c(V_P) <= -1 + delta) <= D(a) cap(delta). For n coarse plaquettes: P(all n have c(V_P) <= -1 + delta) <= (D(a) cap(delta))^(ceil(n/(2(d - 1)))).

Proof. Fix one link c_1 of P. Given U and the other coarse links, V_P = V_(c_1) g (or its conjugate form) with g fixed, and V_(c_1) has density at most D(a) against Haar. Haar measure is invariant, so the conditional probability is at most D(a) cap(delta). For n plaquettes choose greedily: take P_1 and any link c_1 of P_1, and discard the other plaquettes of the set that contain c_1 (at most 2(d - 1) - 1); take P_2 among the rest and any link c_2 of P_2, discard again; and so on. At least ceil(n/(2(d - 1))) plaquettes are chosen, and c_j lies in no later chosen plaquette. Integrate V_(c_1) first, given everything else: only the indicator of P_1 depends on it, which gives one factor D(a) cap(delta). Then V_(c_2), and so on. QED

Values: D(1/2) = 1.60, D(1) = 2.40, D(2) = 4.65; cap(1/8) = 0.026, cap(1/4) = 0.072. So D cap <= 1/8 at a = 2 needs delta_0 <= about 0.126; at a = 1/2, delta_0 = 1/4 gives 0.115.

Reading. KER is a bound on the coarse centre-frustrated class U_bad(V; delta_0) of row 1781, with the fine field integrated. It is not small in beta: it comes from the noise alone. It cannot be: the coarse plaquette also inherits the frustration of the fine 4 x 4 (or 2 x 2) loop, and no exact bound of twist type is available for a thick vortex (5.5).

### 5.5 What the twist cannot do. PROVED as a limit of the method

- TW bounds events where a sum of c over a set S(k) is negative. One bad plaquette next to good ones is covered only on the torus (TW2), not for every exterior (row 1734 A2; check 1742: counterexample at an interior plaquette).
- A thick vortex (a loop of side 2 or 4 with holonomy near -1, each fine plaquette at angle pi/4 or pi/16) has all c(U_p) > 0. No choice of k gives a negative sum. TW gives nothing for it.
- The staple-cancellation part of a well (abs(f_l) small) is not a centre event. Every one-link identity is conditional on f_l: E[exp(-beta X_l) | exterior] = 1/z(beta abs(f_l)) exactly (X_l the sum of c over the plaquettes at l; PROVED: X_l = abs(f_l) cos phi with density (2/pi) sin^2 phi exp(beta abs(f_l) cos phi)/z). So it says how U_l sits in its field, and nothing about the law of abs(f_l). See section 7.

Status at 03:07Z (date -u): sections 4 and 5 written. Next: payment, the staple class, twins, ladder update.

## 6. Can the budget pay? (a) of the brief, by payment form

h = log(625/457) = 0.3131 (CITED, crux card).

### 6.1 Activity form (P-act), rung S2. PROVED as arithmetic on TW and KER

- Fine bad plaquette (the repair 7.3 (4) of row 1783; the class that holds CHIMNEY-WELL): for bare Wilson at coupling beta = 4y, P(p in U_bad(U; delta_0)) <= exp(-2 beta (1 - delta_0)). With a weight exp(kappa_bad) per plaquette this is at most 1/8 when 2 beta (1 - delta_0) >= kappa_bad + 3 log 2. On y in [1/2, 2] the worst case is beta = 2: delta_0 <= 1 - (kappa_bad + 3 log 2)/4. For kappa_bad = 0: delta_0 <= 0.48.
- n fine bad plaquettes: exp(-2 beta (1 - delta_0) n) in one orientation, and the power n/6 in general (TW3; CITED-conditional). The power n/6 does not beat a cluster count at beta <= 8. So this row gives the one-plaquette input of a Peierls bound and not the cluster sum.
- Coarse bad plaquette (the class that holds WELL): P <= D(a) cap(delta_0), a = 4 alpha y (KER). It is below 1/8 for small delta_0 only, and it does not decrease with beta.
- Limit. The class condition of (6.4) is a bound on activities K_Gamma in sup norm over U. A probability bound under the integrated law is the size that such an activity has to have; it is not that bound. No claim is made that O1-STEP's class is closed.

### 6.2 Absolute form (P-abs), rung S1. PROVED as arithmetic: not payable at beta <= 8

A mark with mean at most eps at both periods costs at most 32 V eps in (5) of row 1779 (section 2). With V = m^3 v = 512^3 v^4 >= 512^3 8^4 = 549,755,813,888 and the allowance h/16: eps <= h/(512 V) = 1.1 x 10^-15. The twist bound exp(-2 beta (1 - delta)) reaches this only for beta (1 - delta) >= 17.2. At beta = 8 it gives 1.1 x 10^-7 at best. So on [2, 8] the centre-frustration class cannot be paid as an absolute charge by this bound.

Remark LOW (PROVED; the absolute form cannot pay at beta = 2). Given all other links, U_l has density exp(beta <f_l, U_l>)/z(beta abs(f_l)) >= exp(-6 beta)/z(6 beta) against Haar (abs(f_l) <= 6 and x -> e^-x/z(x) decreases). The event c(U_p) <= -1 + delta is a cap of Haar measure cap(delta) for U_l. So for every exterior and every volume P(c(U_p) <= -1 + delta) >= cap(delta) exp(-6 beta)/z(6 beta). At beta = 2, delta = 1/4 this is 1.4 x 10^-10 (z(12) = 3023.6, cap = 0.0721; floats of closed forms), and 32 V times it is about 2.6 x 10^3 at v = 8. So no estimate that uses only the size of the mean of a fine centre mark can pay it at beta = 2. At beta = 8 the same lower bound is exp(-90) and decides nothing: there the true weight may be far below the twist bound, which keeps the 2 beta of the flipped plaquette and not the cost of the flux that must leave it (ARGUED).

Remark ZERO (PROVED; one exact case of the signed form). By TW1 with one link, E[exp(-2 beta X_l)] = 1 at every period, in every volume and in every electric cut sector (the flip is local; l is taken off the seam), X_l the c-sum of the plaquettes at l. So the mark B_l = exp(-2 beta (X_l + 2(d - 1))), which lies in (0, 1], has the same mean exp(-4 (d - 1) beta) at the periods v and 2v, and its first-order signed cost H(v) in (3) of row 1779 is exactly zero. This is one thin-vortex functional with no signed response at first order. It is not the indicator mark of S1 or S2, and the higher terms R_(>=2) of (5) are not controlled.

Consequence for the form of the control. On a box with 9 x 10^12 cells at order-one coupling, a class that contains a frustrated plaquette is not rare in the box. It must be paid in the signed form (P-sgn) or as a polymer gas (P-act). This agrees with Lemma GRIF. It is a statement about the payment form; it does not kill S1 or S2.

### 6.3 The staple class of S1 at beta = 0. PROVED (exact; a size guide only)

Setting: the L_c = 2 block of row 1753 on a Haar lattice (beta = 0), d = 4. The 40 outer staples of the eight boundary links have 40 different far links, and no far link is a side link of another outer staple (in-plane far links lie one step outside the square and are parallel to their boundary link; the side links are perpendicular to it; the out-of-plane far links are the translates by +-e_3, +-e_4; checked case by case for the geometry of row 1753 section 1). Given all side links, each staple is an isometric image of its far link. So the 40 staples are independent and uniform on S^3, and the eight staple sums f_l are independent.

**Lemma H5. PROVED.** Let xi_1, ..., xi_5 be independent and uniform on S^3 in R^4. Then for rho > 0: P(abs(xi_1 + ... + xi_5) <= rho) <= rho^4/pi^2.
Proof. The angle gamma between xi_1 and xi_2 has density (2/pi) sin^2 gamma. With r = abs(xi_1 + xi_2) = 2 cos(gamma/2), the law of r has density (2/pi) r^2 sqrt(1 - r^2/4) on [0, 2]. Divide by the area 2 pi^2 r^3 of the sphere of radius r: the sum has Lebesgue density rho_2(x) = sqrt(1 - abs(x)^2/4)/(pi^3 abs(x)) on R^4. Its square integral is (2/pi^4) times the integral over [0, 2] of (r - r^3/4), which is 2/pi^4. By Cauchy-Schwarz the density of xi_1 + ... + xi_4, which is rho_2 * rho_2, is at most 2/pi^4 everywhere. The density of the sum of five is an average of translates of it, so it is at most 2/pi^4. The ball of radius rho in R^4 has volume pi^2 rho^4/2. QED

Corollary. PROVED (exact rational check with pi > 3.1415, consts.py). At beta = 0, with the charge 32 V eps of section 2 at v = 8:
- Threshold 0.33 (the staple cap of the certified WELL): P(all eight sums <= 0.33) <= (0.33^4/pi^2)^8 < 4.4 x 10^-24. Charge below 7.7 x 10^-11. Paid with a factor 10^8 to spare.
- Threshold 5/8 (the class C_x = 1 of row 1779): P(C_x = 1) <= ((5/8)^4/pi^2)^8 < 33 x 10^-16. Charge below 0.058. This is above h/8 = 0.039, so Lemma H5 alone does not pay S1's own threshold. Float guide (p5.py, exact radial convolution on a grid, proves nothing): P(abs(sum of five) <= 5/8) is about 0.0091, the eighth power about 4.8 x 10^-17, the charge about 8 x 10^-4. GUESSED: the class is paid at beta = 0 at S1's threshold too; a sharper density bound for the four-step sum at radius 3/8 would prove it. Not done.

What it does not show. Nothing at beta > 0: there the staples are not independent, and the bound needs an inequality between the laws at beta and at 0 (7.2, attack D). Nothing about S1's own read: S1 takes the staples of flowed links at a late cutoff, not of a Wilson lattice at coupling beta. The corollary says only that the threshold k_d/8 of row 1779 makes the class very small by dimension counting (exponent 4 x 8 = 32), before any energy cost.

### 6.4 Proposition CUBE: a rough unit hypercube, every beta. PROVED given the chessboard estimate on closed unit hypercubes

Periodic torus with even sides, d = 4. Q is a closed unit hypercube; it holds 24 plaquettes; each plaquette lies in 4 hypercubes. Put f(beta) = (1/N_s) log Z(beta) (Haar normalised, so Z(0) = 1), and

  f_low(beta) = sup over kappa > 0 of [ 6 beta m(kappa)^4 - 4 ( kappa m(kappa) - log z(kappa) ) ],   m = I_2/I_1,  z(kappa) = 2 I_1(kappa)/kappa.

**Proposition CUBE.** f(beta) >= f_low(beta), and for every real x: P( sum over the 24 plaquettes of Q of c(U_p) <= x ) <= exp( beta x/4 - f(beta) ) <= exp( beta x/4 - f_low(beta) ).

Proof. (1) Gibbs variational principle with the product law nu of density exp(kappa c(U_l))/z(kappa) on every link: log Z >= beta E_nu sum_p c(U_p) - KL(nu | Haar). E_nu U_l = m 1 (invariance under conjugation), the links are independent, so E_nu c(U_p) = m^4. KL per link is kappa m - log z(kappa). There are 6 plaquettes and 4 links per site. (2) Tiles: the closed unit hypercubes, with the reflections in the four families of site planes. Reflection positivity for site planes: row 1734, 3.4 (i) (PROVED there). Chessboard estimate on closed cells: Lemma CB of library/gap-s1-opus.md 3.2 (PROVED there for cells in two directions; the use on closed cubic tiles for the Wilson measure was checked as a citation in row 1479). I did not re-derive the four-direction form; label CITED. (3) Take the tile function F = exp(-(beta/4) sum_(p in Q) c(U_p)). It is invariant under the reflections (c does not see orientation). The product of its copies over all N_s tiles is exp(-beta sum over all p of c(U_p)). So its chessboard norm is (Z(0)/Z(beta))^(1/N_s) = exp(-f(beta)). (4) The indicator of the event is at most exp(beta x/4) F. QED

Values of f_low (closed form, float evaluation, consts2.py; a rational enclosure of the Bessel ratios is not done): 0 at beta = 2; 0.61 at 3; 4.62 at 4; 9.14 at 5; 13.97 at 6; 24.14 at 8. So at beta = 8: P <= exp(2x - 24.14), which is 3.3 x 10^-11 at x = 0 and 5.4 x 10^-6 at x = 6 (mean c of the cube at most 1/4). At beta = 4: exp(x - 4.62). At beta <= 3 the bound is empty.

Reading. This is an exterior-integrated weight bound for a non-centre large-field class with its normalization paid exactly: the comparison point is beta = 0, where Z = 1. It is the only point where the entropy is known. It does not cover a well: a second well makes a few plaquettes of each hypercube rough, not all 24.

## 7. The staple-cancellation class at beta > 0: reduced to one lemma; four attacks failed

### 7.1 The conditional bound. PROVED given the family chessboard estimate on the mixed unit board (as TW3 (b))

Identity (PROVED, one line). For a link l and a set of plaquettes at l with staples s_p (c(U_p) = <U_l, s_p>): the plaquette holonomies based at the start of l are U_l conj(s_p), so abs(sum_p s_p) = abs(sum_p U_p). A small staple sum is the event that the plaquette holonomies at l nearly cancel as quaternions. In particular sum_p c(U_p) <= abs(sum_p s_p).

Let g(b) = (1/N_s) log Z for the model with coupling b on the plaquettes of one orientation and beta on the others. g is convex, and even in b (the staggered centre twist of row 1734, 3.4 (iv), flips the sign of exactly those plaquettes). Put I(tau) = g(beta) - g(beta - tau) = integral over [0, tau] of mu(beta - t) dt, where mu(b) is the mean of c(U_p) on the lowered orientation. I >= 0 on [0, 2 beta], I(0) = I(2 beta) = 0, and mu is nondecreasing and odd.

**Proposition CB-S.** For the L_c = 2 block in d = 4, every rho >= 0 and every tau >= 0:

  P( abs(f_l) <= rho b on all eight boundary links ) <= exp( (8 rho/5) tau - 8 I(tau) ).

For rho = 5/8: P(C_x = 1) <= exp( tau - 8 I(tau) ) <= exp( -tau (8 mu(beta - tau) - 1) ).

(The 40 outer plaquettes are 8 in each of five orientations: planes 12, 13, 14, 23, 24. On the event their c-sum is sum_l <f_l, U_l> <= 8 rho.)

Proof. Markov with exp(-(tau/5) sum_40 c); Hoelder over the five orientations with exponent 5; the family chessboard estimate in each orientation with the tile function exp(-tau c), whose norm is exp(-I(tau)); 8 tiles per orientation. The last step uses I(tau) >= tau mu(beta - tau) (mu nondecreasing). QED

**Lemma (ORD-S), OPEN.** For beta in [2, 8] there are explicit tau_0 > 0 and mu_0 > 1/8 with mu(b) >= mu_0 for b in [beta - tau_0, beta]: in the 4D SU(2) Wilson model on every even torus, with coupling b on one orientation class and beta on the other five, the mean plaquette of the lowered class is at least mu_0. Then P(C_x = 1) <= exp(-tau_0 (8 mu_0 - 1)).

Size if it holds (GUESSED, no proof): at beta = 8 with mu about 0.9 near b = beta and falling to 0 at b = 0, sup(8 I - tau) is of order 30, so the bound would be of order 10^-13. At beta = 2 it would be of order e^-3. The dimension count of 6.3 (10^-15 at beta = 0) and this energy count are different mechanisms, and neither is proved at beta in [2, 8].

(ORD-S) is not equivalent to the seed or to (PUR-io): it is a lower bound on a local mean at order-one coupling, it holds for the U(1) twin too if it holds at all, and it gives no decay. It is the same kind of input as rung S2k (row 1787: enclosure of an order-one expectation by positivity duals).

### 7.2 Why it is open: the attacks

- Attack A, finite energy. Given all other links, a far link has density at most D(6 beta) = 6 beta e^(6 beta)/(2 I_1(6 beta)) against Haar. One staple sum is then small with conditional probability at most D(6 beta) cap, cap = 0.0503 at chordal radius 5/8. D(6 beta) = 54, 150, 420 at beta = 2, 4, 8. The product is above 1. FAILS: the worst-case density grows with beta while the event becomes rarer.
- Attack B, chessboard with free energies. Proposition CB-S needs I(tau) > tau/8. Known: I'(0) = mu(beta) is the isotropic mean plaquette, and f(beta) <= beta f'(beta) (convexity, f(0) = 0) gives mu(beta) >= f_low(beta)/(6 beta) = 0.503 at beta = 8 and 0.19 at beta = 4 (PROVED, closed form, floats). But I is concave and only its slope at 0 is known. A lower bound on I(tau_1) at one tau_1 > 0 needs g(beta) - g(beta - tau_1) from below. The only exact comparison point is all couplings zero (Proposition CUBE); for one lowered orientation the upper bound on g is the trivial 5 beta + b, or log z(5 beta) per site by Hoelder over orientations and the exact two-dimensional solution (ARGUED, from memory): 34.2 at beta = 8 against f_low = 24.1. The sandwich [24.1, 42.0] for f(8) is too wide by about 10 per site. FAILS for lack of a sharp free-energy bound. A bound on the plaquette susceptibility g'' would also do; none is on file.
- Attack C, exact identities. The centre twist bounds negative c-sums only (5.5). A rotation U_l -> U_l q with fixed q gives E[ exp(-beta (1 - cos phi) X_l) sinh(beta sin(phi) Y_l)/(beta sin(phi) Y_l) | exterior ] = 1 after the average over the axis of q (PROVED: Y_l = sqrt(abs(f_l)^2 - X_l^2)); it is a consequence of the one-link law given f_l and says nothing about abs(f_l). FAILS: circular.
- Attack D, monotonicity from beta = 0. If P_beta(C_x = 1) <= P_0(C_x = 1), section 6.3 would close the class at once. This needs a correlation inequality for SU(2) (the event decreases in the loop traces). None is known for non-abelian gauge fields (the literature rows 740, 815, 818, 1186 searched for Ginibre and GKS type inequalities; not re-read here). For the U(1) twin Ginibre's inequality gives the mean of abs(f_l)^2 monotone in beta, not the event. Not attempted further.

So after two reductions (wells -> the staple class; the staple class -> (ORD-S)) and four attacks the staple part stops at (ORD-S). Per the lane rule this is reported, not narrowed again.

## 8. Twins and the 5D reading, claim by claim

| Claim | U(1) twin (cosine action, same normalisation, flip by pi) | 5D SU(2) |
|---|---|---|
| Remark POS | holds (finite energy) | holds |
| Lemma SUP, SUM | not about the group | same |
| Theorem B | FALSE: two wells with barrier 0.828 min(a, b) at zero staples (row 1753 section 6). The chimney twin has barrier above (17/100) b at zero staples (row 1783 3.4, check 1786: two global wells) | holds verbatim; caps of g change only |
| Lemma REG | holds verbatim, same constants (circle in place of S^3) | holds; X_l sums 8 plaquettes; chimney thresholds unchanged in form |
| TW1, TW2, TW3 | hold verbatim: U_l -> -U_l is in U(1), E exp(-2 beta cos theta_p) <= 1 (row 1734 section 5: "not group-reading") | hold (10 orientations, power n/10 in TW3 (c)) |
| Lemma KER | holds with D = e^a/I_0(a), cap = theta/pi | holds |
| Lemma H5 | exponent changes: the plane has dimension 2, so the class scales as rho^16 in place of rho^32 (GUESSED size 10^-10 at rho = 5/8, from the density of the planar five-step walk at 0, from memory, not verified here). So 6.3 reads dim G, not the commutator | k_5 = 7 staples, threshold 7/8, V = m^4 v: not evaluated |
| Proposition CUBE | holds with m = I_1/I_0, z = I_0, KL changed | holds with 80 plaquettes per 5-cube, each in 8 cubes |
| Proposition CB-S, (ORD-S) | hold in the same form | same form |

Reading (PROVED by the table). Only Theorem B reads the group, through Step 3 of Theorem RING. No statement of this row reads the dimension. By the twin test of the crux card these are support lemmas. None of them is the group-and-dimension-reading estimate, and none is claimed as such. The weight bounds cannot read the group: the twist is the centre element -1, which U(1) has.

## 9. What is proved, what failed, what is left

Proved in this row (author only; checked by no one; no Lean):
1. Lemma SUP, Lemma SUM, Theorem B with Corollaries B1 to B4 (section 3). Inputs: Lemma RED, Theorem RING, Corollary PLAQ, PLAQ+ of row 1753 (checked 1757). Lemma CHIM-RED (3.3; no input): the maximum of the chimney action at zero staples for every pair of frozen rings.
2. Lemma REG with Corollaries REG-chim and REG-plaq (section 4). No input.
3. TW3 (a) from TW2; TW3 (b), (c) conditional on the family chessboard estimate on the mixed unit board; Lemma KER; Remarks POS, LOW, ZERO (sections 2, 5, 6).
4. Lemma H5 and its corollary at beta = 0 (6.3).
5. Proposition CUBE, conditional on the chessboard estimate on closed unit hypercubes (6.4). Proposition CB-S, conditional on the family chessboard estimate (7.1).

Cited, not re-proved: TW1, TW2 (row 1734, check 1742); the chessboard estimates (CA-II 8.7 of Sussman and Alpoge with Claude and Codex as authors of their text, as read by check 1742; Froehlich, Israel, Lieb and Simon 1978; Osterwalder and Seiler 1978; Lemma CB of library/gap-s1-opus.md; check 1479); WELL and CHIMNEY-WELL (rows 1753, 1763, 1783, 1786); Lemma GRIF (row 1746); the consumer and the budget (crux card, row 1779).

Failed or not reached:
- (b): no proof that integration removes the wells; the naive reading is false (Remark POS).
- (c): no proof that the wells cannot be paid. Remark LOW kills only the absolute payment form at beta = 2, not S1 or S2.
- A weight bound for every second well. It would need two things that are not on file: (i) a necessity statement (every second well of the block needs a centre-frustrated ring, or staples below a stated size; rungs CT4g at the fine level, R3, R4 of row 1753), and (ii) the staple weight, which stops at (ORD-S) after four attacks (7.2).
- (CHIM-1W): a one-well theorem for the chimney at zero staples (needed to carry Theorem B to the chimney). Reduced to four steps of the size of Theorem RING (3.3); float scan of the reduced function shows one maximum; not proved.
- The persistence radius of the certified wells (which delta puts all nearby well exteriors inside N_delta).
- The signed form (P-sgn) for the indicator marks. Nothing proved beyond Remark ZERO.

Scripts (scratch folder /tmp/row1794-wells, may be cleared; all results are closed forms restated in the text): consts.py (exact rational check of ((5/8)^4/pi^2)^8 < 33 x 10^-16 with pi > 3.1415; float values of exp(-2 beta (1 - delta)), D(a), cap, f_low), consts2.py (f_low and the CUBE exponents), p5.py (float guide for the five-step sum). All run with python3 -I. No numeric lock was taken: each run is a closed-form evaluation of under a second (p5.py about ten seconds, one process, a few MB); memory_pressure showed 65 percent free at 03:02Z.

## Ladder update

Proposed changes to library/ladders/SU2.md (the lead copies them; this row edits no ladder file).

| Rung | Statement | Status after this row | Label | Next |
|---|---|---|---|---|
| SW | Control the SU(2) second wells with the exterior integrated | SPLIT into SW-a to SW-e below. Neither removal (b) nor unpayability (c) is proved. The naive (b) is false (Remark POS, with Lemma GRIF). The control that exists is by weight of the centre-frustrated classes, with no entropy constant | mixed | SW-c, SW-d |
| SW-a (new) | Barrier bound: every well of the L_c = 2 block has escape barrier at most 2 sum of the eight boundary staple norms, for every V, a, b; at most 10 b on C_x = 1; false for U(1) | DONE, unchecked | PROVED (Theorem B) | other-provider check; this is a first bound for CT4h on the nearly-cancelling class. Then (CHIM-1W), section 3.3: the same theorem for the chimney (value formula Lemma CHIM-RED PROVED; one-well OPEN, four RING-size steps) |
| SW-b (new) | Fine regular side: two wells of one exterior cannot both be regular (chimney: some link with six-plaquette c-sum at most 27/5; L_c = 2 block: a boundary field at most 5 b + a or a spoke field at most 4 b) | DONE, unchecked. Empty at order-one coupling; a weak-coupling lemma | PROVED (Lemma REG) | other-provider check; feeds AN-WSTEP-type steps, not O1-STEP |
| SW-c (new) | Weight of the centre-frustrated classes, exterior integrated: fine plaquette at most exp(-2 beta (1 - delta)); coarse plaquette under the kernel at most D(a) cap(delta); a rough unit hypercube at most exp(beta x/4 - f_low(beta)) | DONE for one plaquette and for one hypercube (TW cited, KER and CUBE proved). The cluster sum at beta <= 8 is open: the power n/6 does not beat the cluster count. Payable in the 1/8 activity form for delta_0 <= 1 - (3 log 2)/(2 beta); not payable as an absolute charge (Remark LOW at beta = 2) | PROVED / CITED as marked | a Peierls cluster bound for thin sheets at beta in [2, 8]; quantify the persistence radius of CHIMNEY-WELL |
| SW-d (new) | (ORD-S): the mean plaquette of the model with one orientation lowered to b in [beta - tau_0, beta] is at least mu_0 > 1/8, explicit, for beta in [2, 8]. Then P(all eight boundary staple sums <= 5/8) <= exp(-tau_0 (8 mu_0 - 1)) (Proposition CB-S) | OPEN. Four attacks failed (7.2). Same kind of input as S2k | CB-S PROVED conditional; (ORD-S) OPEN | give it to the positivity-dual lane (row 1787) as a second target: a certified lower bound on an anisotropic plaquette mean, or on I(tau) = g(beta) - g(beta - tau) at one tau |
| SW-e (new) | Necessity: every second well of the chimney or the L_c = 2 block needs a centre-frustrated ring, or boundary staples below a stated size | OPEN (rungs CT4g fine level, R3, R4). Not attacked here beyond REG | | a proof row, or a certified well with no frustrated ring and large staples |
| S1 | add: the class C_x = 1 has, at beta = 0, weight at most ((5/8)^4/pi^2)^8 < 33 x 10^-16 (Lemma H5; charge 0.058, above h/8; float value 8 x 10^-4), and at the certified cap 0.33 at most 4.4 x 10^-24. On C_x = 1 every well of the L_c = 2 block action has barrier at most 10 b (Theorem B). These are statements about a Wilson lattice, not about S1's flowed read. ARGUED from them: the class C_x = 1 is far too rare to give the detectable response abs(H_1(v)) >= 2^-j h of (4) at any moderate j, so the content of S1 is the class C_x = 0; the lead may drop the first inequality of (4) or move it to class 0 | | PROVED at beta = 0; the reading ARGUED | |
| S2 | add: the fine bad set of repair 7.3 (4) has one-plaquette weight at most exp(-8 y (1 - delta_0)) for bare Wilson on even tori; this is at most 1/8 on y in [1/2, 2] for delta_0 <= 0.48. It is a probability under the integrated law, not the sup-norm activity bound of (6.4) | | CITED (row 1734) plus arithmetic | |

CONT rung CT4h (delta_max): add "bounded by 2 sum of boundary staple norms on the L_c = 2 block (Theorem B of row 1794)". CONT rung CT4g: add "fine-level form: Lemma REG of row 1794 (two wells cannot both be regular); empty at order-one coupling".

RESULT: SW not closed; neither (b) nor (c) proved, (a) proved only for the centre-frustrated classes. PROVED (author only, unchecked): Theorem B (every well of the L_c = 2 SU(2) block has barrier at most twice the sum of its eight boundary staple norms, at most 10 b on S1's class; false for U(1); dimension-blind); Lemma REG (two wells of one exterior cannot both be regular: chimney link sum at most 27/5); Lemma KER (coarse frustration at most D(a) cap(delta) under the kernel); Lemma H5 (at beta = 0 the staple class weighs at most (rho^4/pi^2)^8); Lemma CHIM-RED (the chimney maximum at zero staples is max of cos phi + 4 cos(abs(phi - theta_B)/4) + 4 cos(abs(phi - theta_T)/4)); Remark LOW (an absolute charge cannot pay the fine centre class at beta = 2); Proposition CUBE and Proposition CB-S given cited chessboard estimates. CITED: the exterior-integrated twist bound P(c(U_p) <= -1 + delta) <= exp(-2 beta (1 - delta)) of row 1734 covers the certified CHIMNEY-WELL class and fits the 1/8 activity form for delta_0 <= 0.48 on beta in [2, 8]. OPEN: (ORD-S), a lower bound above 1/8 on an anisotropic plaquette mean, which the staple-cancellation weight reduces to (four attacks failed); necessity of centre frustration for a second well; (CHIM-1W), the one-well theorem for the chimney at zero staples; the cluster sum for thin sheets at beta <= 8; the signed form; the persistence radius of the certified wells.
