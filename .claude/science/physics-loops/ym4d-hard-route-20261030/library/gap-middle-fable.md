# The middle of the band: a first-principles attack (Fable lane)

Status: DONE (2026-11-30). Written in stages. Section 5 says what is proved and what is open. Nothing here was checked by another model.

Labels: PROVED (proof in this file, or exact machine check recorded under `fable-middle/`), CITED (exact file and line, or exact reference), ARGUED (reasoning with a named gap), GUESSED.

## 0. Plan (written before any reading)

1. Read `library/gap-band-ledger-opus.md` and `library/ladders/SU2.md` to the end. Read `library/gap-purity-crux-card.md` for (PUR-io). Read Theorem 3.4 of `library/gap-crux-agy-check-opus.md` for the exact form the Lean consumer needs.
2. State the target in my own words. State exactly what a result must give to the consumer in `lean/gapchain/`.
3. Grep `library/` for each candidate idea before I call it new.
4. Look for one new structural handle at order-one coupling. Candidates to test, in order:
   a. A quantity that is monotone in the coupling or along a scale chain (correlation inequalities, Griffiths-type or character-expansion positivity for SU(2)).
   b. An exact representation where the middle is not special (duality, heat-kernel action, character expansion with positive weights, random-surface or random-current form).
   c. A convexity or interpolation statement between the proved weak and strong ends.
   d. A finite-volume criterion (a Dobrushin-Shlosman or Dobrushin-Pechersky type constructive condition) that one exact computation can verify at a fixed coupling, and a way to carry it along the calibrated couplings.
5. For each candidate: either prove a statement, or prove that the approach cannot work. Record negative results.
6. Any computation used in a proof is exact and its script is under `fable-middle/`.
7. End with a summary and a line that starts with `RESULT:`.

## 1. Status log (updated in place as the work goes)

- Read to the end: `library/gap-band-ledger-opus.md`, `library/ladders/SU2.md`, `library/gap-purity-crux-card.md`. Read: `library/gap-crux-agy-check-opus.md` F1, F4, F5 (the consumer needs a physical rate along beta_j -> infinity); `library/gap-band-mid-fable.md` (row 1867); `library/gap-middle-lit-luna.md` (row 1904); `library/gap-sepinput-max.md` sections 5 to 8; `library/gap-crux-fp.md` L315-L366 (Lemma COV, Lemma REG, Proposition V); `library/prior/gap-ves-read.md`; `library/gap-s1-opus.md` L125-L240 (Lemma RP, Lemma CB); `library/gap-su2-sheets-fable.md` L100-L125 (Lemma RP-L, Lemma CBG, Fact P1).
- Step 3 of the plan (grep before "new"): done for 60 candidate terms. Section 2 has the table.
- Decision after steps 3 and 4: see section 2.3. The work of this row is section 3 (Theorem TWIN), with exact certificates under `fable-middle/`.
- Plan check: steps 1 to 3 done; step 4: eight handles tested (section 2.2), none crosses; step 5: one approach class proved unable to work (sections 3 and 4); step 6: three scripts, all exact, outputs stored; step 7: section 5.
- Not committed and not pushed (the lead does that). Files of this row: `library/gap-middle-fable.md`, `fable-middle/peel_margin.c`, `fable-middle/peel_margin.out`, `fable-middle/peel_check_torus.py`, `fable-middle/peel_check_torus.out`, `fable-middle/twin_numbers.py`, `fable-middle/twin_numbers.out`.

## 2. The middle, and the first-principles pass

### 2.1 What a crossing must give (CITED)

The consumer needs a statement along the calibrated couplings beta_K -> infinity: either an infinite passing set for the purity (`library/gap-purity-crux-card.md` section 1), or exponential clustering at one physical rate (`library/gap-crux-agy-check-opus.md` F1, L45-L52). A result at one fixed coupling is not an input. Theorem S (`library/gap-band-ledger-opus.md` row S1) turns one seed at one box into the gap on all larger boxes at the same coupling. So a crossing is: for infinitely many K, one seed at beta_K on a box of the fixed physical size. In the scale-chain picture this is control of the block map at effective coupling of order one.

### 2.2 Handles tested in this session

I derived each line below from the target before I searched the folder. Then I searched. Every handle was on file already, or has no consumer. None crosses the middle. The table is short on purpose; it is a record of where each line stops, not a list of proposals.

| # | Handle | What it gives (derived here) | On file | Where it stops |
|---|---|---|---|---|
| 1 | Positivity of character integrals (a Griffiths-type first inequality) | In the character expansion a closed spin-1/2 sheet (dimension times character on each face, every link in two faces) integrates to 2^chi times (-1)^(number of cross-caps) (ARGUED from the Frobenius-Schur sign of the pseudo-real representation). A projective plane fits in four dimensions, so negative sheets can occur. | 39 files name non-orientable surfaces or the Frobenius-Schur sign (grep; not read); `gap-compress-opus.md` RESULT: "no FKG or Griffiths structure" (CITED through `gap-band-mid-fable.md` L123) | no monotone quantity; ARGUED |
| 2 | Zeros in the complex coupling plane | The staggered centre flip gives Z(beta) = Z(-beta) on an even torus. No circle theorem follows: Z_2 has the same symmetry and a transition. | 68 files (grep "staggered", "even in beta") | no zero-free region; ARGUED |
| 3 | Wilson weight as a mixture of heat kernels (Hartman-Watson) | I_(2j+1)(beta)/I_1(beta) is a Laplace transform in j(j+1) (RECALLED: Hartman and Watson 1974; Kent 1977). So Wilson is a heat-kernel action with independent random plaquette times, annealed. | B8 of `gap-sepinput-max.md`, 13 files | no consumer found, here or there |
| 4 | Log-concavity of the Haar law of the plaquette traces | It would bound the specific heat at every coupling. | `gap-sepinput-max.md` 6.2-6.6: Proposition ELL, Proposition 4F | false at four faces (PROVED there) |
| 5 | Thermal reading of the purity | X is (thermal pressure) x volume / temperature at temperature 512/l. The sign of the step in the box size is the sign of the trace anomaly, that is the thermal plaquette shift. | rows 708, 1522, 1827, 1867 ((VIR_K), STEP-1) | the shift is a difference of two terms of opposite sign; its sign is the beta function; no inequality |
| 6 | Typical-exterior mixing in L^2 of the Gibbs law itself (two-block variance factorisation) | On periodic boxes with reflection positivity this is Theorem S. | `gap-crux-restate.md`; rows 845, 1858 | needs a seed |
| 7 | Centre split with the SO(3) field as quenched disorder | The conditional Z_2 gauge law sits on its Nishimori line. The identities are identities of conditional expectations. | 12 files (Nishimori), 48 + 32 files (Mack-Petkova, Frohlich) | reads charged loops only; no neutral-sector statement |
| 8 | Order parameter monotone in the coupling (levels of the transfer operator) | In anisotropic couplings every ordered eigenvalue of the normalised transfer operator rises with the time coupling and falls with the space coupling (ARGUED: operator monotonicity; not written out). | Lemma NOORD of row 1888 (isotropic case, no order) | bounds eigenvalues, not ratios; the ground-state shift is extensive |

### 2.3 Decision

The folder holds the published ideas and many unpublished ones. A seventh pass of the same kind would add nothing (`gap-band-mid-fable.md` L207 says the same of the sixth). I found no new invariant, inequality or duality that crosses the middle, and I do not claim one.

So I used the row for the second target of the brief: a proof that a stated kind of approach cannot work. The record has such a statement, Proposition V of `library/gap-crux-fp.md` L356, but only "PROVED GIVEN" a theorem of van Enter and Shlosman "in a reading". The reading row (`library/prior/gap-ves-read.md`) found that the published proof is written for U(1) in three dimensions, that the SU(2) four-dimensional case is stated and not written, that the normalisation is unclear, and that no threshold is given. Section 3 proves that case in full, with an explicit threshold and an exact integer certificate. This replaces a cited reading by a theorem inside the same group and the same dimension. It moves no endpoint of the band.

## 3. Theorem TWIN: a first-order transition for a one-well, positive-character SU(2) weight in four dimensions

### 3.1 Statement

Notation. Lambda_L = (Z/L)^4, L even. Links carry SU(2) elements, dU is the product of normalised Haar measures. For a plaquette p, x_p = (1/2) tr U_p. For an integer q >= 1 put phi_q(x) = ((1 + x)/2)^q on [-1, 1]. For J >= 0,

    Z_L(J) = integral of prod_p exp(J phi_q(x_p)) dU,     f_L(J) = L^(-4) log Z_L(J),

and mu_(L,J) is the corresponding probability law. This is the weight w_p of Proposition V with p = q and beta = J; q = 1 is the Wilson weight at coupling J/2 times a constant.

Facts used without proof (elementary): f_L is convex in J, f_L(0) = 0, 0 <= f_L' <= 6. So every sequence of sides has a subsequence along which f_L converges, uniformly on compact sets, to a convex f with f(0) = 0 and 0 <= f(J) <= 6 J. (For integer q the full limit along cubes exists: CITED `library/gap-crux-restate.md` L39, "F(n)/|n| is non-increasing in each side"; this is not needed below.)

**Theorem TWIN (PROVED here; author only, not checked by another model).** Let q >= q_0 := 10^280 and let f be any limit of f_L along sides L = 2^m -> infinity. Then there is J_t in [1/48, infinity) with

    f'_+(J_t) - f'_-(J_t) >= 3/16.

So f is not differentiable at J_t. Moreover at every point J > 0 where f is differentiable, f'(J) does not lie in [3/16, 3/8].

**Corollary V' (PROVED GIVEN Lemma REG and (TM-gen) of `library/gap-crux-fp.md` L319-L342; those are the lane's, not checked here).** For every integer q >= 10^280, the weight exp(J phi_q) has a coupling J_t with S(a; (2a)^3; J_t) >= 1/5041 for every a >= 3. Proof: Proposition V (b) of `library/gap-crux-fp.md` L359, with Theorem TWIN in place of the cited theorem. So Proposition V no longer rests on a reading of the literature.

Remarks.
1. The threshold 10^280 is not optimised. The exponents of the proof are small (about 1/11), so the constants cost many digits. The script reports that 10^274 is where the same bounds first pass.
2. The proof uses reflection positivity only for site planes, which holds for every non-negative class-function weight. It does not use positive character coefficients. For integer q the weight has them (`library/gap-crux-fp.md` L357), so it is in the lane's class.
3. The proof does not read the group or the dimension beyond the count "9 free coordinates and 6 plaquettes per site". The same proof with other numbers should give the U(1) case and d = 3 (ARGUED; not done). Only SU(2), d = 4 is claimed here.
4. Credit. The statement is Theorem 5 of A. C. D. van Enter and S. B. Shlosman, Commun. Math. Phys. 255 (2005) 21-32 (CITED as read in `library/prior/gap-ves-read.md`; I did not open the paper). Chessboard estimates and the contour method for first-order transitions: Frohlich, Israel, Lieb and Simon (1978); Kotecky and Shlosman (1982) (named from memory, not opened). The connectivity lemma T below is a lemma of A. Timar (2013) (named from memory); its proof is rebuilt here. What is new here: the written proof for SU(2) in four dimensions, the explicit threshold, Lemma PEEL with its machine certificate, and Lemma HALF.

### 3.2 Elementary facts

For g in SU(2) let alpha(g) in [0, pi] be defined by (1/2) tr g = cos alpha(g). It is the angle between the unit quaternions g and 1.

- (E1) alpha(g h) <= alpha(g) + alpha(h), alpha(g^-1) = alpha(g) = alpha(h g h^-1). (The angle on the 3-sphere is a bi-invariant metric.)
- (E2) Haar{alpha <= rho} = b(rho) := (2 rho - sin 2 rho)/(2 pi). (Density (2/pi) sin^2 alpha; as in Lemma Z of `library/gap-s1-opus.md` L228.) For 0 <= rho <= 1/40: b(rho) >= (2 rho^3/(3 pi))(1 - rho^2/5) >= rho^3/5 (alternating series; check C6).
- (E3) v(eps) := Haar{x >= 1 - eps} = (2/pi) integral over [1 - eps, 1] of sqrt(1 - x^2) dx <= (4 sqrt 2/(3 pi)) eps^(3/2) <= (601/1000) eps^(3/2), because sqrt(1 - x^2) <= sqrt(2 (1 - x)) (check C4).
- (E4) phi_q is increasing, 0 <= phi_q <= 1, phi_q(x) >= 1 - q (1 - x)/2 (Bernoulli), phi_q(1 - s) <= exp(-q s/2).

Parameters (q >= q_0 fixed):

    eps = 17/q,    eps_1 = 4/q,    r = 1/(40 sqrt q).

Labels of a plaquette: T if x_p >= 1 - eps_1; I if 1 - eps <= x_p < 1 - eps_1; N if x_p < 1 - eps. The coarse label is o for T or I, and n for N. By (E4) and checks C1-C3:

- on N: phi_q <= eta := phi_q(1 - eps) <= exp(-17/2) < 1/4000;
- on I: phi_q < (1 - 2/q)^q <= exp(-2) < 7/50;
- on T: phi_q >= (1 - 2/q)^q >= exp(-2 - 4/q) >= 1/8 (uses log(1 - y) >= -y - y^2 for 0 <= y <= 1/2);
- if alpha(U_p) <= 4 r then x_p >= cos 4r >= 1 - 8 r^2 = 1 - 1/(200 q), so phi_q(x_p) >= 1 - theta, theta := 1/400.

### 3.3 Lemma GF, Lemma Z2, Lemma FRESH

**Lemma GF (gauge fixing on a forest; PROVED; standard).** Let T be a set of links with no cycle and F a bounded measurable gauge-invariant function. Then the integral of F over all links equals the integral over the links outside T of F with U_l = 1 for l in T.
Proof. Order the links of T as l_1, ..., l_k so that l_i has an end b_i that is on no l_j with j < i (grow each tree from a root). Induction on i. With l_1, ..., l_(i-1) already set to 1: for fixed U_(l_i) apply the gauge transformation that is U_(l_i)^(+-1) at b_i and 1 elsewhere. It sets l_i to 1, it does not touch l_1, ..., l_(i-1) (they do not meet b_i), it multiplies the other links at b_i by a fixed group element (Haar measure is invariant), and it does not change F. Fubini gives the claim. QED

**Lemma Z2 (PROVED).** Z_L(J) >= 1, and Z_L(J) >= exp(6 L^4 J (1 - theta)) b(r)^(3 L^4 + 1).
Proof. phi_q >= 0 gives the first bound. For the second take a spanning tree T of the torus graph (L^4 - 1 links) in Lemma GF. Restrict the 3 L^4 + 1 other links to alpha(U_l) <= r. Each plaquette is then a product of at most four such elements and of identities, so alpha(U_p) <= 4 r by (E1), and phi_q(x_p) >= 1 - theta. QED

**Lemma FRESH (PROVED).** Let p_1, ..., p_m be plaquettes and l_1, ..., l_m links with l_i in p_i and l_i not in p_j for j < i. Then Haar{x_(p_i) >= 1 - eps for all i} <= v(eps)^m.
Proof. Induction on m. Integrate over U_(l_m) first, with the other links fixed. The conditions for i < m do not contain l_m. U_(p_m) = A U_(l_m)^(+-1) B with A, B fixed, so it is Haar distributed and the inner integral is v(eps). The remaining integral is the case m - 1. QED

### 3.4 Lemma PEEL and Lemma HALF

Classes and patterns as in Fact P1 of `library/gap-su2-sheets-fable.md` L120-L124 (CITED): a plaquette of orientation mu nu at x has the class (mu nu; x_rho mod 2, x_sigma mod 2), rho, sigma the transverse directions. There are 24 classes, each with L^4/4 plaquettes. A pattern sigma is a set of k classes (the classes with coarse label o); S_sigma is the set of all plaquettes in those classes; abs(S_sigma) = k L^4/4. A pattern is mixed if 1 <= k <= 23.

**Lemma PEEL (PROVED with the exact integer certificate `fable-middle/peel_margin.c`, output `fable-middle/peel_margin.out`).** Let L >= 4 be even. For every pattern sigma with k classes there are m_sigma plaquettes p_1, ..., p_(m_sigma) in S_sigma with links as in Lemma FRESH, and

    m_sigma >= ((k + 1)/8) (L - 2)^4   if 1 <= k <= 23,        m_sigma >= 3 (L - 2)^4   if k = 24.

Proof. Write sites with coordinates in {0, ..., L - 1}. Fix a ranking of the four directions. Order all plaquettes by the base point, lexicographically with the highest-ranked direction first, and then by the orientation. Call a plaquette p of S_sigma accepted if it has a link that lies in no plaquette of S_sigma earlier than p. List the accepted plaquettes in the order: each has a link that lies in no earlier accepted plaquette. So they satisfy Lemma FRESH.
Count only bulk plaquettes (all coordinates of the base point in [1, L - 2]). A plaquette that shares a link with a bulk plaquette at x has its base point at x + off, off in {-1, 0, 1}^4, with no wrap. So whether it is earlier is decided by the sign of the highest-ranked non-zero entry of off (or by the orientation if off = 0), and its class is decided by the parities of x + off. Hence "accepted" depends only on the orientation and the parity vector of x: 96 types. Each parity vector has ((L - 2)/2)^4 bulk base points. So the number of accepted bulk plaquettes is acc (L - 2)^4/16, acc the number of accepted types. The program computes, for each of the 2^24 patterns, best = the maximum of acc over the 24 rankings, and prints the minimum of best - 2k over the patterns with k classes. The minimum is at least 2 for every k from 1 to 23 (it is 2 at k = 1 and k = 23, and between 4 and 8 otherwise), and best = 48 at k = 24. QED
Second implementation: `fable-middle/peel_check_torus.py` builds the torus of side 6, computes the accepted sets from the definition for 25 patterns and all rankings, and checks the count and the fresh-link property. It agrees (`fable-middle/peel_check_torus.out`).

**Lemma HALF (PROVED; a hand form of the same fact for every set, not used below).** For every set S of plaquettes of the torus, Haar{x_p >= 1 - eps for all p in S} <= v(eps)^(abs(S)/2 - 3 L^3).
Proof. For a direction rho let T_rho be the plaquettes that contain rho and have base coordinate x_rho != L - 1. Order T_rho by x_rho. The plaquette (i rho) at x has the link (x + e_rho, i), which lies in no other plaquette of T_rho of the same or a lower layer. So every subset of T_rho satisfies Lemma FRESH. Each plaquette contains two directions, so the sum over rho of abs(S intersect T_rho) is at least 2 abs(S) - 12 L^3. Take the best rho. QED
Meaning: one half is the ratio of free coordinates (9 per site, in units of 3) to plaquettes (6 per site). The plaquette constraints are "uniformly dense". Lemma PEEL says that a mixed periodic pattern beats one half by a fixed amount. That amount is what the contour estimate spends.

### 3.5 Reflection positivity and the chessboard estimate for a general weight

**Lemma RPW (site planes; PROVED by the proof of Lemma RP, `library/gap-s1-opus.md` L178-L197).** Let W = prod_p w(x_p) with w >= 0 bounded and measurable. Let R be the reflection x_i -> 2j - x_i of the even torus and A_+ the bounded functions of the links in the closed half {x_i in {j, ..., j + L/2}}. Then E[F . (G o R)] is a symmetric positive semidefinite form on real F, G in A_+.
Proof. The cited proof uses the action only through the factorisation exp(-beta A) = E . (E o R) with E in A_+. Here E = (product of w(x_p) over the plaquettes of the open half) x (product of sqrt(w(x_p)) over the plaquettes in the two planes). The identity x_p(RU) = x_(Rp)(U) holds because (1/2) tr is invariant under inversion (the cited Step 2 (ii)). QED

**Lemma CBW (chessboard on closed unit hypercubes; CITED).** Lemma CBG of `library/gap-su2-sheets-fable.md` L112-L118, board H (all four directions are site directions; cells are the closed unit hypercubes Q_t, 24 plaquettes each, every plaquette in 4 cells), holds for mu_(L,J): its proof uses only the inequality of Lemma RPW and the run-length argument of Lemma CB (`library/gap-s1-opus.md` L199-L226). Row 1806 checked Lemma CBG for the Wilson law. For bounded measurable f_t >= 0 of the links of Q_0, t in Lambda_L, L >= 4 even:

    E[ prod_t theta_t f_t ] <= prod_t norm(f_t),      norm(f) := ( E[ prod_s theta_s f ] )^(1/L^4).

Two consequences (PROVED from CBW; standard). (i) norm(f + g) <= norm(f) + norm(g) for f, g >= 0: expand E[prod_s theta_s (f + g)] and bound each of the 2^(L^4) terms by CBW. (ii) For an event A of the cell Q_0 that is invariant under the cell symmetries, and distinct cells t_1, ..., t_n: P(A occurs in all of Q_(t_1), ..., Q_(t_n)) <= norm(1_A)^n.

### 3.6 The norm of the bad event

A cell is of type GT if all its 24 plaquettes have label T, of type GN if all have label N, and bad otherwise.

**Proposition BAD (PROVED; exact arithmetic in `fable-middle/twin_numbers.py`, checks C4-C9).** For q >= 10^280, every even L >= 4096 and every J >= 0: delta := norm(1_bad) <= delta_0 := 1/2560000.

Proof. A bad cell has a mixed coarse pattern (k classes with label o, 1 <= k <= 23), or it has all 24 coarse labels o and j >= 1 classes with label I. By consequence (i), delta is at most the sum of the norms of these 2^24 - 2 coarse events and 2^24 - 1 fine events.

Coarse pattern sigma with k classes. By Fact P1 the product over the cells of the transported indicator is the event that every plaquette of S_sigma has label o and every other plaquette has label N. On it the weight is at most exp(J k L^4/4 + J eta (6 - k/4) L^4). By Lemmas FRESH and PEEL the Haar measure of {x_p >= 1 - eps on S_sigma} is at most v(eps)^(m_sigma). With Lemma Z2:

    norm(sigma) <= exp(J A_k) v(eps)^(m_sigma/L^4) / max(1, exp(J Gamma) c),
    A_k = k/4 + eta (6 - k/4),   Gamma = 6 (1 - theta),   c = b(r)^(3 + L^-4).

A_k < Gamma (check C8b), and c < 1. So the supremum over J >= 0 of exp(J A_k)/max(1, c exp(J Gamma)) is c^(-A_k/Gamma), attained where c exp(J Gamma) = 1. Hence

    sup over J of norm(sigma) <= v(eps)^(m_sigma/L^4) b(r)^(-(3 + L^-4) A_k/Gamma).

Fine pattern with all classes o and j of them I. The weight is at most exp(J (6 - j/4) L^4 + J (7/50)(j/4) L^4) = exp(J A'_j L^4), A'_j = 6 - 43 j/200 < Gamma. All plaquettes have x_p >= 1 - eps, so the Haar measure is at most v(eps)^(3 (L - 2)^4). In the same way the norm is at most v(eps)^(3 (1 - 2/L)^4) b(r)^(-(3 + L^-4) A'_j/Gamma).

Numbers. v(eps) <= (601/1000)(17/q)^(3/2) <= 43 q^(-3/2) < 1 (C4, C5). b(r) >= r^3/5 = q^(-3/2)/320000 (C6). m_sigma/L^4 >= ((k + 1)/8)(1 - 2/L)^4 >= ((k + 1)/8)(511/512) for L >= 4096 (C8). (3 + L^-4) A_k/Gamma <= (k/8)(1 + L^-4/3)(1 + 23 eta)/(1 - theta) <= 93 k/736 (C7). So

    norm(sigma) <= (43 q^(-3/2))^((k + 1) 511/4096) (320000 q^(3/2))^(93 k/736),
    norm(fine, j) <= (43 q^(-3/2))^(1533/512) (320000 q^(3/2))^((3 + 4096^-4)(6 - 43 j/200)/Gamma).

In every term the exponent of q is negative (C9a; the weakest is -(3/2)(45/512) at k = 23). At q = 10^280 every term is below 10^-15 (C9b; the largest is 10^-16.02), there are 33,554,429 < 10^8 terms, and 10^-7 <= delta_0 (C9c). The bounds decrease in q. QED

### 3.7 The contour estimate

**Lemma BOX (PROVED).** Let Q be a box of Z^d, d >= 2, with the nearest-neighbour graph, and R a sub-box whose side is smaller than the side of Q in every direction. Then Q minus R is connected.
Proof. In each direction i pick a coordinate value z_i of Q outside the range of R. The union F of the hyperplanes {s_i = z_i} of Q is connected and misses R. A point s outside R has a coordinate s_i outside the range of R; inside the hyperplane of Q with that coordinate fixed (which misses R) move another coordinate j to z_j. So s is joined to F. QED

**Lemma SQ (PROVED; standard).** In a box of Z^d every cycle is a sum modulo 2 of unit squares.
Proof. Induction on d and on the number of layers in the last direction. Add to the cycle, for each of its edges in the top layer that lies in that layer, the unit square below the edge. The result is a cycle with no such edge. Each vertex of the top layer then has at most one edge of the cycle (the edge going down), so it has none. The cycle lies in a box with one layer less. A box of dimension one has no cycle. QED

**Lemma T (PROVED; a rebuild of Timar's lemma).** Let G be a box of Z^d with the nearest-neighbour graph; call two vertices star-adjacent if their sup-distance is 1. Let C be a connected set of vertices, x a vertex not in C, X the component of x in G minus C, and B the set of vertices of X that have a neighbour in C. Then B is star-connected.
Proof. An edge between X and its complement ends in C (a vertex outside C with a neighbour in X is in X), so the cut of X is the set E(B, C) of edges between B and C. Every cycle meets a cut in an even number of edges. Suppose B = B_1 + B_2 with both parts non-empty and no star-adjacent pair between them. A unit square cannot meet both parts (its vertices are pairwise star-adjacent). So a unit square meets E(B_1, C) in all or in none of the edges in which it meets the cut: an even number. By Lemma SQ every cycle meets E(B_1, C) in an even number of edges. Now take y_1 in B_1, y_2 in B_2 with neighbours c_1, c_2 in C, a path in X from y_1 to y_2 and a path in C from c_2 to c_1. With the edges y_1 c_1 and y_2 c_2 they form a cycle that meets E(B_1, C) in exactly one edge. Contradiction. QED

**Lemma ANIMAL (PROVED; standard).** In a graph of maximal degree D the number of connected sets of k vertices that contain a given vertex is at most D^(2k - 2). (Walk around a spanning tree: a closed walk of length 2k - 2 from the given vertex determines the set.) For the star-graph of a four-dimensional box D = 80, so the number is at most 6400^k.

**Proposition PAIR (PROVED).** Let q, L, J be as in Proposition BAD and u := 6400 delta <= 1/400. For any two cells t, t' of the torus,

    P(t is of type GT and t' is of type GN) <= pi_0 := 4 u + 32 u^2 + 8 L u^(L/2) <= 103/10000   (check C10).

Proof. Two cells that are nearest neighbours share plaquettes. So if neither is bad they have the same type (a). By consequence (ii), n given distinct cells are all bad with probability at most delta^n (b).
In each direction i choose c_i in Z/L different from t_i and t'_i, and let Q be the set of cells with no coordinate equal to c_i. With the adjacency of the torus, Q is a box with L - 1 vertices in each direction (L >= 4). On the event, let C be the component of t in the set of non-bad cells of Q. By (a) all cells of C have type GT, so t' is not in C. Let X be the component of t' in Q minus C and B as in Lemma T. Then every cell of B is bad (it is outside C and has a neighbour in C), B is star-connected (Lemma T), and every path in Q from t to t' meets B (the vertex after the last vertex of the path in C is in X, hence in B).
Fix a path pi from t to t' in Q that is monotone in each coordinate; its length l_0 is at most 4 (L - 2). B contains some vertex y = pi(j). Let n = abs(B). B lies in the sup-ball of radius n - 1 around y. If n - 1 < j/4, n - 1 < (l_0 - j)/4 and 2n - 1 <= L - 2, this ball contains neither t nor t' (their sup-distance to y is at least a quarter of the path distance) and is smaller than Q in every direction; by Lemma BOX there is a path from t to t' that misses it, a contradiction. So n >= K_j := min(1 + min(j, l_0 - j)/4, L/2).
By (b) and Lemma ANIMAL the probability is at most the sum over j from 0 to l_0 and n >= K_j of u^n, and the sum over n >= K of u^n is at most 2 u^K. Each value m of min(j, l_0 - j) occurs for at most two j. For m = 0 the exponent is at least 1, for m in [4i - 3, 4i] at least i + 1. The total is at most 4 (u + 4 (u^2 + u^3 + ...)) + 2 (l_0 + 1) u^(L/2) <= 4 u + 32 u^2 + 8 L u^(L/2). QED

### 3.8 Proof of Theorem TWIN

Let f be the limit of f_L along L_i = 2^(m_i) >= 4096. Let rho_T, rho_N, rho_B be the fractions of cells of type GT, GN and bad, and ebar := (6 L^4)^(-1) sum_p phi_q(x_p).

(a) Pointwise bounds. Each plaquette lies in 4 cells and each cell has 24 plaquettes. So the fraction of plaquettes with label T is at least rho_T, and the fraction with label N is at least rho_N. Hence

    (1/8) rho_T <= ebar <= eta + 1 - rho_N = eta + rho_T + rho_B.

(b) Averages. E[rho_B] <= delta <= delta_0 (consequence (ii) with n = 1). E[rho_T rho_N] <= pi_0 (Proposition PAIR, averaged over the pairs of cells).

(c) Concentration at a point of differentiability. Let J > 0, let f be differentiable at J and e := f'(J)/6. For kappa > 0 and s > 0 (Chebyshev):

    P_(L,J)(ebar >= e + kappa) <= exp( L^4 [ f_L(J + s) - f_L(J) - 6 s (e + kappa) ] ).

Choose s so small that f(J + s) - f(J) <= 6 s (e + kappa/2). Along L_i the bracket tends to a limit that is at most -3 s kappa. So the probability tends to 0. The lower tail is the same with J - s. Hence ebar tends to e in probability along L_i.

(d) The forbidden window. Suppose 1/32 <= e <= 1/16. Take kappa = 1/1000. On the event {abs(ebar - e) <= kappa, rho_B <= 1/1000}, (a) gives rho_T <= 8 (1/16 + kappa) = 0.508, rho_T >= 1/32 - kappa - eta - 1/1000 >= 0.029, rho_N = 1 - rho_T - rho_B >= 0.491. The event has probability at least 1 - o(1) - 1000 delta_0 (Markov). So liminf E[rho_T rho_N] >= 0.029 x 0.491 x (1 - 1000 delta_0) > 0.0142 > 103/10000 >= pi_0 (check C11). This contradicts (b). So f'(J)/6 is not in [1/32, 1/16] at any point of differentiability J > 0.

(e) Small J. Split the plaquettes into 24 groups: orientation mu nu and the parities of (x_mu, x_nu). Each group has L^4/4 plaquettes. Two plaquettes of one group share no link (L >= 4 even), so their holonomies are independent Haar elements. Hoelder with 24 factors gives Z_L(J) <= (E_Haar exp(24 J phi_q(x)))^(L^4/4), and E_Haar exp(24 J phi_q) <= exp(24 J eta)(1 + exp(24 J) v(eps)). So f(J) <= 6 J eta + (1/4) exp(24 J) v(eps), and f(1/24) <= eta/4 + e v(eps)/4. At a point of differentiability J <= 1/48, convexity and f >= 0 give f'(J) <= (f(1/24) - f(J))/(1/24 - J) <= 48 f(1/24) <= 12 eta + 12 e v(eps) < 3/16 (check C12).

(f) Large J. By Lemma Z2, f(J) >= 6 J (1 - theta) + 3 log b(r). At a point of differentiability, f'(J) >= f(J)/J >= 6 (1 - theta) - 3 log(1/b(r))/J, which exceeds 3/8 for J > J_b := 3 log(1/b(r))/(6 (1 - theta) - 3/8).

(g) The kink. Let D be the set of points of differentiability in (0, infinity); its complement is countable, and f' is non-decreasing on D. By (e), f' < 3/16 on D below 1/48. By (f), f' > 3/8 on D above J_b. By (d), f' takes no value in [3/16, 3/8] on D. Put J_t := sup{J in D : f'(J) < 3/16}, so 1/48 <= J_t <= J_b. Then f'_-(J_t) <= 3/16 and f'_+(J_t) >= 3/8. QED

## 4. What Theorem TWIN means for the middle

### 4.1 The approach that cannot work (PROVED GIVEN Theorem TWIN; the seed form also needs Lemma REG and (TM-gen))

Let P be the list of properties that the weights exp(J phi_q), q a positive integer, all share:

1. gauge group SU(2), dimension four, the hypercubic lattice, one-plaquette range, a class function;
2. reflection positivity for site planes and for link planes, and non-negative character coefficients;
3. a real-analytic, strictly positive weight whose logarithm is increasing in x = (1/2) tr U: one maximum at the identity, no other local maximum ("one well");
4. the centre Z_2 and its twists;
5. at the identity, the same quadratic form as the Wilson weight, with coupling J q/2.

Statement. No argument that uses the weight only through P can prove any of the following at every coupling J >= 0:

- (i) the free energy f is differentiable (false at J_t by Theorem TWIN);
- (ii) a seed S(a; (2a)^3) < 1/5041 at some size a >= 3 (false at J_t by Corollary V');
- (iii) exponential clustering of the plaquette energy on periodic tori with constants that are uniform in the torus and locally uniform in the coupling (it bounds f_L'' locally uniformly, so it gives (i); the argument is the last paragraph of Lemma REG).

The statement does not cover a gap or clustering claim at one coupling with no uniformity in the coupling: a kink of f does not contradict such a claim by logic alone.

This is the content of Proposition V and of the lines after it (`library/gap-crux-fp.md` L361-L365). The lane already used it as a filter. Before this row it rested on a reading of a paper that does not write the SU(2) four-dimensional proof. Now it rests on a proof in the folder. Under the owner rule of 2026-11-29 ("prove the constraints if we are going to rely on them", row 1907) this constraint is now proved, up to the checks named in 5.3.

What it does not exclude: any method that reads a number of the Wilson weight. q = 1 is Wilson, the transition is proved from q = 10^280 on, and nothing is proved in between.

### 4.2 Which number (ARGUED)

The proof shows which balance decides the twin. The ordered sector has weight exp(6 J) per site and Haar volume about b(r)^3, that is q^(-9/2) up to constants. The disordered sector has weight about 1 and volume about 1. They cross where exp(6 J_t) b(r)^3 is of order one. A wall between them costs a fixed power of q (Lemma PEEL: at least 1/8 of a constraint triple per site). So at J_t a large-field plaquette (label N) costs only exp(-J_t), which is about q^(-3/4): a power of the small-field coupling J_t q/2, not an exponential of it.

For the Wilson weight exp(beta (x - 1)) the same plaquette costs exp(-beta eps): exponentially small in the coupling at a fixed field size. So the number that a weak-side or middle argument must read is the rate of large-field suppression against the small-field entropy. This agrees with the role of the large-field estimate (E2) of row 1859. It is not new as an idea.

Remark (PROVED, trivial; the reading is ARGUED). For q >= 10^845 the quadratic form of the twin at the identity has coupling J q/2 >= q/96 > 2^2800 at every J >= J_t. So the ordered phase of that twin has the small-field form of a Wilson law above the release floor, and the model still has two phases at J_t. Small-field data at any coupling, with the properties P, do not give uniqueness. A weak-side step must carry a bound on large fields in the law itself.

### 4.3 What this row does not give

- No statement on the calibrated couplings. No seed, gap or clustering statement for the Wilson weight at any coupling. No endpoint of the band moved: strong edge 0.4838 (wide scope) and 0.52021 (height), weak edge above 2^2800, as in the ledger.
- No new positive tool for the middle. Section 2.2 records eight handles; all were on file or have no consumer.

## 5. Summary

### 5.1 Proved in this row (author only)

| Item | Statement | Label |
|---|---|---|
| Theorem TWIN (3.1, proof 3.2-3.8) | For q >= 10^280 the SU(2) model in four dimensions with one-plaquette weight exp(J ((1 + x)/2)^q) has a coupling J_t where the free energy has a kink of size at least 3/16; f' avoids [3/16, 3/8] | PROVED; exact certificates `fable-middle/peel_margin.c` and `fable-middle/twin_numbers.py`; CITED inside: Lemma CBG and Fact P1 (`gap-su2-sheets-fable.md` L112-L124, checked by row 1806 for the Wilson law), Lemma RP and Lemma CB (`gap-s1-opus.md` L178-L226) |
| Corollary V' (3.1) | No seed at any size at J_t | PROVED GIVEN Lemma REG and (TM-gen) (`gap-crux-fp.md` L319-L359; the lane's, unchecked there) |
| Lemma PEEL (3.4) | Every mixed period-2 pattern of ordered plaquettes has (k + 1)/8 independent constraints per site, against k/8 at the balance | PROVED by exhaustive integer enumeration of 2^24 patterns; second implementation on the torus of side 6 for 25 patterns |
| Lemma HALF (3.4) | For every set S of plaquettes, Haar{all of S are eps-ordered} <= v(eps)^(abs(S)/2 - 3 L^3) | PROVED by hand |
| Lemmas GF, Z2, FRESH, BOX, SQ, T, ANIMAL; Propositions BAD, PAIR | supporting steps | PROVED by hand (BAD with exact arithmetic) |
| 4.1 | Arguments that use the weight only through the list P cannot give, at every coupling, a seed, a differentiable free energy, or clustering on periodic tori that is locally uniform in the coupling | PROVED GIVEN the above |

### 5.2 Still open

- (PUR-io), and every form of the middle: a K-uniform step at order-one effective coupling, a seed for the Wilson weight at any coupling above 0.52021, a strong endpoint for effective actions beyond the single-link ball of row 1912.
- Whether a number of the Wilson weight (4.2) can be turned into a proved estimate at order-one coupling. I have no first lemma for it.
- The threshold in q between 1 and 10^280.

### 5.3 Checks owed and limits

- No other model read this file. The proof of Theorem TWIN is long; the places to attack first are: the dissemination of patterns (Proposition BAD, first paragraph), the supremum over J, Lemma T, and the size bound n >= K_j in Proposition PAIR.
- No Lean. The two certificates are exact integer or rational computations and rerun in under a minute: in `fable-middle/`: `cc -O2 -o peel_margin peel_margin.c && nice ./peel_margin` (43 s, a few MB; checksum of the table 248f70036ac82f7b), then `python3 -I peel_check_torus.py 6` (5 s; it calls the built `peel_margin`), and `python3 -I twin_numbers.py` (under 1 s). Outputs are stored beside them (`*.out`). The built binary is not kept. One process, one thread.
- Cited and not re-proved here: Lemma CB's run-length argument and its four-direction form CBG (read in full in the two lane files; I checked that the proofs use the weight only through the factorisation of Lemma RPW); Fact P1; Lemma REG and (TM-gen) (statement and proof of REG read once, not checked).
- Not opened: the paper of van Enter and Shlosman, the papers of Frohlich, Israel, Lieb and Simon, of Kotecky and Shlosman, and of Timar. Their names are credits; no step rests on them.
- The numbers 0.4838, 0.52021 and 2^2800 are the ledger's; I did not re-read their proofs.
- Section 2.2 lines marked ARGUED are short derivations of this session and are not written out; none is used in section 3.

### 5.4 New and not new

- Not new: the statement of Theorem TWIN (van Enter and Shlosman, as a general claim), its use as a filter (Proposition V, row 712), chessboard and contour methods, every handle of section 2.2.
- New in this folder: a complete proof of the SU(2) four-dimensional case with an explicit threshold; Lemma PEEL and its certificate; Lemma HALF; the remark of 4.2 that the ordered phase of the twin can sit above the release floor.

RESULT: The middle is NOT crossed and no band endpoint moved; I found no new invariant, inequality or duality that carries control across order-one coupling (eight handles derived from the target were all on file or without a consumer). PROVED instead (author only, unchecked by another model; exact certificates in fable-middle/): Theorem TWIN, for every integer q >= 10^280 the 4D SU(2) model with the one-well, reflection-positive, positive-character weight exp(J ((1 + x)/2)^q) has a coupling J_t where the free energy has a kink of at least 3/16 (first-order transition), by chessboard estimates, a contour argument rebuilt in full, and Lemma PEEL (exhaustive integer check of 2^24 patterns: every mixed pattern has at least (k+1)/8 independent constraints per site); with the lane's Lemma REG and (TM-gen) this gives no seed at any size at J_t, so Proposition V of row 712 no longer rests on a reading of van Enter-Shlosman. Consequence: no argument that reads the weight only through group, dimension, reflection positivity, positive characters, one well and the small-field quadratic form can give, at every coupling, a seed, a differentiable free energy, or clustering on periodic tori that is locally uniform in the coupling; a proof must read a number of the Wilson weight (ARGUED: the large-field suppression rate against the small-field entropy). OPEN: (PUR-io), every K-uniform step at order-one coupling, and any seed for Wilson above 0.52021.
