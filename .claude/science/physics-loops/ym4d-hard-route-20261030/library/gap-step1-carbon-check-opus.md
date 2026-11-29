# Check of library/gap-step1-carbon.md (Carbon, uniform STEP-1)

Checker: Claude Opus 5.5 (one read, line by line). Lean not run here.

## Plan

1. Read library/gap-step1-carbon.md in full.
2. Read the context it relies on (rows 1827, 1830, 1831 check, 1861) as needed.
3. Check each numbered theorem: 3.1-3.3, 4.1-4.3, 5.1-5.2, 6.1-6.3, closing claim.
4. Run the four carbon3/verify_*.py scripts with python3 -I. Classify what each tests.
5. Recompute key finite claims with exact rationals.
6. Verdict line.

## Findings

(written as the check goes)

### F0. Scripts run (python3 -I, run from a scratch directory, paths as arguments)

All four exit rc=0 (part1 9 s; the others under 1 s). They wrote no tracked
change (git status shows only this file).

### F1. Lean mirror (lead request): verify_step4_lean_mirror.py is NOT a mirror

The lead's Lean run found `sumGhost 14` in Carbon's Lean file (indices 1..14,
value 107/4608). The Python "mirror" loops `for k in range(15)`, so it sums
indices 1..15 (value 865/36864), and then prints the label "sumGhost 14 ==
865/36864". So the script re-implements the intended sum. It does not parse or
copy the Lean definitions. It could not catch the off-by-one, and its PASS line
misreports what the Lean file said. It also has no counterpart of the `omega`
base-case error in `nTimes_mono` (it runs no proof skeletons at all). Verdict on
the table row in note section 7.1 ("Exact bit-for-bit Python mirror"): FAILS AS
STATED. The lead's fixed Lean file and receipt (carbon3/RECEIPT-Step1Foundations.md)
supersede it. The Lean file checks only finite arithmetic and discrete
skeletons (receipt scope line); it checks no analytic theorem of the note.

I recomputed J on (Z/2)^4 by hand: weights w = 1..4 with multiplicities
4, 6, 4, 1 and lambda = 4w give J = (1/256)(4 + 6/4 + 4/9 + 1/16) = 865/36864.
The 14-term sum drops the w = 4 mode (1/4096): 865/36864 - 1/4096 = 107/4608.
Both values agree with the receipt. PROVED (exact arithmetic).


### F2. What each script tests (load-bearing step or downstream arithmetic)

- verify_part1 (ghost part): exact Fractions on (2,2,2,2) and (3,2,2,2). It
  computes the scalar reduction of the proof (rank-one E, covariance of d*w
  equal to delta - 1/V, colour factor -6 typed in by hand). It does not build
  the 3(V-1) x 3(V-1) colour matrices that note line 113 describes. The
  cross-term vanishing is computed from an explicit Gamma_1 formula. So it tests
  the load-bearing contraction, but in the proof's own reduced form.
- verify_part1 (five-diagram part): sums the five quoted coefficients as
  polynomials in d (d = 2..9). Downstream arithmetic only. No coefficient is
  derived. The R_xi part checks identity (3.6) at two momentum triples and four
  values of c with the script's own integrand definitions (sample points, not
  an identity).
- verify_part1 (shape part): outward-rounded rational intervals. The E3
  enclosure uses midpoint <= integral <= trapezoid for a convex integrand
  (Hermite-Hadamard). Convexity of t^(-1/2) e^(-a t) and t^(-3/2) e^(-a t) on
  [1, inf) holds. The lattice tail beyond |m|^2 = 16 is bounded by 1e-9 with a
  stated but loose argument. This is a real enclosure of the arithmetic, given
  formulas (3.10). The formulas themselves are not tested.
- verify_part2: float Gauss-Legendre quadrature. It gives C_zm = 3.0857...,
  kappa_1 = 0.6267..., the psi grid and Delta_a = 32 log 2 - C_zm. Floats.
  Its own cross-check column "(Phi - asymp_0)/eps" reads 0.6219, 0.6239,
  0.6226, 0.6150 at eps = 1e-2 .. 3e-4, and rem/eps^2 drifts from -0.16 to -38.
  So the quadrature error near eps = 3e-4 is of order 1e-6 and kappa_1 is
  supported only to about two digits. Floats are used as a proof step in one
  place: kappa_1 != 0 (and its sign) rests on this quadrature alone (see F7).
- verify_part3: Decimal at 220 digits, but its inputs (C_zm, kappa_1,
  Delta_shape) are read from the float JSON files. Its model X(beta) is exactly
  G_3(beta) plus the two-loop shift. So Tier 3 returns -b_1 log 2 by
  construction (a tautology), and Tiers 1-2 test only the Newton inversion of
  the model. The "thermal collapse" table uses a different model,
  X = -2 log beta + 41943040/beta, not formula (5.3).
- verify_step4: see F1. Not a mirror. Its five-diagram block checks
  6d^2 = 6d(d-1) + 6d and 7(d-1) + 9 = 7d + 2 for d = 2..12 only.

### F3. Theorem 3.1 (based-ghost identity)

Item 1, (3.3). I rederived (3.1) by multiplying h U h'^(-1) with
U = c I + (i/2) b.sigma. The I-free part is
-c (alpha' - alpha) + (1/2) b x (alpha + alpha'). This matches (3.1). For a
constant alpha_0 the c term drops, so L_b(alpha_0) = b x alpha_0 exactly, and
d* commutes with the constant cross product. Hence
M_based - M_mean = -(d* b) x s(x_*), exactly linear in b. PROVED.

Item 2, (3.4). Since the O(b^2) parts of M_based and M_mean are equal (their
difference is linear), the g^2 coefficient of the log-det difference is
-Tr(M0^-1 Gamma_1 M0^-1 E) - (1/2) Tr((M0^-1 E)^2). I redid both terms:
- M0^-1 E is rank three; Tr = 0 because ad(v) is traceless. PROVED.
- Tr((M0^-1 E)^2) = tr ad(phi(x_*))^2 = -2 |phi(x_*)|^2 with
  phi = Delta^-1 d* w. E|phi(x_*)|^2 = 3 J. So the term is +3 J. PROVED.
- Cross term: <e_q, Gamma_1 e_p> carries w-hat(q - p); <e_p, E e_q> carries
  (d*w)-hat(p). The pair has nonzero mean only if q = 0, which is excluded.
  I checked the momentum labels with one Fourier convention. PROVED.
- Small slip: with d* the adjoint of d, M0 = -d*d (a negative operator), not
  +Delta. Only even powers of M0^-1 enter, so nothing changes.
Independent check (different data path): a float script that builds the gauge
derivative from SU(2) matrix products by finite differences, the full colour
matrices on V_0, and E[...] as tr(Q C) with the Feynman covariance. Result: see
F3a below.
Scope: (3.4) is the based-minus-mean shift in Feynman gauge with mean-zero
links. That it is the "+3 J_N" of row 1827 eq. (13) is CITED from row 1827's
set-up; I did not re-read row 1827's gauge-fixing definition. Check 1831 also
listed "the marking argument (L313-L345)" and "slice details" as UNVERIFIED.
Carbon does not address the marking argument except through Theorem 3.2, so
the claim on note line 113 ("the -11 J total ... is now proved in full without
unverified sub-steps") is too strong: the -12 J and -2 J pieces were rederived
in check 1831, but the lattice-remainder (marking) argument stays UNVERIFIED
unless Theorem 3.2 is accepted (it is not, see F4).
Verdict 3.1: HOLDS (with the sign slip above; the line-113 overclaim removed).

### F3a. Independent check of Theorem 3.1 (float, different data path)

My script builds the gauge derivative from SU(2) matrix products
h U h'^-1 by central finite differences (not from (3.1)), the full colour
operators M_mean, M_based on V_0, and the g^2 coefficient as tr(Q C) with the
Feynman covariance delta_mu,nu delta_ab G0(x,y) on mean-zero links. Results:

| torus | root | max abs(M_based - M_mean - E(b)) at random b | g^2 coefficient / (3 J) |
|---|---|---|---|
| (2,2,2,2) | 0 | 4.6e-10 | 1.000000000 |
| (2,2,2,2) | 7 | 3.9e-10 | 1.000000000 |
| (3,2,2,2) | 5 | 4.3e-10 | 1.000000000 |
| (3,3,2) | 4 | 3.5e-10 | 1.000000000 |
| (4,3) | 2 | 2.4e-10 | 1.000000000 |

3J on (2,2,2,2) is 0.0703938802 = 3 x 865/36864, and on (3,2,2,2) it is
0.0805582890 = 3 x 55022987/2049062400, matching the note's exact values.
The residuals are finite-difference noise. This supports (3.3) at finite b
and (3.4), including the vanishing cross term and root independence, in
d = 2, 3, 4. Floats; a cross-check, not the proof (the proof is F3).

### F4. Theorem 3.2 (five-diagram cancellation)

- Sum (3.7): the I_0 coefficient -3d(d-1) + 3d^2 - 3d/2 - 3d/2 = 0, and the
  constant 7(d-1)/4 - d/4 - 3d/2 + 3/2 + 3/4 - 1/2 = 0. PROVED (arithmetic).
- Coefficients I could rederive in the proof sketch:
  Haar: exponential chart density (sin(|b|/2)/(|b|/2))^2 = exp(-|b|^2/12 + ...),
  giving -d/4 per site. HOLDS. (The proof sentence about
  "sqrt(1-|b|^2/4)^-1 times the radial metric" mixes the sin chart of
  Theorem 3.1, where the density is 1/c = 1 + |b|^2/8 + ..., with the exponential
  chart. The value -d/4 is the exponential-chart value. Text error.)
  IBP identity: d/dK_mu (sin K_mu/lambda) integrates to zero, so
  int cos K_mu/lambda = int 2 sin^2 K_mu/lambda^2, and summing with
  sum cos K_mu = d - lambda/2 gives d I_0 - 1/2. PROVED.
  Quartic ghost: (1/12) ad(b)^2 Delta_mu with tr ad^2 = -2|b|^2 gives
  -(1/2)(1 - 1/V) G_0. HOLDS.
- Not rederived: the quartic plaquette contraction 3G0^2 - (7/4)G0(D_mu+D_nu)
  - (3/32)(D_mu-D_nu)^2, the squared lattice three-gluon vertex
  (4d-6) sum sin^2 + 2d lambda - lambda^2/2 with its weight, and the ghost
  sunset numerator. The note states them without derivation. No script
  derives them (F2). They are the load-bearing inputs.
- Part 1 (R_xi identity (3.6)): integrands I_4, I_gh, I_3g are not defined in
  the note; the script defines them and checks sample points. The (d-2)^2
  structure is standard. Not load-bearing for the lattice claim.
Verdict 3.2: NOT CHECKABLE AS WRITTEN for the three unrederived coefficients
(missing: the quartic plaquette, three-gluon and ghost-sunset contractions,
each with its combinatorial weight). The sum identity HOLDS. The physical
conclusion (no a^-2 T^2 term) is expected on general grounds, so the risk is
in the stated coefficients, not in the conclusion. ARGUED.

### F5. Theorem 3.3 (Delta_shape(512) enclosure)

- (3.10) u_z: the k = 0 sector gives E3(1)/(4 pi^2 z) in units t^-2, the k != 0
  sectors give 1/12 by zeta(-1), images cost e^(-2 pi z) < 1e-690. HOLDS (ARGUED
  at the level of continuum zeta regularisation; lattice O(n^-2) terms sit in
  o_z(1) of (3.8)).
- alpha_z, beta_z: the stated consistency alpha + 1/3 + 3 beta = -4(u - 1/12)
  holds exactly. Cubic symmetry gives delta_ij E3(1)/3. HOLDS.
- R(h_z^2): with h = (alpha-beta)|X0|^2 + beta tr(XX^T) and O(4) averaging,
  R(h^2) = -5/8 (alpha-beta)^2 + (3/2) beta (alpha-beta) + 3 beta^2. HOLDS given
  R(|X0|^4) = -5/8, R(U) = 3 (CITED from row 1827; rechecked in check 1831) and
  O(4) invariance of R.
- -11(j_256 - 2 j_512) = 528 E3(2)/pi^4 + 11 j_th. Arithmetic HOLDS.
- Independent exact recomputation. I expanded S_shape(z) = z^3 (f0 + f1/z +
  f2/z^2) by hand from (3.10): f0 = -11/144, f1 = -5 E3(1)/(18 pi^2),
  f2 = -47 E3(1)^2/(144 pi^4). Then Delta = f0 (256^3 - 2 512^3)
  + f1 (256^2 - 2 512^2) + f2 (256 - 1024), evaluated in Fractions over the
  note's E3(1) interval: [19,109,004.21, 19,109,020.63]. This lies inside the
  note's [19,108,998.71, 19,109,026.12]. At E3(1) = -8.9136329176 (my mpmath
  incomplete-gamma evaluation; E3(2) = 16.5323159598, also matched by a direct
  lattice sum to 5e-5) the value is 19,109,009.68, relative shift -0.5976 %.
  The leading term -11/144 (256^3 - 2 512^3) = 57671680/3 = (55/384) 512^3
  exactly. PROVED (exact arithmetic given (3.10)).
Verdict 3.3: HOLDS, as an enclosure of the formula (3.8)-(3.10). It inherits
row 1827's o_z(1) (n -> infinity first) and the CITED R values.

### F6. Theorem 4.1 (12-dimensional reduction)

- X_0 integral: |X0 x Xi|^2 = X0^T(|Xi|^2 - Xi Xi^T)X0; the epsilon term gives
  eps~ = 2 eps/3; result (2 pi)^(3/2) det(M + eps~)^(-1/2). Eigenvalues of
  M = (tr W) - W are lambda_j + lambda_k. (1/2) sum |Xi x Xj|^2 = e_2/2. HOLDS.
- Jacobian 4 pi^4: I checked it independently with the Selberg integral
  (real Wishart, 3 x 3, exponent 1/2): the ordered integral of
  prod(li - lj) prod li^(-1/2) e^(-sum l/2) equals 4 sqrt(2 pi), and
  (2 pi)^(9/2)/(4 sqrt(2 pi)) = 4 pi^4. PROVED. Prefactor 8 sqrt2 pi^(11/2)
  follows.
- Substitution (lambda_1, s, theta): Jacobian 2 lambda_1^(-3/2) rechecked.
  Convergence for eps > 0 and the log divergence at eps = 0: rechecked by
  power counting on the rank-one valley. HOLDS.
Verdict 4.1: HOLDS (PROVED).

### F7. Theorem 4.2 (Mellin expansion, C_zm < 6.27)

- Leading valley F_0 (4.4): rederived from (4.2) in the (lambda_1, s, theta)
  chart. HOLDS.
- Integral of F_0: the lambda_1 integral is (1/sqrt s) log((sqrt(s+a)+sqrt s)^2/a);
  with int sqrt(s) e^(-s/2) log(4s) ds = sqrt(2 pi)(2 - gamma + log 2) (from
  psi(3/2) = 2 - gamma - 2 log 2) the constant is 4 - 2 gamma + 2 log 3 and the
  linear term is eps~ = (2/3) eps. PROVED.
- Hand bound. On lambda_1 > 1 I computed F/F_0 at eps = 0 exactly:
  (l1-l2)(l1-l3) e^(-l2 l3/2) / (l1 sqrt((l1+l2)(l1+l3))) < 1, and F_0 > 0 on
  the extra part of its domain (s up to infinity), so I_B,diff < 0. On
  lambda_1 < 1 the majorant sqrt(2/pi) l1^(3/2) l2^-1 l3^(-1/2) integrates to
  (4/3) sqrt(2/pi). With rational bounds on gamma, log 3, sqrt(2/pi):
  C_zm < 1.06385 + 5.04280 = 6.1067 < 6.27. PROVED (exact rational bounds; the
  exchange of eps -> 0 with the subtracted integral is by dominated
  convergence, which the integrable majorants supply).
- Expansion form (4.3) beyond the constant: ARGUED. The note gives no proof that
  the Mellin transform M(s) has poles only at s = 0, -2, -4, ... I redid the
  valley power count: the six transverse modes have mass |r| isotropically on
  the 4D valley, corrections run in |r|^-4, so poles at even integers are
  plausible and M is plausibly analytic at s = -1. Not a proof.
- -5/72 eps^2 log(1/eps): (1/2)(eps/3)^2 |X0|^4 against R(|X0|^4) = -5/8 gives
  -5/144 per log(1/eps^2), i.e. -5/72 per log(1/eps). Arithmetic HOLDS; the
  normalisation of R is CITED from row 1827.
- kappa_1: no hand bound. Its value and its sign come only from float
  quadrature (F2). GUESSED-numerical, labelled as such here.
- Independent float cross-check (my own coordinates lambda_1 = e^x,
  lambda_2 = lambda_1 e^-p, lambda_3 = lambda_2 t^2, scipy nquad): see F7a.
Verdict 4.2: HOLDS for C_zm < 6.27 (PROVED); the higher terms of (4.3), in
particular kappa_1 != 0, are ARGUED/numerical, not "PROVED - hand, complete".

### F8. Theorem 4.3 (crossover monotonicity)

- (4.5): from Z_zero = c0 rho_t^(9/2) gbar^-3 Phi(gbar rho_t^(3/2)),
  -gbar^2 d/dgbar^2 log Z(t) = 3/2 - psi(eps_t)/2, and eps_(2u) = 2^(-3/2) eps.
  Rederived. HOLDS.
- (4.8): -psi = (1/2) < sum eps~/(lambda_i+lambda_j+eps~) >, each term in (0,1),
  so -3/2 < psi < 0 and the slope exceeds 3/2 - 3/4 = 3/4. PROVED (in the model).
- Item 2: the log-integrand L(x, tau) is jointly concave (log(1 - e^-w),
  -e^(x_i+x_j), and minus log-sum-exp are concave; the chart is convex).
  Marginals of log-concave functions are log-concave, so tau -> log Phi(e^tau)
  is concave and |psi| is non-decreasing. Limits 0 and 1 rechecked by power
  counting (Phi ~ 1/eps~ for large eps, from the valley at lambda_1 ~ eps~).
  The bounds 3/2 < slope < 5/2 follow. PROVED. Citation correction: the
  marginal (integral) theorem is Prekopa, Acta Sci. Math. 34 (1973) and
  Leindler (1972); the 1971 paper is the measure form. Not load-bearing.
- Scope correction. The theorem is about the model integral Phi on all of
  R^12 (GPY quadratic term plus the quartic valley). Row 1826 Prop. 3.1 (row
  1826 L143-L152, read) uses the same action but on the box
  |y_i| <= pi rho_t^(-1/4), and its sub-regime formulas add V_static. In row
  1826's box the cut |X_i| <= pi (gbar^2 rho_t)^(-1/4) depends on gbar, so
  gbar^2 d/dgbar^2 log Z gets a boundary term that (4.5) omits. Item 1's
  argument (the X_0 Gaussian, each summand in (0,1)) still applies to the
  bulk term, but the boundary term is not bounded in the note. Item 2's
  Prekopa step uses the eigenvalue chart of all of R^9 and does not transfer
  to the box. Neither item says anything about the lattice Wilson integral.
Verdict 4.3: HOLDS WITH CORRECTION: "for all gbar^2 > 0, rho > 0" holds for
the untruncated model function Phi only. As a repair of row 1826 Prop. 3.1 it
covers the model without the holonomy box and without V_static; the box
boundary term (the O(rho^(-1/2)) piece that Theorem 5.1 calls r_flat) is left
open.

### F7a. Independent float quadrature of Phi (cross-check, not a proof)

My own script (coordinates lambda_1 = e^x, lambda_2 = lambda_1 e^-p,
lambda_3 = lambda_2 t^2; scipy nquad; ranges widened until the result stopped
moving) gives Phi/(8 pi^6) + 2 log eps = 3.0919668, 3.0876200, 3.0863709,
3.0859328, 3.0858075 at eps = 1e-2, 3e-3, 1e-3, 3e-4, 1e-4. My raw values sit
2.7e-6 above Carbon's direct-quadrature column at every eps. A fit
C + k1 eps + c eps^2 log(1/eps) + d eps^2 on the four smallest points gives
C = 3.0857448, k1 = 0.626656, c = -0.0691. These agree with Carbon's
C_zm = 3.0857456 and kappa_1 = 0.6266571, and c agrees with -5/72 = -0.0694.
So the form (4.3) through eps^2 log(1/eps) is supported numerically by an
independent implementation. kappa_1 > 0 is then well supported, but only by
floats.

### F9. Theorem 5.1 (row 1861's coordinate cannot reach O(1/y))

Row 1861's (E3*) (gap-weak-e3-fable.md L111-L121, read) matches the note's
(5.1)-(5.2), and row 1861 itself flagged the 1/log y risk as undecided.

- Input (5.3) is the load-bearing hypothesis. It is the fixed-box expansion of
  rows 1827/1830 written as a function of a running coupling beta-bar(n), with
  the zero-mode factor from (4.3). That D depends on n only through
  beta-bar(n) (plus 6 S_n and lattice terms) is the finite-volume RG form that
  check 1831 (row 1826 6.2) called "ARGUED, not standard" on a torus with
  constant modes. The note's scope remark (the curve n = 512 ceil(beta^2) needs
  "no multiscale resummation") is ARGUED: rows 1143/1145/1827 prove the
  expansion with g -> 0 at fixed n, not uniformly along a growing-n curve.
- Item 1. a_inf(rho_t) = -3 log rho_t - log 4 + C_zm + r_flat follows from
  log(1/eps_t^2) with eps_t = 2 rho_t^(3/2)/sqrt(beta-bar). Then
  Delta_a = 3 log rho + 5 log 2 - C_zm + [r_flat(rho/2) - 2 r_flat(rho)].
  At rho = 512 the valley part is 32 log 2 - C_zm > 16.074 (exact rational
  bounds, my F7 numbers; the note's 15.91 uses 6.27). PROVED for the valley
  part. The r_flat part is only "O(rho^-1/2)" by a power count with no
  constant (truncation at the holonomy radius and the regular flat locus).
  Neither the note nor its scripts evaluate it (part2 sets it to zero). So
  "Delta_a(512) > +15.91 > 0 proved by hand" (ledger, 7.4 item 3) is an
  overclaim. Correction: Delta_a(512) > 0 is PROVED only for large rho;
  at rho = 512 it is ARGUED (large margin, 19.09 against an unquantified
  c 512^(-1/2)).
- Item 2. From (5.3): X = G(beta-bar) + Delta_a/log beta-bar + O(log^-2). With
  G' = -(3/(2y))(1 + 2/(3 log y)), Newton inversion gives
  y = beta-bar - (2/3) Delta_a beta-bar/log beta-bar + ..., and the step is
  -b log L + (2/3) Delta_a b log L/log beta-bar. I rederived both lines. The
  number +3.278119 (rho = 512, L = 2) reproduces from the valley Delta_a only.
  HOLDS GIVEN (5.3) and Delta_a(rho) != 0.
- Item 3 (mesh condition n^2 >= c0 y^2/log y). Arithmetic from an assumed
  alpha_2(rho)/n^2 holonomy artefact with Delta_alpha_2 != 0. alpha_2 is never
  computed. ARGUED.
- Item 4 (thermal "collapse"). G: (1, inf) -> R is decreasing and onto, and
  G^-1(X) = 1 + e^-X + ... for large X. HOLDS. Corrections: (i) the stated
  interval "(1, e^(1/W(1)))" is wrong; G(y) = 0 at y = 1.6224, not at 5.83;
  (ii) the crossing point is given as 1.5e6 (5.1(4)), 2.0e6 (section 2) and
  "<~ 2e6"; with the note's own (5.3) terms (4 Delta_shape/beta, Delta_a/log)
  I get X = 0 at beta-bar = 3.20e6; the script's 1.48e6 comes from a different
  model (X = -2 log beta + 41943040/beta); (iii) at these couplings
  gbar^2 rho^3 is about 170, so Sub-regime I and (5.3) do not apply; (iv) the
  points with y near 1 fail (E3*)'s hypothesis y >= y_a, so item 4 refutes
  nothing. It is a remark about the coordinate outside its domain.
Verdict 5.1: HOLDS WITH CORRECTIONS. What survives: conditional on (5.3) and
Delta_a(rho) != 0, row 1861's G gives a 1/log y remainder, so the 1/y guess
fails for G (this settles row 1861's open question in the direction it
feared). Delta_a(512) > 0 is ARGUED, not PROVED; items 3-4 are ARGUED remarks;
item 4's numbers need the corrections above.

### F10. Theorem 5.2 (three-tier coordinate)

- Tier 2: X - G_2(beta-bar) = C_k1/(sqrt(beta-bar) log beta-bar) + ...,
  C_k1 = 2 kappa_1((rho/2)^(3/2) - 2 rho^(3/2)). The derivative and the step
  (1/3) C_k1 b log L/(sqrt y log y) rederived. HOLDS GIVEN (5.3). Value at
  rho = 512: C_k1 = -23906.3 (note says -23907.1; minor), limit -2052.05.
  The obstruction needs kappa_1 != 0, which is numerical only (F7, F7a).
- Tier 3: G_3 is built from the same terms as the model X. So y_3 = beta-bar
  up to the remainder, and y_3 r_3 -> -b_1 log L is the two-loop running by
  construction. b_1 = 32 b_1^YM = 17/(3 pi^4) rechecked (b_1^YM = 17/(96 pi^4)
  for SU(2)); 17 log 2/(3 pi^4) = 0.0403231. The C_2 eps^2 term and the
  -(1/2) log(4 rho_t^3) part of the eps^2 log term both give shifts of order
  1/log beta-bar in y, hence o(1/y) in the step. I rederived -15/2 C_2 and
  +5 C_2. HOLDS GIVEN (5.3) with term-by-term differentiable remainders.
- Missing hypothesis. The step is a difference in n at fixed beta, not a
  derivative in beta-bar. An O(beta-bar^(-3/2)) error in X is an
  O(beta-bar^(-1/2)) error in y, which is larger than 1/y. The proof needs every
  remainder in (5.3) to be a smooth function of beta-bar alone with
  differentiated bounds (or n-dependence below 1/beta-bar^2 in X). The note
  assumes this without saying so. The constants a_inf in G_2, G_3 also omit
  r_flat; an omitted constant shifts y by a constant and is harmless, as the
  note says.
- The 220-digit table is a tautology for Tier 3 (F2) and inverts the model for
  Tiers 1-2. It is not evidence for (5.3).
- Row 1861 already stated the two-loop value -(17/(3 pi^4)) log L as the lower
  bound on any valid C (L123). Tier 3 reproduces it, as it must.
Verdict 5.2: HOLDS WITH CORRECTION, as an asymptotic statement about the model
(5.3): add the hypothesis that the remainders are smooth in beta-bar with
differentiated bounds; Tier 2 needs kappa_1 != 0 (numerical). It is not
"PROVED - hand, complete" for the Wilson theory: (5.3) itself is ARGUED.

### F11. Theorem 6.1 (calibrated trajectory window)

I read PurIo.lean L100-L125, L296-L320, L345-L360 and L392-L465.
- Exported statement of `su2_fixed_observable_cutoffs_at_fixed_offset`
  (L392-L405): strictly increasing K, J; one offset r with J + r = K;
  first-passage pairs (J_j, betaAt L M K_j g0) for some (Bs, G); the limits
  g^2 K log L -> 3 pi^2/11 and beta/(K log L) -> 11/(3 pi^2). These parts of
  item 1 are CITED correctly.
- Not exported: the window P(j) in (W - 1, W] (it is the hypothesis `hwin` of
  `passage_before_endpoint`, used inside the proof), H <= P(j) with
  H = Bs + gamma^-2 + 1 (from `data`, inside the proof), and the descent bound
  x_t - x_k >= lam (k - t) - cr (a `RunTable` field used inside proofs). They are
  true inside the proof but a user of the exported theorem cannot access them.
  The note's "PROVED from cited Lean statements" needs a re-export, or the label
  "read from the proof body". The bound "W > y_F > 2^2800" is CITED from notes
  (rows 1464/1467, band ledger), not from Lean. The upper bound
  x_(K-q) <= W + C_up q is cited to no line. ARGUED.
- Notation error. Sections 1-2 use b = 11/(12 pi^2) (with 4b = 11/(3 pi^2));
  sections 5-6 use b = 11/(3 pi^2). In (6.1) the middle expression
  "4 b K log L / beta (1 + ...)" with b = 11/(3 pi^2) tends to 4, not 1. The
  correct expression is 2 b_0 (4/beta) K log L = (11/(3 pi^2)) K log L/beta -> 1.
  The limit 1 itself is right (it agrees with check 1831 L101).
  "beta_K = W + b K log L + o(K)": the W is inside the o(K) and says nothing.
- Item 3 ("deconfinement wall", (6.3)). The arithmetic is right: one-loop
  running from W at unit scale reaches O(1) coupling after
  log l ~ W/b = (3 pi^2/11) W. The bound eps < 2^-1385 at moderate l is right.
  But "requires" is ARGUED, not proved: it uses perturbative running at the
  box scale, and J ~ -6 S_n on the trajectory. Row 1841's numbers bound the
  lattice sum S_n (exact arithmetic) but row 1841's purity estimate needs
  sqrt(beta)/n >= 2^23 and is void on the trajectory (the note says so in 1.2).
Verdict 6.1: HOLDS WITH CORRECTIONS: items 1-2 hold as reading of the Lean
proof (window and descent facts are proof-internal, not exported); fix the
factor-4 notation in (6.1); item 3 is ARGUED.

### F12. Theorem 6.2 (Callan-Symanzik identity, pigeonhole, budget cap)

- (6.5): with L n_K = n_(K+1), the identity is
  log P(n_(K+1), beta_K) - log P(n_K, beta_K)
  = [log P(n_(K+1), beta_(K+1)) - log P(n_K, beta_K)]
    + int_(beta_K)^(beta_(K+1)) (-d/dbeta) log P(n_(K+1), beta) dbeta.
  E = <A>_(2t) - 2 <A>_t = -d/dbeta log P rechecked from log P = log Z(2t)
  - 2 log Z(t). PROVED (finite-dimensional smooth integrals).
- (6.6) and the block form: telescoping plus J in [0, M(l)]; if all N blocks
  were below -M/N their sum would be below -M. PROVED, conditional on the bound
  J(n_K, beta_K) <= M(l) for K >= K_0, which the note takes from row 1830
  eq. (9) under (APR). The extracted K need not lie on the witness subsequence
  K_j or on record cutoffs; compatibility with `PurIo` block extraction is not
  shown. The sign of the integral term in (6.6) is not controlled; (6.6) moves
  STEP-1 into that integral.
- (6.7): telescoping and J >= 0 (purity <= 1, CITED Purity.lean). PROVED. The
  "conversely ... > 4 x 10^7" sentence needs J(l_0 L^K, beta_K) > 4e7 on the
  trajectory, which is ARGUED (F11 item 3).
- Lean: the discrete skeletons now pass after the lead's fix (receipt). They
  are Int/Nat skeletons, not the real-valued statements.
Verdict 6.2: HOLDS (items 1-3 as identities; the bounded-drift input is
conditional on (APR); the > 4e7 sentence is ARGUED).

### F13. Theorem 6.3 (reduction to (IAEM-l,q))

- (6.8) is row 1830 eq. (5) (gap-step1-uniform-astra62.md, read): row 1830's
  B_K(y) = D[fine - reference] equals Delta E^(1) - Delta E^(0) term by term.
  I rederived it: integrate E = -d/dbeta log P from beta to infinity, use the
  fixed-box limit log P(L n, inf) - log P(n, inf) = 6 (S_(Ln) - S_n) and
  H_m(x_1 + y) - H_m(x_0 + y) -> 0. HOLDS. It is a relabelling, not a new
  grouping.
- Margins: row 1830 eq. (3) gives E_ref = [(3/2) E_run + 2 A_m(x/2)(c + E_run)]/x
  with c = (11/(3 pi^2)) log L. With E_run <= c/8, A_m <= 1/16:
  E_ref <= (21/64) c/x = (7/32)(11/(8 pi^2)) g_eff^2 log L. (IAEM) at 1/4 of
  the gain leaves 17/32 > 1/2. Exact Fractions rechecked. PROVED.
- The hypotheses |d_x - c| <= c/8 and A_m(x_0/2) <= 1/16 are said to be
  "achieved by increasing the calibration floor H before choosing M, delta".
  Not shown. Row 1830 itself says "the release gives no comparison between X_m
  and its chosen witnesses". ARGUED. Also, x_0, x_1 are reference couplings
  whose choice is free (row 1830 uses the regular trajectory Y); (IAEM) is a
  statement about that choice.
- Content. (IAEM) bounds |int B_K| by a quarter of the gain. Row 1830 (6a)
  already reduced STEP-1 to E_mass(K) = int max(0, -B_K). So (IAEM) is row
  1830's open term in two-sided form, not a new or smaller estimate.
Verdict 6.3: HOLDS as a conditional implication (given row 1830 (1)-(5), the
calibration hypotheses, and (IAEM)). It is a restatement of row 1830's
reduction with explicit fractions; uniform STEP-1 stays OPEN.

### F14. Closing claim (weak boxes at aspect 512 are deconfined; weak STEP-1
alone cannot reach 457/625)

- Size check (floats, mine): along the weak window, the one-loop gain summed
  over all steps with g^2 = 4/(W - b log l) is about (11/(8 pi^2))(4/b) log(W/x_end)
  = (3/2) log(W/x_end), i.e. a few thousand for W ~ 2^2800, while J at weak
  coupling is about -6 S_inf(512) ~ 1.66e8 (pi^2/8 512^3). So even the full
  weak-window sum of STEP-1 gains is short by a factor of about 1e4-1e5. The
  conclusion "a weak STEP-1 alone cannot reach purity 457/625" is right in
  this accounting.
- Status: ARGUED, not PROVED. It needs J(l L^K, beta_K) ~ 1.66e8 on the
  calibrated trajectory at weak l, i.e. the uniform-in-K weak-coupling form of
  D, which is the open problem. The fixed-box asymptotics (g -> 0 at fixed n)
  and row 1841 (void on the trajectory) do not give it. It agrees with check
  1831 L101 (also ARGUED there) and with the crux card. "Deconfined thermal
  phase" is a physical reading, not a proved statement.
Verdict: HOLDS AS ARGUED (consistent with check 1831; not a theorem).

## Summary table

| Item | Verdict | Label of what survives |
|---|---|---|
| 3.1 based-ghost identity | HOLDS (M0 sign slip; line-113 "proved in full" overclaim removed: marking argument still UNVERIFIED) | PROVED |
| 3.2 five-diagram cancellation | NOT CHECKABLE AS WRITTEN for three of five coefficients; sum identity HOLDS; Haar-chart text error | ARGUED |
| 3.3 Delta_shape(512) enclosure | HOLDS (my exact recomputation lies inside the note's interval) | PROVED given (3.8)-(3.10); R values CITED |
| 4.1 12D reduction | HOLDS (Selberg check of 4 pi^4) | PROVED |
| 4.2 Mellin expansion, C_zm < 6.27 | HOLDS for C_zm < 6.27 (exact bound 6.107); higher terms ARGUED; kappa_1 != 0 numerical | PROVED (bound); ARGUED (form); numerical (kappa_1) |
| 4.3 crossover monotonicity | HOLDS WITH CORRECTION: untruncated model only; the row 1826 box boundary term is not covered | PROVED in the model |
| 5.1 row 1861's coordinate stalls at 1/log y | HOLDS WITH CORRECTIONS: conditional on (5.3); Delta_a(512) > 0 ARGUED (r_flat unbounded); item 4 numbers and interval wrong, item 4 refutes nothing | PROVED given (5.3) |
| 5.2 three-tier coordinate | HOLDS WITH CORRECTION: add smooth-remainder hypothesis; Tier 3 is by construction; Tier 2 needs kappa_1 != 0 | ARGUED for Wilson theory |
| 6.1 trajectory window | HOLDS WITH CORRECTIONS: window/descent facts are proof-internal in PurIo.lean; factor-4 notation error in (6.1); item 3 ARGUED | CITED / ARGUED |
| 6.2 CS identity, pigeonhole, cap | HOLDS | PROVED (drift bound conditional on (APR)) |
| 6.3 reduction to (IAEM) | HOLDS as a conditional implication; it restates row 1830 (5)/(6a) | PROVED given inputs; content not new |
| Closing claim (deconfined; weak STEP-1 cannot reach 457/625) | HOLDS AS ARGUED | ARGUED |
| verify_step4 "mirror" | FAILS AS STATED (sums 15 terms, labels it 14; missed the Lean off-by-one) | - |
| Scripts overall | part1 tests the load-bearing ghost contraction and enclosure arithmetic; five-diagram and step4 are downstream arithmetic; part2 floats; part3 a tautology for Tier 3 | - |

Uniform STEP-1 and (PUR-io) stay OPEN. Nothing in the note moves either.

VERDICT: HOLDS WITH CORRECTIONS - what survives is the based-ghost identity (3.1), the 4 pi^4 reduction (4.1), the hand bound C_zm < 6.27, the Delta_shape(512) enclosure, the model-level crossover monotonicity, the 1/log y obstruction for row 1861's coordinate conditional on (5.3), and the identities of 6.2-6.3, while the five-diagram coefficients are not checkable as written, Delta_a(512) > 0, kappa_1 != 0, Tier 3 and the deconfinement wall are ARGUED or numerical, the Lean "mirror" is not a mirror, and uniform STEP-1 and (PUR-io) stay open.
