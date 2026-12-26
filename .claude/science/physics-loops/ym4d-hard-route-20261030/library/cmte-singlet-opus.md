# FINISH row 2209 — committee bake-off probe: signed singlet transmission across two adjoining cells

Status: done 2026-12-05.

Author: Claude Opus 5.5 (laptop subagent), 2026-12-05. Record read at ~/ym4d-lead/clone (read only).
Sources read in full: library/gap-newmech-check-opus.md (row 2099), library/gap-newmech-astra62.md lines 6-72 (row 2096, tests and hand certificates), library/cmte-contraction-opus.md lines 1-100 (row 2206, cubic defect conventions).

## 0. Frozen specification (written before any weight was evaluated)

Lattice and action. Periodic Z_L^4, L >= 4, SU(2) links with Haar probability, plaquette factor f_s(U) = exp[s Re tr U/2] = exp[(s/2) chi_{1/2}(U)].
Character expansion: f_s(U) = c_0(s) sum_j d_j a_j(s) chi_j(U), d_j = 2j+1, c_0 = 2 I_1(s)/s, a_j(s) = I_{2j+1}(s)/I_1(s), a_0 = 1. Below t = a_{1/2} = I_2/I_1. (Same multipliers r_k = a_{k/2} as rows 2096/2099 at s = 4/5.)

Orientation. chi_j(U^{-1}) = chi_j(U) for SU(2) (characters are real). So no weight below depends on plaquette or circle orientation. Orientation is fixed anyway: every face is oriented by the outward normal of the cell it bounds first in the order C1, C2, C3.

Cells (geometry G). In the hyperplane x4 = 0 take the unit 3-cubes C_i = [i-1, i] x [0,1] x [0,1] x {0}, i = 1, 2, 3.
- Source face a = {0} x [0,1]^2 (plane 23). Wall f_1 = {1} x [0,1]^2 (first junction face). Wall f_2 = {2} x [0,1]^2. End faces b_k = {k} x [0,1]^2.
- Tube of C_i: its four faces parallel to e1.
- "Propagation between two opposite faces": a neutral surface enters C_i through one wall and leaves through the opposite wall along the tube, with the wall between cells at spin 0.
- "Three-face junction": each of the four links of a wall f_i (i = 1, 2) lies in exactly three faces of the complex: one tube face of C_i, the wall f_i, one tube face of C_{i+1}. The extra invariant tensor is the invariant in j (x) w (x) j' with wall spin w > 0.
- Boundary spin labels: tube spins j_i, wall spins w_i, all half-integers >= 0, all representations kept (tail bounded below). Multiplicity of each junction channel: N(j, w, j') = dim Inv(V_j (x) V_w (x) V_j') in {0, 1}.
- Contraction with the outside: exterior distribution (E0) = isolated complex: every plaquette of the 4D torus outside the cell complex has s = 0 (Haar exterior). The second junction sees (E1) = the Wilson-weighted law of the tube spin produced by the first cell and first junction (the chain measure itself).
- Insertions: P_p = Re tr U_p/2 = chi_{1/2}(U_p)/2. Signal: c_k(s) = <P_a ; P_{b_k}> (connected) in the isolated chain of k cells.

s interval: S = [0, 4/5] (4/5 is the coupling of rows 2096/2099). Evaluation points s in {1/5, 2/5, 3/5, 4/5}; guide points 6/5, 2, 12/5.

Candidate gains (frozen):
- (G1) Signed saving at a junction: summing the wall spin with signs gives a junction factor at most gamma = 1/2 of the sum of moduli of its channel terms.
- (G2) Damping by the junction itself: the summed junction kernel K(j, j') = sum_w N(j,w,j') d_w a_w is at most the tube-only (w = 0) term, i.e. the Wilson wall does not amplify the neutral tube (candidate gain 1).
- (G3) Per-junction transmission: theta_1 = c_2/c_1 <= 1/15 and theta_2 = c_3/c_2 <= 1/15 on S. 1/15 = (3 further cells through an exit face in 4D) x (5 exit faces) is a GUESSED entropy threshold, frozen here only as a test number.
- (G4) Singlet price of row 2096 test 2: conditional probability of wall spin 0 given tube spins (1/2, 1/2) at most 1/4.

Files (scratch folder cmte-singlet-opus/): chain.py (exact rational interval spin sums), table.py + table_out.txt, chain_out.txt, quat.py + quat_out.txt (second derivation), mc.py + mc_out.txt (Monte Carlo, guide only), hsource.py + hsource_out.txt (commutator source), R2209Theta.lean + lean_out.txt.

## 1. Exact reduction of the isolated cell chain

**PROVED.** Let Z_k be the integral of the k-cell complex of section 0 (cells C_1..C_k, 4k tube faces, end faces a, b_k, walls f_1..f_{k-1}; every other plaquette at s = 0). Then

  Z_k / c_0^{5k+1} = sum_{j_1..j_k} e_a(j_1) prod_{i=1}^k a_{j_i}^4 prod_{i=1}^{k-1} K(j_i, j_{i+1}) e_b(j_k),
  K(j, j') = sum_w N(j, w, j') d_w a_w,   e(j) = d_j a_j,

and an insertion P = chi_{1/2}/2 on an end face replaces e(j) by (d_{j-1/2} a_{j-1/2} + d_{j+1/2} a_{j+1/2})/2 (first term absent at j = 0); on a wall it replaces d_w a_w in K the same way.

Proof. (i) A link that lies in exactly two weighted faces is integrated by int chi_i(Ax) chi_j(x^{-1}B) dx = delta_ij chi_i(AB)/d_i. Each longitudinal (e1) link of C_i lies in exactly two tube faces of C_i. Merging the four tube faces along three of their four longitudinal links gives one face with coefficient c_0^4 d_j^4 a_j^4 / d_j^3 and boundary word W_{i-1} l W_i^{-1} l^{-1}, where W_{i-1}, W_i are the two square-circle holonomies based at the ends of the last longitudinal link l. (ii) int chi_j(A l B l^{-1}) dl = chi_j(A) chi_j(B)/d_j. So the tube is c_0^4 sum_j a_j^4 chi_j(W_{i-1}) chi_j(W_i), a class function of each circle holonomy. (iii) Every link of the circle at x1 = i lies in three faces: a tube face of C_i, the wall f_i, a tube face of C_{i+1}. After (i)-(ii) all three depend on these four links only through W_i. Three Haar links can be absorbed by translation, so W_i is Haar distributed and int chi_j chi_w chi_j' dW = N(j, w, j'), which is 0 or 1 for SU(2). (iv) The end circles carry two sheets: int d_j a_j chi_j(W) chi_j'(W) dW = d_j a_j delta_jj'. Orientation does not enter, because chi_j(U^{-1}) = chi_j(U).
Check: k = 1 gives sum_j d_j^2 a_j^6, the known cube value.

**PROVED (Gram form).** K(j, j') = int chi_j(W) chi_j'(W) f_s(W)/c_0 dW. Characters are linearly independent and f_s > 0, so K is positive definite. With A = diag(a_j), B = A^2 K A^2 is positive definite and trace class (sum_j a_j^4 K(j,j) <= kappa sum_j a_j^4 < infinity, kappa below). In this notation Z_k(x, y) = x^T B^{k-1} y with x = e_a a^2, y = e_b a^2 (componentwise).

**CHECKED (Monte Carlo, guide only; different data path).** Metropolis on the actual 20 links and 11 plaquettes of C_1 u C_2 (4000 chains x 3000 sweeps, unit quaternions, mc.py): s = 2: <P_a> = 0.44290 +- 0.00028 (formula 0.44305), <P_f1> = 0.45194 +- 0.00026 (formula 0.45232; one free plaquette t = 0.43313). s = 4/5: <P_a> = 0.19540 +- 0.00040 (formula 0.19513), <P_f1> = 0.19580 +- 0.00037 (formula 0.19539). Agreement within 1.5 sigma; the wall shift 0.019 at s = 2 is resolved at about 70 sigma.

## 2. Decisions on the frozen gains at the junction

**PROVED (G1 refuted, every s >= 0).** Every channel term of the junction sum, N(j,w,j') d_w a_w, is >= 0 (a_w = I_{2w+1}/I_1 > 0 for s > 0). So the signed junction sum equals the sum of moduli. The ratio is 1, not <= 1/2. More generally, every configuration weight in Z_k is a product of nonnegative factors. Summing the neutral junction before taking moduli saves nothing at a circle junction.

**PROVED (G2 refuted, every s > 0).** The tube-only term is delta_jj' (w = 0). For j >= 1/2, K(j,j) = sum over integer w in [0, 2j] of d_w a_w >= 1 + 3a_1 > 1. The Wilson wall amplifies the diagonal. It also opens the off-diagonal channels: K(j, j') >= d_{|j-j'|} a_{|j-j'|} > 0 for every j != j' (w = |j-j'| is always admissible), which the bare tube does not have.

**PROVED (G4 refuted, every s >= 0, in geometry G).** Given all tube spins, the wall spins are independent with law proportional to N(j,w,j') d_w a_w. Given (j_i, j_{i+1}) = (1/2, 1/2): P(w = 0) = 1/(1 + 3 a_1(s)) > 1/4, because a_1 = I_3/I_1 < 1. Values (CHECKED, exact rational intervals, chain_out.txt): 0.99504 (s=1/5), 0.98058 (2/5), 0.95784 (3/5), 0.928565 (4/5), 0.85821 (6/5), 0.71366 (2), 0.65256 (12/5).

**Event and geometry check before transfer (CITED and read).** Row 2096 test 2 (library/gap-newmech-astra62.md line 22; certificate lines 63-69; checked by row 2099 section 6, library/gap-newmech-check-opus.md line 55-59) is a different event: electric labels on spatial edges of the elementary box X_1 x [0,1] at s = 4/5. In temporal gauge the label of a spatial edge is the spin of the temporal plaquette over it. So its shared edge e is also a three-face junction (faces U, V and the temporal plaquette over e), with the six rim temporal plaquettes at spin 1/2 and the spatial squares integrated (density w(U)w(V)w^{*4}(UV)). Its complex is not the cell chain. Both singlet fractions have the same leading form 1/(1 + 3a_1): there, q_B = C^2/(C^2 + r_2(2D-C)^2/3) with C ~ 2t^2, D ~ 4t^2. Values at s = 4/5: 0.933115 there (CITED, row 2096 line 37), 0.928565 here. The conclusion "singlet fraction > 1/4" transfers; the number does not. My all-s statement is for geometry G only. I did not check row 2096's event at other s.

## 3. The signed coefficient and its second derivation

Definitions. c_k(s) = <P_a ; P_{b_k}> in the isolated k-cell chain. theta_1 = c_2/c_1 (first junction), theta_2 = c_3/c_2 (second junction, under the Wilson-weighted state produced by the first cell and first junction: the chain measure itself).

**PROVED (sign).** c_k >= 0 for every k and s. Proof: with u = e_a^{ins} a^2, v = e_a a^2, c_k = Z(u,u)/Z(v,v) - Z(u,v)^2/Z(v,v)^2 for the positive semidefinite form Z(x,y) = x^T B^{k-1} y (both end faces carry the same insertion and the chain is reflection symmetric), and Cauchy-Schwarz gives c_k >= 0.

**CHECKED (exact rational interval arithmetic, chain.py/table.py; Bessel series with geometric tail bounds, outward rounding at 2^-300, spins n = 2j <= 16 with the omitted spin tail bounded rigorously, interval widths <= 1e-43; not Lean).**

| s | t = a_{1/2} | c_1 | c_2 | c_3 | theta_1 | theta_2 | theta_1/t^4 | theta_2/theta_1 - 1 |
|---|---|---|---|---|---|---|---|---|
| 1/5 | 0.0499169 | 1.53672e-6 | 9.49326e-12 | 5.86458e-17 | 6.17763e-6 | 6.17763e-6 | 0.995021 | -4.7e-18 |
| 2/5 | 0.0993399 | 2.33978e-5 | 2.23378e-9 | 2.13257e-13 | 9.54694e-5 | 9.54694e-5 | 0.980322 | -7.0e-14 |
| 3/5 | 0.147799 | 1.09166e-4 | 4.98302e-8 | 2.27456e-11 | 4.56461e-4 | 4.56461e-4 | 0.956561 | -1.7e-11 |
| 4/5 | 0.194871 | 3.08372e-4 | 4.11200e-7 | 5.48317e-10 | 1.333455e-3 | 1.333455e-3 | 0.924670 | -7.7e-10 |
| 6/5 (guide) | 0.283478 | 1.14524e-3 | 6.21748e-6 | 3.37546e-8 | 5.42898e-3 | 5.42898e-3 | 0.840697 | -1.2e-7 |
| 2 (guide) | 0.433127 | 3.56921e-3 | 7.82100e-5 | 1.71373e-6 | 2.19124e-2 | 2.19119e-2 | 0.622627 | -2.5e-5 |
| 12/5 (guide) | 0.493513 | 4.22632e-3 | 1.27594e-4 | 3.85173e-6 | 3.01903e-2 | 3.01873e-2 | 0.508949 | -9.9e-5 |

Transfer spectrum (floats, guide): s = 4/5: lambda_0 = 1.000219, lambda_1 = 1.33375e-3, lambda_1/lambda_0 = 1.333455e-3 = theta_1 to 10 digits. s = 2: lambda_1/lambda_0 = 2.19119e-2.

**ARGUED (where the only sign sits).** Second-order perturbation of B in the basis j = 0, 1/2: B(0,0) = 1, B(1/2,1/2) = t^4(1 + 3a_1), B(0,1/2) = 2t^3 (wall at spin 1/2, one tube empty: the wall closes cell C_i into a cube). So
  theta = lambda_1/lambda_0 = t^4 [1 + 3a_1 - 4t^2 + O(s^4)],  and 3a_1 = 2t^2 + O(s^4),  so theta = t^4 [1 - 2t^2 + O(s^4)].
The table confirms this: t^4(1 + 3a_1) - 4t^6 = 1.33398e-3 against theta = 1.33345e-3 at s = 4/5. The spin-1 wall channel (the extra invariant tensor) adds +3a_1. The reabsorption channel (wall at spin 1/2 closing a cube) enters with a minus sign through level repulsion, i.e. through the connected subtraction. This is the only signed effect. Net per-junction saving below the bare tube price t^4: factor 0.9247 at s = 4/5, 0.62 at s = 2. If the -4t^2 term were taken in modulus, the factor would be (1 + 3a_1 + 4t^2) ~ 1.23 at s = 4/5; the signed/moduli ratio is ~0.75 at that order (ARGUED, leading order only).

**CHECKED, second derivation over unit quaternions (quat.py).** No characters: U = cos th + sin th n.sigma, Haar class density (2/pi) sin^2 th, Re tr U/2 = cos th, weight exp(s cos th). E[cos^k] from the power series of exp and the Wallis integrals (1/pi) int sin^2 cos^{2r} = (2r-1)!!/((2r)!!(2r+2)), with a geometric tail bound. Scalar matrix elements: the junction element K(1/2,1/2) = E[chi_{1/2}^2] = 4E[cos^2], and t = E[cos]. At all seven s the rational intervals of the two routes overlap (script asserts it). s = 4/5: K(1/2,1/2) = 1.076930863603 by both routes; t = 0.1948712757598 by both routes. This checks the Bessel/character inputs that every entry of B uses. It does not re-derive the sewing of section 1; the Monte Carlo of section 1 is the (guide-level) independent check of that.

## 4. Composition with the second junction; bound on the coupling interval

**CHECKED.** theta_2 = theta_1 (1 - 7.7e-10) at s = 4/5 (table). The second junction, seen from the Wilson-weighted state reached through the first, transmits the same factor. Summing the neutral junction gives no extra saving at the next junction: the saving is the fixed factor (1 - 2t^2 + ...) per junction, not a compounding one. theta_2 < theta_1 at every tested s, by at most 1e-4 relative.

**PROVED (spectral composition bound, every k, every s >= 0).** Let lambda_0 >= lambda_1 >= ... be the eigenvalues of B with orthonormal eigenvectors phi_n. By Lagrange's identity,
  c_k = (1/2) sum_{n,m} lambda_n^{k-1} lambda_m^{k-1} (u_n v_m - u_m v_n)^2 / (sum_n lambda_n^{k-1} v_n^2)^2
     <= (lambda_1/lambda_0)^{k-1} (|u|^2 |v|^2 - <u,v>^2) / <v, phi_0>^4,
since only n != m contributes and then lambda_n lambda_m <= lambda_0 lambda_1. So the per-junction transmission is at most lambda_1/lambda_0, with an end constant C_end(s) = (|u|^2|v|^2 - <u,v>^2)/<v,phi_0>^4.

**PROVED (rate on the whole interval S = [0, 4/5]; exact inequality checked by the Lean kernel).**
  lambda_1/lambda_0 <= theta_bar(s) := e^s sum_{n>=1} a_n(s)^4 <= 0.00676 < 1/100  for all s in [0, 4/5]  (sum over spins n/2, n >= 1).
Proof. lambda_0 >= B(0,0) = 1 (Rayleigh quotient at e_0). Courant-Fischer with the test vector e_0: lambda_1 <= lambda_max(PBP) <= tr(PBP), P the projection onto spins >= 1/2, PBP >= 0. tr(PBP) = sum_{n>=1} a_n^4 K(n,n). K(n,n) <= sum_w d_w^2 a_w = f_s(1)/c_0 = s e^s/(2 I_1(s)) =: kappa <= e^s, since 2I_1(s) >= s. Next, I_m(s) <= (s/2)^m e^{s^2/4}/m! and I_1 >= s/2 give a_n(s) <= (s/2)^n e^{s^2/4}/(n+1)!, increasing in s. So the value at s = 4/5 bounds the interval. At s = 4/5: e^{4/25} <= sum_{k<6} x^k/k! + 2x^6/6! <= 1.1736 (Lagrange remainder, e^x <= 1/(1-x) < 2), e^{4/5} <= 1.1736^5, the terms n = 1, 2, 3 are summed exactly and the tail n >= 4 is at most twice the n = 4 term (successive ratio ((2/5)/(n+2))^4 <= 1/2). The resulting rational is 0.0067599 < 1/100.
Lean (R2209Theta.lean, sha256 b8aa4ae48bf2f26ed0befee83ed4c0a7ba5586ab4942c2166ea0114fe81fc5fa, Lean 4.36.0 on the Mac mini, ~/lean-replay/r2209, `lean -j1 -M 4000`, plain `decide`, core only). Output verbatim:
  'expUp_le_E1' does not depend on any axioms
  'theta_bound' does not depend on any axioms
  'tail_ratio' does not depend on any axioms
The analytic steps (Courant-Fischer, the Bessel majorant, the Taylor remainder) are hand steps, not in Lean.

**Decision on G3.** theta_1, theta_2 <= 1/15 at the four frozen points: CHECKED (exact rational intervals, ~1.33e-3 at s = 4/5). The asymptotic rate lambda_1/lambda_0 <= 1/100 on all of S: PROVED as above. G3 holds in the isolated chain. The margin comes from the tube area (t^4), not from the junction.

**Spin tail and number of junctions (PROVED form, chain.py tail_bound).** All weights are positive, so truncation to spins j <= J only lowers each sum. The omitted part of any of Z, Z_a, Z_b, Z_ab for k cells is at most k kappa^{k-1} V^{k-1} V_{>J}, with v(j) = max(1, d_j a_{j-1/2})^2 a_j^4, V = sum_j v(j), V_{>J} = sum_{j>J} v(j). At J = 8 and s = 4/5 it is below 3e-89 for k <= 3. It grows like (kappa V)^k ~ 2.06^k, so the same truncation is valid for up to about 250 junctions at s = 4/5.

## 5. Commutator diagnostic

**PROVED.** For unit quaternions p, q: Re(p q p^{-1} q^{-1}) = 1 - 2|p_v x q_v|^2. (Write pq = A + X, qp = A - X with X = p_v x q_v orthogonal to A; Re(pq (qp)^-) = |A|^2 - |X|^2 and |A|^2 + |X|^2 = 1.) So h(P,Q) = 2|p_v x q_v|^2 >= 0. Take P = face a (plane 23) and Q = the plaquette of the complementary plane 14, both based at the origin. Q contains one chain link and three outside links; U_4(0) lies in no other weighted plaquette, so Q is independent of the chain, with density f_s/c_0 if its own factor is on. Isotropy (E sin^2 of the axis angle = 2/3) gives E_Q h = (1 - a_1)(3 - chi_1(P))/4, and for an isolated pair E[h] = (3/4)(1 - a_1)^2 (CHECKED both ways in quat.py: 0.712028 at s = 4/5).
**CHECKED (hsource.py, exact rational, tail factor crude).** <h ; P_{b_k}> = -(1 - a_1)/4 <chi_1(P_a) ; P_{b_k}> is negative at s = 2/5, 4/5, 2 for k = 1, 2, 3 (s = 4/5: -6.0098e-5, -8.0138e-8, -1.0686e-10). Its junction ratios equal theta (1.33345e-3 at 4/5). The sign comes from the -chi_1 component of h, not from the commutator being nonzero. Returning to zero source leaves the Wilson measure, hence Phi_q, unchanged (PROVED, trivial).

## 6. Price in a connected-boundary expansion of Phi_q

Plaquette-mean form. With Haar probability, log Z_L(0) = 0 and d/ds log Z_L = 6L^4 <P>_L (hypercubic symmetry of the symmetric torus). So Phi_q(N) = int_0^s 6(qN)^4 [<P>_N - <P>_{qN}](sigma) d sigma. CITED: row 2206 (library/cmte-contraction-opus.md lines 56, 61, 91): the consumer needs d_q = Phi_q/q^4 <= 1/1600 (or Phi_q(n_0 L^K) <= (q-1)/81).

**PROVED (exact ring model: one periodic collar of cross-section one plaquette, isolated).** Close the chain into a ring of N cells along a periodic direction, all other plaquettes at s = 0. Section 1 gives Z_ring(N) = c_0^{5N} tr B^N = c_0^{5N} sum_n lambda_n^N. Define Phi^ring_q(N) = q log Z_ring(N) - log Z_ring(qN). The terms 5N log c_0 and N log lambda_0 cancel exactly (volume cancellation of the bulk), and with y_n = lambda_n/lambda_0:
  Phi^ring_q(N) = q log(1 + sum_{n>=1} y_n^N) - log(1 + sum_{n>=1} y_n^{qN}),   0 <= Phi^ring_q(N) <= q theta_bar(s)^N.
(Upper: sum_{n>=1} y_n^N <= (sum_{n>=1} lambda_n)^N and sum_{n>=1} lambda_n = tr B - lambda_0 <= tr B - 1 = tr(PBP) <= theta_bar. Lower: sum y^{qN} <= (sum y^N)^q and (1+x)^q >= 1 + x^q.) In plaquette-mean form the cost multiplies the face count 5qN (the analogue of 6(qN)^4). So on S, Phi^ring_q(N) <= q (1/100)^N.

**How the cell count enters (ARGUED for the 4D torus, by the same bookkeeping).** In a convergent polymer (Mayer) expansion of log Z_L in rho_p = f_s(U_p)/c_0 - 1, a cluster whose lift has extent < N in every direction has the same weight on T_N, T_qN and Z^4. These terms cancel exactly between q^4 log Z_N and log Z_qN. What remains is carried by clusters that wrap or reach extent >= N, so each crosses at least N cells in a row. The cheapest family is the wrapping tube; its per-cell price is exactly the chain transfer above (theta ~ t^4(1 - 2t^2)). The number of noncontractible straight cell lines is 12 N^3 per small torus, so Phi_q ~ 12 q^4 N^3 theta_eff^N - (the same with qN). The full volume factor (qN)^4 does not cancel: the bulk cancels, the residual scales as q^4 N^3. The q^4 divides out in d_q; N^3 theta_eff^N must be small. Here theta_eff = theta x mu, with mu the per-cell entropy of wrapping clusters (bulges, branchings, other cross-sections). At s = 4/5, theta = 1.33e-3, so the isolated price leaves room for mu up to about 750 per cell. I did not bound mu.

**What would promote the bound.**
- Coupling interval: done for the ring and for the chain rate (theta_bar is a monotone majorant, checked at s = 4/5 in Lean). For the finite-k ratios theta_1, theta_2 one also needs an interval lower bound on <v, phi_0> in C_end; this is routine (phi_0 >= 0 and v_0 = 1) but not written.
- Two periodic collars (the full transverse tori of sides N and qN, all plaquettes on): three things fail to transfer. (a) Positivity: in 4D every link lies in 6 plaquettes, so with the exterior on, branch circles share links and channel weights become spin-network evaluations with 6j symbols, which can be negative (e.g. {1/2 1/2 0; 1/2 1/2 0} = -1/2, {1 1 0; 1 1 1} = -1/3; sympy wigner_6j). Theorem G1/G2 of section 2 does not apply there. (b) The trace bound tr(PBP) for the full collar transfer is extensive in the cross-section (about N^3 t^4 at leading order), so it gives no uniform rate; volume cancellation does not survive in that bound. (c) The needed input is sup over cross-sections T^3 of side >= N of lambda_1/lambda_0 (neutral sector, Wilson exterior) <= theta < 1 with N^3 theta^N small. That is decay through an arbitrary periodic cylinder.

**Missing dynamics (isolated).** A uniform spectral-ratio bound for the Wilson transfer across an arbitrary periodic cylinder (equivalently, a convergent expansion with transverse entropy and 6-face junction links on S). Nothing in this note supplies it. The isolated chain contains no transverse entropy and no 6j signs, so its success says nothing about that input.

## 7. Answer to the title question

No. At a three-face (circle) junction every channel weight is nonnegative, so summing the neutral junction before moduli saves nothing (G1), and the wall itself amplifies the tube diagonal by 1 + 3a_1 (G2). The singlet (pass-through) channel keeps probability 1/(1 + 3a_1) > 1/4 for every s (G4). The only sign is the connected subtraction (level repulsion through the cube-closing channel). It lowers the per-junction transmission below the bare tube price t^4 by the factor 1 - 2t^2 + O(s^4): 0.925 at s = 4/5. The second junction repeats the same factor to 8e-10. The isolated per-junction rate is small (<= 1/100 on [0, 4/5], PROVED) only because of the tube area t^4. Signs that could give a real saving appear only where branch circles share links (6j recoupling), which is the 4D exterior that is not treated.

RESULT: PROVED: exact sewing formula for the isolated cell chain; junction kernel is a positive-definite Gram matrix, so at circle junctions signed = moduli (G1 refuted), the Wilson wall amplifies (G2 refuted), and the singlet pass-through fraction 1/(1+3a_1) > 1/4 for all s (G4 refuted in geometry G); c_k >= 0 and c_k <= C_end (lambda_1/lambda_0)^{k-1}; lambda_1/lambda_0 <= e^s sum a_n^4 < 1/100 on s in [0,4/5] (rational inequality Lean-checked, no axioms); exact ring-collar defect 0 <= Phi^ring_q <= q theta_bar^N with exact bulk cancellation. CHECKED (exact rational intervals): signed coefficients c_1, c_2, c_3 and theta_1 = 1.333455e-3, theta_2 = theta_1(1 - 7.7e-10) at s = 4/5; the junction element 1+3a_1 by a quaternion/Wallis derivation; Monte Carlo agreement (guide). FAILED/NOT DONE: no saving from summing a neutral junction (the only sign is level repulsion, factor 1 - 2t^2 ~ 0.925 at s = 4/5, not compounding); no bound with the 4D Wilson exterior. First unproved step: a uniform bound on lambda_1/lambda_0 of the Wilson transfer across an arbitrary periodic cylinder (transverse entropy plus 6-face junction links with signed 6j weights), i.e. the decay-through-a-cylinder input, which is the missing dynamics.
