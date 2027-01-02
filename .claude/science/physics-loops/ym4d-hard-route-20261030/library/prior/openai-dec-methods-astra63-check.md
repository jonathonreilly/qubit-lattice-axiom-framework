# Check 2511: the one check of row 2510 (method-transfer report openai-dec-methods-astra63.md)

Checker: Claude Opus 5.5 (claude-opus-5-5), Claude Code subagent, max reasoning effort.
Author of INPUT: gpt-6.3-astra at max effort (row 2510). Different model and provider.
Date: 2026-12-19.

Status: COMPLETE (2026-12-19). The file ends with the RESULT line.

Short names (as in INPUT:30). LANE = ~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030.
INPUT = LANE/library/prior/openai-dec-methods-astra63.md (591 lines). BRIEF = LANE/committee-Y/BRIEF-2510.txt.
P = PLAN = LANE/library/next-plan-astra63.md, Pc = its check. A, B, W, S = LANE/library/plan-{A,B,F,S}-astra63.md,
Ac, Bc, Wc, Sc = their checks. R = LANE/library/plan-repair-F-fable.md, Rc = its check. BUILD =
LANE/ym4d-fresh-attack-astra63/build.md (SHA-256 0632697f3404976c0d5ceb8c90bfcf9053f34d29fe43932c33266d7ef00d846d,
equal to the hash pinned at P:46). AUTH = LANE/ym4d-openai-dec-2510/ (INPUT's own check.py, check.log,
checkpoint.md, sources.tsv, verify.log). STAGE = ~/ym4d-lead/scan-2510/ (fetched data only).

## 0. Sources read

Read in full: BRIEF-2511; BRIEF (28 lines); INPUT (591 lines); P (510 lines); W (640 lines); R (237 lines).
Read in the parts used: Pc 60-104 and 420-440; Wc 255-301 and its section 5 controls table; Rc 1-130 and 500-545;
A 1-60 and 540-879; Ac 225-245; B 1-45, 564-600, 698-716, 769-822; S 1-60, 100-260, 320-438; Sc 268-296 and
494-552; BUILD 5-7, 14786-14794, 52499-52508 (hash checked); LANE/FINISH.md lines 73 and 75 only (yardstick,
kill kinds); LANE/library/test-registry.md (75 lines, in full); AUTH: check.py, check.log, checkpoint.md,
verify.log, head of sources.tsv. Data spot checks in STAGE: the T9 trace lines 31-111 and 157-181; M2 main.tex
lines 316-361 and 471-508. I did not read FINISH rows 2510 or 2511 or any other verdict on INPUT before fixing the
verdicts below. I read AUTH/check.py only after my own derivations, and I did not run it.

Counts that BRIEF requires in the RESULT line (CHECKED by me): STAGE holds 26 manuscript directories and 10 trace
text files; INPUT has exactly 28 numbered method headings (1-28). These match INPUT:591.

## 1. What INPUT asserts, and the scope of this check

INPUT is a method-transfer reading, not a proof attempt (INPUT:20, 591: "No mass-gap estimate is proved").
Its asserted advances, as fixed by the logistics footer of BRIEF-2511, are:

1. Its own CHECKED derivations: the chain (*) (INPUT:91-117), displays (1)-(11) (INPUT:125-142, 218-244, 313,
   340-387, 412-444, 490-537), the CHECKED side facts and toy examples, and the finite checks (INPUT:544-549,
   AUTH/check.py).
2. Its recommended tests: the table at INPUT:13-18 and the decision at INPUT:589, for W:(45) (priority 1,
   via (8), (10)-(11)), A:(39)-(44) (priority 2, via (3), (4a)), S:(21) (separate, via (5)) and the B diagnostic (9).

The manuscripts' own claims (labelled PROVED or CITED in INPUT) are not asserted advances. INPUT:28 treats every
paper argument as unformalized for use here, and INPUT:326 says no transfer from the traces depends on their
conclusions. My re-derivations of (*) and (1)-(11) below use no manuscript statement (CHECKED by me). I
spot-checked two cited passages as data (section 6).

Verdict vocabulary. HOLDS: I re-derived it from the stated hypotheses. FAILS: a step is wrong. OPEN: not proved by
anyone; this includes every proposed test. My own written derivations below are labelled PROVED (by me, here).
Finite computations are guides unless they appear in the Lean record (section 7).

## 2. Setting reconstructed from primary files (CITED, then CHECKED by me)

- Objects (CITED P:46-64; INPUT:36-43). Matched SU(2) Wilson family of BUILD, used conditionally. M(b) =
  Tr(T/||T||)^b, D_b = 2 log M(b) - log M(2b), P_j = lim_L (t_j/L)^3 log Tr e^{-t_j H_L}, C_j = 2P_j - P_{j+1}/8,
  t_j = 2^j t_*. Order: refine at fixed physical t, L; then L -> infinity; then count j. One extraction; the same
  coupling in both terms of D_b.
- A: inf_M liminf_J rho_J((M,inf)) = 0. B: sup_{l<M} limsup_J rho_J([l,M]) < 1 (one deficit for all l < M).
- W:(45) (= question F, CITED W:535-545, P:160-173): there is one finite noise time a > 0 such that for every
  large fixed t, limsup_L limsup_N (b/n)^3 [-log A(a)] = 0, where A(a) is the four-root affinity of the exact row X
  at time 0 and the heat-noised opposite row Z at time b/2 on the n^3 x b torus.
- Status record (CITED test-registry.md, last Rejections row): line F of the row 2498 plan is closed for this
  allocation after the failed repair (row 2509); target F stays OPEN; no K1. INPUT does not mention this (grep of
  INPUT for "closed", "2509", "allocation": no hit on the F line).
- (CHECKED by me) P_j <= C_j <= 2P_j: 1 <= M(2b) <= M(b) because the normalized spectrum lies in [0,1] with top
  value 1, so 0 <= G_{2b} <= G_b and G_b <= D_b <= 2G_b; then take the ordered limits. Lean: pc_sandwich.

## 3. Claim table: INPUT's own derivations and CHECKED facts

Each row: INPUT lines; claim; hypotheses; my derivation (PROVED by me, written here, unless stated) or first
unsupported line; verdict. "fixed mesh" means one finite lattice, before any limit.

### 3.1 W side: the noisy-row chain and the positive sum

| # | INPUT | Claim | Hypotheses | Derivation (mine) | Verdict |
|---|---|---|---|---|---|
| W1 | 73 | E_{x,x'} h_{xx'}^2 = A; decoder from m = floor(e^{cV/8}) codewords with union bound C(m,2)e^{-cV/2} and ML error <= (m-1)e^{-cV/4} if W fails | fixed mesh; failure of W means -log A >= cV | A = E_{z,z'}<u_z,u_z'>^2 = E_{x,x'}h_{xx'}^2 by exchanging the two integrations (duality of the two Gram matrices). Union bound and Bhattacharyya bound on pairwise ML error give the stated numbers. | HOLDS |
| W2 | 91-110, (*) at 108 | -log A(a) <= 2I(X;Z) <= 2E_S I(X;Y_S or V_S) <= 2E_S log D(S) | p >= 1 - min h_a (stated at 93); mask independent of fields | b_0 = E_z<u_z,1> >= e^{-I/2} (Jensen); A = ||E_z|u_z><u_z|||_HS^2 >= b_0^4 (rank one); I(X;Z) <= I(X;Z,S) = E_S I(X;V_S). With K the two-time Markov operator: its kernel is the Schur square of the PSD kernel of T^{b/2}, so K is PSD and Markov, K^2 <= K, and e^{I} <= 1 + chi^2 = sum ||K g_i||^2 <= sum <g_i,K g_i> = D(S). | HOLDS |
| W3 | 111 | Leaf-gauge reduction D(S) = D(S°) (2-core); a bridge between cycles is not pendant | gauge invariance of the row law; class-function noise | A gauge at a leaf vertex makes the pendant revealed link Haar and independent of the rest at both times. Iterating gives the 2-core. The caution about bridges is correct. | HOLDS |
| W4 | 111-113 | Path count 6n^3 p (5p)^{k-1}; truncation cost O(|beta| n^{-4}) | 3-D cubic row; conditional density bounds e^{+-c|beta|...} | Non-backtracking paths from n^3 starts: 6*5^{k-1}; each kept with p^k. Long-path probability O(n^{-7}) times an information bound O(|beta|n^3). | HOLDS |
| W5 | 117 | Fast failure tests: template D >= (1+rho)^{#recovered}; one fair bit D <= 2; rare atoms D = m+1 against A = (1-eps)^2 + eps^2/m | toy laws | Perfectly shared label: P(ii) = pi_i, so D = number of atoms and A = sum pi_i^2. Fair bit: D <= 2. Template value rho = 2r_0/(1+r_0^2) CITED from W section 10, not re-derived. | HOLDS (rho CITED) |
| W6 | 125-133, (1) | H(S) = int log k_S(u,u) dmu_S; -log A <= 2E_S H(S°) <= 2E_S log D(S°) | as W2 | KL(P_{X|u} || P_X) <= log(1+chi^2(u)) <= log(k(u,u)/m(u)^2) by K^2 <= K; then Jensen gives H <= log D. | HOLDS |
| W7 | 137-140, (2) | incremental bill E_u[sum p_i log(Q_ii/q_i^2) - 2KL(p||q)], Q_ii >= q_i^2 | conditional i.i.d. of the two rows given the midplanes | Chain rule for H over blocks; Q_ii - q_i^2 is a variance (W10). | HOLDS |
| W8 | 340-343 | -log A(a) <= 2E H_r(S_p) with noise kept on revealed links | r = 1 + (h_a - 1)/p in [c,C] (stated at 340) | I(X;W) <= int m log(k(w,w)/m^2): with g_w the report likelihood, the posterior density is K g_w / m(w), so 1+chi^2 = ||K g_w||^2/m^2 <= <g_w,K g_w>/m^2 = k(w,w)/m(w)^2. | HOLDS |
| W9 | 345-357, (6) | B_e(S,u) = int Var^{[u]}(E^{[u]}[f_v(Y) given M]) dv >= 0 | b divisible by 4 for the variance form; even b for the Gram form | Given M = (rows at b/4, 3b/4), X and Y are independent with the same conditional law (T symmetric); the tilt G_u(X)G_u(Y) keeps this. Then Q(v,v) = E[(E[f_v(Y) given M])^2]. Even b: Q(v,v) - q(v)^2 = <f_0, K f_0> >= 0 with K PSD and K1 = 1. | HOLDS |
| W10 | 359-364 | cost at u is 2log Z - 2KL(p_1 || sqrt(Q_diag)/Z) <= 2 log Z <= B_e/c | q >= c | int p_1 log(Q/p_1^2) = 2 log Z - 2KL by completing the KL. Z - 1 = int (Q - q^2)/(sqrt Q + q) dv <= B_e/(2c), and log Z <= Z - 1. | HOLDS |
| W11 | 366-373, (7) | -log A(a) <= (2/c) sum_e int_0^p E_{S_theta^{(e)}} E^{single}_{u given S} B_e dtheta; sufficient: limsup_L limsup_N b^3 Bbar = 0 | finite edge set; product Bernoulli mask | H_r(S+e) - H_r(S) = E_{u ~ m_S} int p_1 log(Q/p_1^2) (exact factorization of m and k on S+e). Russo-Margulis on the finite cube, H_r(empty) = 0. Normalization: (b/n)^3 (-log A) <= (6/c) b^3 Bbar since there are 3n^3 links. | HOLDS |
| W12 | 375-384, (8) | isolated square: density 1 + sum_j lambda_j^4 chi_j(U) chi_j(V_sq), lambda_j = e^{-j(j+2)a}/p; B_e = sum_j lambda_j^8 Cov(chi_j(U_X), chi_j(U_Y)) | old components vertex-disjoint from the square | r^{*4} = sum (j+1) lambda_j^4 chi_j by chi_j * chi_k = delta_jk chi_j/(j+1); root conjugation int chi_j(gAg^{-1}B)dg = chi_j(A)chi_j(B)/(j+1) cancels the dimension; V_sq is Haar in the last output v, so orthogonality of characters in v leaves only diagonal j terms, each Var(E[chi_j(U_Y) given M]) = Cov(chi_j(U_X), chi_j(U_Y)) >= 0. Convergence from |chi_j| <= j+1. Constants checked on the quaternion group in Lean (Q8 theorems, section 7) and on Q8 by a separate enumeration (section 8). | HOLDS |
| W13 | 394 | under one observation M is tilted by w/Ew, under both by w^2/Ew^2; Ew^2/(Ew)^2 is the old return density | conditional i.i.d. given M | Both rows' report densities given M equal w(M). | HOLDS |
| W14 | 490-504, (10) | Sigma_u = R^{1/2} G_u R^{1/2}, int Sigma_u du = R, paired density Tr(Sigma_u Sigma_u'), m(u) = Tr(R Sigma_u), H_r = F - 2KL(m || omega_S), 0 <= F <= 2 log Tr R = D_{b/2}; F(empty) = 0; F monotone | R >= 0 trace class; G_u >= 0 with int G_u du = 1 | Two-arc formula: density of (W at b/2, W' at 0) = int int R(x,y)^2 G_w(y) G_w'(x) = Tr(R G_w R G_w'). H_r = 2 int m log(||Sigma_u||/m) = 2 log J - 2KL. F >= 0: J >= ||int Sigma_u|| = ||R||_HS = 1. F <= 2 log Tr R: ||Sigma_u||_HS <= Tr Sigma_u for Sigma_u >= 0. Monotone: int Sigma_{(u,v)} dv = Sigma_u and the triangle inequality. | HOLDS |
| W15 | 506-523, (11) | J_{S+e}/J_S = E_{omega_S} Z_e, E_omega B_e / C^2 <= F(S+e) - F(S) <= E_omega B_e / c; -log A(a) <= 2EF(S_p); V_p/C^2 <= EF(S_p) <= min(D_{b/2}, V_p/c) | c <= q, sqrt(Q(v,v)) <= C | ||Sigma_{(u,v)}|| = ||Sigma_u|| sqrt(Q_u(v,v)), so J_{S+e} = J_S E_omega Z_e. 1 <= Z_e <= C. Upper: 2 log E Z <= 2(E Z - 1) <= E B/c. Lower: 2 log E Z >= 2(E Z - 1)/E Z >= (E B/C)/C. Russo-Margulis as in W11; -log A <= 2E H_r <= 2EF. | HOLDS |
| W16 | 525 | the whole positive bill V_p <= C^2 D_{b/2}; bounded uniformly in refinement at fixed t, L | the trace input BUILD (542) (CITED via R:95) | first half follows from W15; the uniformity is only as good as the CITED (542), which neither INPUT nor I re-derived | first half HOLDS; second half conditional on CITED (542) |
| W17 | 527-533 | fixed box, p = 1, r = h_a: affinity -> 1 implies J_all -> 1, and the converse is (11) | (542) at b/4 (t > 4Q); Rc:89-101 covariance test | Entries of Sigma_u - m(u)R in the eigenbasis of R are sqrt(r_i r_j) p(u)(N_ij(u) - delta_ij), integrating to sqrt(r_i r_j) Delta_ij. Rc's test gives c_i c_j Delta_ij^2 <= 2V, so sqrt(r_i r_j) Delta_ij <= sqrt(2V) -> 0, also for small weights. Tail: ||A - PAP||_HS <= Tr((1-P)A) + 2 sqrt(Tr A Tr((1-P)A)) for A >= 0 (split off-diagonal blocks through A^{1/2}); integrate with Cauchy-Schwarz; sum_{i>k} r_i <= (sum sqrt r_i)^2/(k+1) for decreasing r_i; sum sqrt r_i = M(b/4)/M(b)^{1/4} <= M(b/4). | HOLDS at fixed box, conditional on CITED (542) at b/4 |
| W18 | 535 | shared label: J = sum sqrt(pi_i), A = sum pi_i^2; with m = ceil(e^V), eps = e^{-V/2}: 2 log J ~ V/2 while -log A -> 0; (1) prices it at vanishing entropy | toy law | J = sqrt(1-eps) + sqrt(m eps) ~ e^{V/4}; A = (1-eps)^2 + eps^2/m -> 1; H = Shannon entropy ~ eps(V + V/2) -> 0. | HOLDS |
| W19 | 537 | the isolated square has three other on-edges and sixteen off-edges; mask factor theta^3 (1-theta)^16; tree reports integrate to one | 3-D cubic row, degree 6 | 4 vertices x (6 - 2) = 16 distinct off-edges (no lattice edge joins two square vertices except the square's own). Lean: offEdges16. | HOLDS |
| W20 | 537 | stopping rule: a positive surviving density of the j = 1 square term, on a fixed subinterval of (0,p), kills (11) as a route at that (p,a); a positive fixed-box limit kills only the fixed-box version | W12, W15 | every j-term and every theta-integrand of V_p is >= 0 (W9, W12), so a positive density of one part gives V_p, hence EF >= V_p/C^2, positive density, and the upper bound 2EF cannot reach W:(45). It does not refute W:(45): -log A <= 2EF can be strict (W18). | HOLDS (scope as stated in INPUT) |

### 3.2 A side: the signed cube merger

| # | INPUT | Claim | Hypotheses | Derivation (mine) | Verdict |
|---|---|---|---|---|---|
| A1 | 218-224, (3) | E_s = I_{2s} - 8I_s = TC(XY) - TC(X) - TC(Y); T_j = t^3 I_1 + sum_s t^3 E_s/(8 s^3) | translation-invariant cylinder law mu_t (A:772); A:(39) | I(X;Y) - sum_i I(X_i;Y_i) = [H(X) - sum H(X_i)] + [H(Y) - sum H(Y_i)] - [H(XY) - sum H(X_iY_i)], with sign as stated; eight children have equal I_s by translation invariance. (t^3/(2s)^3) I_{2s} = (t^3/s^3) I_s + t^3 E_s/(8s^3); telescope and let s -> infinity by A:(39) (error K t^4/s). | HOLDS (conditional on A:(39), CITED; in Ac's usable fragment (d), Ac:238) |
| A2 | 226-230 | two-child increment = I(X_a;Y_b given Y_a) + I(X_b;Y_a given X_a) + I(X_b;Y_b given X_a,Y_a) - I(X_b;Y_b) | none | chain rule in the order X_a, X_b and Y_a, Y_b. | HOLDS |
| A3 | 232-236, (4) | t^3 I_1 <= K and (E_s)_+ <= K min{(s/t)^{3+eta}, (s/t)^2} give bounded T_j; exponent 3 on the small side loses log t | same good scales, K per tolerance | small cubes: sum (s/t)^eta / 8 <= 1/(8(1-2^{-eta})); large: sum t/(8s) <= 1/4; so T_j <= K(1 + 1/4 + 1/(8(1-2^{-eta}))). With eta = 0 the small side gives (log_2 t + 1)/8. | HOLDS |
| A4 | 236 | swap example X_a, X_b fair, Y_a = X_b, Y_b = X_a: each child 0, merger 2 log 2 | toy | direct. | HOLDS |
| A5 | 238-244, (4a) | I_{s_0} <= K, (E_s)_+ <= K(s/t)^{3-gamma} on s_0 = ceil(t) <= s < s_* (s_* >= t^4) bound T_j by K + K/[8(1-2^{-gamma})] + O(1); shared fair bit passes (4a), fails (4) | A:(32), A:(39) | (t^3/s_0^3) I_{s_0} <= I_{s_0} <= K; sum (K/8)(t/s)^gamma <= (K/8)/(1-2^{-gamma}); tail K t^4/s_* <= K by A:(39); then C_j <= 2T_j + 2C_a t^{-a} by A:(32). Shared bit: I_s = log 2, E_s = -7 log 2, T_j = 0; t^3 I_1 = t^3 log 2 violates (4). | HOLDS (conditional on A:(32), A:(39), CITED; Ac usable fragment (d), Ac:238) |
| A6 | 45 | reconstruction of PLAN's A+B implication (P:66-72) | A and B on one extraction; Theorem 1731 premises | Order delta < B's margin, lambda < min(1, xi/2), M from A at tolerance lambda delta/4, h_0, then eps, then l. Low count > delta J (1 - lambda/4) > delta J/2; greedy right-to-left discarding removes <= #bad/lambda < delta J/4 (witness blocks disjoint); a low endpoint survives. Past test as in P. | HOLDS, with the presentation defect that Pc:93-96 already found in P: the "half-open" grid count can include an open left endpoint outside the forbidden set; repair: count open-interior grid points, ceil(l) - 1 >= l/2 for l >= 2 |

### 3.3 B side: three periods on one mesh

| # | INPUT | Claim | Hypotheses | Derivation (mine) | Verdict |
|---|---|---|---|---|---|
| B1 | 414-421, (9) | x_j = 2b^4 int_0^{beta_N}(e_{2b} - e_b); y_j - y_{j+1} = 2b^4/((1+x_j)(1+x_{j+1})) int(17e_{2b} - e_b - 16e_{4b}) | common n, beta_N, periods b, 2b, 4b; Z_m(0) = 1 | log Z_m(beta) = -n^3 m int_0^beta e_m; D_b = 2 log Z_b - log Z_{2b} (the ||T|| factors cancel at one coupling); x_{j+1} = (2b/n)^3 D_{2b} = 32 b^4 int(e_{4b} - e_{2b}); x/(1+x) - x'/(1+x') = (x - x')/((1+x)(1+x')). Lean: x_difference, x_next_factor, y_cross. | HOLDS |
| B2 | 421 | the combination cancels a bulk and a pure m^{-4} term: 17/16 - 1 - 16/256 = 0 | e_m = E + kappa m^{-4} at each lambda | 17(E + K/16) - (E + K) - 16(E + K/256) = 0. Lean: dilation_cancels, dilation_literal. | HOLDS |
| B3 | 425-431 | 12(6 - e_m) = lambda g_m; 17e_{2b} - e_b - 16e_{4b} = (lambda/12)(g_b - 17g_{2b} + 16g_{4b}) | unit S^3 metric; Haar integration by parts | Re Tr U/2 is the restriction of a linear function on R^4, a degree-1 harmonic: Laplacian eigenvalue -1(1+2) = -3 in each of the 4 links of a plaquette, so Delta H_p = 12(1 - H_p); 6 plaquettes per site; E[Delta S_0] = lambda E|grad S_0|^2. Lean: local_constants, three_period_local. | HOLDS |
| B4 | 433-440 | split into (i) liminf J^{-1} sum Y_{j+1} R_j >= 0 and (ii) exits with one delta; 2 sum Y_{j+1}R_j = Y_0^2 - Y_J^2 - sum R_j^2; (i) and (ii) give B | R_j = Y_j - Y_{j+1}, Y = C/(1+C) in [0,1] | per step 2b(a - b) = a^2 - b^2 - (a-b)^2, then telescope (Lean: split_step, split_telescope). (i) iff J^{-1} sum R_j^2 -> 0. Starts with an exit inside the window: <= k eps^{-2} sum_{m<J+k} R_m^2 = o(J). So for every l < M, limsup rho_J([l,M]) <= 1 - delta: B with one deficit. | HOLDS |
| B5 | 442 | "the first input makes every stationary limit constant along its paths"; "the first input is stronger than a consequence known from B" | compactified path space | E_mu R_0^2 = lim J^{-1} sum R_j^2 = 0 along the subsequence, so R_0 = 0 mu-a.s. B does not imply (i): C_j alternating between 1/j and j satisfies B (deficit 1) with |R_j| near 1. | HOLDS |
| B6 | 442-444 | kill tests: an oscillating component of positive weight kills (i); a constant radiation profile gives zero in (9), passes (i), fails (ii) | | J^{-1} sum R_j^2 bounded below kills (i). Constant C: R = 0; every start in the band has no exit, so (ii) fails. | HOLDS |
| B7 | 206 | compactness example: constant paths n with weight 1-1/n and 0 with weight 1/n, plus the limit law at infinity: endpoint-mass infimum 0, attained nowhere | B:(48) is an infimum without a minimizer (B:805, 816) | laws of constant paths are shift invariant; the set is a convergent sequence plus its limit, hence compact; mu_n{0, inf} = 1/n, the limit has mass 1. The map mu -> mu(closed set) is only upper semicontinuous. | HOLDS |

### 3.4 S side

| # | INPUT | Claim | Hypotheses | Derivation (mine) | Verdict |
|---|---|---|---|---|---|
| S1 | 308 | summary of the checked bare recursion (merge adds pages, close adds one, a node pole restarts at page zero, a tree has no new pole) | CITED S and Sc:272-295 | matches Sc section 4 (W = 0 for trees; loop counterterms on page 0) | HOLDS as citation |
| S2 | 317 | incidence: a counterterm subtree occupies its own edge names; maximal proper selections lie in disjoint branches with disjoint vertex sets; contraction and re-insertion are inverse maps of labelled incidence trees | binary histories of S section 5 | incomparable nodes of a binary tree lie in disjoint branches; a merge joins distinct components, so the vertex sets are disjoint; contraction gives a history on the quotient with distinguished leaves and substitution inverts it. | HOLDS (incidence level only, as INPUT says) |
| S3 | 317 | example: two four-valent vertices, edges 1, 2, 3, one external leg each; bubbles 12, 13, 23; each pair is first in exactly 2 of 6 orders; no two bubbles are siblings | | each pair of edges is first in 2! x 1! = 2 orders; any two pairs among three edges intersect. Lean: orders_total, orders_pairs, bubbles_intersect. | HOLDS |
| S4 | 313-315, (5) | proposed marked comparison W^bare_{G/F}[tensor of -PP Rbar_gamma] after summing all compatible histories; agreement of all marked coefficients would suffice | | a proposal; setting markers to one is a ring map, so marked agreement implies the unmarked identity; the rest (locality of prepared poles, analytic exchange, recursion inside factors) is unproved | OPEN (proposal) |
| S5 | 319 | a 1/z residue times a lost e^{-2z tau} shifts the finite part by -2 tau times the residue | | r/z e^{-2z tau} = r/z - 2 r tau + O(z) | HOLDS |
| S6 | 294, 463 | Laurent warnings: constant term of z_1/z_2 is 0, of z/z is 1; for the z^m coefficient of a product with pole order <= h keep the other factor through order h + m | | direct | HOLDS |

### 3.5 Toy facts in the method sections

| # | INPUT | Claim | Verdict (derivation) |
|---|---|---|---|
| T1 | 156 | E_Q[(1+v_1)(1 +- v_2)] = 1 +- E_Q v_1 v_2 for E_q v = 0 and equal marginals; upper bound 1 + eps gives |E v_1 v_2| <= eps | HOLDS (both marginals of Q are q) |
| T2 | 162 | constant P = p gives C = 15p/8; middle coefficient of (1 + cX + X^2)^2 is 2 + c^2, and the mark X -> XY in one factor isolates c^2 at X^2 Y | HOLDS (Lean: constant_profile; the polynomial facts by expansion) |
| T3 | 174 | [[1+s,1-s],[1-s,1+s]]/4 has rank 2 (determinant s/4) and four-root affinity 1 - s^2/2 | HOLDS (h_01 = sqrt(1-s^2); A = 1/2 + (1-s^2)/2) |
| T4 | 182 | U, V fair, Y = U xor V: I(U;Y) = I(V;Y) = 0, I(V;Y given U) = log 2 | HOLDS |
| T5 | 190-200 | b_0^4 <= e^{-D}; insertion decoder error <= (m-1)e^{-D/2}; I(J;table) + KL(Pbar || Q^m) = KL(P || Q); mixture KL -> 0 by chi-square at fixed mesh | HOLDS (compensation identity by expanding the log of the mixture likelihood) |
| T6 | 236, 244 | shared fair bit at every site: I_s = log 2, zero density | HOLDS |
| T7 | 254, 262, 469, 475, 481 | z z^{-1} = 1; Vandermonde separation; sum v_i v_i^* = 0 forces v_i = 0 for PSD sums; even and odd parity bits agree on all proper subsets; conditional error one; projections onto (1,0) and (1,1)/sqrt 2 do not commute | HOLDS (each direct) |
| T8 | 396 | martingale orthogonality: sum of shell increments <= Var f; some shell of k costs <= Var/k; adaptive fresh signs cost one each step | HOLDS |
| T9 | 544-549 | the AUTH finite examples | 800/841, 225/30/1, 2 orders per bubble, the Q8 constants and 1/50331648: re-derived in my own Lean file (section 7). Four-row circle, mask coefficients, R = [[5,2],[2,4]]/7 (with my own channels, in floating point, without rational enclosures) and the entropy identity on small laws: re-derived by my own separate Python guide, mostly on random instances (section 8), not a proof. |

Result of section 3: no FAILS among INPUT's derivations and CHECKED facts. Every derivation is an exact identity or
inequality at fixed mesh, or a toy example. None is an estimate on the matched Wilson family.

## 4. The recommended tests, checked against the brief's questions

### 4.1 Priority 1: W:(45) through (8) and (10)-(11) (INPUT:15, 537, 589)

Claim (INPUT:589, ARGUED): start W with (8) under the weighting of (10), at a fixed small nonzero mask density.

- Fixed finite noise time (CHECKED by me). The route fixes p > 0 and then one finite a with
  r = 1 + (h_a - 1)/p in [c, C] (INPUT:93, 340). Since 1 - min h_a is about 4e^{-3a} (h_a(-1) =
  sum_j (-1)^j (j+1)^2 e^{-j(j+2)a}), this needs a >= (1/3) log(4/p) roughly. One a serves all t, L, N, as W:(45)
  requires. c and C depend on (p, a) only, so they are cutoff-independent. HOLDS.
- Normalization of the positive part (CHECKED by me). The sufficient condition is
  limsup_L (t/L)^3 limsup_N V_p = 0 for every large fixed t (INPUT:525), with the same order of limits as W:(45)
  and P:164. At fixed t this says V_p = o(L^3), where the sum runs over about 3(L d_N)^3 links. INPUT:144 gives
  the matching initial target, o(d_N^{-3}) per square for a positive-density class of squares. The ceiling
  V_p <= C^2 D_{b/2} (W16) can have positive density, so it does not give the goal; INPUT:525 says so. HOLDS.
- Both upper limits for one construction (CHECKED by me). V_p, F and A are all computed on the same torus of the
  same matched construction, refinement first, then L. INPUT does not exchange limits. HOLDS.
- Fixed signal against a signal tending to zero (CHECKED by me). W:(45) is a fixed-signal statement (fixed a in
  lattice units). INPUT:537 states that a small fixed fraction of the ceiling may not be discarded without driving it
  to zero for the same a. INPUT:373 notes that an O(d_N^{-3-eta}) bound at fixed L, t suffices. Both match.
- Stopping rule (W20). Exact test: at fixed (p, a), let V_p^sq be the part of V_p from links e that close an
  elementary square whose four vertices touch no other revealed link (mask factor theta^3 (1-theta)^16, W19),
  restricted to j = 1 in (8) and to theta in a fixed subinterval of (0, p), with the outer law omega_S of (11).
  If limsup_L (t/L)^3 limsup_N V_p^sq > 0 for arbitrarily large t, then (11) cannot prove W:(45) at that (p, a).
  Scope: a failure of one method (K3 type) at that (p, a). It is not a counterexample to W:(45) or to F: the bound
  -log A <= 2EF can be strict (W18), and the signed route (2), (7) is not covered (INPUT:15, 387).
- My scaling estimate (ARGUED, not a proof step). Without the old pins, the connected correlation of two plaquette
  characters at lattice time separation t d_N/2 behaves like (t d_N)^{-8} up to logarithms (dimension-4 operators).
  The isolated-square part then sums to about L^3 d_N^3 (t d_N)^{-8} -> 0. For weak 4D U(1) the single-plaquette
  angle is gauge invariant with a dimension-2 field, giving about (t d_N)^{-4} per square and L^3 t^{-4} d_N^{-1} -> 0
  in total. So the first proposed test is expected to pass for Wilson and for the abelian comparator alike. Any
  extensive cost must come from large components or from the conditioning on all old pins, which INPUT:387 names as
  the decisive question.
- Status of the line (CITED test-registry.md, last Rejections row; CITED Pc:426, P:170). Line F is closed for this
  allocation after the failed repair of row 2509. A full proof of W:(45) would place C_j in the noise interval
  [0, tau_0] and would not suffice for A or for a gap. INPUT:20 states the second point ("Even a complete W bound
  would leave an interval to pay on A"); it does not mention the closure. Acting on priority 1 therefore means
  reopening a closed line. That is a governance decision for the lead and owner, not a mathematical verdict.

### 4.2 Priority 2: A:(39)-(44) through (3) and (4a) (INPUT:16, 218-246, 589)

- Quantifiers on ceiling and prefixes (CHECKED by me). (4a) with A's quantifiers reads: for every eps > 0 there are
  K(eps) and arbitrarily long prefixes on which all but eps J indices j satisfy I_{s_0} <= K and
  (E_s)_+ <= K (s/t_j)^{3-gamma} for s_0 = ceil(t_j) <= s < s_* (s_* >= t_j^4). Then on those indices
  C_j <= M(eps) := 2K(1 + 1/(8(1-2^{-gamma}))) + 2K_39 + 2C_a t_*^{-a}, with K_39 the constant of A:(39). So
  rho_J((M(eps), inf)) <= eps on those prefixes, which is A. INPUT states the per-tolerance K at INPUT:236 for (4) and
  "on the same good scales" at INPUT:231; for (4a) the same reading is implicit. HOLDS as a sufficient condition.
- Fixed tolerance with a cutoff-independent ceiling (CHECKED by me). (4a) is posed on the limit cylinder law mu_t
  (after refinement and L -> infinity), so M(eps) has no cutoff dependence, provided A:(32) and A:(39) hold with
  constants independent of j and s (CITED A:637, 778; Ac:238 places them in usable fragment (d), conditional on
  BUILD (1126), the (546)-proof bound and S). HOLDS conditionally.
- Radiation (CHECKED by me; ARGUED for the physics). A constant radiative coefficient has bounded C_j and is
  expected to pass (4a) (thermal-cube information O(1) by scale invariance; seam growth at most area-like). INPUT:236
  says "A constant radiative coefficient could pass this test, as it should for A." The brief does not require A to
  separate radiation. Consistent.
- Strength. (4a) implies A; A does not imply (4a) as scalar conditions (a shared label of large entropy has large
  I_{s_0} with T_j = 0). The known separator bound E_s <= TC(XY) <= 8Cts^2 (from A:(41) at A:806) misses (4a) by
  about t^3 at s ~ t. No reduction is claimed by INPUT (INPUT:236: "(4) is an unproved strengthening").
- Kill test scope (CHECKED by me). "If the thermal cube or a merger grows beyond its budget on too many scales, stop
  the proposed absolute summation" (INPUT:16) kills only the absolute summation (4a); the single-site test of (4)
  can fire on a zero-density example (shared fair bit), and INPUT:244 says (4a) was chosen to avoid that.

### 4.3 The B diagnostic (9) and the split (INPUT:17, 412-444)

- Uniform deficit over both endpoints (CHECKED by me). (ii) fixes one delta for all 0 < l < M, with k, eps allowed
  to depend on (l, M). B4 gives limsup_J rho_J([l,M]) <= 1 - delta for every band: one deficit. HOLDS.
- Compatible extraction (CHECKED by me). (9) uses periods b, 2b, 4b on one mesh with one beta_N (INPUT:414), so
  x_j and x_{j+1} come from the same construction; across all j one diagonal extraction is needed, as INPUT:40
  requires ("Use one extraction"). BUILD:14791 (CITED, in an ARGUED paragraph of BUILD) is the reason not to compare
  adjacent meshes; the citation is accurate. HOLDS.
- Hidden assumption excluding radiation (CHECKED by me). None. (9) cancels a pure m^{-4} term exactly (B2), so a
  radiative profile gives R = 0. (i) excludes oscillation, not radiation. The whole radiation exclusion sits in (ii),
  stated openly; INPUT:17 and 444 say that none of the scanned methods supplies it.
- Strength. (i) + (ii) is strictly stronger than B as scalar conditions (B5). INPUT:442: "no proof of a weaker overall
  requirement". Not a reduction.
- Recommendation (INPUT:444, ARGUED): do not start another B proof attempt on the strength of (9). Scope: a research
  choice about this diagnostic; it rejects no line.

### 4.4 S:(21) through (5) (INPUT:18, 306-321)

- What holds: the incidence bijection and the three-bubble example (S2, S3), the Laurent bookkeeping (S5, S6).
- What is open: (5) itself, the locality and linearity of prepared poles in the lift, the analytic extension of the
  bare estimates to child poles (Sc:528-534 item 1), and (21). INPUT:321 says "Neither its full analytic proof nor
  (5), still less (21), follows from the six orders." Kill test scope (INPUT:319): a mismatch after summing a fixed
  marked class kills the factorization (5) only; only a mismatch surviving all required sums would refute (21).
- Infrared content: none (INPUT:321). Consistent with Sc section 8 and section 12.

### 4.5 Verdicts on the recommended tests

| Test | INPUT | What is asserted | Verdict |
|---|---|---|---|
| W, priority 1 | 15, 537, 589 | estimate the omega-weighted square variance (8) inside the positive sum (11) at fixed small p; stop rule W20 | supporting derivations HOLD (W8-W20); the estimate is OPEN; the stop rule is correctly scoped to (11) at one (p, a) |
| A, priority 2 | 16, 238-246, 589 | price the signed seams (3) with the start-late bound (4a) on A's cylinder law | (4a) => A HOLDS conditionally on A:(32), A:(39); (4a) itself OPEN |
| B, diagnostic only | 17, 412-444 | three periods on one mesh (9); split (i) + (ii) | identities and the implication HOLD; (i) and (ii) OPEN; the advice not to start a B attempt on (9) is a research choice |
| S, separate | 18, 306-321 | tag outermost counterterms, sum compatible orders, compare with (5) | incidence and the three-bubble count HOLD; (5) and (21) OPEN |
| Decision | 589 | W first, A second, B diagnostic, S separately | ARGUED ranking, not a theorem; I give no verdict on the ranking; the F-line closure (section 4.1) is a fact the ranking omits |
| RESULT counts | 591 | 26 manuscripts, 10 traces, 28 approaches, 2 to try (plus S) | counts CHECKED (section 0) |

### 4.6 Common checks asked for every question (CHECKED by me)

- Full trace: M(b), Tr R = M(b/2)/sqrt(M(b)) and the partition functions in (9) are full traces over all physical
  states with multiplicity (INPUT:36-37, 490, 414). No truncation to low states except the explicit, controlled one
  in W17.
- Aspect ratios: every density uses (b/n)^3 -> (t/L)^3 with t and L fixed during refinement (INPUT:40, 373, 525).
- Matching: the matched family of BUILD is used conditionally throughout; INPUT asserts nothing about matching.
- Same-coupling cancellation (INPUT:40): D_b at one coupling, (9) at one beta_N for b, 2b, 4b; the ||T|| factors cancel exactly
  (B1). Different meshes are not compared (INPUT:412).
- Dimension: 16 = 2^4 in (9) (four-dimensional dilation), 8 = 2^3 children in (3), degree 6 and 16 off-edges in
  (8) and W19 (three-dimensional rows), density in (t/L)^3. Each is dimension-specific (section 5, 5-D row).
- Order and uniformity of limits: refine, then open space, then count scales, as P:51; c, C depend on (p, a) only;
  A:(39) is uniform in j and s (CITED); (542) is uniform in N (CITED, unexamined). No step of INPUT exchanges limits.

## 5. Controls

INPUT claims no discriminatory step. It uses two controls itself as rejection tests (INPUT:589): a product of
weakly correlated cells (against geometric deletion arguments for W) and a finite positive radiation profile
(against deducing B from positivity and dyadic scaling). Both uses are correct (CHECKED by me): for a product of
independent cells the affinity multiplies, A = prod A_cell, so -log A has positive spatial density and W:(45) fails
there; and a constant positive profile has R = 0 and satisfies every positivity and dilation identity used (B6). The
table gives, for each proposed step, the first hypothesis that fails or the expected outcome. Comparator entries
are scope tests only (missing hypotheses noted).

| Control | (11) chain (W) | (8) isolated-square test | (3)/(4a) on A | (9) and split (i)+(ii) on B | (5) on S |
|---|---|---|---|---|---|
| Maxwell (continuum, noncompact) | first failure: bounded likelihood (no c > 0 for heat noise on R); compact-group and trace inputs absent | not defined without a compact link group | no matched family; scope only | constant C: (i) passes, (ii) fails first | no NOV recursion; scope only |
| weak 4D U(1) (compact lattice, Coulomb phase) | all hypotheses hold; the inequalities hold verbatim; Wc section 5 argues F holds, so no separation | expected to pass (dimension-2 plaquette angle, total about L^3 t^{-4} d_N^{-1} -> 0; ARGUED) | constant C; expected to pass (A holds) | (ii) fails first (R = 0 on a constant profile) | not applicable |
| weak 5D SU(2) | hypotheses hold with 4-D rows (degree 8, mask factor theta^3(1-theta)^24, density (t/L)^4); no separation | expected to pass (ARGUED) | 4-D normalizations of (3) change (16 children, t^4/s^4) | 4-D dilation 16 is wrong in 5-D (it is 32: 33/32 - 1 - 32/1024 = 0); with 5-D definitions a constant profile again fails (ii); noncommutativity alone does not give (ii) (Bc:756, cited at INPUT:444) | not applicable |
| coexistence twins (Pc:152, 412-423) | holds for each twin; F has no selective content (Pc:423) | no separation expected | both pass if C is bounded | the gapless twin fails (ii) first | not applicable |
| spectator (YM times a decoupled free field) | reports see only gauge links; the spectator does not enter I(X;Z); W is blind to it | blind | spectator adds a constant to C; A unaffected | total C >= C_free > 0 constant: (ii) fails although the YM factor may be gapped; B concerns the whole theory's coefficient | not applicable |
| thin slab | (t/L)^3 assumes three opening sides; normalization fails first | as for 2-D/3-D effective theories | normalization fails first (8 children assume 3 open sides) | dimension of the dilation fails first | not applicable |
| matter with a weak IR fixed point | holds where the lattice action is reflection positive; no separation | expected to pass | constant C at large t; passes | constant C at large t: (ii) fails first | not applicable |

Conclusion of the controls (CHECKED by me, with the ARGUED physics entries marked): none of INPUT's tools separates
Yang-Mills from the radiative comparators. The only place where a separation could enter is (ii) of the B split,
which every radiative comparator fails by design and which is open. INPUT says this at INPUT:442-444 and 589.
W and A are not expected to separate radiation and are not required to.

## 6. Reductions, imported claims and dependencies

### 6.1 Reductions (brief: retained B0, old input O, new obligations N, conclusion C0)

| Line | B0 (retained) | O | N | C0 | N => C0 | O => N | evidence that N => O fails | status |
|---|---|---|---|---|---|---|---|---|
| W | matched family at fixed mesh; (542) only for uniformity | W:(45) | limsup_L (t/L)^3 limsup_N V_p(a) = 0 for one (p, a), every large t | F | HOLDS (11) | not shown | toy only: W18 (F extensive while -log A -> 0); nothing on the Wilson class | sufficient condition, no reduction |
| A | A:(32), A:(39) (Ac fragment (d)) | A | (4a) with per-tolerance K on prefixes | A | HOLDS (A5, 4.2) | not shown | scalar only: large shared entropy with T_j = 0 | sufficient condition, no reduction |
| B | (9) at fixed mesh, ordered limits, one extraction | B | (i) and (ii) | B | HOLDS (B4) | fails as scalar conditions (B5) | B5 is a scalar profile, not shown realizable on the Wilson class | strictly stronger as scalar conditions; no reduction |
| S | NOV bare recursion, (14) (analytic part ARGUED per Sc:528-534) | (21) | (5) for every cut, then recursion | (21) | ARGUED by INPUT, not proved | not shown | INPUT:315: it might be stronger than S demands | proposal |

No line contains a proved strict weakening. Under PLAN dispatch rule 2 (P:252) and FINISH rule 13(d) (T-05 in the
test registry) none of these counts as progress. INPUT claims none. Witness compatibility of A and B: PLAN's
verified implication (P:66-72, Pc section 1.2) needs A and B proved on one extraction; neither is proved, so it does
not apply. A gap conclusion would still need the full premises of Theorem 1731 and the separate premises on
characters, nontriviality and field identification (P:74). INPUT verifies no part of the construction or of (S);
it states only conditional consequences.

### 6.2 Imported claims, at the scope used

| Import | Where INPUT uses it | Status |
|---|---|---|
| BUILD (542): log M(B/2) <= C Q L^3 for t > 2Q, L > Q, uniformly in N (CITED R:95, BUILD line 9032) | W16 uniformity in refinement; W17 at b/4 (t > 4Q) | not re-derived by INPUT, R, Rc or me; an unexamined dependency for those two uses only; (10)-(11) themselves do not need it |
| A:(32), A:(39) | A1, A5 | CITED; Ac:238 usable fragment (d), conditional on BUILD (1126), the (546)-proof bound and S |
| P:66-74 and Theorem 1731 (BUILD:55128) | A6 | CITED; Pc section 1.2 checked the implication with the presentation repair at Pc:93-96 |
| B:(48) infimum without minimizer | B7 | CITED B:805, 816 (proof ends "without claiming a minimizing law"); matches |
| W section 10 template value rho = 2r_0/(1+r_0^2) | W5 | CITED, not re-derived |
| Rc converse covariance test (Rc:89-101, cited at INPUT:527) | W17 | PROVED in Rc; I checked its displayed steps (test of joint minus product against v b, conditional independence of the noise given Y, nonnegative summands, b = sgn(N_ij - delta_ij)) and agree |
| BUILD:14791 (mesh ratios diverge) | motivation for one-mesh periods | accurate citation; not load-bearing |
| S, Sc sections 4, 10, 12 | S1-S4 | CITED; consistent |
| OpenAI December manuscripts and traces | method inspiration only | not load-bearing (INPUT:28, 326). Data spot checks: T9 lines 31-71 contain the simultaneous pin test, vertex elimination with a linear coefficient and a next-pin first moment as INPUT:330 describes; M2 lines 471-508 contain the filtration of conditions and a determinant per level as INPUT:214 describes. I did not audit any other citation. |

Unexamined dependencies: (542) for the two uses above. Nothing else that a stated conclusion of INPUT needs is
unexamined.

## 7. Lean record (exact constants; Lean 4.36.0 kernel on the Mac mini)

File: ~/ym4d-lead/check-2511/work/Check2511.lean (257 lines in run 1; run 2 after one fix), my own file, written
before I read AUTH/check.py. Encodings differ from check.py (integer scaling, Nat-coded Q8 table, Z^3 edge list).
Copied to "(SSD)/lean-replay/check-2511/" on the Mac mini with a lean-toolchain file pinning
leanprover/lean4:v4.36.0 (`~/.elan/bin/lean --version` in that folder: "Lean (version 4.36.0, ...)").
Memory before each run (memory_pressure): "System-wide memory free percentage: 71%".
Command: `~/.elan/bin/lean -j1 -M 4000 Check2511.lean`. Plain `decide`, `omega`, `simp only`, `rw`, induction;
no native_decide, no sorry in the source (grep: only the header comment mentions them).

Run 1 (log work/check-1.log, file SHA-256 173738a04b445b2c62882a1e9bab125433c0244471b2d0006b5eb4486adcae46): FAILED,
exit 1. `masks_enum`, stated over one list of 256 codes, stopped with "maximum recursion depth has been reached";
Lean's error recovery then reported that theorem as depending on sorryAx. All other theorems passed.
Run 2 (log work/check-2.log, file SHA-256 7bd8edc60352a5e7ed7e1f717a94a98e5dd9236eed404f1af8e39f115689159b): the
same 256 cases as a nested 16 x 16 count; exit 0; 34 theorems; 0.66 s. `#print axioms` output, verbatim:

```text
'Check2511.dilation_cancels' depends on axioms: [propext, Quot.sound]
'Check2511.dilation_literal' does not depend on any axioms
'Check2511.x_difference' depends on axioms: [propext, Quot.sound]
'Check2511.x_next_factor' does not depend on any axioms
'Check2511.y_cross' depends on axioms: [propext, Quot.sound]
'Check2511.local_constants' does not depend on any axioms
'Check2511.three_period_local' depends on axioms: [propext, Quot.sound]
'Check2511.pc_sandwich' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2511.constant_profile' depends on axioms: [propext, Quot.sound]
'Check2511.ex_mean_zero' does not depend on any axioms
'Check2511.ex_positive' does not depend on any axioms
'Check2511.ex_marginal' does not depend on any axioms
'Check2511.ex_return1' does not depend on any axioms
'Check2511.ex_return2' does not depend on any axioms
'Check2511.ex_returnA' does not depend on any axioms
'Check2511.ex_value' does not depend on any axioms
'Check2511.ex_contraction' does not depend on any axioms
'Check2511.masks_enum' does not depend on any axioms
'Check2511.masks_formula' does not depend on any axioms
'Check2511.orders_total' does not depend on any axioms
'Check2511.orders_pairs' does not depend on any axioms
'Check2511.bubbles_intersect' does not depend on any axioms
'Check2511.q8_identity' does not depend on any axioms
'Check2511.q8_inverse' does not depend on any axioms
'Check2511.q8_assoc' does not depend on any axioms
'Check2511.q8_noncomm' does not depend on any axioms
'Check2511.chi_orth' does not depend on any axioms
'Check2511.chi_conv' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2511.chi_root' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2511.q8_variance' does not depend on any axioms
'Check2511.offEdges16' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2511.R_example' does not depend on any axioms
'Check2511.split_step' depends on axioms: [propext, Quot.sound]
'Check2511.split_telescope' depends on axioms: [propext, Quot.sound]
```

What these theorems certify (each against a claim in section 3): dilation_cancels, dilation_literal (B2);
x_difference, x_next_factor, y_cross (B1); local_constants, three_period_local (B3); pc_sandwich (section 2);
constant_profile (T2); ex_* (the 800/841 sign example of INPUT:546 from its defining rationals: zero mean,
positivity, marginals, returns 5, 10 and 29/4, the value 800/841 < 1, and E_pi w^2 = 4662/6480 <= 1, i.e. K^2 <= K);
masks_enum, masks_formula (225/30/1 of INPUT:547); orders_total, orders_pairs, bubbles_intersect (S3);
q8_identity, q8_inverse, q8_assoc, q8_noncomm (the table is the quaternion group, non-commutative); chi_orth,
chi_conv, chi_root (the 1/(j+1) convolution and root-conjugation constants used in (8), W12); q8_variance
(1/50331648 = 1/(3 * 8^8)); offEdges16 (W19); R_example (Tr R = 9/7 > 1 = ||R||_HS, det R > 0); split_step,
split_telescope (B4). The real-variable steps (limits, logarithms, square roots, integrals, the Russo-Margulis
formula, the exit count) are written proofs in section 3, not kernel checks.

## 8. Numerical guide (no proof role)

My own script ~/ym4d-lead/check-2511/work/guide.py, output work/guide.log, run with nice -n 10 and one BLAS
thread (maximum resident set 36 MB, 1.1 s). It does not import or copy AUTH/check.py, and it uses random instances
rather than AUTH's fixed ones. All items passed:

- (a) Q8 square, exact: with quaternions as 2x2 Gaussian-integer matrices and all 8^4 vertex gauges, the averaged
  four-link density equals 1 + (1/8)^4 chi(U) chi(V) for every U; the mixture variance is exactly 1/50331648.
- (b) Toy rows (40 random symmetric T with positive entries and R = T^2 normalized, 2 or 3 binary edges, ring of four slices, random channels with
  likelihoods in [0.4, 1.6]): F(empty) = 0; F monotone; F <= 2 log Tr R; H_r = F - 2KL <= F; exact I(X;W_S) <= H_r;
  the (6) variance form equals the Q - q^2 form; c <= q, sqrt(Q) <= C; and every increment satisfies
  E_omega B_e / C^2 <= F(S+e) - F(S) <= E_omega B_e / c.
- (c) The seam identity (3) with three children and the two-child increment formula on 50 random laws.
- (d) The compression inequality of INPUT:529-531 on 500 random PSD matrices.
- (e) The Russo-Margulis identity, in exact rationals, for 20 random set functions on four links.
- (f) R = [[5,2],[2,4]]/7 with three channels of my own: monotone F below 2 log Tr R at each step.
- (g) The greedy discard lemma of the A+B argument on 300 random bad sets: removed <= #bad/lambda, all offenders
  removed.
- (h) Rare copied label: 2 log J = 5.157, 10.013, 20.000 against V/2 = 5, 10, 20, with -log A = 1.4e-2, 9.1e-5,
  4.1e-9 at V = 10, 20, 40.

## 9. Outcome classification, usable fragment, first remaining obstruction

- Counterexample to the target: none (INPUT offers none; I found none).
- Proof error: none in INPUT's derivations. One presentation defect, inherited from P:72 and already recorded at
  Pc:93-96: INPUT:45 counts grid points in "half-open" intervals; an open left endpoint can lie outside the forbidden
  set. Repair: count open-interior grid points, ceil(l) - 1 >= l/2 for l >= 2. The conclusion is unchanged.
- Failure of one method: INPUT records failures of transplanted proof styles, each with a toy counterexample that I
  re-derived (T1-T8, A4, B6): zero-mean dilation filters against a constant profile (INPUT:162); rank without weight
  (174); separate favorable orders, XOR (182); the insertion decoder version, mixture KL -> 0 (200); proofs of (4) from
  single-child information, swap example (236); parameter counting without degree control (262); modular deletion
  (469); reordered projections (481). Each is scoped to a proof style, not a target. Correct as scoped.
- Open steps: W:(45) (the density of V_p at one fixed (p, a), or any other proof); A ((4a) on A's cylinder law, and A
  itself); B ((i) and the exit input (ii)); S ((5), the analytic part of (14), (21)).

Exact usable fragment (by hypotheses):
(a) At fixed mesh, for the positive transfer matrix with a compact link group and fixed heat noise with
    p >= 1 - min h_a: (*), (1), (2), the cost identity, (6), (7), (8) for isolated squares, (10), (11) with the
    ceiling V_p <= C^2 D_{b/2}, and the stopping-rule logic W20.
(b) Adding BUILD (542) at b/4: the fixed-box equivalence W17 (a re-derivation of the R/Rc criterion, no new
    content at fixed aspect, as INPUT:533 says).
(c) Adding A:(32) and A:(39): (3), the two-child formula, and (4) or (4a) => bounded T_j => a cutoff-independent
    ceiling for C_j on the same scales.
(d) At fixed mesh and after the ordered limits on one extraction: (9), 12(6 - e_m) = lambda g_m, the three-period
    combination, and (i) + (ii) => B with one deficit.
(e) The A+B counting (with the Pc repair) and the S incidence bijection.
None of (a)-(e) bounds C_j, the information density, or any equivalent quantity on the matched Wilson family.

First remaining obstruction on INPUT's recommended route: one fixed (p, a) with
limsup_L (t/L)^3 limsup_N V_p(a) = 0 for every large t, that is, the omega_S-weighted variance of the conditional
mean of a newly revealed noisy link across the time bridge, summed over all links and all mask components, must be
o(L^3), including large components and the conditioning on all old paired reports. The isolated-square j = 1 term
that INPUT tests first is expected to vanish in density (section 4.1, ARGUED), so a pass there decides nothing. At
the record level the first unproved step is unchanged: W:(45) itself (as in Rc:541-545), with A, B and S:(21) open.

Items the lead might act on, with exact scope:
1. Priority 1 (W) targets line F, which test-registry.md records as closed for this allocation (rejection row 2509).
   Reopening it is a governance decision. Even full success gives F only: not A, not a gap (P:170, Pc:426), and no
   selective content against the radiative controls (Wc section 5; Pc:423).
2. The W stopping rule, if it fires, kills (11) at that (p, a) only (K3 type). It must not be logged as a refutation
   of W:(45), of F, or of the signed route (7).
3. The A stopping rule kills the absolute summation (4a) only.
4. The S stopping rule kills the factorization (5) only; only a mismatch surviving all required sums refutes (21).
5. "Do not start another B proof attempt on (9)" (INPUT:444) is a research choice; it rejects nothing.
6. No rejection entry for test-registry.md arises from this check. INPUT's own tests are not yet applied.

## 10. Public work used

Russo (1981) and Margulis (1974) formula for derivatives of finite Bernoulli averages; Jensen's inequality; Fano's
inequality; Bhattacharyya coefficient and the Hellinger/total-variation bounds; Schur product theorem; Peter-Weyl
theory and the SU(2) characters chi_j with chi_j * chi_k = delta_jk chi_j/(j+1); the heat kernel on the unit
3-sphere with eigenvalues -j(j+2); character table of the quaternion group; Osterwalder-Seiler (1978) reflection
positivity and Luscher (1977) positivity of the lattice transfer matrix (used for T >= 0); Prokhorov compactness for
B:(48); the Zimmermann forest formula (context of S:(21)); Banks-Zaks fixed points (control example). The problem
statement is Jaffe-Witten's. No novelty or credit assessment is made.

## 11. Provenance and limits of this check

One session of Claude Opus 5.5, max reasoning effort; not the author; a different model and provider from INPUT.
I derived the verdicts from the primary files before reading any verdict on INPUT; I read AUTH/check.py only after
my derivations and did not run it. No repository was edited; nothing was committed, pushed or posted. Files:
~/ym4d-lead/check-2511/check.md (this file); work/Check2511.lean, work/check-1.log, work/check-2.log,
work/guide.py, work/guide.log, work/guide.time; on the Mac mini "(SSD)/lean-replay/check-2511/" (lean-toolchain,
Check2511.lean, check-1.log, check-2.log).
Not verified by me: BUILD (542) and the BUILD construction; W section 10's template value rho; the A, B and S plan
statements beyond the lines INPUT uses, which I took at their checked scope (Ac, Bc, Sc); manuscript citations
beyond the two data spot checks; the 15-word quotation limit beyond a search for quotation marks (none in INPUT).
The physics entries in the controls table and the scaling estimate in 4.1 are ARGUED. Real-variable steps are
written proofs, not kernel checks.

RESULT: Check 2511 (Claude Opus 5.5, not the author) of row 2510. HOLDS (re-derived by me): every derivation and CHECKED fact of INPUT, namely the noisy-row chain (*), (1), (2), (6), (7), (8), (10), (11) with the ceiling V_p <= C^2 D_{b/2}, the fixed-box consistency (conditional on BUILD (542)), (3) and (4)/(4a) giving a cutoff-independent ceiling (conditional on A:(32), A:(39)), (9) with 12(6 - e_m) = lambda g_m, the B split (i)+(ii) => B with one deficit, the A+B reconstruction, the S incidence count and all toy examples; exact constants in my own Lean 4.36.0 file (34 theorems, standard axioms only; run 1 failed on recursion depth and was re-encoded). FAILS: none; no counterexample and no proof error, only the presentation defect at INPUT:45 already repaired at Pc:93-96. OPEN: all four recommended tests and their targets (W:(45) via (8), (10)-(11); A via (4a); B via (i)+(ii); S:(21) via (5)); none is a strict reduction, and no tool separates Yang-Mills from the radiative controls except the open exit input (ii). Priority 1 aims at line F, which test-registry.md records as closed for this allocation (row 2509), and a proof would give F only, not A or a gap. First unproved step: one fixed (p, a) with limsup_L (t/L)^3 limsup_N V_p(a) = 0 for every large t, that is W:(45) itself.
