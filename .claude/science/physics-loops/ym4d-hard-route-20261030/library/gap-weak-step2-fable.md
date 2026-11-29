# Weak-coupling step, second attempt (FINISH row 1859, Fable twin)

Status: done 2026-11-29 (author only: Claude Fable 5.2; not checked by another model). Pinned commit f51446324.
Independent twin of row 1855. The file of row 1855 was not read.

Credit. The block-averaging step and the renormalization method are Tadeusz Balaban's. The account and the Lean release are by Ethan Sussman and Levent Alpoge (with Claude and Codex as authors of their text). Theorem 7.1 of Carbon round 2 is the direct input of section 4. Rows 1751, 1793, 1796, 1799, 1842 and 1847 are reused.

## Summary

- **No new weak floor is proved.** The weak endpoint of the band stays the existential release floor y_F. I did not prove a repeatable weak step with an explicit floor.
- **PROVED (hand).** Lemma A: a cell-averaged block with a polar kernel is an exact marginal, so it carries X and every twisted partition function with zero loss, at every coupling. Lemma T: in the abelian quadratic model the cell-averaged coarse field strength is a weighted mean of the fine field strength, and the fine action at y dominates the coarse action at L^(d-4) y, at every momentum, for every field. Lemma T2: with a soft kernel of strength a the coarse quadratic form lies between y' D (1 + y' D/a)^(-1) and min(delta-kernel form, a). Lemma N: a non-linear, non-abelian form of the same domination for averaged L x L loops.
- **What the lemmas settle.** They explain all the FLOOR no-go rows by one formula: a kernel of fixed strength a caps every local readout at a. They give a design rule: the kernel noise costs at most 16 y^2/a per step in a local readout, so a >= 250 y^2 keeps it below a quarter of the asymptotic-freedom decrement. They do not read the group. They are tree-level facts.
- **Where the proof of the step stops.** At three estimates that need explicit constants: the background-uniform fluctuation bound (E1), the large-field bound after the first step (E2), and the remainder constant of the coupling map (E3). Section 6 writes them.

## 0. Plan (written first)

1. Read the crux card, the band ledger, the SU(2) ladder, rows 1841, 1842, 1846, 1847, 1850, the STEP-1 files and Carbon round 2 section 7.1.
2. State what a "repeatable weak step with a floor" must contain.
3. Choose a construction: a cell-averaged block, because Theorem 7.1 of Carbon round 2 keeps the coupling at tree level for it.
4. Prove what can be proved; label each claim PROVED, CITED, ARGUED or GUESSED.
5. Give the U(1) twin, the 5D SU(2) reading and the K7 reading of each claim.
6. Report the floor as a number. Write the "Ladder update" section and the RESULT line.

Plan check: steps 1 to 6 done. Step 4 gave supporting lemmas only. Step 6 reports no new number.

## 1. Sources read, and what the floor is

Read in full: `library/gap-purity-crux-card.md`; `library/ladders/README.md`, `SU2.md`, `FLOOR.md`; `library/gap-band-ledger-opus.md` with its updates; `library/gap-weak-step-fable.md` (row 1847); `library/gap-crux-carbon2.md` section 7.1; `library/gap-cont-ct4-fable.md` section 3 (row 1751). Read in part (headings, the twin and endpoint sections, the ladder updates, the RESULT lines): rows 1841, 1842, 1846, 1850, the Grok check of row 1847, the three STEP-1 files, the checks of rows 1766, 1796, 1799 and of Carbon round 2. I rely on those partial reads only for the CITED lines below.

CITED facts used.

- (C1) Row 1751 (X3), check 1752 HOLDS: an exact-marginal block step preserves X = log tr(P_0 T^u) - u log lambda_0 exactly.
- (C2) Band ledger section 5.2: the weak endpoint moves when a parametric step (W-par) is proved: a class B(y) that contains the actions reached from Wilson, closed under one exact-marginal step, with y - delta_2 <= y' <= y - delta_1 for y >= y_a, constants explicit.
- (C3) Row 1847 with the Grok check: the release's step form needs x > 2^2881 with any constants and x > 2^8089 with its constants.
- (C4) Rows 1841, 1846, 1850: on the calibrated trajectory at fixed physical side, sqrt(beta_K)/n tends to 0 and the box coupling is of order one (check 1831). So no fixed-box weak estimate applies there.
- (C5) Check 1831: the STEP-1 coefficient 11 log L/(8 pi^2) is a limit g -> 0 at a fixed box first. It is not a step at a fixed coupling.
- (C6) Rows 1793, 1796 (checks 1795, 1798): no finite repeat threshold for straight dyadic maps and for kernels with fixed-law central pins, for local readouts. Row 1799 (check 1803): a star block has floor 1/2, but its decrement is tunable and is the same for U(1) and 5D.
- (C7) Carbon round 2, Theorem 7.1 part 1: in a one-cell quadratic model, y'_Bal(d, L_c) = L_c^(d-4) y. I read its proof (Cauchy-Schwarz). The Opus check of Carbon round 2 does not list Theorem 7.1 in its RESULT line, so I treat it as author-only and prove my own form (Lemma T) on the full torus.

**What "the weak floor" is (ARGUED).** On the trajectory the readout has no weak regime (C4). The weak side exists only in the scale coordinate: the first block steps from the bare Wilson law at beta_K, where the effective coupling y is large. X is carried exactly through them (C1). What a weak step must supply is knowledge of the blocked action: a K-uniform class at the scale where y = y_a. The release supplies this down to y_F, existential. A new floor y_a < y_F needs (W-par) with explicit constants. This is ultraviolet stability with explicit constants. It is the size of Balaban's programme, not of one lemma.

## 2. Pre-filter of the crux card for the construction

- (Q1) Two laws: the law at one scale and its exact cell-averaged marginal at the next.
- (Q2) The coupling in the key step is the running y >= y_a, not the bare coupling. Nothing replaces the small parameter 1/y; the step is perturbative. The order-one part is left to the band.
- (Q3) The sign line is y' <= y - delta_1 with delta_1 > 0 in (W-C) of section 5. Its source is the one-loop coefficient 11 N/(24 pi^2) with N = 2 in d = 4 (CITED in kind; not proved here for this block map). U(1) twin: the coefficient is 0, so y' = y. 5D SU(2): the tree factor is L (Lemma T), so y' > y. Gapped 3D compact U(1): the tree factor is 1/L, so y' < y, as it must. The tree parts are PROVED in section 4. The one-loop sign is not proved here.
- (Q4) Loss per scale in X: zero (Lemma A). Number of scales: (y_F - y_a)/(b log L) with b log 2 = 11 log 2/(3 pi^2), about 0.2575 in beta units. The budget log(625/457) is spent once, at the exit. The whole neutral sum is held.

## 3. The construction and its exactness

**Setting.** d >= 2. Fine torus Lambda with all periods multiples of L >= 2. Coarse torus Lambda' = Lambda/L. For a coarse site y (a fine site with coordinates in L Z) the block is B(y) = y + [0, L)^d. For x in B(y), Gamma(y, x) is the lattice path from y to x that moves first in direction 0, then 1, and so on. It stays in B(y). For a coarse link c = (y, mu) put

  W_c(U) = L^(-d) sum over x in B(y) of U(Gamma(y, x)) U([x, x + L e_mu]) U(Gamma(y + L e_mu, x + L e_mu))^(-1).

Here U(path) is the ordered product and [x, x + L e_mu] is the straight path. This is Balaban's block average, written with matrices. For SU(2), W_c is a mean of unit quaternions. So W_c = r_c W^_c with 0 <= r_c <= 1 and W^_c in SU(2), when r_c > 0.

**The kernel.** For 0 < a < infinity,

  k_a(V | U) = product over c of exp(a tr(V_c^* W^_c(U)))/z_a,  z_a = integral over SU(2) of exp(a tr V) dV.

For a = infinity, k is the point mass at V = W^(U). The polar part is used on purpose. Row 1741 (P1) notes that a sum of paths is not unitary and its normaliser then depends on U. The polar part repairs (P1). The polynomial property (P4) of row 1741 is lost. I do not use it.

**Lemma A (exact carry for the cell-averaged step). PROVED, given the cited cylinder form of the twists.**

1. The set {r_c = 0 for some c} has Haar measure zero.
2. integral k_a(V | U) dV = 1 for every U outside that set, for every a in (0, infinity].
3. For every bounded measurable Phi, the coarse density e^(Phi'(V)) = integral e^(Phi(U)) k_a(V | U) dU has integral e^(Phi') dV = integral e^(Phi) dU.
4. Let sigma be the multiplication by -1 of every link in a spatial direction i that crosses a fixed hyperplane x_i = m L - 1/2. Then W_c(sigma U) = -W_c(U) if c is a coarse link in direction i that crosses the coarse hyperplane, and W_c(sigma U) = W_c(U) otherwise. So the block map sends sigma-quasi-periodic fine fields to sigma'-quasi-periodic coarse fields, and each of the eight twisted partition functions of the card is preserved, for every time extent divisible by L.
5. Hence Z_0(t) of the fine system equals Z_0(t/L) of the coarse system, and X and the two-period purity readout are the same numbers. The loss is zero. This holds at every coupling and can be repeated without limit.

*Proof.* 1. det W_c is a real-analytic function on the connected analytic manifold SU(2)^(links). It equals 1 at U = 1. So its zero set is a proper analytic subset, and it is null. 2. Haar measure is invariant: integral exp(a tr(V^* W^)) dV = z_a. For a = infinity the statement is trivial. 3. Fubini with 2. 4. Each term of W_c is a product along one path. The two contour pieces stay inside one block each, and the hyperplane lies between blocks, so they contain no flipped link. The straight piece runs L steps in direction mu from a point of B(y). If mu = i it crosses the planes x_i = j - 1/2 for exactly L consecutive j, so it crosses x_i = m L - 1/2 exactly once when the coarse link c crosses the coarse plane, and never otherwise. If mu is not i it contains no link of direction i. So every term of the mean changes by the same sign. The map also commutes with translations by L. By Carbon round 2, Lemma 2.1 (CITED; its check reports HOLDS against the Stage0 conventions), each twisted partition function is an untwisted Wilson integral over quasi-periodic fields on the time cylinder. The plane of sigma can be put on a block boundary because -1 is a gauge transformation on a slab. Then 3 applies to the quasi-periodic integral. 5. Sum 4 over the eight twists; X is a function of the numbers Z_0(t). QED.

**Reading of Lemma A.** The brief asks for a step that carries a signed bound on the readout from one scale to the next, constants fixed before the cutoffs. Lemma A is such a step with no floor and zero loss. It is not what moves the band. It is true for every compact group, every dimension and every weight (K7 included), so it reads nothing. The content of a weak step is the description of Phi'.

## 4. Tree level: exact statements for the cell-averaged block

The abelian quadratic model. Real link fields theta on Lambda, F = d theta, fine action S_y(theta) = (y/2) sum over fine plaquettes of F^2. Block map (the linearisation of section 3):

  (Q theta)(y, mu) = L^(-d) sum over x in B(y) of [theta(Gamma(y, x)) + theta([x, x + L e_mu]) - theta(Gamma(y + L e_mu, x + L e_mu))].

Write d' for the coarse curl and F' = d' Q theta. Let tri(s) = s + 1 for 0 <= s < L, tri(s) = 2L - 1 - s for L <= s < 2L - 1, and 0 otherwise.

**Lemma T (pointwise tree domination). PROVED (hand); the identities were also confirmed with exact integers.**

1. Q is gauge covariant: (Q d lambda)(y, mu) = lambda(y + L e_mu) - lambda(y).
2. For every theta and every coarse plaquette (y; mu, nu),

  F'(y; mu, nu) = sum over z of omega_y(z) F_(mu nu)(z),  omega_y(z) = L^(-d) tri(z_mu - y_mu) tri(z_nu - y_nu) 1[z_rho - y_rho in [0, L) for rho not in {mu, nu}].

 The weights are non-negative, sum over z of omega_y(z) = L^2, and sum over coarse y of omega_y(z) = L^(2-d) for every z.
3. For every theta and every plane (mu, nu): sum over coarse y of F'(y; mu, nu)^2 <= L^(4-d) sum over z of F_(mu nu)(z)^2. Hence

  S_y(theta) >= S'_(y')(Q theta),  y' = L^(d-4) y,

 where S'_(y') is the coarse quadratic action with coupling y'. Equality holds when F is constant.
4. So the delta-kernel tree action S_delta(v) = min{S_y(theta) : Q theta = v} obeys S_delta(v) >= (y'/2) |d' v|^2 for every coarse v, at every momentum. On a field of uniform flux it is an equality. In d = 4 the factor is 1 for every L.

*Proof.* 1. In Q d lambda each term telescopes to [lambda(x) - lambda(y)] + [lambda(x + L e_mu) - lambda(x)] - [lambda(x + L e_mu) - lambda(y + L e_mu)]. 2. Add the four coarse links of the plaquette. At each corner y'' the contour term -theta(Gamma(y'', y'' + t)) of the link that arrives and the term +theta(Gamma(y'', y'' + t)) of the link that leaves cancel for each offset t in [0, L)^d. What remains is L^(-d) times the sum over t of the circulation of theta around the L x L square based at y + t. By the abelian Stokes identity this is the sum of F over the L^2 plaquettes of the square. A fine plaquette at z lies in the square based at y + t if and only if 0 <= z_mu - y_mu - t_mu < L, the same for nu, and z_rho = y_rho + t_rho otherwise. The number of such t is the product of the two tri factors and the indicator. The total weight is L^(-d) L^2 L^2 L^(d-2) = L^2. For the sum over y use tri(s) + tri(s + L) = L for 0 <= s < L, twice, and one block in the other directions. 3. Cauchy-Schwarz with the weights: F'(y)^2 <= (sum_z omega_y(z)) (sum_z omega_y(z) F(z)^2) = L^2 sum_z omega_y(z) F(z)^2. Sum over y and use the second weight sum. 4. Minimise 3 over the fibre. For constant F every inequality in 3 is an equality. QED.

Guide check (not a proof step): `weights.py` in the scratch directory `gap-weak-step2-fable` under `/private/tmp/claude-501/` (python3 -I, fractions) confirms items 1 and 2 on random integer fields for (d, L) = (3, 2), (3, 3), (4, 2), (2, 3).

Comparison with Carbon round 2 (C7). Its part 1 is the zero-momentum case of item 4 in a one-cell model with a seam. Lemma T works on the whole torus, needs no seam, and gives the inequality for every field and every momentum.

**Lemma T2 (soft kernel). PROVED (hand).** Normalisation: in this section a is the quadratic strength of the kernel. The kernel exp(a_3 tr(V^* W^)) of section 3 has tr = 2 cos(angle), so its quadratic strength is a = 2 a_3. Let 0 < a < infinity and S'_a(v) = min over theta of [S_y(theta) + (a/2) |v - Q theta|^2]. Let D = d'^* d' on coarse link fields and y' = L^(d-4) y. Then for every coarse v

  (1/2) <v, y' D (1 + y' D/a)^(-1) v>  <=  S'_a(v)  <=  min( S_delta(v), (a/2) |v|^2 ).

*Proof.* Upper bound: take theta in the fibre of v, or theta = 0. Lower bound: by Lemma T item 3, S_y(theta) >= (y'/2) <w, D w> with w = Q theta. So S'_a(v) >= inf over all w of [(y'/2) <w, D w> + (a/2) |v - w|^2]. The infimum of the sum of two commuting non-negative quadratic forms is the stated form (minimise mode by mode: y' lambda a/(y' lambda + a) on an eigenvector of D with eigenvalue lambda). QED.

**Consequences (PROVED arithmetic from Lemma T2).**

- (T2a) Long waves. As lambda -> 0 the lower form tends to y' lambda. On uniform flux both bounds give y'. So the long-wave stiffness is y' = L^(d-4) y for every kernel strength a in (0, infinity]. The kernel noise carries no net flux.
- (T2b) Local readouts are capped by the kernel. S'_a(v) <= (a/2) |v|^2: every second derivative of the coarse tree action in link coordinates is at most a, whatever y is. After any number of steps the cap is the strength of the last kernel. This is the one-line reason behind (C6) at tree level: a pin or kernel of fixed strength makes every local Hessian readout bounded as y grows, so no local readout can show y' = y - delta at large y. It does not prove (C6) again; those rows treat the full non-linear laws.
- (T2c) The kernel-noise decrement. The eigenvalues of D are at most 4d. For a mode lambda the lower stiffness is y' (1 + y' lambda/a)^(-1) >= y' - y'^2 lambda/a. So in d = 4 a local readout loses at most 16 y^2/a per step to kernel noise. This loss is the same for U(1), for 5D and for K7. It is the "tunable decrement" that check 1803 found in the star block.
- (T2d) Design rule. In beta units the asymptotic-freedom decrement per dyadic step is 11 log 2/(3 pi^2), which lies in (0.2574, 0.2576) (CITED: band ledger section 1). With a >= 250 y^2 the kernel-noise loss is at most 16/250 = 0.064 < 0.2574/4. With a = infinity it is zero. A weak step that reads its coupling locally must use a kernel of strength at least of order y^2, or the delta kernel. A kernel strength of order y gives a multiplicative loss.

**Lemma N (non-linear domination for averaged loops). PROVED (hand).** Let G be a compact group of unitary matrices and q(U) = (1/4) |1 - U|^2 in the Hilbert-Schmidt norm (for SU(2): q = 1 - (1/2) tr U, the Wilson plaquette cost). Let C be an L x L planar lattice loop and S the L^2 plaquettes it spans. Then for every lattice gauge field

  sqrt(q(U_C)) <= sum over p in S of sqrt(q(U_p)),  so  q(U_C) <= L^2 sum over p in S of q(U_p).

Summing over all translates in one plane: sum over all L x L loops C of q(U_C) <= L^4 sum over plaquettes p of q(U_p). With coarse cells, in dimension d,

  sum over fine p of q(U_p)  >=  L^(d-4) sum over coarse plaquettes Y of [mean over t in [0, L)^d of q(U_(C(LY + t)))].

*Proof.* U_C is a product of L^2 conjugates of the U_p (lasso decomposition of the square). For unitaries, |1 - AB| <= |1 - A| + |A (1 - B)| = |1 - A| + |1 - B|, and the norm is invariant under conjugation. This gives the first inequality; the second is Cauchy-Schwarz. Each plaquette lies in exactly L^2 of the L x L squares of its plane; this gives the third. Group the loops by the coarse cell of their base point; there are L^d base points per coarse plaquette; this gives the last. QED.

Reading of Lemma N. In d = 4 the Wilson energy at beta dominates, for every field and every coupling, the Wilson-type energy at the same beta of the cell-averaged L x L loops. It is the exact non-linear form of "the cell-averaged block does not lose coupling at tree level". It bounds an observable of the fine field. It does not bound the blocked action Phi'(V), because q of a coarse plaquette of polar parts is not the mean of q over the translated loops, except at quadratic order (Lemma T item 2). It is a supporting inequality. It holds for U(1) and reads no group.

## 5. The step that is wanted, stated for this construction

**(W-C), not proved.** Fix L (odd or even, the release has its own L), the delta kernel or a kernel of strength a >= 250 y^2 (T2d). There are an explicit y_a, explicit 0 < delta_1 <= delta_2, and a class B(y) of gauge and centre invariant actions on the coarse torus, with:

- (i) the bare Wilson action at beta lies in B(beta) for beta >= y_a;
- (ii) for y >= y_a and Phi in B(y): the cell-averaged marginal Phi' lies in B(y') with y - delta_2 <= y' <= y - delta_1;
- (iii) the coordinate y of B(y) is a long-wave stiffness (the coefficient of the uniform-flux response), not a single-plaquette Hessian (by T2a and T2b);
- (iv) the constants do not depend on the torus or on K.

With Lemma A, (W-C) gives the weak part of row 1751's chain with zero loss in X, and the band's weak endpoint becomes y_a.

The sign in (ii) is the one-loop coefficient. CITED in kind: Balaban's coupling recursion for his averaged block (the account cites Balaban, Comm. Math. Phys. 109, Theorem 3, at CA-I 4136-4207; I did not read the primary text in this row), and the Lean release's trajectory slope 11/(3 pi^2) (`PurIo.lean` L172-L176). Neither gives explicit constants at a moderate y.

## 6. Where the proof of (W-C) stops

I tried to prove (ii) for the first step, from the bare Wilson law, with explicit constants. Lemma T gives the tree part exactly and with no threshold. Three estimates are then needed. None is on file with explicit constants. I did not prove any of them.

- **(E1) Fluctuation bound, uniform in the background, with a number.** For V in a small-field set {q of every coarse plaquette <= eps^2}, at the minimiser U_0(V) of the Wilson action on the fibre {W^(U) = V}: the Hessian of the action on the tangent space of the fibre, modulo the gauge transformations that fix V, is at least gamma_0 y, with gamma_0 and eps explicit. In the abelian flat case this is the lowest non-zero eigenvalue of d^* d on ker Q modulo d(lambda), lambda = 0 on coarse sites. Lemma T does not give it (it bounds the action from below by the coarse action, which vanishes on ker Q). I wrote a float guide script for L = 2, d = 4, but this machine's python3 has no numpy, and I did not run it. So gamma_0 has no number here. OPEN.
- **(E2) Large fields after the first step.** For the bare law the chessboard bounds on file (rows 1797, 1801; checks 1802, 1806) bound the probability of a set of bad fine plaquettes by a full power of e^(-beta). Lemma N turns a bad averaged coarse loop into fine plaquette cost. For step 2 and later the law is not Wilson and is not reflection positive in a known form. The bound must then come from the class B(y). This is the large-field half of Balaban's method. OPEN; nothing shorter is on file.
- **(E3) The remainder of the coupling map.** y' = y - b log L + r(y), with |r(y)| <= C/y and C explicit. Row 1751 section 3.2 shows the floor is then y_a = C/(b log L) at best. C is the size of everything beyond one loop in the chosen norm, including the output of (E2). OPEN.

**Sizing (GUESSED; floats; a guide for the lead, not a result).** The true two-loop term has the same sign as the one-loop term (b_1 > 0 for SU(2); recalled, not derived here), so the true map has no sign change at any weak y. The floor of a proof is set by (E2): the small-field radius eps must satisfy both y eps^2 >= A, with A the exponent needed to beat the entropy of L^4-cell polymers, and eps <= eps_0, the radius where the fibre minimiser is unique and (E1) holds. So y_a is about A/eps_0^2. With A between 50 and 500 and eps_0 between 1/10 and 1/100 this is between 5 x 10^3 and 5 x 10^6 in beta units. These four numbers are guesses. Compare row 1470, which sized the order-one part at about 400 steps for X <= 100.

**Why I stop here.** (E1) to (E3) together are an explicit-constant proof of one Balaban step and of its return. That is not a one-session proof, and writing it with unproved constants would be a guess labelled as a step. The crux card forbids that.

## 7. Twins

| Claim | Label | 4D U(1) twin | 5D SU(2) | K7 (mixed weight near (1.5, 0.9)) |
|---|---|---|---|---|
| Lemma A: exact carry of X and of the twisted partition functions under the cell-averaged polar kernel | PROVED given Carbon round 2 Lemma 2.1 (CITED) | holds verbatim (polar part = phase of the mean; centre replaced by the half-turn) | holds verbatim with four spatial directions | holds verbatim: the weight is not read. So Lemma A is not group-reading and cannot give purity. It must not |
| Lemma T: S_y(theta) >= S'_(L^(d-4) y)(Q theta) | PROVED | it is the U(1) statement itself; factor 1 in d = 4, so y' >= y: no decrease. Correct for free photons | factor L: the coupling grows under blocking; reversed against the 4D sign | the quadratic part of the mixed weight has stiffness beta_F + 8 beta_A/3; Lemma T reads only that number, so it is blind to the first-order line. A tree-level statement cannot pass K7; it claims nothing at order-one coupling |
| Lemma T2 and (T2a)-(T2d): kernel cap a, noise loss <= 16 y^2/a | PROVED | identical | identical with 4d = 20 in place of 16 | identical |
| Lemma N: q(U_C) <= L^2 sum q(U_p), averaged form | PROVED | holds (q = 1 - cos) | holds; factor L | not established for the mixed weight (the proof does not carry over): the face term (beta_F + 8 beta_A/3) q - (4 beta_A/3) q^2 is not increasing in q on all of [0, 2] when 3 beta_F < 8 beta_A, and the q^2 term is not subadditive. At (3/2, 9/10): 4.5 < 7.2, so the monotone step fails there. The proof of Lemma N reads the Wilson weight through this |
| (W-C) sign y' <= y - delta_1 | NOT PROVED; sign CITED in kind | must fail: y' = y at one loop | must fail: tree factor L | (W-C) is a weak-coupling statement, y >= y_a; K7 lives at order-one coupling, so the test is void there unless B(y_a) contains mixed actions near the line. A proof must show B(y_a) excludes them |

Twin verdict (crux card section 3). The proved lemmas of this row hold verbatim for the U(1) twin. They read the block operation and the dimension (through L^(d-4)), not the group. They are supporting lemmas. None is an input to the purity bound.

## 8. Ladder update

**PROVED in this row (hand; author only; not checked).**

- Lemma A: the cell-averaged block with the polar kernel k_a, 0 < a <= infinity, is an exact marginal and commutes with the eight electric twists; X and the purity readout are carried with zero loss at every coupling. Conditional on Carbon round 2 Lemma 2.1 (cylinder form of the twisted partition functions).
- Lemma T: F' = sum of omega F with explicit non-negative weights; S_y(theta) >= S'_(L^(d-4) y)(Q theta) for every field. It extends Carbon round 2 Theorem 7.1 part 1 from zero momentum in a one-cell model to all fields on the torus.
- Lemma T2 with (T2a)-(T2d): two-sided bounds for soft kernels; long-wave stiffness independent of a; every local readout capped by a; noise loss at most 16 y^2/a per step; design rule a >= 250 y^2 or the delta kernel.
- Lemma N: non-linear, non-abelian domination for averaged L x L loops.

**CITED.** (C1)-(C7) of section 1. Balaban's block average and coupling recursion (through the account's citation; primary text not read here). The Sussman-Alpoge release for the trajectory slope.

**ARGUED.** Section 1's reading of the weak floor. The reading of (C6) through (T2b). The statement (iii) that the class coordinate must be a long-wave stiffness.

**GUESSED.** The sizing of y_a in section 6.

**Not done.** (W-C) is not proved. (E1), (E2), (E3) are open with no explicit constant. The float guide for gamma_0 was not run (no numpy on this machine). The primary Balaban text was not read. No Lean check. Theorem 7.1 part 2 of Carbon round 2 (the thin-decimation values) was not checked.

**Band ledger, for the lead.**

| Entry | Now on file | After this row |
|---|---|---|
| Weak endpoint | existential y_F; checked lower bound 2^2800 (row 1464, check 1467); the release's form needs 2^2881 with any constants and 2^8089 with its constants (row 1847, Grok check) | unchanged. No endpoint moved |
| Section 5.2, what moves the weak endpoint | (W-par) | (W-par) in the form (W-C): cell-averaged block, delta kernel or a >= 250 y^2, class coordinate = long-wave stiffness. Tree part closed at every y (Lemma T). Open: (E1), (E2), (E3) |
| FLOOR FL3, FL3b, FL3c | no finite repeat threshold for the stated families and local readouts | one tree-level reason: (T2b), a fixed kernel strength caps local readouts. A candidate outside those families is fixed by (T2d) |

**Next rungs (proposed).**

1. (E1) for L = 2, d = 4, abelian flat background: compute the lowest non-zero eigenvalue of d^* d on ker Q modulo gauge exactly (a finite rational eigenvalue problem per Bloch momentum; block-diagonal in momentum, so small). It gives gamma_0 as a number. A machine with numpy or Lean can do it.
2. A cross-provider check of Lemmas A, T, T2, N. They are short.
3. Before any lane attacks (E2): decide whether a moderate floor of size 10^4 to 10^6 (GUESSED) would be useful. At 3.9 dyadic steps per unit of beta it leaves 4 x 10^4 to 4 x 10^6 certified order-one steps in row 1751's design. If not, the weak side is not the place to spend effort, and the band must be attacked without a scale chain.

RESULT: new weak floor: NONE PROVED; the weak endpoint is unmoved (existential y_F; checked lower bound 2^2800, and 2^2881 / 2^8089 needed by the release's form per row 1847). I did not prove a repeatable weak step with an explicit floor: the step (W-C) for the cell-averaged block stops at three estimates with no explicit constants, (E1) a background-uniform fluctuation bound, (E2) the large-field bound after the first step, (E3) the remainder constant C of y' = y - b log L + r, with floor y_a = C/(b log L). PROVED by hand (author only, unchecked; all four hold verbatim for the U(1) twin, so they are supporting lemmas, not purity inputs): Lemma A, the cell-averaged block with a polar kernel is an exact marginal that commutes with the eight twists, so X and the purity readout are carried with zero loss at every coupling (given Carbon round 2 Lemma 2.1); Lemma T, S_y(theta) >= S'_(L^(d-4) y)(Q theta) for every abelian field on the torus (tree-level marginality in d = 4 at all momenta, factor L in 5D); Lemma T2, a soft kernel of strength a keeps the long-wave stiffness, caps every local readout at a, and costs at most 16 y^2/a per step, so a step needs the delta kernel or a >= 250 y^2; Lemma N, q(U_C) <= L^2 sum q(U_p) and its averaged form for any compact group. GUESSED sizing: a proof of (W-C) would have a floor near 10^4 to 10^6 in beta units.
