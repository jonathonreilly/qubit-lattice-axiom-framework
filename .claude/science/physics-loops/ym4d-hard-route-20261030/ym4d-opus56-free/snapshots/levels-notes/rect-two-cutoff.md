> Row 2637, snapshot of 2026-12-24T15:40Z of a run that is still going. Author: Claude Opus 5.6 at max effort. NOT CHECKED by another model.

# rect-two-cutoff: comparison of two lattice spacings on tori with unequal sides

Author: worker (Claude, Opus 5.6). Started 2026-12-24. Written as the work goes on.
STATUS: complete (sections 0-12); one own second pass (section 12); NOT refereed. Everything here is RELATIVE to the text
(OpenAI, "Continuum Yang-Mills theory", 15 Nov 2026, canli/nov15-text/cym.txt, quoted [p.N, l.M]) and to the numbered hypotheses H0-H10 of section 1.
Four small finite checks were run (section 12; scripts in work/notes/rect-two-cutoff/); they test identities, combinatorics and recursions, not the analytic estimates. No novelty claim.
RC (R10) states the weaker version (9.1) in sketch form, with the same exact reduction to the cube of the shortest side; the two files were written independently.

Short names: TC = canli/canli-two/TWO_CUTOFFS.md; ML1 = canli/canli-two-periods_ML1_PROOF/ML1_PROOF.md; BP = canli/canli-continuum-transfer_B_PROOF/B_PROOF.md;
R1 = canli/canli-two-ref/two-cutoffs_referee1_REPORT.md; CK = drafts/check-2619.md; RC = work/notes/rect-construction.md (another worker's audit).
Labels: PROVED = complete argument here (relative to the hypotheses H0-H10); CITED = file and line; ARGUED = a step is missing, named.

## 0. Result

Notation. A torus T has sides R_1,...,R_4; V(T) = R_1R_2R_3R_4; l(T) = min R_i (shortest side). Z_b(T/a_N) is the Wilson partition function (product probability
Haar measure) on the lattice of spacing a_N, 1/a_N = L_1...L_N, at bare coupling b. a_K = e^{-s_K}. "Admitted": every R_i divisible by 4 and l(T) >= l_adm.

**Theorem R.** Let G be compact, connected, SIMPLY CONNECTED and simple, with a fixed faithful unitary representation, and fix a schedule S* (H10 below, bbar large enough).
There are an odd integer B and a length l_adm, and for every D < 2 there are constants C, K_1, all depending only on G, the representation, the schedule and D, such that:
let N >= K >= K_1; let T_* be an admitted torus (the reference torus); let |h - bbar| <= r_b/2 and let b_N, b_K be the bare couplings at depths N, K whose trajectories on T_* end
at h; let T_1,...,T_J be tori with all sides multiples of 4B and >= l_adm, and c_1,...,c_J real numbers with
      sum_j c_j V(T_j) = 0.
 (i)  If l(T_*) >= C s_K and C max_j V(T_j) a_K^D <= 1, then
      | sum_j c_j log Z_{b_N}(T_j/a_N) - sum_j c_j log Z_{b_K}(T_j/a_K) |  <=  C sum_j |c_j| V(T_j) a_K^D .
 (ii) If only l(T_*) >= l_adm, the same holds with a_K^D replaced by a_K^D + e^{-l(T_*)/C} in the condition and in the bound.
C does not depend on N, K, J, the tori, the c_j or h. The tori T_j may be as small as l_adm: no condition links their sides to K; only the auxiliary reference torus has to be >= C s_K.
[A weaker version, with l = min(l(T_*), l(T_1), ..., l(T_J)) in place of l(T_*), follows from sections 2-8 without 5.4: section 9.1. It already contains the statement of the task.]

**Corollary (the statement of the task).** Let u, L be two multiples of 4B, >= l_adm (u <= L is not needed), V = uL^3, C V a_K^D <= 1, and let the reference torus have shortest side >= C s_K:
e.g. a cube of side R >= C s_K, or, if min(u,L) >= C s_K, the torus (u,L,L,L) itself. Then for p_N(u,L;b) = 2 log Z_b(u/a_N;(L/a_N)^3) - log Z_b(2u/a_N;(L/a_N)^3):
      |p_N(u,L;b_N) - p_K(u,L;b_K)| <= C V a_K^D.                                                       [c = (2,-1), volumes V and 2V.]
For every integer k >= 1 with C k V a_K^D <= 1 (k need not be bounded):
      | [log Z(ku;L^3) - k log Z(u;L^3)]_{N,b_N} - [same]_{K,b_K} | <= C k V a_K^D .                    [c = (1,-k), volumes kV and V]
Theorem A of TC is the case c = (16,-1), sides M and 2M.

**Corrections to the statement of the task.**
 1. "+ (exponentially small in u)" must read "+ C V e^{-u/C}" if the reference torus has shortest side u: the finite-size error is per unit volume, and V = uL^3 is not bounded by a function of u. In the range u >= C s_K it is
    absorbed (e^{-u/C} <= a_K^2), so (i) has no second term. With a larger reference torus (shortest side R >= C s_K) there is no such term for any u >= l_adm, and the condition u >= C s_K is not needed.
 2. u <= L is not needed, k <= k_0 is not needed, |h - bbar| <= eps(u) can be relaxed to |h - bbar| <= r_b/2.
 3. Reference torus: any admitted torus is allowed, and only its SHORTEST side matters: the trajectory of T_* is exactly the trajectory of the cube of side l(T_*) (Prop. 2.3). So
    "the cube of side u" and "the torus (u,L,L,L)" are the same choice. The best choice is a cube of side R >= C s_K.

**Answers to the eight points.**
 | point | where | result |
 |---|---|---|
 | (1) ML1, P1 for two shapes | section 2 | the coupling and all labels of diameter < l(T)/4 on T are EXACTLY those on the cube of side l(T); ML1(a),(b),(d), P1 then follow from the cubic case, error theta_m(l), l the smaller of the shortest sides |
 | (2) scalar | sections 3, 5.4 | |v_0(T) - v_0(T')| <= 2 Lambda(l) <= C e^{-l/C} at each depth; only new input: Poisson sum on an unequal mesh, long labels at one root. Between the depths the difference is O(a_K^D) (5.4) |
 | (3) Lemma 3/3' | section 4 | reduced exactly to cubes; full corrected proof for cubes written out |
 | (4) filling lemma | section 6 | true, with a new elementary proof; shape and topology of U irrelevant because only scales <= C a^{-1/2} << shortest side are used |
 | (5) chessboard | section 7 | unchanged: axis by axis, each axis has its own even number of tiles |
 | (6) Props 8, 9 | section 8 | hold with v = V(T); written out completely |
 | (7) simple connectedness | sections 6, 10 | used once: a Lipschitz loop S^1 -> G must extend over the disc (3-cells of the filling); for U(1) the filling lemma is false (monopole loops) |
 | (8) finite families | section 9 | proved, for arbitrary c_j with sum c_j V_j = 0 |

## 1. Conventions and the numbered hypotheses about the text

### 1.1 Geometry
Spacings a_0 = 1, a_{m-1} = L_m a_m (L_m odd, >= 3); s_m = log(1/a_m); bh_m = bbar + b_1 s_m (hatted reference coupling), b_1 = 11C_A/(24 pi^2). Sum_{j<m} a_j <= 3/2.
On T the lattice of level m is prod_i a_m Z/R_i Z, with n_i = R_i/a_m sites on side i. Step m -> m-1 has n_c = prod_i R_i/a_{m-1} output cells. Distances are maximum norm,
native units, on the torus. Q_R is the cube of side R.
H = signed permutations of the four axes (384 elements). An element h maps T to the torus hT with permuted sides. H_T = {h : hT = T}. For EVERY T the group H_T contains
the 16 axis reflections, in particular the inversion x -> -x; it contains a permutation of two axes only if the two sides are equal.

Labels of level m with complete support X (sites, all paths, tags, tests, histories [p.43-44, l.2408-2429]). Two notions of smallness for a length l >= 30:
 - X is **l-small** (as in ML1, 2.3)  if diam X < kap_m l/a_m,  kap_m(l) = 1/20 + (a_0+...+a_{m-1})/l, in [1/20, 1/10);
 - X is **l-local** (new)            if diam X < kas_m l/a_m,  kas_m(l) = 1/4  + (a_0+...+a_{m-1})/l, in [1/4, 3/10).
Both numbers kap_m(l) l and kas_m(l) l increase with l. So on every torus with l(T) >= l:  l-small => l-local, l-small => l(T)-small, l-local => l(T)-local.

**Lemma 1.1 (lifts).** Let l <= l(T). (a) An l-local label has one lift to Z^4 up to the periods, and diam of the lift = diam X. (b) Its connected ball cover number d_r(X) is the same
on T and for the lift. (c) A label that is "nonwrapping" in the text's sense (its complete image lies in the chart of radius < (shortest period)/10 about its anchor [p.44, l.2419-2421])
is l(T)-local; an l-small label is nonwrapping on every T with l(T) >= l. (d) If the output support X' of level m-1 contains the projection pi X of a fine support X
and X' is l-local (l-small), then X is l-local (l-small). (e) diam X >= D implies d_r(X) >= D/(3r).
Proof. (a) In coordinate i the points of X have pairwise circle distance < 0.3 n_i < n_i/3. Fix one point; all others lie within n_i/3 of it on one side or the other. For the extreme
points q, q' on the two sides the arc through the fixed point has length < 2n_i/3, its complement is > n_i/3, and d(q,q') < n_i/3, so d(q,q') is the length of the arc: X lies in an arc
of length < n_i/3 equal to its diameter. (b) ML1 Lemma 2.1 (lines 71-76): the projection of a cover gives one inequality; for the other, map each circle of n_i sites 1-Lipschitz
onto the arc [0,l_i], l_i <= n_i/2, by folding back the complementary arc (length >= l_i); this is done in each coordinate separately, so unequal n_i play no role. (c) Radius < l(T)/(10 a_m)
about the anchor gives diameter < l(T)/(5a_m) < l(T)/(4a_m). An l-small label lies within kap_m l/a_m < l(T)/(10a_m) of its anchor, which is a point of X. (d) ML1 Lemma 2.6: x = L pi x + rest,
|rest| <= (L-1)/2, so diam X <= L diam(pi X) + L - 1 < L_m (kas_{m-1} l/a_{m-1}) + L_m = kas_m l/a_m, because kas_m l/a_m - kas_{m-1} l/a_m = a_{m-1}/a_m = L_m; same for kap.
(e) ML1 Lemma 2.2: a connected union of d balls has diameter <= d(2r+1). QED

### 1.2 The class of densities on T
D_m(T) is the class (7.4) [p.44-45, l.2438-2536] at level m on T:  exp( v|Lam| - z A_base - sum_i 1_{G_{X_i}} I_i ) sum_{b adm} prod_{alpha in b} K_alpha, with the prescribed, period-free kernels
and arrays of level m, regular family E and forced family K, x = (E/delta_m, K/w_m), ||x|| the larger of the two norms of p.44-45 (cover numbers and distances of T).
One clause must be read differently when the sides are unequal. The text asks that E be "covariant under translations and H" [p.44, l.2467] and K "under translations and reflections"
[p.45, l.2487]. On T we ask:
  (Cov)  translations and H_T for all labels (for K: translations and reflections);
  (Hcov) the set of lifts of the l(T)-local labels of E AND of K, with their coefficients, is invariant under all of H acting on Z^4.
(For K the text writes "reflections" only. But incoming K's enter regular output labels, so covariance of E' under permutations needs that of K; the averaged rules do give it: "Incoming K-variants keep their transforming label lists"
[p.186, l.11229]. This wording gap of the text was noticed in RC, section 1; it is a point about cubes.)
"Zero affine Hessian" is asked, as in the text, of the nonwrapping labels; by Lemma 1.1(c) these are l(T)-local. On a cube Q_R the class D_m(Q_R) is the text's.

### 1.3 Hypotheses
 H0  (group) G compact, connected, simply connected, simple; r(U) = d_rep^{-1/2} ||U-1||_HS for a faithful unitary representation [p.36, l.1950-1961]: r <= 2, r(UV) <= r(U)+r(V), conjugation invariant.
 H1  (one step on T) For every admitted T the text's construction of the step m -> m-1 (sections 7-15, l.1941-11454) and of the Wilson start (Lemma 16.1, l.11460), evaluated by
     periodisation on T, are exact identities, and the bounds of Theorem 7.1 (l.2580) and of Theorem 19.1 on the complex ball (l.12809, 13069-13090, in the form of Assumptions 17.3, l.12136-12175) hold
     on D_m(T) with the constants of the cubic case, uniformly in T and N. That is: the normalised block kernel with noise coupling z_m sends the density with data (v_m,z_m,x_m)
     to the one with data
        z_{m-1} = z_m + alpha_m + e_m^T(z_m,x_m),  x_{m-1} = F_m^T(z_m,x_m),  v_{m-1} = L_m^4 v_m + w_m^T(z_m,x_m)   (w_m^T per output cell),
     F_m^T, e_m^T are holomorphic on ||x|| < 1, |z - z_0| < r_m (z_0 real in the band [bh_m/2, 2bh_m]), with ||F_m^T|| <= 1/4, |e_m^T| <= aa_m := bh_m^{-1/10+nu}; at the start v_N = 0, ||x_N|| <= 1/4.
     alpha_m and all prescribed arrays do not depend on T. The reset [p.186-189] on T is meant with the number eps_kin provided by Prop. 2.2 below.
     [Cubes: this is the text. Unequal sides: RC (R1), (R2), (R5) (line-by-line audit by another worker, finished today, "proved relative to the text", not refereed): no step uses equal sides except the isotropy of eps_kin,
     which is Prop. 2.2 here = Prop. 2 of RC (found independently in the two files).]
 H2  (stipulation S for all shapes) Every arbitrary choice of the construction is made once, on Z^4, by a rule that is translation covariant and commutes with H acting on ALL tori at once
     (rule on hT applied to hD = h(rule on T applied to D)), and is used at all periods and depths. An "average over H of transformed rules" [p.142-143, 186, l.11225] on T is |H|^{-1} sum_h h Rule_{h^{-1}T} h^{-1}.
     [ML1 section 1, lines 59-64, stipulates this for cubes; RC section 1 for all shapes.]
 H3  (supports) The support of a merged label contains the projected supports of all its constituents, and nothing non-local enters a label except the translation sums listed in ML1, rows 9, 12 (lines 120-134)
     and p.188. [Read-off 3 of ML1, line 211.]
 H4  (rooted sums) On the complex ball of H1, uniformly in T and N: sum_{i: o_i = x} e^{a d_r(X_i)} |F_i(1)| <= M_m <= 1 for the regular potentials F_i before their constants are removed, a = a_out > a_in.
     [Read-off 1 of ML1, line 207.]
 H5  The statements ML1(a)-(e),(c') and P1 for CUBES (ML1 sections 5-8, 12; BP Lemma P1, lines 214-222), with their own read-offs 1, 2 and stipulations S, S'.
 H6  (contraction on T) (13.1) [p.161], (15.6) [p.185] and the bound of K' [p.189] hold on the complex unit ball of D_m(T) with E or K set to zero separately, uniformly in T [read-off 3 of TC], and
     J_m >= 5, P >= 3, k >= 7, a_in >= 4 at all levels (or k = 6 with varpi^{-1} for varpi^{-2} in one term, R1 lines 61, 26-62).
 H7  (kernels of two depths) For some rho > 0 the metrics and arrays of depths N >= K differ at level m <= K by <= bh_K^{2nu}(1+K)(a_K/a_m)^rho in the exponential path norms. Objects on the cover: no torus enters.
     [TC Lemma 1, lines 46-52: metric proved with rho = 2; arrays rest on read-off 2; any rho > 0 suffices, R1 line 99.]
 H8  (reset with a small quadratic perturbation) The operations of p.187-189 may be applied with eps_kin A'_base replaced by a small quadratic perturbation of zero total clover. [Read-off 4 of TC, line 158.]
 H9  (block law) Range <= C(J_m+1)a_{m-1} per step, conditional independence for disjoint dependence regions, covariance under reflections [p.37-38, l.2058-2074; p.340, l.20342-20358]; the kernel
     depends on the depth only through its noise coupling z_m.
 H10 (schedule S*) S and S' of ML1 (sections 1, 12); (s2)-(s5) of TC lines 38-42 with these repairs [R1 lines 87-92, 97-103; CK A-E]: eta_j = 1/(10j) -> 0; 6C*_j, C_step(j), 2C_J(j) <= L(j)^{eta_j/2};
     post-L errors <= L_m^{-2}/10 and post-L kernel constants C_ker L_m^2 <= bh_m^nu; L_m^4 <= bh_m^{1/8}; aa_m <= 1/20, sum_m aa_m/r_m < 1/100, r_m >= 150; the period threshold C_L r_{m-1} a_{m-1} <= 1/J_m, R >= 30,
     20(2C_L r_{m-1}+1) <= R/a_{m-1} [p.196, ML1 line 63] is imposed on the SHORTEST side: this defines l_adm, enlarged so that eps(l_adm) = (20/17)U_0(l_adm) <= min(r_b/2, bbar/8, 1/10) and by the finite
     conditions of sections 5.4, 6, 7 (2.4 sum_j (6U_j+3theta_j)(l_adm) <= 1/3, l_adm >= 4B, l_adm >= 4 C_1 a^{-1/2}); (s5): varpi_0^2 >= C (log bbar)^{46}. All are lower bounds on L(j), delays, or lower bounds on bbar and l_adm.
Only H1, H4, H6 (and H2) say something new for unequal sides. H5, H7, H8 concern cubes or the cover.

## 2. ML1 and P1 for two shapes (point 1)

### 2.1 Locality of one step on a torus of any shape

**Proposition 2.1.** Fix N, m, a coupling z, a length l, and call an output or input label *distinguished* if it is l-small; if l = l(T) we may also take "l-local" throughout.
On every admitted T with l(T) >= l (with l(T) = l in the second case) the coefficient of a distinguished output label of the step m -> m-1, as a function of the links of its lift, is
      Phi(z, x^d) + eps Psi(z)   (regular),        Phi(z, x^d, eps)   (forced),                                                                          (2.1)
where x^d is the distinguished part of the input, eps the number used in the reset (15.9)-(15.10), and Phi, Psi and the list of distinguished labels do not depend on T.
The regular coefficients F_i before removal of constants, the numbers F_i(1) and the Hessians B_i of (15.7) of distinguished labels depend on (z, x^d) only.
Proof. This is ML1 Prop. 3.1 (lines 96-134); that proof is for cubes, and "small" there means l-small, so here is the argument again with the places where shape or the larger constant 0.3 could matter.
Three remarks. (i) A connected path, or a chain with jumps <= r/10, whose image is distinguished lies in a box with sides < 0.3 n_i; so it lifts, does not wind around ANY of the four circles, and it is closed on T
only if its lift is closed. (ii) All constituents of a distinguished label are distinguished: their projected supports lie in its support (H3), diameter is monotone, and Lemma 1.1(d) passes to the finer level.
(iii) Two distinguished sets inside one distinguished union meet on T exactly when their lifts (inside the lift of the union) meet, because the box of sides < 0.3 n_i is embedded.
Now the operations, in the order of ML1's table.
 1. Prescribed kernels, arrays, alpha_m: defined on the cover and periodised with lifted paths as labels [p.39, 48, 75-76]; a path label with distinguished image has one lift. r_2' and alpha_m are period-limit data.
 2. Gram matrix, source, windows, covariance, mean: entries of range <= C_L r; every side has n_i >= 20(2C_L r+1) (H10), so one lift contributes to each entry.
 3. Selectors, seeds, sectors, required products: tests within distance C_L r, all of them (also the negative ones) recorded in the support [p.135-138].
 4. Optional factors: a label carries its ordered positions, paths and tests; remote and hull rules are decided inside the support [p.138-145].
 5. Component integral: "This coefficient is determined by the recorded local data" [p.146, l.9015; p.147]; tag, noise and Haar laws are products.
 6. Connected logarithm: the Ursell coefficient depends on the overlap graph only: remark (iii); the clusters with a given distinguished union have distinguished members, absolutely convergent sum.
 7. Exclusions, indicator moves: labelwise on union supports.
 8. Low-order jets: finite cumulants of labels in hulls of radius C_L r; functions of z only.
 9. Laurent tensor T of (15.3), its lift and Bianchi step: a sum over all placements with the last argument at x. All its terms have span <= C_L r [p.180], so it is the same finite sum on every T; the lift T_0 is a
    fixed linear map on Laurent polynomials on the cover.
10. Constants F_i(1), and 11. Hessians B_i and clover subtraction (15.8): labelwise, on the lift. The subtraction is made for nonwrapping labels. If "distinguished" = l-small, all distinguished labels are nonwrapping on
    every T (Lemma 1.1(c)). If "distinguished" = l(T)-local, the wrapping test compares the maximum-norm radius of the lift about its root with l(T)/(10 a_{m-1}) [p.187, l.11291], the same test for all T with the same l(T).
12. Reset: eps enters through eps (response clover - atom), atom by atom, on the cover; (beta'-beta) on the C_{3,4} paths, linearly; and alpha+eps in the attachments of clipped base and clover alignments, which are merged
    into forced labels [p.187-189]. The response of an atom is defined "on the cover even for a winding atom" [p.187, l.11321]. This is (2.1). QED

### 2.2 The coupling and the local labels depend only on the shortest side

**Proposition 2.2 (one step).** Let T be admitted, l = l(T), Q = Q_l. Let x in D_m(T) and x^Q in D_m(Q) have the same l-local labels (lifts and coefficients), and let z be the same. Then, in the step m -> m-1,
 (a) for each output root o the sum of B_i over the nonwrapping labels at o is the same bilinear form on T and on Q; on Q it is eps_kin^Q times the Euclidean two-form metric tensor the Lie metric [p.187, l.11293-11298];
     so (15.9)-(15.10) make sense on T with eps_kin^T := eps_kin^Q, and z_{m-1}(T) = z_{m-1}(Q);
 (b) with this eps the l-local output labels on T and Q coincide; in particular (Hcov) holds on T for the output.
Proof. Nonwrapping labels are l-local (1.1(c)); by Prop. 2.1 with l = l(T), "distinguished" = l-local, their list and their B_i are the same functions of (z, x^d) on T and on Q. This is (a). On the cube the text's isotropy argument applies:
reflections kill the off-diagonal components, axis permutations equate the diagonal ones. (On T itself this argument would fail, since H_T contains no permutation of unequal axes: this is the only place found where unequal sides
touch the regular part of the step.) (b) is (2.1) with the same eps; the output on Q is H-covariant by the text, which gives (Hcov). QED

**Proposition 2.3 (the trajectory sees only the shortest side).** Let T be admitted, l = l(T), and let b be a bare coupling for which the chain of depth N on the cube Q_l stays in its bands down to level m_0.
Then the chain on T with the same N and b is defined down to m_0, z_m(T) = z_m(Q_l) for m_0 <= m <= N, and the l-local labels of all levels coincide.
Proof. Downward induction. m = N: the Wilson start (Lemma 16.1 [p.190-193]) is an identity of labels on lifts with v_N = 0; short terms as in rows 8, 9; so l-local start labels and z_N = b agree (ML1 section 7, lines 180-184).
m -> m-1: z_m(T) = z_m(Q) is in the band and ||x_m(T)|| <= 1/4 (H1), so the step on T is allowed, and Prop. 2.2 gives the claim at m-1. QED
Consequences. (1) "The trajectory on the reference torus T_* ends at h" and "the trajectory on the cube of side l(T_*) ends at h" are the same statement; existence of b_N(h) is Lemma 16.2 [p.196, l.11804] on that cube and its
uniqueness is Prop. 34.1 [p.340, l.20375] (used there for |h - bbar| < r_b). No shooting on unequal tori is needed.
(2) For u <= L the tori (u,L,L,L), (ku,L,L,L), Q_u have, at one bare coupling, trajectories that depend on min(u,L), min(ku,L), u only.

### 2.3 ML1(a), (b), (d) and P1 for two shapes

theta_m(l) = A_m exp(-c_m l/a_{m-1}), T_m = sum_{j>m} theta_j, U_m = T_m + (4/3) sum_{j>m} aa_j T_j, Lambda(l) = sum_m a_{m-1}^{-4}(3W_mU_m + W_m theta_m + theta_m) are the numbers of ML1/BP for the period R = l (H5).
eps(l) = (20/17)U_0(l). *They are exponentially small in l*: by ML1 lines 188-193, theta_m <= K' bh_m exp(-l X_m/(K' bh_m)), X_m = 1/a_{m-1}; X_m/bh_m increases with m (X_m grows by L_m >= 3, bh_m by at most 2), so for l >= l_adm
exp(-l X_m/(K' bh_m)) <= exp(-(l - l_adm)/(K' bh_1)) exp(-l_adm X_m/(K' bh_m)) and the sums (8.1) of ML1 give
      U_0(l) + Lambda(l) <= C_h e^{-c_h l},   c_h = 1/(K' bh_1),   C_h depending on the schedule only.                                                  (2.2)

**Proposition 2.4.** Let T, T' be admitted and l = min(l(T), l(T')). For x in D_m(T), x' in D_m(T') let Del_m(x,x') be the normalised norm of x - x' over translation classes of l-small labels (they lift from both tori).
 (a) For ||x||, ||x'|| <= 1/4 and z, z' in the band:  Del_{m-1}(F_m^T(z,x), F_m^{T'}(z',x')) <= Del_m/3 + |z-z'|/(4r_m) + theta_m(l),
     |e_m^T(z,x) - e_m^{T'}(z',x')| <= (4aa_m/3) Del_m + (aa_m/r_m)|z-z'| + theta_m(l).
 (b) (P1) Let one of the two tori carry a successful trajectory with target h, |h - bbar| <= r_b/2, and start the other from the same bare coupling. Then the other trajectory stays in the bands down to level 0,
     |z_m(T) - z_m(T')| <= (20/17)U_m(l),  Del_m <= 1.45 U_m(l),  and it ends at h' with |h' - h| <= eps(l).
Proof. (a) Put Q = Q_{l(T)} and let x^Q be the l(T)-local part of x, all other labels 0. By Lemma 1.1 x^Q is an admissible input on Q (lifts, cover numbers, weights, Hessian conditions; H-covariance is (Hcov)), ||x^Q|| <= ||x||.
By 2.2 e_m^T(z,x) = e_m^Q(z,x^Q), and F_m^T(z,x), F_m^Q(z,x^Q) have the same l(T)-local, hence the same l-small labels. Same for T'. So (a) is ML1(a),(b) for the two cubes of sides l(T), l(T'), the smaller of which is l.
(b) By 2.3 the couplings and the l-small labels are those of the two cubes; Lemma P1 of BP (lines 214-222) for the cubes; Del_m <= (3/8)(20/17)U_m + T_m <= 1.45U_m. QED
(If l(T) = l(T') then Del_m = 0 and z_m(T) = z_m(T') exactly.)

Nothing in 2.1-2.4 is a new estimate; the only input beyond the cubic theorem is H1-H3 on T. Status: PROVED relative to H1, H2, H3, H5.

## 3. The scalar (point 2)

Blocking preserves the total mass, v_N = 0 and v_{m-1} = L_m^4 v_m + w_m^T per output cell (H1). With prod_i R_i / a_{m-1}^4 = V(T) a_{m-1}^{-4} output cells, exactly as in BP (4.1) (line 164):
      Z_b(T/a_N) = exp( V(T) v_0^N(T) ) Zh^N(T),      v_0^N(T) = sum_{m=1}^N a_{m-1}^{-4} w_m^T(z_m,x_m),                                              (3.1)
Zh^N(T) = Haar integral of the level-0 density without its scalar.

**Lemma 3.1 (one step).** Per output cell, w_m^T(z,x) = q_m(z) - (1/(2n_c)) log det A_flat^T - S^T(z,x), S^T(z,x) = sum_{i: o_i = 0} F_i(1), with q_m(z) = -4 log Z_{z kappa} + (3L^4+1) log s_g the same for all T.
For T, T' with l = min(l(T), l(T')) and data (z,x), (z',x') as in 2.4(a) [norms <= 1/4]:
      |w_m^T(z,x) - w_m^{T'}(z',x')| <= W_m( Del_m + |z-z'| ) + 2 theta_m(l).
Proof. The formula: ML1 (1.1), lines 45-50; the counts per output cell (4 coarse links, 4L^4 fine links minus L^4 - 1 tree links) are the same for every shape, and (1/n_c) sum_i F_i(1) is the sum at one root by translation covariance.
*Determinant.* A_flat^T is a translation invariant finite-range matrix on the coarse torus prod_i Z/n_iZ, n_i = R_i/a_{m-1}, with the symbol A^(p) of the cubic case (range < half of each period; the determinant does not
depend on the trees [p.136, l.8400]: that proof changes trees block by block and uses no shape). So
      (1/n_c) log det A_flat^T = mean of f(p) = log det A^(p) over the mesh prod_i (2 pi/n_i) Z mod 2 pi  = sum_{k in Z^4} fh(n_1k_1, n_2k_2, n_3k_3, n_4k_4),
fh the Fourier coefficients of f. f is analytic and bounded by sup|f| on |Im p_i| <= nu (ML1 Lemma 4.1, lines 138-145), so |fh(y)| <= sup|f| e^{-nu |y|_inf}, and the terms k != 0 sum to at most
sup|f| sum_{k != 0} exp(-nu min_i n_i |k|_inf) <= C sup|f| exp(-nu l(T)/a_{m-1}).  The term k = 0 does not depend on T. This is the bound of ML1 4.1 with R replaced by the shortest side.
*Constants.* Split S^T = S_s + S_lg into l-small labels and the rest. S_lg^T: such labels have diam >= l/(20a_{m-1}), so d_r >= l/(60 r_{m-1}a_{m-1}) =: D_m (1.1(e)), and H4 gives |S_lg^T| <= M_m e^{-aD_m}; the same on T'.
S_s^T(z,x) = S_s^Q(z,x^Q), Q = Q_{l(T)} (Prop. 2.1, x^Q as in 2.4(a)); likewise on T' with Q'. For the cubes Q, Q' ML1 section 6 gives |S^Q - S^{Q'}| <= (4M_m/3)Del_m + (M_m/r_m)|z-z'| + 4M_m e^{-aD_m}, and S_s differs from S by
one long part on each cube. Altogether at most 8 M_m e^{-aD_m} plus the Lipschitz terms; the first term q_m has derivative <= C_L/min|z|. With theta_m of ML1 (sum of the exponentials of (5.1),(5.2),(6.1)) this is the claim. QED

**Proposition 3.2.** Let T, T', b be as in Prop. 2.4(b). Then |v_0^N(T) - v_0^N(T')| <= 2 Lambda(l) <= 2C_h e^{-c_h l}, uniformly in N. Hence, if sum_j c_jV(T_j) = 0 and all T_j are run at the same bare coupling,
      | sum_j c_j V(T_j) v_0^N(T_j) | <= 2 Lambda(l) sum_j |c_j| V(T_j),   l = min_j l(T_j).                                                             (3.2)
Proof. Insert Del_m + |z_m - z'_m| <= 3U_m (2.4(b)) in 3.1 and sum a_{m-1}^{-4}(3W_mU_m + 2theta_m) <= 2Lambda(l). For (3.2) subtract v_0^N(T_1) sum_j c_jV(T_j) = 0. QED
For the task: 2V v_0(u,L^3) - 2V v_0(2u,L^3) = 2V [v_0(u,L^3) - v_0(2u,L^3)], at most 4 V Lambda(min(u,L)).
The error is V times an exponential, not an exponential: this is correction 1 of section 0. The scalars of two DEPTHS are not compared in this section: they differ by powers of 1/a_K (only
their differences between two tori are compared later, in 5.4). The condition sum c_jV_j = 0 is exactly what removes them, and without it the theorem is false.
Status: PROVED relative to H1-H5.

## 4. The depth-K chain read with the rules of depth N (point 3)

Let N >= K. Kernels and arrays of level m depend on the depth (H7) but not on the torus. Put A = ceil(4/rho) (rho from H7) and let m_1 be the largest level with a_{m_1} >= bh_K^A a_K. Then
a_{m_1} < L_{m_1+1} bh_K^A a_K <= bh_K^{A+1} a_K, and at level m_1 the kernels of the two depths differ by <= kappa := C bh_K^{2nu+1-A rho} <= bh_K^{-2} (1+K <= C bh_K).

### 4.1 Rewriting at level m_1 (TC Lemma 2, lines 54-58)
On any admitted T the depth-K density at level m_1 is, exactly, a density of the class D_{m_1}(T) with the kernels of depth N, the SAME coupling z_{m_1} and scalar, and new data
xt_{m_1} = Rw(z_{m_1}, x_{m_1}), ||xt_{m_1}|| <= 1/4 (from ||x_{m_1}|| <= 1/8, which the step m_1+1 -> m_1 of the K-chain gives under (s2), (s3): CK B.3).
Nothing in TC Lemma 2 (with CK B.3, lines 92-99, eta <= 1/4) uses the shape of T: the differences of row pairs and of the C_3, C_4, C_2 paths are label by label; the clovers which are subtracted label by label are defined on the
cover, also for winding atoms, and their sum at EACH root is zero, because both metrics are the identity at zero momentum (c_d + l(0)*l(0) = 1 [p.188, l.11329-11334]) and the zeroth and first momentum jets of both loop arrays vanish [p.40, 206].
Zero is isotropic: no permutation of axes is needed. All moved terms vanish at V = 1, so the scalar does not change. The rule is local, so l(T)-local labels are treated as on Q_{l(T)}. Corrections are <= poly(r) kappa varpi^2 << delta_{m_1}
in the regular norm and o(1) w_{m_1} in the forced norm on the complex unit ball, so by Cauchy Rw is Lipschitz on the 1/4-ball with constants 1.02 in x and 0.02 in z (K >= K_1). [H8]
Below m_1 run this chain with the rules (kernels, step maps F_m^{N,T}, e_m^{N,T}) of depth N: data (zt_m, xt_m), zt_{m_1} = z_{m_1}. "K-rule chain" = the original (z_m,x_m).
The two chains use DIFFERENT block kernels below m_1 as soon as zt_m != z_m [p.340, l.20372: "Each normalized block penalty uses its actual current coupling"], so their level-0 densities differ (this is the error in the printed proof
of TC Lemma 3, line 63; found by R1). Each kernel is normalised, so both have the same total mass Z_b(T/a_K).

### 4.2 Two readings on cubes
**Lemma 4.1.** Let K >= K_1, let R be admitted, and let the K-rule chain on Q_R be successful with target h, |h - bbar| <= r_b/2. Then the N-rule chain on Q_R exists down to level 0, stays in the bands, and
|zt_j - z_j| <= 4U_j(R) for 0 <= j <= m_1.
Proof. Let R_k = kR, k = 1,2,...; all cubes Q_k := Q_{R_k} are run at the one bare coupling of the lemma. By P1 the K-rule chains on all Q_k are in the bands and z_j(Q_k) -> z_j(inf) as k -> inf, |z_j(Q_k) - z_j(inf)| <= (20/17)U_j(R_k).
*Step 0, P1 for the N-rules.* If the N-rule chains exist down to level m on Q_R and Q_{R'}, R <= R', then for m <= j <= m_1
      |zt_j(Q_R) - zt_j(Q_{R'})| <= 2.8U_j(R),   Delt_j <= 2.7U_j(R)      (Delt_j: difference of the xt_j on R-small labels).                              (4.1)
Indeed at m_1 the difference of the couplings is <= (20/17)U_{m_1} and, Rw being local, Delt_{m_1} <= 1.02 (1.45U_{m_1}) + 0.02 (20/17)U_{m_1} <= 1.6U_{m_1}. With dt_j the coupling difference, ML1(a),(b) for the rules of depth N give
Delt_j <= 1.6 3^{-(m_1-j)}U_{m_1} + (3/8) max_{i>j} dt_i/r_{j+1} + T_j and dt_j <= (20/17)U_{m_1} + sum_{i>j}^{m_1} [ (4aa_i/3)Delt_i + (aa_i/r_i)dt_i + theta_i ]
 <= (1.18 + (4/3)(1/20)(1.6)(3/2)) U_{m_1} + 0.15 max_{i>=j} dt_i + U_j <= 2.34U_j + 0.15 max dt; hence dt_j <= 2.34U_j/0.85 <= 2.8U_j and Delt_j <= (1.6 + (3/8)(2.8)/150 + 1)U_j <= 2.7U_j.
*Claim(m), m = m_1, m_1 - 1, ..., 0:* on every Q_k the N-rule chain exists and is in the bands for the levels m <= j <= m_1, and lim_k zt_j(Q_k) = z_j(inf) for these j.
Claim(m_1) holds since zt_{m_1} = z_{m_1}. Let Claim(m) hold, m >= 1. By (4.1) and P1, for m <= j <= m_1,  |zt_j(Q_k) - z_j(Q_k)| <= (2.8 + 1.18)U_j(R_k) <= 4U_j(R_k).                                             (4.2)
(a) *Existence at m-1.* zt_m is in the band and ||xt_m|| <= 1/4, so the step is allowed. By (16.8) [p.196] both couplings change by -b_1 log L_m + O(c_beta(J_m)+1), so
|zt_{m-1} - z_{m-1}| <= |zt_m - z_m| + 2(c_beta(J_m)+1) <= 1 + sqrt(bh_{m-1})/2 (by (4.2) and 4U_0(l_adm) <= 1, H10), as c_beta + 1 <= (b_1/4) log L_m and b_1 log L_m <= sqrt(bh_{m-1}) [p.195]. The K-rule trajectory keeps |z_{m-1} - bh_{m-1}| <= (b_1/4)s_{m-1} plus less than half the
remaining margin [p.342, l.20470], plus eps (P1); so zt_{m-1} is in [bh_{m-1}/2, 2bh_{m-1}] for bbar large.
(b) *Convergence.* By (4.1) zt_{m-1}(Q_k) is a Cauchy sequence in k.
(c) *The two densities at level m-1 are close.* rho_{m-1} (K-rules) and rhot_{m-1} (N-rules) on Q_k come from the same rho_{m_1} >= 0 by the block kernels of the steps j -> j-1, j = m_1,...,m, with noise couplings z_j, respectively zt_j
(a block kernel depends on nothing else, H9). For couplings zeta = (zeta_j) let rho^zeta(V) be the result. V enters only through the last kernel: rho^zeta(V) = c(zeta) int dmu(U,tags) exp(-zeta_m kappa sum_b s(V_bQ_b^{-1})), mu >= 0. For a coarse link field u,
      d^2/ds^2 log rho^zeta(e^{su}) at s=0  =  E[ -zeta_m kappa sum_b D^2 s_b[u_b,u_b] ] + Var( zeta_m kappa sum_b D s_b[u_b] ),
expectation in the law of all intermediate fields and tags conditioned on V = 1, whose density is proportional to rho_{m_1} prod_j exp(-zeta_j kappa sum_b s(V^{(j-1)}_b Q_b^{-1})). The functions are bounded by C zeta_m^2 n^2 |u|_inf^2, n = number of
links; a derivative in zeta_j inserts the covariance with kappa sum_b s_b, bounded by C n_{j-1} (0 <= s <= 2). Along the segment from z to zt (inside the bands) this gives
      | D^2 log rho_{m-1}(1)[u,u] - D^2 log rhot_{m-1}(1)[u,u] | <= P(k) max_{m<=j<=m_1} |z_j - zt_j|(Q_k) |u|_inf^2,                                            (4.3)
P a polynomial in k (K, N, m, R are fixed here). By (4.2) and (2.2) (all rates c/a_{j-1}) the right side is <= P(k)C e^{-ckR}|u|^2.
(d) *Read both couplings on a plane wave.* Near V = 1 no site is flagged, all good-set indicators are 1, the base is not clipped, and only the empty family is admissible, so Xi = 1: -log rho = -v n_c + z A_base + sum_i I_i, in the K-reading with (z_{m-1},x_{m-1})
and K-kernels, in the N-reading for rhot with (zt_{m-1},xt_{m-1}) and N-kernels. Take u_nu(x) = X cos(p.x) on the links of ONE direction nu, X a unit vector of the Lie algebra, p = (2pi/n)e_i, i != nu, n = kR/a_{m-1}. Then, at V = 1:
 - base: z <d_1u, H d_1u>, H the metric of the reading, H(0) = 1, H smooth in p: = z (n_c/2)|p|^2 (1 + O(|p|)) (|e^{ip}-1|^2 = |p|^2(1+O(p^2)));
 - C_3, C_4: at least three curvatures, no second derivative; C_2: symbol with vanishing zeroth and first jets at p = 0, contributes n_c O(|p|^3);
 - nonwrapping E_i, root o: u = affine part at o + rest, |rest(x)| <= C|p|^2(1+|x-o|)^2 (allowed by the direction weights, P >= 2). The Hessian of E_i vanishes on affine pairs [p.44], and on (constant, anything), because a constant link field on the
   lift is the gradient of a linear site function and E_i is gauge invariant with zero first derivative [p.165, l.10084-10088]. What remains is <= C|p| |p|^2 per unit of norm; the rooted sum gives n_c O(|p|^3);
 - wrapping E_i: cover number >= ckR/(a_{m-1}r), so the rooted sum is n_c O(e^{-ckR}).
The constants depend on the levels, not on k. Subtract the two readings and use (4.3): (n_c/2)|p|^2 |z_{m-1} - zt_{m-1}|(Q_k) <= C n_c|p|^3 + C n_c e^{-ckR} + P(k)C e^{-ckR}. Divide by n_c|p|^2 with |p| = 2 pi a_{m-1}/(kR) and let k -> inf:
z_{m-1}(Q_k) - zt_{m-1}(Q_k) -> 0. With (b) this is Claim(m-1).
Claim(0) and (4.2) with k = 1 prove the lemma. QED
(Compared with R1 lines 69-75 the constants and step 0 are written out; idea and order are the referee's.)

### 4.3 Unequal sides
**Proposition 4.2.** Let T, T' be admitted, l = min(l(T), l(T')), K >= K_1, and run depth K at one bare coupling whose K-rule trajectory on one of the two tori has a target in |h - bbar| <= r_b/2. On both tori the N-rule chain exists down to level 0, and
 (a) zt_j(T) = zt_j(Q_{l(T)}), with equal l(T)-local labels;  |zt_j(T) - z_j(T)| <= 4U_j(l(T));  (b) |zt_j(T) - zt_j(T')| <= 2.8U_j(l),  Delt_j <= 2.7U_j(l);
 (c) Z_b(T/a_K) = exp( V(T) vt_0(T) ) Zt^K(T), Zt^K(T) the Haar integral of the level-0 density of the N-reading without scalar, and |vt_0(T) - vt_0(T')| <= 3 Lambda(l) <= C_h e^{-c_h l}.
Proof. (a) Rw and the N-rules are local rules: the induction of Prop. 2.3 applies word for word to the N-rule chain started at m_1 (the l(T)-local labels at m_1 agree with the cube by 2.3 and locality of Rw). Lemma 4.1 for the cube, 2.3 for the K-rule chain.
(b) (4.1) for the two cubes. (c) Both readings conserve mass and the rewriting does not touch the scalar; vt_0 = sum_{m_1<j<=K} a_{j-1}^{-4}w_j^{K,T}(z_j,x_j) + sum_{j<=m_1} a_{j-1}^{-4}w_j^{N,T}(zt_j,xt_j). Lemma 3.1 holds for either set of kernels;
for j <= m_1 insert Delt_j + dt_j <= 5.5U_j: sum a_{j-1}^{-4}(5.5W_jU_j + 2theta_j) <= 2Lambda(l). QED
So no limit along kT with unequal sides is needed: the limit k -> inf is taken on cubes. (The direct argument along T_k = kT works too, with p = (2pi/n_i)e_i for any one axis i != nu: step (d) uses one axis only, and P1 for kT is 2.4.)
Status: PROVED relative to H1-H5, H7-H10.

## 5. Contraction and the two ends on T

**Lemma 5.1 (difference form of one step on T).** For the maps F_m^T of either depth, z in the band and ||x||, ||x'|| <= 1/4:
      |F_m^T(z,x) - F_m^T(z,x')| <= q_m|x - x'|,   q_m <= min( 1/3, L_m^{-2+eta_m} ),
in the FULL norm of T (all labels, also long and winding ones); in z the constant is 1/(4r_m); for e_m^T the constants are (4aa_m/3, aa_m/r_m).
Proof. The z-constants, the e-constants and 1/3 are Cauchy estimates on H1 [p.201, l.12179-12184]. For q_m: TC lines 68-70 (one step, difference form) with TC Lemma 4 (lines 72-78) as repaired in R1 section 2 (lines 51-62). What has to be checked for unequal sides:
 - labels with d_{M_f}(X_i) < L_m^{1/3}: diam < C r_m L_m^{1/3} <= l(T)/(20 a_m) by the period threshold on the shortest side, so they are l(T)-small, lifted, and the estimate of the single label (13.13) is literally that of the cubic case.
   The sharpening to L^{-6} uses, for the label i with anchor o, its image i* under the inversion about o (up to a shift of the anchor) inside the family. Inversion is in H_T for every T and translations are symmetries, so i* is in the family.
   Averaging the pair over H acts on lifts of l(T)-local labels (Hcov) or can be omitted (only inversion is used for the gain). There are L_m^4 fine anchors per output anchor for every shape;
 - labels with d_{M_f} >= L_m^{1/3}, winding or not: (13.5) and the spare exponent, no lift, no Hessian condition and no symmetry [p.166, l.10129-10131];
 - the reset: linear in eps_kin with a cost fixed before L; eps_kin^T = eps_kin^{Q_{l(T)}} (2.2);
 - the E-free part of (15.6) and the forced bound: H6.
Post-L errors <= L_m^{-2}/10 and 6C*_j <= L(j)^{eta_j/2} (H10) give L_m^{-2+eta_m}. QED

**Lemma 5.2 (two ends; TC Lemma 5 with one schedule for all D < 2).** Let 1 <= D < 2. There are m_*(D) and C(D) (depending on D and the schedule) such that: if two chains on T with common rules (depth N) satisfy
X_{m_1} := |x_{m_1} - xt_{m_1}| <= 1/2 and |z_0 - zt_0| = e, then for 0 <= m <= m_1 (X_m, d_m the differences of the data in full norm and of the couplings)
      X_m + d_m <= om_m + 2e,   om_m = prod_{j=m+1}^{m_1} lam_j^{-1},  lam_j = L_j^D (j > m_*), lam_j = 2 (j <= m_*);   om_0 <= C(D) a_{m_1}^D.
Proof. By 5.1 X_{m-1} <= q_mX_m + d_m/(4r_m) and, since z_m = z_{m-1} - alpha_m - e_m, d_m <= d_{m-1} + (4aa_m/3)X_m + (aa_m/r_m)d_m; X_{m_1} <= 1/2, d_0 = e. Let eta' = (2-D)/2 and let m_* be such that for j > m_*: eta_j-value of the step <= eta' and
L_j^2/(4r_j) <= (1 - 3^{-eta'})/50 (H10: L_j^4 <= bh_j^{1/8}, r_j = c bh_j^{1-eps}). Then q_jlam_j <= L_j^{-2+eta'+D} = L_j^{-eta'} <= 3^{-eta'} for j > m_*, and q_jlam_j <= 2/3 for j <= m_*.
First e = 0. With A = max_m X_m/om_m, B = max_m d_m/om_m (finitely many levels, finite numbers), and om_j = om_m prod_{i=m+1}^j lam_i, iteration from m_1 down gives
   X_m/om_m <= 1/2 + sum_{j=m+1}^{m_1} ( prod_{i=m+1}^{j-1} q_ilam_i ) lam_j/(4r_j) B <= 1/2 + (1/50 + 1/100)B       (for j <= m_*: 2/(4r_j) <= 1/300, geometric sum <= 3).
Iteration from 0 up, with om_j <= om_m 2^{-(m-j)} (lam_i >= 2), gives  d_m/om_m <= sum_{j=1}^m 2^{-(m-j)} [ (4/3)(1/20)A + B/100 ] <= (2/15)A + B/50.
So B <= 0.137A, A <= 0.51, A + B <= 0.6 <= 1.
General e: the inequalities have the form y <= Ny + f + e g with y = (X_m,d_m) and a linear N >= 0. In the maximum norm weighted with om one application of N has norm <= max( 3^{-eta'} + (1-3^{-eta'})/50, 2/3 + 1/300, 1/2 + 1/15 + 1/100 ) < 1,
hence (1-N)^{-1} >= 0 exists and y <= (1-N)^{-1}f + e(1-N)^{-1}g. The first term is the case e = 0; the second, with all weights 1, is the summation of P1: d <= e + 0.15 max d, X <= (3/8)(1/150) max d, so X + d <= 1.2e + 0.01e <= 2e.
Finally om_0 <= prod_{m_*<j<=m_1} L_j^{-D} = (a_{m_1}/a_{m_*})^D = C(D)a_{m_1}^D (if m_1 <= m_*, K is below a bound depending on D: excluded by K >= K_1). QED

**Proposition 5.3 (level-0 data on T).** Let T_* be an admitted reference torus, |h - bbar| <= r_b/2, b_N, b_K as in Theorem R, T admitted, l = min(l(T_*), l(T)), N >= K >= K_1(D). On T let (z_0,x_0) be the level-0 data of the depth-N chain at b_N, and
(zt_0,xt_0) those of the depth-K chain at b_K in the rules of depth N (4.2). Then for every D < 2
      del_K(T) := |x_0 - xt_0| + |z_0 - zt_0| <= C ( a_K^D + e^{-c_h l} ),       |z_0 - h|, |zt_0 - h| <= C_h e^{-c_h l}.
Proof. 2.4(b) (both depths): |z_0^N(T) - h|, |z_0^K(T) - h| <= (20/17)U_0(l). 4.2(a): |zt_0 - z_0^K(T)| <= 4U_0(l(T)) <= 4U_0(l). So e = |z_0 - zt_0| <= 7U_0(l). The data at level m_1 have norm <= 1/4, so X_{m_1} <= 1/2. Apply 5.2 with D' = (2+D)/2
(assume D >= 1 w.l.o.g.): del_K <= C(D')(bh_K^{A+1}a_K)^{D'} + 14U_0(l), and bh_K^{(A+1)D'} a_K^{D'-D} is bounded because bh_K is linear in s_K = log(1/a_K). QED
Status: PROVED relative to H1-H10.

### 5.4 Sharper form: the finite-size error enters only through the reference torus
5.3 and 3.2 contain e^{-c_h l} with l the shortest side of ALL tori. The part that comes from the tori T_j is not really there: it is the same at both depths up to a factor a_K^D. This subsection proves it; it is used only for Theorem R as stated
(section 9.2). The weaker version with l = min(l(T_*), l(T_1), ..., l(T_J)) in place of l(T_*) (section 9.1) does not need it.

Setting: T_*, h, b_N, b_K as in Theorem R, T admitted, l = min(l(T_*), l(T)), K >= K_1(D), D' = (2+D)/2. Four chains, for the levels 0 <= m <= m_1 all in the rules of depth N; P^i_m = (z^i_m, x^i_m):
      1: depth N on T_*,   2: depth K on T_* (reading of 4.1),   3: depth N on T,   4: depth K on T (reading of 4.1).
z^1_0 = h exactly; e_* := |z^2_0 - h| <= 4U_0(l(T_*)) (4.2(a)). "s" = part on the l-small labels, which are identified on all tori with shortest side >= l by their lifts. For a step m let |(z,x)|' = max(|x|, |z|/r_m). Put
      zeta_m = (z^3_m - z^4_m) - (z^1_m - z^2_m),     Xi_m = | (x^3_m - x^4_m)^s - (x^1_m - x^2_m)^s |,     e = |z^3_0 - z^4_0|,     u_m = om_m + 2e + 2e_*     (om_m of 5.2 with D').
By 5.2 on T_* and on T:  |P^1_m - P^2_m|' <= om_m + 2e_*,  |P^3_m - P^4_m|' <= om_m + 2e (full norms). By 2.4(b), 4.2(b):  |P^3_m - P^1_m|' <= 2.7U_m, |P^4_m - P^2_m|' <= 2.7U_m on the l-small labels, U_m = U_m(l).

*Step 1 (common part and remainder).* For T' = T, T_*, on the complex unit ball ||x|| < 1 and the disc |z - z_0| < r_m,
      e_m^{T'}(z,x) = phi_m(z,x^s) + rem_1^{T'}(z,x),   F_m^{T'}(z,x)^s = G_m(z,x^s) + rem_2^{T'}(z,x),   S^{T'}(z,x) = S_s(z,x^s) + rem_3^{T'}(z,x),                                (5.a)
phi_m, G_m, S_s the same functions for T and T_*, everything holomorphic, |phi_m| <= aa_m, |G_m| <= 1/4, |S_s| <= M_m <= 1, |rem_i| <= theta_m(l).
Proof. Put phi_m(z,y) = e_m^{Q_l}(z,y), G_m(z,y) = F_m^{Q_l}(z,y)^s for an l-small input y on Q_l. By 2.2 e_m^{T'} is e_m of the cube Q_{l(T')}; on every cube it is a sum of B_i at one root over nonwrapping labels, the l-small ones give the same function of (z,x^s) (2.1), the
others cost at most C_J aa_m e^{-aD_m} by ML1 Lemma 4.2 (lines 147-153), which is stated on the complex ball. By (2.1) the l-small outputs are one function of (z, x^s, eps), affine in eps in the regular part, holomorphic for |eps| <= 1 below its cap in the forced part (ML1 section 5(a), read-off 2 there),
so rem_2 <= Lip |rem_1|, the second term of (5.2) of ML1. S_s is the rooted sum of F_i(1) over l-small labels, rem_3 the rest (H4). All these exponentials are contained in theta_m(l) (section 2.3). QED
*Cauchy.* If f is holomorphic and |f| <= S on this domain, then at points with ||x|| <= 1/4, |z - z_0| <= r_m/4:  |Df[v]| <= (4/3)S|v|',  |D^2f[v,v']| <= 8S|v|'|v'|'. (Take z_0 = z^1_m; the other three couplings are within 3 <= r_m/4, since om_m <= 1 and U_0(l_adm) <= 1/10.) For four points of this convex set
      f(P^3) - f(P^4) - f(P^1) + f(P^2) = int_0^1 Df(P^4+s(P^3-P^4)) [ (P^3-P^4) - (P^1-P^2) ] ds + int_0^1 { Df(P^4+s(P^3-P^4)) - Df(P^2+s(P^1-P^2)) } [P^1-P^2] ds,
so its absolute value is at most (4/3)S (Xi_m + |zeta_m|/r_m) + 8S max(|P^4-P^2|', |P^3-P^1|') |P^1-P^2|'. For a function that depends on x^s only, all norms are those of the l-small parts.                                          (5.b)

*Step 2 (recursion).* Apply this to phi_m, G_m, and the first-order bound to the remainders. With g_m := (6U_m + 3theta_m)u_m, for 1 <= m <= m_1:
      |zeta_{m-1}| <= (1 + 4aa_m/(3r_m))|zeta_m| + (4aa_m/3)Xi_m + g_m,      Xi_{m-1} <= Xi_m/3 + |zeta_m|/(3r_m) + g_m,
      |zeta_{m_1}| <= 2(20/17)U_{m_1} <= 2.4U_{m_1},      Xi_{m_1} <= (1.45 + 1.6)U_{m_1} <= 3.1U_{m_1}      (P1 for the K-rules and N-rules at level m_1; step 0 of 4.1).
[alpha_m is common to the four chains and drops out. The remainders give (4/3)theta_m(|P^3-P^4|' + |P^1-P^2|') <= 3theta_m u_m; the second term of (5.b) is <= 8S(2.7U_m)u_m <= 6U_m u_m for S = aa_m <= 1/20 and S = 1/4.] Both recursions run DOWN; nothing is prescribed at level 0. With g_{>m} = sum_{j=m+1}^{m_1} g_j, sum aa_j/r_j < 1/100, r_j nondecreasing and >= 150, aa_j <= 1/20: inserting the second in the first, max_{i>=m}|zeta_i| <= 2.71U_{m_1} + 0.021 max_{i>=m}|zeta_i| + 1.1g_{>m}, hence
      |zeta_m| <= 3U_{m_1} + 1.2g_{>m},      Xi_m <= 3.2U_{m_1} + 1.1g_{>m}      (0 <= m <= m_1).                                                       (5.c)

*Step 3 (weights).* Lam_6(l) := sum_{m>=1} m a_m^{-6}(1 + W_m)(U_m(l) + theta_m(l)) <= C_h e^{-c_h l}, W_m replaced by the nondecreasing bound const*bh_m of S' (ML1 line 189). [ML1 section 8: U_m <= 3 sum_{i>m} i theta_i, so exchanging the sums gives at most sum_i a_{i-1}^{-6} theta_i(l) times a polynomial in i, bh_i, L_i <= bh_i; theta_i decays like
exp(-l a_{i-1}^{-1}/(K'bh_i)): any power of 1/a_{i-1} is allowed; the factor e^{-c_h l} as in (2.2).] Also om_j <= a_{m_*}^{-D'} (a_{m_1}/a_j)^{D'} for all j <= m_1 (for j < m_* because a_j <= 1 and lam_i >= 1). Hence
      U_{m_1}(l) <= a_{m_1}^6 Lam_6(l),      sum_{j<=m_1} (6U_j + 3theta_j) om_j <= C(D) a_{m_1}^{D'} Lam_6(l).

**Proposition 5.4.** (a) e <= 2e_* + C(D)a_{m_1}^{D'}e^{-c_h l}, and del_K(T) <= C ( a_K^D + e^{-c_h l(T_*)} ).
 (b) | [v_0^N(T) - v_0^N(T_*)] - [vt_0(T) - vt_0(T_*)] | <= C ( a_K^D + e^{-c_h l(T_*)} ) e^{-c_h l}.
Proof. (a) e <= |z^1_0 - z^2_0| + |zeta_0| <= e_* + 3U_{m_1} + 1.2 sum_j (6U_j + 3theta_j)(om_j + 2e + 2e_*). Enlarge l_adm (independently of D) so that 2.4 sum_j (6U_j + 3theta_j)(l_adm) <= 1/3. Then (2/3)e <= (4/3)e_* + 3U_{m_1} + 1.2 sum_j (6U_j + 3theta_j)om_j; insert step 3.
del_K(T) = |P^3_0 - P^4_0| <= om_0 + 2e by 5.2, and om_0 <= C(D)a_{m_1}^{D'}, a_{m_1}^{D'} <= C a_K^D as in 5.3.
(b) *Levels m > m_1* (each depth separately): |w_m^T - w_m^{T_*}| <= 3W_mU_m + 2theta_m (3.1, 2.4(b)), and sum_{m>m_1} a_{m-1}^{-4}(3W_mU_m + 2theta_m) <= 3a_{m_1}^2 Lam_6(l). *Levels m <= m_1*: w_m^{T'} = q_m(z) - (1/(2n_c)) log det A_flat^{T'} - S^{T'}(z,x) (3.1). In the double difference the determinants cancel exactly
(A_flat contains neither z nor x; chains 3, 4 have the same torus, level and rules, and so have 1, 2). |q_m'| <= W_m, |q_m''| <= W_m on the band. With (5.b) for q_m, S_s and the first-order bound for rem_3 the double difference of w_m is at most C(1+W_m)( Xi_m + |zeta_m| + (U_m+theta_m)u_m ), and by (5.c) and sum_{m<=j} a_{m-1}^{-4}(1+W_m) <= j a_{j-1}^{-4}(1+W_j)
      sum_{m<=m_1} a_{m-1}^{-4}|double difference of w_m| <= C m_1 a_{m_1}^{-4}(1+W_{m_1}) U_{m_1} + C sum_{j<=m_1} j a_{j-1}^{-4}(1+W_j)(U_j+theta_j)(om_j + 2e + 2e_*) <= C(D)( a_{m_1}^{D'} + e + e_* ) Lam_6(l).
Insert (a) and e_* <= C_h e^{-c_h l(T_*)}. QED
Status: PROVED relative to H1-H10; the only additions to 5.3 are second-order Cauchy estimates on the domain of H1.
Why the term with T_* cannot be removed in this way: b_K is defined by the K-rules, and on T_* their terminal coupling differs from that of the N-rules by e_*, a finite-size effect of the definition of the coupling. If b_K were defined by the N-rules reading on T_* (zt_0(T_*) = h), then e_* = 0 and no e^{-c_h l(T_*)} would appear.

## 6. The filling lemma on a torus with unequal sides (point 4)

This section is pure lattice gauge theory (no hypothesis except H0). It replaces TC Lemma 6 (lines 100-108): same statement, new proof, which is elementary (no bundles, no gauge fixing theorem) and shows what the periods have to do.

T = prod_i Z/n_iZ, l = min n_i, V a G-valued link field, r as in H0, f(x) = max of r(V_p) over the plaquettes p containing x; every site lies in 24 plaquettes. Q(x,s) = {y : |y-x| <= s}. |p-y| = distance of y to the nearest vertex of p.
C, C', C_i depend only on G and its representation.

**Lemma 6.1.** There are eps_0, C_1, C_G such that for 0 < a <= eps_0 and every integer s_* with C_1 a^{-1/2} <= s_* <= l/4 the following holds. Let U be the union of all boxes Q(x,s), 0 <= s <= s_*, on which the average of f exceeds a.
There is a field Vext, a Borel function of V, with Vext_e = V_e for every link e with both ends outside U, and r(Vext_p) <= C_G a for ALL plaquettes p of T.

What is used about U: (U) if y is not in U then sum_{x in Q(y,s)} f(x) <= a(2s+1)^4 for 0 <= s <= s_*. (Otherwise y in Q(y,s), which is contained in U.) Only s <= C_1 a^{-1/2} is needed. Nothing is assumed about the shape of U: it may contain
whole cross sections, may be all of T, may be disconnected or multiply connected. The radius bound l/4 only makes the boxes embedded; TC's choice (period/4) becomes (shortest period)/4, and the fixed choice s_* = ceil(C_1a^{-1/2}) is as good.

### 6.1 Cells
Let 2^{K_0} <= a^{-1/2} < 2^{K_0+1} (K_0 >= 1), lam_g = 2^{K_0+1-g}, g = 0,...,K_0+1; lam_{K_0+1} = 1. Cut each circle Z/n_iZ, separately, at sites into arcs of integer length in [lam_0/2, lam_0]: with q = floor(n_i/2^{K_0}) >= 4 arcs of lengths floor(n_i/q) or
ceil(n_i/q). This is P_i^{(0)}. P_i^{(g+1)} arises from P_i^{(g)} by cutting each arc of length len >= 2 into ceil(len/2) + floor(len/2). Lengths in P_i^{(g)} are in [lam_g/2, lam_g] for g <= K_0, and all are 1 for g = K_0+1.
A box of generation g is a product of four arcs of P_1^{(g)},...,P_4^{(g)}. Start with all boxes of generation 0; *accept* a box Q of generation g <= K_0 if dist(Q, U^c) >= 2lam_g (always, if U^c is empty), otherwise replace it by its children of generation g+1;
boxes of generation K_0+1 (unit cubes) are always accepted. The accepted boxes tile T (as a real torus).
 (A1) If x lies in an accepted box of generation g, then dist(x,U^c) >= 2lam_g if g <= K_0, and dist(x,U^c) < 6lam_g if g >= 1. [The parent P was not accepted: dist(P,U^c) < 2lam_{g-1} = 4lam_g, and diam P <= 2lam_g.]
      In particular every accepted box with a point at distance < 4 from U^c is a unit cube (2lam_g >= 4 for g <= K_0).
 (A2) Accepted boxes that touch have generations differing by at most 1. [If g' >= g+2 and x is in both: 2lam_g <= dist(x,U^c) < 6lam_{g'} <= (3/2)lam_g.]
 (A3) A *k-cell* is a k-dimensional face of an accepted box that contains no smaller k-dimensional face of an accepted box. Every k-face F of an accepted box Q of generation g is a k-cell or the union of at most 2^k k-cells, faces of boxes of generation g+1.
      Proof. Let F' be a k-face of an accepted Q', F' strictly inside F. The partitions are nested, so Q' has generation > g, hence g+1 (A2). Its parent P' has generation g and was not accepted. In the k directions of F' the arcs of P' and Q both contain the
      arc of F', so they are equal; in the other directions the coordinate of F is a cutting point of generation g, so it is an endpoint of the arc of P'. Hence F is a k-face of P', and it is the union of the <= 2^k k-faces of children of P' lying on it.
      These children touch Q; if one were not accepted, an accepted box of generation >= g+2 would touch Q, against (A2). So they are accepted, and by (A2) again their k-faces on F contain no smaller ones. QED
So the cells form a regular cell complex: the boundary of a k-cell of generation g (= the largest generation of an accepted box having it as a face; its sides are in [lam_g/2, lam_g]) is a union of at most 2k 2^{k-1} (k-1)-cells of generation g or g+1; 2-cells have
at most 8 edges; every plaquette lies in a closed accepted box; and the open cells partition T, so every lattice link lies in exactly one open cell (all cutting points are integers).
[Partition. Existence of an open cell through x: take a face of least dimension through x and apply (A3). Uniqueness: let x lie in two open cells F != F', F of dimension k, face of an accepted Q of generation g, F' face of an accepted Q'. If F and F' have the same free directions, their arcs are nested, so one of them lies strictly
inside the other, which then is not a cell. Otherwise let, say, i be free in F and not in F'. Then x_i is an endpoint of the arc of Q' but not a cutting point of generation g, so Q' has generation g+1 (A2); as in (A3) F is a k-face of the parent P' of Q', all children of P' at F are accepted, and
since P' is cut at x_i some of them have k-faces strictly inside F: F is not a cell.] The number of arcs per circle is >= 4, so different arcs of one circle meet in at most one point: this is all that the periods have to provide.

### 6.2 Random triangles
Everything here lives in a chart of diameter < l/2 (all distances below are <= C a^{-1/2}, and l >= 4C_1a^{-1/2}). Fix an integer m. For sites x, y with |x-y| <= m let x_i = the site nearest to x + (i/m)(y-x) (round half up), 0 <= i <= m. Consecutive x_i differ by at most 1 in every
coordinate; join them by fixed shortest paths (chosen once, translation invariant, reverse for reverse). The result is the path gam_{xy} = gam^{(m)}_{xy}; gam_{yx} = gam_{xy}^{-1}. For y, z, z' with pairwise distances <= m the points
P_ij = y + (i/m)(z-y) + (j/m)(z'-y), i,j >= 0, i+j <= m, triangulate the triangle; neighbours differ by at most 1, so after rounding each small triangle gives a closed lattice loop of length <= 12 near P_ij, which is a product of conjugates of at most C
plaquettes at distance <= 4 from P_ij. The three sides of the big triangle become gam_{yz}, gam_{yz'}, gam_{zz'}. Since r is conjugation invariant and subadditive,
      r( V(gam_{yz})V(gam_{zz'})V(gam_{z'y}) ) <= D_m(y,z,z') := C sum_{i+j<=m} sum_{p: dist(p,P_ij) <= 4} r(V_p).                                                     (6.1)
In the same way (the points of gam^{(m)} are every second point of gam^{(2m)})
      r( V(gam^{(2m)}_{yz})V(gam^{(m)}_{yz})^{-1} ) <= S_m(y,z) := C sum_{i<=m} sum_{p: dist(p, y+(i/m)(z-y)) <= 4} r(V_p).                                       (6.2)
**Lemma 6.2.** Let W be a box with at least m/4 sites on each side, all of whose points have distance <= m from y and from each other, z, z' independent and uniform in W. Then E D_m(y,z,z') + E S_m(y,z') <= C sum_{p: |p-y| <= m+4} r(V_p)(1+|p-y|)^{-2}.
Proof. Fix p, s = |p-y|. If dist(p,P_ij) <= 4 then s <= |P_ij - y| + 4 <= i+j+4. Let i >= j, i >= 1. Given z', the event says that z lies in a ball of radius 4m/i: at most (8m/i+1)^4 <= (9m/i)^4 sites, probability <= (9m/i)^4 (4/m)^4 = (36/i)^4. Sum over j <= i:
C i^{-3}; over i >= max(1,(s-4)/2): C(1+s)^{-2}. Same for j >= i. i = j = 0 matters only for s <= 4. For S_m there is no sum over j: C(1+s)^{-3}. QED

### 6.3 Good points
For rho >= 1 let G_rho(y) = sum_{p: |p-y| <= 60 rho} r(V_p)(1+|p-y|)^{-2}.
 (a) If y is not in U and 121 rho <= s_*, then G_rho(y) <= C a rho^2. [By (U), sum_{|p-y|<=s} r(V_p) <= 24a(2s+1)^4; sum over dyadic shells 2^j <= s < 2^{j+1}: C a sum_j 2^{4j-2j}.]
 (b) If W is a box with >= rho sites on each side, all within 40rho of a point y_0 outside U, and 101rho <= s_*, then the average of G_rho over W is <= C a rho^2.
     [sum_{y in W} G_rho(y) <= sum_{|p-y_0| <= 100rho} r(V_p) sum_{|y-p| <= 60rho} (1+|y-p|)^{-2} <= C a rho^4 . C rho^2, and |W| >= rho^4.]
For a 0-cell v let gen(v) be the largest generation of an accepted box containing v and lam(v) = lam_{gen(v)}; the boxes at v have generation gen(v) or gen(v)-1. If v is not in U put y(v) = v (here lam(v) = 1). If v is in U and gen(v) >= 1, then dist(v,U^c) < 6lam(v) (A1), and (b) with
rho = 4lam(v), W = Q(v, 2lam(v)) (4lam(v)+1 sites per side) gives a point y(v) in W, the first one in a fixed order, with G_{4lam(v)}(y(v)) <= C_4 a lam(v)^2. By (a) the same bound holds if v is not in U.
(lam(v) <= lam_1 <= a^{-1/2} here, so C_1 = 10^3 is enough for all uses of (U).)

### 6.4 Transports on the edges and holonomy of the 2-cells
Let e = [v,v'] be a 1-cell with gen(e) >= 1, lam = lam(e) = lam_{gen(e)}. Then lam(v), lam(v') are lam or lam/2. Let W_e = Q(v,8lam) (16lam+1 sites per side), m = 64lam, and for z in W_e  A^{(m)}(z) = V(gam^{(m)}_{y(v)z})V(gam^{(m)}_{z y(v')}). With M' = V(gam_{zz'}),
A(z)A(z')^{-1} = [hol of the triangle (y(v),z,z')] times a conjugate of [hol of (y(v'),z,z')]^{+-1}, so r(A(z)A(z')^{-1}) <= D_m(y(v),z,z') + D_m(y(v'),z,z'). By 6.2 the mean over z, z' in W_e is <= C(G_{4lam(v)}(y(v)) + G_{4lam(v')}(y(v'))) <= C a lam^2 (the range m+4 <= 68lam is
below 240 lam(v)). Hence there is z_e in W_e (take the first) whose mean over z' alone is <= twice that. By Markov's inequality, for every eta > 0, all z' in W_e except a fraction eta satisfy
      r( A^{(m)}(z_e) A^{(m')}(z')^{-1} ) <= (C/eta) a lam^2   for both m' = 64lam and m' = 128lam      ((6.2) for the second).                                                (6.3)
Define T_e = A^{(m)}(z_e), except: T_e = V_e if both ends of e lie outside U (then e is a unit link, lam = 1, and (6.3) holds with T_e in place of A(z_e) for all z', because the loop v -> z' -> v' -> v is filled by C plaquettes at distance <= C from v, each with r <= Ca by (U));
T_e = 1 if gen(e) = 0. T_{e^{-1}} = T_e^{-1}.
**Lemma 6.3.** For every 2-cell F, of generation g, the holonomy of T around F satisfies r(hol_F) <= C_5 a lam_g^2.   (Note a lam_g^2 <= a lam_0^2 <= 4.)
Proof. If g = 0: r <= 2 <= 2a lam_0^2, since lam_0 = 2^{K_0+1} > a^{-1/2}. If g >= 1, F has q <= 8 edges e_1,...,e_q of generations g or g+1 (so all of generation >= 1), with vertices v_1,...,v_q. Q(v_1,lam_g) is contained in every W_{e_j} (radius >= 4lam_g about a point at distance <= lam_g from v_1)
and |W_{e_j}| <= 8^4 |Q(v_1,lam_g)|. With eta = 1/(9 8^4) some z' in Q(v_1,lam_g) is good for all edges, with the common path parameter m' = 64lam_g (= 64lam(e_j) or 128lam(e_j)). So T_{e_j} = u_j A_j, r(u_j) <= C a lam_g^2, A_j = V(gam_{y(v_j)z'})V(gam_{z'y(v_{j+1})}), and
A_1A_2...A_q = 1 because consecutive paths cancel. Hence r(T_{e_1}...T_{e_q}) <= sum_j r(u_j). QED

### 6.5 Two extension lemmas
**Lemma 6.4 (Lipschitz maps into G; the only topological step).** Let j = 1 or 2, D = prod_{i<=j+1}[0,l_i] with integers l_i in [lam/2, lam], lam >= 1, M >= 0. Let g be a G-valued function on the sites of the boundary of D with
r(g(x)g(y)^{-1}) <= mu/lam for sites joined by a link of the boundary, mu <= M. Then g extends to the sites of D with r(g(x)g(y)^{-1}) <= C(G,M) mu/lam for all links xy of D (also those joining two boundary sites through the interior, when some l_i = 1). For j = 1 the proof uses pi_1(G) = 0, for j = 2 it uses pi_2(G) = 0.
Proof. r(gh^{-1}) and a bi-invariant Riemannian distance are equivalent. Two boundary sites x, y are joined by a boundary path of length <= C|x-y|, so g is Lipschitz: distance of g(x), g(y) at most C mu|x-y|/lam.
*Case 1, mu <= mu_0(G).* All values are in a small ball: g = exp(Y)g(x_0), Y Lie-algebra valued, Lipschitz with constant C mu/lam. Extend Y componentwise by McShane's formula min_y( Y_i(y) + C mu|x-y|/lam ), truncated at the size of Y. exp is Lipschitz.
*Case 2, mu_0 < mu <= M.* It is enough to find an extension with steps <= C(G,M)/lam. If lam <= lam_2(G,M), put g = 1 at the interior sites (steps <= 2 <= 2lam_2/lam). If lam > lam_2, scale D by 1/lam and then to the unit cube I^{j+1} (affine map, bi-Lipschitz with constant 2).
Interpolate g multilinearly (in the matrix space of the representation) over the unit cells (edges or squares) of the boundary grid; the steps are <= CM/lam_2, so the interpolation stays in a tubular neighbourhood of G, and the smooth retraction onto G gives a map
g_1: boundary of I^{j+1} -> G with Lipschitz constant <= C(G)M =: M', equal to g at the sites. (i) *Each* such map has a Lipschitz extension to I^{j+1}: a continuous extension exists because pi_j(G) = 0; let N(x) be the cube norm centred at the midpoint c (N = 1 on the boundary) and
pi the radial projection; use g_1(pi(x)) for 1/2 <= N <= 1 and the continuous extension, shrunk by 2, for N <= 1/2; approximate this map uniformly by a Lipschitz matrix-valued map, interpolate between the two with a cutoff in 2/3 <= N <= 5/6, and retract onto G.
(ii) *Uniform constant:* the set of M'-Lipschitz maps from the boundary to G is compact in the uniform norm (Arzela-Ascoli). If g_1 has an extension with constant k and |g_2 - g_1| <= tau_1(G) uniformly, then g_2 = exp(Z)g_1, |Z| small, Z Lipschitz with constant CM', and
exp((2N(x)-1)Z(pi(x)))g_1(pi(x)) for N >= 1/2, the extension of g_1 shrunk by 2 for N <= 1/2, extends g_2 with constant C(k+M'). A finite tau_1-net gives one constant for all. Take the first net element that is close enough: Borel. QED

**Lemma 6.5 (linear extension of cochains).** Let F = prod_{i<=k}[0,l_i], k = 3 or 4, integers l_i in [lam/2,lam], and let A be a 1-cochain on the links of the boundary of F with values in a normed space, |A_e| <= al/lam, |(dA)(q)| <= al/lam^2 for the unit squares q of the boundary.
There is a linear extension to the links of F with |A_e| <= C al/lam, |(dA)(q)| <= C al/lam^2 for all unit squares.
Proof. On a unit (k-1)-cube of the boundary with coordinates t let A^W = sum_i sum_{eps} A_{(i,eps)} prod_{j != i} beta_{eps_j}(t_j) dt_i, beta_1(t) = t, beta_0(t) = 1-t, the sum over its edges in direction i at the corners eps. The tangential part on a face depends on the edges of this face only,
so A^W is a form on the boundary with continuous tangential components; its integral over a link e is A_e; and dA^W = sum_{i<i'} sum_eps (dA)(q_{ii',eps}) prod_{j != i,i'} beta_{eps_j}(t_j) dt_i dt_{i'} (direct computation). So |A^W| <= C al/lam, |dA^W| <= C al/lam^2.
Let c be the centre, N(x) = max_i 2|x_i-c_i|/l_i, pi(x) = c + (x-c)/N(x) in the boundary, chi(N) = max(0,2N-1), and At = chi(N) pi^*A^W (0 for N <= 1/2). The cones with apex c over the unit cells of the boundary divide {N >= 1/2} into finitely many convex polyhedra; on each of them N is affine
and pi is smooth with values in one closed unit cell, |D pi| <= C, |DN| <= C/lam; on common faces the tangential parts agree. Hence |At| <= C al/lam, |dAt| <= |chi'| |dN||pi^*A^W| + |pi^*dA^W| <= C al/lam^2 on each piece. Put At_e = int_e At. On the boundary N = 1, pi = id: At_e = A_e.
A unit square q of F is cut by these polyhedra (and by {N = 1/2}, where At = 0) into finitely many convex polygons; Stokes' theorem on each and equality of the tangential parts on common sides give (d At)(q) = int_q dAt. QED

### 6.6 Extension over 3- and 4-dimensional boxes
**Lemma 6.6.** Let k = 3 or 4, F = prod_{i<=k}[0,l_i], integers l_i in [lam/2,lam], lam >= 1, M >= 1, Y a G-valued field on the links of the boundary of F with r(Y_q) <= u/lam^2 for all unit squares q of the boundary, 0 <= u <= M.
Then Y extends (Borel) to the links of F with r(Y_q) <= C(G,M) u/lam^2 for all unit squares q of F.
Proof. *Gauges.* D_- = {x_k = 0}, D_+ = closure of the rest of the boundary (top {x_k = l_k} and sides), S = D_- cap D_+ = boundary of D_-. A gauge function phi acts by Y^phi_{xy} = phi(x)Y_{xy}phi(y)^{-1}. On D_- let phi_-(x) = product of Y along the path from the corner 0 to x that first uses direction 1,
then 2, ..., k-1. Then Y^{phi_-}_{xy} is the holonomy of a loop which bounds a strip of at most (k-2)lam unit squares of D_-: r <= 2u/lam. On D_+ let phi_+(x) = product along the same kind of path in the top face from (0,l_k) to (x',l_k), then straight down to x = (x',x_k) (inside the sides).
Vertical links become 1; a horizontal link of the top or of a side is the holonomy of a loop bounding at most (k-2)lam squares of the top and a vertical strip of at most lam squares, which lies in the same side: r <= 3u/lam.
*Matching.* On the sites of S put g(x) = phi_+(x)phi_-(x)^{-1}. From Y^{phi_+}_{xy} = g(x)Y^{phi_-}_{xy}g(y)^{-1} we get r(g(x)g(y)^{-1}) <= 5u/lam for the links xy of S. S is the boundary of the (k-1)-dimensional box D_-: a circle for k = 3, a 2-sphere for k = 4. By Lemma 6.4 with j = k-2, mu = 5u, g extends to the
sites of D_- with steps <= C(G,M)u/lam. Let phi = phi_+ on D_+, phi = g phi_- on D_- (they agree on S). Then r(Y^phi_e) <= C_9u/lam on ALL links of the boundary, C_9 = C_9(G,M).
*Extension.* If C_9u/lam <= c_0(G): put A_e = log Y^phi_e, |A_e| <= Cu/lam. For a unit square q of the boundary |(dA)(q)| <= C( r(Y_q) + max|A_e|^2 ) <= C(1+M)u/lam^2. Extend A by Lemma 6.5, put Y^phi_e = exp A_e on the interior links, phi = 1 at the interior sites, and undo the gauge.
Then r(Y_q) <= C( |(dA)(q)| + max|A_e|^2 ) <= C(G,M)u/lam^2. If C_9u/lam > c_0: then lam < C_9M/c_0, so u/lam^2 > (c_0/C_9)(c_0/(C_9M)) = c_1 > 0; put Y = 1 on the interior links: r <= 2 <= (2/c_1)u/lam^2. QED

### 6.7 Proof of Lemma 6.1
Define Y on the links of T cell by cell. *1-cells:* e of length |e|: Y = T_e on its first link, 1 on the others. *2-cells* F, sides l_1,l_2 in [lam_g/2,lam_g]: the holonomy h around F has r(h) <= C_5a lam_g^2 (6.3); h = exp X with |X| <= C r(h) (G is compact and CONNECTED, so exp is onto). Let P = 2(l_1+l_2).
A gauge transformation phi of the boundary sites (1 at the base corner) turns all boundary links into exp(X/P) (positive orientation of the boundary). Let om be a real 1-cochain on the links of F equal to 1/P on the positively oriented boundary links, with (d om)(q) = 1/(l_1l_2) for every unit square
(it exists: the total sum_q (d om)(q) = 1 is the boundary circulation). Put Y = exp(om_e X) inside and undo phi (phi = 1 inside). All squares of F have r(Y_q) = r(exp(X/(l_1l_2))) <= C|X|/(l_1l_2) <= C_6a.
*3-cells*, then *4-cells* (the accepted boxes): the boundary of such a cell F of generation g is a union of cells of one dimension less, so Y is defined on it and r(Y_q) <= C'a there; apply Lemma 6.6 with lam = lam_g, u = C'a lam_g^2 <= 4C' = M. The bound on F is C(G,4C')C'a. Two applications give C_G.
Every link lies in exactly one open cell, so Y is well defined; every plaquette lies in an accepted box, so r(Y_p) <= C_Ga for all p. A link with both ends outside U is an edge of unit cubes only (A1), so it is a 1-cell with Y_e = T_e = V_e. Put Vext = Y. All choices were "the first in a finite list" or Borel functions
(log, exp, linear maps), and the cell structure depends on V through the finitely valued set U: Vext is a Borel function of V. QED

### 6.8 Remarks (answers to point 4)
 - *Where the periods enter:* only through l >= 4s_* >= 4C_1a^{-1/2}: (1) the boxes in the definition of U are embedded; (2) each circle can be cut into >= 4 arcs of length ~ a^{-1/2}; (3) the triangles of 6.2 lie in one chart. The circles are cut independently; no relation between the n_i is used.
 - *U containing cross sections, or everything.* The cells are never larger than 2a^{-1/2} << l. Deep inside U the field is prescribed on the 1-cells of the mesh of size lam_0 by T_e = 1, the holonomies of the 2-cells are then only bounded by 2, and this costs curvature 2/lam_0^2 <= C a. So holonomies around
   the torus, or around a hole of U, are never an obstruction: they are spread over cells of size a^{-1/2}. If U = T, then T_e = 1 for all e and Vext = 1.
 - *pi_3 does not enter:* the 4-cells are filled from their boundary fields; no map from a 3-sphere has to be extended.
 - The lemma is of course also proved for cubes; it confirms TC Lemma 6 (certified by R1 and CK) by an independent argument.
Status: PROVED (uses only H0, Cartan's theorem pi_2(G) = 0, Arzela-Ascoli).

## 7. The unit-scale density on T: regions, gain, chessboard (point 5)

### 7.1 Setting
T admitted with all sides multiples of 4B; v = V(T) = number of sites of the unit lattice on T. All constants below depend on the schedule (on bbar), never on T, K, N. h = z_0 in [bbar/2, 2bbar], t = t_0, varpi = varpi_0, h t^2 between c varpi^2 and C varpi^2 [p.38, 195];
log h, r = r_0 (localisation radius), w = w_0 = exp(-varpi^{1/5}), delta = delta_0.
rho = e^X Xi, X = -h A_base - sum_i 1_{G_{X_i}}I_i, Xi(V) = sum over admissible families b of prod_{alpha in b} K_alpha(V): supports X_alpha pairwise disjoint, nonempty flag sets D_alpha with union Bad(V) = {x : f(x) > t}, and K_alpha = 0 unless D_alpha = Bad(V) cap X_alpha [p.45].
K_alpha(V) reads only links with both ends in the collar X_alpha^+ = {y : dist(y,X_alpha) <= 1} [final-flag convention, p.44, l.2429-2433].
J_m = smoothing index of level m, J_m <= J_0 + m [p.194]; D_1 = C log h (large multiple, >= J_0); d >= 3D_1 + 5; a = eps t (eps small, depends on G); s_* = ceil(C_1a^{-1/2}); B odd, B >= C d^9; l_adm >= 4s_*, 4B.
Kinetic rows: for a row p (plaquette and symmetry channel)
      Y_p(V) = h psi(r(V_p)) + (h/2) m_p(V) |(l^{<=D_1}_V k)_p|^2 >= 0,   psi(r) = c_d r^2/2 (r <= t), b_c t r (r > t),
channel average understood; l^{<=D_1} = the row kernel restricted to paths of length <= D_1. m_p reads plaquettes at distance <= C(1+log(1/t)) <= D_1 [p.45, l.2519]. So Y_p reads only links at distance <= D_1+1 from p.

**Lemma 7.0.** X = -sum_p Y_p + X_rem with |X_rem| <= C v and |X_rem(V) - X_rem(V')| <= C n if V, V' differ only on links meeting a set of n sites. Zh := int rho >= e^{-C v log h}. |Xi| <= e^v.
Proof. On m_p = 1 all plaquettes q read by the row satisfy r_q <= t e^{d(p,q)/r_sel}, so (row kernel times this growth summable [p.45, l.2512-2516]) |(l_Vk)_p| <= Ct, and the part of paths longer than D_1 is <= Ct e^{-cD_1}: tail of the square <= C h t^2 e^{-cD_1} <= 1.
The C_3, C_4, C_2 terms are <= C h t^3, C h t^4, C Upsilon t^2 per site, the E_i at most C(1+r)^4 delta per site in the hit form; all <= 1 per site for bbar large. Each term is bounded by its supremum and reads only its support and collar: difference <= 2 x (hits of the n sites).
Lower bound of Zh: restrict every link to the ball of radius c h^{-1/2}: no flags, Xi = 1, |X| <= Cv, Haar measure >= h^{-Cv}; elsewhere rho >= 0. |Xi| <= prod_x (1 + sum_{alpha containing x}|K_alpha|) <= e^{wv}. QED   [TC 7(iii); only sums over sites: any shape.]

### 7.2 Regions and replacement
Let U = U(V), Vext = Vext(V) be as in Lemma 6.1 (a = eps t). U^{(d)} = {x : dist(x,U) <= d}. A *region* E_C is a nearest-neighbour connected component of U^{(d)} that contains a flagged site; Reg(V) = set of regions; Bad_C = Bad(V) cap E_C. Since f > t > a at a flagged site, Bad(V) is contained in U
(radius 0 boxes) and is the disjoint union of the Bad_C. A link meets at most one region (adjacent sites of U^{(d)} are in the same component).
 (F) If y is in U and dist(y,E) <= d for a region E, then y is in E. [The ball Q(y,d) is contained in U^{(d)}, connected, and meets E.]
Noise: eta_e, e over the links, independent, distributed by Haar measure restricted to the ball r(eta) <= ct. For a set J of regions let V(J) be the field obtained from V by replacing V_e by Vext_e eta_e on every link meeting a region NOT in J.

**Lemma 7.1.** (i) Bad(V(J)) = union of the Bad_C, C in J. Given V, the replaced links have a density <= e^{C n log h} with respect to Haar measure, n = number of sites of the replaced regions.
(ii) Let E be a union of regions, n = |E|, I_E = {rows p : dist(p,E) <= D_1+2}, V' = V with all of E (and nothing else) replaced. Then |I_E| <= C d^4 n, Y_p(V') = Y_p(V) for p not in I_E, 0 <= Y_p(V') <= C varpi^2 for p in I_E, and sum_{p in I_E} Y_p(V) >= c varpi^2 n/d^4.
Proof. (i) Let E = union of the replaced regions, p a plaquette with a link meeting E. Its sites are within distance 1 of E. A link e of p that is not replaced has both ends outside E and within distance 1 <= d of E, so outside U by (F), so V_e = Vext_e. Hence
r(V'_p) <= r(Vext_p) + 4ct <= (C_G eps + 4c)t <= t/2. So no plaquette touching a replaced link is bad; other plaquettes are unchanged. If C is in J and x in Bad_C, a bad plaquette at x has all its sites flagged, hence in E_C, and no link of it meets another region: it stays bad. Sites outside all regions
are not flagged before or after. At most 8n links are replaced and the ball has Haar measure >= h^{-C}.
(ii) Y_p reads plaquettes within D_1+1 of p: first two claims. A plaquette q read by a row p in I_E is within 2D_1+4 <= d-1 of E. If q touches E it is good after replacement by (i); otherwise its sites are outside E and within d of E, so outside U by (F) (this covers also flags of regions that are not replaced): r(V_q) <= a < t.
So all plaquettes read are <= t and Y_p(V') <= C h t^2 <= C varpi^2.
Lower bound. Let Q range over the generating boxes (average of f > a, radius <= s_*) contained in E. Every x in E is within d of a point of U in the same component, which lies in such a Q (Q is connected, Q in U). Let Q^+ be the dilation by 1. Choose, by decreasing radius, a maximal family Q_1, Q_2,... with disjoint Q_j^+.
Every Q has Q^+ meeting some Q_j^+ with radius s_j >= s(Q), so Q is inside the box of radius 3s_j+2 about the centre of Q_j, and E is covered by the boxes of radius 3s_j+2+d: n <= sum_j (6s_j+2d+5)^4 <= C d^4 sum_j |Q_j|.
Let P_j be the plaquettes with a vertex in Q_j: |P_j| <= 24|Q_j|, the P_j are disjoint and in I_E, and sum_{P_j} r_p >= (1/4) sum_{Q_j} f > (a/4)|Q_j|. Either the plaquettes with r_p > t supply (a/8)|Q_j|: then sum_{P_j}Y_p >= h b_c t (a/8)|Q_j| >= c varpi^2|Q_j|; or those with r_p <= t do, and by Cauchy-Schwarz
sum_{P_j} Y_p >= (h c_d/2)(a|Q_j|/8)^2/(24|Q_j|) >= c varpi^2|Q_j|. Sum over j. QED
Changes against TC Lemma 7(i),(ii) (lines 112-113, proof 116-117): none in substance; d >= 3D_1+5 as in R1, CK; the only properties of T used are that boxes of radius <= s_* <= l/4 are embedded and that balls have at most (2s+1)^4 sites. Regions may wind around T.

### 7.3 Chessboard estimate with unequal sides
**Lemma 7.2.** Let every side of T be a multiple of 4B, B odd, B >= C d^9. Let rho be the level-0 density of a chain that starts from the Wilson action at some depth N (own block kernels), E_rho its normalised expectation. For every set I of rows
      E_rho exp( th sum_{p in I} Y_p ) <= exp( C |I| B^4 log h ),    th = 1 - C(D_1+J_0)/B.                                                              (7.1)
Proof. *Tiles.* For u in {0,...,B-1}^4 tile T by the cubes of side B centred at the points of u + BZ^4. In direction i there are m_i = R_i/B tiles, an EVEN number (a multiple of 4), different numbers for different i being allowed. The seams x_i = u_i + B/2 mod B lie at half-integers. Since 1/a_N = L_1...L_N is odd, a half-integer is the
midpoint of a link of the bare lattice, and the reflection x_i -> 2u_i + B - x_i maps a_jZ to itself for every j <= N (2u_i+B is an integer) and commutes with the projection to nearest roots (odd L_j). The seam antipodal to a seam in direction i is at distance R_i/2 = B(m_i/2): again a seam.
*Reflection positivity* of the bare Wilson measure on T for the pair of antipodal seams in direction i: the proof of [p.260-261, l.15579-15596] uses two parallel seams through link midpoints, gauge fixing of the crossing links and the positive definite kernel exp(b Re tr(AB*)); the three transverse sides are arbitrary.
*Chessboard inequality* for bounded gauge invariant functions phi_c of the bare field strictly inside the tile c, c in the array C = prod_i Z/m_iZ:
      |om( prod_c R_c phi_c )| <= prod_c z(phi_c),   z(phi) = om( prod_{c in C} R_c phi )^{1/|C|},                                                      (7.2)
R_c the reflection copy. The proof of (23.10) [p.261, l.15630-15643] on C: normalise the phi_c by z(phi_c)+eps'; let M_* be the maximum of |om| over all assignments of these finitely many functions to the cells, suppose M_* > 1. For any direction i and any opposite pair of seams the reflection-positive Cauchy-Schwarz inequality bounds the square
of the value of a maximal assignment by the product of the values of the two assignments that copy one half (m_i/2 slices) onto the other, each <= M_*; so both are maximal. Among the maximal assignments take one with a longest run of equal consecutive slices in direction 1. If the run is shorter than m_1/2, copy the half that ends with the run:
the run doubles, contradiction; if it is >= m_1/2, copy a constant half: a maximal assignment constant in direction 1. Repeat in directions 2, 3, 4; copying in direction i preserves constancy in the previous directions. The result is a homogeneous assignment with value < 1, contradiction. Only "m_i even for each i" is used; the m_i need not be equal.
*From level 0 to the bare field.* Given the bare field, a level-0 link in a set A is a function of the bare links, tags and block noises within J_* := C sum_m (J_m+1)a_{m-1} <= C(J_0+1) of A, and for disjoint dependence regions these data are conditionally independent (H9). For the tiling u let I_u be the rows p of I whose reading set (radius D_1+1) is at
distance > J_* from all seams. Let F_c = exp( sum over p in I_u in tile c of Y_p ): bounded, gauge invariant, >= 1. Then E_rho prod_c F_c = om( prod_c phi_c ), phi_c = E[F_c | bare field], a bounded gauge invariant function of the bare links strictly inside tile c. The block law is covariant under reflections, so R_{c'}phi_c = E[R_{c'}F_c | bare], and by
conditional independence again z(phi_c)^{|C|} = E_rho prod_{c'} R_{c'}F_c = E_rho exp( sum_{p in J} Y_p ), J the set of all copies of the rows of I_u in tile c (each row at most once; reflections permute rows and channels and preserve Y).
By Lemma 7.0  E_rho exp(sum_J Y_p) = Zh^{-1} int exp( -sum_{p not in J} Y_p + X_rem ) Xi dV <= e^{C v log h + C v + v}. With |C| = v/B^4: z(phi_c) <= e^{C B^4 log h}; z = 1 for a tile without rows of I_u. So E_rho exp(sum_{I_u}Y_p) <= exp(C|I|B^4 log h).
*Average over u.* A row p is in I_u for all but a fraction <= 8(D_1+J_*+3)/B of the B^4 values of u. As Y_p >= 0, th sum_I Y_p <= B^{-4} sum_u sum_{I_u}Y_p, and Hoelder's inequality gives (7.1). QED
Unequal sides change nothing except the notation m_i. The multiple 4 (not 2) is only used to have R_i/a_N divisible by 4 as the text wants. The exponent of (23.9), (s/R)^4 in the text, is 1/|C| = B^4/V(T).
Status of section 7: PROVED relative to H1 (class and bounds at level 0 on T), H9, H10.

## 8. Comparison of the two signed gases, loss linear in V(T) (point 6)

Setting of section 7. Let rho = e^X Xi be the level-0 density on T of the depth-N chain, and let Xit be a second forced gas on the SAME label list (same supports X_alpha, flag sets, predicates and collars) with coefficients Kt_alpha; both have hit norm
sup_x sum_{alpha containing x} e^{4 s_alpha}||K_alpha||_inf <= w, s_alpha := d_r(X_alpha) >= 1 (a_in >= 4). Put d_alpha = ||Kt_alpha - K_alpha||_inf, M_alpha = max(||K_alpha||_inf, ||Kt_alpha||_inf).

**Proposition 8.1.**   Zh^{-1} int e^X |Xit - Xi| dV  <=  exp( sum_alpha d_alpha e^{s_alpha} ) - 1.
Only positivity and reflection positivity of the ONE chain rho are used. V(T) enters only through the sum over alpha.

*Step 1: macrolabels.* Fix V and the noises eta. For J in Reg(V) write Xi(J) := Xi(V(J)) (V(J): all regions outside J replaced). By 7.1(i) Bad(V(J)) = union_{C in J} Bad_C. Let b be admissible for V(J) with nonzero weight. Join alpha in b and C in J if X_alpha^+ meets E_C. Every alpha has a flag, which lies in some C in J; every C in J has a
flag, covered by some alpha. So each connected component of this bipartite graph is a pair P = (A_P, R_P), A_P a nonempty set of labels, R_P a nonempty set of regions, and union_{A_P} D_alpha = union_{R_P} Bad_C. For alpha in A_P no link met by a region of J outside R_P has both ends in X_alpha^+, so
K_alpha(V(J)) = K_alpha(V(R_P)). Call *macrolabel* any pair P with these properties (pairwise disjoint supports, connected graph, flags match), weight wt(P) = prod_{alpha in A_P} K_alpha(V(R_P)); wt~(P) the same with Kt. Two macrolabels P, P' are *compatible* if
  (c1) R_P, R_P' are disjoint;  (c2) no support of A_P meets a support of A_P';  (c3) no collar X_alpha^+, alpha in A_P, meets a region of R_P', and vice versa.
Then Xi(J) = sum over sets of pairwise compatible macrolabels whose region sets partition J, of prod wt(P): the map b -> components is a bijection onto these sets ((c3) guarantees that the components of the union are the given P's).
For a compatible family S and J disjoint from the regions of S, let Xi(J;S) be the same sum restricted to macrolabels compatible with all members of S. Xi(J; empty) = Xi(V(J)) >= 0 for almost all (V,eta): given V the replaced links have a density, so V(J) avoids the null set where rho < 0.

*Step 2: two identities* (finite sums over sets of regions; the label sums converge absolutely). For J disjoint from R(S_0) (R(S) = union of the region sets in S):
      Xi(J;S_0) = sum_S (-1)^{|S|} prod_{P in S} wt(P) Xi(J - R(S); S),    S over compatible families in J (also empty) all of whose members are INcompatible with some member of S_0;               (8.1)
      Xit(J;empty) - Xi(J;empty) = sum_{S nonempty} prod_{P in S}( wt~(P) - wt(P) ) Xi(J - R(S); S),    S over all compatible families in J.                                              (8.2)
Proof. (8.1): the restriction in Xi(J;S_0) is prod_P (1 - 1[P incompatible with S_0]) over the members P of a partition family; expand; for a fixed set S of factors "-1[...]" the other members run over the partition families of J - R(S) compatible with S. (8.2): expand prod( wt + (wt~ - wt) ) in the same way. QED
[Finite test, section 12: the partition formula, (8.1), (8.2) and (8.3) hold exactly in 2328 small random cases; without (c3) the partition formula, (8.2), (8.3) fail.]
Start with (8.2) for J = Reg(V) (V(J) = V) and insert (8.1) repeatedly until the last factor is Xi( . ;empty). Each nonempty family uses up at least one region, so this ends, and
      Xit(V) - Xi(V) = sum_{k >= 1} sum_{(S_1,...,S_k)} prod_{P in S_1}(wt~-wt)(P) prod_{j=2}^k (-1)^{|S_j|} prod_{P in S_j} wt(P)  Xi( V(Reg(V) - R(S_1) - ... - R(S_k)) ),                          (8.3)
S_1,...,S_k nonempty compatible families with disjoint region sets, every member of S_{j+1} incompatible with some member of S_j. Every term ends in a complete sum, which is >= 0. No restricted signed sum is estimated or divided by.
|wt(P)| <= prod_{A_P} M_alpha and |wt~(P) - wt(P)| <= sum_{alpha* in A_P} d_{alpha*} prod_{A_P - alpha*} M_alpha (telescoping).

*Step 3: gain.* Let a term of (8.3) use the regions E_{C_1},...,E_{C_q} (as site sets), E their union, n = |E|. For fixed site sets,
      Zh^{-1} int dV E_eta 1[E_{C_1},...,E_{C_q} in Reg(V)] e^{X(V)} Xi(V')  <=  exp( -c' varpi^2 n/d^4 ),    V' = V with E replaced.                                                 (8.4)
Proof. By 7.0, 7.1(ii): X(V) - X(V') <= Cn - c varpi^2 n/d^4 + sum_{I_E} Y_p(V'), and (1-th) sum_{I_E}Y_p(V') <= C(D_1+J_0)B^{-1} d^4 n varpi^2 <= c varpi^2 n/(4d^4) because B >= C d^9 >= C d^8 (D_1+J_0). So e^{X(V)}Xi(V') <= exp(-(3c/4)varpi^2 n/d^4 + Cn) Psi(V'), Psi := exp( X + th sum_{I_E} Y_p ) Xi >= 0 a.e.
Fix V. The replaced links are Vext_e eta_e with Vext = Vext(V); their law is bounded by e^{Cn log h} times Haar measure, and Haar measure is invariant under W -> Vext_e W, so E_eta Psi(V') <= e^{Cn log h} int dW_E Psi(V outside E, W_E) (integral over the links meeting E). The right side no longer depends on V on the links meeting E: drop the indicator,
integrate these old links to 1, and get e^{Cn log h} int Psi(V)dV = e^{Cn log h} Zh E_rho exp(th sum_{I_E}Y_p) <= Zh exp( Cn log h + C d^4 n B^4 log h ) by (7.1). By (s5), varpi^2 >= C d^8 B^4 log h (B ~ d^9, d ~ log h: (log h)^45), this is (8.4) with c' = c/2. QED
(If E = T, e.g. a region that fills the torus, nothing changes: Vext = 1 or any filling, I_E = all rows.)

*Step 4: summation.* By (8.3), (8.4) and Tonelli, the left side of 8.1 is at most the sum over all abstract terms ((S_j), a marked label alpha*(P) in each P of S_1) of prod_{marked} d_alpha prod_{other labels} M_alpha prod_{regions} W(E_C), W(E) = exp(-c'varpi^2|E|/d^4), where regions are now arbitrary connected site sets.
Encode a term by a forest whose nodes are its labels and regions. No node occurs twice: regions are used once, and a label has a nonempty flag set inside the regions of its own macrolabel. For P in S_1 take a spanning tree of its bipartite graph rooted at alpha*(P). For P in S_{j+1} take the first pair (node x of a member of S_j, node y of P) that witnesses
incompatibility - y a label whose support meets the support of the label x, or a label whose collar meets the region x, or a region met by the collar of the label x - attach y to x by an edge marked "inter", and take a spanning tree of P rooted at y, edges marked "intra". The term is recovered from the marked forest: delete the inter edges, the components are the
macrolabels, the number of inter edges to the root gives j, the roots are the marked labels. So the sum over terms is at most the sum over marked forests with distinct roots.
Let size(alpha) = s_alpha, size(E) = |E|. For a node x let tau(x) be the sum over the possible sets of descendants (product of the weights of the descendants). The children of x form a set of distinct marked nodes, so tau(x) <= exp( sum_{(y,mark)} weight(y)tau(y) ). *Claim* tau(x) <= e^{size(x)}: by induction on the depth it is enough that
      sum over possible marked children y of x of weight(y)e^{size(y)} <= size(x).
 - x a label: child labels (supports meet): <= |X_x| 2w; child regions (two marks, meet the collar): <= 2 81|X_x| sum_{E connected, containing a given site} e^{|E|}W(E) <= C|X_x| sum_{n>=1} C^n e^{-c'varpi^2n/d^4} <= C|X_x|e^{-c'varpi^2/(2d^4)}; |X_x| <= C(1+r)^4 s_x [p.46, l.2567]. Total <= s_x since C(1+r)^4( w + e^{-c'varpi^2/(2d^4)} ) <= 1.
 - x a region E: child labels (two marks) whose collar meets E: <= 2 81|E| 2w <= |E|.
   (Here sum_{alpha containing x} M_alpha e^{s_alpha} <= 2w.)
Therefore the sum over nonempty sets of trees with distinct roots is <= prod_alpha(1 + d_alpha e^{s_alpha}) - 1 <= exp( sum_alpha d_alpha e^{s_alpha} ) - 1. QED

**Proposition 8.2 (TC Prop. 9).** Let all sides of T be multiples of 4B, and let rho_N = e^{X_N}Xi_N, rho_K = e^{X_K}Xi_K >= 0 be the level-0 densities on T of the depth-N chain and of the depth-K chain in the rules of depth N. If their data differ by del = del_K(T) (sum of the normalised norms and |z_0 - zt_0|, as in 5.3) there is C_h with
      2C_h V(T) del <= log(3/2)   ==>   | log Zh^N(T) - log Zt^K(T) | <= 3C_h V(T) del.
Proof. Same kernels, predicates and label lists (rules of depth N; a label that occurs in one of the two families only, e.g. one produced by the rewriting of 4.1, gets the coefficient 0 in the other). |X_N - X_K| <= |z_0-zt_0| sum|A_base| + sum_i sup|E_i - E'_i| + (difference of the prefactor z in the C_{3,4} terms) <= C_h V(T) del everywhere: A_base is bounded per site (r <= 2, clipped, row square <= C per row on m_p = 1), rooted norm per site for E.
In 8.1 with Kt = K of the depth-K chain: sum_alpha d_alpha e^{s_alpha} <= sum_{x in T} sum_{alpha containing x} d_alpha e^{a_in s_alpha} <= V(T) w del <= C_hV(T) del. Put y = C_hV(T)del <= (1/2)log(3/2).
Since e^{X_K}Xi_K >= 0, int e^{X_N}Xi_K lies between e^{-y}Zt^K and e^{y}Zt^K. By 8.1, |int e^{X_N}Xi_K - Zh^N| <= (e^y - 1)Zh^N. Hence e^{-y}(2 - e^y) <= Zt^K/Zh^N <= e^{2y}. As e^y - 1 <= 1.24y <= 1/2 and -log(1-x) <= 1.4x for 0 <= x <= 1/2, |log| <= y + 1.8y <= 3y. QED
(Repairs included: the condition is <= log(3/2), not <= 1 (R1 line 48, CK A.3); one chain only, rho = depth N (R1 line 49); factor 2 for the marks (CK line 61).)
Changes against TC Props 8, 9 for unequal sides: none except v = V(T). The proof is written out because v is no longer a power of one side, and because the symmetric compatibility (c3) makes (8.1), (8.2) exact without the remark of R1 line 45.
Status: PROVED relative to H1, H9, H10 and sections 6, 7.

## 9. Proof of Theorem R and the finite families (point 8)

Let D < 2, w.l.o.g. D >= 1. T_*, h, T_1,...,T_J, c_j as in Theorem R, V_j = V(T_j), l_* = l(T_*), l = min(l_*, l(T_1), ..., l(T_J)).
*Trajectories.* b_N, b_K exist and are unique (2.3, consequence (1)). By 2.4(b) the depth-N chain at b_N and the depth-K chain at b_K exist on every T_j; by 4.2 the depth-K chain exists on T_j also in the rules of depth N.
*Splitting.* By (3.1) and 4.2(c), log Z_{b_N}(T_j/a_N) = V_j v_0^N(T_j) + log Zh^N(T_j), log Z_{b_K}(T_j/a_K) = V_j vt_0(T_j) + log Zt^K(T_j).

### 9.1 The version with the shortest side of all tori (does not use 5.4)
*Scalars.* Since sum_j c_jV_j = 0: | sum_j c_jV_j v_0^N(T_j) | <= 2 Lambda(l) sum|c_j|V_j (3.2), and in the same way | sum_j c_jV_j vt_0(T_j) | <= 3 Lambda(l) sum|c_j|V_j (4.2(c)). The two depths are treated separately.
*Unit scale.* By 5.3, del_K(T_j) <= C(a_K^D + e^{-c_hl}). If C max_j V_j (a_K^D + e^{-l/C}) <= 1 with C large, 8.2 applies on every T_j and |log Zh^N(T_j) - log Zt^K(T_j)| <= 3C_hV_j del_K(T_j).
*Sum.* | sum_j c_j log Z_{b_N}(T_j/a_N) - sum_j c_j log Z_{b_K}(T_j/a_K) | <= sum_j|c_j|V_j [ 5 C_h e^{-c_hl} + 3C_hC(a_K^D + e^{-c_hl}) ] <= C sum_j|c_j|V_j (a_K^D + e^{-l/C}).
If l >= C s_K with C >= 2/c_h, then e^{-c_hl} <= a_K^2 <= a_K^D, and the bound is C sum_j|c_j|V_j a_K^D.

### 9.2 Theorem R
*Scalars.* Since sum_j c_jV_j = 0, v_0^N(T_*) and vt_0(T_*) may be subtracted:
      sum_j c_jV_j ( v_0^N(T_j) - vt_0(T_j) ) = sum_j c_jV_j { [v_0^N(T_j) - v_0^N(T_*)] - [vt_0(T_j) - vt_0(T_*)] },   at most C(a_K^D + e^{-c_hl_*}) sum_j|c_j|V_j by 5.4(b).
(T_* need not have sides that are multiples of 4B and need not be one of the T_j: its partition function is not used, only the scalars of its chains.)
*Unit scale.* By 5.4(a), del_K(T_j) <= C(a_K^D + e^{-c_hl_*}); if C max_j V_j (a_K^D + e^{-l_*/C}) <= 1 with C large, 8.2 applies on every T_j (it needs only sides that are multiples of 4B and >= l_adm).
*Sum.* The left side of the theorem is <= C sum_j|c_j|V_j (a_K^D + e^{-l_*/C}): this is (ii). If l_* >= C s_K with C >= 2/c_h, then e^{-c_hl_*} <= a_K^2 <= a_K^D: this is (i).
The constants: C_h, c_h, B, l_adm depend on G, the representation and the schedule; C, K_1 also on D. Nothing depends on N, K, h, J, the c_j or the tori. QED

**Corollary 9.1.** (a) T_1 = (u,L,L,L), T_2 = (2u,L,L,L), c = (2,-1): sum c_jV_j = 2V - 2V = 0, sum|c_j|V_j = 4V, max V_j = 2V: the statement of the task.
(b) T_1 = (ku,L,L,L), T_2 = (u,L,L,L), c = (1,-k): sum|c_j|V_j = 2kV. The bound is C k V a_K^D for all k with C k V a_K^D <= 1, C independent of k. (k = 2 is -p_N.)
(c) Any tori T_1,...,T_J with sum c_jV_j = 0: Theorem R itself. Single tori are not covered: V v_0 differs between the depths by an amount of order V a_K^{-4}. If a family with sum c_jV_j != 0 is wanted, add a reference torus with the coefficient that makes the sum 0.
(d) For one torus the unit-scale parts obey |log Zh^N(T) - log Zt^K(T)| <= C V(T)(a_K^D + e^{-l_*/C}).
(e) *Infinite-volume normalisation.* For |h - bbar| < r_b/2 let b_N^R(h) be the bare coupling whose depth-N trajectory on the cube Q_R ends at h. For R <= R': |b_N^R(h) - b_N^{R'}(h)| <= 1.2 eps(R) [at the bare coupling b_N^R(h) the trajectory on Q_{R'} ends at some h', |h' - h| <= eps(R)
(2.4(b)); two targets h, h' at one period have bare couplings at distance <= 1.2|h - h'| (BP, proof of Lemma P2(i), lines 226-230)]. So b_N(h) := lim_{R -> infinity} b_N^R(h) exists. With these couplings, which refer to no torus and do not depend on K,
      | sum_j c_j log Z_{b_N(h)}(T_j/a_N) - sum_j c_j log Z_{b_K(h)}(T_j/a_K) | <= C sum_j |c_j| V(T_j) a_K^D      for all N >= K >= K_1
and all families with sum c_jV(T_j) = 0, sides multiples of 4B and >= l_adm, C max V(T_j) a_K^D <= 1. [Let l(T_*) -> infinity in Theorem R(ii) at fixed N, K, T_j; log Z_b of a finite lattice is continuous in b.]
So along b_N(h) the quantities sum c_j log Z(T_j/a_N) form a Cauchy sequence; their limits exist, with the rate a_K^D, uniformly over all shapes with volume <= c a_K^{-D}.

**Remarks on the range.** (1) The only restrictions on the T_j are l_adm for the sides and c a_K^{-D} for the volume. For a fixed short side u, L may be as large as c_u a_K^{-D/3}, i.e. almost a_K^{-2/3}, against M <= c a_K^{-D/4}, almost a_K^{-1/2}, for the cubes of TC.
In lattice units at spacing a_K the long sides may reach almost a_K^{-5/3} = exp( (5/3) s_K ).
(1') At FIXED tori T_j the bound is a rate of convergence in K; the cleanest form is 9.1(e).
(2) The passage N -> infinity: at fixed tori and a fixed reference torus the depth-N value converges as N -> infinity (cubes: BP Theorem B2; shapes: RC (R9)(e)); Theorem R then bounds the distance of the depth-K value from the limit. (e) gives the convergence independently.
(3) If the tori differ only in some directions A, RC (4.3) gives at ONE depth the scalar error Lambda(l_A), l_A = the shortest CHANGED side. For the difference of two depths 5.4 is stronger.

## 10. Where simple connectedness enters; U(1) (point 7)

**10.1 The place.** pi_1(G) = 0 is used exactly once: Lemma 6.4 with j = 1 (a Lipschitz map from the boundary of a square to G extends over the square). It is used for k = 3 in Lemma 6.6, i.e. to fill the 3-cells from their boundary 2-spheres; then in Lemma 6.1, then in Lemma 7.1(i) (removal of all flags of a region by changing
the field only on the region), then in (8.4). pi_0(G) = 0 is used for the 2-cells (6.7), pi_2(G) = 0 (true for every compact Lie group) for the 4-cells. Sections 2-5 and 9 do not use pi_1(G). The text itself assumes only a compact group with simple Lie algebra [p.14, l.719].

**10.2 For G = U(1) Lemma 6.1 is false.** Take T = (Z/nZ)^4. In the 3-dimensional torus (Z/nZ)^3 put a unit monopole into one unit cube and an antimonopole into a cube at distance n/2, and let theta be the lattice Coulomb flux: d theta = 2 pi( delta_+ - delta_- ), |theta_p| <= C dist(p, monopoles)^{-2}; extend it constantly in
direction 4 (theta_p = 0 for plaquettes containing direction 4). As d theta is in 2 pi Z on every cube and the fluxes through closed surfaces can be adjusted to 2 pi Z by a constant form of size <= C/n^2, there is a U(1) field V with V_p = e^{i theta_p}; f(x) <= C(1+D(x))^{-2}, D = distance to the two world lines.
The average of f over Q(x,s) is <= C D(x)^{-2} if s <= D(x)/2 and <= C s^{-2} for every s [a box of radius s meets the lines in length <= Cs and sum over the 3-ball of radius s of (1+|y|)^{-2} is <= Cs]. So U is contained in the tubes of radius R_a = C'a^{-1/2} around the two lines. If n > 8R_a, the surface S of a 3-dimensional cube of side
~ 3R_a around the first monopole at a fixed time lies outside U. A field Vext as in Lemma 6.1 equals V on S, so the angles of its plaquettes, taken in (-pi,pi), add up to 2 pi over S. If C_Ga < 1, all plaquettes of Vext inside the cube have angles below pi/3 in absolute value; the signed sum over the 6 faces of a unit cube is in 2 pi Z and
smaller than 2 pi, so it is 0; adding over the unit cubes, the sum over S is 0. Contradiction. This holds for every C_G, C_1 (a small). QED (PROVED)
What breaks in the proof is the 3-cell that contains the monopole: the transition map S^1 -> U(1) of Lemma 6.6 has degree 1.
Embedding U(1) as a maximal torus gives the same counterexample for SO(3) (the loop generates pi_1(SO(3)) = Z_2; Z_2 monopoles) and for every G with pi_1(G) != 0 (choose a cocharacter that is not contractible in G; small plaquettes on all cubes inside S force the class of the transition loop in pi_1(G) to be trivial). For SU(2) the same field, in the
subgroup e^{i theta sigma_3}, can be filled: the loop is contractible, at the price of curvature C/R_a^2 = Ca. (This paragraph: ARGUED; it uses the classification of G-bundles over S^2 by pi_1(G) and of bundles with small lattice curvature. Only the U(1) statement is proved here.)

**10.3 What this means.** (a) For U(1), a flagged region cannot be cleaned by a change of the field near it: a monopole loop of diameter lam >> a^{-1/2} forces a change on a surface or volume bounded by the loop, so the gain (8.4), proportional to the size of the consumed region, is not available. (b) U(1) is outside the theorem already for another reason:
C_A = 0, b_1 = 0, bh_m does not grow, there is no schedule S*. (c) Theorem R compares two regularisations of the same quantity. It contains no information on a gap, and I see no reason why its STATEMENT should fail for a weakly coupled theory with pi_1(G) != 0 (one would have to carry the monopole loops as separate objects). So the failure for
U(1) at this place is a limit of the proof, not a test that the statement "knows" about confinement. An argument for a gap that uses Theorem R must fail for U(1) in its other input, the bound (*) on p at one box. (ARGUED)

## 11. What is still weak

W1 (the text). Everything is relative to the November text, which nobody here has verified, and to H0-H10. For unequal sides H1, H2, H4 rest on ONE reading by another worker on the same day (RC (R1)-(R5), (R7), (R9)); it found no step that uses equal sides except the isotropy of eps_kin. A referee report on it is in progress (work/referee/RC_report.md, status INTERIM 2 when I looked: no false step found so far in (R1)-(R9)); it is not finished.
W2 (schedule). The theorem compares two depths of ONE schedule S*. Two schedules, or a trajectory defined without a schedule (e.g. by a lattice spacing measured in physical units), are not compared. The level-0 lattice has h >= bbar with log bbar of order 6*10^9 at least (R1 line 45: condition (s5)): "unit scale" is an extremely small physical length.
W3 (constants). C, K_1, B, l_adm are not explicit. C >= 2/c_h with c_h = 1/(K' bh_1); B is of order (log bbar)^9; l_adm >= 4C_1(eps t_0)^{-1/2}, which grows like bbar^{1/4} up to factors varpi_0 (from the filling lemma); C_h contains the entropy factors of the level-0 gas. "Fixed tori" therefore means:
   fixed in the units a_0 = 1 of the level-0 lattice, but large in these units. Nothing here can be used at a given lattice size.
W4 (prose read-offs). H3 (supports), H4 (sums of F_i(1)), H6 (bounds with E or K = 0, on the complex ball), H7 (rate for the arrays of two depths: the text shows continuity, not a rate), H8 (reset with a small quadratic perturbation) are statements that the text's proofs give but that it does not display.
W5 (contraction L^{-2}). The range 1 <= D < 2 rests on TC Lemma 4 with R1's repairs (mirror labels, k >= 7, J >= 5, P >= 3). With the contraction as printed, (13.1), all statements hold for D < 1 only: replace 5.1 by q_m <= min(1/3, L_m^{-1+eta_m}).
W6 (own arguments, one author). Sections 5.4, 6, 7.2, 8 are written out here and have been checked by nobody else. The points I would attack first: Lemma 6.2 (the random triangles; the exponent of the weight (1+|p-y|)^{-2}), Lemma 6.4 (uniform constant by compactness), step 1 of 5.4 (common part and remainder on the complex ball),
   and the use of (7.1) in (8.4), where the replaced links are integrated against Haar measure. The constant C_G of Lemma 6.1 comes from a compactness argument and is not computable from the proof.
W7 (geometry). Only rectangular tori with periodic boundary conditions, sides multiples of 4B; no twisted or skew tori, no free or fixed boundaries, no sources. The factor B enters through the chessboard estimate only.
W8 (one linear condition). sum_j c_j V(T_j) = 0 is indispensable; the volume must stay below c a_K^{-D}. For a single partition function the theorem says nothing: V v_0 differs between the depths by order V a_K^{-4}.
W9 (meaning). The theorem transports a numerical statement about p, or about any such combination, from one spacing to all finer ones, inside the asymptotically free regime described by the text. It gives no upper or lower bound on p at any spacing, no gap, and nothing for couplings outside the trajectories of the text (see 10.3).

## 12. Second pass (same author) and checks

Read again line by line on 2026-12-24 with the aim to refute. Changed in this pass: five wrong line numbers; the partition statement for open cells in 6.1 now has a proof; "neighbouring sites" in 6.4, 6.6 made precise for sides of length 1; union of label lists in 8.2; the remark on general G in 10.2 is now marked ARGUED;
5.4 is new and the theorem was sharpened (l(T_*) instead of the minimum over all tori). All places of cym.txt that are cited with a line number were compared with the file.
Points examined and found correct: Lemma 1.1(a),(d) with the constant 0.3; the numbers in (4.1); step (c),(d) of 4.1 (order of limits: k -> infinity at fixed K, N, m, so polynomials in k lose against e^{-ckR}); 5.2 for general e; (A1)-(A3); all radii in 6.3-6.4 against C_1 = 10^3 (largest use of (U): 484 lam); eta = 1/(9*8^4) for eight edges;
6.5 across the cone walls; (F) and 7.1(i) for regions that touch each other's neighbourhoods; m_i even is the only parity needed in 7.2; (8.4) when E is the whole torus.
Checks run (one at a time, under the lock, seconds each, pure Python):
 1. check_identities.py: partition formula, (8.1), (8.2), (8.3) in exact integer arithmetic on rings of 9-12 sites with 3-5 regions and random labels and coefficients: 2328 cases, 1325 of them with a value != 0, 0 failures. With (c3) left out: 98 failures in 680 cases (in the partition formula, (8.2), (8.3), as expected; (8.1) holds for any
    compatibility relation).
 2. check_cells.py: the statements of 6.1 (arc lengths, A1, A2, A3, number and generation of boundary cells, open cells partition T) on 53 tori with unequal sides, dimensions 2, 3, 4, random U^c including the empty set: 0 failures.
 3. check_two_ends.py: the system of 5.2 with equality signs, 4000 random parameter sets: (X_m + d_m)/(om_m + 2e) <= 0.55.
 4. check_double_diff.py: the recursion of 5.4 with equality signs, 3000 sets: ratios to (5.c) at most 0.93, 0.91; and a two-component toy flow with a finite-size term, reference l_* = 60 and 3, second torus l = 1.5: the error on the small torus falls like a_K^2 from K = 2 to 10 (factor 81 per two levels) without a floor.
None of these checks tests a gauge theory estimate.
