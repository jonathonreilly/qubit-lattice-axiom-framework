lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-11-29T14:37Z

# gap-su2-wells-fable (row 1794): the SU(2) second wells with the exterior integrated

Started 2026-11-29T02:37Z (date -u). Pinned commit b03a03265. Worker: Claude Fable 5.2, high, Mac mini.
Research-stage working state. Nothing here is a public claim.

Status of this file: in progress. Sections are appended step by step. A later section may correct an earlier one; the last section 'Ladder update' and the RESULT line are the verdict.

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
| (a) of the brief | PROVED for the classes marked by centre frustration (they contain both certified wells). Size: payable in the activity form of rung S2 (at most 1/8 per plaquette for delta_0 <= 1 - 1.04/beta); NOT payable as an absolute charge on log(625/457) at beta <= 8. For "any second well": NOT PROVED; the staple-cancellation part needs a lower bound on order at beta in [2, 8] (lemma (ORD-S), open, three attacks failed) | mixed | 6, 7 |
| (b) of the brief | NOT PROVED. The naive reading is false: the set of exteriors with a frozen second well is open and has positive Wilson weight per cell at every finite beta (finite energy; Lemma GRIF). What integration removes is the supremum, not the set | PROVED negative for the naive reading (given W2 of row 1753) | 2 |
| (c) of the brief | NOT PROVED. Evidence against it: at beta = 0 the staple class of S1 has exact weight at most (rho^4/pi^2)^8 = 3.3 x 10^-15 at rho = 5/8, which the budget pays at v = 8 | PROVED at beta = 0 only | 6.3 |
| Twins | Theorem B reads the group (fails for U(1)). REG, TW, KER hold verbatim for U(1). Nothing here reads the dimension | PROVED | 8 |

## 2. Frame: what "exterior integrated" leaves (CITED, with one PROVED remark)

Notation. B is a finite set of free links (the block). xi is the state of all other links. F_xi(U) is the log of the conditional Wilson density of U on B given xi, in units of b = beta: F_xi(U) = sum over plaquettes p that meet B of c(U_p). W is the set of exteriors xi for which F_xi has a strict local maximum that is not global (a frozen second well).

1. A second well is a statement with two quantifiers: there is xi, and for that xi there are two maxima. A method meets it only if it uses a block constant as a supremum over xi (row 1753 Corollary W3, sup-form (G-k)). CITED.
2. Remark POS (the naive form of (b) is false). PROVED given Corollary W2 of row 1753 (checked 1757, line 72). W contains a nonempty open set O of states of a finite set R of exterior links. For every beta and every state of the links outside R, the conditional Wilson density of the links of R against Haar is at least exp(-2 beta n_R), where n_R is the number of plaquettes that meet R. So P(xi restricted to R lies in O) >= Haar(O) exp(-2 beta n_R) > 0, uniformly in the volume, and disjoint translates are bounded below in the same way given the rest. This is Lemma GRIF of row 1746 for the fine law. So integration does not remove W. Wells occur with a positive density per cell at every finite beta.
3. So with the exterior integrated the wells enter only as (ii): the Wilson weight of a marked class that contains them, when that class is integrated together with its surroundings (the large-field step; LV5e). The three payment forms used below:
   - (P-act) activity form of rung S2: the marked class has weight at most (1/8) exp(-kappa_bad n) per cluster of n marked plaquettes (class B of row 1781, (6.4)).
   - (P-abs) absolute form of rung S1: a mark B_x in [0, 1] with E B_x <= eps at both periods costs at most abs(H) <= 2 V (s/(1 - s)) (2 eps) in (5) of row 1779 (from its bound (6)), V = m^3 v the number of cells. With s = 1/2: abs(H) <= 4 V eps.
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

Chimney block of row 1783: no analogue proved. A one-well theorem at f_A = f_B = 0 for every H^bot, H^top is not on file (the reduction of this row stops at F = sum_i <M~_i, H^bot_i + C_i H^top_i conj(C_(i+1))> + Re(M~_0 M~_1 M~_2 M~_3), M~_i = A_i M_i conj(A_(i+1)), C_i = A_i B_i, which has three-body terms). Only the trivial bound holds: barrier at most osc of the nine internal plaquettes, 18 b.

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
