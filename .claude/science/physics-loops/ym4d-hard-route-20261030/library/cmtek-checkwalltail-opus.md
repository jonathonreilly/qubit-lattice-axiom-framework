# Row 2308 · Check of row 2303 (cmtek-wall-tail.md): sub-Gaussian wall-alignment tail, height-two SU(2) Wilson slab

Checker: Claude Opus 5.5 (Anthropic). Author of the note under check: Codex gpt-6.2-astra max (OpenAI).
Source: ~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtek-wall-tail.md (170 lines, read in full).

Record read at ~/ym4d-lead/clone revision d7b6b1a77d593fac10909948b478d96021f77dd0. Also read: row 2294 note (cmtej-signed-stiffness.md) lines 1-130, row 2275 note (cmtei-widestiffness-astra62.md) lines 1-40 and 290-305, cmteh-checkwallcharge-astra62.md lines 30-55, the author's check.out.

## 0. Pre-registered falsifiers (written before any computation)

All computations below are floating-point GUIDES, never proof steps. Each would falsify the named step as follows.

- G1 (C3, law (1)). Build random SU(2) links as 2x2 complex matrices (not quaternions), form the ordered lower and upper electric plaquette products and the crossing magnetic plaquette, and compare 1 - (1/2)Re tr with (1/2)|p_z - A p_y|^2 and (1/2)|B - k_z B' k_y^{-1}|^2. Falsified if any discrepancy exceeds 1e-12.
- G2 (C2, identity (2)). Random p, a, A: falsified if |a.w_z - (1/2)p.Mp| or |M(Ap) - A(Mp)| or |F(Ap) - F(p)| exceeds 1e-12, or if M is not symmetric with M^2 = I.
- G3 (C2, likelihood (3)). Compute K_{g,g'}(p,q) two ways that do not complete a matrix square: (a) one-dimensional quadrature along each eigenvector of M (eigenvalues +-1), (b) Monte Carlo of the 8-dimensional integral sampling zeta from psi_p^2. Falsified if (a) differs from (3) by more than 1e-9 relative, or (b) by more than 5 standard errors.
- G4 (C5, R <= 4). Exact pseudo-inverse resistance on periods 3..24, all x: falsified if any R > 4, or if the average inverse Fourier denominator exceeds 1.
- G5 (C1, Z_g <= Z_0). Haar Monte Carlo on a gauged ring (one-dimensional torus, periods 3 and 4) and Metropolis on a gauged 3x3 two-dimensional torus with magnetic plaquettes, both with the deformed kernels: falsified if an estimate of Z_g/Z_0 exceeds 1 by more than 5 standard errors. Common random numbers are used for numerator and denominator.

## 1. Guide results (floating point; not proof steps)

Scripts and outputs: `cmtek-checkwalltail-opus/g1_g4.py`, `g1_g4.out`, `g5.py`, `g5.out` in the scratchpad folder (niceness 15, one BLAS thread; peak resident 366 MB and 883 MB).

- G1: max discrepancy 1.8e-15 (2000 random configurations, 2x2 matrix products along the lattice paths). Not falsified.
- G2: max discrepancy 1.7e-15. Not falsified.
- G3: eigen-quadrature vs (3): max relative discrepancy 8.6e-16 over 40 cases (beta 0.5 to 10, tilts up to about 4). Monte Carlo of the 8-dimensional integral vs (3): max 1.33 standard errors over 12 cases. Not falsified.
- G4: grounded-Laplacian resistance on periods 3..10: max R = 0.4736 (at n = 10); average inverse denominator 0.181 (n=3) rising to 0.251 (n=128), never above 1. Not falsified. R <= 4 is loose by a factor of about 8.
- G5: all estimates of Z_g/Z_0 are far below 1 (ring: 0.10 to 1e-6; 3x3 torus: 0.34, 0.06, 0.36). Not falsified. **This guide is weak**: at these couplings the determinant factor (cosh s)^-4 dominates, so the tests do not probe the near-saturated large-beta regime where a failure of the reflection step would show.

## 2. Verdicts, step by step (all PROVED statements below are the checker's own re-derivations, written in full here)

### C1. §3, Z_g <= Z_0. HOLDS.

*Slice decomposition.* Fix direction i; slices are the planes x_i = const. Height two has exactly three kinds of factors: lower and upper electric plaquettes on each spatial edge (combined in K(p_z, A_e p_y)), middle magnetic plaquettes, and trivial wall plaquettes. omega(d) holds the electric factors on edges tangent to slice d and the magnetic plaquettes lying in slice d; T(d,d') holds the electric factors on the normal edges z(d)->z(d') and the magnetic plaquettes of type (i,j). Each (i,j) plaquette between slices d, d' corresponds to exactly one positive tangent edge zy (direction j) of d, so the second product in (5) runs over precisely these plaquettes; n >= 3 prevents double counting. Orientation: the path (z,d)->(y,d)->(y,d')->(z,d')->(z,d) has holonomy B k_y B'^{-1} k_z^{-1}, and 1 - Re of it equals (1/2)|B - k_z B' k_y^{-1}|^2 since Re q = Re q^{-1} and Re is cyclic (G1 confirms numerically). The normal electric factor is K_{g_z,g'_z}(p_z, k_z p'_z), consistent with (1) for the edge z(d)->z(d'). PROVED.

*Gram representation.* psi_p is a unit vector in L^2(R^8); chi_B(xi) = (2 beta/pi) exp(-beta |xi - B|^2) is a unit vector in L^2(R^4) with <chi_B, chi_B'> = exp(-beta|B-B'|^2/2), the Wilson weight. Left multiplication L_k (on both quaternion slots) commutes with M, because M is built from right multiplications; hence L_k D_r = D_r L_k, and D_{g'} psi_{k p'} = L_k D_{g'} psi_{p'}. The map xi -> k_z xi k_y^{-1} is orthogonal on R^4. These maps define a unitary representation U of the compact group SU(2)^{slice sites} on the tensor product; the composition rule (k k')_z xi (k k')_y^{-1} = k_z(k'_z xi k'^{-1}_y)k_y^{-1} makes it a homomorphism. So the integrand of (5) is <Phi(d), U(k) Phi(d')>, and P = integral U(k) dk is the orthogonal projection onto invariants (U(k)* = U(k^{-1}), Haar invariant under inversion and translation). Then T(d,d') = <Phi(d), P Phi(d')> = <P Phi(d), P Phi(d')>. PROVED. In particular T is real symmetric: T(d,d') = T(d',d), which is also seen directly by k -> k^{-1} and left invariance of K.

*Reflection.* Even n: the reflection x_i -> 2j+1-x_i has two fixed bond planes; Z_g = <alpha_L, alpha_R> in H (x) H with alpha_L = integral over the left half of its internal omega, T factors times P Phi(d_last) (x) P Phi(d_first), and the same for the right half. Odd n: the fixed points are one bond plane and one site plane d_0; Z_g = integral dd_0 <alpha_L(d_0), alpha_R(d_0)> with omega(d_0)^{1/2} in each half. Cauchy-Schwarz in H (x) H (even) or in H and then in L^2(dd_0) (odd) gives Z_g <= ||alpha_L|| ||alpha_R||. ||alpha_L||^2 sews the left half to an independent copy of itself; ordering the copy in reverse gives a ring of n slices whose transfer factors are T(d'_{j+1}, d'_j) = T(d'_j, d'_{j+1}) by symmetry; tangent orientations are unchanged, normal links are reversed, and this is exactly absorbed by the symmetry of T. The integrand is that of the same lattice with the mirrored profile g^+, so ||alpha_L||^2 = Z_{g^+}. This gives (7). PROVED.

*Maximizer.* Restrict to profiles with values in the finite set S of values of g; mirrored profiles stay in S. Among the finitely many maximizers of Z (all Z > 0) pick one with the most agreeing bonds. If bond b disagrees, reflect through the plane cutting b: by (7) and maximality, Z_{g^+} = Z_{g^-} = Z_g. Counting: crossing bonds all agree in both g^+ and g^-; each non-crossing bond of one half is copied to its mirror; bonds tangent to the fixed site plane (odd n) keep their values. So N(g^+) + N(g^-) = 2(N(g) - N_cross(g)) + 2|cross| > 2 N(g), since b is a disagreeing crossing bond. One of g^+-, g^- has more agreeing bonds: contradiction. So the maximizer is constant (torus connected), and a constant profile gives K_{c,c} = <D_c psi_p, D_c psi_q> = K_0 by unitarity; also K_{g+c,g'+c} = K_{g,g'} since D_r D_r' = D_{r+r'}. Hence Z_g <= Z_0. PROVED.

Remark: this is the Frohlich-Simon-Spencer Gaussian-domination scheme for a gauged "Higgs" field p_z in S^3 x S^3 with Haar-integrated crossing links, as in the undeformed transfer T = W^{1/2} K_0 P W^{1/2} of cmteh-checkwallcharge-astra62.md line 50 (CITED; an author proof, not checked here). The new input, which I checked, is that the deformation D_r is a linear (non-orthogonal, volume-preserving) map commuting with the gauge action, so the deformed crossing kernel stays a Gram kernel. The note's sentence that reflection at fixed middle links would miss P is a remark on an alternative route; it plays no role in the proof.

### C2. §2, the bond likelihood (3). HOLDS.

(2): a.w = Re(a-bar v-bar u) = (va).u; p.Mp = v.(u a-bar) + u.(va) = 2 u.(va) because right multiplication by a-bar is the adjoint of right multiplication by a. M symmetric, M^2 = I, tr M = 0 (off-diagonal blocks), eigenvalues +-1 each of multiplicity 4, e^{rM} = cosh r + sinh r M, det e^{rM} = 1. M(Ap) = A(Mp) since left and right multiplications commute; so F(Ap) = F(p) for any link A, commuting or not. PROVED.

D_r is unitary: ||f o e^{rM}||^2 = ||f||^2 |det e^{-rM}| = ||f||^2 and D_r is invertible, although e^{rM} is not orthogonal. PROVED.

K_0: <psi_p, psi_q> = (2 beta/pi)^4 exp(-beta|p-q|^2/2) (pi/(2 beta))^4 = exp(-beta|p-q|^2/2). PROVED.

Deformed kernel, derived in the eigenbasis of M (one scalar per eigen-coordinate, eigenvalue sigma = +-1, d = e^{-s sigma}): after zeta = e^{g_z M} xi (Jacobian 1), the exponent is -beta[(zeta - P)^2 + (d zeta - Q)^2] = -beta(1+d^2)(zeta - m)^2 - beta (dP - Q)^2/(1+d^2). The Gaussian integrals give prod over 8 coordinates of sqrt(2/(1+d^2)) = 2^4 / prod sqrt(1 + e^{-2 s sigma}) = 2^4/(2^4 cosh^4 s) = (cosh s)^{-4} (pairs sigma = +-1 give (1+e^{-2s})(1+e^{2s}) = 4 cosh^2 s). The remainder: (dp - q)^T B^{-1}(dp - q) with B^{-1} = D^{-1}/(2 cosh s) equals [cosh s |p|^2 - 2 sinh s F(p) - 2 p.q + cosh s |q|^2 + 2 sinh s F(q)]/(2 cosh s) = 2 - tanh s (F(p) - F(q)) - sech s p.q, using |p|^2 = |q|^2 = 2. Dividing by K_0 = exp(-beta(2 - p.q)) gives (3) with coefficients tanh s and (1 - sech s) and prefactor (cosh s)^{-4}. PROVED. G3 confirms by quadrature (8.6e-16) and by 8-dimensional Monte Carlo (within 1.33 standard errors).

### C3. §1, the observable and the law. HOLDS.

With U_ab -> k_a U_ab k_b^{-1} and path-ordered products, the lower electric plaquette on zy has holonomy T_{0,y} A^{-1} T_{0,z}^{-1}, with Re = u_z . (A u_y); the upper has A T_{1,y} T_{1,z}^{-1}, with Re = v_z . (A v_y). Since 1 - a.b = |a-b|^2/2 for unit quaternions, the electric action is (1/2)|p_z - A_e p_y|^2. Identity walls make every wall plaquette trivial in either boundary convention (omitted wall plaquettes, or half weights at each end); the middle magnetic weight W(A) appears once. Haar is preserved by T_0 -> T_0^{-1}. So (1) is the zero-source compact Wilson law of the height-two slab. PROVED (G1 confirms to 1.8e-15).

Frames: the multipliers (1, v_z^{-1}, w_z) at t = (2,1,0) send both time links to 1, middle links to b = v_z^{-1} A v_y and fixed-wall links to w_z w_y^{-1}; this is the moving-wall frame of [W] (row 2275) §1 and of row 2294's Ward identity paragraph (moving wall at t = h = 2, unrooted wall frames w_x, common right frame integrating to one). The electric action in that frame is (1/2)(|1-b|^2 + |w_z - b w_y|^2). w_z = (T_{0,z} T_{1,z})^{-1}; d(w_x, w_o) = arccos Re(w_x w_o^{-1}) is the half-trace angle of the gauge-invariant loop that goes down column x and up column o along flat walls, invariant under the residual wall rotations w -> k_2 w k_0^{-1}, under the common right rotation (rooting) and under inversion (basing at the other wall). So the rooted and unrooted laws give the same probability to the event, and the deterministic inclusion {d > eta} subset of {some |a_i.(w_x - w_o)| > sin(eta/2)} can be evaluated in the unrooted law (1). For |phi| <= pi, d(exp phi_x, 1) = |phi_x| in the rooted tangent coordinates, which is the chart variable of row 2294 §5.2. PROVED.

Scope note: the walls are the zero-angle (theta = 0) walls. That is the law in which row 2294 takes Var J and E[J^2; E] (row 2294 §5.1), so no source-dependent law is needed.

### C4. Normalizers (4). HOLDS.

N_0(A) = H(A)^2 because |p_z - A p_y|^2 splits into the v and u parts. E_0 prod_e B_e = Z_0^{-1} integral W(A) prod_e K_0 B_e dA dp = Z_0^{-1} integral W(A) prod_e K_g dA dp = Z_g/Z_0; all integrands are positive and bounded, so no exchange-of-limits issue arises. The three ratios in (4) are consistent. PROVED. (The M_g(w) paragraph is consistent but not load-bearing: K_g is invariant under the simultaneous left rotation p -> kp, q -> kq, which removes v.)

### C5. §4, the tail. HOLDS.

(8): log B_e = -4 log cosh s + beta tanh s DeltaF - beta(1 - sech s) p.q with |DeltaF| <= 2 (|F| <= 1) and |p.q| <= 2 (|p| = |q| = sqrt 2). With log cosh s <= s^2/2, |s - tanh s| <= s^2/2 and 0 <= 1 - sech s <= s^2/2 (from tanh u <= u, tanh^2 u <= tanh u <= u, sech u tanh u <= u on u >= 0): log B_e >= beta s DeltaF - 2 s^2 - beta s^2 - beta s^2. PROVED.

(9): exponentiate, multiply over bonds, take E_0, use E_0 prod B_e = Z_g/Z_0 <= 1. PROVED.

(10): sum_e (grad_e f)(grad_e F) = <f, L F> = <L f, F> = F_x - F_o and sum_e (grad_e f)^2 = f_x - f_o = R, for L f = delta_x - delta_o. With g = t f/beta the bound is (2 beta + 2) R t^2/beta^2 for all real t. PROVED.

R <= 4: R = V^{-1} sum_{k != 0} |e^{ik(x-o)} - 1|^2 / lambda(k) <= 4 V^{-1} sum_{k != 0} 1/lambda(k). Shell j = max|k_i| (centred representatives): count <= (2j+1)^3 - (2j-1)^3 = 24 j^2 + 2 <= 32 j^2 (j >= 1; the Nyquist shell has fewer points); lambda >= 4 sin^2(pi j/n) >= 16 j^2/n^2 (sin y >= 2y/pi on [0, pi/2]); sum over 1 <= j <= floor(n/2) gives V^{-1} 2 n^2 floor(n/2) <= 1. PROVED (integer parts kernel-checked, section 3; G4 shows the true value is about 0.25 and max R about 0.47).

(11): Chernoff at t_* = beta^2 b/(4(beta+1)R) gives exp(-beta^2 b^2/(8(beta+1)R)) per signed component; d > eta gives chord 2 sin(d/2) > 2 sin(eta/2), hence one of four orthonormal components of w_x - w_o exceeds b = sin(eta/2) in absolute value; 4 directions x 2 signs = 8. For beta >= 1: beta^2/(beta+1) >= beta/2 (cleared: 64 beta^2 - 32 beta(beta+1) = 32 beta(beta-1) >= 0), R <= 4 and sin(eta/2) >= eta/pi on [0, pi], so the exponent is >= beta eta^2/(64 pi^2). At eta = 24 pi beta^{-1/4}: 576/64 = 9, so 8 e^{-9 sqrt beta}. For eta > pi (that is, beta < 24^4 = 331776) the event is empty. PROVED. So L = 24 pi, C = 8, epsilon = 3, beta_0 = 1 meet P(d > L beta^{-1/4}) <= C exp(-(6 + epsilon) sqrt beta); the bound is vacuous (empty event) for 1 <= beta < 331776.

Non-load-bearing items, checked: the refinement to [1 + O_L(beta^{-1/4})] R t^2/beta holds by the same expansion (|s - tanh s| <= |s|^3/3, |I_e| <= sqrt R); the §5 Gaussian computation (a~ = a - grad phi/2, variance 2R/beta per tangent component, log moment R t^2/beta) is correct. So (10) is a factor 2 above the Gaussian value; this costs only constants.

### C6. §5 and scope. HOLDS.

n = ceil(e^{sqrt beta}) <= e^{sqrt beta} + 1 <= 2 e^{sqrt beta}, so V <= 8 e^{3 sqrt beta}. Union over the V - 1 sites x != o: P(E^c) <= 8 V e^{-9 sqrt beta}; beta^2 V P(E^c) <= 8 V^2 beta^2 e^{-9 sqrt beta} <= 512 beta^2 e^{-3 sqrt beta}. Row 2294 §5.1 (read; its proof is: Var J - E[J^2; E] = E[J^2; E^c] when E[J] = E[J; E] = 0, and |J| <= 6 beta h V) needs 36 beta^2 h^3 V P(E^c) -> 0; at h = 2 this is <= 147456 beta^2 e^{-3 sqrt beta} -> 0. E is invariant under the colour reversal of [W] §1 (a global colour rotation, i.e. conjugation of every link), because d is bi-invariant. PROVED.

Which uses need only h = 2: every statement of the note is for the height-two slab. Identity (2) needs the column product w_z = v_z^{-1} u_z of exactly two independent Haar links, so that F is a quadratic form in the site variables. The note gives nothing for height 128. Row 2294's target compares sigma_2 and sigma_128 (its §0 and §3). The wall chart for the D = 128 slab therefore remains open. The tail pays row 2294 §5.1 only on the d = 2 side.

Dependence on n: the single-site tail (11) holds for every n >= 3, uniformly in n and in x, o. n = ceil(e^{sqrt beta}) enters only through V <= 8 e^{3 sqrt beta} in (12). More generally, for V <= C e^{3 lambda sqrt beta}, a radius L beta^{-1/4} with L^2/(64 pi^2) > 6 lambda gives beta^2 V P(E^c) -> 0. n >= 3 is used to avoid double edges in the slice decomposition; n_beta >= 3 for beta >= 1.

## 3. Lean kernel record

File `cmtek-checkwalltail-opus/WallTail.lean` (sha256 739577a11431b07c673a29996f0c1ff16448acaccb9ec4b1c01746cb91eaa339), run on the Mac mini in "/Volumes/SANDISK SSD/lean-replay/r2308" with `~/.elan/bin/lean -j1 -M 4000 WallTail.lean`, Lean (version 4.36.0, arm64-apple-darwin24.6.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release); memory free 66% before the run; exit 0; no sorry, no native_decide. The kernel checked:

- eta_const: 24 * 24 = 9 * 64 (Nat, decide).
- tail_const: 8 * 4 * 2 = 64 (Nat, decide).
- tail_poly: for every integer b >= 1, 32 b (b+1) <= 64 b b. (The use in (11) is for real beta >= 1; that real step, 32 beta(beta-1) >= 0, is a hand step. The kernel checked the integer form only.)
- global_const: 8 * (8 * 8) = 512 (Nat, decide).
- consumer_const: 36 * 2^3 * 512 = 147456 (Nat, decide).
- shell_id: for every integer j, (2j+1)^3 - (2j-1)^3 = 24 j^2 + 2 (grind).
- shell_le: for every integer j >= 1, 24 j^2 + 2 <= 32 j^2.
- shell_sum: for every natural n, 2 (n n) (n / 2) <= n n n (floor division).

`#print axioms` output, verbatim (file WallTail.lean.out):
```
'eta_const' does not depend on any axioms
'tail_const' does not depend on any axioms
'tail_poly' depends on axioms: [propext, Quot.sound]
'global_const' does not depend on any axioms
'consumer_const' does not depend on any axioms
'shell_id' depends on axioms: [propext, Classical.choice, Quot.sound]
'shell_le' depends on axioms: [propext, Quot.sound]
'shell_sum' depends on axioms: [propext]
```
The real-analysis inequalities (sin y >= 2y/pi, log cosh s <= s^2/2 and the other two, sin^2 lower bound on lambda) are hand steps, not kernel-checked.

## 4. Minor remarks on the text (no correction to any result)

- §4 states the three elementary inequalities by "integrating tanh u <= u, sech u tanh u <= u, tanh^2 u <= u"; the last needs tanh^2 u <= tanh u <= u, which holds. Fine as written.
- §3's sentence "Haar invariance and inversion make P a self-adjoint projection" is correct; the needed facts are U(k)* = U(k^{-1}) and invariance of Haar under inversion and translation.
- (11) is vacuous for 1 <= beta < 24^4; the statement remains true there, since the event is empty.
- R <= 4 is loose; the true supremum over n, x is about 0.5 (G4). Using it would improve the constants only.
- The (2 beta + 2) in (10) is a factor 2 above the Gaussian value R t^2/beta; harmless.

## 5. Scope of what is proved

PROVED (checked line by line by Claude Opus 5.5 in this row; the author is Codex gpt-6.2-astra max): for the compact SU(2) Wilson slab of height two with identity walls (zero source angle), action beta sum_p (1 - Re U_p), Haar probability, periodic spatial torus of any side n >= 3, every beta >= 1, every 0 <= eta <= pi and all sites x, o:
P_beta{d(w_x, w_o) > eta} <= 8 exp[-beta eta^2/(64 pi^2)],
with d the bi-invariant angle on SU(2) (arccos of the half trace, range [0, pi]). Consequently L = 24 pi, C = 8, epsilon = 3, beta_0 = 1. At n = ceil(e^{sqrt beta}), the global chart complement satisfies P(E^c) <= 8 V e^{-9 sqrt beta} and beta^2 V P(E^c) <= 512 beta^2 e^{-3 sqrt beta}. This pays row 2294 §5.1 at h = 2. Not covered: any height other than two (in particular D = 128), nonzero source angle, U(1) or other groups.

RESULT: All six steps C1-C6 HOLD. I re-derived each one and found no correction to any equation or constant. The height-two sub-Gaussian wall tail P{d(w_x,w_o) > eta} <= 8 exp[-beta eta^2/(64 pi^2)] is PROVED for every n >= 3, beta >= 1 and 0 <= eta <= pi, and (12) pays row 2294 §5.1 with factor 36 beta^2 h^3 V at h = 2. The Lean kernel checked eight integer or natural-number statements: the constants and the shell-count and shell-sum algebra. The real-analysis inequalities are hand steps. The floating-point guides G1-G5 found no falsifier; G5 is weak. Nothing failed. The tail does not cover the D = 128 slab, so the wall chart at height 128 stays open. The first unproved step downstream at height two is the background-adapted soft-current covariance estimate.
