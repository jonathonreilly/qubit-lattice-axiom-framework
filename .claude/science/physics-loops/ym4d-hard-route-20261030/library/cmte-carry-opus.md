# FINISH row 2220: carry probe (Opus lane)

Status: complete 2026-12-05. Opus lane, hand proofs by this lane; no other agent checked them.

Sources read in full: library/gap-uvrate-astra62.md (row 2065), library/gap-uvfix-astra62.md (row 2079),
library/gap-p4-band-carbon-check-astra62.md (row 2082); calibration definition from
library/gap-scalelock-astra62.md lines 14-63 and library/prior/sa-ym4-lean-trajectory-opus.md Step 1.3-2
(all under ~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030/).

## 0. Answer in brief

- No bound of the form C h^(-2) on the signed integral (12) was obtained. The best bound
  I can write on the required sides is the trivial one in §3: |(12)| <= L^3 w_K h^3/m + 7(1+L^-32) h^-32.
  In carry terms that is p = 3, alpha = -3 (times w_K -> 0). The tail needs alpha > p(lambda-1) >= 0.
  The remaining cost in the half-budget tau/2 is therefore unbounded (the whole tau/2 is unpaid).
- (12) has an exact logit form: it is the difference of the means of two probability laws on the
  real line (§2). Each mean is, by an ARGUED Laplace estimate, of order h^3 log b_K (about 12(L^3-1) h^3 log b_K).
  The target asks for their difference to be O(h^-2), a relative cancellation of order h^-5.
- The identity-boundary normalization (boundary term) costs exactly zero; the pin/deletion part costs
  O(h^-32) (CITED (7)); the complementary exterior term is exactly the original adjacent difference
  of cubic defects. So (12) is the original U2 problem, not a reduction of it (§3).
- The calibrated root enters (12) only through the new cell factors. Its sensitivity is the finite-size
  action defect, for which no K-uniform bound exists on file. A proof that uses only the root bracket
  of row 2061 (2) cannot give any decaying rate (ARGUED, §4). A proof must use the exact calibration
  identity at both cutoffs and transfer it to the cubic defect: an O(a^2) two-observable universality.
- Equation (10) at a fixed radius: neither branch proved stable, no Wilson branch switch built.
  PROVED: at the frozen radius the outer branch at all later cutoffs lies between two carried seeds
  (side m and side q^2 m) (§5.2). PROVED: a rate (p, alpha) with 0 <= p <= 4 and alpha > p*gamma
  supplies (10); the carry needs alpha > p(r-1). With gamma just above r-1 both routes need the same
  exponent (§5.3). Route (b) helps only if a non-rate, non-oscillation principle is available.

## 1. Carry arithmetic and the order of onsets

Notation as in the brief: m = n L^(k_T), h = L^(K-k_T), lattice side N = mh = n L^K,
Phi_K(m) = phi_K(n). Row 2082 §5 (CITED, gap-p4-band-carbon-check-astra62.md:93-102):
the band clauses give exit sides n_{*,j} <= 2 + C_eps L^((r-1+eps)K_j) with
r = 3/(2+3 eta_0), 0 < eta_0 <= 1/3, so the reference lattice side costs L^((r+o(1))K): lambda = r.

**PROVED (tail criterion).** Suppose |phi_{K+1}(n) - phi_K(n)| <= C n^p L^(-alpha K) for all
K >= K_U and all admitted n in a family F, with p >= 1, alpha > 0. If n_* in F is frozen at index K_*,
the tail costs at most
  T(K_*) = C n_*^p L^(-alpha K_*) / (1 - L^(-alpha))
         <= C 2^(p-1) [2^p + C_eps^p L^(p(r-1+eps)K_*)] L^(-alpha K_*) / (1 - L^(-alpha)),
using (x+y)^p <= 2^(p-1)(x^p + y^p) (convexity). T -> 0 along K_* -> infinity if alpha > p(r-1+eps)
for some admissible eps > 0; such eps exists iff alpha > p(r-1), which is 4(1-3 eta_0)/(2+3 eta_0)
when p = 4.
For p in [0,1) replace 2^(p-1) by 1. A factor K^c or (log h)^c in the rate changes nothing.
In particular:
- U2 (p = 4, alpha = 2) has slack alpha - p(r-1) = 18 eta_0/(2+3 eta_0) > 0 (agrees with row 2082's 4r-6 < 0).
- At eta_0 = 1/3 (r = 1) any alpha > 0 suffices, for every p.
- A rate C n^p K^(-c) with alpha = 0 (c > 1) leaves a tail of order n_*^p K_*^(1-c): useless when
  r > 1, and at r = 1 it needs n_*^p K_*^(1-c) -> 0.
- A non-extensive rate (p <= 0) makes the side growth irrelevant.

**Order of choices (common onsets before the reference success).**
1. Fix L (odd, admissible, >= 13), q = L^3, tau = (q-1)/81, the release witnesses (M, delta, g_0,
   the table), k_T, and gamma with r-1 < gamma < 1/2 if route (b) is used.
2. Fix the rate data (C, p, alpha, K_U, family F), the band data (r_0, J_0, j_0, h_e, eta_0), the exit
   data (C_exit, j_1), eps with p(r-1+eps) < alpha, and for route (b) the onset K_B of (10).
   Also the release onsets used by the rate (row 2065: late-tail slope, choice (6) or (8a) with
   alpha = 32, tests (3) at both cutoffs, row 1153's onset).
3. Only then choose j_* >= all onsets with T(K_{j_*}) <= tau/2 and the exit at j_*; freeze n_0.
The admitted family F must contain the rounded exit sides n_{*,j} (row 2082 §5: every even side in
[C_exit B, C_exit B + 2L^(K_j)]; multiples of four are not automatic).

## 2. Exact forms of the signed integral (12)

Setting (CITED, gap-uvrate-astra62.md:741-799): J_m(t) = int prod_C [(1-t)A_C + tB_C] d gamma_{Lh,m},
J_m(0) = I_K(m), J_m(1) = I_{K+1}(m), p_{K,m}(t) = Pr(sigma_0 = 1).

**PROVED (logit form).** Put t = e^s/(1+e^s), so dt/(t(1-t)) = ds and t(1-t) = 1/(4 cosh^2(s/2)).
Then (1-t)A + tB = (A + e^s B)/(1+e^s), and with G_m(s) = m^-4 log int prod_C (A_C + e^s B_C) d gamma:
(i) p_{K,m}(s) = G_m'(s) (translation invariance of the terminal cells makes the one-cell mark
    probability equal to the average mark density);
(ii) G_m''(s) = m^-4 Var_s(sum_C sigma_C) >= 0, so s -> p_{K,m}(s) is nondecreasing, with limits 0 at
    -infinity and 1 at +infinity (because J_m(0), J_m(1) > 0). It is the distribution function of a
    real random variable X_m, whose tails are O(e^(-|s|)), so mu_m = E X_m exists;
(iii) m^-4 log(J_m(1)/J_m(0)) = int (p_m(s) - t(s)) ds = -mu_m (the logistic terms cancel:
    int_0^inf (1-t) ds = int_-inf^0 t ds = log 2);
(iv) hence, keeping the sign,
      (12) = int_R [p_{K,m}(s) - p_{K,qm}(s)] ds = mu_{K,qm} - mu_{K,m}.
The sign of (12) is the sign of the shift of the mean logit between the two tori. A one-sided bound
needs a one-sided comparison of these means; no sign is available (Phi_K >= 0 at each K, but the
difference across K has no sign).
Translation invariance is needed for the single-cell form in (i)-(ii): the check script exhibits a
non-invariant three-cell case where a single-cell mark probability decreases (control 2).

**PROVED (flat-density reading).** Let rho_{K,m} be the gamma_{h,m}-density of the face-field marginal of
the restricted pinned law. Since the cell factors are the integrals of the interior links,
rho_{K,m}(u) = prod_C K_h(u|dC) / (c_K^(m^4) I_K(m)), hence rho_{K,m}(1) = 1/I_K(m). So
      mu_{K,m} = m^-4 [log rho_{K+1,m}(1) - log rho_{K,m}(1)],
and Xi_K(m) = -[q^4 log rho_{K,m}(1) - log rho_{K,qm}(1)]: minus the cubic defect of the log density
of the face marginal at the flat face field. This is the face-field analogue of readout (1a) in row 2065.

**PROVED (both endpoint cancellations).** With kappa^0_m = int B_0 prod_{C != 0} A_C d gamma / J_m(0) and
kappa^1_m = int A_0 prod_{C != 0} B_C d gamma / J_m(1) (finite, no division by a cell factor):
p_m(t) = kappa^0_m t + O(t^2) at t -> 0 and 1 - p_m(t) = kappa^1_m (1-t) + O((1-t)^2) at t -> 1
(J_m is a polynomial with J_m(0), J_m(1) > 0). So the integrand of (12) tends to
kappa^0_m - kappa^0_{qm} at t = 0 and to kappa^1_{qm} - kappa^1_m at t = 1. The 1/t and 1/(1-t)
singularities cancel inside each torus (p - t vanishes at both ends); between the tori only these
two finite endpoint differences remain. In the logit form they are the exponential tails of
p_m - p_{qm}: (kappa^0_m - kappa^0_{qm}) e^s at s -> -infinity and (kappa^1_{qm} - kappa^1_m) e^(-s)
at s -> +infinity.

**PROVED (what the GUESSED local bound demands).** The stronger local bound of row 2065 (line 801),
|p_m(t) - p_{qm}(t)| <= C t(1-t) h^-2, reads in logit form
      |p_{K,m}(s) - p_{K,qm}(s)| <= C h^-2 / (4 cosh^2(s/2)) for all real s.
It forces the two distribution functions to agree to e^(-|s|) accuracy at every s, including near
their means. **ARGUED:** both means are of order h^3 log b_K (§4.1), so the local bound would require
agreement to about exp(-c h^3) near the bulk of both laws. A finite-size change of a one-cell
probability at fixed physical side has no reason to be that small. The signed form (iv) is the only
realistic target; it allows any shape change that preserves the mean.

## 3. The term actually bounded, its uniformity, and the remaining cost

**PROVED (exact split of (12)).** Multiply (12) by q^4 m^4. With Z^T the restricted pinned fibre,
q^4 m^4 (12) = Xi_{K+1}(m) - Xi_K(m), and log I_K(m) = log Z^T_{K}(m) - m^4 log c_K. Thus
- boundary term (identity-boundary normalization, the Dirichlet cell value c_K, c_{K+1}): its
  contribution q^4 m^4 log c - (qm)^4 log c is identically zero at each cutoff (as in row 2065 line 715);
- pin and deletion term: CITED (7), |(Phi_{K+1}-Phi_K) - (Xi_{K+1}-Xi_K)| <= 7q^4(1+L^-32) m^4 h^-32
  on 1 <= m < h^5 w_K, late K, either parity (gap-uvrate-astra62.md:440-448, 530-538, 730-733);
- exterior (complementary) term: exactly Phi_{K+1}(m) - Phi_K(m), the original adjacent difference.
So (12) contains no new information beyond U2. Its value is only that both cutoffs sit on one Haar
space (projection identity), which is what the logit form uses.

**PROVED from CITED bounds (the only bound on the required sides).** Row 2065 (8) and row 1153 (16)
(CITED, gap-uvrate-astra62.md:507-516) give 0 <= Phi_K(m) <= q^4 w(b_K) m^3 h^3 at every late K and every
m >= 1. Two nonnegative numbers differ by at most their maximum, so for late K and 1 <= m < h^5 w_K
      |(12)| <= L^3 w_K h^3 / m + 7(1+L^-32) h^-32,      w_K = max(w(b_K), w(b_{K+1})) -> 0.
Explicit-constant version (seam count, line 518-528): replace L^3 w_K by 24 max(b_K, L^3 b_{K+1}).
- Term bounded: the whole signed integral (12), including all large fields.
- Uniformity: uniform in m >= 1 and in the parity of the board; onset = the eventual onset of
  row 1153 (no explicit value), or explicit for the seam version once the tests (3)/(8a) hold.
- In carry form: |phi_{K+1}(n) - phi_K(n)| <= q^4 L^3 w_K n^3 L^(3K) (p = 3, alpha = -3, times w_K).
- Missing factor against the target C h^-2: h^5 w_K / m. It closes exactly at m >= h^5 w_K, which is
  row 2065 (8). On a fixed physical side it is unbounded.
- Remaining cost in the half-budget: the bound gives sum_{K >= K_*} q^4 L^3 w_K n_*^3 L^(3K) = infinity.
  Nothing of tau/2 is paid by this bound. Row 2065 (8) holds only on n >= L^(5K-6k_T) w_K, i.e.
  lattice side at least about L^(6K): lambda >= 6, against the margin lambda < 1 + alpha/p = 3/2.

**CITED, other bounds on file and their families.** (a) Row 2065 (8): p = 4, alpha = 2 on growing sides
m >= h^5 w_K only. (b) Row 2065 (7): p = 4, alpha = 32, but only for the deleted/pinned part, not for
phi. (c) Row 2079 (6)-(8): assumes (J). None meets alpha > p(lambda - 1) on a family that contains a
frozen n_*.

## 4. Why the present inputs cannot reach the target

### 4.1 Size of the two means (ARGUED, Laplace heuristic)
By §2, mu_{K,m} = m^-4 [log rho_{K+1,m}(1) - log rho_{K,m}(1)]. At large b the face marginal concentrates
near the gauge orbit of the flat face field. The marginal is constant along gauge transformations at
face sites (they are compensated in the interior). Per cell there are about 12 h^3 face links (four
face hyperplanes, three in-plane directions), 36 h^3 real dimensions, of which about 12 h^3 are gauge
directions at the 4 h^3 face sites. Transverse to the orbit the width is about b^(-1/2) per dimension,
so m^-4 log rho_{K,m}(1) ~ 12 h^3 log b_K, and mu_{K,m} ~ 12 (L^3 h^3 log b_{K+1} - h^3 log b_K) > 0,
of order h^3 log K, for every m. The target |mu_{qm} - mu_m| <= C h^-2 is a relative cancellation of
order h^-5/log K between two tori. Extensive pieces of mu cancel exactly; what must be controlled is
the finite-size part of a Gaussian-like face determinant, including the flat-connection (toron)
directions, whose b-dependence must recombine into the running coupling at the box scale. That is
a multiscale statement; no single-run estimate on file sees it.

### 4.2 The change in the calibrated root (ARGUED, with one PROVED step)
CITED (gap-scalelock-astra62.md:23; prior/sa-ym4-lean-trajectory-opus.md:44): b_K is the greatest root in
inverse coupling of referenceResponse L M K b = fixedPhysicalLevel g_0, the connected covariance of two
plaquette-energy smears at three physical units on the torus of physical side 2L^M. Row 2061 (2) with
v = 1 gives |b_{K+1} - b_K - d| <= C_2 = 2C + 2c + 2Q/d, d = 11 log L/(3 pi^2).
**PROVED.** In (12) the new root enters only through B_C and c_{K+1}; c_{K+1} cancels (§3). By §3,
Xi_{K+1} equals Phi_{K+1} up to the CITED O(m^4 h^-32) error at each b in the window, so the root
sensitivity is that of the unrestricted defect: d Phi_b(N)/db = -[q^4 E_N S - E_{qN} S] (S = sum of
a_p), the finite-size action defect. (The restricted Xi has b-dependent tile tests, so I do not
differentiate it.) The only bound on file is the trivial 12 (qN)^4, N = mLh.
**ARGUED.** Any argument that uses about b_{K+1} only the bracket above plus single-cutoff estimates
valid for all b in the late window also bounds |Phi_{b'}(mLh) - Phi_{b_K}(mh)| for every b' in the
bracket. Shifting b by a fixed delta at fixed lattice size changes the physical length scale by a
fixed factor (about exp(delta/d)), so these values differ by a non-decaying amount at fixed physical
side. Such an argument cannot give any decaying rate. A rate must use the exact identity
R_{K+1}(b_{K+1}) = R_K(b_K) = r(g_0) and transfer it from the reference covariance to the cubic
defect at O(a^2): a two-observable universality statement between adjacent cutoffs. This is the
content of the account's open items (CA-III §9.5 retained factors, §9.10 step (*), CA-II §8.6, as
CITED in row 2065 lines 181-192), not a port.

### 4.3 What the physics predicts for (p, alpha) (GUESSED)
Bulk pressure terms, including all their lattice artifacts, cancel exactly in Phi. The remaining
artifact is in the finite-size free energy, which at fixed physical side is not extensive. So one
expects p <= 0 (bounded in n, exponentially small on gapped sides) and alpha = 2 up to powers of
log h from the running coupling in Symanzik's expansion. Not checked against the literature in this
lane. Consequence for the committee: the target C h^-2 (extensive, sharp power) is both stronger than
the carry needs (§1) and possibly false by logarithms; C_eps n^p L^(-(alpha)K) with alpha > p(r-1),
or a non-extensive rate, is the correct form to seek.

## 5. Equation (10) of row 2079 at a fixed radius

### 5.1 Exact criterion (PROVED, logic)
Fix admitted u and let E_u = {K_j >= K_B : u <= h_{K_j}^gamma}. A common choice exists at u iff
inf_{E_u} hatX_K(u) >= log(1+5 eta) or sup_{E_u} hatY_K(u) <= log(1+15 eta/2). It fails iff there are
i, j in E_u with hatX_{K_i}(u) < log(1+5 eta) and hatY_{K_j}(u) > log(1+15 eta/2); then
Y_{K_j}(u) - X_{K_i}(u) > 17 eta/8 (row 2079 line 177). Since Y_K <= X_K at each K, a branch switch is
exactly an oscillation of the pair (X, Y) across eligible cutoffs larger than 17 eta/8, with
eta = tau/(8q^4).

### 5.2 At the frozen radius the outer branch is the carried seed (PROVED from row 2079 (4), (11))
Let u = qm with qm <= h_K^gamma and mh >= 3, m admitted even physical side.
(a) If Phi_K(m) <= tau at cutoff K, then H_K(qm) <= tau/(2Q^2) by row 2079 (4) (CP plus Z3 on that run).
E_K is nonincreasing, so Y_K(u) <= H_K(q^2 m) <= Q H_K(qm) <= tau/(2Q) = 4 eta, and
hatY <= 33 eta/8 < 59 eta/8 <= log(1+15 eta/2): the outer branch holds at K.
(b) If the outer branch holds at K, row 2079 (11) gives Phi_K(q^2 m) <= (61/64) tau.
Hence: [Phi_K(m) <= tau for all late K] => [outer branch at u for all late K] =>
[Phi_K(q^2 m) <= (61/64) tau for all late K]. The exit excludes the inner branch at u, so what route (b)
still needs at the frozen radius is a statement squeezed between two carried seeds. A direct proof
of the outer branch is a proof of a carried seed. The leverage of (10) is only its structure (one
choice per radius), i.e. a non-oscillation principle.

### 5.3 A rate supplies (10) under the same exponent condition as the carry (PROVED)
Generalize row 2079 "(J) implies (2)". Assume, for K >= K_U and admitted v with v < h^5 a_K,
|A_{K+1}(v) - A_K(v)| <= B v^(p-4) h^(-alpha), with 0 <= p <= 4, alpha > 0 (A = Phi/(q^4 v^4)).
On v >= h^5 a_K use row 2075 (A)/(G) as in row 2079. Telescope E_K(u) = sum_{i<t_K} A_K(q^i u) + E_K(q^(t_K) u)
at both cutoffs with the same t_K. Since (q^i u)^(p-4) <= u^(p-4) and row 2079 (7) bounds both remainders
by D L^3 h^-2,
      |E_{K+1}(u) - E_K(u)| <= t_K [B u^(p-4) h^(-alpha) + B' h^(-2)] + D L^3 h^(-2),
with t_K <= 1 + 5 log_q h and B' h^-2 the growing-range bound (row 2075 (A)/(G), as used in row 2079 (6)).
Summing the geometric tail, |E_K(v) - E(v)| <= (1+K-k_T)[C_1 v^(p-4) h^(-alpha) + C_2 h^(-2)] for
v in {u, qu}. With c(u) = (qu)^4 E(qu), the two tests of (2) hold once
      (1+K-k_T)[C_1 q^p h^(p gamma - alpha) + Q h^(4 gamma - 2)(C_2 + D)] <= eta,
because (qu)^4 v^(p-4) <= q^p u^p <= q^p h^(p gamma) for v in {u, qu}, and the lower and upper tests
follow exactly as in row 2079 lines 127-131. The displayed condition holds eventually, uniformly in
u, iff alpha > p gamma (when p > 0) and gamma < 1/2. With row 2079 §5 (gamma > r-1), route (b) through a rate needs
alpha > p(r-1)+, the same as route (a) in §1. Route (b) gives its own output side q^2 n_*.

### 5.4 Stability of one branch, or a switch (not achieved)
- Outer branch at a radius: by 5.2 it needs a K-uniform upper bound on a finite-size excess at fixed
  physical side, i.e. K-uniform smallness of all excitations in that box. Nothing on file is K-uniform
  at a fixed physical scale except the calibration identity and the no-escape window.
- ARGUED: the calibration identity gives K-uniform information of the wrong sign. By the transfer
  decomposition of a connected two-point function on the periodic torus, Cov <= 5 ||O||^2 S(x; box)
  for a bounded one-slice observable O and time separation x <= T/2 (T the period): terms with an
  excited intermediate state cost ||O||^2 [S(x) + S(T-x)], the disconnected correction costs
  3||O||^2 S(T), and S decreases in time. So r(g_0) = c_ref g_0^4 forces S(3 phys; (2L^M phys)^3)
  >= c_ref g_0^4 / (5||O||^2) at every K. That is a lower bound on excitations: it can only feed an
  inner branch, and only on boxes whose geometry matches the calibration torus; through the CP
  telescope (row 2082 §4) that needs (2L^M)/3 <= q, i.e. M <= 3, which the release does not
  guarantee. The transfer embedding of time-extended smears was not written out here.
- Branch switch for Wilson: not constructed. Row 2079 §"Logical strength" already gives switches in
  comparison classes without a calibration. A product with a neutral spectator (row 2082 item 4,
  CITED) satisfies the same calibration while its defect alternates, so the calibration alone does not
  pin the defect in classes closed under products. A Wilson switch would require the one-parameter
  family R_K(b) = r(g_0) to disagree with the finite-size free energy about the physical scale by a
  fixed factor along a subsequence; nothing proves or refutes this.
- The radius family closed under multiplication by q, the common onset and 0 < gamma < 1/2 are as in
  row 2079; nothing above depends on further choices.

## Verification

- Exact identities of §2 (logit form, monotonicity of the averaged mark, mean identity, weight) were
  tested on a finite comparison class: m cells on a cycle, three face states, random positive rational
  cell factors, m = 2, q = 3. Script and log:
  <tmp>
  and logit_check.log in the same folder. C1 (rational-function identity (p-t)/(t(1-t)) = m^-1 (log J)')
  exact in sympy: pass. C2 (x dp/dx >= 0 at 39 rational points each): exact pass. C3 (integral (12) =
  log-mass form = mu_qm - mu_m; mu_m = -(1/m) log(J(1)/J(0))): agree to 1e-30 with mpmath at 50 digits
  (floating point; a guide, not a proof step). Control 1 (weight 1/t instead of 1/(t(1-t))) fails as it
  should. Control 2 (non-invariant cells) shows a single-cell mark probability decreasing
  (0.6056 -> 0.4787) while the average increases. A first run reported a 2.5e-4 mismatch in the mean;
  the cause was cancellation in 1 - p at large s; computing 1 - p from its own rational expression
  removed it.
- No exact finite computation is used as a proof step, so no Lean job was started (r2220 folder not
  created). The arithmetic in §1 and §5 is elementary algebra; it was not machine-checked.
- Nothing here was checked by another agent. All PROVED items are hand proofs by this lane.

RESULT: PROVED: an exact logit form of (12) as a difference of two mean logits mu_{K,qm} - mu_{K,m} of
nondecreasing mark distributions, the flat-density reading, both endpoint limits, the exact split
(boundary 0, pins O(h^-32), exterior = Phi_{K+1} - Phi_K), the carry criterion alpha > p(r-1) with the
order of onsets, the sandwich of route (b)'s outer branch between two carried seeds, and that a rate
supplies (10) only under the same exponent condition. The only bound actually obtained on the required
sides is |(12)| <= L^3 w_K h^3/m + 7(1+L^-32)h^-32 (p = 3, alpha = -3 in carry form), which pays nothing
of tau/2. FAILED: no C h^-2 bound, no stable branch and no Wilson branch switch for (10). First unproved
step: a bound |mu_{K,qm} - mu_{K,m}| <= C n^(p-4) h^-alpha with alpha > p(r-1), equivalently an
adjacent-cutoff rate for the cubic defect at fixed physical side, which must use the exact calibration
identity at both roots (two-observable O(a^2) universality); the cited root bracket alone cannot give it.
