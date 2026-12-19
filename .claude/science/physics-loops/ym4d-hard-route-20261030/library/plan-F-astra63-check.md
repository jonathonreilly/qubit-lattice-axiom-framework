# Check 2505: independent check of plan-F-astra63.md (row 2504, question F)

Checker: Claude Opus 5.5 (Claude Code subagent), 2026-12-18.
Scope: the single independent check of INPUT = LANE/library/plan-F-astra63.md
against BRIEF = LANE/ym4d-plan-2498/F.txt, per ~/ym4d-lead/check-2505/BRIEF.txt.
LANE = ~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030.

Status: complete (sections 0-10 and the RESULT line).

## 0. Sources read (log)

- ~/ym4d-lead/check-2505/BRIEF.txt (this check's brief), read in full.
- LANE/ym4d-plan-2498/F.txt (BRIEF, 17 lines) and LANE/committee-Y/BRIEF-2504.txt (as sent, 39 lines), read in full.
- LANE/library/next-plan-astra63.md (PLAN, 510 lines), read in full.
- LANE/library/next-plan-astra63-check.md (check of PLAN, row 2499, 595 lines), read in full.
  Statements of the PLAN check usable by F (its Part 5.1): U1-U5, N1-N6; not usable: X1-X4 (X3: no Wilson bound at
  fixed noise is proved).
- LANE/library/plan-F-astra63.md (INPUT, 640 lines), read in full.
- LANE/ym4d-plan-F-2504/F.lean (SHA-256 72b076c9...618c, matches INPUT:615) and logs F2.log, F3.log, version3.log,
  memory3.log, status3.log, lean-toolchain, read in full. Not replayed (replay is not independent).
- BUILD (SHA-256 0632697f...846d, matches PLAN:46 and INPUT:14) read at: section 67 (8404-8430), sections 77-80
  (8896-9050, incl. (535)-(543), Theorems 209, 210, 212), section 256 (18208-18232), section 592 (34496-34524),
  (2983) (45674-45686), section 993 (52494-52510, (3459)).
- Clone tip at read time: 90039794f07a9567b3f1c72d47e3afc3896b6c24 (the INPUT commit is 6fb75b7de).
- No other verdict on INPUT was read before the verdict below was formed (FINISH row 2505 text not consulted).
- Re-read for line references after the first pass: INPUT:1-36, 186-640; CHECK:23-54, 159-163, 243-248, 273-283,
  323-362, 370-436, 515-572; BRIEF F.txt again. BUILD tags pinned: (540) 8994, (541) 9008, (542) 9032, (543) 9045,
  (2983) 45682, (3459) 52505.
- Pins at write-up: INPUT SHA-256 0e269943cdf10ffd18ff9f7269f716f99c33ee2a1e80e003188c0182273973ff, last changed in
  commit 6fb75b7de63015f03d20abf38f9ea84b0e1c0829; clone tip now 13427ff5f77fc5dcdb25bfb7e7119cdc089e35bb (INPUT
  unchanged since my first read).

Labels in this file. CHECKED = re-derived by me (Claude Opus 5.5, this check) unless another checker is named.
ARGUED = my argument, not a complete proof. GUESSED = expectation only. CITED = file and line given, not re-derived here.
Verdicts: HOLDS / FAILS / OPEN. Depth codes: L = every displayed step re-derived; K = key inequalities re-derived,
some margins or bookkeeping only read; C = cited input, not checked here.

## 1. Verdict

CHECKED, from the primary files in section 0, before reading any other verdict on INPUT.

- F is not proved, by INPUT or here. INPUT says so (INPUT:6, 535-545, 640).
- I found no proof error in the parts I re-derived (depth per claim in section 2).
- No counterexample to F is found or claimed. The example in INPUT section 10 is outside the Wilson class: a scope test.
- (45) is equivalent to F on the same class (INPUT:539 says so; both directions CHECKED in section 4). There is no
  reduction. (46) is a stronger, fixed-aspect sufficient condition. It is OPEN.
- The headline INPUT:6 ("a positive part of the full-row integral ... vanish[es]") has content only through (37), (38)
  and (40). With the zero projection the sentence is trivially true. INPUT itself says that the retained term is not
  shown small (INPUT:525, 533).
- First unproved step: (45), a bound in spatial density, at one fixed noise time a, on the retained collective cost
  R_{N,L,t}(a) after refinement.

## 2. Claim table

| id | INPUT lines | claim (short) | INPUT label | hypotheses | verdict | decisive calculation (mine) or first unsupported line | depth | permissible conclusion |
|---|---|---|---|---|---|---|---|---|
| T0 | 21-26 | D_B = 2 log M(B) - log M(2B) = -log A(0); -log A(a) = int_a^inf J, J >= 0 | CHECKED row 2499 | Haar probability; positive symmetric transfer kernel; same beta at B, 2B | HOLDS | four half-period kernels close Tr T^{2B}: A(0) = Tr T^{2B}/(Tr T^B)^2; heat-flow sign (CHECK:357-360) | L | exact identity (U3) |
| T1 | 6-10 | headline bullets | PROVED | as T18-T25 | HOLDS at the scope of T18-T25 | bullet 1 = (31), (35)-(38); bullet 2 = (39)-(43); bullet 3 = (47), section 9 | L | fixed aspect; no density bound |
| T2 | 32 | a small diagonal does not exclude a large eigenvalue | PROVED | none | HOLDS | m readings equal to one fair sign over sqrt(m): covariance = projection on constants | L | matrix example only |
| T3 | 34 | (A1) times volume at fixed noise is O(B^3 q^8 beta^{-2-1/512}) and fails | CHECKED | U3 | HOLDS (negative) | unbounded on the matched sequence (CHECK:419-420; X3) | L | failure of one method |
| T4 | 39-101, (1)-(6); (3) at 70 | transfer lemma: int_a^inf J_P <= 8 u^{1/2} M(B/4)^{4/3} + u^{-9/2} b_P | PROVED | P(tau,z) measurable orthogonal projection; M(B/4) finite | HOLDS | g = min(f,R), R = u^{-3}: tail term 8 R^{-1/6} M^{4/3} = 8 u^{1/2} M^{4/3}; grad v = Cov_nu(g,s), abs(P grad v)^2 <= q^8 norm(PCP) nu(g^2), int nu(g^2) dmu <= R gives u^{-3/2} R = u^{-9/2}; (4): sqrt P = sum c_i phi_i phi_i, abs(psi_i) <= 1/c_i, norm(psi_i)_{8/3} <= c_i^{-1/4}, sum c_i^{1/2} = M(B/4)/M(B)^{1/4}, so int f^{4/3} <= M(B/4)^{8/3}; (5): h <= 1, int sqrt(m') dmu <= 1, A >= e^{-D_B}; (6): integration by parts redone | L | usable at fixed L,t; M(B/4)^{4/3} is e^{O(L^3)}, so (3) alone gives nothing in density |
| T5 | 112-183, (7)-(11) | lattice extension of boundary data with R e <= c, inside energy <= C(R e + R^2 e^2) | PROVED | SU(2); 4D cube, 3D boundary | HOLDS at depth K | (8) reflection + Hausdorff-Young: norm(r)_4 <= C l N^{-1/4} norm(dA)_2 = C l^{1/4} norm(dA)_2 (N = l^3); (9) Morrey r r^{-3/4} = r^{1/4}; (10) Euler-Lagrange, abs(A)^2 = abs(1-V)^2 (1 - abs(1-V)^2/4), absorption; (11) transition oscillation <= C sqrt(RE), hat-weight cost R^{3/4} R^{-1} R^{1/2} = R^{1/4}; inside: sum abs(1-W)^4 <= C R^2 E^2, sum abs(1-W)^2 <= C R^3 E. Chart margins and the geometric series of (9) read; the L-shaped chart flattening checked on one example only | K | load-bearing for (15); a discrete analog of Uhlenbeck gauge fixing (not named by INPUT) |
| T6 | 188-193, (12) | E exp((beta/8) sum_P H_p) <= C^{abs(P)} | PROVED | homogeneous Wilson, large beta | HOLDS | electric halving T_i <= C^{k_i} T (Bessel-ratio monotonicity, ratio -> 2^{3/2}, CHECK:277-283); tensor, compression, congruence keep the order; trace Holder; min-max; four-set Holder | L | expectation bound in the unmodified measure |
| T7 | 195-230, (13)-(15) | E max_v E[E_m(v) given D] <= C beta^{-eps}, eps = 1/(16(1+C_0)) | PROVED | a >= a_0 absolute; log(n^3 B) <= C_* beta; periods > 10R; (7) | HOLDS | (14): <= n^3 <= e^{C_* beta} centres, C^{C R^4} e^{-beta K/8}, R^4 = beta^{1/2}; (15): Haar mass >= (c' beta^{-3})^{C r^4}, likelihood ratio e^{C r^3}, tail min(1, e^{C r^4 log beta - beta s}); recursion (1 + C_0 r)(F_{r-1} - b) <= C_0 r (F_r - b); product <= ((m+1)/(R+1))^{1/(1+C_0)}; m = R^{1/2}, R = beta^{1/8} gives beta^{-1/(16(1+C_0))}; b = C R^4 log beta/beta + W | L | uniform local prediction bound, max inside the expectation |
| T8 | 235-241, (16) | tail form of (13) | PROVED | as T7 | HOLDS | pathwise iteration outside R exp(-c R^4 log beta) and W/K exceptions | K | as stated |
| T9 | 245-264, (17) | E exp(sum theta_i.(x_{i+1}-x_i)) <= (M(N'-l)/M(N')) exp(sum abs(theta_i)^2/(2 beta)) | PROVED | l <= N'/2; (542) for the prefactor | HOLDS | Gaussian Gram representation of e^{beta x.y}; inserted factors e^{-theta.x + theta.g/(2 sqrt beta)}, e^{theta.y - theta.g/(2 sqrt beta)}; completion (beta s + theta)^2 - 2 beta theta s = beta^2 s^2 + theta^2; norm(T_0) = norm(T) by kernel positivity and gauge averaging; trace against T^{N'-l} | L | exact Wilson strip bound |
| T10 | 266-283, (18)-(20) | outside probability O_{L,t}(e^{-c beta}), every window has <= C beta r^4 bad edges | PROVED | (17); log(#sites) <= C_* beta | HOLDS, asymptotically | a coordinate >= half the norm, 8^k signed choices; lambda = r^alpha/2 gives -k r^{2 alpha}/8; per strip cost lambda^2/2 by disjointness; k = ceil(beta); losses O(beta log beta) + C_* beta against beta r^{2 alpha}/8 = beta^{1+1/1024}/8 | L | eventual in beta; onset needs beta^{1/1024} >> log beta (astronomically large beta) |
| T11 | 286-303, (21)-(22) | windowed costs of large energies and bad edges | PROVED | (12), (16), T10 | HOLDS | K_1-event via (12); (16) with polynomial unions; split at h_* = D log beta/beta | K | as stated |
| T12 | 308-315, (23) | score locality: h^0 within C' log beta; abs(h - h^0) <= beta^{-10}; abs(h^0(y,z) - h^0(1,z)) <= C (log beta)^C H^loc | PROVED | q/c <= 1/2; gauge expansion CHECK:323-338 | HOLDS | degree-j coefficient after q^{-4}: C c^{-4} (q/c)^{j-4}; truncation at C log beta; linear term vanishes since the adjoint representation of SU(2) has no fixed vector (CHECK:341-342); quadratic Taylor with chords <= C (log beta)^C sqrt(H^loc) | L | SU(2)-specific; the cancellation fails for an abelian group |
| T13 | 317-339, (24)-(26) | local conditional estimate (24); (25) abs(F_p) <= C r^alpha, abs(1-V_f) <= C r^{8+alpha}/sqrt(beta); (26) | PROVED | (19), (27)-(30) | HOLDS | O(r^8) plaquette swaps of chord r^alpha/sqrt(beta); coordinate-ordered tree: bounded number of width-one strips, norm(A^c)_inf <= C r^{1/2+alpha} | L | as stated |
| T14 | 343-357, (27) | compact curl test, abs(<w_p,F> - F_p) <= C r^{-11/32} | PROVED | none | HOLDS | T_* = r^{7/4}; norm(dd*G)_2 <= 1; l1 <= C r^2 on the support; Poisson translate l1 <= s^{-1/2}; r^{1/2+alpha} T_*^{-1/2} = r^{-11/32}; replacement r^{10+2 alpha}/sqrt(beta); truncation exp(-c r^2/T_*) = exp(-c r^{1/4}) | L | deterministic |
| T15 | 362-378, (28)-(29) | integration by parts with the cutoff | PROVED | (25)-(27) | HOLDS | r^alpha r^{-11/32} = r^{-10/32} <= r^{-1/4}; largest (28) error times r^alpha = r^{20+3 alpha-32}; cutoff derivative <= C r^{16} 1_bad; Haar divergence zero with tree fixed | L (count "at most C r^5 strips" read) | as stated |
| T16 | 380-388, (30) | expansion error (log beta)^C beta^{-1} r^{-1/4}; completion of (24) | PROVED | (23), (25) | HOLDS | r^{8+3 alpha} beta^{-3/2} <= beta^{-1} r^{-1/4} (r = beta^{1/64}) | L | as stated |
| T17 | 393-428, (31)-(33) | E_z max_W norm(1_W C_tau 1_W)_op <= C(L,t) beta^{-eta}, eta = min(eps,1/256)/2 | PROVED | T7-T16 | HOLDS | Cov(d given z) = 0 beyond 3r: given z,g the cube integral depends only on its boundary, so d_f is B_e-measurable and E[d_e given B_e] = 0; Schur bound by local diagonal sums <= C (log beta)^C E[E_m(v) given z]; (33): beta^delta r^{-1/2} = beta^{-1/256}, beta^{-1} r^{36} = beta^{-7/16}, u trace beta^{2+delta-20}; Cov(sum of three) <= 3 sum | L | window bound at fixed signal; silent on far blocks |
| T18 | 430-447, (34) | E_z norm(C_tau - F_tau)_op <= C(L,t) beta^{-eta} + C e^{-cw} | PROVED | T17; CHECK 3.5 expansion | HOLDS | H_tau = E[grad^2 log k given z] + q^8 C_tau; mixed derivatives at distance d <= C (q/c)^d, q^8 factored out first; far row sums <= C e^{-c'w}; near part <= fixed multiple of the max window norm | L | far Hessian = far score covariance up to small error |
| T19 | 452-483, (35)-(38) | at tau_0 = a: -log A(a) = int_a^inf J_{Q_z} + O_{L,t}(beta^{-eta/20}); Tr(1_W Q_z 1_W) <= beta^{-eta/2}; <v,F_tau v> >= theta/4 | PROVED | (3), (31)-(34) | HOLDS | C <= 2D + 2V; norm(PCP) <= 2l + 2 theta; E theta <= C beta^{-eta/2}; u = beta^{-eta/10}: u^{1/2} = beta^{-eta/20}, u^{-9/2} b_P = beta^{-eta/20}; V >= theta Q_z gives (37) pointwise in z and rank Q_z <= C n^3 w^{-3} beta^{-eta/2}; V <= 2C + 2D gives theta/2 - 2l >= theta/4 once beta^{eta/2} >= 8 | L | fixed L,t only; the content is (37)-(38), not the vanishing of the discarded part |
| T20 | 485-507, (39)-(41) | 0 <= int (J_{Q_z} - J_{Q_{z,K}}) <= C e^{D_B} M(B/2)^{1/2} K^{-1/4} | PROVED | (4)-(6) | HOLDS | Phi(m,h) = 4 min(sqrt m, sqrt h), smoothed minimum, Fatou; annihilation from (39); norm(f-g)_1 <= 2 (sum_{i>K} c_i^2)^{1/2}; (K+1) c_{K+1} <= sum c_i <= M(B/2); sum_{i>K} c_i^2 <= M(B/2)^2/K | L | rank <= K^2 with the full p_tau and A |
| T21 | 510-525, (42)-(43) | iterated upper limits of (B/n)^3[-log A(a)] and (B/n)^3 R_{N,L,t}(a) are equal | PROVED | (542) via C_Q; T19; T20 | HOLDS | e^{D_B} <= M(B)^2; exponent (5/2) C_Q - 3(C_Q + 1) <= -3, so the K_L term has upper limit <= C e^{-3L^3} | L | localization, not smallness (INPUT:525) |
| T22 | 527-533, (44) | (B/n)^3 D_B = (B/n)^3 [int_0^a J + R] + err, err >= 0, err -> 0; window [a, tau_B] suffices | PROVED | T21; (A4) | HOLDS | D_B = int_0^inf J; J_{Q} <= J; (A4) (CHECK:361-362) | L | no fraction of the heat integral is controlled (INPUT:533) |
| T23 | 535-539, (45) | unpaid step | GUESSED | none | OPEN | equivalent to F (section 4) | L | this is F |
| T24 | 539-545, (46) | fixed-aspect sufficient input | no proof claimed | none | OPEN; the implication (46) => F HOLDS | C >= 0 gives q^8 norm(C_tau) <= [lambda_max Far H_tau]_+ + q^8 norm(C_tau - F_tau); then (34) and (3) with P = 1 and u = b^{1/5} | L | stronger than F; no evidence for or against it on the Wilson class |
| T25 | 550-559, (47) | deleting or keeping a prescribed set S, abs(S) <= C beta^{2+1/256}, costs O_{L,t}(beta^{-eta/20}) | PROVED | T17-T18 on S; (3) on the S slots; A_{S,T'} >= e^{-D_B} | HOLDS | first inequality: data processing; heat on S only, A at infinity = A_{empty,T'}; scores scaled by q^{-1}, int_a^inf q^2 finite; mixed-signal expansion with signals <= e^{-3a}; boxes at S replace windows. With b = O(beta^{-eta}) and u = beta^{-eta/5} I get beta^{-eta/10}, which implies the stated rate | K (mixed-time constants read) | each prescribed mask, constants uniform in the mask; fixed aspect |
| T26 | 561-573 | fixed-strength list test: the balanced two-stiffness twin keeps 1 - A >= c' on k ~ y^{2+delta} plaquettes at fixed q | PROVED from checked inputs | U4 (rows 1953/1958, PAIR, (A9), (A10)) | HOLDS | E[phi(Z_dp) given links] = q^4 phi(U_dp); Var(W given links) <= b^2/(k q^8) = O_a(y^{-delta}); E f_0 = 1/2, E W >= c_0, E W^2 <= C, E f_0 W <= C/kappa + C sqrt(e_kappa); two-wiring Cauchy-Schwarz | L (inputs C, row 2499) | separation from the coexistence twin only, on sparse lists, at fixed signal and fixed aspect |
| T27 | 575 | scope: no density lower bound; one global bit costs <= 2 log 2 | PROVED | (A2) | HOLDS | chain rule I <= log 2 | L | the twin does not violate F's density target (N4) |
| T28 | 580-608, (48) | a non-Wilson row model has all local estimates, the moving cutoff, a simple top eigenvalue and a bounded heat count, yet liminf (B/n)^3[-log A(a)] >= t^3 [-log(1 - c(a,t))] > 0 | PROVED | outside the Wilson class | HOLDS | M(B) = (1 + e^{-B/d})^{L^3}; half-period entries (1 +- r_0)/2, correlation 2 r_0/(1 + r_0^2); covariance -> q^4 e^{-t/2}/(1 + e^{-t}); affinity multiplies over cells; upper bounds J <= C n^3 q^8/k and deletion <= C abs(S)/k | L | failure of one method (local estimates => F); not a counterexample to F (INPUT:608) |
| T29 | 615-636 | F.lean, 16 arithmetic lemmas | CHECKED by the kernel (author) | none | not replayed | replaced by my own file (section 7) | none | arithmetic only (INPUT says so) |

## 3. Checks specific to F

(a) Fixed finite noise time. tau_0 = a is fixed in INPUT:195 and INPUT:308 by the small-q expansion (q/c <= 1/2,
CHECK:323-338) and the one-link heat bounds. It does not depend on N, n, B, L, t or Q (INPUT:19). Any larger fixed a
also works (INPUT:533). This meets G3. CHECKED.

(b) Fixed signal against vanishing signal. Every estimate that INPUT proves at a, namely (31), (34), (36)-(38), (40),
(43), (47) and section 9, is at the fixed signal q = e^{-3a} > 0, uniformly for tau >= a. The only vanishing-signal input
is (A4) at q_B -> 0. INPUT uses it only to cut the retained window at tau_B (INPUT:533). Section 10 shows that a
vanishing-signal conclusion ("any q -> 0", INPUT:606) coexists with a positive density at fixed a, (48). So INPUT keeps
the distinction. CHECKED.

(c) Normalization of the positive part. J uses the full p_tau and A (INPUT:494, 515). Pointwise,
J = J_{1-Q_z} + J_{Q_z-Q_{z,K}} + J_{Q_{z,K}} for mutually orthogonal projections, each term >= 0. The discarded terms
are bounded without normalization at fixed L,t. The factor (B/n)^3 -> (t/L)^3 is harmless there. The error
O_{L,t}(beta^{-eta/20}) depends on L,t through M(B/4)^{4/3} <= e^{(4/3) C_Q (n/d_N)^3} and C(L,t). It therefore vanishes
only as N -> infinity at fixed L,t, which is the order that F prescribes. The K_L error is uniform in N at fixed L. In
(46) the positive part [lambda_max Far H_tau]_+ already carries the q^8 of the score covariance, consistent with (3).
CHECKED.

(d) Both upper limits for a common construction. F's order is limsup_L limsup_N at fixed t; INPUT uses the same order
(INPUT:19, 521-525). The coupling sequence depends on N only (matched slope). It is the same for all L and identical at
B and 2B. The construction (35) uses only z, beta and the box partition; K_L depends on L only; a is common to all.
(43) is an equality of iterated upper limits. No interchange of limits is claimed (INPUT:26). CHECKED.

(e) Full trace. M(s) traces the physical transfer over all physical states (INPUT:21). The identity D_B = -log A(0)
needs that full trace and rows that carry all degrees of freedom. CHECKED (also CHECK:357-358).

(f) Aspect ratios. L, t > 4Q fixed. (542) needs t, L_j >= Qd_N (BUILD:9028-9032). INPUT applies it at s = B/4 (M(B/4)
in (3)), s = N' - l (17), s = B and B/2 (43). All satisfy the threshold eventually. CHECKED.

(g) Matching. beta/log d_N -> g = 88/(24 pi^2) (BUILD:45682) gives log(#sites)/beta -> 4/g, an absolute constant
(INPUT:19). The union bounds in (14), (20), (21) use exactly this. CITED, not checked here.

(h) Same-coupling cancellation. D_B = 2 log Z_B - log Z_2B at the same beta; the bulk lambda_1 cancels before any limit
(CHECK 1.1(iv)). INPUT keeps this (INPUT:26). CHECKED.

(i) Dimension. The row is a 3D slice of n^3 sites. The normalization (B/n)^3 matches Pi(t) = lim (t/L)^3 log Tr
e^{-t H_L} (BUILD:52505). The extension (7) is for a 4D cube with a 3D boundary. CHECKED.

(j) Order and uniformity of limits. N first at fixed L,t, then L. The estimates are eventual, with onset depending on
L,t (allowed). They are uniform in tau >= a (sup in (31) and (34); int_a^inf q^8 < infinity). The O_{L,t} terms are not
uniform in L; this order does not need it. The onset in beta is astronomically late (T10). CHECKED.

## 4. Reduction analysis

- B0 (retained): the pure 4D SU(2) matched Wilson family; the matched construction and (542) (CITED, conditional);
  (2983) (CITED); U3 and U4 of the row 2499 check; INPUT's (3), (7), (12)-(44), (47) as checked in section 2.
- O (old input) = F. N (new obligation) = (45) for some a >= a_0 and every large fixed t. C0 = F.
- N => C0. By (43) at the same a, limsup_L limsup_N (B/n)^3[-log A(a)] = limsup_L (t/L)^3 limsup_N R(a), since
  (B/n)^3 -> (t/L)^3 in (0, infinity) at fixed L and R >= 0. HOLDS.
- O => N. If F holds at tau_0, heat monotonicity gives it at max(tau_0, a_0), and (43) holds there (INPUT:533). HOLDS.
- N => O is the same statement. So N <=> O. The step is not strict, and there is no reduction credit. INPUT claims none
  (INPUT:539). CHECKED.
- (46), at every fixed L and t > 4Q, implies C0 (T24). O => (46) is not shown. (46) is a fixed-aspect statement, so it
  is at least as strong as F. It is not a weakening. I have no evidence of strictness either way on the SU(2) class.
- Conditional spectral consequences and verification. INPUT draws no spectral or gap consequence (INPUT:575: "These
  estimates do not give A, a seed or a gap"). It verifies neither the matched construction nor (S). It uses (542) as a
  conditional input. CHECKED.

## 5. Controls for the discriminatory step ((47) with the section 9 list test)

What the step separates. On prescribed lists of O(beta^{2+1/256}) links at fixed signal, Wilson's log-affinity cost
tends to 0 (47). The balanced two-stiffness coexistence twin keeps at least c' (section 9). This is at fixed aspect only.
In spatial density neither side has a lower bound: the twin's global label costs at most 2 log 2 in total (INPUT:575).

| control | first hypothesis of INPUT's chain that fails | does (47) with section 9 separate it from Wilson? | F for the control |
|---|---|---|---|
| coexistence twin (row 1953 two-stiffness law, balanced cubes) | one-stiffness locality ((A6)/(A7) type): the effective stiffness is a random long-range-ordered field (CHECK:413-414) | yes, on sparse lists at fixed signal and fixed aspect (HOLDS, given the row 2499 inputs) | not violated in density: a global bit vanishes in density (PROVED, INPUT:575; N4). F has no selective content here |
| Maxwell (free U(1), non-compact field) | the observation model itself (Haar probability, S^3 heat noise) does not apply; for compact U(1) links see the next row | no (no coexistence; the list cost should vanish), ARGUED | ARGUED (Gaussian case): scores are linear in the field and the time-slice covariance of sqrt(beta) theta has bounded operator norm, so norm(C_tau) = O(1/beta); low modes have signal-to-noise about q^8 abs(k)/beta -> 0. F is expected to hold |
| weak 4D U(1), compact links | (23): the linear term does not vanish (the abelian adjoint has fixed vectors), so (24) and (30) lose a factor and the first term of (33) becomes beta^{1+delta}; a (542)-type count is also not available as stated | no, ARGUED | as for Maxwell, ARGUED |
| weak 5D SU(2) | no matched continuum family, so (542) and (2983) fail first; the exponents of (8)-(9) belong to a 3D boundary, and with a 4D boundary the l^4 Morrey step is critical (r^{1-4/4} = r^0), ARGUED from the scaling | no: there is no coexistence, and I found no other 4D-specific step in the local mechanism, ARGUED | ARGUED: perturbative signal-to-noise -> 0; F is expected to hold |
| spectator (independent field invisible to link readings) | D_B = -log A(0) fails, because the rows do not carry all degrees of freedom; INPUT draws no conclusion (INPUT:575) | no; the link data do not see it | F for the link sector is unchanged; the link to D_B is lost |
| thin slab (one physical side below Qd_N, or fixed lattice thickness) | (542) needs every L_j >= Qd_N, so M(B/4) is not controlled; the local estimates also need thickness >= 10R | no; the local estimates are unchanged | not determined here; no selective content |
| matter with a weak IR fixed point (SU(2) near the top of the conformal window) | the pure-gauge Wilson specification: the fermion determinant breaks the Markov property behind Cov(d) = 0 in (31) and the factorization in section 6; rows would need fermionic data | no, ARGUED | ARGUED: weakly coupled at long distance, signal-to-noise -> 0; F is expected to hold |

Conclusion of the controls (ARGUED). The step discriminates only the coexistence twin, and only at fixed aspect. F
itself is plausibly true in every gapless control above, so F is neither a radiation nor a gap discriminator. The BRIEF's
WHY says the same ("It can hold even if the remaining cost describes radiation"). INPUT's section 10 example is an
outside comparator with missing hypotheses (no Wilson action, no four-direction matching or symmetry). It is a scope
test only.

## 6. Imported claims and unexamined dependencies

Imported, checked at the scope used against the cited lines:
- (541)-(543), BUILD:9008, 9028-9045. Used for bounded M(B/4), M(B/2), M(B), M(N'-l) at fixed L,t > 4Q, and for C_Q.
  The scope matches ((542) needs t, L_j >= Qd_N; it is uniform in N and tuning period). CITED, conditional on the
  matched construction (BUILD (540), Theorems 209-212, Lemma 198, Corollary 185, the November release). Not checked.
- (2983), BUILD:45682, the matched slope. CITED, not checked.
- (3459), BUILD:52505, the normalization of Pi. CITED; used only for interpretation (INPUT:26).
- U3: (A1), (A2), A(0) = e^{-D_B}, monotonicity, (A4) (CHECK:323-362; table rows 13-15). INPUT uses (A4) only for the
  window cut (INPUT:533), and (A1) only in the failed estimate (INPUT:34). The scope matches. I re-read CHECK:323-362;
  I did not re-derive (A1).
- U4: the comparator inputs (CHECK:370-428; rows 1953/1958; PAIR), used in section 9 at y = beta, fixed kappa, balanced
  cubes. The scope matches U4 ("log D of order beta"). Not re-derived.
- The small-q gauge expansion (CHECK:323-338) fixes a and is used in (23), (34), (47). The scope matches (uniform in
  volume, subset and earlier readings; abs(u) <= c/q). The extension to complex z_e and to mixed signals in (47) is
  INPUT's own argument; I checked it at depth K.
- FR62: only (1) is used (INPUT:613), not (3) (X4). CHECKED.

Unexamined dependencies: the matched construction behind (542) and (2983) (not checked by anyone in this row). The
inherited statements U3 and U4 rest on the row 2499 check, which was also made by Claude Opus 5.5. This check is
therefore not an independent check of those inputs.

## 7. Lean

My own file, written for this check from my derivation. It does not import or reuse F.lean. I read F.lean before
writing it, only to see its coverage. Encodings and statements are mine (for example beta exponents in units of
1/2048). Core Lean only; tactics decide, omega, simp, grind and term proofs; no native_decide, no sorry.

- File: ~/ym4d-lead/check-2505/work/Check2505.lean, SHA-256
  2279c7d48ed2a087c987f9a68d8a1d5b42fbc5b98b926065db7b24998ee24653 (the same hash on the Mac mini).
- Mac mini (ssh bridger), folder "(SSD)/lean-replay/check-2505/", lean-toolchain
  leanprover/lean4:v4.36.0. Version line: "Lean (version 4.36.0, arm64-apple-darwin24.6.0, commit
  611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)".
- Command: nice -n 10 ~/.elan/bin/lean -j1 -M 4000 Check2505.lean. memory_pressure before each run: "System-wide memory
  free percentage: 70%".
- Run 1: exit 1. Five errors "Unknown constant `Int.mul_self_nonneg`" in schurStep, threeSum and twoDiff; those three
  showed sorryAx from the error placeholder. Run 1 is not a receipt. Fix: use the core lemma Int.sq_nonneg.
- Run 2: exit 0, 23 theorems, real time 0.37 s. Logs copied to ~/ym4d-lead/check-2505/work/mini-run{1,2}.log,
  mini-status{1,2}.log, mini-mem{1,2}.log, mini-lean-toolchain.

Coverage. holderExponents, clipExponents: (3)-(4) exponents. uChoice: u in (36) and (47). shellRearrange: the (13)
recursion. gaussianCompletion: (17). chernoffOpt, fourCoordinates: (20). schurStep, threeSum, twoDiff: (31), (35)-(38).
retainedResponse: (38). ledger: the r and beta exponents of (13), (20), (22), (25), (27)-(30), (33). shellExponent:
eps = 1/(16(1+C_0)). windowGain: eta. extensionScaling, quarticAbsorb: (8), (9), (11) and the inside extension.
physicalBudget, physicalBudget2: (40)-(43). tailCore: the tail bound in (40). listExponents: section 9 and the size in
(47). signAlgebra, cellCostPositive, halfCorrelation: section 10. The kernel checks only this arithmetic and these
polynomial identities. It does not check any analytic inequality, the geometry, a Wilson input, a limit or a gap.

Verbatim #print axioms output, run 2:

```text
'Check2505.holderExponents' does not depend on any axioms
'Check2505.clipExponents' does not depend on any axioms
'Check2505.uChoice' does not depend on any axioms
'Check2505.shellRearrange' depends on axioms: [propext, Quot.sound]
'Check2505.gaussianCompletion' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2505.chernoffOpt' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2505.fourCoordinates' depends on axioms: [propext, Quot.sound]
'Check2505.schurStep' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2505.threeSum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2505.twoDiff' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2505.retainedResponse' depends on axioms: [propext, Quot.sound]
'Check2505.ledger' does not depend on any axioms
'Check2505.shellExponent' does not depend on any axioms
'Check2505.windowGain' does not depend on any axioms
'Check2505.extensionScaling' does not depend on any axioms
'Check2505.quarticAbsorb' does not depend on any axioms
'Check2505.physicalBudget' depends on axioms: [propext, Quot.sound]
'Check2505.physicalBudget2' does not depend on any axioms
'Check2505.tailCore' depends on axioms: [propext, Quot.sound]
'Check2505.listExponents' does not depend on any axioms
'Check2505.signAlgebra' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2505.cellCostPositive' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2505.halfCorrelation' does not depend on any axioms
```

## 8. Classification, usable fragment, first obstruction, items for the lead

Classification.
- Counterexample to the target: none. Section 10 is outside the Wilson class. The twin does not violate F's density
  target (N4).
- Proof error: none found at the depth in section 2.
- Failure of one method: (i) the direct fixed-noise sum, (A1) times the volume (T3); (ii) the inference from local
  estimates, the moving cutoff, a simple top eigenvalue and a bounded heat count to F (T28).
- Open step: (45), which is F. (46) is open and stronger.

Usable fragment (at fixed L, t > 4Q and fixed a; conditional on the matched construction, (542), (2983) and U3/U4):
(3); (12); (13) and (16); (17); (19)-(22); (23)-(30) (SU(2)-specific); (31); (34); (36)-(38); (40); (43)-(44) as an
equality of iterated upper limits; (47) for prescribed masks; the section 9 list separation from the coexistence twin
(sparse lists, fixed signal, fixed aspect); the section 10 scope test. (7) is usable at depth K.

First remaining obstruction. A bound in spatial density, at one fixed a and uniformly in L after refinement, on
R_{N,L,t}(a): the cost carried by directions with vanishing mass in every window of beta^{2+1/256} links and a positive
far-block Hessian response (38). The local estimates (31), (34), (47) do not control it (INPUT:545), and section 10
shows that local estimates alone cannot. ARGUED: by T24 and T18 the fixed-aspect version amounts to a bound on the
accumulated far-block covariance of local score functions under the fixed-noise posterior. Nothing here rules out (45)
or (46).

Items the lead might act on, with exact tests and scope.
1. Do not count INPUT:6 ("a positive part ... vanish[es]") as progress on F or A. Test: with Q_z = 1 the discarded
   part is zero and the sentence is trivial; the content is (37), (38), (40). The retained term is not shown small
   (INPUT:525, 533).
2. Record F as OPEN, with no reduction. Test: N <=> O on B0 (section 4); INPUT:539 agrees.
3. Section 9 and (47) separate Wilson only from the coexistence twin, on prescribed sparse lists, at fixed signal and
   fixed aspect. Test: N3/N4 scope; global bit <= 2 log 2 in density. No statement about Maxwell, weak 4D U(1), weak
   5D SU(2), a spectator, a thin slab or a weak IR fixed point follows (section 5).
4. Section 10 is a failure of one method, not a disproof of F. Test: it violates the Wilson local specification at the
   definition of the transfer (INPUT:608).
5. All bounds are eventual in beta with an astronomically late onset (T10). Use them only as limit statements.
6. Conditional status: every L,t-dependent constant passes through (542) (M(B/4), M(B/2), M(B), M(N'-l), C_Q) and
   every union bound through (2983). If either input changes, T4, T9, T10, T17-T25 must be re-read.

## 9. Public work named

- The OpenAI Yang-Mills 4 November 2026 release, through BUILD (matched construction, (542), (2983)). CITED via
  BUILD:8410-8425, as INPUT:613 identifies it.
- The van Enter-Shlosman chessboard and contour mechanism, used only through rows 1953/1958 and CHECK:377-410, as
  INPUT:613 and PLAN:442-455 name it. CITED, not re-read here.
- Uhlenbeck's Coulomb-gauge theorem is the continuum analog of (7). INPUT does not use or name it. Noted only.
- Standard tools: those of INPUT:613, plus Hausdorff-Young and a Morrey-type embedding (section 3), Bessel-ratio
  monotonicity (12), kernel positivity (Perron-Frobenius type) in (17), and the exponential Chebyshev bound in (20).

## 10. Provenance and limits of this check

Checker: Claude Opus 5.5 (Claude Code subagent), 2026-12-18. INPUT author: gpt-6.3-astra at max effort (row 2504). The
derivations in section 2 are my own; the Lean file is my own code. Depth: L for T0, T2-T4, T6, T7, T9, T10, T12-T24,
T26-T28; K for T5, T8, T11, T25; cited inputs C as listed in section 6. Not done: no numerics; no replay of F.lean; no
check of BUILD's construction, (542) or (2983); no re-derivation of the row 1953/1958 inputs or of (A1); the chart
margins of (7) were read, not re-derived. The control analysis in section 5 is ARGUED, not proved. No repository was
edited; nothing was committed, pushed or posted.

RESULT: F is not proved, by INPUT or here. CHECKED (Claude Opus 5.5, own derivation; own Lean 4.36.0 file, 23 arithmetic lemmas, exit 0, no sorry or native_decide): INPUT's fixed-signal results (3), (12)-(34), the positive split (36)-(38), the finite-rank restriction (40), the localization (43)-(44), the deletion estimate (47), the section 9 list separation and the section 10 scope test HOLD at their stated scope (fixed L,t > 4Q, fixed a, conditional on the cited matched construction, (542), (2983) and the row 2499 inputs; the extension (7) at the level of its key inequalities). No proof error and no counterexample to F were found. Failed: the direct fixed-noise sum (A1) times the volume, and the inference from local estimates to F (section 10; failure of one method). (45) is equivalent to F, so there is no reduction; (46) is a stronger fixed-aspect sufficient condition and is open. First unproved step: (45), a spatial-density bound at one fixed noise time on the retained collective (far-block) cost R_{N,L,t}(a) after refinement.
