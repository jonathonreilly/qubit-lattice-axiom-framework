lead: anthropic/claude-fable-5-2 laptop subagent
Started Sat Nov 28 20:30:19 UTC 2026. Author only, checked by no one.

# CONT rung CT4: design of the scale-chopped chain for the SU(2) purity target (FINISH row 1751)

## 0. Plan (written first; sections are filled as the work goes)

1. Read ladders README, CONT, CARRY, LANGEVIN; row 1749 in full; row 1741 Theorem B; the purity crux card; rows 1418-1437.
2. Design the chain: ultraviolet weak-coupling steps, finitely many order-one steps, strong-coupling infrared.
3. For each order-one step: exact finite statement, inputs, outputs, norms, error entry into log(625/457), step count, cost.
4. Prove or compute exactly the first, smallest piece.
5. Name the step most likely to fail and its cheapest kill test.
6. Ladder update.

Status: steps 1 to 6 done. Sections 1 to 6 below.

## 1. Sources and conventions

Read in full: the brief; ladders README, CONT, CARRY, LANGEVIN, LOOPEQ; row 1749 (`library/gap-largen-cont-fable.md`); the crux card; row 1741 sections 4 to 7 (Lemmas G, H, T, Theorem B, the soft-kernel limit, twins). Read in part: FINISH rows 1418 to 1437 (first 900 characters each; RESULT text of 1418, 1420, 1421, 1424, 1425, 1430, 1431); RESULT text of rows 1464 and 1467 (the release floor); `library/gap-purity-tool-design-fable.md` lines 30-60 and 100-115 ((F0)-(F2), Corollary PUR); wish (Y4) in `library/gap-purity-rh-strategy-fable-check-astra62.md` section 4; `library/gap-blockcrit-opus.md` lines 33 and 198-212 (Lemma D1, the range table). Not read: the Sussman-Alpoge text itself (I use only what rows 1464 and 1467 report about it), row 1746 (LV5, queued, no output file), `library/lit-balaban.md`. No web.

Credit: the weak-coupling steps are Balaban's method as written out by Ethan Sussman and Levent Alpoge (with Claude and Codex as authors of their text). Lemma D1 is by Codex gpt-6-astra (row 814, checked by row 824). The block map, Lemmas G, H, T and Theorem B are row 1741 (unchecked).

Conventions. SU(2) Wilson density exp[beta sum_p (1/2) Re Tr U_p], beta = 4 y, y = g^(-2). A unit quaternion is a point of S^3 in R^4; (1/2) Tr U is its real part; <.,.> is the inner product of R^4. h = log(625/457) (0.31307 on file). L is the release block side (at least 2^40 by rows 1464, 1467). L_c is the block side of a certified step (2, 4, 16; free). Labels PROVED, CITED, ARGUED, GUESSED as in the brief. Scripts: `/private/tmp/claude-501/cont-ct4/exact.py` (fractions only, python3 -I, passes) and `sanity.py` (floats, proves nothing).

## 2. Answers in short

1. The quantity to carry is X(u) = log tr(P_0 T^u) - u log lambda_0. X(u) <= h/2 gives the purity bound ((F1), on file). A block map with an exact fine marginal ((P1) of row 1741) keeps the partition functions, so it keeps X exactly (section 3.1, PROVED for the identity, ARGUED for its use). The budget h is spent once, at the top scale, in one inequality (3.4).
2. The count of steps is not small. With the release calibration the coupling at the release's last scale has y above 2^2800 (rows 1464, 1467). Asymptotic freedom moves y by b log L_c per step, b = 11/(12 pi^2). So there are about 15.53 y dyadic steps between the release and strong coupling: more than 2^2803 (3.2). Almost all are weak-coupling steps below the release's floor. They cannot be certified one by one. They need one parametric step with explicit constants, valid for y >= y_a. The number of certified order-one steps is then k_0 = (y_a - y_s)/(b log L_c) + k_s, linear in y_a. With the release's own constants y_a is above 2^2800 and the chain is not feasible. This is the main finding of the design.
3. One certified step is three finite statements: a fluctuation criterion (G-k), an inclusion (S-k), a locality bound (L-k) (3.3). The certificate holds a list of coefficients and block constants. It never holds the block tensor of row 1418 (3.5).
4. First piece, PROVED (section 4, Theorem 2L): the conditional law of the two fine links of one L_c = 2 block path, in any background and at any stiffness, is a two-spin O(4) law, and for SU(2) its density has no second well: every local maximum is global and the set of maximisers is connected. The U(1) twin has two wells with a barrier that grows with the stiffness. The group is read by one line: the projection of S^(n-1) to a disc is open for n >= 3 and not for n = 2.
5. Step most likely to fail: (G-k) as a statement uniform in all backgrounds (rung LV5). Cheapest kill test: the search for a second well in the next block, one frustrated coarse plaquette (section 5).

## 3. The chain

### 3.1 What is carried: the finite-time correction X

Setting as in `gap-purity-tool-design-fable.md` section 3.1 (hypothesis there, check 1700 reports an operator mismatch in Transfer.lean; I keep it a hypothesis). Z_0(t) = tr(P_0 T^t), 1 + E(t) = Z_0(t)/lambda_0^t, X(t) = log(1 + E(t)).

(X1) ON FILE, (F1): purity(u) >= (1 + E(u))^(-2). So X(u) <= h/2 gives purity >= 457/625. In numbers: E(u) <= 25/sqrt(457) - 1, which lies in (0.169, 0.170) (exact check in exact.py).

(X2) ARGUED. Z_0(t) is the average over the eight centre twists of the partition function of the four-dimensional periodic lattice n^3 x t with a twisted time gluing. And lambda_0 = lim Z_0(t)^(1/t). So X(u) = log Z_0(u) - u lim_t (1/t) log Z_0(t). X is a difference of logarithms of partition functions of the same spatial box with two time extents.

(X3) PROVED (one line, from (P1) of row 1741). Let k_a(V|U) be the kernel of row 1741 section 5.1 on a torus whose sides are multiples of L_c. Then integral k_a(V|U) dV = 1 for every U. So the coarse law with density e^(Phi'(V)), Phi' = log integral e^(Phi(U)) k_a(V|U) dU, has integral e^(Phi') dV = integral e^(Phi) dU, for each twist and each time extent. Hence Z_0(t) of the fine system equals Z_0(t/L_c) of the coarse system for every t that is a multiple of L_c, and X is the same number. No constant is lost: the normaliser z_a is exact and does not depend on the fields or on the box.

Consequence (ARGUED). Blocking costs nothing in the budget. The cost is only in what we know about Phi'. This is why the weak scales must be carried exactly. Two readings, both needed:
- An estimate of log Z at a weak scale k with a local error eps per block gives an error eps times the number of blocks, which is (l L^(K-k))^4/512 and grows without bound. The error does not cancel between log Z_0(u) and u log lambda_0 unless it is the same exact local constant in both. So X must never be estimated at a weak scale. It is transported by the identity (X3) and estimated once, at the top.
- In the Poincare form of Theorem B the gap bound loses the factor theta = a^2 L/gamma_f^2 at every step (row 1741). With more than 2^2803 steps (3.2) any loss per step above the scaling factor gives a rate that is zero in physical units. Theorem B is a tool for the last k_0 steps only.

### 3.2 The groups of scales and the count

Scale covariance (ARGUED): a box of physical side l at cutoff K is a box of side 1 in the unit l. So the account covers every scale at which the running coupling is admissible for it. Rows 1464 and 1467 (HOLDS by 1467) report: for every admissible coupling of the release, y = g^(-2) is above (2^51 L)^100; above 2^9100 at the literal side L = 2^40; above 2^2800 at any side; and the release has no step at order-one coupling. Call this floor y_F.

| Group | Range of y | Tool | Number of steps |
|---|---|---|---|
| R (release) | y >= y_F | the account (CITED through rows 1464, 1467; not reread) | grows with K |
| W (weak band) | y_a <= y < y_F | one parametric step (W-par), not in the release, not on file | (y_F - y_a)/(b log L_c), above 2^2803 for L_c = 2 |
| O (order one) | y_s <= y < y_a | certified steps (S-k), (G-k), (L-k) | k_0 = (y_a - y_s)/(b log L_c) + k_s |
| IR | y < y_s | one strong-coupling statement (E) | 1 |

The count uses one-loop running, dy/d(log scale) = -b with b = 11 N/(24 pi^2) = 11/(12 pi^2) for N = 2 (CITED in kind: the standard one-loop coefficient; no page; it is not proved in this lane for any block map). Exact enclosures (exact.py): 11 log 2/(12 pi^2) lies in (0.0643, 0.0644), and 12 pi^2/(11 log 2) lies in (15.53, 15.54). So a dyadic step moves y by about 0.0644 and beta by about 0.26, and

  n(y_hi -> y_lo; L_c) = (y_hi - y_lo) * 12 pi^2/(11 log L_c)   (GUESSED as a count; one loop).

- Group W: at least 15.53 * 2^2800 > 2^2803 dyadic steps. It is finite and does not depend on K. It is not "a few steps". Row 1749 section 4.4 guessed k_0 of 3 to 6 for the whole middle. That guess counted group O only and took y_a of order one for granted.
- Group O for L_c = 2: about 15.5 per unit of y_a. Examples: y_a = 2 (beta = 8) gives about 30 steps plus k_s; y_a = 100 gives about 1550. For L_c = 16 divide by 4. k_s is the number of steps from the end of perturbative running to (E); GUESSED 2 to 5.
- What fixes y_a: (W-par) must show that y moves down by a definite amount at each step. Let its coupling map be y' = y - b log L_c + r(y) with a proved bound |r(y)| <= C/y. The sign of the motion is proved when C/y < b log L_c. So y_a = C/(b log L_c) at best, and k_0 is about C/(b log L_c)^2 (PROVED arithmetic from the stated form; the form is GUESSED). The true two-loop size of C is small (GUESSED). The provable C is what counts. For the release's expansion it is not below 2^2800 times b log L (rows 1464, 1467: the floor is structural to its cluster range).

Pigeonhole for the physical side (PROVED as arithmetic, conditional on the design). PUR-io asks for infinitely many cutoffs and one l. Suppose that for every K in an infinite set the action at the entry of group W lies in one bounded set, and that each step moves y down by between delta_1 > 0 and delta_2. Then the first step index k*(K) at which y enters the window [y_a, y_a + delta_2] lies in a finite set. So infinitely many K share one k*. Take l = 512 u' L_c^(k* + k_0). So the chain needs no rate in K at its entry (no CA3), only a K-uniform bounded entry set. CARRY in rate form is needed for the all-late form of the seed, not for PUR-io through this chain. (Whether the account gives a K-uniform entry set in the norm of 3.3 is not checked here.)

### 3.3 One order-one step: the exact finite statements

Objects. T_k is the coarse torus after k certified steps. An effective action is a smooth, gauge and centre invariant function Phi on SU(2)^(links of T_k). Fix a finite list Lambda of loop classes (closed lattice paths in a window, up to the lattice symmetries) and write

  Phi = sum_{gamma in Lambda} c_gamma w_gamma + R,   w_gamma = sum over the copies of gamma of (1/2) Tr U_gamma,   R = sum_X R_X,

where X runs over connected link sets and R_X depends only on the links of X.

Norms. For the remainder: ||R||_kappa = sup_link sum_{X containing the link} e^(kappa |X|) ||R_X||_(C^2), with the C^2 norm on the product of spheres. The C^2 part is needed because (G-k) and Lemma H of row 1741 read first and second derivatives. For the head: the sup norm on the coefficient box. The ball is

  B_k = { Phi : c in C_k (a box with rational ends in R^Lambda), ||R||_kappa <= rho_k }.

The step map is the map of row 1741 with stiffness a_k and side L_c: (T Phi)(V) = log integral exp[Phi(U) + 2 a_k sum_c Re Tr(V_c^* W_c(U))] dU. By (X3) it is exact for X.

The three statements for step k. Each is a finite list of rational inequalities once the hand lemmas named below are proved.

- **(G-k) fluctuation criterion.** Data: a cover of the fine links by translates of finitely many blocks B; numbers p_B > 0; numbers q_(B,B') >= 0 for the pairs within a finite range. Claim: for every Phi in B_k, every V, and every state of the links outside B, the conditional law of the links of B has Poincare constant at least p_B; the mixed second derivatives of the fluctuation action between B and B' are at most q_(B,B') in operator norm; and

    gamma_k := min_B ( p_B - sum_{B' != B} q_(B,B') e^(kappa_f d(B,B')) ) > 0.

  Output: the fluctuation law has Poincare constant at least gamma_k and its covariances decay at rate kappa_f, for every V. Hand lemma needed, not on file in this form: (BC) a block criterion that turns these inputs into the output (an Otto-Reznikoff type criterion; from memory, UNVERIFIED, no reference read; the lane has the Dobrushin form, Theorem R of `gap-blockcrit-opus.md`, at strong coupling). Inputs p_B: Lemma D1 gives p = 3 for one link (on file, checked). For the two-link path block, section 4 gives the qualitative statement; the number is open (rung CT4b below).
- **(S-k) inclusion of the head.** Data: a box C_(k+1). Claim: for every Phi in B_k the head coefficients of T Phi lie in C_(k+1). The head coefficients are conditional cumulants of the block loops under the fluctuation law (Lemma H of row 1741 gives the first two: D Phi' = E[D Psi | V], D^2 Phi' = E[D^2 Psi | V] + Var(D Psi | V)). Certificate: two-sided bounds on these conditional expectations at finitely many reference backgrounds, from positivity and the Schwinger-Dyson equations of the joint law, which is polynomial ((P4) of row 1741), as exact rational dual certificates; plus a Lipschitz bound in the background and in Phi (Theorem CT of row 1749 with the coupling replaced by the coordinates of B_k) to cover the box and all V.
- **(L-k) locality of the remainder.** Claim: rho_(k+1) >= q_k rho_k + delta_k, where q_k and delta_k are computed from gamma_k, kappa_f, a_k, L_c. Hand lemma needed, not on file: (LOC) decay of the fluctuation covariances gives the tree decay of T Phi with these constants (row 1741 Lemma G gives the covariance decay from a gap; the passage to the C^2 polymer norm of log-integrals is not written anywhere in the lane).
- **(E) end.** B_(k_0) lies in D_IR = { ||Phi||_kappa <= eps_0 }, and for Phi in D_IR on the torus n'^3 x u' with n' = 512 u': X <= 512^3 u'^4 omega(eps_0, kappa)^(u'), from wrap-around polymers only. Hand lemma needed: (IR-X), a polymer bound for the finite-time correction at effective strong coupling. On file for the Wilson action only: Theorem DOB and Theorem SH of `gap-vmf-lip.md` (checked by row 790), beta < 2/9, another aspect ratio. Not on file for a ball of effective actions.

Inputs and outputs of step k in one line: input B_k; output B_(k+1), gamma_k, kappa_f; used by step k+1 and by (E). The parametric step (W-par) is the same triple with y as a parameter: B(y) with rho(y) a fixed function, T(B(y)) inside B(y') with y - delta_2 <= y' <= y - delta_1, for all y >= y_a.

### 3.4 How the errors enter the budget log(625/457)

One inequality spends the budget (PROVED arithmetic given (X1), (X3), (E)):

  X(u) = X_top(u') <= 512^3 u'^4 omega^(u') <= h/2.

Example (exact.py): with omega = 1/e the product 512^3 u'^4 e^(-u') is below 1/7 at u' = 35 and not at u' = 34, and 1/7 < h/2. So the top torus has time extent about 35 correlation lengths and spatial side 512 times that. This agrees in kind with the estimate m l of about 12,000 of row 1672 (GUESSED there).

The step errors do not add up inside h. They add up inside the distance from the top ball to the edge of D_IR:

  width_(k+1) <= Lambda_k width_k + delta'_k (head, coupling direction),   rho_(k+1) <= q_k rho_k + delta_k (remainder),

and (E) needs centre + width_(k_0) + rho_(k_0) <= eps_0. Here Lambda_k >= 1: the coupling direction is not contracted. In group W the product of the Lambda_k is bounded when Lambda_k - 1 <= C'/y_k^2, because sum_k y_k^(-2) <= 1/(b log L_c y_a) (PROVED arithmetic; the form of Lambda_k is GUESSED). In group O the flow speeds up and Lambda_k > 1. So an early tolerance delta'_j is multiplied by the product of the later Lambda_i, and the tolerances must shrink towards the weak end. Each certificate must also resolve the motion of y, 0.0644 per dyadic step, against its own width: for the U(1) twin the motion is zero. A certificate of width above 0.0644 in y cannot tell the two groups apart.

In the terms of (Y4): the law is the Wilson law on the box n^3 x u; the observable is X; the reference is 0; the gain is the decay omega^(u'); the loss is the volume factor 512^3 u'^4; the spending inequality is the display above; the whole neutral sum is held, because X is a trace. The alternative consumer ExpClusters needs no h; Theorem B then serves, with its loss theta^(k_0) over group O only.

### 3.5 Cost of one certificate, trusted base, and why it is smaller than the step of rows 1418-1437

Row 1418 (checked by 1420) sized a dense block tensor: bond rank at least 67 at beta = 2, about 13 PB for one site, and a scalar-radius certificate whose relative radius cannot shrink. Rows 1421 to 1431 then found no signed four-dimensional decrement in three readings of the normalised 2^4 block.

This design differs in four ways (ARGUED):
1. It never represents the block tensor or the blocked law. It bounds finitely many conditional expectations and block constants. Size of one certificate: |Lambda| head intervals (GUESSED 10 to 100 loop classes), the block constants p_B, q (GUESSED under 100 numbers), and the dual certificates for the head (GUESSED 10^4 to 10^6 rationals each). Under 1 GB; hours, not petabytes. These sizes are guesses. No certificate was built.
2. The quantity X is carried by an identity, so no norm of the block tensor has to contract. Row 1418's obstruction (relative radii add over leaves) is an obstruction to tracking the tensor.
3. The group enters through the head coordinate y, by the sign of its motion, and through (G-k) (section 4), not through a signed coefficient of one block. Rows 1421 to 1431 looked for the sign in one normalised block and check 1431 found that the reference decides the verdict there.
4. The same certificate format serves a whole interval of y by Theorem CT of row 1749, so similar steps share work.

Trusted base: the Lean kernel for the rational arithmetic (sum-of-squares and dual-certificate identities, interval ends); hand proofs, each to be checked by the other provider, of (X3), Lemmas G, H, T of row 1741, (BC), (LOC), (IR-X), Lemma D1, Theorem 2L. No floats in any proof step.

What is not smaller: the number of certificates, k_0 = (y_a - y_s)/(b log L_c) + k_s, and the precision. A dual certificate must enclose block expectations to better than the motion per step, a few percent of beta at beta between 2 and 8. Whether positivity bounds reach that precision for conditional block laws is GUESSED, not known.

### 3.6 Pre-filter of the crux card, and the twins

(Q1) Two laws: the fine law at scale k and its exact blocked law at k + 1. (Q2) The coupling is of order one in group O; the small parameter is replaced by exact certificates on a ball. (Q3) The sign line is y' < y in (W-par) and (S-k). For weak 4D compact U(1), y' = y and the trajectory never reaches the window; (E) fails. For 5D SU(2) at weak coupling the classical scaling moves y the other way. For 3D compact U(1) the trajectory reaches strong coupling, as it must. None of these four lines is proved here. (Q4) Loss per scale: zero in X; the number of scales is 3.2; the budget is 3.4; the whole neutral sum is held.

Twin test of the pieces that are proved: (X3) holds for every compact group, so it reads no group; it must not. Theorem 2L (section 4) is false for the U(1) twin and true for SU(2); its proof shows the line.

## 4. First piece: the two-link block has one well for SU(2) and two for U(1)

### 4.1 The law

Take L_c = 2. A coarse link c has a path of two fine links U_1, U_2. In the joint law of the tower each term of the action contains each link at most once ((P3) of row 1741), and two links on one straight path share no plaquette. So, given all other links of all levels, the two links have the density exp F with

  F = <f_1, U_1> + <f_2, U_2> + a' Re(conj(V) U_1 U_2),

where f_1, f_2 in R^4 are sums of staples (any vectors can occur), V is the coarse link and a' >= 0 is the stiffness in these units. Since Re(pq) = <p, conj(q)>, the last term is a' <U_1, V conj(U_2)>. Put u = U_1 and w = V conj(U_2). The map U_2 -> w is an isometry of S^3 and <f_2, U_2> = <g, w> for a vector g with |g| = |f_2|. So

  F(u, w) = <f, u> + <g, w> + a <u, w>,   u, w in S^(n-1), n = 4, f, g in R^n arbitrary, a >= 0.

This is a two-spin O(n) model in two arbitrary fields. For the U(1) twin the same steps give n = 2. The background enters only through f, g. Large fields are large or misaligned f, g.

### 4.2 Theorem 2L

**Theorem 2L. PROVED (by hand, author only).** Let n >= 3, f, g in R^n, a >= 0, and F as above on S^(n-1) x S^(n-1).
(i) Every local maximum of F is a global maximum.
(ii) If n >= 4, the set of global maximisers is connected.
(iii) For n = 2, (i) and (ii) fail: with f = a e_1, g = -a e_1, a > 0, F has exactly two global maximisers, with value 3a/2, and every path between them passes a point where F <= a.

*Proof.* If a = 0 the two spins are independent and each factor is a linear function on a sphere; (i) and (ii) are clear. Let a > 0.

Step 1 (reduction to one spin). Put G(u) = max_w F(u, w) = <f, u> + |g + a u|. Let (u, w) be a local maximum of F with g + a u != 0. A linear function w' -> <g + a u, w'> on a sphere has one local maximum, at w = (g + a u)/|g + a u| =: w^(u). So w = w^(u), and w^ is continuous near u. For u' near u, G(u') = F(u', w^(u')) <= F(u, w) = G(u). So u is a local maximum of G.

Step 2 (concavity on a disc). Choose a plane P of dimension 2 that contains f and g. Let pi be the orthogonal projection to P and D the closed unit disc of P. Since |u| = 1, |g + a u|^2 = |g|^2 + a^2 + 2a <g, pi u>. So G = H o pi with

  H(p) = <f, p> + sqrt(|g|^2 + a^2 + 2a <g, p>),   p in D.

The radicand is affine in p and at least (|g| - a)^2 >= 0 on D. So H is concave and continuous on the convex set D.

Step 3 (the line that reads n). Let n >= 3 and let u be a local maximum of G, p = pi u. Every p' in D near p is the projection of a point u' of the sphere near u: fix a unit vector q in the complement of P, which is not zero because n >= 3 (take q along u - p if u is not in P), and put u' = p' + sqrt(1 - |p'|^2) q. Then u' -> u as p' -> p. So p is a local maximum of H on D. A local maximum of a concave function on a convex set is global. So G(u) = max G, and F(u, w) = max F. For n = 2 the sphere projects onto the boundary circle only, and this step fails.

Step 4 (the excluded points). By the symmetry of the two spins, Steps 1 to 3 also apply when f + a w != 0. Let g + a u = 0 and f + a w = 0. Then F(u', w') = a <u' - u, w' - w> - a <u, w>. Take a unit q orthogonal to u and w (n >= 3) and u' = cos(t) u + sin(t) q, w' = cos(t) w + sin(t) q. Then <u' - u, w' - w> = (cos t - 1)^2 <u, w> + sin^2 t > 0 for small t != 0. So (u, w) is not a local maximum. This proves (i).

Step 5 (connected). A continuous map from a compact space onto a connected space, with connected fibres, has a connected domain (if the domain were a disjoint union of two nonempty closed sets, each fibre would lie in one of them, and the two images would be disjoint closed sets covering the target). The set M_D of maximisers of H on D is convex. The set M of maximisers of G is the preimage of M_D under pi; its fibres are spheres of dimension n - 3 or points, connected for n >= 4. So M is connected. The maximisers of F project onto M with fibre a point (g + a u != 0) or the whole sphere (g + a u = 0). So the set is connected. This proves (ii).

Step 6 (n = 2). Write u = (cos t, sin t), w = (cos s, sin s), f = a e_1, g = -a e_1. Then G(t) = a cos t + a |u - e_1| = a cos t + 2a |sin(t/2)|. For t != 0, G'(t) = a sin t (a/|g + a u| - 1), which vanishes only at t = pi and at |g + a u| = a, that is cos t = 1/2. At t = 0, G has a corner and a local minimum. G = 3a/2 at cos t = 1/2, G = a at t = 0 and at t = pi (exact.py checks these values with fractions on a grid of rational pairs (c, a), in the general form f = c e_1, g = -c e_1, c < 2a: barrier c^2/(2a) for c <= a and (2a - c)^2/(2a) for a <= c < 2a). So the maximisers are t = +-pi/3, each with its unique w. A path between them passes t = 0 or t = pi, where F <= G <= a. QED

Float sanity run, not a proof (sanity.py, alternating exact maximisation from 12 random starts, 300 random (f, g, a) per n, half of them frustrated): n = 2 gave two distinct limit values in 101 cases; n = 4 in 0 cases (spread 5e-16); n = 3 in 2 cases with relative spread 1.6e-3, which was slow convergence: the n = 3 rerun with 15 times more iterations gave 0 cases (spread 3e-16).

### 4.3 What Theorem 2L gives and what it does not

- It gives the first instance of (G-k) in qualitative form: in the smallest block that contains a block-path term, no background and no stiffness produces a second well for SU(2). The same block for U(1) has a second well with barrier a/2 at f = -g = a e_1, so the Poincare constant of the U(1) block is not uniform in the background (ARGUED from the barrier by the standard two-well test function, as in the separation test of row 1709; the exponential bound is not written out here).
- It does not give a number. The statement needed in (G-k) is p_2 := inf over (f, g, a) of the Poincare constant of the two-spin law on S^3 x S^3, p_2 > 0. This is open. GUESSED: p_2 is about 1. Reason: for f = g = 0 and large a the law lives near the diagonal sphere of radius sqrt 2, eigenvalue 3/2; for f = -g = c e_1 with cos t* = c/(2a) and large stiffness it lives near a 2-sphere of radius sqrt 2 sin t*, eigenvalue 1/sin^2 t* >= 1.
- Two tools on file do not give p_2. Lemma T of row 1741 with gamma_f = 3 (Lemma D1) loses a^2/gamma_f^2 and tends to zero as a grows. The weighted curvature bound, gap >= inf [Ric - Hess F + (s Laplacian F + s(1 - s)|grad F|^2)] for the weight e^(-sF), gives 2 for one link at s = 1/3 (identity checked in exact.py for S^n, value n - 1; Lemma D1 is sharper there) but for two links the cross term -2a<xi, eta> forces s <= 1/(3a). So a number for p_2 needs a weight that separates the relative from the common motion. That is rung CT4b.
- It reads the dimension of the group sphere, not the dimension of space-time. The same statement holds for the block path in 5D. It is a statement about one block. It is an input to (G-k), not a carry.

## 5. The step most likely to fail, and its cheapest kill test

**The step: (G-k) as a statement for every background (rung LV5), in the steps where the kernel is stiff.** Reasons (ARGUED):
- Row 1741 PROVED that soft kernels return less than they are given. So a useful tower has stiffness of order one or more, in group O and in all of group W.
- With a stiff kernel a rough coarse field V frustrates the fine field. If some block has two wells at some background, with a barrier B, the block constant p_B is at most of order e^(-B), and B grows with the stiffness. In group W the stiffness is of order y, up to 2^2800. Then (G-k) is false there as a sup statement, and (W-par) must treat such backgrounds as a polymer gas (Balaban's large-field method). In group O the stiffness is of order one and the activity e^(-cy) of such a gas is not small. So the chain needs group O to have no deep second wells at all, or it has no small parameter there.
- Compactness alone gives nothing useful: by the bounded-perturbation comparison (Holley-Stroock; CITED from memory, no page read) every block has p_B >= 3 e^(-osc F_B), but (G-k) needs p_B above the sum of the couplings q, which are of order beta. On file: every single-link criterion fails for beta >= 1/3 (`gap-blockcrit-opus.md` range table, checked by row 829). So blocks with constants of order one are necessary.
- The U(1) twin has two wells already in the two-link block (Theorem 2L (iii)). SU(2) has none there (Theorem 2L (i), (ii)). So the smallest instance passes for SU(2) and reads the group. The next instance is undecided.

**Cheapest kill test (CT4c).** The block of one coarse plaquette for L_c = 2: its four coarse links, the eight fine links on their paths, and the fine links inside. Fix the four coarse links with holonomy -1 (centre frustration) and with holonomy near -1; fix outer staples as free parameters. Question: does the fine block action have a strict local maximum that is not global, or two components of maximisers, at some background and stiffness? Method: float search for candidates (minutes), then an exact check of a candidate at a rational point (gradient zero in exact arithmetic, Hessian negative definite by exact minors). Verdicts:
- A second well with a barrier that grows with the stiffness: (G-k) fails in sup form at this block. The chain then has no route through group O with stiff kernels, and Theorem B must change to an L^2 or polymer form with a named small parameter. This would kill the design in its present form.
- No second well up to this block: go to CT4b (the number p_2) and to the block criterion (BC).
For U(1) the same block with flux pi has the two fine minimisers +-pi/4 per fine plaquette (ARGUED); the SU(2) minimisers are joined through the colour directions if the mechanism of Theorem 2L, Step 3, persists (GUESSED). The test decides this.

**Second risk, of a different kind: (W-par).** It is not likely to be false. It is likely to be out of reach: k_0 is linear in y_a, and the only weak-coupling step on file (the release) has y_a above 2^2800. No kill test is cheap. The first measurement is the constant C of 3.2 for the block map of row 1741 in the small-field region alone. If that C already gives y_a above about 10^3, group O has more than 10^4 dyadic certificates.

## 6. Ladder update

Proposed changes to `library/ladders/CONT.md` (the lead copies them):

| Rung | Statement | Status after this row | Label | Next |
|---|---|---|---|---|
| CT4 | Design of the scale chain for the SU(2) purity target | done (unchecked): carry X by the exact-marginal identity (X3); groups R, W, O, IR; step triple (G-k), (S-k), (L-k); end (E); budget spent once at the top; count n = (y_hi - y_lo) 12 pi^2/(11 log L_c), group W above 2^2803 dyadic steps with the release floor; k_0 linear in y_a | (X3) PROVED; design ARGUED; counts GUESSED (one loop) with exact constants | other-provider check of (X3), 3.2 and Theorem 2L |
| CT4a | Two-link block: no second well for SU(2), two wells for U(1) (Theorem 2L) | PROVED by hand, author only | PROVED | check |
| CT4b (new) | The number p_2 = inf over (f, g, a) of the Poincare constant of exp(<f,u> + <g,w> + a<u,w>) on S^3 x S^3; show p_2 > 0 with a value | open; GUESSED about 1 | | proof, checked |
| CT4c (new) | Kill test: second-well search in the frustrated coarse-plaquette block, L_c = 2 | open | | exact check of any candidate |
| CT4d (new) | Hand lemmas (BC), (LOC), (IR-X) of 3.3, each as one statement with constants | open; none on file in the needed form | | proof rows |
| CT4e (new) | (W-par): the constant C of the coupling map of the row-1741 block step in the small-field region; y_a = C/(b log L_c) | open | | sizing row |

Other ladders. LANGEVIN LV5: Theorem 2L is its two-link instance at N = 2 (no second well); it gives no constant. CARRY: for PUR-io through this chain the entry needs a K-uniform bounded set and the pigeonhole of 3.2, not CA3; this claim is ARGUED and conditional on the design. Row 1749's guess "k_0 of order 3 to 6" (its section 4.4) should be read as a guess for k_s only.

Open items by name: (W-par) and its constant C; (BC); (LOC); (IR-X) for a ball of effective actions at aspect 512; p_2; the coarse-plaquette second-well test; the precision of dual certificates for conditional block expectations; the hypothesis on the transfer operator behind (X1), (X2) (check 1700); whether the account gives a K-uniform entry set in the norm of 3.3. Nothing here is checked by another provider. Nothing here is Lean-checked.

RESULT: CT4 designed (ARGUED), one piece PROVED, unchecked. Carry X = log tr(P0 T^u) - u log lambda0: exact-marginal blocking preserves it exactly (PROVED), so the budget log(625/457) is spent once at the top, X <= 512^3 u'^4 omega^u' <= h/2. Count: 15.53 dyadic steps per unit of g^-2 (exact enclosure; one-loop GUESSED); the release floor g^-2 > 2^2800 leaves over 2^2803 weak steps needing one parametric step with explicit constants; certified order-one steps k_0 are linear in its threshold y_a; infeasible with release constants. Step = fluctuation criterion, head inclusion, locality; no block tensor stored. Theorem 2L PROVED: the two-link block law is a two-spin O(4) model with no second well for SU(2); U(1) twin has two wells, barrier a/2. Most likely failure: background-uniform fluctuation gap; kill test: second-well search in the frustrated coarse-plaquette block.
