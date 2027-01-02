> Row 2641, snapshot of 2026-12-24T15:40Z of a run that is still going. Author: Claude Opus 5.6 at max effort. NOT CHECKED by another model.

## 1. Setting and inputs

### 1.1 Lattice quantities
SU(2), weight exp(-beta sum_p (1 - tr U_p/2)), Haar probability on links, periodic boxes. Z(n_1,n_2,n_3,n_4;beta) is symmetric in its four arguments.

    p(r;beta) = 2 log Z(r,2r,2r,2r) - log Z(2r,2r,2r,2r),      D(n;beta) = 16 log Z(n,n,n,n) - log Z(2n,2n,2n,2n).

T_w >= 0 is the one-step transfer matrix on the space box w = (w_1,w_2,w_3), Z(n,w) = Tr T_w^n, lambda_1 > lambda_2 >= ... its eigenvalues (the largest one is simple), S(n;w) = sum_{i>=2} (lambda_i/lambda_1)^n.
**r_*(beta)** := the least even r >= 4 with p(r;beta) <= 1/46 (infinity if there is none). b_1 = 11/(3 pi^2) = 0.3715, **C_0 := 1/b_1 = 3 pi^2/11 = 2.6917**, (3/2) C_0 = 9 pi^2/22 = 4.0376.

*Elementary facts at one coupling* (they use only Z = Tr T^n, T >= 0, and the symmetry of Z in the sides; complete proofs in Appendix A):
- (E1) If p(r) <= 1/46 for one integer r, then D(n) <= 10^(-35) for every integer n >= 2^13 r.
- (E2) If D(n) <= 2^(-13), then **D(n') <= 2 (61 D(n))^(n'/n) for every integer n' >= n**; in particular D(n') <= 122 D(n).
- (E3) If D(n) <= 1/6912, then S(n;w) <= 4.01 D(n) for all integer w in [n,4n]^3.
- (E4) If D(n) <= 2^(-13), then on every space box w in [n',4n']^3, n' = 2^k n, log(lambda_1/lambda_2) >= (1/n) log(1/(61 D(n))).
- (E5) p(n) <= D(n).
- (E6) |dD(n;beta)/dbeta| <= 192 n^4.

### 1.2 The construction: words, rules, runs
"The text" is `canli/nov15-text/cym.txt` (OpenAI, 15 November 2026); numbers in brackets [ ] are its line numbers.
Level m has spacing a_m; a_0 = 1, a_(m-1) = L_m a_m, L_m = L(J_m) odd, J_m = smoothing index of level m, J_m - J_(m-1) in {0,1}, J_0 = J_1 = j_0. The function j -> L(j) and all stage constants are fixed once and for all [11683-11695]. s_m = sum_{i<=m} log L_i.
A **word** w of depth N is the list of block steps between level N (bare lattice) and level 0, read from the top. l(w) = L_1...L_N is the number of lattice spacings per unit of level 0. We use
- **[n;K]**: levels 1..K have index j_0 (factor L := L(j_0)), levels K+1..K+n have index j_0+1 (factor q := L(j_0+1)). l([n;K]) = q^n L^K. [0;K] is the *constant chain*.
- **S|N**: the first N levels of an admissible schedule S. **S(K)** := the admissible schedules whose first plateau (index j_0, factor L) has at least K levels.

*Rules P(c,w)*, c >= B_0: the one-step rules along w with reference couplings bh_m = c + b_1 s_m (they fix all thresholds t, w, radii, masks, caps). *Run P(c,w;R) from beta*, R in 4N an admitted period: the torus has R l(w) bare sites per side; rho_N = exp(-beta A_W), z_N = beta;
rho_(m-1) = T_(z_m) rho_m; z_m is the coupling of rho_m in the representation (7.4). The run is *in the band* if it is defined down to level 0 and |z_m - bh_m| <= 0.3 bh_m for 0 <= m <= N.
rho_0 is the density of the *block field at level 0* on the torus of R^4 sites, for the Wilson measure at bare coupling beta: a statement about ONE lattice theory at ONE beta.

**Order of choice.** (1) For Theorem 2 only: exponents D, z, zeta, eta, see 4.3. For Theorems 1, 3: any zeta in (0,1/4]. (2) j_0 = 5 and the stage orders. (3) The whole function L(j), all constants after L, with: c_beta(j) + 1 <= zeta b_1 log L(j) for j = j_0, j_0+1 (possible, c_beta(j) is fixed before L(j)); log q/log L irrational (choose for instance L, q powers of different primes; all conditions on L(j) are lower bounds, oddness and monotonicity). Put

    lam := b_1 log L,   kappa_0 := c_beta(j_0) + 1 <= zeta lam <= lam/4,   l_1 := lam + kappa_0 <= (5/4) lam,   J := [B_0 + 1, B_0 + 1 + l_1],   I := [B_0, B_0 + 8 lam].

(4) B_0 so large that every entrance condition of the stages used on the first plateau holds for all reference couplings >= B_0, that B_0 >= 2000 lam, that r_b(c) >= 40 lam for c >= B_0 (r_b from T6), and that Lemma 5.1 below holds. (5) K_0 so large that a word [n;K] with K >= K_0 meets the entrance conditions of index j_0+1 (lower bounds on the coupling at level K), for every c >= B_0. The condition C_L r_(m-1) a_(m-1) <= 1/J_m of the text [11794-11795], r = (log bh)^2, is not one of them: it only secures ONE smallest period for a whole schedule. A period R is admitted for a word and a reference c if R/a_(m-1) >= C_L r_(m-1) at all its steps; for [n;K] R >= C (log c)^2 suffices. Later plateaus: b_1 log L_m <= bh_(m-1)/100 at every step (a delay) and the delay condition S' of ML1 with one constant K'.
B_0 does not depend on beta, K, N, R. No condition fixes the length of a plateau from above.
*Remark on q.* The words [n;K] are used only as an auxiliary second reading of a coupling (section 6). If one wants the final schedules to use powers of 3 (the text needs that for part (5) of its Theorem 4.2, not for parts (1)-(4)), take L = L(j_0) a power of 3 and for the auxiliary words a second function L'(j) with L'(j_0) = L, L'(j_0+1) = q a power of 5; B_0, K_0 are then chosen above the thresholds of both functions.

### 1.3 Inputs from the text and from the notes of A. Canli, with the result of the audit
"HOLDS" = found at the source by a helper and followed as far as the dependence of constants (files work/A1 to A4); where I read the lines myself this is said in section 7. It does not mean that the analytic estimates of the text were re-derived.

| | Input | Source | Audit |
|---|---|---|---|
| T1 | *One step.* If the entrance conditions hold and z_m is in [bh_m/2, 2bh_m], the caps are preserved, rho_(m-1) has again the form (7.4), z_(m-1) = z_m + alpha_m + e_m, \|alpha_m + b_1 log L_m\| <= c_beta(J_m), \|e_m\| <= 1; the same for all admitted periods | Thm 7.1 [2583-2614], (16.6)-(16.8) [11718-11816] | HOLDS (A1) |
| T2 | *Start.* exp(-beta A_W) has the form (7.4) with z_N = beta | Lemma 16.1 [11460-11680] | HOLDS (A1) |
| T3 | *Kernel.* T_z(V,U) = E_tau prod_b Z_(kz)^(-1) exp(-k z s(V_b Q_b(U,tau)^(-1))), s = 1 - tr/2; k a fixed number, z the actual coupling; the predictor Q_b and the law of the tags contain only U, L, J and constants of the group; the tags are independent | [2005-2070], [4327-4383], [20372] | HOLDS, also the last clause (A1, and read by me) |
| T4 | *Form near V = 1*: no flagged plaquette means empty gas; A_base has a quadratic form H(p), H(0) = 1; cubic, quartic, loop and regular terms contribute O(p^3) to the second variation on a transverse plane wave; wrapping terms are exponentially small in R at a fixed word | [2333-2493] | HOLDS (A1) |
| T5 | *Two periods.* At one beta, periods R <= R', d_m = \|z_m - z'_m\|, Delta_m = distance of the small labels: d_N = Delta_N = 0, Delta_(m-1) <= Delta_m/3 + d_m/(4 r_m) + theta_m(R), d_(m-1) <= d_m + (4 aa_m/3) Delta_m + (aa_m/r_m) d_m + theta_m(R), sum aa_m/r_m < 1/10, r_m increasing, theta_m(R) <= K' bh_m exp(-R/(a_(m-1) K' bh_m)) | ML1_PROOF 5, 7, 8, 12 | HOLDS (A2), constants uniform in K, N, later plateaus |
| T6 | *Two targets.* For \|h - c\| < r_b(c) there is exactly one bare coupling b_w^c(R;h) from which P(c,w;R) ends at h, the run is in the band; \|h-h'\|/1.2 <= \|b_w^c(R;h) - b_w^c(R;h')\| <= 1.2 \|h-h'\|, increasing in h; r_b(c) = 0.12 c_* (c + b_1 log L_1)^0.98 | Prop. 34.1 [20375-20478], B_PROOF P2 | HOLDS (A2) |
| C | *Compactness* (Proposition C below) | [11896-12330], [12809-13091], ML1 (c), (e) | proof in section 3 |
| T7' | *Theorem A for the constant chain* (two depths K <= K' of [0;K], [0;K']), used in Theorem 2 only | TWO_CUTOFFS | HOLDS with constants uniform in K, K' (A3) |
| T9 | *Box to gap*: if D(M/a_N; b_N(R;bbar)) <= eta <= 2^(-13) for all N >= N(R), for an unbounded set of admitted R, then every infinite-volume theory extracted along these R has gap >= log(1/(2431 eta))/M, a unique vacuum, one phase | B_PROOF 3 | HOLDS (A4) |

T8 of App. H (what a schedule may look like) is contained in the order of choice above; A4 lists 45 conditions of the text on schedules, all of them lower bounds on plateau lengths, bbar and entrance couplings ("no fixed rate for that exhaustion, is required" [19465-19469]).
## 2. Runs: every large coupling lies on a trajectory with a target in a fixed compact interval

This section replaces H.4 of App. H. It is shorter, because the shooting lemma (T6) is used for the existence of trajectories, and only the *identification* of two trajectories has to be proved.

Put T_m(R) = sum_{j>m} theta_j(R), U_m = T_m + (4/3) sum_{j>m} aa_j T_j (decreasing in m and in R).
**Lemma 2.1 (two periods).** Let w be a word, c >= B_0, i >= 0, and let R_c be an admitted period with U_i(R_c) <= 1/20. If for one admitted period R_1 >= R_c the run P(c,w;R_1) from beta satisfies |z_m - bh_m| <= 0.285 bh_m for all m >= i, then for every admitted R >= R_c the run P(c,w;R) from beta is defined down to level i, |z_m(R) - bh_m| <= 0.3 bh_m for m >= i, and for R_c <= R <= R'
 |z_m(R) - z_m(R')| <= (20/17) U_m(R), m >= i. So z_m^oo := lim_{R->oo} z_m(R) exists and |z_m(R) - z_m^oo| <= (20/17) U_m(R).
*Proof.* As long as two runs are defined, T5 holds. Iterating its first inequality, Delta_m <= (3/8) max_{j>m} d_j/r_(m+1) + T_m. Insert this in the second and sum: d_m <= (3/2)(1/10) max_{j>m} d_j + U_m(R). Downward induction: max_{j>=m} d_j <= U_m/0.85 <= 1/17. So the second run stays within 0.285 bh + 1/17 < 0.3 bh of bh, inside [bh/2, 2bh], and its next step is defined (T1). QED
With T5 and bh_m <= 2 bh_(m-1), L_m >= 3: (20/17) U_0(R) <= **eps(R) := C_J exp(-c_J R)** for R >= R_c (case i = 0), with C_J, c_J that depend on an upper bound for c and on K' only, not on w (A2, II.1).

**Definition.** *w leads from beta to h with reference c* if for all large R the run P(c,w;R) from beta is in the band and z_0(R) -> h as R -> oo.

**Lemma 2.2 (targets at infinite period).** For |h - c| <= r_b(c)/4 there is exactly one beta =: b_w^c(h) such that w leads from beta to h with reference c. |h-h'|/1.2 <= |b_w^c(h) - b_w^c(h')| <= 1.2 |h-h'|, b_w^c is increasing, and |b_w^c(h) - b_w^c(R;h)| <= 1.2 eps(R). Moreover |z_m^oo - bh_m| <= (b_1/4) s_m + 1.2 |h - c|.
*Proof.* Let beta_R = b_w^c(R;h). For R <= R' the run of period R' from beta_R ends within eps(R) of h (Lemma 2.1), so |beta_R - beta_R'| <= 1.2 eps(R) by T6 at period R'. Hence beta_R -> beta_oo. The run of period R from beta_oo ends within 1.2 |beta_oo - beta_R| <= 1.44 eps(R) of h, so w leads from beta_oo to h. Uniqueness and the Lipschitz bounds follow from T6 in the limit.
The last bound: for the target c itself |z_m - bh_m| <= sum_{i<=m} (c_beta(J_i)+1) <= (b_1/4) s_m by T1 and (16.6); T6 gives the change with the target. QED

**Lemma 2.3 (the reference coupling is only bookkeeping).** Let c, c' >= B_0, |c - c'| <= c/80, and let w lead from beta to h with reference c, with |z_m^oo - bh_m| <= 0.26 bh_m for all m. Then w leads from beta to h with reference c', and lim_R z'_m(R) = lim_R z_m(R) for all m.
*Proof.* (Referee of TWO_CUTOFFS, Lemma 3'; App. H, Lemma 2.) bh'_m = bh_m + c' - c, so bh_m <= (80/79) bh'_m. Downward induction; claim at m: the run P(c',w;R) from beta is defined down to level m for all large R and lim z'_j = lim z_j for j >= m. At m = N both are beta. Let the claim hold at m >= 1.
(a) *The next step exists.* |z'_m - bh'_m| <= o(1) + 0.26 bh_m + bh_m/80 <= 0.276 bh'_m + o(1), so T1 applies. By T1 for both runs |z'_(m-1) - z_(m-1)| <= o(1) + 2(c_beta(J_m) + 1) <= o(1) + (b_1/2) log L_m <= o(1) + bh_(m-1)/200. Hence |z'_(m-1) - bh'_(m-1)| <= (0.2725 + 0.005)(80/79) bh'_(m-1) + o(1) < 0.2815 bh'_(m-1), and by Lemma 2.1 z'_(m-1)(R) converges as R -> oo.
(b) *The two densities are close.* By T1, T3 rho = rho_(m-1)[z_N,...,z_m] and rho' = rho_(m-1)[z'_N,...,z'_m] are the SAME function of the couplings: one applies to exp(-beta A_W) the kernels T with these couplings, and neither the block rule nor the tag law knows the reference coupling. (The representation (7.4) is an exact identity, so thresholds and masks belong to the bookkeeping and not to the density.)
Let V_b(t) = exp(t u_b Y), Y a fixed unit vector of su(2), |u_b| <= 1. V occurs only in the last kernel. With phi(t) = -k z_m sum_b s(V_b(t) Q_b^(-1)) and mu = the probability measure on all other variables at V = 1, d^2/dt^2 log rho at t = 0 equals E_mu[phi''] + Var_mu(phi'), and |phi'|, |phi''| <= C z_m n, n = number of links of level N. Its derivative in a coupling z_j is a covariance with -k sum_b s(...) (bounded by 2kn, up to a constant that drops out),
plus for j = m the explicit factor. So it is <= C (1 + z_N + ... )^2 n^3, a polynomial in R for the fixed word w and fixed beta, uniformly on the segment between the two sets of couplings. By the claim and Lemma 2.1 both z_j(R), z'_j(R) are within (20/17)(U_j + U'_j)(R) of the same limit, and for a fixed word U_j(R) <= C exp(-cR). So
   |d_t^2 log rho - d_t^2 log rho'| at t = 0 is <= Poly(R) exp(-cR).                                                                 (2.1)
(c) *Reading the coupling.* Take u_b = cos(p x_1) for b in direction 2 and u_b = 0 otherwise, p = the smallest momentum on the torus of level m-1, n' = its number of sites. Near V = 1 no plaquette is flagged and T4 holds in both representations. So for both runs, with one number g > 0,
   -d_t^2 log rho = g n' [ z_(m-1) p^2 (1 + O(p^2)) + O(p^3) + O(e^(-cR)) ].
Subtract, use (2.1), divide by g n' p^2: |z_(m-1) - z'_(m-1)| <= C p + Poly(R) e^(-cR)/p^2 -> 0. This is the claim at m-1. QED

*Remarks.* (i) The lemma says that the infinite-period coupling is an intrinsic number of the density: it is read from the second variation at V = 1. (ii) The same proof shows that a change of the bookkeeping that leaves the block rule alone (the mirror average that Theorem A needs for D close to 2) does not change z_m^oo (this is Lemma M of work/A4.md). So the function b_w defined next is the same for the original and for the averaged one-step map.
(iii) *First place where U(1) or any theory with b_1 = 0 leaves the argument*: T1 with a drift of fixed sign, (16.6).

**Definition of b_w.** For h >= B_0 put b_w(h) := b_w^c(h) with any c >= B_0, |h - c| <= min(c/200, 10 lam). It does not depend on c: by Lemma 2.2 |z_m^oo - bh_m| <= 0.25 b_1 s_m + 1.2 x bh_m/200 <= 0.26 bh_m, so Lemma 2.3 applies and uniqueness (Lemma 2.2) gives b_w^c(h) = b_w^{c'}(h).
Chaining the local bounds over short intervals: **b_w is an increasing homeomorphism of [B_0,oo) onto [b_w(B_0),oo) and |h-h'|/1.2 <= |b_w(h) - b_w(h')| <= 1.2 |h-h'| for all h, h' >= B_0.** (2.2)

**Lemma 2.4 (one more L-step).** Let w = [n;K], w+ = [n;K+1], with K >= K_0, or n = 0 and K >= 0. For every h >= B_0 there is exactly one u =: u_(w+)(h) with b_(w+)(h) = b_w(u), and |u - h - lam| <= kappa_0. u_(w+) is an increasing homeomorphism of [B_0,oo) onto [u_(w+)(B_0),oo), which contains [B_0 + l_1, oo).
*Proof.* Let beta = b_(w+)(h) and take c = h as reference. The run P(h,w+;R) from beta has z_0(R) -> h and z_1(R) -> u with |u - h - lam| <= kappa_0 by T1. The rules of a step depend on the level only through the reference coupling, the indices and the list of steps above; the lattice of level m has R l_m sites per side. Hence levels N+1,...,1 of P(h,w+;R) are levels N,...,0 of P(h + lam, w; LR).
So w leads from beta to u with reference h + lam, and |u - (h+lam)| <= kappa_0 <= lam/4, so beta = b_w(u). Monotonicity and continuity follow from u_(w+) = b_w^(-1) o b_(w+) and (2.2). QED

**Lemma 2.5 (landing).** Let n >= 0, x >= B_0 and beta >= b_[n;K_0](x) (for n = 0: beta >= x). Then there are K >= K_0 (n = 0: K >= 0) and h in [x, x + l_1) with b_[n;K](h) = beta.
*Proof.* Start with K = K_0 (or 0; b_[0;0] is the identity) and h_0 = b_w^(-1)(beta) >= x. As long as h_i >= x + l_1, Lemma 2.4 gives h_(i+1) := u^(-1)(h_i), which solves b_[n;K+1](h_(i+1)) = beta and lies in [h_i - l_1, h_i - (lam - kappa_0)], so h_(i+1) >= x. After finitely many steps h_i < x + l_1. QED

**Consequence (fitting the schedule to beta).** For every beta >= B_0 + 1 fix **K(beta) and h(beta) in J with beta = b_[0;K(beta)](h(beta))** (n = 0, x = B_0 + 1). By Lemma 2.4

    (1 - zeta) b_1 K(beta) log L <= beta - h(beta) <= (1 + zeta) b_1 K(beta) log L.                                                  (2.3)

So L^(K(beta)) lies between exp(C_0 (beta - h(beta))/(1+zeta)) and exp(C_0 (beta - h(beta))/(1-zeta)), and K(beta) -> oo. Every large bare coupling is the bare coupling of depth K(beta) of an admissible trajectory with target in the fixed compact interval J: only the length of the first plateau is fitted to beta.
## 3. The limit numbers D_oo(M;h) (compactness instead of a comparison theorem)

This section is due to helper B2 (longer version: work/B2.md, sections 1-6). I re-derived every step below; what is taken from the text without re-derivation is named. TWO_CUTOFFS (T7) is not used.

### 3.1 The space of schedules
An *index sequence* is S = (J_m)_{m>=0}, J_0 = J_1 = j_0, J_m - J_(m-1) in {0,1}; it fixes L_m, a_m, and for a reference coupling c the numbers bh_m and all thresholds. Fix c_0 >= B_0. Sigma(c_0) := the index sequences that satisfy the gates of the text (entrance conditions, period condition C_L r_(m-1) a_(m-1) <= 1/J_m on entering a plateau, the delays of 1.2 and S') for the reference c_0 (so the schedule (j_0 up to level K, then j_0+1) is in Sigma(c_0) for K >= K_0(c_0));
constant tails are allowed. Every gate is a condition on finitely many J_m and J_m takes finitely many values, so **Sigma(c_0) is compact and metrizable**; S_i -> S means that J_m^(i) = J_m for i >= i_0(m), for each m. S_c := the constant sequence j_0. The sets S(K) (J_m = j_0 for m <= K) shrink to {S_c}. All arbitrary choices inside a step (paths, ties, lifts) are made as functions of the stage data of that step (stipulation S of ML1).
Q(c_0) := [B_0,oo) intersected with [c_0 - 9 lam, c_0 + 9 lam]; by 1.2 it lies in |h - c_0| <= r_b(c_0)/4. R(c_0) := least admitted period with U_0(R) <= 1/20 for all S in Sigma(c_0) and R(c_0) >= 28 K' (c_0 + 10 lam); by A2, II.1-II.2, it is <= C c_0 log c_0.
For S in Sigma(c_0), N >= 1, h in Q(c_0), M in 4N, M >= R(c_0): f(S,N,h) := D(M/a_N; b_(S|N)(h)).

**Theorem C.** (i) There is a continuous function f_oo on Sigma(c_0) x Q(c_0) with f(S_i,N_i,h_i) -> f_oo(S,h) whenever S_i -> S, N_i -> oo, h_i -> h.
(ii) *Hence (compactness)* with D_oo(M;h) := f_oo(S_c,h): D_oo(M;.) is continuous on Q(c_0), and for every eps > 0 there is K_1 such that |D(M/a_N; b_w(h)) - D_oo(M;h)| <= eps for all h in Q(c_0), w = S|N, S in S(K_1), N >= K_1.                                                      ((C2))
(iii) For fixed n: D(M q^n L^K; b_[n;K](h)) -> D_oo(M;h) and u_[n;K](h) -> u(h), uniformly on Q(c_0), as K -> oo; u is continuous and neither limit depends on n.
*(ii) from (i):* otherwise there are S_i in S(K_i), N_i, K_i -> oo, h_i -> h with |f(S_i,N_i,h_i) - f_oo(S_c,h_i)| > eps; but S_i -> S_c and both terms tend to f_oo(S_c,h). (iii) is the case S = (j_0 up to K, then j_0+1), N = K + n; for u see Step 3.
D_oo does not depend on c_0, because b_w does not (section 2).

### 3.2 Proof of (i)
Let S_i -> S, N_i -> oo, h_i -> h, beta_i := b_(S_i|N_i)(h_i). The runs from beta_i with reference c_0 exist at every period R >= R(c_0), are in the band, and end within eps(R) of h_i (Lemmas 2.1, 2.2). Write z_m^R(i), x_m^R(i) for the couplings and the full normalised families (E/delta_m, K/w_m) at period R. (The *small* labels are used only for the comparison of two periods, Lemma 2.1 and Step 4; the recursion at one period closes only on the full family.)

**Step 1 (prescribed data at a fixed level converge).** The metric, the linear kernels, the arrays r_3, r_4, r_2 and alpha_m at level m are determined by the history (J_j)_{j >= m-1} above it and contain no threshold, coupling or period [2333-2335, 12148-12153, 17387-17390]. As i -> oo they converge in exponentially weighted norms to the data of S.
 *Metric:* by (8.7) [2924-2936] the cumulative box filter is a product in which the levels j > k enter only through factors 1 + O(|theta|^2 (1+J_k) (a_k/a_m)^2), and the block noise of level r enters with weight C (a_r/a_m)^2 [3042-3046]; so changing the history above level k changes the metric at level m by <= C(1+J_k)(a_k/a_m)^2 -> 0, k -> oo.
 *Kernels:* finite sums of rational expressions in the covariances with bounds uniform in the history [2646-2648]; analyticity on a common strip and convergence at real momenta give convergence. *Arrays:* one step contracts by 1/4 in units of the caps [12480-12494, 12513-12520], so the history above level m + k matters by <= 4^(-k); below that level the maps converge. alpha_m: read from the determinant (7.2) at a large auxiliary period, with an error uniform in the history [2383-2387, 12495-12512].
 (This is the text's Prop. 18.2, stated there for one fixed schedule and N -> oo. Its proof uses the schedule only through the stage data of finitely many levels and through constants that are uniform in the history. That it works for S_i -> S is a reading of the proof, not of the statement.)

**Step 2 (step maps).** For i >= i_0(m) the step m -> m-1 has the stage data, thresholds, masks, label lists and norms of S (all references are c_0 + b_1 s_m, so nothing jumps). At a fixed period R and fixed inputs (z,x) in the band x {|x| <= 1/4} the maps x_(m-1) = F_m(z,x), e_m(z,x) converge (text, Lemma 18.4 [12614-12709], with Step 1 in place of Prop. 18.2). They have the Lipschitz constants (1/3, 1/(4 r_m)) and (4 aa_m/3, aa_m/r_m) in (x,z) [12183-12189, 12989-12997].

**Step 3 (the runs converge).** *Claim: for every R >= R(c_0) and m, z_m^R(i) -> z_m^R and x_m^R(i) -> x_m^R in norm, and the limits depend on S, h, R only. Also z_m^oo(i) -> z_m^oo.*
 *Extraction.* Pass to a subsequence along which z_m^R(i) converges for all m and all R in 4N. Then x_m^R(i) converges: replacing x_(m+k)^R(i) by 0 changes x_m^R(i) by <= 3^(-k)/4, and the k maps in between converge by Step 2. The limits solve the limiting system of S: x_(m-1) = F_m(z_m,x_m), z_(m-1) = z_m + alpha_m + e_m(z_m,x_m), all m >= 1. By Lemma 2.1, |z_m^R - z_m^(R')| <= (20/17) U_m(R) for R <= R', |z_0^R - h| <= (20/17) U_0(R), with U_m(R) replaced by its supremum over Sigma(c_0) and N, which tends to 0 as m -> oo at fixed R.      (3.1)
 *Uniqueness for the limiting system.* Let (z,x), (z',x') be two solutions in the bands at the same period, d_m = |z_m - z'_m|. Iterating the bound on F upwards, |x_m - x'_m| <= sum_{i>m} 3^(-(i-m-1)) d_i/(4 r_i). So |d_(j-1) - d_j| <= q_j := (aa_j/3) sum_{i>j} 3^(-(i-j-1)) d_i/r_i + (aa_j/r_j) d_j.
  (a) If d_m -> 0, then d_m <= sum_{j>m} q_j, and with D_m = sup_{i>=m} d_i: q_j <= (3/2)(aa_j/r_j) D_m, so D_m <= 0.15 D_m, that is d = 0 and x = x'.
  (b) Always sup_m d_m <= d_0/0.85: d <= d_0 + Qd with (Qd)_m = sum_{j<=m} q_j. If d_i <= A bh_i for all i, then because of bh_i <= 2^(i-j) bh_j: q_j <= 3 (aa_j/r_j) A bh_j, (Qd)_m <= 0.3 A bh_m; if d_i <= A, then Qd <= 0.15 A. d is of the first type; iterate: d_m <= d_0 (1 + 0.15 + 0.15^2 + ...) + 0.3^k A bh_m.
 *Uniqueness of the limits.* Let z, z' be limits along two subsequences. At a period R' the end values differ by <= (40/17) U_0(R'), so by (b) d_m^(R') <= (40/17) U_0(R')/0.85 for all m; by (3.1) twice, for R <= R': d_m^R <= (40/17) U_m(R) + (40/17) U_0(R')/0.85. Let R' -> oo: d_m^R <= (40/17) U_m(R) -> 0 as m -> oo. By (a) the solutions at period R agree.
 z_m^oo(i) -> z_m^oo follows from z_m^R(i) -> z_m^R and the uniform bound |z_m^R(i) - z_m^oo(i)| <= (20/17) U_m(R). For m = 1 and S_i as in (iii) this is u_[n;K](h_i) -> u(h). QED (claim)

**Step 4 (the scalar cancels up to a small remainder).** Write (7.4) as rho_m = e^(v_m n_m) rhat_m, n_m = (R/a_m)^4, and Zhat_m = integral of rhat_m. At the trivial field every term in the exponent vanishes and the gas is 1, so rhat_m(1) = 1. The kernels have mass one, so log Z(R/a_N;beta) = v_m n_m + log Zhat_m for EVERY m, and v_m n_m = sum_{j>m} (R/a_(j-1))^4 w_j, w_j = the scalar of step j per output site. Hence for the runs from one beta at the periods M and 2M (note 16 M^4 = (2M)^4):

    D(M/a_N;beta) = 16 log Zhat_m^M - log Zhat_m^(2M) + 16 M^4 sum_{j=m+1}^{N} a_(j-1)^(-4) [ w_j^M - w_j^(2M) ].                                    (3.2)

 ML1, clause (c): |w_j^M - w_j^(2M)| <= W_j (Delta_j + d_j) + theta_j(M), W_j <= K' bh_j, an estimate per output site. With Delta_j + d_j <= 2.7 U_j(M), U_j <= 3 sum_{i>j} i theta_i and X_i := 1/a_(i-1) >= 3^(i-1), the last term of (3.2) is <= 16 M^4 tau_m(M),
   tau_m(M) := 9 K'^2 sum_{i>m} i^2 Phi(3^(i-1)),   Phi(X) = g(X)^2 X^4 exp(-MX/(K' g(X))),   g(X) = 2(c_0 + b_1 log X);
 here theta_i <= K' bh_i exp(-M X_i/(K' bh_i)), bh_i <= g(X_i), and Phi decreases for M >= 28 K' c_0, so Phi(X_i) <= Phi(3^(i-1)): the block factors of later plateaus, however large, only help. tau_m(M) -> 0 as m -> oo, and it does not depend on S, N, h.

**Step 5 (the integrals at a fixed level converge).** Fix m and R in {M,2M}. For i >= i_0(m) all thresholds, masks and labels at level m are the same for all i. By Steps 1 and 3 the couplings, rows, arrays and labels converge, so rhat_m^(i) -> rhat_m uniformly in the field on the finite torus (the indicators are the same functions of the field for all i; the gas is telescoped: |G_i - G| <= (sum |K^(i) - K|) exp(sum |K|)).
 rhat_m^(i) >= 0, and rhat_m^(i) >= e^(-C_m n_m) on a ball of links of volume >= e^(-C_m n_m), C_m depending on the stage data of level m only [11870-11881]. So log Zhat_m^R(i) converges.

**Step 6.** By (3.2), for every m: limsup_{i,i'} |f(S_i,N_i,h_i) - f(S_i',N_i',h_i')| <= 32 M^4 tau_m(M). Let m -> oo: the sequence converges. Two sequences with the same limit (S,h) can be interlaced, so the limit depends on (S,h) only: f_oo(S,h). Continuity: if S_i -> S, h_i -> h, choose N_i >= i with |f(S_i,N_i,h_i) - f_oo(S_i,h_i)| <= 1/i. QED

### 3.3 Fractional M
**Lemma 3.1.** Let M be in 𝓜 = union of 4L^(-c)N. For every fixed n, D(M q^n L^K; b_[n;K](h)) converges as K -> oo, locally uniformly in h in [B_0,oo), to a continuous function D_oo(M;h) that does not depend on n. This is (4.1).
*Proof.* Given a compact set of h, choose c with L^c M in 4N and L^c M >= R(c_0) for all c_0 <= sup h + (5/4)(c+1) lam; this is possible because R(c_0) <= C c_0 log c_0 and L^c grows exponentially in c. By Lemma 2.4, used c times, b_[n;K](h) = b_[n;K-c](h^c) with h^c = u_[n;K-c+1] o ... o u_[n;K](h), and h^c -> u^c(h) locally uniformly by (iii).
The box M q^n L^K is the box (L^c M) q^n L^(K-c). By (iii) at the period L^c M the number tends to D_oo(L^c M;u^c(h)). QED

*Where U(1) leaves:* sum aa_m/r_m < 1/10 (used in Lemma 2.1 and in the uniqueness) needs bh_m to grow with m, that is b_1 > 0.
## 4. One coupling is enough

### 4.1 Good targets
𝓜 := union over c >= 0 of 4 L^(-c) N (a dense subset of (0,oo); L 𝓜 = 𝓜, q 𝓜 in 𝓜). For M in 𝓜 and h >= B_0 let D_oo(M;h) be the limit number of section 3:

    D_oo(M;h) = lim_{K->oo} D(M q^n L^K; b_[n;K](h)),   uniformly for h in compact sets, for every fixed n, the limit not depending on n.                  (4.1)

**G := { h >= B_0 : D_oo(M;h) < 2^(-13) for some M in 𝓜 }** (good targets).

**Lemma 4.1.** (a) If D_oo(M;h) < 2^(-13), then D_oo(M';h) <= 2 (61 D_oo(M;h))^(M'/M) for all M' in 𝓜, M' >= M. So for h in G: D_oo(M';h) -> 0 as M' -> oo in 𝓜. (b) G is open in [B_0,oo). (c) D_oo(LM;u(h)) = D_oo(M;h), u = lim u_[n;K]. So h in G if and only if u(h) in G.
*Proof.* (a) is (E2) at finite K, in the limit. (b) D_oo(M;.) is continuous. (c) By Lemma 2.4 the couplings b_[0;K](h) and b_[0;K-1](u_[0;K](h)) are equal, and M L^K = (LM) L^(K-1). Let K -> oo, use (4.1), u_[0;K] -> u locally uniformly and the continuity of D_oo(LM;.). QED

**Proposition 4.2 (a good target gives a continuum theory with a gap).** Let h_* > B_0 be in G. There are K_1 and M in 4N such that for every schedule S in S(K_1) that is admissible with bbar = h_*: every infinite-volume continuum SU(2) theory of the text on the trajectory (S, bbar = h_*) has a mass gap >= 1.9/M (in units of a_0), a unique vacuum and one phase.
*Proof.* By Lemma 4.1 (a) there is M in 4N, as large as we like, with D_oo(M;h_*) <= 2^(-16), and by continuity D_oo(M;h) <= 2^(-15) for |h - h_*| <= delta, delta < h_* - B_0. By (C2) of Proposition C there is K_1 with D(M/a_N; b_w(h)) <= 2^(-14) for all these h, all w = S|N, S in S(K_1), N >= K_1.
Let R in 4N be large, beta = b_w^{h_*}(R;h_*) the bare coupling of the text at period R. By Lemma 2.1 the runs from beta at periods R' >= R end within eps(R) of h_*, so beta = b_w(h^R) with |h^R - h_*| <= eps(R) <= delta. Hence D(M/a_N; beta) <= 2^(-14) for all N >= K_1 and all large R. T9 with eta = 2^(-14): gap >= log(2^14/2431)/M = 1.908/M. QED

### 4.2 Theorem 1: bounded physical size; the two-cutoff paper is not used
**Theorem 1.** For every A >= 1 there is beta_1(A) < oo with this property. If for ONE coupling beta >= beta_1(A) there is ONE even r with 4 <= r <= A L^(K(beta)) and p(r;beta) <= 1/46, then h(beta) is in G, and Proposition 4.2 gives a continuum SU(2) theory with a mass gap.
*Proof.* Let M in 4N, M >= max(R_J, 2^13 A), R_J := R(B_0 + 4 lam) the threshold of section 3 for the window Q(B_0 + 4 lam), which contains I and J. By (4.1) there is K_2 with |D(M L^K; b_[0;K](h)) - D_oo(M;h)| <= 2^(-15) for all h in J, K >= K_2. Let beta_1 be so large that K(beta) >= K_2 for beta >= beta_1. For such a beta and r: M L^(K(beta)) >= 2^13 r, so D(M L^(K(beta));beta) <= 10^(-35) by (E1).
Since beta = b_[0;K(beta)](h(beta)), D_oo(M;h(beta)) <= 2^(-15) + 10^(-35) < 2^(-13). QED

*Comment.* This is the version for which (U*) is not needed in any quantitative form: M is fixed, only the convergence (4.1), uniform over the compact set J, is used. The comparison of two cutoffs with a rate (T7) enters only if one wants to pay for boxes that are too large by a power.

### 4.3 Theorem 2: boxes that are too large by a power
Given sigma < (3/2) C_0 put x = max(b_1 sigma - 1, 0) < 1/2 and choose D in (4x,2), z in (x, D/4), z > 0, zeta in (0,1/4] with (1 + zeta) b_1 sigma < 1 + z. Then j_0, L, ... as in 1.2, L also so large that T7' holds with this D.

**(T7')** There are C, K_3 and an odd T_0 (depending on the fixed data and D) such that for every reference coupling c in J, all K' >= K >= K_3, all M in 4 T_0 N with M >= C K, C M^4 L^(-DK) <= 1, and all targets h with |h - c| <= C_J exp(-c_J M):
 |D(M L^(K');b') - D(M L^K;b)| <= C M^4 L^(-DK), where b, b' are the period-M bare couplings with target h and reference c of the (mirror-averaged) runs along [0;K], [0;K'].
(TWO_CUTOFFS, Theorem A, for one constant chain cut at two depths. That C, K_3 do not depend on K, K', h: work/A3.md. No later plateau occurs here, so most of the bookkeeping of App. H, Lemma 5, is not needed.)

**Theorem 2.** For every sigma < 9 pi^2/22 = 4.0376 there is beta_2(sigma) < oo with this property. If for ONE coupling beta >= beta_2(sigma) there is ONE even r with 4 <= r <= e^(sigma beta) and p(r;beta) <= 1/46, then h(beta) is in G, and Proposition 4.2 gives a continuum SU(2) theory with a mass gap.
*Proof.* Let K = K(beta), h_1 = h(beta), M = 4 T_0 ceil(L^(zK)/(4 T_0)). For beta large: M >= R_J, M >= CK, C M^4 L^(-DK) <= 2^(-18) (because 4z < D), and M L^K >= 2^13 r, because log(M L^K) >= (1+z) K log L, log(2^13 r) <= 13 log 2 + sigma beta <= const + (1+zeta) b_1 sigma K log L by (2.3), and (1+zeta) b_1 sigma < 1 + z.
(E1): D(M L^K;beta) <= 10^(-35).
Let K' >= K and beta' = b_[0;K'](h_1). The averaged runs of period M from beta (word [0;K]) and from beta' (word [0;K']) (both with reference c = h_1) end at points h_2, h_3 with |h_i - h_1| <= e := C_J exp(-c_J M) (Lemma 2.1 and Remark (ii) after Lemma 2.3, constants of the averaged map). Let beta'' be the period-M bare coupling of [0;K] with target h_3; by T6 |beta'' - beta| <= 1.2 |h_3 - h_2| <= 2.4 e.
T7' at the target h_3: |D(M L^(K');beta') - D(M L^K;beta'')| <= 2^(-18). (E6): |D(M L^K;beta'') - D(M L^K;beta)| <= 192 (M L^K)^4 x 2.4 e <= 2^(-18) for beta large, since M >= L^(zK) makes e smaller than every power of L^(-K).
So D(M L^(K'); b_[0;K'](h_1)) <= 2^(-16) for ALL K' >= K. Let K' -> oo: D_oo(M;h_1) <= 2^(-16) < 2^(-13). QED

*Without the mirror average* (contraction of the one-step map exactly as printed, D < 1) the same proof gives sigma < (5/4) C_0 = 3.365.
*General form.* If |D(M L^(K');..) - D(M L^K;..)| <= C M^A L^(-DK) is known for some A, D > 0, the proof gives sigma < C_0 (1 + D/A).
## 5. Boxes at weak coupling are warm

M_w := 4 ceil((log B_0)^3).

**Lemma 5.1.** If B_0 is large enough (depending on the stage data j_0, j_0+1, L, q only), then for every word w = [n;K] with K >= K_0 (or n = 0, K >= 0) and every h in I = [B_0, B_0 + 8 lam]:

    D(M_w l(w); b_w(h)) >= 2^(-13).

*Consequence.* With **eta_2 := 10^(-7)**: D(n';b_w(h)) >= eta_2 for every integer n' <= M_w l(w) (otherwise (E2) would give D(M_w l(w)) <= 122 x 10^(-7) < 2^(-13)), and **D_oo(M;h) >= eta_2 for all h in I and all M in 𝓜 with M <= M_w.** (5.1)

*Proof.* Put beta = b_w(h), n = M_w l(w), and take the torus with 4n bare sites per side, that is the period R_1 = 4 M_w. Let V be the block field at level 0; it lives on the torus T of R_1^4 = v sites. "Time" is direction 4.

**(a) The coupling at level 0.** R_1 is an admitted period: the threshold in the text is C_L (log bh)^2 output sites at every step [2140-2146, 11789-11803], and on a plateau (log bh_m)^2 L^(-m) is largest at the bottom, so max(30, 20 + 40 C_L (log 2B_0)^2) suffices (A2, II.2; C_L = the largest of the constants of the stages j_0, j_0+1 and of the startup), which is smaller than R_1. (In Lemma 2.1 take R_c = 4M_w, and a very large period for the "one admitted period".)
Compare the runs P(h,w;R_1) and P(h,w;R), R -> oo, from beta. Let m_2 be the smallest level with U_(m_2)(R_1) <= 1/20; since theta_m(R_1) <= K' bh_m exp(-R_1 L^(m-1)/(K' bh_m)), m_2 <= C log B_0. (If m_2 > N put m_2 = N.) By Lemma 2.1 the couplings at the levels m >= m_2 differ by at most 1/17, and below m_2 the difference grows by at most 2 kappa per step, kappa := max(c_beta(j_0), c_beta(j_0+1)) + 1 (T1; both runs stay in the band because 2 kappa m_2 <= C log B_0 << B_0).
So the run at period R_1 is defined down to level 0 and its last coupling z_0 is in [B_0/2, 2 B_0]. Hence the law of V has w.r.t. product Haar measure the density

    rho_0 = e^(v Lambda) exp( - z_0 A_base(V) - sum_i 1_(G_i) I_i(V) ) Xi(V),     Xi = sum over admissible families of prod K_alpha          ((7.4) of the text)

with thresholds t, w made from the reference coupling h ~ B_0: t = h^(-1/2) W, W := exp((log log h)^2), w = exp(-W^(1/5)) [11737-11746]. C, c depend on the stage data only.

**(b) No flagged plaquette, with probability -> 1.** A plaquette p is flagged if r(V_p) > t, where r(U) = ||U - 1|| (operator norm; r^2 = 2 - tr U). From the definitions [2480-2560] and Thm 7.1:
 - A_base >= 0, and A_base <= C sum_p r(V_p)^2 if nothing is flagged (the row kernel is summable and |k(U)| <= r(U));
 - sum_i sup |1_(G_i) I_i| <= C v (z_0 t^3 + z_0 t^4 + Y t^2 + h^(-11/10)) <= v for B_0 large: the terms come with the indicator that all plaquettes they read are unflagged, the coefficient arrays are summable (C_J for the cubic and quartic ones, Y = h^(o(1)) for the loop array), and the regular terms have norm <= h^(-11/10);
 - every K_alpha has a non-empty set of flagged sites, the families cover exactly the flagged sites, and sum over alpha containing x of sup |K_alpha| <= w. So Xi = 1 if nothing is flagged, and otherwise |Xi| <= sum over non-empty families <= e^(v w) - 1.
 Upper bound: the integral of rho_0 over {something is flagged} is <= e^(v Lambda) e^v (e^(v w) - 1). Lower bound: restrict all 4v links to the ball r(V_b) <= c_0 h^(-1/2); nothing is flagged there, z_0 A_base <= C v, so the integral of rho_0 (which is 1) is >= e^(v Lambda) e^(-Cv) (c h^(-3/2))^(4v). Therefore

    P(something is flagged) <= exp(C v log h) (e^(v w) - 1).

 v = (4 M_w)^4 <= C (log B_0)^12, so C v log h <= C (log B_0)^13 = exp(13 log log B_0 + C), while w <= exp(-exp((1/5)(log log h)^2 - C)). So the right side tends to 0 as B_0 -> oo. Let N_0 be the event that nothing is flagged; P(N_0) = 1 - o(1).

**(c) Centre symmetry.** Fix i in {1,2}. Let U -> U^- multiply all bare links in direction i that cross a fixed hyperplane {x_i = const + 1/2} by -1. The Wilson weight and Haar measure do not change. All data on which a frame, a tag probability or a predictor Q_b depends lie in a box that is embedded in the torus (R >= 2J+9 at each step); restricted to it U^- is the gauge transform of U by a function g = +-1 (g changes sign across the hyperplane).
(On the whole torus U^- is NOT a gauge transform of U.) The block rule and the tag law are covariant under gauge transformations [2003-2004, 2071-2074, 8319-8322], so Q_b(U^-,tau) = +-Q_b(U,tau) with the sign -1 exactly for the block links that cross the hyperplane. Hence T_z(V^-,U^-) = T_z(V,U), and by induction over the steps the law of V is invariant under V -> V^- (the same operation at level 0).
Let O_1(s), O_2(s) be the ordered products of V along the closed straight loops in directions 1, 2 through the base point (x_0, time s) (length R_1, once around the torus), and

    f_1(s) = tr O_1(s)/2,   f_2(s) = tr O_2(s)/2,   f_3(s) = tr(O_1(s) O_2(s))/2,      |f_j| <= 1.

 With i = 1: f_1 -> -f_1, f_3 -> -f_3; with i = 2: f_2 -> -f_2. So E f_1 = E f_2 = E f_3 = 0.

**(d) The three loops cannot all be small.** For A, B in SU(2) with a = tr A/2, b = tr B/2, c = tr AB/2 the trace identity tr(ABA^(-1)B^(-1)) = 4a^2 + 4b^2 + 4c^2 - 8abc - 2 gives a^2 + b^2 + c^2 - 2abc = 1 - r([A,B])^2/4. With S = a^2+b^2+c^2 and |abc| <= (S/3)^(3/2): S + 2 (S/3)^(3/2) >= 1 - r([A,B])^2/4. The left side equals 1 at S = 3/4 and its derivative is >= 1, so S >= 3/4 - r([A,B])^2/4.
 On N_0 the commutator of O_1(s), O_2(s) is a product of R_1^2 conjugates of plaquette transports, so r([O_1,O_2]) <= R_1^2 t =: d_1, and d_1 <= C (log B_0)^6 B_0^(-1/2) W -> 0. So f_1^2 + f_2^2 + f_3^2 >= 3/4 - d_1^2/4 on N_0.

**(e) They hardly change in time.** On N_0, moving the base point by one time step changes O_j into a conjugate (by the time link at x_0, the same for j = 1, 2) times a product of R_1 conjugates of plaquette transports. So |f_j(s+1) - f_j(s)| <= 2 R_1 t for j = 1, 2, 3 and |f_j(R_1/2) - f_j(0)| <= R_1^2 t = d_1. Therefore
 sum_j E[f_j(0) f_j(R_1/2)] >= 3/4 - o(1), and for one j: **E[f_j(0) f_j(R_1/2)] >= 0.24, E f_j = 0.**                                               (5.2)

**(f) A cold box forbids this.** Suppose D(n;beta) < 2^(-13). By (E3) S(n;w') <= 4.01 x 2^(-13) < 0.0005 for w' = (4n)^3.
 V is a function of the bare field and of independent tags and noises, and a link of V depends only on those within a distance rho := 2 j_0 + 14 (level-0 units) of it: one step m -> m-1 reads patches of side (2J_m+6) L_m bare units of level m, and sum_m (J_m + 4) a_(m-1) <= 2 j_0 + 14 for words [n;K]. The text says the same [20339-20353], including: "When the dependence regions are disjoint, their sampled choices are conditionally independent given the fine field." As R_1/2 = 2 M_w > 4 rho + 4, f_j(0) and f_j(R_1/2) are independent given the bare field U, and
 E[f_j(0) f_j(R_1/2)] = E[F_0 F_1], F_0 = E[f_j(0)|U], F_1 = E[f_j(R_1/2)|U], |F_i| <= 1, where F_i depends on U in a slab of s bare time steps, s <= (2 rho + 2) l(w) <= n, around time 0 resp. 2n.
 Let T be the transfer matrix on (4n)^3, lambda_1 its top eigenvalue, P the projection on the top eigenvector. The slab with F_i inserted is an operator A_i whose kernel is bounded by that of T^s, which is positive, so ||A_i|| <= lambda_1^s; put B_i = A_i/lambda_1^s. Between the slabs there are 2n - s >= n steps: (T/lambda_1)^(2n-s) = P + Q, ||Q||_1 = S(2n-s;w') <= S(n;w') =: S <= 0.0005. With Z = Tr (T/lambda_1)^(4n) >= 1:

    Z E[F_0 F_1] = Tr (P+Q) B_0 (P+Q) B_1 = <B_0><B_1> + error,  |error| <= 2S + S^2,      Z E[F_i] = <B_i> + error', |error'| <= S(4n-s;w') <= S,

 where <B> = Tr PB. Since E F_i = E f_j = 0, |<B_i>| <= S and |E[f_j(0) f_j(R_1/2)]| <= 2S + 2S^2 <= 0.002, a contradiction to (5.2). QED

*Remarks.* (i) No information about the infrared is used: the lemma is a statement at couplings >= B_0/2. (ii) For U(1) the lemma is true too (Polyakov loops of a weakly coupled torus), it is an *obstruction* to coldness and not a source of it.
(iii) The printed partition bounds of the text [11870-11892] have constants that contain powers of W per site; they would not be sufficient in (b). The two bounds used here (exponent <= v on the whole space, ball of radius h^(-1/2) for the lower bound) are those of TWO_CUTOFFS, Lemma 7 (iii).
(iv) *Corollary (a lower bound for every cold box).* If p(r;beta) <= 1/46 and beta >= B_0 + 1, then 2^13 r > M_w L^(K(beta)), because otherwise D(M_w L^(K(beta));beta) <= 10^(-35) by (E1). So **r_*(beta) >= 2^(-13) M_w L^(K(beta)) for all beta >= B_0 + 1**: no box below the scale where the running coupling is B_0 is cold.
(v) The proof works for every h >= B_0 with M_w(h) := 4 ceil((log h)^3) in place of M_w. Referee R2 checked the lemma against the source line by line (work/R2.md): correct, relative to T1, T3, T5 and (7.4).
## 6. One coupling decides: a zero-one law

**Theorem 3.** Either G is empty or G = [B_0, oo).

So the continuum theories with targets h >= B_0 are either all massive with a simple vacuum on the torus (D_oo(M;h) -> 0), or none is.

*Proof.* **Step 0 (reduction).** l_1 = lam + kappa_0. By Lemma 4.1 (c) h is good iff u(h) is good; u = lim u_[0;K] is an increasing homeomorphism of [B_0,oo) onto [u(B_0),oo) (bi-Lipschitz with constants 1.44 by (2.2)), lam - kappa_0 <= u(h) - h <= l_1. So from a good point one obtains, going down with u^(-1) and up with u, good points with consecutive distances <= l_1, the lowest one in [B_0,B_0 + l_1); the same for bad points.
Hence: if one point is bad, every interval [x,x+l_1], x >= B_0, contains a bad point; if one point is good, every such interval contains a good point.

Assume that there are good and bad points. Let g_0 be a good point in [B_0 + 2 l_1, B_0 + 3 l_1] and C = (h_a,h_b) the component of the open set G that contains it. There are bad points in [g_0 - l_1, g_0] and [g_0, g_0 + l_1], so h_a, h_b are bad and B_0 + l_1 <= h_a < h_b <= B_0 + 4 l_1; also |C| <= l_1. Put C+ := [h_a - l_1/10, h_b + l_1/10], and

    n_max := ceil(1.44 x 8 lam/|C|).

**Step 1 (the two readings of one coupling differ by a bounded factor).** *There are C_5 and K_5 such that for all n <= n_max, all K, K' >= K_5 and all h, h' in I with b_[0;K](h) = b_[n;K'](h'):*   |n log q + K' log L - K log L| <= C_5.                       (6.1)
(This does not follow from T1: the errors kappa_0 of the K steps would add up.)
*Proof.* Take one good point h_* in I. By Lemma 4.1 (a) there is M_1 in 𝓜, M_1 >= M_w, with D_oo(M_1;h_*) <= eta_2/4, and by (4.1) there is K_6 with D(M_1 q^n L^K; b_[n;K](h_*)) <= eta_2/2 for n <= n_max, K >= K_6. By Lemma 5.1, D(n';b_[n;K](h')) >= eta_2 for all h' in I and all integers n' <= M_w q^n L^K. Therefore:

 (i) if b_[0;K](h_*) = b_[n;K''](h'') with h'' in I, then M_1 L^K > M_w q^n L^(K'');      (ii) if b_[n;K'](h_*) = b_[0;K''](h'') with h'' in I, then M_1 q^n L^(K') > M_w L^(K'').

 (One coupling, one box: it cannot be cold and warm.) Now let beta = b_[0;K](h) = b_[n;K'](h') as in the claim, K, K' large. Put beta_A = b_[0;K](h_*); |beta_A - beta| <= 1.2 x 8 lam. By Lemma 2.5 (x = B_0) beta_A = b_[n;K''](h''), h'' in [B_0,B_0 + l_1) in I.
 Compare K'' with K': if K'' >= K', then by Lemma 2.4 beta_A = b_[n;K'](u''), u'' >= h'' + (K''-K')(lam - kappa_0) >= B_0 + 0.75 (K''-K') lam, while |u'' - h'| <= 1.2 |beta_A - beta| <= 11.6 lam and h' <= B_0 + 8 lam; so K'' - K' <= 27. If K'' < K', in the same way beta = b_[n;K''](u'), u' >= B_0 + 0.75 (K'-K'') lam, |u' - h''| <= 11.6 lam, K' - K'' <= 18.
 So |K'' - K'| <= 27, and (i) gives n log q + K' log L - K log L <= log(M_1/M_w) + 27 log L. The other inequality follows in the same way from beta_B = b_[n;K'](h_*) and (ii). QED

**Step 2 (limit maps).** Let K be large and n <= n_max. By Lemma 2.5 with x = B_0 + 2 l_1 there are K' and h' in [x,x+l_1) with b_[n;K'](h') = b_[0;K](h_a - l_1/10); K' -> oo as K -> oo. The map

    phi_(n,K) := b_[n;K']^(-1) o b_[0;K]

 is defined on C+, increasing, bi-Lipschitz with constants 1/1.44 and 1.44 by (2.2), and since |C+| <= 1.2 l_1 its image lies in [B_0 + 2 l_1, B_0 + 4.8 l_1], which is in the interior of I (4.8 x 1.25 = 6). By (6.1) the integers k_n(K) := K - K' satisfy |k_n(K) log L - n log q| <= C_5: they take finitely many values.
 So there is a sequence K -> oo along which k_n(K) = k_n is constant for every n <= n_max and phi_(n,K) -> phi_n uniformly on C+ (Arzela-Ascoli). phi_n is increasing and bi-Lipschitz with the same constants, phi_n(C+) in I. With **t_n := q^n L^(-k_n)**:

    D_oo(M;phi_n(h)) = D_oo(t_n M;h)     for all h in C+, M in 𝓜, n <= n_max.                                                      (6.2)

 *Proof of (6.2).* t_n M is in 𝓜. The coupling beta = b_[0;K](h) = b_[n;K'](phi_(n,K)(h)) is one coupling, and M q^n L^(K') = (t_n M) L^K is one box size (an integer for large K). By (4.1), D(M q^n L^(K');beta) = D_oo(M;phi_(n,K)(h)) + o(1) -> D_oo(M;phi_n(h)), and D((t_n M) L^K;beta) -> D_oo(t_n M;h). QED

**Step 3 (two images of C coincide).** By (6.2) and Lemma 4.1 (a), h in C+ is good iff phi_n(h) is good. So phi_n(C) is an open interval of good points in I whose end points are bad, that is a component of G; its length is >= |C|/1.44. The n_max + 1 components phi_0(C), ..., phi_(n_max)(C) lie in I, which has length 8 lam. If they were pairwise different they would be disjoint, and (n_max + 1)|C|/1.44 <= 8 lam, against the choice of n_max. So **phi_n(C) = phi_(n')(C) for some 0 <= n' < n <= n_max.**

**Step 4 (a rescaling that fixes C).** chi := phi_(n')^(-1) o phi_n is a homeomorphism of C onto C. For h in C and M in 𝓜: D_oo(t_(n') M;chi(h)) = D_oo(M;phi_(n')(chi(h))) = D_oo(M;phi_n(h)) = D_oo(t_n M;h). Put 𝓜_a := q^a 𝓜 (dense in (0,oo), L𝓜_a = 𝓜_a, 𝓜_(a+1) in 𝓜_a) and s := t_n/t_(n') = q^(n-n') L^(k_(n') - k_n). Then

    D_oo(M;chi(h)) = D_oo(sM;h)     for h in C, M in 𝓜_(n'); then sM is in 𝓜_n.          **s != 1**, because log q/log L is irrational.              (6.3)

 *Case s > 1.* Let M be in 𝓜_(n'), M <= M_w. All s^i M are in 𝓜_(n'), so (6.3) can be iterated: D_oo(M;chi^j(h)) = D_oo(s^j M;h) -> 0 as j -> oo, because h is good (Lemma 4.1 (a)). But chi^j(h) is in C, a subset of I, so D_oo(M;chi^j(h)) >= eta_2 by (5.1). Contradiction.
 *Case s < 1.* (6.3) for chi^(-1)(h) reads D_oo(M;chi^(-1)(h)) = D_oo(s^(-1)M;h) for M in s𝓜_(n') = 𝓜_n (as s = q^(n-n') times a power of L). It can be iterated j times if M is in 𝓜_(n'+j(n-n')): D_oo(M;chi^(-j)(h)) = D_oo(s^(-j)M;h). Fix h in C. By Lemma 4.1 (a) there is j such that D_oo(M';h) < eta_2 for all M' in 𝓜, M' >= s^(-j) M_w/2. Choose M in 𝓜_(n'+j(n-n')) with M_w/2 <= M <= M_w.
 Then D_oo(M;chi^(-j)(h)) < eta_2 with chi^(-j)(h) in I, against (5.1). QED

*What the proof uses.* No rate of convergence, no T7, no exactness of the one-loop coefficient, no Denjoy theorem: only that a good theory looks at one bare coupling the same through two block schemes, and that boxes at weak coupling are warm. In words: the theories form a flow; [0;K] and [n;K] cut it with incommensurable steps; a boundary between good and bad targets would have to be mapped to itself by a non-trivial rescaling, and then a massive theory would be a rescaling of itself.
*Predecessors.* Two incommensurable block factors and the statement "one cutoff decides" occur in the 3D manuscript of Sussman and Alpoge (YM3_II.tex, 1 Nov 2026, l. 26211, 26233; found by helper A8, not read by me); two incommensurable periods in OpenAI's O(3) paper. I know of no 4D statement of this kind.

### 6.1 What follows for the lattice theories

**Theorem 4 (all large couplings are alike).** Exactly one of the following holds.
 **(A)** There are M_2 in 4N and beta_3 with D(M_2 L^(K(beta));beta) <= 2^(-14) for EVERY beta >= beta_3. Then: D_oo(M;h) -> 0 (M -> oo) for every h >= B_0; for every bbar in the interior of I there is K_1 such that every infinite-volume theory of the text on every trajectory (S,bbar), S in S(K_1) admissible with this bbar, has a mass gap >= 1.9/M_2 and a unique vacuum; and
   log r_*(beta) = K(beta) log L + O(1), so C_0/(1+zeta) <= liminf log r_*(beta)/beta <= limsup log r_*(beta)/beta <= C_0/(1-zeta).
 **(B)** For every A >= 1: p(r;beta) > 1/46 for ALL beta >= beta_1(A) and ALL even r in [4, A L^(K(beta))]; and, if the data are chosen for some sigma < (3/2) C_0 as in 4.3: p(r;beta) > 1/46 for ALL beta >= beta_2(sigma) and ALL even r in [4, e^(sigma beta)] (the second statement uses T7'). (That the case (A) or (B) does not depend on the data, so that in case (B) the second statement holds for every sigma < (3/2) C_0, is part of Theorem 5.)
*Proof.* If G is empty, (B) is Theorem 1 and Theorem 2. Let G = [B_0,oo). For every h in I there is M(h) in 4N with D_oo(M(h);h) < 2^(-24), hence also in a neighbourhood of h; finitely many neighbourhoods cover I. Let M_2 in 4N be >= the corresponding M(h_i) and >= max{R(c_0): c_0 in I}. By Lemma 4.1 (a) D_oo(M_2;h) <= 122 x 2^(-24) < 2^(-17) on I.
By (C2), with the reference c_0 = B_0 + 4 lam and w = [0;K(beta)], h = h(beta), D(M_2 L^(K(beta));beta) <= 2^(-14) as soon as K(beta) is large: the first claim of (A). The statement on the gap is Proposition 4.2 with h_* = bbar and M = M_2 (its proof uses only D_oo(M;.) <= 2^(-15) near h_*). By (E5) p(M_2 L^(K(beta));beta) <= 2^(-14) < 1/46, so r_*(beta) <= M_2 L^(K(beta)); the lower bound is Remark (iv) in section 5; (2.3) gives the exponents. (A) and (B) exclude each other by the size of r_*. QED

**Corollary 6.1 (dichotomy for the exponent; relative to T1-T7', T9, C).** *Let r_*(beta) be the least even r >= 4 with 2 log Z(r,2r,2r,2r;beta) - log Z(2r,2r,2r,2r;beta) <= 1/46. Then either*

    lim_{beta->oo} log r_*(beta)/beta = 3 pi^2/11        or        liminf_{beta->oo} log r_*(beta)/beta >= 9 pi^2/22.

*In the first case there is a continuum SU(2) theory with a mass gap, and the Wilson theory at EVERY coupling beta >= beta_3 has a mass gap >= exp(-(C_0 + o(1)) beta) and a unique infinite-volume vacuum.*
*Proof.* If the liminf is < (3/2) C_0, choose sigma between the two and any small zeta. The choice of data in 1.2 with this zeta gives by Theorem 2 a good target, so case (A), so the bounds of (A) with this zeta. r_* does not depend on the data; let zeta -> 0. The lattice gap is (E4) with n = M_2 L^(K(beta)), D(n) <= 2^(-14); one phase at each such beta: the argument of T9 at one lattice coupling (all torus states with periods going to infinity have the same limit with exponential clustering). QED
So nothing lies between the true exponent 2.69 and 4.04, and the number that a proof has to reach is not "2.69": **any proof of log r_*(beta) <= 4.03 beta for one large beta proves log r_*(beta) = (2.69 + o(1)) beta for all beta.**

**Corollary 6.2 (sets of couplings, averages).** Let sigma < (3/2) C_0, beta_4(sigma) >= max(beta_1, beta_2(sigma), beta_3) so large that in case (A) also 2 M_2 L^(K(beta)) <= e^(sigma beta) for beta >= beta_4 (possible for sigma > C_0/(1-zeta), zeta small), P(beta) := "there is an even r in [4,e^(sigma beta)] with p(r;beta) <= 1/46" (sigma > C_0). On [beta_4(sigma),oo) the statement P(beta) is true for all beta or for no beta. Consequently the following hypotheses are equivalent: P holds (i) at one beta >= beta_4; (ii) on a non-empty set, of whatever density or measure; (iii) for all beta >= beta_4; (iv) for one probability measure mu on [beta_4,oo) and one measurable choice of even r(beta) <= e^(sigma beta): integral of min(p(r(beta);beta),1) dmu < 1/46.
*Proof.* (iii) => (iv): by (E1), (E5) p(2^13 r) <= 10^(-35) if p(r) <= 1/46, so in case (A) one can take r(beta) = 2^13 r_*(beta). (iv) => (i): a function whose mean is < 1/46 is < 1/46 somewhere. The rest is Theorem 4. QED
## 7. One torus theory: the box numbers have a continuum limit through ALL couplings

Section 6 used a cold box as a ruler. This section replaces it by the opposite fact: in small boxes D is not only >= 2^(-13), it is LARGE (Lemma 7.1). Then the zero-one law becomes a uniqueness theorem that needs no hypothesis on cold boxes (Theorem 5), and the schedules need not be fitted to anything (Theorem 6). Inputs: T1-T6, C (no T7); T9 for Theorem 6.

### 7.1 Small boxes count the flat connections
**Lemma 7.1.** There are C_9 and h_9 such that for every h >= max(B_0,h_9), every integer M in [(log h)^3, (log h)^4] and every word w = [n;K] (K >= K_0, or n = 0, K >= 0):

    D(2M l(w); b_w(h)) >= omega(h) := (1/13) log h - C_9.                                                                              (7.1)

(The expected size is (45/2) log h; only omega -> oo is used.) We take B_0 >= h_9, log B_0 >= 2L, omega(B_0) >= 1.
*Proof.* Write varpi = exp((log log h)^2), beta = b_w(h), n_1 = M l(w), R_1 = 4M, T = (Z/R_1)^4, v = R_1^4. V = block field at level 0 of the torus with 4n_1 bare sites per side. h^(o(1)) denotes factors that are smaller than every power of h, for instance v, R_1, varpi. C, c depend on the stage data only.

**(a) The law of V.** Steps (a), (b) of the proof of Lemma 5.1 with h in place of B_0 (they use only R_1 >= C (log h)^2 and v log h <= (log h)^18 << varpi^(1/5)) give: z_0 in [h/2,2h]; flag threshold t = h^(-1/2) varpi [11737-11741]; N_0 := {r(V_p) <= t for all plaquettes p} has P(N_0) >= 1 - e^(-(log h)^2); and on N_0
   rho_0(V) = e^(v Lambda) exp(-z_0 A_base(V) + eps(V)),   |eps(V)| <= eps_I := C v (h t^3 + h t^4 + Y t^2 + h^(-11/10)) = h^(-1/2+o(1)),
   A_base(V) = average over the symmetry channels of (1/2) c_d sum_p r(V_p)^2 + (1/2) sum_p |(l_V k)_p|^2,   (l_V k)_p = sum over q, paths pi from p to q of l(p,q,pi) Ad(V_pi) k(V_q),
 with c_d >= c_J > 0 and an absolute row sum of l, weighted with the path length, <= C_J (cym 2212-2222, 2325-2330, 2497-2520; all row tests m_p are passed on N_0).
 Because A_base >= (c_J/2) sum r_p^2, the set N_1 := {r(V_p) <= t/2 for all p} satisfies P(N_0 minus N_1) <= e^(v Lambda) e^(eps_I) exp(-c h t^2), and 1 >= e^(v Lambda) exp(-C v log h) by the lower bound in step (b) of Lemma 5.1; h t^2 = varpi^2 >> v log h. So P(N_1) >= 1 - 2 e^(-(log h)^2).

**(b) Loops.** O_mu(x) = product of V along the closed line in direction mu through x, O_mu(x) = cos phi_mu(x) + sin phi_mu(x) X_mu(x), phi_mu in [0,pi], X_mu in 𝕊 := {X in su(2): X^2 = -1}. For A, B in SU(2) the angles satisfy |phi_A - phi_B| <= (pi/2) ||A - B||. On N_0, ||O_mu(x) - Ad(V_(x,nu)) O_mu(x+e_nu)|| <= R_1 t. With d_1 := R_1^2 t = h^(-1/2+o(1)):   |phi_mu(x) - phi_mu(y)| <= 4 d_1 for all x, y in T.                                         (7.2)

**(c) Shifts and their cost.** H := {x in T: x_1 = 0}. For X: H -> 𝕊 and real delta let Phi_delta(V) = V' with V'_(x,1) = e^(delta X(x)) V_(x,1) for x in H and all other links unchanged. Then O'_1(x) = e^(delta X(x)) O_1(x), x in H.
 *Let V be in N_1, ||X(x) - Ad(V_(x,nu)) X(x+e_nu)|| <= gamma for x in H, nu = 2,3,4, and |delta|(2t + gamma) <= t/2. Then V' is in N_0 and*
   |log rho_0(V') - log rho_0(V)| <= C_6 v |delta| (varpi^2 + varpi h^(1/2) gamma) + 2 eps_I.                                                  (7.3)
 Only the plaquettes p = (x;1,nu), x in H, change: V'_p = e^(delta X(x)) V_p exp(-delta Ad(V_(x,nu)) X(x+e_nu)), so ||V'_p - V_p|| <= |delta| (2 r(V_p) + gamma) <= |delta|(2t+gamma), hence r(V'_p) <= t. k is Lipschitz, |k| <= r <= t, and a transport along pi changes by <= 2|delta||pi|. So (l_V k)_p changes by <= C_J |delta| (t + gamma), and |(l_V k)_p| <= C_J t. So |A_base(V') - A_base(V)| <= C v t |delta| (t+gamma); multiply by z_0 <= 2h.
 *If X depends only on the links inside H, Phi_delta is injective and preserves Haar measure.*
 *Principle:* if E in N_1 is an event and Phi_1, ..., Phi_J : E -> N_0 are injective with Jacobian >= 1/e, |log rho_0 o Phi_j - log rho_0| <= 1 and pairwise disjoint images, then P(E) <= e^2/J.

**(d) The angle phi := phi_1(x_*), x_* = 0, is not concentrated.** J := ceil(h^(1/13)), eps_1 := 64 J d_1, sigma := C_7 v R_1 varpi^2 J eps_1, sigma_2 := C_8 v R_1 varpi^2 J sigma, with large constants C_7, C_8. So d_1 << eps_1 << sigma << sigma_2 = h^(-1/2+3/13+o(1)). *Claim: P(phi in I') <= 2 e^(-(log h)^2) + 6 e^2/J for every interval I' of length eps_1.*
 *(d1) E = {V in N_1: phi in I', phi <= pi/2, sin phi >= sigma}.* Take X(x) := X_1(x), the axis of O_1(x) itself, delta_j := 2j eps_1, j = 1..J. By (7.2) sin phi_1(x) >= sigma/2 on H. For fixed other links O_1(x) = V_(x,1) G(x) is Haar distributed, and Phi_j maps (phi_1(x),X_1(x)) to (phi_1(x) + delta_j, X_1(x)); Haar measure is (2/pi) sin^2 phi dphi x (area). So Phi_j is injective with
   Jacobian = prod_(x in H) sin^2(phi_1(x)+delta_j)/sin^2 phi_1(x) >= (1 - 2 delta_J/sigma)^(2 R_1^3) >= 1/e.
 The su(2)-parts sin phi_1(x) X_1(x) are transported up to R_1 t, so gamma <= 4 R_1 t/sigma. (7.3): cost <= C_6 v 2J eps_1 (varpi^2 + 4 R_1 varpi^2/sigma) + 2 eps_I <= 1 for C_7 large; |delta_J|(2t+gamma) <= t/2 as well. phi o Phi_j = phi + 2j eps_1 lies in disjoint intervals. So P(E) <= e^2/J. For phi > pi/2 use -delta_j.
 *(d2) E_mu = {V in N_1: sin phi < sigma, sin phi_mu(x_*) >= sigma_2}, mu = 2,3,4.* Take X(x) := X_mu(x), the axis of O_mu(x), a function of links inside H; delta_j := 8 j sigma. As before gamma <= 4 R_1 t/sigma_2, cost <= C_6 v 8 J sigma (varpi^2 + 4 R_1 varpi^2/sigma_2) + 2 eps_I <= 1 for C_8 large. O_1(x_*) is within 1.58 sigma of +1 or -1, so O'_1(x_*) is within 1.58 sigma of +-exp(delta_j X), and min(phi',pi-phi') is within 2.5 sigma of delta_j = 8 j sigma < 1: disjoint images. P(E_mu) <= e^2/J.
 *(d3) E_0 = {V in N_1: sin phi < sigma, sin phi_mu(x_*) < sigma_2 for mu = 2,3,4}.* Fix X_0 in 𝕊. For x in H, coordinates 0 <= x_i < R_1, let Gamma(x) be the transport from x_* to x along the path "first direction 2, then 3, then 4", and X(x) := Gamma(x)^(-1) X_0 Gamma(x), a function of links inside H. Then ||X(x) - Ad(V_(x,nu)) X(x+e_nu)|| = ||X_0 - Lo X_0 Lo^(-1)|| <= 2 min||Lo -+ 1||, Lo = the closed loop Gamma(x) V_(x,nu) Gamma(x+e_nu)^(-1).
  Lo is a product of at most 2R_1 conjugates of plaquettes and, if x_nu = R_1 - 1, of a conjugate of O_nu at a point of H; so by (7.2) gamma <= 2 [1.58(sigma_2 + 4 d_1) + 2 R_1 t] <= 4 sigma_2. With delta_j = 8 j sigma: cost <= C_6 v 8 J sigma (varpi^2 + 4 varpi h^(1/2) sigma_2) + 2 eps_I = O(J^6 h^(-1/2+o(1))) = h^(-1/26+o(1)) <= 1, and delta_J (2t+gamma) = h^(-1/26+o(1)) t. The images are disjoint as in (d2). P(E_0) <= e^2/J.
 Sum: 2 + 3 + 1 = 6 times e^2/J, plus P(N_1^c). This proves the claim.

**(e) Many almost conserved cells mean many states.** Time = direction 4, phi(s) := phi_1(x_* + s e_4), s in {0,M,2M,3M}. By (7.2) all |phi(s) - phi(0)| <= 4 d_1 on N_0. Cut [0,pi] into cells I_i of length eps_1 with offset a. Averaged over a, the probability that phi(0) is within 4 d_1 of a cell boundary is 8 d_1/eps_1 = 1/(8J); choose such an a. So
   sum_i q_i >= 1 - 1/(8J) - P(N_0^c) >= 1/2,   q_i := P(phi(0), phi(M), phi(2M), phi(3M) all in I_i) <= P_i := P(phi(0) in I_i).
 Let F_i(s) = 1{phi(s) in I_i} and F_i^U(s) = E[F_i(s)|U], U the bare field. As in step (f) of Lemma 5.1, F_i^U(s) depends only on U in the slab of time width 2(rho+1) l(w) centred at s l(w); the four slabs are disjoint (M > 2rho+2) and use disjoint sets of tags and noises, so q_i = E prod_s F_i^U(s).
 Let T be the bare transfer matrix on (4n_1)^3 and A_i the operator of one slab with F_i^U inserted. The block kernel is covariant under the signed coordinate group and under translations by blocks [2071-2074]; the time reflection that fixes the slice s l(w) fixes O_1 at time s. So F_i^U is invariant under it and A_i has a real symmetric kernel with values between 0 and the kernel of T^(2(rho+1)l(w)), sum_i A_i = T^(2(rho+1)l(w)). With a, k > 0 (half-integers if necessary; T >= 0) chosen such that
   X_i := T^a A_i T^k A_i T^a = (T^a A_i T^(k/2)) (T^a A_i T^(k/2))^*  >= 0
 has total length 2n_1 and its two slabs have distance M l(w):   Tr X_i^2 = Z((4n_1)^4) q_i,    sum_i Tr X_i <= Z(2n_1;(4n_1)^3) because sum_i F_i^U F_i^U <= 1.
 Since Tr X^2 <= (Tr X)^2 for X >= 0:   Z(2n_1;(4n_1)^3) >= sum_i (Tr X_i^2)^(1/2) = Z((4n_1)^4)^(1/2) sum_i q_i^(1/2),   sum_i q_i^(1/2) >= sum_i q_i / max_i q_i^(1/2) >= (1/2) (max_i P_i)^(-1/2).
 So by Lemma A1 (e)   D(2n_1) >= p(2n_1;(4n_1)^3) >= -2 log 2 - log max_i P_i >= log J - C.   QED

*Remarks.* (i) Lemma 7.1 contains Lemma 5.1 (with M_w replaced by 2M). I keep 5.1, because its proof is much shorter and Theorems 3 and 4 need nothing more. (ii) The centre-valued flat connections are the delicate place: for SU(2) in four dimensions they carry a logarithmically growing part of the mass, that is why (d2), (d3) are needed.

### 7.2 An upper bound, and all real box sizes
f(beta) := lim log Z(n^4)/n^4, **F(n_1,..,n_4) := log Z(n_1,..,n_4) - f n_1 n_2 n_3 n_4**, F(n) := F(n,n,n,n). From (T) of Appendix A: log Z(n';w) <= (n'/n) log Z(n;w) for n' >= n. So for n'_i >= n_i:

    0 <= F(n'_1,..,n'_4) <= prod (n'_i/n_i) F(n_1,..,n_4),      D(n) = 16 F(n) - F(2n) <= 16 F(n),                                          (7.4)
    |D(n') - D(n)| <= C_E ((n'-n)/n) F(floor(n/2))   for 2 <= n <= n' <= 2n,   C_E an absolute constant.                                    (7.5)

*Proof of (7.5).* F(n;w) = n (e(w) - f|w|) + g(n;w), both terms >= 0, g = log(1+S) decreasing and convex in n. With m = floor(n/2) >= n/3: (n'-n)(e(w)-f|w|) <= ((n'-n)/m) F(m;w) and g(n) - g(n') <= ((n'-n)/(n-m)) g(m). So |F(n';w) - F(n;w)| <= 3 ((n'-n)/n) F(m;w); change the four sides one after the other and use (7.4). QED

**Lemma 7.2.** (a) For c_0 >= B_0, M in 4N, M >= R(c_0): F(M l(w); b_w(h)) <= C_F(M,c_0) < oo for all w = S|N, S in Sigma(c_0), h in Q(c_0). Consequently D(n';b_w(h)) <= C_*(c_0) := 256 C_F(R(c_0),c_0) for all integers n' in [R(c_0) l(w), 2 R(c_0) l(w)].
(b) D_oo has a continuous extension to (0,oo) x [B_0,oo), and for each fixed n: D(n_i;b_[n;K_i](h_i)) -> D_oo(M;h) whenever K_i -> oo, h_i -> h, n_i/l([n;K_i]) -> M > 0. (E2) and D_oo(LM;u(h)) = D_oo(M;h) hold for all real M.
*Proof.* (a) Take (3.2) at m = 0 for the periods M and R = kM, k -> oo, instead of M and 2M: log Z(M l(w)) - (M/R)^4 log Z(R l(w)) = log Zhat_0^M - (M/R)^4 log Zhat_0^R + M^4 sum_j a_(j-1)^(-4) [w_j^M - w_j^R]. By [11862-11893] |log Zhat_0^R| <= C_0 R^4 uniformly in R, N, h; by ML1 (c), which compares any two admitted periods M <= R, the last term is <= M^4 tau_0(M). So F <= M^4 (2 C_0 + tau_0(M)). The second statement is (7.4).
(b) Let (M,h) range over a compact set. As in Lemma 3.1 write b_[n;K](h) = b_[n;K-c](h^c) with c so large that L^c M/3 >= R(c_0) for the reference couplings c_0 that occur; then (a) and (7.4) bound F(floor(n'/2);b_[n;K](h)) for n' ~ M l([n;K]), and (7.5) gives equicontinuity in the box size. With the convergence (4.1) on the dense set 𝓜 this is the claim. QED

### 7.3 The ruler
**Lemma 7.3.** For every C there is x_0(C) in (0,1), and for every n a number K_7(C,n), such that for w' = [n;K'], K' >= K_7, h' in I, and every real x with L^(-K'/2) <= x <= x_0(C) there is an integer n'' in [x l(w'), 2x l(w')] with D(n'';b_w'(h')) >= C.
*Proof.* For 0 <= c <= K'-K_0 put w'_c = [n;K'-c]. By Lemma 2.4 b_w'(h') = b_(w'_c)(h'_c) with h' + (3/4) c lam <= h'_c <= h' + (5/4) c lam. Let c be the least integer >= 0 with L^c x >= 2 (log h'_c)^3. For K' large c <= K'/2 + C log log K' <= K' - K_0; c >= 1 because x < 1; so L^c x < 2L (log h'_c)^3 and c >= log(1/x)/log L. Take an integer M in [L^c x/2, L^c x], which lies in [(log h'_c)^3,(log h'_c)^4] because log B_0 >= 2L.
By (7.1) the box n'' := 2M l(w'_c) = 2M L^(-c) l(w') in [x l(w'),2x l(w')] has D >= omega(h'_c) >= omega(B_0 + (3/4) c lam) >= C if x_0(C) is small. QED
In the limit K' -> oo, and with D_oo(M;u^c(h)) = D_oo(L^(-c)M;h) for targets above I:

    for every compact I' in [B_0,oo) and every C there is x_1 > 0 such that for h in I', x <= x_1: D_oo(x';h) >= C for some x' in [x,2x].             (7.6)

**Lemma 7.4 (ruler).** There is C_5, and for every n_max a K_5, such that: if w = [n;K], w' = [n';K'] with n, n' <= n_max, K, K' >= K_5, and b_w(h) = b_w'(h') with h, h' in I, then |log l(w) - log l(w')| <= C_5.
*Proof.* Let l(w) <= l(w'), beta the common coupling, c_0 = B_0 + 4 lam, R_0 = R(c_0). By T1, (16.6): (3/4) b_1 log l(w') - C <= beta <= (5/4) b_1 log l(w) + C, so log l(w) >= 0.6 log l(w') - C. Put x := R_0 l(w)/l(w') >= L^(-K'/2) (K' large). If x <= x_0(C_*+1), Lemma 7.3 gives n'' in [R_0 l(w), 2R_0 l(w)] with D(n'';beta) >= C_* + 1, against Lemma 7.2 (a) for w. So x > x_0(C_*+1). QED
This is (6.1) without the assumption that a good point exists.

### 7.4 The theorem
**Theorem 5 (one torus theory).** There are a continuous function 𝔇: (0,oo) -> [0,oo), unbounded near 0, and a continuous Λ: [B_0,oo) -> (0,oo) with

    D_oo(M;h) = 𝔇(Λ(h) M)  for all M > 0, h >= B_0;       Λ(u(h)) = Λ(h)/L.                                                             (7.7)

Put **xi(beta) := L^(K(beta))/Λ(h(beta))**. Then for all 0 < x_1 < x_2:

    sup { |D(n;beta) - 𝔇(n/xi(beta))| : n integer, x_1 <= n/xi(beta) <= x_2 } -> 0   as beta -> oo through all real values.                       (7.8)

Moreover log xi(beta)/beta -> 3 pi^2/11, and 𝔇, xi do not depend on the data chosen in 1.2, up to one constant factor in the unit of length: for two choices xi^(1)(beta)/xi^(2)(beta) -> t_0 in (0,oo) and 𝔇^(1)(x) = 𝔇^(2)(t_0 x).
*Proof.* Fix h_0 >= B_0 and let 𝓔 be the set of h >= B_0 for which there is t > 0 with D_oo(M;h) = D_oo(tM;h_0) for all M > 0.
 **(1) No self-similarity.** If D_oo(sM;h) = D_oo(M;h) for all M > 0 and some s != 1, then D_oo(.;h) takes near 0 only values from a compact interval [1,max(s,1/s)], against (7.6). So t is unique.
 **(2) 𝓔 is closed.** Let h_i -> h, h_i in 𝓔 with t_i. If t_i -> oo along a subsequence: D_oo(M/t_i;h_i) = D_oo(M;h_0), and by (7.6) there are M_i in [1,2] with D_oo(M_i;h_0) = D_oo(M_i/t_i;h_i) -> oo, impossible. If t_i -> 0: in the same way there are M_i in [1,2] with D_oo(M_i;h_i) = D_oo(t_i M_i;h_0) -> oo, impossible because D_oo is bounded on compact sets. So a subsequence of t_i converges to some t in (0,oo), and h is in 𝓔 by continuity. The same argument gives the continuity of h -> t on 𝓔.
 **(3)** h is in 𝓔 iff u(h) is in 𝓔 (Lemma 7.2 (b)).
 **(4) 𝓔 is everything.** Otherwise 𝓔 (which contains h_0) and its complement, which is open, are both non-empty. As in Step 0 of Theorem 3 there is a component C = (h_a,h_b) of the complement with h_a, h_b in 𝓔, B_0 + l_1 <= h_a < h_b <= B_0 + 4 l_1. Take n_max, C+ and the maps phi_n (0 <= n <= n_max) as in Step 2 of Theorem 3, with Lemma 7.4 in place of Step 1. They satisfy (6.2) for all real M > 0: D_oo(M;phi_n(h)) = D_oo(t_n M;h), t_n = q^n L^(-k_n). So h in C+ is in 𝓔 iff phi_n(h) is, and phi_n(C) is again a component of the complement of 𝓔 in I, of length >= |C|/1.44. By the choice of n_max two of them coincide: phi_n(C) = phi_(n')(C), n' < n.
 The increasing homeomorphism chi = phi_(n')^(-1) o phi_n of the closed interval [h_a,h_b] fixes h_a, and D_oo(t_(n') M;chi(h)) = D_oo(t_n M;h). At h = h_a: D_oo(M;h_a) = D_oo(sM;h_a) for all M > 0 with s = q^(n-n') L^(k_(n')-k_n) != 1. This contradicts (1).
 So (7.7) holds with 𝔇 := D_oo(.;h_0), Λ(h) := t. Λ(u(h)) = Λ(h)/L because D_oo(M;u(h)) = D_oo(M/L;h).
 **(5) Scaling.** Let beta_i -> oo, n_i/xi(beta_i) in [x_1,x_2]. beta_i = b_[0;K_i](h_i) with h_i in J, K_i -> oo, and n_i/L^(K_i) = (n_i/xi(beta_i))/Λ(h_i) stays in a compact set. By Lemma 7.2 (b) D(n_i;beta_i) - D_oo(n_i L^(-K_i);h_i) -> 0, and the second number is 𝔇(n_i/xi(beta_i)).
 **(6) Two sets of data.** Let xi^(1)/xi^(2) -> oo along beta_i -> oo. All integers n in [xi^(2),2 xi^(2)](beta_i) have D(n;beta_i) <= max_[1,2] 𝔇^(2) + 1. But by Lemma 7.3 for the data 1, with x = xi^(2)/L_1^(K^(1)) -> 0 (x >= L_1^(-K^(1)/2) because of (2.3) with zeta <= 1/4 for both), one of them has D >= C for any given C. Contradiction; so xi^(1)/xi^(2) is bounded above and, by symmetry, below. If t is a limit point, (7.8) gives 𝔇^(1)(x) = 𝔇^(2)(tx) for all x; by (1) there is only one.
 By (2.3) |log xi(beta)/beta - C_0| <= 2 zeta C_0 + o(1); as zeta can be taken as small as one likes in a second set of data and xi^(1)/xi^(2) converges, the limit is C_0. QED

*What this says.* On the lattice, without schedules, subsequences or hypotheses: the box numbers D(x xi(beta);beta) of the Wilson theory converge as beta -> oo through all real values, and everything that Phi and p can say about the continuum is contained in ONE function 𝔇 of one variable. A closed condition on box numbers (sizes ~ xi) that holds along one sequence beta_i -> oo holds for 𝔇, and an open condition on 𝔇 holds at every large beta.
By (E2) there are two cases: **(A) 𝔇(x) -> 0 as x -> oo** (then at least exponentially), or **(B) 𝔇(x) >= 2^(-13) for all x > 0.** This is Theorem 3 again.

### 7.5 Every schedule
**Theorem 6.** Let case (A) hold. Let bbar >= B_0 + 1 and let S be ANY schedule in Sigma(bbar) (gates of the text for bbar, delays of 1.2, S'). Then every infinite-volume theory of the text on the trajectory (S,bbar) has a mass gap and a unique vacuum.
*Proof.* Put w_N = S|N, R_0 = R(bbar), x_0 = x_0(C_*(bbar)+1) from Lemma 7.3. Let |h - bbar| <= 1, beta = b_(w_N)(h), K = K(beta), h' = h(beta) in J, so beta = b_[0;K](h').
 *Claim:* R_0 l(w_N) >= x_0 L^K for N >= N_1, uniformly in h. Otherwise x := R_0 l(w_N)/L^K < x_0. By T1, (16.6): (3/4) K lam <= beta <= bbar + 1 + (5/4) b_1 log l(w_N), so x >= L^(-K/2) for N large. Lemma 7.3 gives an integer n'' in [R_0 l(w_N), 2R_0 l(w_N)] with D(n'';beta) >= C_*(bbar)+1, against Lemma 7.2 (a) for the schedule S.
 Choose x_3 with 𝔇(x) <= 2^(-23) for x >= x_3, Λ_1 := min_J Λ, and M in 4N with M >= 2 x_3 R_0/(x_0 Λ_1). For N >= N_2 (7.8) gives D(n_3;beta) <= 2^(-22) for n_3 = ceil(x_3 xi(beta)), and M l(w_N) >= (M/R_0) x_0 L^K >= 2 x_3 xi(beta) >= n_3. By (E2) D(M/a_N;beta) <= 122 x 2^(-22) < 2^(-15), for all N >= N_2 and |h - bbar| <= 1.
 For a period R with eps(R) <= 1 the bare coupling of the text is b_(w_N)(h^R) with |h^R - bbar| <= eps(R). So T9 applies with eta = 2^(-15): gap >= log(2^15/2431)/M = 2.6/M. QED

**Corollary 7.5 (one coupling is enough, final form).** *Fix one choice of data. For every A >= 1 there is beta_1(A) such that: if p(r;beta) <= 1/46 for ONE beta >= beta_1(A) and ONE even r with 4 <= r <= A xi(beta), then case (A) holds. Consequently, for every choice of data, every bbar >= B_0 + 1 and every schedule of Theorem 6, all continuum SU(2) theories of the text have a mass gap and a unique vacuum; and there is beta_3 such that the Wilson lattice theory at EVERY beta >= beta_3 has a mass gap >= c/xi(beta), c > 0, and a unique infinite-volume vacuum.*
*Proof.* With x_2 := 2^14 A and beta_1 such that the supremum in (7.8) on [2^13 A, 2^14 A] is < 2^(-14) for beta >= beta_1: n := ceil(2^13 A xi(beta)) >= 2^13 r, so D(n;beta) <= 10^(-35) by (E1) and 𝔇(n/xi(beta)) < 2^(-13): case (A). Case (A) does not depend on the data (Theorem 5). Theorem 6. For the lattice theories: 𝔇(x_3) <= 2^(-23), so D(ceil(x_3 xi(beta));beta) <= 2^(-22) for beta >= beta_3, and (E4). QED
So the schedule need not be fitted to the coupling at all: the construction can be carried out first, and one cold box at one large coupling, found later, gives the gap of the theories that were constructed.

*Remarks.* (i) For which part of this is a cold box needed? Only for (A). Theorem 5 is unconditional (relative to T1-T6, C). (ii) U(1): Lemma 7.1 is true for U(1) (its small boxes count torons too). What fails is T1 with a drift of fixed sign: at b_1 = 0 a coupling does not move, no large beta is brought into J, there is no K(beta) and no xi(beta).
(iii) ARGUED, not used: for schedules whose first plateau is long enough (a bound that depends on the data only) one also gets lim_N D(M/a_N;b_(S|N)(bbar)) = 𝔇(t_S M): all continuum theories of the text have the same torus box numbers up to the unit of length.
## Appendix A. Boxes at one coupling (complete proofs)

Written by helper A5 (work/A5.md; numbers checked there with interval arithmetic); I re-derived every line. Only two facts are used: (Z) Z(n_1,..,n_4) > 0 is symmetric; (T) Z(n;w) = sum_j l_j(w)^n for all integers n >= 1 with l_1(w) >= l_2(w) >= ... >= 0. Put e(w) = log l_1(w), S(n;w) = sum_{j>=2} (l_j/l_1)^n, g = log(1+S), so log Z(n;w) = n e(w) + g(n;w);
p(n;w) = 2 log Z(n;w) - log Z(2n;w) = 2g(n;w) - g(2n;w); p(r) = p(r;(2r)^3). phi(x) = 2 log(1+x) - log(1+x^2), increasing on [0,1], phi(1) = log 2; X := phi^(-1) on [0,log 2). X(u) = E/(1+sqrt(1-E^2)), E = e^u - 1; all Taylor coefficients of X are >= 0, so X(u)/u increases, and X(u) = u/2 + O(u^2).

**Lemma A1.** (a) S(n;w) <= e^(p(n;w)) - 1. (b) If p(n;w) < log 2, then S(n;w) <= X(p(n;w)). (c) p(n;w) <= 2 S(n;w). (d) S(m;w) <= S(n;w)^(m/n) for m >= n.
(e) D(n) = 8 p(n;n,n,n) + 4 p(n;2n,n,n) + 2 p(n;2n,2n,n) + p(n;2n,2n,2n), all terms >= 0; so D(n) <= 30 max{S(n;w): w in {n,2n}^3} and p(n) <= D(n).
*Proof.* (a) t_j = l_j^n/Z(n;w) has sum 1 and e^(-p) = sum t_j^2 <= max t_j = 1/(1+S). (d) sum x_j^s <= (sum x_j)^s for x_j >= 0, s >= 1. (b) S < 1 by (a), and p >= phi(S(n;w)) by (d). (c) clear. (e) Z(2n;n,n,n) = Z(n;2n,n,n) and so on; the terms cancel in pairs. QED

**Lemma A2 (one side longer).** Let a < b <= h be integers, c = (c_1,c_2), y = S(a;(b,c)), x = S(a;(h,c)). If h log(1+y) < (b-a) log 2, then x < 1 and b log(1+x) - a log(1+x^(b/a)) <= h log(1+y).
*Proof.* log Z(a;(h,c)) = log Z(h;(a,c)) <= (h/b) log Z(b;(a,c)) = (h/b) log Z(a;(b,c)), since (sum l^n)^(1/n) decreases in n. That is a e(h,c) + log(1+x) <= (h/b)(a e(b,c) + log(1+y)). Also b e(h,c) + g(b;(h,c)) = log Z(h;(b,c)) >= h e(b,c). Multiply the first by b, the second by a and subtract: b log(1+x) - a g(b;(h,c)) <= h log(1+y).
S(b;(h,c)) <= x gives (b-a) log(1+x) <= h log(1+y), so x < 1; and S(b;(h,c)) <= x^(b/a) by A1 (d). QED
For (a,b,h) = (m,2m,4m): **phi(S(m;(4m,c))) <= 4 log(1 + S(m;(2m,c))).** (A.1)

**Lemma A3 (all sides between n and 4n).** Let M >= S(n;(n,c)), M >= S(n;(2n,c)), 4 log(1+M) < log 2. Then S(n;(h,c)) <= X(4 log(1+M)) for every integer h in [n,4n].
*Proof.* h >= 2n: Lemma A2 with (a,b) = (n,2n). h <= 2n: k := 2e(n,c) - e(2n,c). Reading Z(n,2n,c) in two ways, n k = g(n;(2n,c)) - g(2n;(n,c)) <= log(1+M). With h as time, p(n;(h,c)) = 2 log Z(h;(n,c)) - log Z(h;(2n,c)) = h k + 2g(h;(n,c)) - g(h;(2n,c)) <= 2 log(1+M) + 2 log(1+M). Now A1 (b). QED

**(E1), first part.** *Let p(r) <= 1/46 and q := 90 X(1/46) = 0.98909... Then S(2^k r;(2^(k+1) r)^3) <= q^(2^k)/90 for k >= 0 and D(2^k r) <= 0.036 q^(2^k) for k >= 1.*
*Proof.* S(r;(2r)^3) <= X(1/46) = 0.010990. If y = S(m;(2m)^3) <= 1/90, apply (A.1) to the three sides: y -> x_1 -> x_2 -> x_3 with x_(i+1) = X(4 log(1+x_i)). x_i/y increases in y, and at y = 1/90 x_1 <= 2.0347 y, x_2 <= 4.2186 y, x_3 <= 9.1425 y. So S(2m;(4m)^3) <= S(m;(4m)^3)^2 <= 83.6 y^2 <= 90 y^2, and 90 S(2^k r;...) is squared at each doubling.
With n = 2m the boxes in A1 (e) have 0,1,2,3 sides 4m and the others 2m, so S(n;.) <= y^2, x_1^2, x_2^2, x_3^2 and D(n) <= 2(8y^2 + 4x_1^2 + 2x_2^2 + x_3^2) <= 287.5 y^2 <= 0.0355 q^(2^k). QED

**(E3), (E2).** *(a) D(n) <= 2^(-13) implies D(2n) <= 61 D(n)^2, so D(2^k n) <= (61 D(n))^(2^k)/61. (b) = (E3). (c) = (E2).*
*Proof.* (a) y = S(n;(2n)^3) <= X(d), d := D(n), because p(n) <= d. As above D(2n) <= 2(8y^2+4x_1^2+2x_2^2+x_3^2). The quotient by d^2 increases in d and is <= 60.06 at d = 2^(-13) (leading order: y = d/2, x_1 = d, x_2 = 2d, x_3 = 4d give 60). 61 x 2^(-13) < 0.0075, so the bound can be iterated.
(b) By A1 (e), (b) S(n;w) <= X(d) =: M_0 for w in {n,2n}^3. Free one side after the other with Lemma A3: M_(i+1) = X(4 log(1+M_i)) bounds S(n;w) for all w with i+1 sides in [n,4n] and the others in {n,2n}. M_3 <= 4.0034 d for d <= 1/6912.
(c) Let L' = 2^k n <= n' < 2L', rho = n'/L'. By (a) D(L') <= (61d)^(2^k)/61 <= 2^(-13), by (b) S(L';w) <= 4.01 D(L') on [L',4L']^3, which contains {n',2n'}^3; S(n';w) <= S(L';w)^rho by A1 (d). So by A1 (e) D(n') <= 30 (4.01/61)^rho (61d)^(2^k rho) <= 2 (61 d)^(n'/n). QED
**(E1).** D(2^10 r) <= 0.036 q^1024 <= 4.8 x 10^(-7), so for n >= 2^13 r (E2) gives D(n) <= 2 (61 x 4.8 x 10^(-7))^8 <= 2 x (2.93 x 10^(-5))^8 < 10^(-35). **(E4):** lambda_2/lambda_1 <= S(n';w)^(1/n') <= ((4.01/61)(61 d)^(2^k))^(1/n') <= (61 d)^(1/n).
**(E6):** a box with V sites has 6V plaquettes and d log Z/dbeta = -<sum_p (1 - tr U_p/2)> is in [-12 V, 0]; so the derivatives of 16 log Z(n^4) and of log Z((2n)^4) both lie in [-192 n^4, 0]. QED
