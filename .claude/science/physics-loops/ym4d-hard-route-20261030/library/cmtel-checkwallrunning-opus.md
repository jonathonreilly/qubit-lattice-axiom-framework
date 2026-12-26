# Row 2317 · Check of row 2312 (cmtel-wallrunning): Wilson wall-stiffness decrement

Checker: Claude Opus 5.5 (laptop subagent). Object checked: LANE/library/cmtel-wallrunning.md
(258 lines, as read 2026-12-06 in ~/ym4d-lead/clone). Scripts: scratchpad/cmtel-checkwallrunning-opus/.

(Complete. Sections 1-5 below; the RESULT line is last.)

Source read: LANE/library/cmtel-wallrunning.md at commit d4ff54f62 (the runner's push of row 2312),
LANE = ~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030. Line numbers below
refer to that file unless another file is named.

## 1. Falsifiers, with criteria fixed before running (GUIDES, never proof steps)

All scripts are mine, written for this check, in scratchpad/cmtel-checkwallrunning-opus/. They do not
import the row-2212 or row-2312 code. They run under nice, one BLAS thread, well under 2 GB.

- **F1 (C1, tree).** Build the full Wilson action of the slab on a spatial torus from SU(2) matrix
  products (generic plaquette code, temporal frame from the moving wall, far wall w_x free).
  Criteria: (a) the gradient of S at the harmonic lift vanishes to < 1e-12 for alpha in {0.3, 1.0};
  (b) S(lift) = s^4(1 - cos(alpha/s^2)) exactly, so H^tree/b -> 1; (c) the Hessian at the lift is
  positive on the quotient by the global left symmetry (smallest eigenvalue > 0). Any failure
  rejects C1.
- **F2 (C2, Gaussian coefficient).** From the same generic Hessian, assemble the momentum blocks
  numerically (no mode formula), drop only the constant far-wall mode, and compute
  F(s) = (1/2) d^2/d alpha^2 log det A_alpha at 0 by a 5-point stencil in alpha. Criteria: agreement
  with the row-2312 GUIDE values F(4) = -0.7914546237, F(8) = -1.2667272316, F(16) = -1.5792478275
  to 1e-7; slopes (F(s)-F(2s))/log 2 positive and decreasing. A sign flip or a mismatch above 1e-6
  rejects the cited normalization.
- **F3 (C3, moment scales).** With the same Gaussian: (a) max slot variance (b = 1) divided by s is
  bounded in s; (b) E_G Q_J^2 = (s^2/2) Tr(G A'_a G A'_a) divided by s^5 is bounded (non-increasing);
  (c) symbolic exponent bookkeeping: every error term of (2), (4), (5), (6) tends to 0 along
  s = (b/L_b^4)^(1/15) and along s = b^(1/30). Any growing ratio or exponent failure flags C3.
- **F4 (C4).** Exponent bookkeeping that p and r satisfy (2) and log(r/p) -> infinity.
- **F5 (C5).** (a) One SU(2) link, random smooth non-class S and f: quadrature of
  b Cov(f,S) - <Xf> - Cov(f,W_b), criterion < 1e-9. (b) A three-plaquette chain with two free links
  and lift exp(t alpha T/3), where a = dS/dalpha is NOT zero: H_b exact from the character expansion,
  dH/db by finite difference in b, against quadrature of the right side of (8); criterion relative
  discrepancy < 1e-5. (c) b^2 (H'_b - 1/2) in the two-step chain from Bessel functions at
  b = 10^3..10^5; criterion: tends to -3/64.
- **F6 (C6).** Numerical values of (1 + log q)^2/beta, L_B^3/q at B = q^16, and log(q/p) against
  delta log(q/p): criterion bounded, -> 0, -> infinity respectively.
- **F7 (C7).** Rooted far-wall variance from the full Gaussian inverse of F2's Hessian (b = 1),
  versus (s/3)(1 - s^{-3}); criterion relative difference < 1e-10.

## 2. Falsifier results (GUIDES; logs in scratchpad/cmtel-checkwallrunning-opus/)

My code (`wall.py`) builds the Wilson action of the slab from SU(2) matrix products, plaquette by
plaquette, with exact first and second derivatives in left-perturbation coordinates exp(xi)B about
the harmonic lift. It uses no mode formula. For momentum sums it builds the local couplings on a
3x3x3 spatial torus of height s and Fourier-transforms them numerically.

| Falsifier | Result | Criterion met? | Log |
|---|---|---|---|
| F1 (C1) | s = 3, 4; alpha = 0.3, 1.0: max gradient at the lift <= 6.3e-17; S(lift) = s^4(1 - cos(alpha/s^2)) to 4e-14; rooted Hessian smallest eigenvalue 5.8e-2 (s=3), 1.8e-2 (s=4) | yes | f1_f7_realspace.log |
| F2 (C2) | F(4) = -0.7914546240, F(8) = -1.2667272314, F(16) = -1.5792478245 against GUIDE -0.7914546237, -1.2667272316, -1.5792478275 (differences 2.7e-10, 2.0e-10, 3.0e-9). Real-space rooted F(4) = -0.79145454 (stencil-limited) agrees. Slopes 4->6->8->12->16: 0.774, 0.561, 0.468, 0.426 (positive, decreasing). F(s) + g_1 log s: -0.276, -0.440, -0.494, -0.533, -0.549. | yes | f2_f3_momentum.log |
| F3 (C3) | Max slot variance and rooted wall variance scale as s (F7). E_G Q_J^2 / s^5 = 0.397, 0.418, 0.426, 0.433, 0.436 (s = 4, 6, 8, 12, 16): bounded and saturating, but slowly INCREASING, so my "non-increasing" wording is not met; boundedness, which is what (2) uses, is met. Exponents: every error term of (2) has negative b-exponent at gamma = 1/15 except b s^{3/2} R^3 = D^3 (s^15 L_b^3/b)^{1/2}, which is exactly the hypothesis (binding term, tends to 0 only through the log factor). | yes (bounded); see wording | f2_f3_momentum.log, f3_f4_f6_exponents.log |
| F4 (C4) | p: s^15/b = beta^{-1/2}; r: s^15 L^3/b <= 1/L_beta; log(r/p)/log beta -> 1/30. p >= 2 needs beta >= 2^30. | yes | f3_f4_f6_exponents.log |
| F5a (C5) | one SU(2) link, non-class S, f; b = 0.5, 2, 5: b Cov(f,S) - <Xf> - Cov(f,W_b) <= 4.3e-12 | yes | f5_ibp.log |
| F5b (C5) | three-plaquette chain, two free links, lift exp(t alpha T/3), so a != 0: H_b from the character expansion equals b<c> - b^2 Var(a) by quadrature; dH/db - c_flat (finite difference of the exact H) against quadrature of the right side of (8) with c_flat = 1/3: relative differences 5.9e-13, 7.6e-11, 9.1e-8 at b = 0.7, 1.5, 3 | yes | f5_ibp.log |
| F5c (C5) | two-step chain, mpmath Bessel: b^2(H'_b - 1/2) = -0.0469219, -0.0468797, -0.0468755 at b = 1e3, 1e4, 1e5 (-3/64 = -0.046875) | yes | f5_ibp.log |
| F6 (C6) | (1 + log q)^2/beta = 1.21, 1.10, 1.02, 1.002 at beta = 1e2, 4e2, 1e4, 1e6 (bounded); L_B^3/q = 186, 6.8e-2, 1.5e-34 (-> 0, only asymptotically); delta log(q/p) = 0.054, 0.108, 0.54, 5.4. The budget closes only once delta sqrt(beta) exceeds 2 C_W + C + o(1); with C_W ~ 0.6 (numerical guide) that is beta of order 1e5 or more. | yes (asymptotic) | f3_f4_f6_exponents.log |
| F7 (C7) | rooted colour-3 variance of phi at o + e_1 from the full Gaussian inverse (b = 1) against (s/3)(1 - s^-3): relative difference <= 3e-14 for s = 3, 4 (real space, rooted) and s = 4, ..., 24 (momentum) | yes | f1_f7_realspace.log, f2_f3_momentum*.log |

Larger sides (GUIDE, f2_f3_momentum_large.log, alpha step 0.16 with Richardson): F(24) = -1.7435212,
slope 16->24 = 0.4051, F(24) + g_1 log 24 = -0.5628, E_G Q_J^2/s^5 = 0.4391; F(32) = -1.8564975
against the GUIDE -1.8564974436 (difference 3.8e-8, at the stencil accuracy of this step size),
E_G Q_J^2/s^5 = 0.4405; peak memory 211 MB. A least-squares fit of
F(s) = -g log s + A + B/s + C/s^2 to s = 8, 12, 16, 24 (mine) and 32, 64 (row-2312 GUIDE) gives
g = 0.3737; dropping C/s^2 gives g = 0.3574. So sides up to 64 pin the coefficient only to a few
percent. The margin delta = 0.0054 is 1.5 percent of g_1, and kappa = 0.3607 lies inside the spread
of these fits. Numerics therefore cannot decide g_1 > kappa; C4 and C6 rest on the analytic value
11/(3 pi^2), which I corroborate in C2 by the universal one-loop coefficient.

Side finding (GUIDE). The two Gaussian pieces of F are separately large: at s = 4,
(1/2)Tr(G A''_alpha) = 24.59 and (1/2)Tr(G A'_alpha G A'_alpha) = 25.38; they cancel to F = -0.79.
Since E_G Q_J^2 ~ 0.44 s^5, the bound ||P||_{G,2} <= C s^5 in part 3 of the proof of (2) is of the
right order. The insertion cost s^14/b is intrinsic to this route unless the cancellation between
Q_K and Q_J^2 is used before Cauchy-Schwarz.

Lean (process appendix 2). The only exact finite arithmetic the checked proofs use is the margin
delta = (g_1 - kappa)/2 > 0. I replayed it in my own folder r2317 on the Mac mini (memory 67 percent
free before launch), with Lean 4.36.0, `lean -j1 -M 4000 R2317.lean`, plain `decide` only. The file
also checks the partial sum 9304/13440 of sum_{k<=7} 1/(k 2^k) and that it exceeds 56/81. The
analytic inputs pi < 22/7 and log 2 > that partial sum are not kernel-checked. Output verbatim:

~~~text
'r2317_partialSumNumerators' does not depend on any axioms
'r2317_denominatorsDivide' does not depend on any axioms
'r2317_log2Lower' does not depend on any axioms
'r2317_margin' does not depend on any axioms
~~~

(The `mv` into the replay folder printed a harmless "set owner/group ... Operation not permitted"
warning; the file was in place and compiled from that folder; see lean_r2317.log.)

## 3. Step-by-step check

### C1. Classical normalization (note line 24) — HOLDS

CHECKED by me, by hand. In temporal gauge from the moving wall, the gauge freedom at times 1..s-1
removes all temporal links except one per spatial site, w_x = V(0,x); the boundary conditions leave
the global left multiplication w_x -> h w_x as the only residual symmetry, and rooting w_o = 1 is
exact. The lift exp(t alpha T/s^2) on direction-1 links gives s^d electric plaquettes of angle
alpha/s^2 and trivial magnetic plaquettes, so S = s^d(1 - cos(alpha/s^2)). Lower bound: at first
order the bottom field is a periodic gradient, so sum_{t,x}(Y_1(t+1,x) - Y_1(t,x)) = s^{d-2} alpha T
and sum_{t,x}(Y_i(t+1,x) - Y_i(t,x)) = 0 for i != 1. Cauchy-Schwarz for Lie-algebra vectors over the
s^d direction-1 electric plaquettes gives S_2 >= s^{d-4} alpha^2 / 2, attained by the lift. The zero
action set is the flat orbit only (bottom = 1 forces it), so for small alpha the global minimum is
the local one. Hence H^tree_b(s) = b s^{d-4}: b in d = 4 and b s in d = 5. F1 confirms exact
stationarity and positivity. Scope: periodic spatial torus, height equal to side, total-angle
normalization.

### C2. The Gaussian coefficient (1) (note lines 26-33; row 2212 lines 107-177) — CHECKED IN PART, no failure found

What I checked, and how:

1. Arithmetic of the coefficient (by hand). Under ad T with T = i sigma_3 of unit angle, the adjoint
   charges are 0, +2, -2, so sum q^2 = 8. The cubic average of k_1^2/K^2 is 1/3, so the integrand
   -q^2(K^{-3} - k_1^2/(4K^5)) averages to -q^2 (11/12) K^{-3}. The normalized grid sum
   (1/N) sum_p -> int d^3p/(2 pi)^3 gives int_{1/h}^{1} 4 pi K^2 dK/(8 pi^3) K^{-3} = log h/(2 pi^2).
   Total: 8 (11/12)/(2 pi^2) = 11/(3 pi^2) = g_1. Correct.
2. Independent derivation of the value (ARGUED from the standard one-loop background-field
   renormalization; a different derivation from row 2212's). With the tree normalization of C1
   (H^tree = b, b = 4/g_0^2 for SU(2) Wilson) and b_0 = 11 N/(48 pi^2) = 11/(24 pi^2), one-loop
   running 1/g^2(L) = 1/g_0^2 - 2 b_0 log(L/a) gives b_eff(L) = b - 8 b_0 log L = b - (11/(3 pi^2)) log L.
   So g_1 is the universal coefficient and the sign (F decreasing in s) is the asymptotically free
   sign. The split 1 - 1/12 is the familiar paramagnetic (spin) to diamagnetic (orbital) ratio 4 : -1/3
   behind 11/3. Universality for this particular observable (the curvature at zero background of the
   one-wall periodic slab) is ARGUED, not a cited theorem.
3. The numbers (GUIDE, independent implementation, F2): my generic Hessian code reproduces the
   row-2312 GUIDE values of F at s = 4, 8, 16 to <= 3e-9, so the sign, the normalization and the
   finite-s values of the two row-2212 implementations are confirmed by a third code path; F(s) +
   g_1 log s drifts as -0.276, -0.440, -0.494, -0.533, -0.549 (s = 4..16), with the GUIDE continuing
   -0.569 (32), -0.577 (64): consistent with a bounded remainder converging at rate about 1/s.
4. Power counting of row 2212's remainders (by hand, from its stated bounds): the region K < 1/h is
   empty on the cube (smallest nonzero |p| = 2 pi/s); the remainder O(K^{-2} + 1/(hK^4)) in (11) has
   normalized sums int K^2 dK K^{-2} = O(1) and (1/h) int_{1/h} dK K^{-2} = O(1); the p = 0 sector is
   O(h^3/n^3) = O(1); the grid-derivative corrections of its (10) are O(h/n) = O(1) at n = h. These are
   bounded uniformly in s if the stated bounds hold.

What I did NOT check: the derivation of row 2212's per-momentum formula (9) (background gauge, ghost
cancellation, the mixed row (8)), and the asymptotic expansion (11) of the line kernels, line by line.
So (1) remains CITED from row 2212 (author proof), now with the coefficient, the sign, the remainder
power counting and the finite-s values CHECKED by me as listed. No step of it failed.

### C3. The comparison (2) (note lines 37-130) — HOLDS

CHECKED by me, line by line in the order the brief lists.

- H as an expectation: with theta = alpha/s and the right-translation lift, -d^2_theta log Z =
  E(K) - Var(J) and E J = 0 by global conjugation T -> -T (which fixes the zero-source law), so
  H = s^{-2} E_b(K - J^2), K(0) = b s^2. Correct.
- Exact stationarity of the lift for every theta (magnetic holonomies trivial; electric forces on an
  interior link cancel between adjacent times; far-wall forces cancel between x and x - e_i): correct,
  and F1 confirms it numerically. Hence J and K - K(0) have no linear term. Correct.
- Part 1, moments. |Y(t,x)| <= sqrt(s) (sum_t |Delta Y|^2)^{1/2} by summing the time column from the
  flat top gives ||u||_inf <= C sqrt(s) E and ||u||_2 <= C s E. The wall marginal energy is
  ||grad phi||^2/(2s) (interpolation, orthogonal to interior variations vanishing at the ends, zero
  curl), so ||grad phi||_2 <= C sqrt(s) E. The point-difference bound |phi_x - phi_o|^2 <=
  4 s^{-3} sum_{k != 0} u(k)^{-1} ||grad phi||_2^2 is Cauchy-Schwarz in Fourier space, and
  s^{-3} sum 1/u = O(1) by shells (O(j^2) points, u ~ j^2/s^2, s shells of weight 1/s). Slot norms
  C_m sqrt(s/b): correct (variance = b^{-1} sup over unit energy of the linear functional squared).
- Ellipsoid and chart: ||xi||_inf <= C sqrt(s) R = C D (s^5 L_b/b)^{1/2} -> 0. The chord-linearization
  bound uses ||phi||_inf <= C ||grad phi||_2 for the commutator [phi_x, phi_y] = [phi_x, phi_y - phi_x];
  this gives |S - S_2| <= C s^{3/2} E^3. Converse inclusion via group chords telescoped from the flat
  top: correct.
- Tails: Z_b >= exp(-C M L_b) (balls of radius b^{-1/2}, action <= C M/b there), P_b(S > cR^2) <=
  e^{-c b R^2}/Z_b, and b R^2 = D^2 M L_b; Gaussian tail by chi-square with O(M) degrees. With
  |J| + |K| <= C b M the tails cost s^{-2} (CbM)^2 b^{-A} = o(1). Correct.
- (4): b s^{3/2} R^3 = D^3 (s^15 L_b^3/b)^{1/2} and M s R^2 = D^2 s^9 L_b/b. Correct; the first term is
  the binding one (F3).
- (5): Hoelder on bounded words and the triangle inequality over O(M) words give b M (s/b)^{3/2} =
  s^{11/2}/sqrt(b) for b S_3, b M (s/b)^2 = s^6/b for the quartic remainder, M s/b = s^5/b for log j.
  Correct.
- (6) and its use: the even part of d equals the even part of d + b S_3, whose norm is at most that of
  d + b S_3 (G and B symmetric); the exponential remainder is <= C d^2 because sup_B |d| = o(1), and
  ||d^2||_{G,2} = ||d||_{G,4}^2 <= C s^11/b. For even P, E_W[P|B] - E_G[P|B] =
  E_G[P~ (w_e - 1) 1_B]/E_G[w_e 1_B] with P~ = P - E_G[P|B]; Cauchy-Schwarz gives the stated bound.
  Correct. (The note's "(s^6/b)^2 <= s^11/b" is true but the term actually being absorbed is the
  linear s^6/b <= s^11/b; either reading is valid.)
- Insertion: E_G Q_K = (1/2)Tr(G A''_theta); Var Q_J = (1/2)Tr(G A'_theta G A'_theta) and
  E_G Q_J = -(1/2)Tr(G A'_theta) = 0 by the same conjugation (numerically 0 at s = 4, 8,
  trace_score_mean.log); so s^{-2} E_G(Q_K - Q_J^2) =
  (1/2) d^2_alpha log det A_alpha = F(s). Correct (and the definition of F agrees numerically with
  the row-2212 codes, F2). ||Q_K||_{G,2} <= C s^5 by the triangle inequality; the fourth-moment
  hypercontractivity for a centred Gaussian quadratic is correct. E_G Q_J^2 <= C s^5 follows either
  from (1) or from the independent HS bound; the latter I checked only at the level of its power
  counting (per momentum HS^2 <= C s^2, s^3 momenta, far-wall bracket <= C/sqrt(u)), ARGUED, and F3
  shows the order s^5 is attained (ratio about 0.44). So (2) does not need (1).
- Source replacement: J - Q_J is cubic and higher with per-word third derivatives <= C b (lift speeds
  t/s <= 1), so ||(J - Q_J) 1_B||_{G,2} <= C s^{11/2}/sqrt(b); the conditional Wilson norms are within
  a constant of the Gaussian ones because e^{d} is bounded above and below on B. Cauchy-Schwarz gives
  s^{-2}(s^{11/2} b^{-1/2} s^{5/2} + s^{11}/b) = s^6/sqrt(b) + s^9/b. Correct.
- Final error C(s^14/b + s^6/sqrt(b) + s^9/b) + o(1): every term -> 0 under s^15 L_b^3/b -> 0 (F3).

Scope: uniform in s >= 2 and b along any sequence with b -> infinity and s^15 L_b^3/b -> 0; F(s) is
the Gaussian curvature of the same frame; the o(1) is explicit up to constants.

### C4. The decrement (3) (note lines 45-58) — HOLDS, conditional on (1)

p = floor(beta^{1/30}) gives p^15 L^3/beta = beta^{-1/2} L^3 -> 0; r = floor((beta/L^4)^{1/15}) gives
r^15 L^3/beta <= 1/L -> 0. Both are taken at the same beta, so (2) gives H_beta(p) - H_beta(r) =
F(p) - F(r) + o(1), and (1) gives g_1 log(r/p) + O(1) with |O(1)| <= 2 C_W + o(1). Since
log(r/p) ~ (log beta)/30 -> infinity and g_1 > (g_1 + kappa)/2, the rate (g_1 + kappa)/2 follows for
large beta. p >= 2 requires beta >= 2^30 (harmless). The only unchecked input is the part of (1)
listed under C2.

### C5. The exact identity (8) and fixed-side decay (note lines 132-176, 219-231) — HOLDS

CHECKED by me by hand and by F5. X = (1/2) sin rho d_rho = -(1/2) grad(Re q) is smooth on SU(2); on
S^3 with volume sin^2 rho d rho d Omega, div(f(rho) d_rho) = f' + 2 cot(rho) f, which for f =
(1/2) sin rho gives (3/2) cos rho. Integrating div(f e^{-bS} X) gives <Xf> = <f(b XS - div X)>; with
f = 1 the mean of b XS - div X vanishes; hence b Cov(f,S) = <Xf> + Cov(f, W_b). Then (7) follows
from H = b<c> - b^2<a^2> and d_b<f> = -Cov(f,S), and substituting the identity for f = c and f = a^2
(X(a^2) = 2a Xa) gives exactly the boxed (8). F5b checks (8) in a chain where a is not zero, with
"1" replaced by c(flat); in the cube c(flat) = 1 as the note says. The fixed-side expansion: in
y = sqrt(b) xi, c - 1 - Xc = -(1/2) b^{-3/2} c_3 + O(b^{-2}) and 2b a(Xa - a) = b^{-3/2} a_2 a_3 + ...
(odd), ba^2 - c = -1 + b^{-1}(a_2^2 - c_2) + ..., W_b = -(1/2) b^{-1/2} S_3 + O(b^{-1}); the order
b^{-3/2} Gaussian terms vanish by parity and the density correction costs b^{-1/2}; so
|I_s(b)| <= C_s/b^2. The Laplace-expansion justification (energy gap off a neighbourhood of the flat
point, positive Hessian, ball |y| <= b^{1/12}) is standard and adequate for fixed s. The two-step
chain: H = b(1 - E z)/2, E z = 3/(2x) - 3/(8x^2), Var z = 3/(2x^2) - 3/(4x^3), x = 2b, give
H' - 1/2 = -3/(64 b^2) + O(b^{-3}); F5c confirms numerically. Scope: every finite side and coupling
for (8); fixed s with an s-dependent constant and onset for the decay.

### C6. Identity (10) and sufficiency of (9) (note lines 178-200) — HOLDS

(10) follows from H_beta(q) = H_B(q) - int_beta^B (1 + I_q) and the definitions of R. At b = B = q^16,
q^15 L_B^3/B = L_B^3/q ~ (16 log q)^3/q -> 0, so (2) pays R_B(q) = o(1); R_beta(p) = o(1) by C4.
Under (9), int max(0, -I_q) <= C (1 + log q)^2/beta = C(1 + sqrt(beta))^2/beta + o(1) = O(1). With (1),
H_beta(p) - H_beta(q) >= g_1 log(q/p) - 2 C_W - O(1) - o(1) = c_* log(q/p) + [delta log(q/p) - O(1)],
delta = (g_1 - kappa)/2 > 0 (Lean replay above for the rational comparison; pi < 22/7 and log 2 >
9304/13440 analytic), and log(q/p) = sqrt(beta) - (log beta)/30 + o(1). So (9) implies (14) for large
beta, and also H_beta(q) <= beta + F(q) + O(1). The slower interval u = ceil(exp(L_beta^2)) claim is
correct: (1 + log u)^m/beta -> 0 for every fixed m.

On "strictly stronger": the note says (9) is "stronger than" (14) (line 186). What is PROVED is only
(9) => (14). That (14) does not imply (9) is not shown; if any later text says "strictly stronger" it
should say "sufficient for". (9) is short of the seed and of the gap: it concerns one curvature of one
pinned boundary law at weak coupling, as is (14).

### C7. The negative result (11) (note lines 202-217) — HOLDS

At zero source the colour components of the wall decouple; the wall marginal has precision
(b/s) L with L the 3-torus Laplacian (C3), so the rooted coordinate has variance
(s/b) s^{-3} sum_{k != 0} |e^{ik_1} - 1|^2/u(k) = (s/(3b))(1 - s^{-3}) by the cubic symmetry of the
three sums. F7 confirms this exactly against the full Gaussian inverse (rooted, real space) at
s = 3, 4 and in momentum space to s = 24. The compact principal-log component has modulus <= pi, so
mu_b(E) = 1, while G_b(E) <= 2 pi/(sqrt(2 pi) sigma). Scope: it refutes total-variation (even-event)
control of the single tangent Gaussian in this rooted chart at s = q, b = beta; it says nothing about
the sign of the mixed covariance in (8) or about (9). The note states exactly this.

### C8. "What reaches the coarser law" (note line 235) — HOLDS, with a precision

Let Gamma(V) = -log Z(top field V; bottom = 1) be the boundary effective action. The Cartan path
gamma(alpha) is a straight line in the exponential coordinates of the top links, so
H = d^2 Gamma(gamma(alpha))/d alpha^2 at 0 is the second derivative of Gamma at the identity in the
single direction "constant direction-1 Cartan field" (a zero-spatial-momentum, non-pure-gauge mode on
the periodic torus): one coefficient of the quadratic Taylor term of Gamma, not the full Hessian. At r
this coefficient is beta + F(r) + o(1) by (2). The stated obstacle is correct: sewing integrates the
intermediate boundary field against the product of two kernels over all boundary fields, and one
curvature at the identity with the far wall fixed does not determine those kernels, their generated
interactions or their boundary terms.

## 4. Verdict table

Line numbers are in LANE/library/cmtel-wallrunning.md at d4ff54f62 unless another file is named.

| Step | Verdict | Decisive evidence |
|---|---|---|
| C1 tree normalization | HOLDS | lines 24; hand derivation in section 3; F1 (f1_f7_realspace.log) |
| C2 Gaussian coefficient (1) | CHECKED IN PART, no failure. Coefficient arithmetic, sign, universal value, remainder power counting and finite-s values checked; row 2212's per-momentum formula (9) and expansion (11) not re-derived | note lines 26-33; row 2212 (cmte-slabkernel-astra62.md) lines 107-116, 146-177; F2 (f2_f3_momentum.log) |
| C3 comparison (2) | HOLDS (does not need (1)) | lines 37-43, 60-130; section 3; F3 |
| C4 decrement (3) | HOLDS, conditional on (1) | lines 45-58, 130; F4 |
| C5 identity (8), fixed-side decay | HOLDS | lines 134-176, 225-231; F5a, F5b, F5c (f5_ibp.log) |
| C6 identity (10), sufficiency of (9) | HOLDS. Correction of wording only: (9) is proved sufficient for (14); "strictly stronger" is not proved | lines 178-200; F6; Lean replay lean_r2317.log |
| C7 failed TV comparison (11) | HOLDS, scope as stated | lines 202-217; F7 |
| C8 scope of the carry | HOLDS (the carried quantity is one second-order coefficient of the boundary effective action, in one direction) | line 235 |

## 5. Scope: what later work may use

- **Usable as proved (author proof, CHECKED by Claude Opus 5.5 in this row):** the tree normalization
  H^tree = b (C1); the comparison (2), H_b(s) = b + F(s) + o(1) whenever b -> infinity and
  s^15 L_b^3/b -> 0, with F the Gaussian curvature of the same frame (C3; it does not use (1)); the
  exact identities (8) at every finite side and coupling and (10) (C5, C6); the fixed-side decay
  |I_s(b)| <= C_s/b^2 (C5); the implication (9) => (14) (C6); the failure (11) of total-variation
  control in the rooted chart at s = q (C7).
- **Usable only with an unchecked input:** the decrement (3) and every use of the value g_1 need (1).
  Of (1), the coefficient arithmetic, sign, universal value, remainder power counting and finite-s
  values are checked here; row 2212's derivation of its per-momentum formula (9) and of the line-kernel
  expansion (11) has had no second-model line-by-line check. Three code paths (two in row 2212, one
  here) agree numerically; that is a GUIDE.
- **Not proved by anyone:** (14), (9), any decrement beyond all powers of beta, any statement about
  the sewn kernel or the next blocking, and anything about the physical mass gap.

**Is (9) the right next target?** It is a correct sufficient condition and its form is right: it is
one-sided, pointwise in the coupling, and its size is consistent with perturbation theory (the
leading perturbative term of I_q(b) is of order (log q)/b^2 from two-loop running, and on
[beta, q^16] with log q = sqrt(beta) the higher terms (log q)^n/b^{n+1} decrease in n). But it is not
easier than (14) in any visible way. I_q(b) is a difference of two quantities, an expectation and a
covariance of sums over about q^4 = e^{4 sqrt(beta)} plaquettes. The bound needs every power of the
volume to cancel down to (log q)^2/b^2. The fixed-side proof gives only C_s/b^2 with C_s growing
polynomially in s. The single-chart comparison that proves (2) is refuted at s = q by (11), and F3
shows that already at Gaussian order the two pieces being compared are of size s^3 in H units and
cancel to log s. A proof of (9) at s = q therefore needs multiscale control of the interacting
covariance (a Balaban-type small-field/large-field statement). A cheaper intermediate test is (9)
with an explicit polynomial C_s on the polynomial range s^15 L_b^3/b -> 0, using the same even-density
method. The binding term of the method is (4), b s^{3/2} R^3, so improving the insertion cost
s^14/b alone cannot extend the range.

RESULT: CHECKED by Claude Opus 5.5 (a model of a different provider from the author). No step fails;
first failing step: none. C1, C3, C5, C6, C7, C8 HOLD. C4 HOLDS conditional on (1). C2 is checked in
part (coefficient 11/(3 pi^2), sign, universal value, remainder power counting, and the finite-s values
by an independent third code path, matching the GUIDE to 3e-9 at s <= 16 and 4e-8 at s = 32) and found consistent; row 2212's derivation of
its per-momentum formula and line-kernel expansion is still unchecked by a second model. One wording
correction: (9) is proved sufficient for (14), not "strictly stronger". Lean 4.36.0 replay of the
margin arithmetic: four theorems, no axioms. Still open: (9) and (14) themselves, the iteration of the
carried curvature, and the gap.
