# Attack log (started 2026-12-22)

Status labels used here: PROVED (complete argument written below), CITED (external or from ./record, not rechecked by me),
ARGUED (reasoning given, not a proof), GUESS, FAILED (tried, with the reason).

Nothing in this file claims the mass gap unless a line says so explicitly. As of this entry: no such claim.

## 0. Orientation

Target as given: Phi(D; beta) = 16 log Z(D) - log Z(2D) <= 1/100 at one fixed physical size, along cutoffs going to the continuum.

What I take from ./record (CITED, not rechecked): the doubling step Phi(2D) <= 70 Phi(D)^2 below 1/100; the strong endpoint
beta <= 0.816; the eventual bound Phi <= S_0 n^4 at physical size n (skeleton S14); no estimate in between.

## 1. Constraints any argument has to respect (ARGUED)

(a) Reflection positivity plus values of Z on small boxes cannot be enough. Gapless asymptotically free theories
    (matter in the conformal window) and N=4 have the same type of small-box data. A proof has to use something about pure
    Yang-Mills at coupling of order one.
(b) An area law alone does not give a gap for general reflection-positive lattice actions: in the SU(2) fundamental-adjoint plane
    a scalar mass is believed to vanish at the end point of the first-order line with the string tension positive (numerical).
(c) Weak compact U(1) must fail the argument.

## 2. Candidate lines (to be tried)

- L1. Replace the symmetric-torus condition by a strictly weaker one (twisted sectors, thermal pressure at one temperature).
- L2. Reduce infinitely many cutoffs to one, using only ultraviolet input from the releases.
- L3. A differential inequality for log Phi in beta, or for the lattice mass in beta.

- L4. Environment-adapted Jensen bound for twist free energies (see section 4).

### What I found on file about L1-L3 (2026-12-22, second entry)

- L1, thermal version: ON FILE. Row 2453 has an infinite-volume thermal-pressure criterion
  (ym4d-fresh-attack-astra63/build.md, sections 1000-1005 and 1050-1054; audit in library/check-november-pressure-carbon.md).
- L2: ON FILE as skeleton S1d / Theorem T. One base coupling is enough GIVEN the two-cutoff comparison (A1) = (UNIV-K).
  (A1) is open. library/cmtel-october-anchor.md explains why normalized correlators at the single coupling
  beta_{N,P} cannot give it: a factor c_N per torus changes Phi by 15 log c_N and no normalized expectation.
- Zero-free region of Z in complex beta plus harmonic measure: ON FILE as "Route Z" (library/gap-zero-transport.md).
- L3: d/d beta Phi = 96 D^4 (s_{2D} - s_D), s = mean of 1 - Re tr U_p/2 (elementary). A sign for this is what one would
  want; I have no proof and it is false-or-unknown for gapless theories, so it is a form of the problem, not an input.

## 3. Failed approaches

(F1) Sharpening the doubling step by hand gives Phi(2D) <~ 60 a^2 with a = -log purity on the (2D)^3 cross-section (ARGUED).
     It improves the constant 1/100 only. Not a change of kind.
(F2) Joint analyticity of the continuum torus partition function in the four sides (|sum of args| < pi/2) from reflection
     positivity in each direction (ARGUED). True for every reflection-positive theory, gapped or not. No use found.
(F3) Twisted box m = (1,1,1): isolated classical vacua, no zero-mode logarithm at weak coupling (ARGUED). Gapless
     theories with adjoint matter have the same small-box data, so this alone cannot decide a gap.

## 4. L4: adapted Jensen bound (ARGUED for the 2D O(N) model; not transferred to 4D gauge theory)

CORRECTION (third entry): the "stall at order one" below is a property of MY Jensen bound only. The posted OpenAI paper
"Sharp mass bounds for the two-dimensional O(4) model" (called [28] in ./record) subtracts the current covariance and drives
the stiffness to arbitrarily small values. In 2D this line is therefore superseded by [28]; no credit to me.

Write S_x = (sigma_x cos phi_x, sigma_x sin phi_x, rest). K_e = beta sigma_x sigma_y. For a twist theta in the (1,2) plane,
shift phi_x by alpha_x, where alpha depends only on the environment (sigma and the rest). The shift preserves the measure.
Conditional Jensen, with the sine term removed by phi -> -phi, gives

  - log Z(theta)/Z(0) <= E[ min_alpha sum_e K_e E[cos d phi_e | env] (1 - cos d alpha_e) ].

Second-order expansion by hand: the right side has the exact one-loop slope (N-2)/(2 pi) per unit log L, and no slope for N = 2.
What it cannot do (ARGUED): the effective conductance of a random environment with short-range correlations stays
positive, so the bound stalls at a constant of order one even in a massive phase. In 4D gauge theory the unsplit version has a
quadratically divergent cost. Success would bound a flux cost, not a gap.
Search of ./record for conductance / resistor / homogenization: no earlier use of an adapted shift found.


## 5. Findings of the third entry (2026-12-22), saved before write-up

### 5.1 Candidate step: "Theorem F" (DRAFT. Not refereed, conditional on [28] Theorem 3.1. Full proof to follow in section 6)

Setting: the anisotropic four-dimensional SU(2) theory with the 12-plaquette coupling infinite (the "face" of row 1077): two families of
two-dimensional O(4) sheets at coupling beta (mixed plaquettes), coupled by the 34-plaquettes with strength lambda.
Row 1077 (17) asks for clustering uniform in the transverse size for lambda in SOME interval [0, eps_beta], eps_beta > 0. Rows 1077-1100
left it OPEN (reduced to FST-F / FST-P / PIN-U / EV, all open).
Claim: the four-direction torus criterion plus the torus bound (3.3) of [28] gives it directly, for every beta, with an explicit interval.
This does NOT touch the isotropic crux: row 1066 (PERP-BD) says there is no isotropic continuum limit in this region.

### 5.2 Lines found to be on file or blocked

- Doubly flat corner beta_12 = beta_34 = infinity: ON FILE (row 1189).
- Paired strong anisotropy, d >= 4: PUBLIC (Shen, arXiv:2611.39042, read by row 2106), other couplings tiny.
- Two-cutoff comparison (A1): blocked (rows 1586, 1596). Zero-free strip: rate 2 c_1, too large.
- 4D transfer of the 2D stiffness flow: no colour frame at order-one coupling, only central twists (ARGUED).
- Charged mixing alone cannot give neutral mixing: nonlinear O(n) models with the same symmetry have first-order
  transitions (van Enter-Shlosman; from memory, ARGUED).
- |d Phi/d beta| <= C Phi log(1/Phi) with C independent of D would give the crude exponent allowed by Theorem T. The trivial bound
  has D^4 in place of C. I have no proof; it is a form of the crux.


## 6. Fourth entry (2026-12-22): the thin twisted torus is settled for every base size (DRAFT PROOF, not yet refereed)

Open item on file: (A1-all) of row 862 (gap-pe-max.md 7.3), = the corrected form of S1 / (W-twist-lat) of the skeleton: for SU(2)
Wilson theory on (Z/n)^2 x (Z/M)^2 with the centre twist in the thin plane, a gap of order 1/n on the flip-even sector for EVERY base
size M at beta >= beta_0(n). Rows 842, 856, 862, 880 have it only for M <= M_1(n, beta), by a restricted-ensemble expansion.

Idea. Do not expand in the base volume. Use the box-doubling criterion in the two BASE directions only, applied to
Z_+ = (Z^0 + Z^1)/2, the average over the two centre twists of the base plane. In a base that is a single plane this average is at the same
time the trace over the flip-even sector in frame 3 and in frame 4 (row 731 notes that a one-plane twist sum is crossing symmetric; it
was not used here). So the criterion needs only ONE FIXED finite lattice, and on a fixed finite lattice beta -> infinity is Laplace's method:
the twist-eating vacuum is isolated modulo gauge, there are no zero modes, and the limit is an explicit Gaussian determinant.

Skeleton of the proof (full text to follow in section 8):
 (a) Z_+(M3, M4) = Tr (T_3|even)^{M3} = Tr (T_4|even)^{M4}, T >= 0.
 (b) Phi_+(M) = 4 log Z_+(M,M) - log Z_+(2M,2M) <= 1/50 implies Phi_+(2M) <= 13 Phi_+(M)^2 and a gap on all larger base sizes.
 (c) lim_{beta -> infinity} Phi_+(M) = Phi_G(M) <= 48 n^2 M x/(1-x), x = exp(-M omega_n), omega_n = 2 arcsinh(sin(pi/(2n))).
 (d) choose M with Phi_G small, then beta_0(n). Result: liminf_{beta -> infinity} inf_{M large} gap >= omega_n, the exact tree-level mass.
U(1) fails at (c): no anticommuting pair, the flat directions leave zero modes, Phi does not become small.
Limits: n is fixed while beta -> infinity. This is not uniform in the cutoff and says nothing about n a = physical size as a -> 0.

Checks done: doubling constants (K = 12.76 at 1/50 in 2 directions, 243.7 at 1/1000 in 4), the identity det(H_perp) = det(Delta_0)^3 and the
formula for det(Delta_0) on four small lattices (work/scripts/check_tc_and_det.py, agreement to 1e-13), and the orbit-counting prefactor by an
independent hand computation for n = 1, base 1 x 1 (Z^0 = (2 pi^2)^{-3} (2 pi/beta)^{9/2}/64, i.e. twice the predicted Z_+).

## 7. Theorem F, base estimate and doubling (DRAFT, conditional on [28] (3.3)); extension to FINITE longitudinal coupling in preparation

See the summary in 5.1. New observation (fourth entry): the obstruction at finite beta_12 (nearly degenerate electric flux states in a box with area
<< beta_12) can be avoided by an ELONGATED base box: width w ~ C log(beta_12), length n ~ K beta_12 / w. Then the box is a quasi one-dimensional
system with one slow variable (the holonomy around the short side) and first-order perturbation theory in 1/beta_12 is enough. This would give
genuine Wilson lattice gauge theory in d = 3 and d = 4. Proof being written.
