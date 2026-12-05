# Check 1958 of row 1953 (W-par-LF, gpt-6.2-astra): line-by-line, Opus

Row 1958. Checker: Claude Opus 5.5 (Anthropic). Target: `library/gap-wpar-astra62.md`, row 1953, written by gpt-6.2-astra at max effort (OpenAI). This is a cross-provider check. It is research text. This check grants no status.

Sources read in full: the target (387 lines). Read in part, for the cited inputs: row 1751 (`gap-cont-ct4-fable.md` L56-L95, the norms and (W-par)); row 1924 (`gap-middle-arch-fable.md` L169-L175 Corollary LF, L223-L229 the lemma); row 1915 (`gap-middle-fable.md` L170-L200, Lemma T, ANIMAL, Proposition PAIR); its check row 1917 (`gap-middle-fable-check-astra62.md` L100-L160, PAIR with the integer correction, TM-gen, REG, the Gibbs-state paragraph); row 1192 (`gap-solve20-astra62.md` L665-L754, the two-stiffness sum); row 1948 (`gap-select-astra62.md` L233-L300, L381-L398, the fourth twin) and the last line of its check.

Method. I re-derived each step by hand. An exact scratch script outside the repo (not committed) decided every numerical inequality with integers, fractions, rational enclosures of ln 2, e and pi, and exact algebraic numbers. It also did two independent computations: an exhaustive enumeration of all 2^24 - 2 mixed face patterns for the corner-forest count, and an exact alias sum for the side-three stencil. All 65 decisions pass. Floats were used as guides only.

## Verdict table

| Item | Lines | Verdict |
|---|---|---|
| 1a. Weight, properties 1-2, bound (1), constants | 21-35, 182-188 | HOLDS |
| 1b. Joint integral, chessboard, (2)-(4), mixed cell | 37-100 | HOLDS |
| 1c. Balanced tori, (5)-(8), the kink | 102-153 | HOLDS |
| 1d. Two Gibbs states; RP; seed failure at every a >= 3 | 155-167 | HOLDS (coexistence PROVED, at the level of the checked row-1917 paragraph) |
| 1e. Location of t*, (9)-(10), curvature, derivatives | 169-197 | HOLDS |
| 1f. Exact-block variance test (11) | 199-209 | HOLDS |
| 1g. Novelty against TWIN, row 1192 and row 1948 | 5, 381 | HOLDS (new; details below) |
| 1h. Claim "passes the requested power bound at every y >= 2^512" | 13 | HOLDS WITH CORRECTION (only for y above a threshold that depends on C, theta, d_0, R) |
| 2a. Side-three kernel, normalization, link RP, outside rows 1793/1796 | 224-234 | HOLDS |
| 2b. (13), D_link bound, density estimate (12) | 236-263 | HOLDS |
| 2c. (14) and (15) | 265-279 | HOLDS |
| 2d. Two fields, (19), explicit bound (20) | 335-369 | HOLDS (isotropic head; WLOG, see 2d) |
| 3a. Tangent rate of the side-three map; (16) hypotheses | 283-299 | HOLDS |
| 3b. (17), Fourier test (18), degree count, complex pole | 301-333 | HOLDS WITH CORRECTION (the "172 < 256" sentence) |
| 3c. Fixed finite number of steps | 371 | HOLDS (sketch; threshold on n not stated) |
| 4a. Summary: claims beyond proof | 373-387 | HOLDS WITH CORRECTION (1h, 3b; scope of the constant c) |
| 4b. ARGUED reading on o(y) classes | 379 | HOLDS WITH CORRECTION (scope: blocks of (16), one-plaquette heads, per-torus constant) |

No item FAILS. I found no GAP in a PROVED step.

## 1. The counterexample at every prescribed weak head

### 1a. The weight and bound (1) — HOLDS

Put p = (1+e^t)^(-1). Then v(d) = p e^(-bd) + (1-p) e^(-Rbd) and (log w)'(1) = pb + (1-p)Rb. Equation (5) gives b(1+Re^t)/(1+e^t) = y, so the slope is y exactly. Also b is in [y/R, y], since R(1+e^t) >= 1+Re^t.

- Lower bound e^(-yd) <= v(d): Jensen on the convex exponential. Correct.
- Upper bound v(d) <= e^(-yd/R): both stiffnesses b and Rb are at least y/R. Correct.
- 0 <= v(d) - e^(-yd) <= p: since Rb >= y, (1-p)e^(-Rbd) <= (1-p)e^(-yd), so v - e^(-yd) <= p(e^(-bd) - e^(-yd)) <= p. Correct.
- p <= 2^15 R^(-3/4): p <= e^(-t*) and t* >= t_0 - (44/3) ln 2 with t_0 = (3/4) ln R. So p <= 2^(44/3) R^(-3/4) <= 2^15 R^(-3/4). At R = 2^512: 15 - 384 = -369. Correct.
- rho_d = v(d) by monotonicity. rho_d <= e^(-yd_0/R) <= (R/d_0) y^(-1) by e^(-z) <= 1/z. The power bound for y >= max{R, ((n!/C)(R/d_0)^n)^(1/(n-theta))} follows from e^z >= z^n/n!. Correct.
- Positive character expansion: w = e^(-b) e^(bx) + e^(t-Rb) e^(Rbx) with x = chi_(1/2)/2. Correct. Strictly increasing in x. Correct.

The new weights also satisfy rho_d <= e^(-c y d) with c = 1/R. So a class whose tail clause is an exponential e^(-c y d) with fixed c <= 2^(-512) also contains them. The text does not state this. It is a direct consequence of (1).

**1h (correction, line 13 and line 377).** Line 13 says (1) gives "a coexisting weight at every y >= 2^512 that passes the requested power bound". Lines 183-186 prove the power bound only for y >= max{R, ((n!/C)(R/d_0)^n)^(1/(n-theta))}. The correct wording: for fixed C, theta, d_0 and R, the weights pass rho_d <= C y^(-theta) for d >= d_0 at every y above that explicit threshold. This is enough for the use in (W-par-LF), which needs all large y.

### 1b. Joint integral, chessboard and the mixed cell — HOLDS

- Site reflection of the joint label-link integral. A site plane contains links and faces, and no face crosses it. Face labels in the plane and tangential links are the shared variables. The plane factor is nonnegative. Reflection Schwarz and the chessboard bound follow on even L. Correct.
- Seminorm step: expanding the product of cell sums and applying the chessboard bound to each term gives delta_L <= sum over mixed patterns of ||1_pattern||_ch. Correct.
- Classes: a site reflection keeps the parity of each transverse coordinate. So the label of a copied face depends only on its orientation and its two transverse parities. That gives 24 classes of V/4 faces each. Correct.
- Haar face integral: the density of u = 1 - x is (2/pi) sqrt(2u - u^2). The bound z_s <= (2 sqrt2/pi) s^(-3/2) < 2 s^(-3/2) holds for every s > 0, not only s >= 1. Correct.
- (3): gauge-fix a spanning tree (V - 1 links). This leaves 3V + 1 links. A ball of angle r = 1/(4 sqrt s) has Haar mass at least r^3/(6 pi) >= 2^(-11) s^(-3/2) (exact: 1/(6 pi 64) >= 2^(-11)). Plaquette angle at most 4r gives s u_p <= 1/2. With e^3 < 32 (exact) the limit constant is at least 2^(-38). Correct. It needs s >= 1 for sin(alpha) >= alpha/2 on the ball. This holds, since b >= y/R >= 1.
- Fresh-face integration. I checked the incidence. The link from z - e_i to z lies in three faces with top corner z and three with top corner z + e_j. Corners are ordered by coordinate sum. Within a corner, a tree edge to a new direction i is the first face at z that holds that link. In reverse order, each retained face is integrated over its own marked link while every later face that holds that link is already a constant. Each step gives exactly z_s by Haar invariance. The interior range 1..L-2 avoids wrap. Correct.
- Forest count. Rank >= e/2, with surplus >= 1/2 for a nonempty proper graph: I confirmed this on all 64 graphs on four vertices. The parity-cube argument (full and empty graphs cannot be neighbours; the 4-cube minus at most three vertices is connected, by the stated induction) is correct. Independent check: I enumerated all 2^24 - 2 mixed patterns. Every pattern has at least four partial parity graphs. The rank sum over the 16 parities is at least 2k + 2 for every pattern. The minimum slack is 0, so the bound is sharp. Each parity occurs N/16 times since L - 2 is even. So m >= (k+1)N/8. Correct.
- (4): numerator root e^(tk/4) 2^(3 lambda) b^(-9 lambda/2) R^(-3(k+1) lambda/16). Denominator root at least D_L b^(-3h_L/2) max{1, e^(6t) R^(-3h_L/2)}. With max(1, z) >= z^(k/24) the fugacity cancels exactly. The R exponent tends to 3k/16 - 3(k+1)/16 = -3/16. The b exponent (3/2)(h_L - 3 lambda_L) is positive and tends to zero, so its factor tends to one uniformly for b in [1, y]. The constant tends to 2^3 e^3 2^33 <= 2^41. So (2) holds. Correct.
- Sum over fewer than 2^24 patterns: 2^65 R^(-3/16) = 2^(-31) at R = 2^512 (exact). Eventually delta_L <= 2^(-30), uniformly in t and in 1 <= b <= y. Correct.

### 1c. Balanced tori and the kink — HOLDS

- Cell fractions: each face is in four cells and each cell has 24 faces. H <= m <= H + D and S <= 1 - m <= S + D. Then m(1 - m) <= HS + D(H + S + D) = HS + D. Correct.
- PAIR (row 1915, with the integer correction of row 1917) uses nearest-neighbour cells that share faces, and the bound delta^n for n given bad cells. Both inputs hold here. v_L = 6400 delta_L < 2^(-17) (exact). Then E[m(1-m)] <= 4v + 32v^2 + 8L v^(L/2) + delta_L < 1/64 eventually (exact with the last term at most v). Correct.
- (6) and the end points: at t = -ln 3, h <= 1/4. At t = 2(R-1)y + ln 3, h >= 3/4 because b <= y and u <= 2. The mean is continuous in t along (5). Correct.
- (7): on {m < 3/4}, m <= 4m(1-m). So E[m; m < 3/4] <= 1/16 and P(m >= 3/4) >= 7/16. Symmetric for the other tail. Correct.
- Pressure limit: free-box tiling with ||log w||_inf finite at fixed (b, t). Lipschitz in the parameters: d(log w)/dt is in [0, 1] and |d(log w)/db| <= 2R. So the per-site change is at most 6(|dt| + 2R|db|), uniformly in L. Correct.
- (8): the tilt at fixed b_L gives Z ratio E exp(6Vsm). The two events of (7) give (9/2)s for s > 0 and (3/2)s for s < 0, up to (1/V) ln(7/16). The joint Lipschitz bound passes this to P_(b*)(t* + s). Right slope >= 9/2, left slope <= 3/2. Correct. The kink is in t at fixed b*. Along (5) only continuity is used, as the text says.

### 1d. Coexistence, RP and the seed — HOLDS

- Coexistence is **proved**, not argued. The kink (8) is a complete finite-volume-to-limit proof. The passage to two translation-invariant Gibbs states uses: convergence of finite-volume derivatives at differentiability points of a convex limit; one-sided derivatives as limits from each side; compactness; and continuity of the finite-link specification in t and in the outside links. This is the same argument as the Gibbs-state paragraph checked in row 1917. The local reading h_(b*,t)(u_p) has mean P'/6 by conditional independence of labels. The two states have readings >= 3/4 and <= 1/4. Coordinate symmetry of periodic cubes passes to the limits, so the orientation average equals each orientation. Correct.
- Reflection positivity: link cuts by positive Gram kernels from the positive character expansion; site cuts by shared plane variables. Correct.
- Seed failure: the variance identity d^2 ln Z/dt^2 = Var(sum h) + sum E[h(1-h)] is the law of total variance for conditionally independent labels. The second term is at most 6V/4. The REG application of row 1917 needs a positive trace-class transfer, a simple top eigenvalue, continuity in t at fixed b*, and readings bounded by one. All hold for this weight. So S(a; (2a)^3) >= 1/5041 at w_(b*,t*) for every integer a >= 3. Correct, as a CITED implication with checked hypotheses.

### 1e. Location of the change of slope — HOLDS

- Hoelder over the four lists of faces that contain a given direction: in axial gauge for that direction on a free box, the faces of that list have independent Haar holonomies (telescoping change of variables). Each face lies in two lists, so each Hoelder factor uses w^2. The result is P_b(t) <= 6 ln ||w||_2. Correct.
- ||w_s||_2^2 = z_(2s) <= 2^(-1/2) s^(-3/2). The triangle inequality gives the upper bound in (9). The two pure lower bounds give the lower bound, since 6 t_0 = (9/2) ln R. Correct.
- 3 is a subgradient at t*. The two-sided comparison gives 3|t* - t_0| <= 44 ln 2. Correct.
- For log_2 R >= 512: (3/4)512 - 44/3 >= (2/3)512 and (3/4)512 + 44/3 <= (4/5)512 (exact). y/((R-1)b*) = 1 - p + 1/(R-1) is in [3/4, 5/4]. So (10) holds. Correct.
- Curvature at d*: the posterior variance of the stiffness is ((R-1)b*)^2/4 >= (4/5)^2 y^2/4 >= y^2/16. Correct.
- Derivatives of v(s/y) at 0: these are moments of a stiffness X with mean one and max X <= (1-p)^(-1). Jensen and E X^j <= (max X)^(j-1) give [1, (1-p)^(1-j)]. Correct.

### 1f. The exact-block variance test (11) — HOLDS

F = E[m | U] and Var(m | U) <= 1/(24V). Var(m) >= 1/4 - 1/64 = 15/64. So Var(F) >= 15/64 - 1/(24V) >= 3/16 for V >= 256 (exact). The gradient bound: six faces per link, |dh/du| <= (R-1)b/4, the half trace is 1-Lipschitz in the round metric. The sum is at most ((R-1)b)^2/(4V). Correct. This is a conditional illustration. The text labels it so.

### 1g. Novelty — HOLDS

- Against TWIN (row 1915): by Corollary LF of row 1924, TWIN has e^(-17) kappa^(-3/4) <= rho_d <= 297 kappa^(-3/4). It fails every power clause with theta > 3/4. The new weights pass every power clause and the exponential clause e^(-yd/R). They also have the prescribed head slope exactly.
- Against the fourth twin of row 1948 (w = exp(bx + J V_p), checked by row 1948's Opus check): its log is odd and |V_p| <= 1, so rho_d >= w(-1)/w(1) >= e^(-2b - 2J_p). Row 1948 L391-L393 places J_p in (0, 2 ln p) with J_p tending to infinity. Its head slope is kappa = b + J_p V_p'(1), with V_p'(1) = p/2 - (P_d psi_p)'(1) and |(P_d psi_p)'| <= a_p. So once J_p >= 1 and p is large, p <= 4 kappa and rho_d >= e^(-2b) (4 kappa)^(-4). That twin therefore fails every power clause with theta > 4. (This bound is PROVED here by hand from row 1948's (5) and (8). It is not in row 1948.) The new family is a different mechanism: two Wilson stiffnesses at a fixed ratio, not a narrow well added to a fixed Wilson coupling.
- Against row 1192: that row already sums two Wilson weights and uses face labels. Its mixed-tile bound (46) discards the broad weights. It therefore needs log B to dominate log b, and it adjusts the mixing weight on each finite box. Row 1953 keeps broad faces by extending the stiff forest to a spanning tree. This gives a mixed-cell bound uniform in b at a fixed ratio R, one action for all volumes, and infinite-volume coexistence. The text cites row 1192 for the shared parts. The novelty claim is accurate.

## 2. One exact block of the actual Wilson action

### 2a. The kernel — HOLDS

- |A_e| >= 3/4 - 6/24 = 1/2. The normalizer z_y does not depend on M by Haar invariance. So D_y(W) = z_y^(-4N) integral of e^(-y(S+E)) dU. Correct.
- Link RP: a coarse cut between two layers of coarse cells is a fine link cut. Non-crossing coarse links use only fine links in their half: detours step at most one site out of the line of centres. Reflection permutes detours. Conditional integration of W given U reduces a coarse test to a fine test. Correct, for link cuts with crossing links omitted from the test algebra, as stated.
- Outside rows 1793 and 1796: with only the middle bond of P_0 varied, A_e = (1 + 3e^(i alpha))/4. A Laurent polynomial of degrees -1, 0, 1 with constant modulus is a monomial. The values 1, -1, (1+3i)/sqrt10 at 1, -1, i exclude every monomial. Correct.

### 2b. (13), D_link and (12) — HOLDS

- Strip bound: |M - P_0| <= 2|A - P_0| and convexity give |M - P_0|^2 <= (1/4) sum over strips of u_p. The text keeps the weaker constant 1. Correct.
- (13): 17 chord terms. Summing over coarse faces gives 2 S_c <= 17(12E + 12S + 2S). The face-incidence claims (one i-strip and one j-strip per fine ij face; one straight tile) are correct. 17 x 7 = 119 and 17 x 6 = 102 <= 119. Correct.
- Tree gauge: 4 x 81 - 80 = 244 free bonds per cell. The reference field U^0(W) gives M_e(U^0) = W_e: both P_0 and each detour cross the interface by exactly one crossing bond. Correct.
- D_link <= 2^22 (S + E): paths of length at most nine; at most 36 swaps; each swap face lies in the cell or the union of the two endpoint cells. 3(36^2 + 3) = 3897 < 2^12; 8 x 81 = 648 < 2^10; 3 x 27 < 2^22 (all exact). Correct.
- Upper integral: split y(S+E) into halves; each free bond gives z_(y/2^23) <= 2(2^23/y)^(3/2). Lower integral: balls of radius 1/(4 sqrt y); only faces crossing two interfaces have a deficit in U^0, nine per coarse face; |M_e(U) - W_e| <= 2(9/4 + 5/4) r = 7r; total y(S+E) <= 18 y S_c + 486N + 49N/8 <= 18 y S_c + 493N. Per-bond ratio 2^(46.5) <= 2^47. 493 + 244 x 47 ln 2 < 2^14 (exact with ln 2 < 0.6932). So (12) holds with the stated constants. Correct.

### 2c. (14) and (15) — HOLDS

On (14), with theta_nu(j) = (alpha/2) sum over mu < nu of (-1)^(j_mu), the mu-nu face (mu < nu) has angle theta_nu(j) - theta_nu(j + e_mu) = +-alpha, because theta_mu does not depend on j_nu. Direction-1 links stay at I. The remainder change is at most 2 x 3N x r_y. Dividing the upper half of (12) by 6N gives (15). Checks (exact): 1/476 - 1/4096 > 1/1024; 2^14/6 <= 2^12; 23 ln 2 <= 2^12. So rho_d <= 1/y for 1/2 <= d <= 2 when y >= 2^23 and r_y <= y/2^12. The summary line "[D_y(W^d)/D_y(I)]^(1/(6N)) <= 1/y for d >= 1/2, y >= 2^23" also holds (exact at y = 2^23; the margin grows with y). Correct.

### 2d. Two fields, (19) and (20) — HOLDS

- W_A has N faces of orientation 12 with deficit 1 - cos 2 alpha. W_D has N faces each of orientations 12, 23, 24 with that deficit. All other faces have deficit zero. Correct. With coefficients 3, -1, -2 at W_A, W_D, I, an **isotropic** one-plaquette head cancels at every alpha.
- Isotropy is without loss of generality. D_y is invariant under coordinate permutations, by the symmetric kernel and gauge invariance. Averaging a decomposition over the 24 permutations gives an isotropic positive head and a remainder whose r_y is not larger. The text writes "homogeneous". It should say isotropic, or add this averaging step. No change to (20).
- Dual bound for J = B_A/sqrt N. For output direction 2, the transverse out and return bonds of each detour cancel at e^(3ik_2) = 1. Column 2 has the factor 1 + e^(ik_2) + e^(2ik_2), so only the 27 aliases with k_2 = 0 survive. Its modulus is at most 3. D(k) >= 1 on 3 aliases and >= 4 on 24. So C <= 1 + (27 + 54)/81 = 2. Independent check: I computed the exact alias sum with the actual stencil. The value is C = 1667/1120 < 2. I also confirmed that the stencil maps fine gradients to coarse gradients (an exact symbol identity). So q(B_A) >= N/C >= N/2. Correct.
- Explicit alpha = 2^(-100), N = 256. Minimizer bound |U - U^0| <= 2^11 sqrt(256) alpha = 2^15 alpha. Angle <= 2 x chord. d_1 = 2^17 alpha. Path Taylor errors: 64 d_1^3 per fine face; |v_e| <= 13/2 d_1^2 (the text uses 25/2); per coarse link 17 x 26 d_1^3 < 512 d_1^3. Total 486 x 64 + 4 x 512 < 2^16. 2^67 alpha^3 < alpha^2/32. So 2 I(W_A) >= (15/32) N alpha^2 and 3 I(W_A) - I(W_D) >= (45/64 - 1/2) N alpha^2 >= N alpha^2/8. All exact. Correct.
- Finite y: balls of angle 1/y have mass >= y^(-3)/(6 pi) >= 2^(-5) y^(-3). Per fine face the change is <= 4/y (u = 1 - Re is 1-Lipschitz in chord). Per pin term <= 4 x (7/2)/y = 14/y. Total 2000N/y. So 0 <= -ln Z(W) - y I(W) <= 2^12 N(1 + ln y) (exact: 2000 + 244 x 5 ln 2 <= 2^12 and 732 <= 2^12). The combination loses at most 3 x 2^12 N(1 + ln y). At y = 2^250, 3 x 2^12 x 256 <= 2^46 (exact), and the ratio y/(1 + ln y) increases. So 8N r_y >= y N alpha^2/16 and r_y >= 2^(-207) y. Correct. The threshold 2^250 is loose. As a guide, the same inequality already holds at y = 2^225.

## 3. Why a bounded nonplaquette remainder fails for local blocks

### 3a. Hypotheses for the side-three map — HOLDS

The Laplace limit gives I(W) = min of (S+E)(., W), since the minimum at W = I is zero. The D_link bound puts every tree-gauged minimizer within O(|epsilon|) of the identity. The Taylor limit gives (16) with s = 1. Colour components separate at second order. Width: for output direction 2 the direction-4 offsets span -1..1 in column 2, -1..0 in column 4 and 0 in columns 1 and 3 (I enumerated the stencil). So w <= 2. Correct.

### 3b. (17), (18) and the complex point — HOLDS WITH CORRECTION

- (17): o(y) remainders make the head values converge to f(d) = I(W^d)/(6 n^4) at every small d. No derivative of the head is used. The tangent limit then gives q(B) = c_n ||d_c B||^2. Correct.
- (18): with e = B - Qa the dual splits into s^(-1) and the fine part. Q*J is orthogonal to fine gradients because Q maps gradients to gradients. It has no k = 0 component, since every alias has first momentum (pi + 2 pi m_1)/l, which is not a multiple of 2 pi. The normalization factor l^(-2) per coefficient is correct. Correct.
- Degree count: A = l^4 + l + w. The n test values z = e^(2 pi i j/(n l)) are distinct and nonzero. If n > 2A the polynomial vanishes. Correct.
- Complex point: sinh(eta/2) = 1 gives cosh eta = 3 and a zero of the coarse factor 6 - z^l - z^(-l). Re D(k_m) >= 4[sin^2(pi/(2l)) - sinh^2(eta/(2l))] > 0 by concavity of sine and convexity of sinh. For l = 3 I confirmed sinh(eta/6) < 1/3 exactly: it is equivalent to 1 + sqrt2 < ((1 + sqrt10)/3)^3, that is 4 + 13 sqrt10 > 27 sqrt2, and squaring gives 248 + 104 sqrt10 > 0. The polynomial equals minus the nonzero product of fine denominators there. Correct.
- **Correction (line 331).** "In our example 2(3^4+3+2) = 172 < 256" compares 2A with 256. The hypothesis of the pole test is on the coarse side: n > 172. On the 4^4 cube, n = 4 and the pole test does not apply. The 4^4 claim rests on the two-field argument of 2d, which does not need the pole test. The sentence should read: "the pole test applies to the side-three map on every even coarse side n > 172; on smaller cubes use the two-field argument."

### 3c. A fixed finite number of steps — HOLDS (sketch)

The split B = Q_k...Q_1 a_0 + sum of Q_k...Q_(j+1) e_j is correct. Each e_j term adds a trigonometric polynomial in the final frequency. The a_0 term keeps the fine denominators, with first momenta (pi + 2 pi m)/(product of block sides), still bounded away from multiples of 2 pi. The same complex point works. The degree bound and the resulting threshold on n are not written down. The text states the joint tangent-rate hypothesis. Acceptable as a sketch.

## 4. Summary and the ARGUED reading

### 4a. Claims beyond proof — HOLDS WITH CORRECTION

The PROVED, CITED, ARGUED and GUESSED labels match the content, with three points.

1. Line 13 and line 377: the power-bound pass needs y above an explicit (C, theta, d_0, R) threshold (item 1h).
2. Line 331: the "172 < 256" sentence (item 3b).
3. Line 283 and line 375: the constant c in r_y >= c y is proved per fixed torus. It is explicit (2^(-207)) only for n = 4. The minimizer bound in 2d grows like sqrt N, so the proof gives no constant uniform in the torus size. The text does not claim uniformity. A reader should not infer it. The text also says correctly that the gap between 2^(-207) y and the budget y/2^12 of (15) is open.

The ARGUED sentence "A class specified only by head slope, tail, reflection positivity and a small remainder can contain the coexisting actions" is in fact proved by items 1-3. The label is conservative, not wrong. The statement "Coexistence alone ... without refuting (iii) in isolation" is correct: (W-par-LF) asserts existence of classes, and the counterexample only constrains how they may be defined.

### 4b. The ARGUED reading — HOLDS WITH CORRECTION

The reading is right within this scope:

- Inputs: bare Wilson actions at large y. Blocks: the explicit side-three map (every even coarse side n >= 4), or blocks in family (16) (finite stencil, soft or hard pin, tangent form (16)) on even coarse sides n > 2(l^4 + l + w). Heads: positive, isotropic, one-plaquette functions, which may depend arbitrarily on y. Remainder norm: r_y, which the weighted C^2 norm of row 1751 dominates.
- In this scope, every head leaves r_y >= c_n y for large y, whatever y' is. So a class whose remainder budget is o(y') cannot contain this image when y' = O(y). The text says y' = y + O(1). That is sufficient but more than needed.

Corrections to the reading:

1. It does not follow for every exact-marginal block. Blocks whose classical tangent rate is not of the form (16) are outside the proof.
2. The proof is for one-plaquette heads only. The head of row 1751 is a linear combination over a finite list Lambda of loop classes. The obstruction is not proved for such a head. (My guess, GUESSED and not checked: the same pole argument excludes any finite-range head, because (16) has the fine denominators and a finite-range head gives a trigonometric polynomial. If so, the lesson is that the leading interaction must be non-local at order y, as the classical block action of row 1479 is.)
3. "Need an order-y non-plaquette leading interaction" is a name for "the budget for the non-plaquette part must be at least c_n y on each torus". Since c_n is not proved uniform in n, a class with budget epsilon y for a small fixed epsilon is not excluded on large tori by this text.
4. (W-par-LF)(i) asks for the release's last-scale actions (or u_y). The obstruction concerns the image of a bare Wilson action. It reaches clause (i) only through u_y, or if the release's actions are themselves of the form treated here.

## Arithmetic record

Exact decisions (all pass): e < 2719/1000 and ln 2 in (0.6931, 0.6932) certified by series; e^3 < 32; 2^3 e^3 2^33 <= 2^41; 1/(384 pi) >= 2^(-11); 2 sqrt2/pi < 2; 65 - 96 = -31; 6400 x 2^(-30) < 2^(-17); the 1/64 and 3/16 bounds; 44/3 < 15; the t* window at log_2 R = 512; 15 - 384 = -369; (4/5)^2/4 >= 1/16; forest surplus on all 64 graphs; the parity and rank counts on all 2^24 - 2 mixed patterns (minimum slack 0); 3897 < 4096; 648 < 1024; 2^46.5 <= 2^47; 493 + 244 x 47 ln 2 < 2^14; the (15) inequalities; the (19)-(20) chain at alpha = 2^(-100); C(B_A) = 1667/1120 exactly; the gradient-to-gradient symbol identity; 2(81 + 3 + 2) = 172; sinh(eta/6) < 1/3 exactly.

VERDICT: HOLDS WITH CORRECTION — the fixed-ratio two-Wilson counterexample is proved and new (exact slope y, tail e^(-yd/R), uniform error 2^(-369) at R = 2^512, two Gibbs states, kink, no strict seed at any a >= 3), and (12), (15), (20) hold with the stated constants; corrections: the power-bound pass needs y above an explicit (C, theta, d_0, R) threshold, the line-331 comparison should be n > 172 (not 256), the head in (20) must be isotropic (WLOG by averaging), and the o(y) reading is proved only for blocks of (16), one-plaquette heads and a per-torus constant.
