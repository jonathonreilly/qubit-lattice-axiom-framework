lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-12-01T03:13Z

# gap-staple-interval-fable (queue row 1944)

Worker session on the Mac mini, branch `claude/ym4d-hard-route`, pinned at commit 890b01951.
Started 2026-11-30T15:13Z (read from `date -u`). Research-stage working state; nothing here is a
public claim.

Target (row 1944): the remaining interval of row 1941's staple comparison. Identity (9) of
`library/gap-crux-solve-astra62.md` writes the cubic defect d_q(N; beta) of Theorem CUB as N^4
times a double integral of h_s'(r) against the difference of the tails of the law of the
six-staple length R on the tori of sides N and qN. Estimate (11) there pays [0, b_*]. Missing:
an upper bound on N^4 times the integral over [b_*, beta_K] of that signed difference, small
enough for (CUB-SEED), at fixed physical size, on infinitely many calibrated cutoffs.

Labels: PROVED, CITED, ARGUED, GUESSED.

## 0. Log of steps (times from `date -u`, 2026-11-30)

- Step 0 (15:13Z): file opened; read the FINISH.md rules, GOAL.md, row 1941's file in full.
- Step 1 (15:22Z): repo search; own check of (9) and (8). Sections 1 to 3.
- Step 2 (15:26Z): twin models, Theorem SPIN. Section 4.
- Step 3 (15:28Z): structure of the interval, Proposition WINDOW. Section 5.
- Step 4 (15:30Z): failed attacks, sanity run. Sections 6 to 8.
- Step 5 (15:31Z): cited row numbers re-checked against FINISH.md; summary written.

## 1. Repo search

Searched `library/open-core.md` and the FINISH rows (keyword counts and row snippets by script)
for: six-staple, spin model, O(4) model, Heisenberg, Goldstone, long-range order, infrared bound,
Frohlich-Simon-Spencer, principal chiral.

- `library/open-core.md`: no hit for any of these words. The registry has no row for the staple
  comparison or its remaining interval.
- Row 1941 (`library/gap-crux-solve-astra62.md`, sections 5 to 7) is the only file with identity
  (9), slope bound (8), estimates (10) to (12). Read in full.
- The three-dimensional O(4) model is on file as a worst-case conditioned block, not as a twin of
  the whole model: Lemma SLAB of row 1013 (`library/gap-invent-selective-max.md` L220-L226: two
  pinned neighbouring hyperplanes carry the 3D O(4) model), Proposition CA-FAIL
  (`library/gap-bridge-exercise-opus.md` L337-L339, L368; checks 1074, 1075; row 1331), and
  Propositions TB, TB2 of row 849 (Frohlich-Simon-Spencer infrared bound, value 4 G_3 = 1.0109).
  Section 4 below uses the same theorem of Frohlich, Simon and Spencer for a different
  statement (the unconditioned 3D O(4) model satisfies (8) and (9) word for word), and credits
  these rows for the device.
- Rows 1007, 1009, 1104 hold the 2D O(3)/O(4) gap preprints (OpenAI, September 2026); they are
  not used below.
- Theorem TWIN (`library/gap-middle-fable.md`) and Proposition K2-TWIN (row 1927) are the kill
  tests named in the brief. Their status against the staple identity is in section 4.4.

## 2. Check of identity (9) (PROVED, own derivation)

Conventions of row 1941: Z_beta(n^4) is the Haar integral of exp(-beta A) on the periodic cube of
side n, A = sum over plaquettes of (1 - (1/2) tr U_p), F = log Z, p(n) = F(n)/n^4,
d_q(N; beta) = N^4 [p_beta(N) - p_beta(qN)].

1. One link e lies in six plaquettes. With u the unit quaternion of U_e and v_i the unit
   quaternion of the oriented staple of the i-th plaquette, (1/2) tr U_{p_i} = u . v_i (Euclidean
   inner product of R^4). So the part of -beta A that contains u is beta u . S + const, S = sum of
   the six v_i, R = |S| in [0, 6]. Given all other links, u has density proportional to
   exp(s u . S) on the unit three-sphere (coupling s). For R > 0, with n = S/R, the coordinate
   t = u . n has density proportional to exp(sR t) sqrt(1 - t^2) on [-1, 1] (the area of the
   two-sphere at height t is 4 pi (1 - t^2), and dt = sin(theta) d theta gives one factor back).
   So E[u . S | other links] = R A(sR) = h_s(R); at R = 0 both sides are 0.
2. Every plaquette contains 4 links, every link lies in 6 plaquettes, and all links are
   equivalent under the symmetries of the cube (translations and axis permutations preserve the
   Wilson measure). So with P = (1/2) tr U_p for one plaquette, 6 E P = E[u . S] = E h_s(R) for
   every link, on every cube.
3. d/ds F(n; s) = - E A = -6 n^4 (1 - E_n P) (bounded integrand, compact group; differentiation
   under the integral is valid). So d/ds p(n; s) = -6 + E_{n,s} h_s(R) and
   d/ds d_q(N; s) = N^4 [E_{N,s} h_s(R) - E_{qN,s} h_s(R)].
4. h_s is continuously differentiable on [0, 6] with h_s(0) = 0, so
   h_s(R) = integral over r in (0, 6) of h_s'(r) 1{R > r}, and
   E h_s(R) = integral of h_s'(r) H(r) dr, H(r) = Pr(R > r).
5. d_q(N; 0) = 0 (both partition functions are 1 at s = 0). Integrate step 3 over [0, beta].

Result: d_q(N; beta) = N^4 integral over s in (0, beta) and r in (0, 6) of
h_s'(r) [H_{N,s}(r) - H_{qN,s}(r)]. This is (9) with the sign as printed. Identity (9) HOLDS.

Remark 2.1 (two forms used below). Write g(x) = x (1 - A(x)). Then h_s(r) = r - g(sr)/s and
h_s'(r) = 1 - g'(sr). So for s > 0

    d/ds d_q(N; s) = N^4 { [E_N R - E_qN R] - (1/s) [E_N g(sR) - E_qN g(sR)] }.      (2.1)

## 3. Check of the slope bound (8) (PROVED, own derivation; one extra fact)

A(x) = mean of t under density proportional to e^{xt} sqrt(1 - t^2) on [-1, 1].

(a) Riccati equation. Integrate d/dt [ (1 - t^2)^{3/2} e^{xt} ] = [ -3t + x(1 - t^2) ]
    (1 - t^2)^{1/2} e^{xt} over [-1, 1]; the boundary terms vanish. So x(1 - E t^2) = 3 A, and
    with A' = E t^2 - A^2 (differentiation under the integral):

        A'(x) = 1 - 3A/x - A^2    (x > 0),    A(0) = 0,  A'(0) = Var_0(t) = 1/4.      (3.1)

    (Var_0(t) = 1/4: E_0 t^2 is the mean of one squared coordinate on the three-sphere.)
(b) g = x(1 - A) satisfies g' = 3 - 2g + (g^2 - 2g)/x for x > 0. Check: g' = (1 - A) - xA'
    = 1 + 2A - x(1 - A)(1 + A), and 1 - A = g/x, 1 + A = 2 - g/x give the formula. Also
    g(0) = 0, g'(0) = 1, and g > 0 for x > 0 because A < 1.
(c) g < 3/2: at a first point x_1 > 0 with g = 3/2 the formula gives g'(x_1) = -3/(4 x_1) < 0,
    but a first upward hit has g' >= 0. Contradiction.
(d) g' > 0: differentiate (b): g'' = -2g' + (2g - 2) g'/x - (g^2 - 2g)/x^2. At a first zero
    x_2 > 0 of g', g''(x_2) = g(2 - g)/x_2^2 > 0 by (c). But g' > 0 on (0, x_2) and
    g'(x_2) = 0 force g''(x_2) <= 0. Contradiction.
(e) g' < 1 for x > 0: 1 - g' = (xA)' = A + xA', and A > 0, A' = Var_x(t) > 0.

So 0 < h_s'(r) = 1 - g'(sr) < 1 for sr > 0, and h_s'(0) = 0. Slope bound (8) HOLDS. Row 1941's
second proof is this argument; I re-derived each line. The first proof there (density ratio) was
read and not needed.

(f) Extra fact, used in section 5.3. g is increasing with g(0) = 0 and g < 3/2, so the total
    mass of g' on (0, infinity) is at most 3/2:

        integral over r in (0, 6) of [1 - h_s'(r)] dr = g(6s)/s <= 3/(2s).              (3.2)

    So in the average over r the weight h_s' is within 3/(2s) of the constant 1. (A pointwise
    bound such as g'(x) <= 3/(2x) is not proved here and not used.)

Sanity run (not load-bearing): see section 8.


## 4. Twin models: what (8) and (9) do and do not read (the main new result)

The brief calls the staple comparison "the first handle on file that reads the SU(2) group".
This section tests that. Result: (8) and (9) read the one-link kernel only. Two other models
have the same kernel, and in one of them the interval bound is provably false.

### 4.1 Wilson U(1): the slope bound holds with constant 2 (PROVED)

For the circle group the tilted coordinate is t = cos(phi) with density proportional to
e^{x cos(phi)}, A = E t. Integrating d/dphi [ sin(phi) e^{x cos(phi)} ] around the circle gives
x(1 - E t^2) = A, so A' = 1 - A/x - A^2 and (xA)' = x(1 - A^2) >= 0 (row 1941 has this). With
g = x(1 - A): (xA)' = g(1 + A) <= 2g, and g' = 1 - 2g + g^2/x. Claim g < 1: for x <= 1,
g <= x(1 - A) < x <= 1 because A > 0; at a first point x_1 > 1 with g = 1 the formula gives
g' = -1 + 1/x_1 < 0, impossible at a first upward hit. So

    0 <= h_s'(r) <= 2    for Wilson U(1), all s >= 0, 0 <= r <= 6.                    (4.1)

Identity (9) holds for U(1) with the same proof (section 2, steps 1 to 5, with the circle in
place of the three-sphere). So (10) with c_b/2 in place of c_b is a sufficient condition for U(1)
too. Row 1941's statement "(8) fails for U(1)" is correct (the supremum exceeds 1; the sanity
run of section 8 gives about 1.037 near x = 2.5), but the failure is a constant. No argument can use it to
separate the groups. A proof of the interval bound whose only group input is (8) would prove the
same bound for U(1) with c_b/2. That the conclusion fails for U(1) at weak coupling is on file
as a recalled fact (rows 669, 782: Guth 1980; Frohlich and Spencer 1982), not proved here.
Theorem SPIN below is the version of this test in which the failure is proved.

### 4.2 Theorem SPIN: the 3D O(4) model has (8), (9) and (11), and the interval bound fails

Model. Lambda_n = (Z/n)^3, n >= 3, spins sigma_x on the unit three-sphere (unit quaternions),
Z_s(n) = integral of exp(s sum over the 3n^3 nearest-neighbour bonds of sigma_x . sigma_y) for
the product of normalized uniform measures. F = log Z, p(n) = F(n)/n^3,
d_q(N; s) = N^3 [p_s(N) - p_s(qN)]. For a site x put S_x = sum of its six neighbours,
R = |S_x| in [0, 6], H_{n,s}(r) = Pr_{n,s}(R > r). The function h_s is the one of row 1941
(the same A, the same g).

**Theorem SPIN.**

(i) (PROVED) For all integers N >= 3, q >= 2 and beta >= 0,

    d_q(N; beta) = (N^3/2) integral over s in (0, beta), r in (0, 6) of
                   h_s'(r) [H_{N,s}(r) - H_{qN,s}(r)].                                (9S)

(ii) (PROVED) 0 <= h_s'(r) <= 1: the same function as in (8), on the same range [0, 6].

(iii) (ARGUED, not rebuilt) For B = 1/7, N^3 sup over q of the integral over s in (0, B),
     r in (0, 6) of |H_{N,s}(r) - H_{qN,s}(r)| tends to 0 as N -> infinity.

(iv) (PROVED given the infrared bound of Frohlich, Simon and Spencer, CITED) For every
     beta >= 13, every N >= 3 and every q >= 2,

    d_q(N; beta) >= (1/8) log(466/441) > 0.0068.                                      (4.2)

So in this model the part of (9S) above B is bounded below by a positive constant for every N:
no choice of N, of q, or of a calibrated sequence N(beta) makes it small. The model has the same
one-site conditional law (von Mises-Fisher on the three-sphere with field s S), the same h_s, the
same range of R, the same number six, reflection positivity, the symmetries of the cube, and the
strong-coupling estimate.

**Corollary (what a proof of the interval bound must use).** No estimate of the remaining
interval can follow from identity (9), the slope bound (8), the range 0 <= R <= 6, reflection
positivity, cubic symmetry and a strong-coupling estimate of type (11), even together. It has to
use a property of the joint law of the six unit quaternions v_1, ..., v_6 that holds when they
are staples of a four-dimensional gauge field and fails when they are six neighbouring O(4)
spins in three dimensions.

Proof of (i). The terms of the exponent that contain sigma_x are s sigma_x . S_x, so given the
other spins sigma_x has density proportional to exp(s sigma_x . S_x), and
E[sigma_x . S_x | others] = h_s(R) as in section 2, step 1. Each bond has two ends, so
d/ds F(n; s) = sum over bonds of E sigma_x . sigma_y = (n^3/2) E_{n,s} h_s(R). Then steps 4, 5
of section 2. QED

Proof of (ii). Section 3. QED

Argument for (iii). The one-site conditional density is proportional to exp(s sigma . S). A
change of one neighbour changes S by at most 2 in norm, so the log density changes by a function
of oscillation at most 4s, and the total-variation change of the one-site law is at most
tanh(s) <= s. The Dobrushin row sum is at most 6s <= 6/7 < 1 on [0, B]. Dobrushin's comparison
theorem with one-site blocks then gives the exponential bound, by the period fold used for (11)
in row 1941, section 6 (row 1854, section 8). I did not rebuild the comparison theorem for
spins; (iii) is context and (iv) does not use it.

Proof of (iv). Fix beta >= 13 and N >= 3.

Step 1 (transfer operator). For a torus with periods (a; b, c), a, b, c >= 3, let T be the
operator on L^2 of the configurations of one b x c layer with kernel
exp(W(sigma)/2) K(sigma, sigma') exp(W(sigma')/2), where W = beta times the sum over the bonds
inside the layer and K = product over the sites of the layer of exp(beta sigma_x . sigma'_x).
The kernel exp(beta u . u') is positive definite on the sphere (a power series in the positive
definite kernel u . u' with positive coefficients; products of positive definite kernels are
positive definite), so T is self-adjoint and positive semidefinite; its kernel is continuous on
a compact space, so T is trace class and Tr T^a = Z(a; b, c) for a >= 1 (Mercer). Order the
eigenvalues lambda_0 >= lambda_1 >= ... >= 0 with multiplicity and put r_i = lambda_i/lambda_0.
The model is invariant under permutations of the axes, so F is a symmetric function of the
three periods.

Step 2 (monotonicity; the argument of row 1941, (1)). For b' >= a' >= 1,
(sum lambda_i^{b'})^{1/b'} <= (sum lambda_i^{a'})^{1/a'}, so F/a' is nonincreasing in the
period a' with the other two periods fixed. Enlarging the three periods in turn gives
p(N) >= p(2N) >= p(qN) for q >= 2, so 0 <= d_2(N) <= d_q(N). It is enough to bound d_2.

Step 3 (thermal sum). With the symmetry of F,
8F(N,N,N) - F(2N,2N,2N) = 4[2F(N,N,N) - F(2N,N,N)] + 2[2F(N,2N,N) - F(2N,2N,N)]
+ [2F(N,2N,2N) - F(2N,2N,2N)], and each bracket is nonnegative by step 2. The left side is
8 d_2(N). In the last bracket take the axis of period N or 2N as time and let T be the transfer
operator of the 2N x 2N layer. With s_m = sum over i > 0 of r_i^m the bracket is
log[(1 + s_N)^2/(1 + s_{2N})] >= log(1 + s_N), because s_{2N} <= s_N. So

    s := s_N <= exp(8 d_2(N)) - 1.                                                    (4.3)

This is Theorem D(b) of row 697 in this model.

Step 4 (the two-point function on the cube of side 2N). Suppose s < 1. Then r_1^N <= s < 1, so
the top eigenvalue is simple. The map sigma -> -sigma on all sites is unitary on L^2 and
commutes with T (the kernel depends on inner products only), so the top eigenfunction Omega is
even or odd under it, Omega^2 is even, and <Omega, sigma^a_x Omega> = 0 for every site x and
component a. For a site x = (t, y) of the cube, 0 <= t <= 2N, write M_a, M'_a for multiplication
by the a-th component of the spin at layer sites 0 and y. Multiplication operators commute with
exp(W/2), so
G(x) := E[sigma_0 . sigma_x] = sum over a of Tr(T^{2N-t} M_a T^t M'_a)/Tr T^{2N}.
Expand in an orthonormal eigenbasis of T:
Tr(T^{2N-t} M_a T^t M'_a) = sum over i, j of lambda_i^{2N-t} lambda_j^t <i|M_a|j><j|M'_a|i>,
and |<i|M_a|j><j|M'_a|i>| <= (|<i|M_a|j>|^2 + |<i|M'_a|j>|^2)/2. For fixed i,
sum over a and j of |<i|M_a|j>|^2 = <i| sum_a (sigma^a)^2 |i> = 1, and the same with M', and
the same for fixed j. Split the double sum, for 1 <= t <= N:
- i = j = 0: zero, by the vanishing one-point function.
- i = 0, j > 0: at most lambda_0^{2N} r_1^t.
- i > 0, j = 0: at most lambda_0^{2N} r_1^{2N-t}.
- i, j > 0: use lambda_j^t <= lambda_0^t and sum over j first: at most
  lambda_0^{2N} sum over i > 0 of r_i^{2N-t} <= lambda_0^{2N} s, since 2N - t >= N.
For N <= t <= 2N - 1 exchange the roles of i and j. Since Tr T^{2N} >= lambda_0^{2N} and
r_1 <= s^{1/N}: if the cyclic time distance tau = min(t, 2N - t) is at least N/2, then

    |G(x)| <= 2 s^{tau/N} + s <= 3 sqrt(s).                                           (4.4)

By the axis symmetry, (4.4) holds for every x with at least one coordinate at cyclic distance
>= N/2 from 0. The number of residues mod 2N at cyclic distance < N/2 is at most N, so at most
N^3 of the 8N^3 sites have all three coordinates closer; there |G| <= 1. Hence

    (1/|Lambda|) sum over x of G(x) <= 1/8 + (7/8) 3 sqrt(s) = 1/8 + (21/8) sqrt(s).   (4.5)

(If 3 sqrt(s) <= 1, moving sites from the weight 3 sqrt(s) to the weight 1 only raises the
bound, so a fraction below 1/8 of close sites is covered. If 3 sqrt(s) > 1, then
sqrt(s) > 1/3 > 5/21 and the conclusion of step 6 holds without (4.5).)

Step 5 (long-range order; CITED). Infrared bound of Frohlich, Simon and Spencer (Comm. Math.
Phys. 50 (1976) 79-95), for the nearest-neighbour n-vector model with weight
exp(beta sum over bonds of sigma_x . sigma_y) on a periodic box with even sides: for every
momentum p != 0, the Fourier transform of G satisfies 0 <= G^(p) <= n/(2 beta E(p)),
E(p) = sum over the axes of (1 - cos p_i). I did not rebuild it (rows 849 and 1331 use the same
theorem; the constant agrees with row 849's threshold 4 G_3 = 1.0109 for n = 4). With
G(0) = 1 and Fourier inversion,
(1/|Lambda|) sum over x of G(x) = G^(0)/|Lambda| >= 1 - (n/(2 beta)) J,
J = (1/|Lambda|) sum over p != 0 of 1/E(p).
Bound on J for the cube of side M = 2N, by hand: p = 2 pi k/M with integer k,
|k_i| <= M/2, k != 0. From 1 - cos(theta) >= 2 theta^2/pi^2 on [-pi, pi],
E(p) >= 8 |k|^2/M^2. The shell max|k_i| = j (1 <= j <= M/2) has at most
(2j+1)^3 - (2j-1)^3 = 24 j^2 + 2 <= 26 j^2 points, each with |k|^2 >= j^2. So
sum over k != 0 of 1/|k|^2 <= 26 (M/2) = 13 M and J <= (M^2/8)(13 M)/M^3 = 13/8. With n = 4:

    (1/|Lambda|) sum over x of G(x) >= 1 - 13/(4 beta) >= 3/4    for beta >= 13.       (4.6)

Step 6. If s >= 1 then (4.3) gives d_2 >= (1/8) log 2. If s < 1, (4.5) and (4.6) give
3/4 <= 1/8 + (21/8) sqrt(s), so sqrt(s) >= 5/21 and s >= 25/441; then (4.3) gives
d_2(N) >= (1/8) log(1 + 25/441) = (1/8) log(466/441). With step 2 this is (4.2). QED

Remarks.
1. The threshold beta >= 13 is from the crude bound J <= 13/8; the true threshold is the
   Frohlich-Simon-Spencer value near 1.01 (row 849). Nothing here needs the sharp value.
2. The constant in (4.2) does not depend on N. In the staple language: for the spin twin the
   N^3-scaled signed tail difference in (9S) integrates to at least 0.0136 over (0, beta) for
   every N, and by (iii) all but o(1) of it sits above B.
3. The four-dimensional O(4) model (eight neighbours, R in [0, 8]) has the same statements with
   the same proof (Frohlich-Simon-Spencer holds in every dimension >= 3).
4. The two-dimensional O(4) model (four neighbours) also has (9S) and (ii). There the gap at
   every finite coupling is the subject of the September 2026 preprint read by rows 1009 and
   1104 (unchecked here). So the same handle is shared by a model where the conclusion fails
   (d = 3), a model where it is reported proved (d = 2), and the gauge target (open). The handle
   itself does not carry the answer; the law of the exterior does.
5. Credit: the 3D O(4) model entered this target through Lemma SLAB (row 1013) and Proposition
   CA-FAIL (rows 1072, 1331), where it is a conditioned block of the gauge field with pinned
   slices. Here it is used unconditioned, as a twin of the staple identity. The combination is
   consistent: with the transverse links pinned the six staples of a time-like link are six
   neighbouring O(4) spins (Lemma SLAB), and Theorem SPIN is what the staple comparison gives
   in that case.

### 4.3 What separates the gauge staples from the spin twin (ARGUED)

In the spin twin the lower bound (4.2) comes from two facts: a sum rule (G(0) = 1 for a
one-site field that is itself the summand of S) and the infrared bound on that same field. For
gauge staples there is no such pair: v_i is a product of three links, the only one-point sum
rule is |v_i| = 1 for a gauge-variant quantity, and every gauge-invariant function of the
staples is a function of loops of length at most 6 through e. So the obstruction of 4.2 is not
transported to the gauge theory by this proof. What is transported is the requirement: an upper
bound for the remaining interval must use, about the law of (v_1, ..., v_6), something beyond
its one-link kernel, and the pinned-slice sub-family (Lemma SLAB) shows that it cannot be a
bound uniform in the conditioning of the transverse links.

### 4.4 The kill tests of the brief

- Theorem TWIN and Proposition K2-TWIN: the narrow-well weight is not of the form
  exp(s u . S), so identity (9) is not available for it (row 1941, section 5 shows that the
  conditional mean is not a function of R). A proof built on (9) reads the Wilson weight, so
  these two tests cannot refute it. They also cannot certify it: Theorem SPIN is the test that
  a staple-based proof must pass, because the twin shares (8), (9), (11).
- Five-dimensional Wilson SU(2) (eight staples): shares (8), (9); the failure of the conclusion
  there is believed and not proved, so it is a guide only (row 1941 says the same).

## 5. Structure of the remaining interval in the gauge theory

Notation: B = b_* of row 1854, and for a <= b

    I_[a,b](N, q) := N^4 integral over s in (a, b), r in (0, 6) of
                     h_s'(r) [H_{N,s}(r) - H_{qN,s}(r)] = d_q(N; b) - d_q(N; a).

The second equality is section 2, step 3. eps_N := sup over q of |I_[0,B](N, q)|, which tends to
0 by (11) of row 1941 (CITED from there; its block input is row 1854; not rechecked here).

### 5.1 The interval bound is the seed, not a reduction of it (PROVED)

For every N, q, beta >= B: I_[B,beta] = d_q(N; beta) - d_q(N; B) and 0 <= d_q(N; B) <= eps_N.
So for any constant c > 0 and any sequence (N_j, beta_j) with N_j -> infinity:

    I_[B,beta_j](N_j, q) <= c infinitely often   implies   d_q(N_j; beta_j) <= c + eps_{N_j},
    d_q(N_j; beta_j) <= c infinitely often       implies   I_[B,beta_j](N_j, q) <= c.

By the rule "equivalent is not progress": the target of row 1944, as worded ("an upper bound on
N^4 times the integral from b_* to beta_K of that signed difference, small enough for
(CUB-SEED)"), is equivalent to the seed (2) of row 1941 at the same sides and cutoffs, up to
the vanishing eps_N. The staple form changes the coordinates in which the seed is written. It
does not shrink it. Row 1941 states the sufficiency; the equivalence is the point here.

Also (PROVED): for every s in [B, beta], I_[B,s] = d_q(N; s) - d_q(N; B) >= -eps_N. The running
signed integral has no negative excursion below -eps_N. Any model of the integrand that goes
negative first and positive later is excluded for the Wilson law.

### 5.2 The precision that a comparison of the two laws of R must reach ((a), (b) PROVED; (c) ARGUED)

Let J_q(N; s) be the one-sided transport cost of row 1941, (10). Along the calibration
N_j = n_0 L^{K_j}:

(a) Any proof through (10) needs the average of J_q(N_j; s) over s in (B, beta_{K_j}) to be at
    most c_b / (N_j^4 (beta_{K_j} - B)). So the two laws of R must agree, in the transport
    cost, to order n_0^{-4} L^{-4 K_j} / K_j. A bound on the Kolmogorov or total-variation
    distance of the two laws that is uniform in the cutoff but does not carry the factor
    L^{-4K} (for example C exp(-m n_0) with constants independent of K) does not pay (10),
    whatever m is: N_j^4 times it diverges.
(b) Row 1941, (12) gives the matching lower bound: the supremum over (s, r) of the signed
    difference is at least c / (12 N_j^4 (beta_{K_j} - B)), c the constant of (3) there.
    So the order N^{-4}/beta is exact from both sides: the s-average of the positive part has to
    be below c_b N^{-4}/(beta - B) while the supremum of the signed difference is above
    (c/12) N^{-4}/(beta - B).
(c) Meaning (ARGUED). R is an observable at the cutoff scale. The change of its law with the
    physical volume has to be of relative size a^4 in physical units. That is the scaling of
    the one gauge-invariant scalar operator of dimension four. A comparison at the cutoff scale
    is therefore exactly marginal: a multi-scale coupling of the two exteriors may lose no
    power of L per scale, since a loss of L^{eta} per step is a factor L^{eta K}. The block
    transformation of the account preserves the partition function exactly, so the same defect
    written at the unit scale has no factor N^4; identity (9) at the cutoff scale re-imports
    it. For the weak-coupling end of the interval, (9) is the less favourable coordinate.

### 5.3 The weight h_s' against the weight 1 (PROVED)

From (2.1) and (3.2): for s > 0,

    | d/ds d_q(N; s) - N^4 [E_{N,s} R - E_{qN,s} R] | <= (3/(2s)) N^4 sup_r |H_{N,s}(r) - H_{qN,s}(r)|.

Proof: the difference is N^4 times the integral of g'(sr) [H_N - H_qN] over r, g' >= 0, and the
integral of g'(sr) over (0, 6) is g(6s)/s <= 3/(2s). QED. So at coupling s the weight h_s' is the
weight 1 up to the fraction 1/(4s) of the trivial bound 6 N^4 sup|Delta H|: the cubic defect is,
to that accuracy, the integrated difference of the mean staple length. This does not shorten the
interval; it removes h_s from the weak end.

### 5.4 Proposition WINDOW: the interval splits along the calibrated couplings (PROVED given Lemma Z3)

Lemma Z3 (row 720, `library/gap-phys-seed.md` L283; checked there): if the thermal sum
s = S(n; (2n)^3) at coupling beta satisfies 5041 s <= b < 1, then for every integer side
H >= 2n, with 2^{k+1} n <= H < 2^{k+2} n,
D(H) := F_beta(H) - H^4 inf_v p_beta(v) <= (1024/5041) b^{2^k}. Row 1941, section 1 shows that
(2) at side n gives 5041 s <= b. And d_q(H; beta) <= D(H) for every q, by definition.

**Proposition WINDOW.** Fix 0 < b < 1, n_0, q, and the calibrated couplings beta_k. Write
N = n_0 L^K. Suppose (2) holds at cutoff k < K: d_q'(n_0 L^k; beta_k) <= c_b for some q' >= 2.
Then

    d_q(N; beta_k) <= (1024/5041) b^{L^{K-k}/4}    for every q >= 2.                   (5.1)

Consequently, if (2) holds at cutoff K - 1, then with delta_L := (1024/5041) b^{L/4}:

    (2) at cutoff K holds        if  I_[beta_{K-1}, beta_K](N, q) <= c_b - delta_L,
    (2) at cutoff K with q fails if  I_[beta_{K-1}, beta_K](N, q) >  c_b.               (5.2)

Proof. (5.1): H = N = L^{K-k} n with n = n_0 L^k, and 2^{k'+2} > L^{K-k} gives
2^{k'} > L^{K-k}/4; b < 1. (5.2): I_[beta_{K-1}, beta_K] = d_q(N; beta_K) - d_q(N; beta_{K-1})
and 0 <= d_q(N; beta_{K-1}) <= delta_L. QED

Reading. Given the seed at the previous cutoff, the whole interval [B, beta_K] collapses to
the single window [beta_{K-1}, beta_K] at lattice side N, up to delta_L (for b = 1/2 and
L >= 68: delta_L <= 1/(128 x 5041) = 1/645248, and c_b >= (1/16)(1/10083) = 1/161328 by
log(1 + x) >= x/(1 + x), so delta_L < c_b/3; at L = 64 the two numbers delta_L and c_b/2
differ only in the fifth digit, with delta_L the larger). In that window the lattice of side N has physical side between
n_0 and L n_0 in the units of its own coupling. So the staple interval is an induction on the
cutoff: a base seed at one cutoff and, at each later cutoff, a one-window response bound. The
one-window bound is a scaling statement (the defect at physical side n_0 does not grow from
cutoff K - 1 to cutoff K by more than c_b - delta_L minus its value). It is of the same kind
as the transports already on file (row 708; row 1520, where the error budget carries the
target; row 1941, (7)), so I do not count it as a reduction. What it adds: the transport is
now a signed integral of the law of one staple length over one explicit coupling window, and
(5.2) is two-sided.

## 6. Attacks on the remaining interval that were tried and where each stops (ARGUED)

Each was carried to the point named. None gives an upper bound. They are recorded so that they
are not retried without a new input.

1. Reverse of the trace inequality. Wanted: Z(2N) >= Z(N)^2 e^{-eps} from reflection
   positivity. With T the transfer operator, Z(N) = Tr T^N, Z(2N) = Tr T^{2N}, and every
   Schwarz or log-convexity inequality in the period gives Z(N)^2 <= Z(2N - 2k) Z(2k), the
   direction already in (1) of row 1941. The reverse inequality is the statement that T^N is
   close to rank one, which is the seed. Stops: no inequality in that direction without
   spectral input. The spin twin confirms it: there all the same inequalities hold and the
   reverse fails by (4.2).
2. Interpolating the gluing instead of the coupling. On the links of the cube of side qN keep
   two plaquette systems, the one of the big torus and the one of q^4 tori of side N; they
   differ only on plaquettes that cross block faces. Put coupling t on the first and s - t on
   the second at those plaquettes. The one-link kernel stays von Mises-Fisher, so a staple
   identity holds along t. But at t = 0 a crossing plaquette of the big system has mean 0 (it
   is a product of open paths of independent tori) and at t = s it has the bulk mean, so the
   integrand is of order N^3 per block with both signs, and the defect is the remainder of a
   cancellation between surface terms. Stops: no sign, and no smallness at any single t.
3. A path that avoids the crossover. Any family of plaquette-dependent couplings keeps the
   one-link kernel and an identity of type (9), so one can start from a solvable point other
   than s = 0. Tried: start with only the (0,1)-planes at coupling beta_K (decoupled
   two-dimensional Yang-Mills, solvable, defect of order c^{N^2}) and switch on the other five
   orientations with coupling t from 0 to beta_K. At (0,1)-coupling infinity this family is a
   stack of two-dimensional SU(2) principal chiral models coupled through the (2,3)-plaquettes,
   with coupling t running up to beta_K. Stops: the path crosses the asymptotically free
   crossover of another model; no path with the Wilson point at weak coupling as endpoint was
   found that stays in a region with a convergent expansion.
4. A differential inequality in s. The expected behaviour is d_q(N; s) = Phi(N/xi(s)) with
   log xi of slope 3 pi^2/11. An inequality d/ds d_q <= kappa d_q log(1/d_q) would give
   xi(s) <= C e^{kappa s}. Stops: fixed physical size needs kappa equal to the release slope
   with a bounded offset (row 1941, the remark after (7)); any kappa above the slope gives a
   physical size growing like a power of the cutoff. The inequality with the exact constant is
   the result itself.
5. Coupling the two exteriors scale by scale. By 5.2(c) the comparison is exactly marginal, and
   by Lemma SLAB (row 1013) a conditional contraction uniform in the transverse links is false
   above the Frohlich-Simon-Spencer threshold. So the coupling has to be for typical
   conditioning and with no loss per scale. Stops: no such statement is on file, and the only
   exact tool that removes the factor N^4 (the block transformation of the account) does not
   keep the one-link kernel, so the staple identity is not available at the coarse scale.

## 7. What would count as progress from here (GUESSED, for the lead)

- The staple identity is correct and exact, but it is not selective: Theorem SPIN. A lane that
  continues on it should start from a property of the staple law that the 3D O(4) twin does
  not have, state it, and test it on the pinned-slice family of Lemma SLAB first.
- If the staple coordinate is kept, Proposition WINDOW says where to work: one coupling window
  per cutoff, with the seed at the previous cutoff as hypothesis. The useful unknown is then
  a two-sided statement about the law of R over that window, to precision N^{-4}.
- The weak end is better written at the unit scale (5.2(c)); the staple form helps only where
  a cutoff-scale comparison is not marginal, which is the strong-coupling end already paid by
  (11).

## 8. Sanity run (GUIDE only; no proof step uses it)

Run on the Mac mini under the numeric lock (holder `gap-staple-interval-fable`), memory free
68 percent, one thread, peak memory 20 MB, about one second. mpmath 1.3.0 at 30 digits; the
J sums in double precision. Script (rerun with `python3 -I sanity.py`):

```python
import math
from mpmath import mp, besseli, mpf
mp.dps = 30
A2 = lambda x: besseli(2, x) / besseli(1, x)   # SU(2)
A1 = lambda x: besseli(1, x) / besseli(0, x)   # U(1)
xs = [mpf(k) / 20 for k in range(1, 2001)]     # 0.05 .. 100
g  = [x * (1 - A2(x)) for x in xs]
gp = [3 - 2 * gi + (gi * gi - 2 * gi) / x for gi, x in zip(g, xs)]
print(float(min(g)), float(max(g)), float(min(gp)), float(max(gp)))
print(max((float(x * (1 - A1(x) ** 2)), float(x)) for x in xs))
print(float(max(x * (1 - A1(x)) for x in xs)), float(A1(2)))
print(math.log(466 / 441) / 8)
for x in [mpf(1) / 2, mpf(3), mpf(20)]:
    h = mpf(10) ** -10
    print(float((A2(x + h) - A2(x - h)) / (2 * h) - (1 - 3 * A2(x) / x - A2(x) ** 2)))
for M in [6, 8, 12, 16, 24, 32]:
    c = [1 - math.cos(2 * math.pi * a / M) for a in range(M)]
    print(M, sum(1 / (c[a] + c[b] + c[d]) for a in range(M) for b in range(M)
                 for d in range(M) if a or b or d) / M ** 3)
```

Output: SU(2) g in [0.0494, 1.4962] and g' in [3.8e-5, 0.9750] on the grid (claims: 0 < g < 3/2,
0 < g' < 1); Riccati residual of (3.1) below 3e-22 at x = 0.5, 3, 20; U(1) slope maximum
1.03695 at x = 2.5 (claim: above 1, at most 2), U(1) sup g = 0.609 (claim: below 1),
A(2) = 0.69777 (row 1941: below 7/10); (1/8) log(466/441) = 0.0068926;
J(M) = 0.4307, 0.4492, 0.4679, 0.4773, 0.4867, 0.4914 for M = 6, 8, 12, 16, 24, 32
(claim: at most 13/8; the limit is 2 G_3 = 0.5055, row 849). No claim failed.

No Lean file was written. The proofs of sections 2 to 5 are hand arguments; the only arithmetic
is the rational arithmetic of (4.5), (4.6) and step 6 (3/4 <= 1/8 + (21/8) x gives x >= 5/21;
(5/21)^2 = 25/441) and of the remark after Proposition WINDOW. The one external theorem is the
infrared bound of Frohlich, Simon and Spencer, CITED and not rebuilt.


## Summary

Verdict on the target of row 1944: OPEN. No upper bound for the remaining interval was proved,
and no proof that it fails. What was established:

1. Identity (9) and slope bound (8) of row 1941 hold (sections 2, 3; own derivations, PROVED).
2. Theorem SPIN (section 4.2; PROVED given the infrared bound of Frohlich, Simon and Spencer,
   CITED). The three-dimensional O(4) model satisfies identity (9) with the same function h_s
   and the same range 0 <= R <= 6 (formula (9S), factor 1/2), the same slope bound (8), and a
   strong-coupling estimate of type (11) (ARGUED). For every beta >= 13, every side N >= 3 and
   every q >= 2 its cubic defect is at least (1/8) log(466/441) > 0.0068. So in that model the
   remaining interval cannot be paid at any size. Hence no proof of the interval bound can
   follow from (8), (9), the range of R, reflection positivity, cubic symmetry and a
   strong-coupling estimate; it must use a property of the law of the six staples that six
   neighbouring spins do not have. For U(1) the slope bound holds with the constant 2 (4.1,
   PROVED), so (8) separates the groups by a constant only. The premise of the row, that the
   staple comparison reads the SU(2) group, is not supported: it reads the one-link kernel.
3. The interval bound is equivalent to the seed (2) of row 1941 at the same sides and cutoffs,
   up to the vanishing term of (11) (5.1, PROVED). Under the rule "equivalent is not
   progress" the staple form is a change of coordinates.
4. A comparison of the two laws of R has to reach the precision N^{-4}/beta, from both sides
   (5.2, PROVED from (10) and (12)); a cutoff-uniform bound on the distance of the two laws
   without the factor L^{-4K} cannot pay (10).
5. Proposition WINDOW (5.4, PROVED given Lemma Z3 of row 720). Given the seed at the previous
   cutoff, the whole interval reduces to the one window [beta_{K-1}, beta_K] up to
   (1024/5041) b^{L/4}, two-sided. This is a transport of the kind already on file and is not
   counted as a reduction.
6. Five attacks on the remaining interval, each with the point where it stops (section 6).

Not done: the infrared bound was not rebuilt; (11) of row 1941 and its block input (row 1854)
were cited and not rechecked; the Dobrushin estimate (iii) of Theorem SPIN was argued and not
rebuilt; no Lean file was written (no proof step here is a computation beyond one-line rational
arithmetic). The sanity run of section 8 is a guide only.

Credits. Identity (9), bounds (8), (10) to (12) and the seed criterion: row 1941 (Codex lane
`gap-crux-solve-astra62`). Lemma Z3: row 720. Lemma SLAB and Proposition CA-FAIL (the 3D O(4)
model inside the gauge theory): rows 1013, 1072, 1331. Infrared bound and long-range order:
Frohlich, Simon and Spencer (1976). The calibrated couplings, the release and its Lean chain:
Ethan Sussman and Levent Alpoge, with Claude and Codex, building on Balaban's papers.

RESULT: OPEN for the remaining interval and the seed. PROVED: (9) and (8) hold; Theorem SPIN (the 3D O(4) model has the same identity, the same h_s and slope bound, and its cubic defect is at least (1/8) log(466/441) for all beta >= 13 and all sizes, given the cited Frohlich-Simon-Spencer infrared bound), so (8), (9), (11) with reflection positivity cannot pay the interval and (8) separates SU(2) from U(1) only by a constant (U(1) slope at most 2); the interval bound is equivalent to the seed (2) up to o(1); the required precision of a law comparison is N^{-4}/beta; Proposition WINDOW reduces the interval, given the previous seed, to one coupling window. STAYS OPEN: an upper bound on the signed window integral at fixed physical size on infinitely many calibrated cutoffs, and a staple-law property that excludes the spin twin.
