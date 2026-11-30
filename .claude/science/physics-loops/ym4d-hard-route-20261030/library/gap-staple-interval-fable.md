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

## 0. Log of steps

- Step 0 (15:13Z): file opened; reading FINISH.md rules, row 1941's file, Theorem CUB.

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

(f) Extra fact, used in section 5: g'(x) <= min(1, 3/(2x)) ... NOT PROVED in this form. What is
    proved: g is increasing with g(0) = 0 and limit at most 3/2, so the total mass of g' on
    (0, infinity) is at most 3/2:

        integral over r in (0, 6) of [1 - h_s'(r)] dr = g(6s)/s <= 3/(2s).              (3.2)

    So in the average over r the weight h_s' is within 3/(2s) of the constant 1.

Sanity run (not load-bearing): see section 8.

## 0. Log of steps (continued)

- Step 1 (done): repo search, sections 1 to 3. (9) and (8) hold.
- Step 2 (next): section 4, the twin models that share (8) and (9).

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
run of section 8 gives about 1.033), but the failure is a constant. No argument can use it to
separate the groups. A proof of the interval bound whose only group input is (8) would prove the
same bound for U(1) with c_b/2.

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
   CA-FAIL (rows 1073, 1331), where it is a conditioned block of the gauge field with pinned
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
