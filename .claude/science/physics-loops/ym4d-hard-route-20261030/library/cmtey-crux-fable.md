# cmtey-crux-fable: the SU(2) mass gap at the physical scale (the crux)

Runner: Claude Fable 5.2 (laptop session, subagent of the lead; FINISH row 2482 footer).
Brief: ~/ym4d-lead/crux-fable/BRIEF.txt (319 lines), read in full before any other step.
Scripts and Lean files: ~/ym4d-lead/crux-fable/ym4d-cmtey-crux-fable/.
Labels used: PROVED (complete written proof in this file), CHECKED (by whom), ARGUED, GUESSED, CITED (file and line).
A floating-point computation or a finite example is a guide, never a proof step.
RECALLED means: a statement about the literature from memory, primary text not opened in this session; no proof here uses one.

Status of this file: final for this session (second pass done, see the log). The last line is the RESULT.

## 0. Log

- 2026-12-17: brief read in full. Output file created with this write.
- 2026-12-17: record read (rows 778, 780, 843, 1007-1016, 1949, 2283, 2299, 2306, 2313, 2325, 2336, 2338, 2350, 2352,
  2431, 2434, 2437, 2441, 2473, 2476; several only in part, see section 9). Attack chosen (section 1). Falsifier
  criteria written (section 2) before any computation.
- 2026-12-17: falsifier run (section 2.1). Line 1 written and ended (section 3, K3). Finite-group counts checked by
  the Lean kernel on the Mac mini (section 5). Lines 2 and 4 stopped after one round each (sections 4, 6).
  Monte Carlo guide check of Lemmas 3.1 and 3.6 run. Outside-work files skimmed (section 9).
- 2026-12-17, second pass: this file and the brief re-read in full; every proof in sections 3 to 6 redone by hand.
  Corrections: (1) hypothesis (A) restated with two sufficient conditions (the first version claimed reflection
  positivity for any even period without an argument for period 2); (2) the first version of the RESULT line said
  that Lemma 3.6 gives "the same" bound as Theorem 3.3 for one field-dependent link move; that was an overstatement
  and is withdrawn (section 3.6 says what the lemma gives); (3) section 6 said "cube" where row 2441 has the torus
  D^4. Added: Lemma 3.7 (a field-dependent spread, exact first-order exponent) with guide checks (section 3.7),
  Lemma 3.8 (the two-dimensional spread over the whole torus, section 3.8), and items 11 and 12 of section 7.

## 1. How I chose the attack

### 1.1 Family and exact target

Family: SA. Target: `SeedSA L M g0 r` (LANE/ym4d-cmteu-kernel-seed/GapChain/SeedStatement.lean, lines 36-37): the set of
k with Phi_2(r L^k; betaAt L M k g0) <= 1/100 is infinite. Equivalent up to one doubling: `OneFoldSA L M g0 r`
(LANE/ym4d-cmtew-crux-fable/GapChain/OneFoldSA.lean, lines 106-107): the set of k with
h(r L^k; beta_k) = 2 log Z(r L^k x (2 r L^k)^3) - log Z((2 r L^k)^4) <= 1/100 is infinite.
The statements proved below are about the Wilson SU(2) measure on any torus at any beta > 0. None of them is a
statement at the physical scale of SA. I say this here so that no later line is read as more than it is.

### 1.2 What a proof of the seed must contain (ARGUED; elementary)

(R1) The exponent must be exact. On SA, beta_k/(k log L) -> 11/(3 pi^2), and the seed allows sides at most r L^k.
A statement "Phi_2(D; beta) <= 1/100 for one D <= exp(C beta)" gives the seed only when C <= 3 pi^2/11 (with
the subleading terms matched to betaAt). A bound that holds with one constant for theories with different one-loop
coefficients cannot do this. So a proof either goes through the release's own exact block identities down to its
unit scale (where the inverse coupling lies in [y, W'], y >= 2^1600; rows 2299/2306, checked) and then treats a box of
a fixed number r of unit cells, or it redoes a multi-scale analysis that produces the coefficient 11/(3 pi^2). This is
the sharper form of the T6 remark of row 2283 ("needs the one-loop sign and the exact Wilson form").

(R2) The source of the upper bound. The seed is an upper bound on a thermal quantity: exp(-h(D)) = Tr rho^2 for the
thermal state rho = T^D/Tr T^D of the cube (2D)^3 at time D. Three kinds of source exist on file (row 2325, census):
a convergent expansion, a variational or gluing bound, a kernel minorization. Each must act where the effective
coupling at the scale of the box is of order one. Between the release's unit scale and that scale the effective
coupling runs from below 2^-1600 to order one. No tool on file acts there, and I found none (sections 3 to 6).

(R3) Separations. A proof must fail for weak compact U(1), weak 5D SU(2), Q_8 and the binary tetrahedral group, the
coexistence twins, thin slabs and power-of-box couplings (the brief's list). I used this list as a filter on every
candidate mechanism before spending time on it.

### 1.3 Candidate mechanisms and the decision

The two-number form (row 2431, Corollary 4.2) splits the seed into an electric number, zbar(u) >= 3/4, and a neutral
number, theta^neu(u) <= 1/2. The electric number is a lower bound on twist ratios z_v = Z^v/Z, that is an upper bound
on the electric twist free energy F_v = -log z_v. The only general source of a lower bound on a ratio of partition
functions, outside expansions, is the Gibbs variational principle (Jensen). Reflection positivity and chessboard
estimates bound twisted and glued partition functions from above only (LANE/library/gap-direction3-max.md, section
5.3, attempt 4; a reading there, and I agree after trying). So the first line (section 3) is:

  Line 1. Variational spreading of the centre twist: F_v <= E[S^v o tau - S] for a Haar-preserving map tau, with
  the twist spread over a thick region, as in the abelian case where it gives the classical flux energy.

Passing the filter (R3): for compact U(1) the first-order spread works and gives the classical flux cost, which is the
true order in the Coulomb phase. For SU(2) the classical cost of a single-plane centre twist is zero ('t Hooft; lattice
form: Lemma K4, gap-direction3-max.md), so a variational bound that sees the classical cost would be SU(2)-selective.
The record already holds a failure of this line for one class of maps (row 1013 Lemma JEN; gap-direction3-max.md
attempt 7) and says "that no other Haar-preserving map does better is not claimed" (gap-direction3-max.md line 527).
I run the line to a theorem for the full class of constant two-sided link translations, and then for field-dependent
single-link moves.

The other lines (sections 4 to 6) were chosen as the next best sources: the coupling integral of the one-fold with
Gaussian domination (Line 2), exact finite-group controls as a test bench (Line 3), and the perturbative twist floor
(Line 4).

Mechanisms that I examined and did not run as lines, each with the reason, are in section 7.

## 2. Falsifier: criteria written before any computation

Mechanism under test: Line 1, first-order variational spreading of the centre twist by Haar-preserving link maps, as
the source of the electric number zbar >= 3/4.

Exact small case: the two-dimensional SU(2) Wilson model on an L x L torus with A = L^2 plaquettes. There
Z = a_0^A sum_j c_j^A and Z^v = a_0^A sum_j (-1)^(2j) c_j^A, j in {0, 1/2, 1, ...}, c_j = I_(2j+1)(beta)/I_1(beta)
(character expansion; a single negative plaquette is the centre twist of the torus). So z_v and the mean plaquette
xbar = (1/A) d/dbeta log Z are computable to machine precision from Bessel functions.

Criteria (fixed now; A in {4, 9, 16, 36}, beta in {0.5, 1, 2, 4, 8, 16, 32, 64}):

- (C1) Soundness of my own steps. The Jensen bound with the explicit two-dimensional map of section 3.4 must hold:
  F_v(exact) <= (4 - 2 sqrt 2) beta xbar at every tested (A, beta). A violation beyond rounding refutes Lemma 3.1,
  Lemma 3.2 or the map (a K2 against my own proof).
- (C2) The mechanism. Line 1 passes only if the best first-order exponent of the class is within a factor 10 of the
  exact F_v at (A, beta) = (16, 16) and at (16, 64), and the ratio does not grow with beta. By Theorem 3.3 the best
  exponent is at least beta xbar, so the ratio tested is beta xbar / F_v(exact). If it grows roughly like
  beta/log beta, the first-order class is dead as a source of order-one twist costs at weak coupling.
- (C3) Guide for the optimum of the class. Numerical minimisation of the first-order cost functional of section 3
  on small tori in two and four dimensions. Reported: whether the minimum is below the thin-sheet value 2 per
  transverse position. Theorem 3.3 predicts at least 1. A minimum below 1 refutes Theorem 3.3.

Expected outcome, stated before running: (C1) holds, (C2) fails (I expect the exact twist cost in two dimensions to
be about (1/2) log(pi beta/(2A)) from a theta-function estimate, against a first-order exponent of order beta),
(C3) gives 4 - 2 sqrt 2 in two dimensions and I do not know the value in four dimensions.

### 2.1 Falsifier results (run after the criteria above were on file)

Scripts and outputs: ym4d-cmtey-crux-fable/falsifier_2d.py (.out), falsifier_min.py (.out). Floating point; guides.

- (C1) HELD at all 32 points. Smallest slack (4 - 2 sqrt 2) beta xbar - F_v = 0.0723 at (A, beta) = (4, 0.5).
- (C2) FAILED, as expected. beta xbar / F_v = 34.1 at (16, 16) and 45.2 at (16, 64); at A = 4 it is 10.7, 17.0, 28.5
  at beta = 16, 32, 64. The exact twist cost grows like a logarithm: F_v = 1.385 at (16, 64), 2.199 at (16, 256).
  The first-order class is dead as a source of order-one twist costs at weak coupling. This is the two-dimensional
  face of Theorem 3.3.
- (C3) Two dimensions, L = 2, 3, 4: minimum found 1.17157288 = 4 - 2 sqrt 2 per twisted plaquette, equal to the
  explicit map of section 3.4. Three dimensions (L = 2, 3) and four dimensions (L = 2, 3): the best value found in
  24 to 60 restarts is 2.00000000 per transverse position, the thin sheet. No value below 1 anywhere, so Theorem 3.3
  is not refuted. GUESSED from this: in dimension 3 and 4 the thin sheet is the optimum of the class. I did not
  prove it (section 3.5).
- Correction of my own pre-stated estimate. The constant in "(1/2) log(pi beta/(2A))" was wrong. The character sum
  gives z_v = 1/(sqrt(2 pi beta/A) - 1) to leading order (ARGUED: c_j ~ exp(-2j(j+1)/beta), Poisson summation), that
  is F_v ~ (1/2) log(2 pi beta/A). The run agrees: at (16, 256) F_v = 2.1991 against log(sqrt(100.53) - 1) = 2.2002.
  Criterion (C2) did not use the constant.
- Addendum of the second pass. (C2) was run for the class T of constant translations. For the field-dependent spread of
  Lemma 3.8 (section 3.8) the same ratio is 10.5 at (16, 16) and 13.9 at (16, 64), and it still grows with beta at
  fixed A. So (C2) as written fails for that map too. Along beta between A and 2.6 A the ratio stays between 8.5 and
  11.4: in two dimensions the mechanism reaches the right scale, A of order beta, but not the small-box regime.

## 3. Line 1: variational spreading of the centre twist (K3 in four dimensions: PROVED for constant translations, exact values for one field-dependent family; PROVED to work in two dimensions)

Target inequality of the line: zbar(u) >= 3/4 on the torus u x (2D)^3 (the electric number of row 2431, Corollary 4.2),
through lower bounds z_v >= exp(-J) with J a first-order (Jensen) exponent.

### 3.0 Setting and notation

Lattice: a periodic torus with periods L_1, ..., L_d >= 2 (d = 4 unless said). A link l = (x, a) runs from its tail
t(l) = x to its head h(l) = x + e_a. Plaquette p = (x; a < b): U_p = U_(x,a) U_(x+a,b) U_(x+b,a)^(-1) U_(x,b)^(-1),
u_p = (1/2) tr U_p. Measure mu: density exp(beta sum_p u_p)/Z against product Haar measure on SU(2) (the brief's weight
differs by the constant factor exp(-beta * number of plaquettes), which cancels in every ratio used here).
E is the expectation in mu, xbar_p = E[u_p].

Twist in the plane (m, n): s_p = -1 on the set V of plaquettes (x; m, n) with x_m = x_n = 0, and s_p = +1 on all other
plaquettes of all orientations. Z^v is the partition function with weights exp(beta s_p u_p). So
z_v = Z^v/Z = E exp(-2 beta sum_(p in V) u_p). Each two-dimensional slice of the plane (m, n) (fixed transverse
coordinates) holds exactly one plaquette of V; there are L_r L_s slices (r, s the two other directions).
A twist v in several planes (t, i) at once has the union of the sets V as its negative set.

Hypothesis (A): xbar_p >= 0 for every plaquette p. Two sufficient conditions.
(A1) PROVED here. For a link l write sum_(p contains l) u_p = rho (1/2) tr(U_l W), rho >= 0, W in SU(2), both
functions of the other links (as in the proof of Lemma 3.6). Given the other links, X = U_l W has density proportional
to exp(beta rho (1/2) tr X) against Haar measure, and the mean of (1/2) tr X under that density is
I_2(beta rho)/I_1(beta rho) >= 0. So the sum of the means of the plaquettes at any link is >= 0. Where those
plaquettes have one common mean by symmetry, that mean is >= 0: every plaquette of a torus with four equal periods,
and the time-space plaquettes of u x (2D)^3 (the six plaquettes at a time-like link are time-space plaquettes, and
the permutations of the three equal spatial axes give them one mean).
(A2) RECALLED standard theorem, used only for this sign. If a plaquette has a direction with even period at least 4,
reflect in that direction through the hyperplane that bisects the plaquette. In the gauge where the links that cross
the two reflection hyperplanes are 1 (they form a forest when the period is at least 4),
u_p = (1/2) sum_(ab) F_ab conj(theta F)_ab with F the matrix of one side link and theta F its mirror image, and link
reflection positivity of the Wilson action (Osterwalder-Seiler) gives E[u_p] >= 0. I did not check period 2.
The tori of the brief's forms, (2D)^4 and u x (2D)^3 with D >= 3, satisfy (A2) for every plaquette.

### 3.1 Lemma (corner identity)

Class T of maps: tau = tau_(a,c), (tau U)_l = a_l U_l c_l, with arbitrary constants a_l, c_l in SU(2) for every link.
Every tau in T preserves product Haar measure.

Lemma 3.1 (PROVED). For p = (x; a < b) and tau in T,
  E[u_p o tau] = kappa_p E[u_p],   kappa_p = product over the four corners y of p of (1/2) tr X_(p,y),
  X_(p,x) = a_(x,b)^(-1) a_(x,a),            X_(p,x+a) = c_(x,a) a_(x+a,b),
  X_(p,x+a+b) = c_(x+a,b) c_(x+b,a)^(-1),    X_(p,x+b) = a_(x+b,a)^(-1) c_(x,b)^(-1).

Proof. Write 1 = (x,a), 2 = (x+a,b), 3 = (x+b,a), 4 = (x,b). Then
U_p(tau U) = a_1 U_1 c_1 a_2 U_2 c_2 c_3^(-1) U_3^(-1) a_3^(-1) c_4^(-1) U_4^(-1) a_4^(-1), and by cyclicity of the trace
tr U_p(tau U) = tr[ U_1 X_(p,x+a) U_2 X_(p,x+a+b) U_3^(-1) X_(p,x+b) U_4^(-1) X_(p,x) ].
mu is invariant under gauge transformations (gU)_l = g_t(l) U_l g_h(l)^(-1). Replace U by gU and integrate over
g with independent Haar variables at the four corners (the four corners are distinct sites because all periods are at
least 2). U_1 becomes g_x U_1 g_(x+a)^(-1), U_2 becomes g_(x+a) U_2 g_(x+a+b)^(-1), U_3^(-1) becomes
g_(x+a+b) U_3^(-1) g_(x+b)^(-1), U_4^(-1) becomes g_(x+b) U_4^(-1) g_x^(-1). So each X_(p,y) is replaced by
g_y^(-1) X_(p,y) g_y and nothing else changes. The Haar average of g^(-1) X g commutes with SU(2), so it is the scalar
(1/2) tr X. The expression is linear in each of the four insertions and the four averages are independent. QED

This is Lemma JEN (ii) of row 1013 (LANE/library/gap-invent-selective-max.md, lines 206-216) in the general two-sided
form; the method (gauge average of an inserted constant) is theirs. Credit: row 1013 (Claude Fable 5.2 max).

### 3.2 Lemma (link-end form; site rule)

For a site y and a direction a put w(y, +a) = a_(y,a) (the tail constant of the link leaving y) and
w(y, -a) = c_(y-a,a)^(-1) (the inverse of the head constant of the link arriving at y). These 2d elements per site are
independent free parameters: every constant a_l, c_l is used exactly once. Regard SU(2) as the unit sphere S^3 in R^4;
then (1/2) tr(w^(-1) w') = <w, w'>, the Euclidean inner product.

Lemma 3.2 (PROVED). (i) X_(p,x) = w(x,+b)^(-1) w(x,+a), X_(p,x+a) = w(x+a,-a)^(-1) w(x+a,+b),
X_(p,x+a+b) = w(x+a+b,-b)^(-1) w(x+a+b,-a), X_(p,x+b) = w(x+b,+a)^(-1) w(x+b,-b). Hence
kappa_p = product over the corners y of p of <w(y, e), w(y, e')>, where e, e' are the two link-ends of p at y.
(ii) At a site y, the four plaquettes of a plane (a, b) that have the corner y use the four pairs of ends
(+a,+b), (+b,-a), (-a,-b), (-b,+a): a closed 4-cycle on the four ends +a, +b, -a, -b.
Proof. (i) is substitution in Lemma 3.1. (ii): the plaquettes with corner y in the plane (a, b) are (y; a,b),
(y-a; a,b), (y-a-b; a,b), (y-b; a,b), and y is their corner of type x, x+a, x+a+b, x+b in this order; read the pairs
from (i). QED

So the Jensen exponent of tau in T is, with t_(p,y) = <w(y,e), w(y,e')>,

  z_v >= exp(-J),   J = beta sum_p xbar_p (1 - s_p product_(y in p) t_(p,y)).                                  (3.1)

(Jensen: z_v = E exp(beta sum_p (s_p u_p o tau - u_p)) because tau preserves Haar measure; then Lemma 3.1.)
The thin sheet is tau = identity: J = 2 beta sum_(p in V) xbar_p.

Guide check of the bookkeeping (not a proof step): mc_check_lemmas.py samples the two-dimensional model on a 3 x 3
torus at beta = 2 (40000 chains) and compares E[u_p o tau] with kappa_p E[u_p] for random constants; with kappa_p of
order one the two agree within the statistical error on all nine plaquettes (for example 0.23327 against 0.23304,
0.12022 against 0.11955; outputs mc_check_lemmas.out and mc_check_lemmas_moderate.out). The same script checks Lemma
3.6 with an axis taken from the staple sum: 0.66325 against 0.66311.

### 3.3 Theorem (no constant two-sided translation beats half the thin sheet)

Theorem 3.3 (PROVED). Assume (A). Let v be a twist whose negative set contains the set V of the plane (m, n) and no
other plaquette of that orientation. For every tau in T, and for every mixture of maps in T,
  J >= beta xbar_(mn) L_r L_s,
where xbar_(mn) is the common mean of the plaquettes of orientation (m, n). The thin sheet has J = 2 beta xbar_(mn) L_r L_s
for a single-plane twist. So within T the first-order bound is never better than z_v >= exp(-beta xbar_(mn) L_r L_s).

Proof. By (A) and |product t| <= 1 every term of (3.1) is non-negative. Keep only the plaquettes of orientation (m, n);
by translation invariance they have the same mean. They split into L_r L_s slices, each a two-dimensional torus S with
exactly one plaquette p_0 with s = -1. It is enough to show C_S = sum_(p in S) (1 - s_p kappa_p) >= 1.
Case 1: some p in S has s_p kappa_p <= 0. Then that term is at least 1.
Case 2: s_p kappa_p > 0 for every p in S. Then no t_(p,y) vanishes; put eps_(p,y) = sign t_(p,y). The product of
eps_(p,y) over all pairs (p, y), p in S, y a corner of p, equals product_p sign(kappa_p) = product_p s_p = -1.
Each site y of S is a corner of exactly four plaquettes of S. So some site y_0 has an odd sign product. By Lemma
3.2 (ii) its four corner factors are t_i = <u_i, u_(i+1)>, i = 1..4 cyclic, for the four unit vectors
u_1 = w(y_0,+m), u_2 = w(y_0,+n), u_3 = w(y_0,-m), u_4 = w(y_0,-n). Let alpha_i in [0, pi/2) with cos alpha_i = |t_i|.
Put u'_1 = u_1, u'_2 = eps_1 u_2, u'_3 = eps_1 eps_2 u_3, u'_4 = eps_1 eps_2 eps_3 u_4. Then <u'_i, u'_(i+1)> = |t_i|
for i = 1, 2, 3, so the spherical distances are d(u'_i, u'_(i+1)) = alpha_i, and
<u'_4, u'_1> = eps_1 eps_2 eps_3 t_4 = (eps_1 eps_2 eps_3 eps_4) |t_4| = -|t_4|, so d(u'_4, u'_1) = pi - alpha_4.
The triangle inequality on S^3 gives pi - alpha_4 <= alpha_1 + alpha_2 + alpha_3, that is sum_i alpha_i >= pi.
For the four plaquettes p_i at y_0: 1 - s kappa = 1 - |kappa_(p_i)| >= 1 - |t_i| = 1 - cos alpha_i. The function
1 - cos is convex and increasing on [0, pi/2], so sum_i (1 - cos alpha_i) >= 4 (1 - cos(pi/4)) = 4 - 2 sqrt 2 > 1.
For a mixture, Jensen gives the average of the exponents, which is at least the minimum. QED

Consequence for the electric number (reach). On u x (2D)^3 every non-zero v twists at least one plane (t, i), with
transverse area (2D)^2. A first-order certificate from T gives at best sum_(v != 0) z_v >= 7 exp(-beta xbar_(ti) (2D)^2).
zbar >= 3/4 needs sum_(v != 0) z_v >= 5, so the certificate needs beta xbar_(ti) (2D)^2 <= log(7/5) < 0.337, with
(2D)^2 >= 9216 (16 u <= D, u >= 3), that is beta xbar_(ti) <= 3.7 * 10^-5. Largest side reached on SA: none, given
any lower bound xbar_(ti) >= 10^-4 at the family's couplings. Such a bound is on file for large beta: mean plaquette
>= 1 - 2/beta (Theorem GD of row 1949, CITED from LANE/library/gap-band-ledger-opus.md line 243; I did not open its
hypotheses on the torus, and I re-derived the bound from Gaussian domination in this session, same model lineage,
not an independent check). I did not write a proof of a lower bound on xbar here.

What it tells apart and what it uses. The proof uses gauge invariance, Haar measure, and the fact that the conjugation
average of a group element is a scalar (irreducibility of the defining representation). It holds verbatim for Q_8, the
binary tetrahedral group, SU(2) in any dimension, the twins, any coupling profile. It fails for compact U(1), where
the conjugation average is the identity map and the first-order spread gives the classical flux energy. So the
first-order method is blind exactly where the SU(2) twist is cheap. Kill kind: K3 (one proof style; the target is
untouched).

### 3.4 The optimum in two dimensions (PROVED upper value; guide for the lower)

In d = 2 (one slice, V = {p_0}, p_0 = (0; 1, 2)) take g = exp(i pi sigma_3/4) and the constants
a_((0,0),1) = g^(-3), c_((-1,0),1) = g, c_((0,-1),2) = g^2, all others 1. Then w(0,+1) = g^(-3), w(0,+2) = 1,
w(0,-1) = g^(-1), w(0,-2) = g^(-2); the four corner factors at the origin are cos(3 pi/4) for p_0 and cos(pi/4) for the
three other plaquettes at the origin, and (3.1) gives J = (4 - 2 sqrt 2) beta xbar (PROVED by substitution). By the
proof of Theorem 3.3 no map of T with all s_p kappa_p > 0 does better. The numerical minimum in d = 2 is the same
number (section 2.1, guide). The exact two-dimensional model confirms the inequality at 32 points (C1).

### 3.5 What is not proved about the class T

In d = 3 and d = 4 the minimisation found nothing below the thin sheet (guide). At the identity map the second
variation of (3.1) in d = 4 is positive (ARGUED: the form is half the Laplacian of the complete multipartite graph
K_(2,2,2,2) on the eight ends of a site, eigenvalues 0, 3, 4, minus a rank-one term of norm 2). I did not prove that
the thin sheet is the global optimum of T in d = 4. Theorem 3.3 leaves a factor 2.

### 3.6 Round 2: field-dependent moves (Lemma 3.6 and Lemma 3.7 PROVED; frames in general ARGUED)

Lemma 3.6 (PROVED). Let tau move one link l: (tau U)_l = U_l g, with g = g(U_(l'), l' != l) any measurable function of
the other links, and leave the other links fixed. Then tau preserves Haar measure and
  E[ sum_(p contains l) u_p o tau ] = E[ (1/2) tr g * sum_(p contains l) u_p ].
Proof. For SU(2), tr W = tr W^(-1), so each plaquette that contains l can be written u_p = (1/2) tr(U_l S_p) with S_p
in SU(2) a product of the three other links of p. The sum Sigma = sum_(p contains l) S_p is a real quaternion, so
Sigma = rho W with rho >= 0 and W in SU(2), both functions of the other links, and
sum_(p contains l) u_p = rho (1/2) tr(U_l W). Put X = U_l W. Conditionally on the other links, X has density
proportional to exp(beta rho (1/2) tr X) against Haar measure. This is a class function, so the conditional law of X
is invariant under X -> h X h^(-1). After the move the sum is rho (1/2) tr(U_l g W) = rho (1/2) tr(X g') with
g' = W^(-1) g W, a function of the other links. Average over h with Haar measure:
E[(1/2) tr(X g') | others] = E[(1/2) tr(h X h^(-1) g') | others] = E[(1/2) tr(X h^(-1) g' h) | others], and the Haar
average of h^(-1) g' h is the scalar (1/2) tr g' = (1/2) tr g. So
E[sum u_p o tau | others] = (1/2) tr g * rho E[(1/2) tr X | others] = (1/2) tr g * E[sum u_p | others]; g depends on the
other links only, so it can be taken inside; take expectations. Haar measure is preserved because the map changes
one link by a right translation that depends on the other links only (a triangular bijection). QED

What Lemma 3.6 says and what it does not. It is an identity for the unsigned energy of the plaquettes at one link:
a rotation of one link by g multiplies the mean of that energy by (1/2) tr g, whatever axis the neighbouring field
selects. It is not a bound on the twist exponent. A link lies in at most one plaquette of V, so a one-link move
changes at most the terms of (3.1) at that link, and the rest of the sheet keeps its thin-sheet cost. I state no
theorem on the twist exponent of general field-dependent maps.

Lemma 3.7 (PROVED; a field-dependent spread with a constant base axis). Let 1 <= ell <= L_n. For a site y with
y_m = 1 and level j = y_n in {1, ..., ell - 1} put y^0 = y - j e_n (level 0),
  W(y) = U_(y^0,n) U_(y^0+e_n,n) ... U_(y-e_n,n)   (the j links of direction n from y^0 to y),
  c(y) = W(y)^(-1) R_j W(y),   R_j = exp(i (pi - pi j/ell) sigma_3),
and c(y) = 1 at every other site. Let tau multiply each link (x, m) with x_m = 0 on the right by c(x + e_m) and fix
all other links. Then tau preserves Haar measure, and for the single-plane twist V of 3.0:
 (i)   E[s_p u_p o tau] = cos(pi/ell) xbar_p for the plaquettes p = (x; m, n) with x_m = 0 and x_n in {0, ..., ell-1};
 (ii)  E[u_p o tau] = cos(pi j/ell)^2 xbar_p for the plaquettes of a plane (m, r), r a transverse direction, with
       x_m = 0 and level x_n = j in {1, ..., ell - 1};
 (iii) u_p o tau = u_p and s_p = 1 for every other plaquette.
Hence z_v >= exp(-J_ell) with, for ell >= 2 (ell = 1 is the thin sheet),
  J_ell = beta L_r L_s [ xbar_(mn) ell (1 - cos(pi/ell)) + (ell/2) (xbar_(mr) + xbar_(ms)) ].                    (3.2)
In dimension d the last bracket is the sum over the d - 2 transverse directions; in d = 2 it is absent.

Proof. Haar measure: c depends only on links of direction n, and tau fixes them; for fixed values of those links tau
is a right translation of each moved link. (iii): the moved links are the (x, m) with x_m = 0 and x_n in
{1, ..., ell-1}. A link (x, m) lies in the plaquettes (x; m, b) and (x - e_b; m, b), b != m. For b = n these are the
plaquettes of (i) (levels x_n and x_n - 1, so levels 0 to ell - 1); for b transverse they are the plaquettes of (ii).
The plaquettes of V are those of (i) at level 0.
A general remark for (i) and (ii). Let P be the trace of a product of link variables and their inverses along a closed
lattice path, with constant matrices inserted at some sites of the path. Under a gauge transformation
U_l -> Omega_t(l) U_l Omega_h(l)^(-1) consecutive link factors share a site, so every Omega cancels except at the
insertions: an insertion R at a site z is replaced by Omega_z^(-1) R Omega_z, and nothing else changes. Since mu is
gauge invariant, E[P] is unchanged if each insertion is replaced by its conjugation average over Haar measure on
Omega_z, independently for insertions at distinct sites; that average is the scalar (1/2) tr R (as in Lemma 3.1).
(i) Let p = (x; m, n), x_m = 0, x_n = j, y = x + e_m, and number the links 1 = (x, m), 2 = (y, n), 3 = (x + e_n, m),
4 = (x, n). Then U_p(tau U) = U_1 c(y) U_2 c(y + e_n)^(-1) U_3^(-1) U_4^(-1). Put R = exp(i (pi/ell) sigma_3).
If 1 <= j <= ell - 2, then W(y + e_n) = W(y) U_2 and
c(y) U_2 c(y + e_n)^(-1) = W^(-1) R_j W U_2 U_2^(-1) W^(-1) R_(j+1)^(-1) W U_2 = W^(-1) R W U_2, W = W(y), because
R_j R_(j+1)^(-1) = R. If j = ell - 1 >= 1, then c(y + e_n) = 1 and R_(ell-1) = R: the same formula. If j = 0 and
ell >= 2, then c(y) = 1, W(y + e_n) = U_2 and U_2 c(y + e_n)^(-1) = R_1^(-1) U_2 = -R U_2, because
R_1^(-1) = exp(-i pi sigma_3) R = -R; here put W(y) = 1 and y^0 = y. With s_p = -1 at level 0 and s_p = 1 otherwise,
in all cases s_p u_p(tau U) = (1/2) tr( U_1 W(y)^(-1) R W(y) U_2 U_3^(-1) U_4^(-1) ). This is the trace along the
closed path x -> y -> (down the n-line to y^0) -> (back up to y) -> y + e_n -> x + e_n -> x with the one insertion R
at y^0. By the remark its mean is (1/2) tr R E[u_p] = cos(pi/ell) xbar_p. (For ell = 1, tau is the identity, R = -1.)
(ii) Let p have the links (x, m), (y, r), (x + e_r, m), (x, r) with x_m = 0, x_n = j in {1, ..., ell-1}, y = x + e_m.
Then u_p(tau U) = (1/2) tr( U_(x,m) c(y) U_(y,r) c(y + e_r)^(-1) U_(x+e_r,m)^(-1) U_(x,r)^(-1) ) with
c(y) = W(y)^(-1) R_j W(y) and c(y + e_r)^(-1) = W(y + e_r)^(-1) R_j^(-1) W(y + e_r). This is the trace along a closed
path with two insertions, R_j at y^0 and R_j^(-1) at y^0 + e_r. The two sites are distinct because L_r >= 2. By the
remark the mean is ((1/2) tr R_j)((1/2) tr R_j^(-1)) xbar_p = cos(pi - pi j/ell)^2 xbar_p = cos(pi j/ell)^2 xbar_p.
(3.2): Jensen as in (3.1). Per transverse position the plane (m, n) has ell plaquettes of (i), each with
1 - cos(pi/ell); each transverse direction has one plaquette of (ii) per level, and
sum_(j=1..ell-1) sin(pi j/ell)^2 = ell/2 for ell >= 2. QED

Consequences of Lemma 3.7.
(a) Two dimensions (PROVED). J_ell = beta xbar ell (1 - cos(pi/ell)): 2, 2, 1.5, 1.1716, 0.9549 times beta xbar for
ell = 1, ..., 5, and at most pi^2/(2 ell) times beta xbar for every ell. With ell = L_n:
F_v <= beta xbar L_n (1 - cos(pi/L_n)) <= pi^2 beta xbar/(2 L_n). For ell >= 5 this is below beta xbar, the floor of Theorem 3.3. So Theorem 3.3 is a statement
about constant translations only. A frame that the field carries along one direction does better in two dimensions,
where no transverse plaquette exists. Lemma 3.8 (section 3.8) improves L_n to the whole area A.
(b) Three and more dimensions (PROVED from (3.2)). J_ell >= J_1 (the thin sheet, 2 beta xbar_(mn) L_r L_s) for every
ell whenever xbar_(mr) + xbar_(ms) >= 0.42 xbar_(mn): the condition for J_ell < J_1 is
xbar_(mr) + xbar_(ms) < (2/ell)(2 - ell (1 - cos(pi/ell))) xbar_(mn), and the factor is 0, 0.3333, 0.4142, 0.4180,
0.3987, 0.3734, 0.3478, 0.3238 (rounded) for ell = 2, ..., 9 and at most 4/ell <= 0.4 for ell >= 10. With equal means
J_ell/J_1 = (ell (1 - cos(pi/ell)) + ell)/2 >= 2 for ell >= 2 in d = 4. The transverse plaquettes pay because the base
axis is a constant in a gauge-invariant measure: the frames at neighbouring base points are uncorrelated.
(c) GUESSED, not proved, no computation run. If the base axis is itself carried along the transverse directions (an
adjoint frame on the hyperplane x_m = 1 built from the field), the transverse cost becomes the energy of the best
adjoint section in the three-dimensional background field. Two rough estimates (transport along a comb; a tadpole
estimate of the lowest adjoint eigenvalue) give an exponent per unit of transverse area of order beta^a with
1/2 <= a <= 2/3, at a thickness ell of order beta^(1-a). On file for bare links: no frame is parallel to accuracy
1/L (gap-direction3-max.md section 5.3, attempts 2, 3, 5, 6 and Lemma FR, ARGUED there; row 1013 section 5.1). A
frame from blocked fields is Balaban's small-field extraction and exists only where the effective coupling is small
(row 1013 section 5.1, RECALLED there). At the scale of the seed it is of order one.

Guide checks of Lemma 3.7 (not proof steps), spread_check.py: the two-dimensional bound of (a) holds against the exact
model at all 45 tested points; Monte Carlo on small tori in d = 2 and d = 3 agrees with (i) and (ii) within
statistical error. Details in section 3.7.

Where and why Line 1 stops: in four dimensions a first-order bound pays a positive power of beta per unit of
transverse area in lattice units for every family I can evaluate (2 beta for the thin sheet, at least beta for
constant translations, (3.2) for the constant-axis spread), and the admissible areas are at least 9216. The mechanism
itself is sound: in two dimensions it reaches the physical scale uniformly in the cutoff (Lemma 3.8). What fails in
four dimensions is the frame: the rotation axis must be carried by the field across the transverse planes, and the
curvature there (cycles of transverse links) breaks it. A frame that survives needs a controlled change of scale. Two
rounds, no lemma at a coupling of the band that moves the four-dimensional estimate. Line ended. Kill kind K3.

### 3.7 Guide checks of Lemma 3.7 (floating point; not proof steps)

Script ym4d-cmtey-crux-fable/spread_check.py; outputs spread_check_a.out, spread_check_b2.out, spread_check_b3.out,
spread_check_b2_rerun.out.

- Exact two-dimensional model (Part A). F_v(exact) <= beta xbar ell (1 - cos(pi/ell)) at all 45 tested points
  (A in {4, 16, 36}, beta in {0.5, 1, 2, 4, 8, 16, 32, 64, 256}, ell = sqrt(A) and ell = A/2). Smallest slack 0.0169
  at (A, beta, ell) = (36, 0.5, 18). The test is weak: the bound is far above the exact value at every point.
- Monte Carlo (Part B): Metropolis, independent chains, 30 measurements per chain, error = standard error over chains.
  Identity (i) has the factor cos(pi/ell); identity (ii) has the factor cos(pi j/ell)^2. "Deviation" is the measured
  E[s_p u_p o tau] minus the factor times the measured E[u_p].
  - d = 2, torus 3 x 3, beta = 2, ell = 3, 20000 chains: three plaquettes of (i); deviations +0.0005, +0.0013,
    +0.0004 with errors 0.0005. The second is 2.6 standard errors. Rerun with a new seed and 80000 chains:
    +0.0004, +0.0003, -0.0003 with errors 0.0003 (largest 1.5 standard errors).
  - d = 2, torus 4 x 4, beta = 3, ell = 4, 40000 chains: four plaquettes of (i); largest deviation 1.0 standard error.
  - d = 3, torus 2 x 3 x 2, beta = 2, ell = 3, 20000 chains: six plaquettes of (i) and four of (ii) (values near 0.23
    and 0.12, errors 0.0005 to 0.0006); largest deviation 2.1 standard errors.
  - d = 3, torus 2 x 4 x 2, beta = 2.5, ell = 4, 12000 chains: eight plaquettes of (i) and six of (ii), two of them
    with predicted factor 0 (measured +0.0017 and 0.0000 with errors 0.0009); largest deviation 2.5 standard errors.
  Over the first three runs the 27 deviations, in units of their errors, have a sum of squares of about 43. That is
  a little high for 27 (observables of one run share the chains and are correlated). The rerun did not reproduce the
  largest deviation. A wrong factor would show as a deviation of order 0.01 to 0.2, that is 20 to 400 standard
  errors. I read the checks as agreement; they are guides and no proof step uses them.

### 3.8 Two dimensions: the spread over the whole torus (PROVED; a positive control for the mechanism, not a statement about the four-dimensional estimate)

Lemma 3.8 (PROVED). On the two-dimensional torus L_m x L_n (both periods >= 2, A = L_m L_n plaquettes, one twisted
plaquette), for every beta >= 0,
  z_v >= exp( - beta xbar A (1 - cos(pi/A)) ) >= exp( - pi^2 beta xbar/(2A) ).

Proof. Step 1 (tree gauge). Sites (k, j), k mod L_m, j mod L_n;
p_(k,j) = U_((k,j),m) U_((k+1,j),n) U_((k,j+1),m)^(-1) U_((k,j),n)^(-1). Let T be the set of the links ((k,j),n) with
j <= L_n - 2 (all k) and ((k,0),m) with k <= L_m - 2. T is a spanning tree: it has A - 1 links, every site is joined to
(k,0) inside its column, and the sites (k,0) are joined along level 0. For a gauge-invariant integrable F, the
integral of F against product Haar measure equals the integral of F over the A + 1 links outside T with the links of
T set to 1. (For fixed values of the links of T let g be the gauge transformation with g = 1 at (0,0) that maps them
to 1. F(U) = F(U^g), and for fixed tree links the map U_l -> g_t(l) U_l g_h(l)^(-1) of the other links preserves Haar
measure.) So Z and Z^v are integrals over M_(k,j) = U_((k,j),m) (1 <= j <= L_n - 1, all k), Q = U_((L_m-1,0),m) and
N_k = U_((k,L_n-1),n) (all k), with weight prod_p w(p), w(X) = exp(beta (1/2) tr X) (w(-X) on the twisted plaquette), and
  p_(k,j) = M_(k,j) M_(k,j+1)^(-1) for j <= L_n - 2,    p_(k,L_n-1) = M_(k,L_n-1) N_(k+1) M_(k,0)^(-1) N_k^(-1),
where M_(k,0) = 1 for k <= L_m - 2, M_(L_m-1,0) = Q, N_(L_m) = N_0.
Step 2 (plaquette variables). For k <= L_m - 2 put P_(k,j) = p_(k,j), j <= L_n - 2. Then
M_(k,j) = (P_(k,0) ... P_(k,j-1))^(-1), and (M_(k,1), ..., M_(k,L_n-1)) -> (P_(k,0), ..., P_(k,L_n-2)) is a bijection that
preserves Haar measure (P_(k,0) = M_(k,1)^(-1); for fixed M_(k,j), P_(k,j) = M_(k,j) M_(k,j+1)^(-1) is a translate of the
inverse of M_(k,j+1)). With Pi_k = P_(k,0) ... P_(k,L_n-2) the wrap plaquette is W_k = p_(k,L_n-1) = Pi_k^(-1) N_(k+1) N_k^(-1),
so N_(k+1) = Pi_k W_k N_k. For k = 0, ..., L_m - 2 this is a Haar-preserving bijection
(N_1, ..., N_(L_m-1)) -> (W_0, ..., W_(L_m-2)) for fixed N_0 and P's, and N_(L_m-1) = G N_0 with
G = [Pi_(L_m-2) W_(L_m-2)] ... [Pi_0 W_0]. In the last strip put P_(L,j) = p_(L_m-1,j), j <= L_n - 2. Then
M_(L_m-1,j) = (P_(L,0) ... P_(L,j-1))^(-1) Q, a Haar-preserving bijection for fixed Q, and the last plaquette is
  W_L = p_(L_m-1,L_n-1) = Pi_L^(-1) Q N_0 Q^(-1) N_0^(-1) G^(-1),    Pi_L = P_(L,0) ... P_(L,L_n-2).
So Z is an integral over Q, N_0 and A - 1 independent Haar variables X_i, the plaquettes other than the last one. List
them in the order of the word Pi_L W_L G: X_1, ..., X_(q-1) are the factors of Pi_L (q = L_n), and X_(q+1), ..., X_A
are the factors of G in order. The weight is prod_(i != q) w(X_i) * w(W_L) with
  W_L = (X_1 ... X_(q-1))^(-1) [Q, N_0] (X_(q+1) ... X_A)^(-1),    [Q, N_0] = Q N_0 Q^(-1) N_0^(-1).
Take the twisted plaquette to be the last one (by translation invariance Z^v does not depend on the choice): Z^v has
w(-W_L) in place of w(W_L).
Step 3 (the map). Let R = exp(i (pi/A) sigma_3), so R^A = -1. Substitute X_i = R^(-(i-1)) Y_i R^i for i != q; this
preserves Haar measure. Then X_1 ... X_(q-1) = Y_1 ... Y_(q-1) R^(q-1) and
X_(q+1) ... X_A = R^(-q) Y_(q+1) ... Y_A R^A = - R^(-q) Y_(q+1) ... Y_A, so W_L(X) = - R^(-(q-1)) W_L(Y) R^q. Since w is a
class function, w(X_i) = w(Y_i R) and w(-W_L(X)) = w(W_L(Y) R). Hence Z^v is the integral of prod_p w(V_p R), where
V_p runs over the A plaquette variables Y_i (i != q) and W_L(Y).
Step 4 (Jensen). Let nu be the probability measure with density prod_p w(V_p)/Z in the variables (Q, N_0, Y). Then
z_v = E_nu exp( beta sum_p [(1/2) tr(V_p R) - (1/2) tr V_p] ) >= exp( beta sum_p E_nu[(1/2) tr(V_p R) - (1/2) tr V_p] ).
nu is invariant under the conjugation of Q, N_0 and all Y_i by one group element Omega (W_L is conjugated too; w and
Haar measure are invariant). So E_nu[(1/2) tr(V_p R)] = E_nu[(1/2) tr(V_p Omega^(-1) R Omega)] for every Omega. The Haar
average of Omega^(-1) R Omega is the scalar cos(pi/A). So E_nu[(1/2) tr(V_p R)] = cos(pi/A) E_nu[(1/2) tr V_p], and
E_nu[(1/2) tr V_p] = xbar by Step 1. Last, 1 - cos x <= x^2/2. QED

What it shows. In two dimensions the physical area is proportional to A/beta (RECALLED standard facts: the string
tension is -log(I_2(beta)/I_1(beta)), about 3/(2 beta) at large beta). Lemma 3.8 gives z_v >= exp(-pi^2/(2C)) on every torus with
A >= C beta, uniformly in beta; for example z_v >= 0.92 for A >= 60 beta. So in two dimensions the first-order
variational spread proves the analogue of the electric number at one physical size, uniformly in the cutoff, with no
expansion and without the exact solution. The two-dimensional model is exactly solvable, so this is a control for the
mechanism and no new fact about that model.
Guide (spread_full_area_2d.py, mpmath, 220 digits): against the exact model the bound holds at all 60 tested points
(A in {4, 9, 16, 36, 100}, beta from 0.25 to 1024). The ratio bound/exact is between 8.5 and 11.4 at the tested points
with A <= beta <= 2.6 A (8.5 at (4, 4), 10.2 at (16, 32), 10.1 at (36, 64), 10.1 at (100, 128), 11.4 at (100, 256)). It
grows like beta/log beta for beta much larger than A (a small box) and is very large for beta much smaller than A,
where the exact cost is exponentially small.

Why the construction does not carry to four dimensions (ARGUED). The map of Step 3 multiplies tree-gauge variables by
constants: it rotates links about an axis that the field carries along the tree. On the two-dimensional torus every
plaquette is a free variable or the one dependent variable, so every plaquette gets one insertion. In four dimensions
two rotated parallel links cancel on a transverse plaquette only when the link that joins them is a tree link. The
transverse links of an (r, s) plane contain cycles, and the tree cannot contain them together with the lines along n.
So a positive fraction of the transverse plaquettes gets two separated insertions and pays as in Lemma 3.7 (ii). The
designs I counted give at least 3 beta xbar per transverse position, against 2 beta xbar for the thin sheet (counts
for a few trees; not a theorem). Using the smallness of the plaquette angles instead of exact tree links is the
GUESSED item (c) of section 3.6.

## 4. Line 2: the one-fold as a coupling integral, with Gaussian domination (stopped after one round)

Target inequality of the line: h(D; beta) <= 1/100 at one side D, by integrating in the coupling at fixed side.

Identity (PROVED; the one-fold form of row 2313's identity for Phi_2). Let xbar_X(b) be the mean of u_p over all
plaquettes of the torus X at coupling b. Since d/db log Z_b(X) = -(number of plaquettes of X)(1 - xbar_X(b)), Z_0 = 1,
and D x (2D)^3 has 48 D^4 plaquettes while (2D)^4 has 96 D^4,
  h(D; beta) = 96 D^4 * integral from 0 to beta of [ xbar_(D x (2D)^3)(b) - xbar_((2D)^4)(b) ] db.               (4.1)
So OneFoldSA asks that the finite-temperature shift of the mean plaquette, integrated over all couplings up to beta_k,
is at most 1/(9600 D^4).

What the tools on file give. Gaussian domination (Theorem GD of row 1949, CITED) bounds each mean, 1 - xbar <= 2/b, so
(4.1) gives h <= C D^4 (1 + log beta): the elementary volume bound of row 2313. The same theorem bounds the covariance
of the time-like plaquette field by 2/b times the identity, but gauge invariance makes that covariance diagonal in the
plaquettes (ARGUED: the shifted variables transform at two distinct sites), so it carries no information between
distant plaquettes. The seed needs the difference of two means to accuracy D^(-4). At b <= 0.816 the polymer expansion
does that. For b in the band this is the fixed-side crossover: node B of row 2350, route (T-down) of rows 720 and
1610-1646 (CITED from row 2350's text). The sign of the integrand (monotonicity of h in beta at fixed side) would
already be a tool; I found no correlation inequality for it, and row 2473 records a failed attempt (CITED).

Where and why it stops: every tool I have bounds one mean on one torus; none compares two tori to accuracy D^(-4)
without a convergent expansion. No lemma. Its content is on file, so I stopped after one round.

## 5. Line 3: exact finite-group controls at beta = infinity (PROVED; counts checked by the Lean kernel)

Purpose: the brief lists Q_8 and the binary tetrahedral group 2T as theories a proof must tell apart, with
"finite gauge groups order at weak coupling (row 780, ARGUED)". This section gives exact numbers at a fixed side.
It is a statement about control theories. It is not a statement about SU(2).

Setting. G a finite subgroup of SU(2) with -1 in G. Torus Lambda with all periods >= 2 and V sites.
Z_beta^G(Lambda) = |G|^(-4V) sum over U in G^links of product_p exp(-beta (1 - s_p u_p)) (s = 1: untwisted).
For tau in {0,1}^(pairs a<b) let N_tau(G) be the number of (g_0, ..., g_3) in G^4 with g_a g_b = (-1)^(tau_ab) g_b g_a
for all a < b; N_0 = c_4(G) is the number of commuting 4-tuples. A twist v has tau_ab = 1 exactly on its planes.

Proposition 5.1 (PROVED, given the standard facts named in the proof).
(a) lim_(beta -> infinity) Z_beta^(G,v)(Lambda) = N_tau(v)(G) |G|^(-3V-1). In particular
    lim Z_beta^G(Lambda) = c_4(G) |G|^(-3V-1), lim z_v = N_tau(v)(G)/c_4(G), and for every D >= 2
    lim Phi_2^G(D; beta) = 15 log( c_4(G)/|G| ).
(b) 0 <= Z_beta^(G,v) - lim <= exp(-beta gamma_G), gamma_G = min over W in G, W not central, of (1 - |(1/2) tr W|)
    (gamma = 1 for Q_8, 1/2 for 2T).
(c) Q_8: c_4 = 736, N_tau = 96 for each of the seven non-zero time-space twists and the three spatial single-plane
    twists. So Phi_2 -> 15 log 92 = 67.83, every z_v -> 3/23, zbar -> 11/46 = 0.239.
    2T: c_4 = 5856, N_tau = 96 for the same ten twists. So Phi_2 -> 15 log 244 = 82.46, z_v -> 1/61,
    zbar -> 17/122 = 0.139.

Proof. (a), (b): u_p = s_p exactly when U_p = s_p 1, and otherwise 1 - s_p u_p >= gamma_G (for U_p = -s_p the value is
2 >= gamma_G). So Z_beta^(G,v) = |G|^(-4V) #F_s + R with 0 <= R <= exp(-beta gamma_G), F_s the set of U with
U_p = s_p for all p. It remains to show #F_s = |G|^(V-1) N_tau.
Step 1 (s = 1). The based gauge group (g_x in G, g = 1 at one site) acts freely on F_1. Fix a spanning tree; each orbit
has exactly one member with U = 1 on the tree. Such a member assigns an element of G to every link off the tree, with
one relation per plaquette. This is a homomorphism to G from the fundamental group of the 2-complex (standard
presentation: generators the links off a spanning tree, relations the 2-cells). The 2-skeleton of the cubical torus
has fundamental group Z^4. So #F_1 = |G|^(V-1) #Hom(Z^4, G) = |G|^(V-1) c_4(G).
Step 2 (general s). Let G' = G/{1,-1}. If U is in F_s, its image U' in G' is flat. Conversely, for flat U' and a lift
U, sigma_p = U_p is a {1,-1}-valued 2-cocycle, and another lift eps U (eps a sign per link) has sigma (delta eps).
So the lifts with sigma = s form the empty set or a coset of the group of Z_2 1-cocycles, which has
2^(V-1) * 2^4 elements (coboundaries times H^1(T^4; Z_2)). The class of sigma in H^2(T^4; Z_2) depends on U' only, and
it is determined by its values on the six coordinate 2-tori; the value on the (a,b) torus is the product of the
plaquettes of that torus, which equals the commutator g_a g_b g_a^(-1) g_b^(-1) of the holonomies of U along the two
coordinate circles (all plaquette values are central). Hence the flat U' of class tau number
|G'|^(V-1) * (N_tau/16) by Step 1 for G' (a homomorphism Z^4 -> G' of class tau has 16 lifts (g_a), each counted in
N_tau), and #F_s = (|G|/2)^(V-1) (N_tau/16) 2^(V+3) = |G|^(V-1) N_tau.
Phi_2: 16 log(c_4 |G|^(-3V-1)) - log(c_4 |G|^(-48V-1)) = 15 log(c_4/|G|), V = D^4.
(c) Centraliser recursion c_k(G) = sum_(g in G) c_(k-1)(C_G(g)), with c_(k-1) = m^(k-1) for an abelian group of order m.
In a finite subgroup of SU(2) the centraliser of a non-central g is the set of group elements on the maximal torus
through g, a cyclic group. Q_8: two central elements, six elements with centraliser of order 4:
c_k = 2 c_(k-1) + 6 * 4^(k-1), so c_1, ..., c_4 = 8, 40, 176, 736. 2T: two central elements, six elements of order 4
(centraliser of order 4), sixteen elements of order 3 or 6 (centraliser of order 6):
c_k = 2 c_(k-1) + 6 * 4^(k-1) + 16 * 6^(k-1), so 24, 168, 1008, 5856. Twisted tuples: if g g' = -g' g then
tr g' = -tr g' and likewise for g, so both are pure imaginary units, of order 4; in both groups these are the six
elements +-i, +-j, +-k. For a twist in the plane (0,1): 6 choices of g_0, 4 of g_1 (the units on the two other axes),
and g_2, g_3 commute with two elements on different axes, so they are central: 6 * 4 * 2 * 2 = 96. For v = (1,1,0):
g_1 and g_2 anticommute with g_0 and commute with each other, so g_2 = +-g_1, and g_3 is central: 6 * 4 * 2 * 2 = 96.
For v = (1,1,1): g_2, g_3 in {g_1, -g_1}: 6 * 4 * 2 * 2 = 96. The other twists follow by permuting directions. QED

Checks of the counts.
- Lean 4.36.0 kernel, file ym4d-cmtey-crux-fable/FiniteCounts.lean (SHA-256 c60ad6bf505ba7cb782c3b9df2bcc37e2cd8c2a39aebb981e4224487b9ca9640),
  run on the Mac mini in "/Volumes/SANDISK SSD/lean-replay/cmtey-crux-fable/" (lean-toolchain: leanprover/lean4:v4.36.0),
  command `~/.elan/bin/lean -j1 -M 4000 FiniteCounts.lean`, free memory before the start 77 percent, exit code 0,
  31.2 s, peak resident memory 2.47 GB. Plain `decide` only; no native_decide, no sorry.
  What the kernel checked: the coded multiplications of Q_8 (8 codes) and 2T (24 codes) are closed, associative, have
  a unit and inverses, -1 is central of order two, i^2 = j^2 = k^2 = ijk = -1; and the eleven counts for each group
  (c_4 and ten twists). It checked no statement about lattice gauge theory. Output of `#print axioms` after every
  theorem, verbatim:

```
'Q8.closed' depends on axioms: [propext, Classical.choice, Quot.sound]
'Q8.assoc' depends on axioms: [propext]
'Q8.unit' depends on axioms: [propext]
'Q8.inv' depends on axioms: [propext]
'Q8.minus_one' depends on axioms: [propext]
'Q8.relations' depends on axioms: [propext]
'Q8.c4' depends on axioms: [propext]
'Q8.tw100' depends on axioms: [propext]
'Q8.tw010' depends on axioms: [propext]
'Q8.tw001' depends on axioms: [propext]
'Q8.tw110' depends on axioms: [propext]
'Q8.tw101' depends on axioms: [propext]
'Q8.tw011' depends on axioms: [propext]
'Q8.tw111' depends on axioms: [propext]
'Q8.sp12' depends on axioms: [propext]
'Q8.sp13' depends on axioms: [propext]
'Q8.sp23' depends on axioms: [propext]
'BT.length' does not depend on any axioms
'BT.nodup' does not depend on any axioms
'BT.closed' depends on axioms: [propext, Classical.choice, Quot.sound]
'BT.assoc' does not depend on any axioms
'BT.unit' does not depend on any axioms
'BT.inv' does not depend on any axioms
'BT.minus_one' does not depend on any axioms
'BT.relations' does not depend on any axioms
'BT.c4' does not depend on any axioms
'BT.tw100' does not depend on any axioms
'BT.tw010' does not depend on any axioms
'BT.tw001' does not depend on any axioms
'BT.tw110' does not depend on any axioms
'BT.tw101' does not depend on any axioms
'BT.tw011' does not depend on any axioms
'BT.tw111' does not depend on any axioms
'BT.sp12' does not depend on any axioms
'BT.sp13' does not depend on any axioms
'BT.sp23' does not depend on any axioms
```

  (A copy of the output with the exit code is ym4d-cmtey-crux-fable/FiniteCounts.run1.out.)
- Guides (integer arithmetic in Python, not proof steps): finite_groups.py reproduces all counts from the Hurwitz
  units directly; flat_count_check.py enumerates all 8^8 configurations of Q_8 on the 2 x 2 two-dimensional torus and
  finds 20480 = 8^3 * 40 flat, 12288 = 8^3 * 24 with one negative plaquette, as the counting formula of the proof says.

What the control shows.
1. At every fixed side D there is beta*(D) (from (b): any beta with exp(-beta gamma_G) |G|^(48 D^4 + 1) <= 1/100 will
   do) such that for beta >= beta*(D) both groups have Phi_2 > 67 and zbar < 0.25. So an argument that gives the
   electric number or the seed at a fixed lattice side for all large beta from properties shared by Q_8, 2T and SU(2)
   is refuted. Shared properties include: zero classical cost of the centre twist (the pair i, j is a twist eater in
   all three), positive transfer, reflection positivity, the commutator contraction of row 778 (rows 780, 843).
2. A zero classical twist cost does not make a twist ratio close to 1. The ratio is a count: (twisted flat
   connections)/(flat connections) = 96/736 for Q_8. For SU(2) the same ratio of fluctuation volumes is a power of
   beta (section 6). The electric number is an entropy statement at the scale of the box.
3. Not proved here: the same failure for Q_8 and 2T along a family with D growing like exp(c beta). It needs a
   low-temperature expansion uniform in the side (RECALLED as standard for finite gauge groups; I opened no primary
   text and no proof here uses it).

Line 3 gives no lemma on SU(2). It is a test bench with exact numbers.

## 6. Line 4: the twist floor is a weak-coupling quantity (ARGUED; stopped after one round)

Target of the line: the twist floor of row 2437's form, Z_12(D^4)/Z(D^4) >= 2^-45 at one fixed physical side (CITED
from row 2441's text, which pairs it with a second condition S_0 <= 1/8 and says that the pair is equivalent to the
seed), as the part of the seed that might be provable first.

- Exact two-dimensional case (guide plus ARGUED asymptotics, section 2.1): F_v = (1/2) log(2 pi beta/A) + o(1). The
  twist costs a logarithm, not a multiple of beta.
- Four dimensions, fixed torus, beta -> infinity (ARGUED by a mode count; the untwisted count is on file,
  LANE/library/cmtek-checkuvanchor-astra62.md line 118): the twisted sector has four isolated flat connections up to
  gauge (holonomies i sigma_1, i sigma_2 in the twisted plane, +-1 in the two other directions) and no zero modes, so
  Z^v ~ c beta^(-9V/2). The untwisted sector has twelve constant modes with quartic action, worth beta^(-3) times a
  borderline logarithm, so Z ~ c' beta^(-(9V-3)/2) log beta. Hence z_v ~ c'' beta^(-3/2)/log beta and
  F_v ~ (3/2) log beta + log log beta. GUESSED consequence on a family: on a cube where the effective coupling is
  beta_eff, F_v is about (3/2) log beta_eff, so a floor 2^-45 holds on cubes with beta_eff up to about 2^30.
- So the twist floor is a statement of the weak side: it needs explicit control at effective inverse coupling 2^30
  or below, far inside the record's existential weak range (y_F > 2^2800). On such a cube the neutral condition of the
  same form fails (the box is a weakly coupled small box, rows 2336/2338, ARGUED there). The two conditions must hold
  on the same torus, and I know no monotonicity of a twist ratio in the side that would move the floor to the torus
  where the neutral condition can hold.

Where and why it stops: the floor needs the effective coupling at the scale of the torus; this is a multi-scale
statement (R1 of section 1.2). No lemma. One round.

Remark 6.1 (PROVED from the identities the brief lists; a necessary condition). If Phi_2(D; beta) <= 1/100, then for
each fold box B_j, the mean zbar_j of the eight time-space twist ratios of the torus D x B_j satisfies
zbar_j >= exp(-1/(100 w_j)). On the cube (j = 3, w = 1) every twist ratio is at least 1 - 8(1 - e^(-1/100)) > 0.92.
Proof: Phi_2 = sum_j w_j l_j with l_j >= log(1 + theta_j(D)) >= 0 (row 2325 (A), checked), and
1 + theta_j = (8/sum_v z_v)(1 + theta_j^neu) >= 1/zbar_j because theta_j^neu >= 0 (the top eigenvector is neutral).
So -w_j log zbar_j <= Phi_2. For the last claim, sum_v (1 - z_v) <= 8 (1 - e^(-1/100)) and each term is >= 0. QED
I did not search whether the lane states this in the same words; it is immediate from rows 2325 and 2336.

## 7. Mechanisms examined and stopped before a lemma (ARGUED unless marked; one or two lines each)

1. Reflection positivity and chessboard estimates as a source: they bound twisted and glued partition functions from
   above (z_v <= 1, 't Hooft loops <= sqrt(z_v)); the seed needs twist ratios from below. On file
   (gap-direction3-max.md 5.3 attempt 4).
2. Replica (Renyi) form of the one-fold: exp(-h) = Z(2D x B)/Z(D x B)^2 is the mean, over two independent copies of the
   D x B torus, of the Boltzmann factor of re-gluing the two cuts. Jensen gives h <= E[re-gluing action], which is of
   the order of the volume of the cut, D^3: two independent samples differ on every link of the cut.
3. Centre projection with Griffiths inequalities (Frohlich; Mack-Petkova; RECALLED): the conditional Z_2 gauge model
   has couplings beta |tr V_p|/2 <= beta, and monotonicity gives the area law only below the Z_2 transition,
   beta < 0.44.
4. Decimation with bond moving (Tomboulis; RECALLED): the interpolation step is the known gap (Ito-Seiler; rows
   778-800, 1025-1029 on file). It cannot give the exact exponent of (R1) in any case.
5. Curvature of the orbit space, Bakry-Emery: single-scale, beta < 1/12 (row 2476, CITED).
6. Kernel minorization for a blocked transfer kernel T^u: the constant is the worst ratio over boundary data, of
   order exp(-c beta |boundary|). The typical-field form is open (rows 1011-1016).
7. Thin twisted tori (two small periods; semiclassical centre vortices; RECALLED, Tanizaki-Unsal): a weak-coupling
   route to confinement on R^2 x T^2 only; no bridge to the cube at the physical scale. On file (row 2473; row 842 by
   gap-bridge-vectors-max.md line 83).
8. A finite-size criterion verified by certified numerics at one bare coupling: Phi_2(3; beta) needs log Z on 3^4 and
   6^4 to absolute accuracy 10^-2 outside the convergence region; not computable now, and it would move only the
   bare-coupling end.
9. "A neutral gap implies the electric number for a continuous group": no soft proof; gapped phases with degenerate
   electric sectors exist for the same centre (section 5: Q_8 at large beta).
10. Scaling in the coupling as a differential inequality (d h/d beta >= c h log(1/h) at fixed side): it is the
    statement that all levels move with the asymptotic-freedom rate, that is (R1) again; twins and bulk transitions
    violate it.
11. Comparison with a sigma model in one dimension less (Durhuus-Frohlich; RECALLED; on file through the area-law
    line, LANE/library/gap-arealaw-opus.md lines 37 and 378 and gap-afield-a-max.md line 375, grep hits only): in four
    dimensions the comparison model is three-dimensional, and a three-dimensional chiral model orders at weak
    coupling, so the comparison can give decay only at strong coupling.
12. The electric number read as a finite-temperature statement. A twist in the plane (t, i) flips the sign of the
    time-like Polyakov loop once around direction i, so the time-space twist ratios of u x (2D)^3 are the weights
    exp(-F) of the Z_2 interfaces of the Polyakov loop at temperature 1/u, and zbar(u) = Tr(P_0 T^u)/Tr T^u is the
    weight of the flux-free sector. zbar(u) >= 3/4 with 16 u <= D says that the system at temperature 1/u is confined
    on a box of side 32 u or more. At fixed u in lattice units and beta -> infinity the Wilson theory deconfines (the
    Borgs-Seiler result that the brief attributes; I did not open it), so a proof must use that u grows with the
    physical scale. This is the thin-slab item of the brief in another form. No lemma.

## 8. The deliverable items

- Proof, lemma or counterexample. No proof of the seed, the one-fold, N(r), the two numbers or (2567). No
  counterexample to any of them. PROVED here: Lemma 3.1, Lemma 3.2, Theorem 3.3, the two-dimensional value
  4 - 2 sqrt 2 (section 3.4), Lemma 3.6, Lemma 3.7 with (3.2), Lemma 3.8 (two dimensions), identity (4.1),
  Proposition 5.1, Remark 6.1. All proofs are by hand and not checked by anyone. Lean checked only the group counts
  of Proposition 5.1 (c).
- Which theories each step tells apart, and the Wilson property used. Theorem 3.3 and Lemma 3.6: gauge invariance,
  Haar measure, irreducible defining representation; true for SU(2), Q_8, 2T, 5D, twins, every coupling profile;
  false for compact U(1). They separate nothing in favour of SU(2). Lemma 3.7 uses in addition the elements
  exp(i pi j/ell sigma_3), j < ell: every ell for SU(2), only ell <= 2 for Q_8 and ell <= 3 for 2T (with another
  axis). Lemma 3.8 uses exp(i pi sigma_3/A) for every A. These are the steps that use the continuity of the group;
  they gain in two dimensions and gain nothing in four. Proposition 5.1: Q_8 and 2T only. Identity (4.1) and
  Remark 6.1: every theory with the brief's identities.
- Where each upper bound comes from. Theorem 3.3 is a statement about a variational (Gibbs-Jensen) bound; the seam is
  the twist sheet and it costs at least beta xbar per unit of transverse area. Lemma 3.7 is a variational bound whose
  seam is a slab of ell levels; it costs (3.2). Lemma 3.8 (two dimensions only) spreads the seam over the whole
  torus; it costs pi^2 beta xbar/(2A). No convergent expansion is used anywhere in this note.
- Largest side reached on SA, in lattice spacings as a function of beta. None. The first-order certificate of
  section 3 needs beta xbar (2D)^2 <= log(7/5) with 2D >= 96, and reaches no admissible side at any coupling where
  xbar >= 10^-4 (section 3.3). (In the two-dimensional control, Lemma 3.8 reaches every area A >= C beta, which is
  the physical scale there.) Proposition 5.1 is at fixed side and beta -> infinity for other groups. Nothing here
  reaches exp(3 pi^2 beta/11).
- Family, side, cutoffs, phase, field domain, multiplicities. Family SA. No estimate on the family is proved, so no
  phase, field domain or multiplicity statement is made.
- Separation asked by the brief. Theorem 3.3, Lemma 3.6 and Lemma 3.7 are the failure of one upper-bound style (K3).
  They are not a contradiction to the estimate. Proposition 5.1 is about other groups. No lower bound on Phi_2 for
  SU(2) is proved here.
- First unproved step, stated exactly. `OneFoldSA L M g0 r`: for one r, the set of k with
  2 log Z_(beta_k)(r L^k x (2 r L^k)^3) - log Z_(beta_k)((2 r L^k)^4) <= 1/100, beta_k = betaAt L M k g0, is infinite.
  This is one of the forms in the brief (the seed up to one doubling). I have no reduction of it and no weaker input.
  In the two-number form: both the electric number and the neutral number are open; by section 6 the electric number
  cannot be had on a weakly coupled cube and the neutral number is the excited-trace bound itself.
- SU(2)-only steps. Lemma 3.2, Theorem 3.3 and section 3.4 use that SU(2) is the sphere S^3 with (1/2) tr(w^(-1) w')
  the Euclidean inner product. Lemma 3.6 and (A1) use that a sum of SU(2) matrices is a non-negative multiple of an
  SU(2) matrix. I did not extend these to other groups. Lemma 3.1 and the gauge-averaging remark in the proof of
  Lemma 3.7 use only an irreducible defining representation. Lemmas 3.7 and 3.8 need a one-parameter subgroup through
  a non-trivial central element. Section 3 needs a centre: for G2, F4 and E8 there is no twist and the section is
  empty. Identity (4.1) holds for every group. None of this bears on the estimate for any group.

## 9. What I read, what I did not, and what I did outside my folders

- Read in full: the brief. Read in the record (FINISH.md rows; "part" means the row text was cut by my reading
  command and the unread remainder proves nothing): 778, 780, 843, 2325, 2350, 2352 (part), 2431, 2434, 2437, 2441,
  2283, 2336, 2338, 2473, 2476; 1007, 1009, 1010, 1011, 1014, 1016, 1949, 2299, 2306, 2313 (part). Library files, the
  cited passages only: gap-invent-selective-max.md lines 200-240; gap-direction3-max.md lines 505-530 and 730-748;
  cmtek-checkuvanchor-astra62.md line 118; grep hits listed in the text. LANE/ym4d-cube-test-astra63/solution.md:
  only the lines that mention (60)-(66). The outside thread: the first 30 lines of its README; I use none of its
  results. OUTSIDE WORK: LANE/library/prior/external-watch-2026-12-12.md lines 21-45 (each line cut at 900
  characters by my command), and the RESULT lines and the grep hits shown by my command in outside-port-2026-12-12.md
  and its -check and -check2 files; not read in full. Their finding as I read it: no outside source proves an estimate
  on the seed; the four-dimensional criterion, the neutral/twist split and the sector identity are prior outside work
  (Sessford; Bhattacharjee, Bhattacharya, Lockwood, Romanov, Sessford and Singha Roy; Rayn-McLean; 't Hooft 1979;
  OpenAI and Grover for the two-dimensional criterion). Remark 6.1 uses that split and that identity; credit to them.
  I found nothing there on first-order variational bounds for the twist or on finite-subgroup counts, but I did not
  read those files in full, so I claim no novelty for Theorem 3.3 or Proposition 5.1 against outside work.
- Novelty statements. Lemma 3.1 is row 1013's Lemma JEN (ii) in a general form. Theorem 3.3 extends attempt 7 of
  gap-direction3-max.md (conjugations by a site function, exponent at least (3/2) beta xbar L^2) to all constant
  two-sided link translations with the weaker constant 1; that file says the general case "is not claimed". The
  bound mean plaquette >= 1 - 2/beta, the borderline logarithm of the toron count, and the (45/2) log beta growth are
  on file; I re-derived them and found the same statements (same model lineage as rows 1949 and 2350; not
  independent checks).
- Second pass: grep of rows 2437, 2441 and 2473 for the two citations of sections 4 and 6 (row 2441 has
  "Z_12(D^4)/Z(D^4) >= 2^-45"; row 2473 has "FAILED: beta-monotonicity of the bulk-subtracted free energy"); grep of
  the lane for "Durhuus" (hits listed in section 7, item 11).
- Scripts in ym4d-cmtey-crux-fable/, all guides: falsifier_2d.py, falsifier_min.py, finite_groups.py,
  flat_count_check.py, mc_check_lemmas.py, spread_check.py, spread_full_area_2d.py, each with its .out files;
  FiniteCounts.lean with FiniteCounts.run1.out.
- Not read: ~/ym4d-lead/crux-neon/, every committee folder and report (LANE/committee-Y was listed by name only).
- Outside ~/ym4d-lead/crux-fable: one folder on the Mac mini, "/Volumes/SANDISK SSD/lean-replay/cmtey-crux-fable/",
  with lean-toolchain, FiniteCounts.lean, run1.out, run1.err. Read-only access to the clone and the lane. No edit to
  any repository, no commit, no push, no post, no request to any outside service (the only remote access was ssh to
  the Mac mini, as the process appendix says).

RESULT: No proof of the seed (E(r), OneFoldSA, N(r), the two numbers, (2567)) and no counterexample; no lemma at a coupling or scale inside the band that moves the estimate, and no band endpoint moves. PROVED here (hand proofs, unchecked by anyone; Lean kernel only for the group counts): (1) Theorem 3.3, a K3: for a centre twist of SU(2) Wilson theory on any torus with xbar_p >= 0, every first-order (Jensen) bound from a constant two-sided link translation has exponent at least beta * xbar * (transverse area), half the thin sheet, so this style certifies the electric number zbar >= 3/4 at no admissible side where beta * xbar > 3.7e-5; the two-dimensional value 4 - 2 sqrt 2 for that class; Lemma 3.7, the exact first-order exponent (3.2) of one field-dependent spread: in four dimensions never below the thin sheet when the two transverse plaquette means sum to at least 0.42 of the twisted-plane mean; Lemma 3.8, a positive control in two dimensions: z_v >= exp(-pi^2 beta xbar/(2A)) on every torus of A plaquettes, so there the first-order spread gives the analogue of the electric number at a fixed physical area uniformly in the cutoff, and it is the transverse curvature that blocks it in four dimensions (ARGUED); Lemma 3.6, a one-link identity (it is not a bound on the twist exponent; an earlier version of this line overstated it). (2) Proposition 5.1: for Q_8 and 2T at every fixed side, Phi_2 -> 15 log 92 and 15 log 244 and zbar -> 11/46 and 17/122 as beta -> infinity (counts 736, 5856, 96 checked by Lean 4.36.0, plain decide). (3) Identity (4.1) and the necessary condition of Remark 6.1. FAILED: Line 1 (variational spreading; falsifier criterion C2 failed as predicted: exact two-dimensional twist cost about (1/2) log(2 pi beta/A) against first-order exponents of order beta or beta/A), Line 2 (coupling integral with Gaussian domination), Line 4 (twist floor), and the twelve mechanisms of section 7; each stops because the bound needed sits at order-one effective coupling at the scale of the box and must carry the exact one-loop exponent. FIRST UNPROVED STEP: OneFoldSA L M g0 r itself (one of the brief's forms; equivalent to SeedSA up to one doubling): for one r and infinitely many k, 2 log Z(r L^k x (2 r L^k)^3) - log Z((2 r L^k)^4) <= 1/100 at beta_k = betaAt L M k g0.
