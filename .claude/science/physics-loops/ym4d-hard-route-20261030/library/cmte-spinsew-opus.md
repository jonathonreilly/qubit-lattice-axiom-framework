# FINISH row 2215: Gibbs-averaged two-step O(4) long-step stiffness (committee bake-off probe)

Status: complete (2026-12-05). Written by Claude Opus 5.5 (high); checked by no one else.

## 0. Log

- 2026-12-05: read the brief; read row 1009 (`library/prior/gap-o4-pinned-cell-read-opus.md`), row 2067 (`library/gap-p4-slab-astra62.md`, identity (4)), and the earlier committee probe row 2204 (`library/cmte-2davg-astra62.md`, Codex gpt-6.2-astra max, "not yet checked"), which already proves a two-step averaged long step for a positive-excess class. Downloaded the O(4) PDF at commit 4eaee8754 into an empty scratch folder (961,282 bytes, same size as row 1009's copy); text by PyMuPDF under `python -I`. Read pp. 13-28 (Section 3.1-3.10) in this run.
- Plan: (1) set-up and premise; (2) laws of the two cuts; (3) priced augmentation at one parent pin; (4) second step; (5) symmetric sewing; (6) O(2); (7) a first-law-only counterexample in the paper's class and the deciding second-law estimate; (8) RESULT.

Marks: PROVED = complete written proof here. CITED = file and line, or OpenAI page and equation. ARGUED = an argument with a named gap or with cited estimates I did not re-derive. CHECKED = who checked. Everything here was written by Claude Opus 5.5 (high) in this run and checked by no one else. All O(4) analysis is OpenAI's ("[O4]" = Sharp mass bounds for the two-dimensional O(4) model, commit 4eaee8754, pp. 13-28 read in this run). Prior lane result used throughout: row 2204, `library/cmte-2davg-astra62.md` ("[2204]"), Codex gpt-6.2-astra max, marked "not yet checked" in FINISH line 2287.

## 1. Set-up and the averaged premise (written before any bound)

**Spins and couplings.** Unit quaternions q_x in S^3 ⊂ R^4 on finite nearest-neighbour boxes in Z^2. For an oriented edge e = x→y, t_e + s_e = q_y U_e q_x^{-1}, t_e real, s_e in Im H = R^3 [O4 p. 13]. Inverse temperature b = B (large). Coupling pattern: 0 <= b_e <= b, untwisted (U_e = 1) for the physical class; all statements of §§2-4 also hold for OpenAI's signed/twisted class |b_e| <= b with fixed right twists U_e, because no estimate used there needs a sign [O4 p. 13, (3.5); p. 14 "remain valid for signed and twisted interactions"]. Cell actions carry half weight w_e = b_e/2 on edges tangent to the cell boundary, so adjacent cell actions add [O4 p. 13].

**Twist and statistic.** For a real constant 3x2 matrix A (column A_mu = colour vector for direction mu), the pinned stiffness of a square Q at boundary data xi is [O4 (3.4)]
  H_Q^xi(A,A) = S^{-2} E_xi sum_e w_e t_e |A_mu(e)|^2 - Var_xi X_Q(A),   X_Q(A) = S^{-1} sum_e w_e s_e . A_mu(e).
For A = a e_1^T this is exactly -d^2/dE^2 log Z_Q(e^{aE x_1/S} xi) at E = 0 (rotate all spins by the linear profile; Haar invariance moves the profile to the pins). H_Q^xi <= bI for every xi [O4 (3.5)].

**Inner cells, surroundings, boundary conditions (two cuts).** Fix integers R >= 1, L_1, L_2 >= 2. A cell c has side R. Q has side S = L_1 R and is tiled by L_1^2 cells. P has side L_2 S and is tiled by L_2^2 squares Q. Surroundings: one finite ambient system Lambda ⊃ P, either a torus or a box with pinned outer spins tau, with the same coupling rules. Boundary conditions: zeta = spins on ∂P, xi = spins on ∂Q, omega_c = spins on ∂c. All of zeta, xi, omega are sampled from the one ambient Gibbs law mu_Lambda. Write pi_c, pi_Q, pi_P for the marginals of mu_Lambda on ∂c, ∂Q, ∂P.

**The proposed averaged premise (Avg).** At side R and running ceiling h, for every cell c of side R used:
  E_{pi_c}[(lambda_max(H_c) - h)_+] <= e(R).                                   (Avg)
This is row 2204's class (A) [2204 L9-16], with tolerance e(R) to be fixed. Two weaker variants are tested and rejected below: (Avg-mean) E_{pi_c} H_c <= hI (signed mean), and (Avg-1) (Avg) verified under the law of a first system only, then used after an exterior is added.

**Paper's covariance, with the paper's signs** [O4 (3.17)]: for a unit imaginary a, P_a = orthogonal projection onto the two spatial components of colour a, h < v <= 2B, c_0 >= B^{-D'},
  C_c(omega) = v I - H_c(omega) - c_0 P_a,   required: C_c(omega) >= B^{-D'} I.
Long step: v = h + 1, c_0 = 1/2, L = ceil(exp sqrt(h log B)) [O4 p. 25]. The noise sqrt(C_c(omega)) n_c is added conditionally on the ring omega [O4 (3.18)], so C_c must be positive semidefinite at every ring omega in the support of the cut law, not on average.

## 2. The two conditional laws (density of each cut as a product of adjoining partition functions)

Notation: d(.) = product of normalized Haar measures, each site once. Z_c(omega_c) = ∫ exp(sum_{e in c} w_e t_e) d(interior of c), with tangent half weights; Z_Q(xi) = pinned integral of Q; Z_out,Q(xi) = integral over Lambda \ Q of the complementary weights (the outer halves of the tangent edges of ∂Q and every edge with an endpoint outside Q), at boundary data xi.

**PROVED (first cut at a fixed parent pin).** Let eta be the ring spins inside Q that are not on ∂Q, and omega_c = (xi, eta)|_{∂c}. Then
  K_Q^xi(d eta) = prod_{c ⊂ Q} Z_c(omega_c) d eta / Z_Q(xi),    Z_Q(xi) = ∫ prod_c Z_c(omega_c) d eta.      (2.1)
Proof. Every edge of Q lies in one closed cell. An edge on a seam between two cells is tangent to both and carries b_e/2 in each; an edge on ∂Q carries b_e/2 in Q's action and in one cell. So the action of Q is the sum of the cell actions. At fixed rings, no edge joins the interiors of two cells, so the integral over interiors factors into prod_c Z_c(omega_c). Fubini gives (2.1) and its normalization.

**PROVED (the same cut after adding the exterior).** In the ambient system,
  pi_Q(d xi) = Z_Q(xi) Z_out,Q(xi) d xi / Z_Lambda,     Z_Lambda = ∫ Z_Q Z_out,Q d xi.                    (2.2)
The joint law of (xi, eta) is pi_Q(d xi) K_Q^xi(d eta) = Z_out,Q(xi) prod_c Z_c(omega_c) d xi d eta / Z_Lambda.
Relative to the detached square, whose boundary law is nu_0(d xi) ∝ Z_Q(xi) d xi, the new weight is Z_out,Q and the new normalization is E_{nu_0} Z_out,Q:
  pi_Q(E) = E_{nu_0}[Z_out,Q 1_E] / E_{nu_0}[Z_out,Q].                                                   (2.3)
Proof: split the ambient action into the part inside Q (with the half weights on ∂Q) and the rest; integrate the interior of Q at fixed xi.

**PROVED (next cut).** Let zeta be the spins on ∂P and xi' the rings ∂Q inside P. Then K_P^zeta(d xi') = prod_{Q ⊂ P} Z_Q(xi'_Q) d xi' / Z_P(zeta), and
  pi_P(d zeta) K_P^zeta(d xi') prod_{Q ⊂ P} K_Q^{xi'_Q}(d eta_Q) = Z_out,P(zeta) prod_{c ⊂ P} Z_c(omega_c) d zeta d xi' d eta / Z_Lambda.   (2.4)
Every intermediate Z_Q and Z_P cancels. So the law of the first cut inside a given Q, seen from the second step, is ∫ K_Q^xi pi_Q(d xi): the same ambient marginal as in (2.2), and not K_Q^xi at the first step's own pin. This agrees with [2204 (1), L33-41]; I derived it independently.

**Exceptional contribution under the new weight.** For U_c = {lambda_max(H_c(omega_c)) > h + 1/8} and the parent risk r_Q(xi) = K_Q^xi(∪_{c ⊂ Q} U_c),
  ∫ r_Q d pi_Q = mu_Lambda(∪_c U_c) <= sum_{c ⊂ Q} pi_c(U_c) <= 8 sum_{c ⊂ Q} E_{pi_c}(lambda_max H_c - h)_+   (PROVED: (2.4), union bound, Markov).   (2.5)
With (2.3) the same quantity is E_{nu_0}[Z_out,Q r_Q]/E_{nu_0} Z_out,Q: a bound on r_Q under the detached weight nu_0 does not bound it (see §7).

## 3. The augmentation at one sampled parent pin

**The signed mean does not certify the Gaussian.** CHECKED by me (re-derivation): [2204 L61-83] proves that on large homogeneous Gibbs tori E H_c <= (b - d)I for every unit cell (1/2 < d < 3/4), while on the open set where the four cell spins nearly agree, C_c = vI - H_c - c_0 P_a has the negative value 1/2 - d on the horizontal colour-a vector. I re-derived its inequality (3), b(1 - |tau_e|) >= (3(N-1)/(4N)) tau_e^2, from E[(a.s_e) D_f A] = tau_e (grad f)_e (the a-component of [O4 (3.7)] has no bracket), E(D_f A)^2 = E D_f^2 A <= b |grad f|^2, Cauchy-Schwarz, E(a.s_e)^2 = E(1 - t_e^2)/3 by colour invariance, and the gradient-projection diagonal (N-1)/(2N). Result: (Avg-mean) fails to give (3.17) at the published long-step parameters on a set of positive Gibbs probability. A simpler general form, PROVED: if H_c(.)(A,A) is continuous and not constant in omega and the cut law has a positive continuous density, then {omega : H_c(omega)(A,A) > E H_c(A,A) + kappa} has positive probability for all small kappa > 0; on a colour- and lattice-symmetric ambient law E H_c = lambda I, so for a unit A with columns perpendicular to a, any v in (lambda + c_0, sup_omega H_c(omega)(A,A)), when this interval is nonempty, gives E C_c >= (v - lambda - c_0) I > 0 while C_c(omega)(A,A) = v - H_c(omega)(A,A) < 0 on an open set of positive probability.

**PROVED (priced augmentation identity).** Let E_c(omega) >= 0 be any measurable symmetric matrix with C^_c = C_c + E_c >= B^{-D'} I. Define J^(F) as [O4 (3.18)] with sqrt(C^_c) in place of sqrt(C_c). For every constant real A,
  H_Q^xi(A,A) = v|A|^2 - Var_xi J^(A) + L^{-2} sum_c E_xi[E_c(omega)(A,A)].                                (3.1)
Proof. At fixed rings, X_Q = L^{-1} sum_c X_c with conditionally independent cells, and the contact sum is additive with factor L^{-2}; total variance gives H_Q^xi = L^{-2} sum_c E_xi H_c - Var_xi j [O4 p. 16, below (3.19)]. The added noise L^{-1} sum_c (sqrt(C^_c) n_c + a n_{0,c}) . A has conditional variance L^{-2} sum_c (C^_c(A,A) + c_0 |a^T A|^2) = L^{-2} sum_c (v|A|^2 - H_c(A,A) + E_c(A,A)), and is conditionally centred. Add the two.

**Choice of E_c.** [2204 L96-103]: E_c = f(C_c) - C_c with f(s) = ∫ max(s,t) gamma(t) dt, gamma a smooth probability density on (1/8, 1/4). Then C^_c >= I/8, f(s) = s for s >= 1/4, so E_c = 0 unless lambda_max(H_c + c_0 P_a) > v - 1/4, which (v = h + 1, c_0 = 1/2) forces lambda_max(H_c) > h + 1/4, inside U_c. And ||E_c|| <= (b + c_0 + 1/4 - v)_+ <= B by (3.5). Price in (3.1): between 0 and B r_Q(xi) |A|^2 (PROVED).

**ARGUED (gain at a pin with small risk), = [2204 L85-149], re-read by me against [O4] pp. 16-25.** If r_Q(xi) <= L^{-q} with q >= q_0 (fixed), then H_Q^xi <= h^+ I with h^+ = h - (log L)/pi + C_* log B in the long regime A_0 log B <= h <= B. My check of where the running hypothesis enters the paper's proof: (i) the lower bound in (3.17), used for derivatives of sqrt(C_c) in (3.31)-(3.33); (ii) the exact sum H_c + C_c + c_0 P_a = vI in the Hessian bound (3.25); (iii) the drift cancellation F . (H_c + C_c) a grad u = 0 below (3.31); (iv) the total-covariance step of the uncentred defect (3.34). [2204] treats all four: off T_bad = (∪U_c) ∪ {rho > B^{-n}} the base matrices stay where f is the identity, using (3.15) and (3.24); on T_bad the uncancelled Hessian, drift and Ward terms use the everywhere bounds (3.13), (3.22), (3.26) and cost P(B) L^{O(1)} (r_Q + e^{-B^3})^{1/2} (their (5)). I found no missing use. Not re-derived by me: the constants in (3.39)-(3.45) and the claim that the fourth moments of the test currents Y_i are polynomial in B and L (it follows from (3.26) and O(L^2) indices, as [2204] says). Hence ARGUED, not PROVED.

**What stays uniform in pins.** (3.10) current moments, (3.13)-(3.15) cell bounds, (3.24) good event and (3.26) crude moments are used pointwise at every ring. In the spin model they hold for all pins with no running hypothesis [O4 pp. 14-15: "independent of pins, signs, twists, and side length"]. So (Avg) replaces the running stiffness hypothesis only, not the uniform crude estimates.

## 4. The second step: same statistic, same hypothesis

**PROVED, given the §3 gain (so ARGUED overall).** Under (Avg) at (R, h, e(R)) for every cell of Q, and with r_Q as in §2:
  pi_Q{r_Q > L_1^{-q}} <= L_1^q ∫ r_Q d pi_Q <= 8 L_1^{q+2} e(R)                         by (2.5), Markov;
  off this set H_Q^xi <= h_1 I (§3), and everywhere (lambda_max H_Q - h_1)_+ <= B (by (3.5), h_1 > 0);
  E_{pi_Q}(lambda_max H_Q - h_1)_+ <= 8 B L_1^{q+2} e(R),      h_1 = h - (log L_1)/pi + C_* log B.   (4.1)
So the parent squares satisfy (Avg) at (S, h_1, 8 B L_1^{q+2} e(R)) under the same ambient law. At the second step the cells are the Q's, the cut is xi', the parent risk is r_P(zeta) = K_P^zeta(∪_Q {lambda_max H_Q > h_1 + 1/8}), and by (2.4) the law of the Q-boundaries is exactly pi_Q. The same §3 argument at the pin zeta gives, for L_2 = ceil(exp sqrt(h_1 log B)),
  E_{pi_P}(lambda_max H_P - h_2)_+ <= 8 B L_2^{q+2} (8 B L_1^{q+2} e(R)),      h_2 = h_1 - (log L_2)/pi + C_* log B.   (4.2)
The statistic (positive excess of the pinned stiffness above the running ceiling, under the ambient marginal) and the hypothesis (Avg) are the same at both steps. The gain per step is OpenAI's (log L)/pi - C log B, unchanged.

**Loss at each use.** (a) Price in (3.1): <= B r_Q(xi) <= B L^{-q} at a good pin, absorbed in C_* log B. (b) Gain errors on T_bad: <= P(B) L^{O(1)} (L^{-q} + e^{-B^3})^{1/2}, absorbed for q >= q_0. (c) Transfer: the excess tolerance is multiplied by 8 B L^{q+2} per step. Over the two steps: 64 B^2 (L_1 L_2)^{q+2}. Hence the tolerance must be fixed backwards from the last side, e(R) = e_final (R/S_*)^{q+4} (then 8 B L^{q+2} e(R) <= e(LR) because 8B <= L^2), which is [2204]'s e_B(R) = B^{-2}(R/S_*)^p with p = q + 4. Starting at R = 1, h = b, (Avg) holds with zero excess by (3.5), so two long steps go through (agreeing with [2204 (7)]).

**Remark (ARGUED, consumer).** To feed OpenAI §3.9 the final excess must be <= B^{-D}, not B^{-2} as in [2204]: (3.55) is used "at every ring configuration" and (3.59) needs bad-vertex probability <= zeta "even conditional on all rings outside a fixed collar" [O4 pp. 26, 28]. An ambient average of the excess does not give a bound conditional on outside rings. That conditional bound is again a second-law estimate (§7). Not attempted here.

## 5. Symmetric sewing: the spin counterpart of row 2067 (4) on my geometry

**Geometry.** Q = {0..2n}^2, untwisted, strengths mirror-symmetric under R(x_1, x_2) = (2n - x_1, x_2), pins xi with xi∘R = xi. Midline M = {n} x {0..2n}; w = the spins on M not on ∂Q. Each vertical edge on M carries b_e/2 in each half. Twist: rotate every pin by e^{aE f(x)}, f(x) = (x_1 - n)/(2n) (OpenAI's linear profile shifted by a constant, which does not change Z by global left invariance). K_E(w) = integral over the free left-half sites {1..n-1} x {1..2n-1}, with weights on all edges of {0..n} x {0..2n} (half weight on edges tangent to its boundary, as for a cell), at midline w and twisted left pins. A = a e_1^T, |A| = 1.

**PROVED.**
  (5.1) Z_Q(xi^E) = ∫ K_E(w) K_{-E}(w) dw.
  (5.2) H_Q^xi(A,A) = E_mu[2 J(w)],   mu(dw) = K_0(w)^2 dw / Z_Q(xi),   J(w) = -d^2/dE^2 log K_E(w)|_{E=0}.
  (5.3) j_M(w) := E_xi[X_Q(A) | w] = 0 for every w.
  (5.4) For retained midline data w' = w'(w): H_{Q|w'} := -d^2/dE^2 log ∫_{w ↦ w'} K_E K_{-E} = 2 E_mu[J | w'].
  (5.5) G(w') := H_{Q|w'} - H_Q^xi = 2(E_mu[J|w'] - E_mu J),  and  E_mu G(w') = 0.
Proof. R maps the right half onto the left half and fixes M pointwise. Pins: (e^{aEf} xi)∘R = e^{-aEf} xi because f∘R = -f and xi∘R = xi. A direction-1 edge maps to the reversed direction-1 edge and t_e = Re(q_y q_x^{-1}) is invariant under reversal (Re of a conjugate); direction-2 edges keep their orientation; strengths and the midline half weights are mirror-symmetric. So the right-half integral at E is K_{-E}, which gives (5.1). For each w, E ↦ log K_E(w) + log K_{-E}(w) is even, so its first derivative vanishes at 0 and its second derivative is -2J(w). Differentiating log ∫ K_E K_{-E} dw twice gives E_mu[-2J] + Var_mu(0); with H_Q = -(log Z)'' (§1) this is (5.2). The first derivative at fixed w is minus the conditional mean of the twist current (D_f of the energy is E X_Q(A) for this f, [O4 (3.6)]), which gives (5.3). (5.4) is the same computation on the fibre {w ↦ w'} with the E-independent reference measure; (5.5) follows. The identity is the spin form of [2067 (4)] (`library/gap-p4-slab-astra62.md` L58-65) and of [2204 (8)].

**Which statistic the long step bounds, and its sign.** Tile Q by cells with L even, so that M lies in the ring set omega. By the tower property over w and (5.3):
  h - H_Q^xi = E_mu[h - H_{Q|w}]   exactly (the midline cut contributes no current variance),        (5.6)
  H_{Q|w} = L^{-2} sum_c E_xi[H_c | w] - Var_xi(j_omega | w) <= h + L^{-2} sum_c E_xi[(lambda_max H_c - h)_+ | w].   (5.7)
So:
- The statistic is not the matched difference G: G averages to zero (5.5), so it cannot carry a positive lower bound for almost every w, and adds zero to (5.6).
- The statistic is the ceiling slack h - H_Q, an envelope gap. Under the uniform class it is a mean of nonnegative child slacks. Under (Avg) its negative part is at most the conditional mean excess in (5.7), which is the price already charged in §3. Sign: h - H_Q^xi >= -L^{-2} sum_c E_xi(lambda_max H_c - h)_+ (PROVED from (5.6), (5.7)).
- The positive content (log L)/pi - C log B is not produced by the matched midline. At a symmetric pin it must be produced inside each pinned-midline child H_{Q|w}, i.e. by OpenAI's variance argument on the finer cut, for mu-most w. At a non-symmetric pin the midline cut adds Var_mu(j_M) >= 0 [2204 (2)], but that term is zero in the reflected geometry.

## 6. The O(2) control: where the abelian group changes the step

For S^1 spins (t_e + s_e = q_y U_e q_x^{-1} in C, one imaginary colour), everything in §§2-5 holds verbatim: the laws (2.1)-(2.5), the identity (3.1) with smooth positive noise, the transfer (4.1) and the reflected identity (5.1)-(5.5) use only Haar measure on a compact group, positivity and reflection. So **no premise changes.** What changes (CHECKED by me against [O4]):
- [O4 (3.7)]: D_eta s_e = t_e(eta_y - eta_x) + (eta_y + eta_x) x s_e; the bracket term is identically zero for an abelian group ("For the same-axis score there is no bracket term", p. 14).
- [O4 (3.12)]: the transverse current is extracted by rotating a score of a perpendicular colour; S^1 has none. The crude moment bound (3.10) needs another proof (not attempted).
- [O4 p. 23]: "choose a unit a perpendicular to both its columns": impossible for a nonzero A with one colour. So A' = -a x A = 0, (3.28) has no 2J(u_i F') term, and **the second pairing of (3.43), v I_chi T, becomes O(B^{-N*})**. Then (3.50) gives only Var J^(A) >= 0, and (3.1) gives H_Q <= v + price = h + 1 + price: no gain.
So the final gain changes at the numerator of (3.43)/(3.50), and nothing in the averaging creates a substitute. This agrees with [2204 L202] and with the physical control: the low-temperature plane rotator has power-law correlations (Fröhlich-Spencer, CMP 81 (1981) 527-602; CITED as in [2204 L204], not re-read here).

## 7. A first-law premise fails on the second law: a finite untwisted ferromagnetic example

This tests (Avg-1): the premise is verified under the law of the first cut in a first system, then used after an exterior slab is added. All hypotheses are OpenAI's strictest ones [O4 §3.11]: unit spins in R^4, nearest-neighbour, untwisted, strengths in [0, b], pinned boundaries.

**System 1.** Lambda_1 = {0,1,2,3}^2. Free sites: the plaquette y_0 = (1,1), y_1 = (2,1), y_2 = (2,2), y_3 = (1,2). The 12 boundary sites are pinned: the two boundary neighbours of y_0 and of y_2 at e = 1, the two boundary neighbours of y_1 and of y_3 at -e, the corners at e. Strengths: b/4 on the four plaquette edges, b on all other edges. The cell c is the unit square [1,2]^2; its ring is {y_0, ..., y_3}, it has no interior, and with half weights b/8,
  H_c(A,A) = (b/8)[(t_01 + t_23)|A_1|^2 + (t_12 + t_30)|A_2|^2],   lambda_max(H_c) = (b/4) max(s_h, s_v),
s_h = (t_01 + t_23)/2, s_v = (t_12 + t_30)/2, t_ij = y_i . y_j. Ceiling h = b/8 (half of the cell's bare bound b/4). First law: pi^(1)(dy) ∝ exp(b G_1(y)) dy,
  G_1 = (1/4)(t_01 + t_12 + t_23 + t_30) + 2(Re y_0 - Re y_1 + Re y_2 - Re y_3).
**System 2 (add an exterior slab).** Lambda_2 = {-1,...,4}^2, outer boundary (20 sites) pinned at e; the 12 former pins of Lambda_1 become free; same strengths on the old edges, b on the new ones. Same cell, same H_c, same h. Second law: pi^(2) ∝ exp(b G_2) on the 16 free sites {0..3}^2, G_2 = sum over the 40 edges with a free endpoint of (b_e/b) t_e. By (2.4) the restriction of pi^(2) to the plaquette is ∫ pi^(1),tau nu_2(d tau), tau = spins on ∂Lambda_1, nu_2(d tau) ∝ Z_{Lambda_1}(tau) Z_out^(2)(tau) d tau; system 1 is the case tau = tau_rough.

**PROVED.**
  (7.1) pi^(1){lambda_max H_c > h} <= (5280/133)^4 e^{-5b/4},  so E_{pi^(1)}(lambda_max H_c - h)_+ <= (b/8)(5280/133)^4 e^{-5b/4}.
  (7.2) For b >= 2800: pi^(2){lambda_max H_c <= h + 1/8} <= 1/2 and E_{pi^(2)}(lambda_max H_c - h)_+ >= b/32.
Proof of (7.1). lambda_max H_c > h needs s_h > 1/2 or s_v > 1/2. On {s_h >= 1/2}: the plaquette term is at most (1/4)(2 s_h + 2); the pin term equals 2e.(y_0 - y_1) + 2e.(y_2 - y_3) <= 2|y_0 - y_1| + 2|y_2 - y_3| = 2 sqrt(2 - 2t_01) + 2 sqrt(2 - 2t_23) <= 4 sqrt(2 - 2s_h) by concavity. phi(s) = (s + 1)/2 + 4 sqrt(2 - 2s) has phi' = 1/2 - 4/sqrt(2 - 2s) <= 1/2 - 2 < 0, so G_1 <= phi(1/2) = 19/4. On {s_v >= 1/2} pair the pin term as 2e.(y_0 - y_3) + 2e.(y_2 - y_1) (edges 30 and 12 are the vertical ones): same bound. Normalizer: on the product of caps of geodesic radius 1/2 about (e, -e, e, -e) the plaquette term is >= -1 and the pin term is >= 8 cos(1/2) >= 8(1 - 1/8) = 7, so G_1 >= 6. Under normalized Haar on S^3 the angle from a point has density (2/pi) sin^2, so a cap of radius r has mass (2r - sin 2r)/(2 pi) >= (x^3/6 - x^5/120)/(2 pi) at x = 2r; at r = 1/2 this is >= (19/120) . 7/44 = 133/5280 (pi < 22/7). Hence pi^(1)(bad) <= e^{19b/4} / (e^{6b} (133/5280)^4). The excess is at most b/4 - b/8 = b/8 and vanishes off the bad set.
Proof of (7.2). G_2 <= M := sum (b_e/b), with equality at all spins = e. If lambda_max H_c <= h + 1/8 then (b/4) s_h <= b/8 + 1/8, so s_h <= 1/2 + 1/(2b) <= 3/4 for b >= 2, and M - G_2 >= (1/4)[(1 - t_01) + (1 - t_23)] = (1 - s_h)/2 >= 1/8. The same holds on {s_h <= 3/4}. On the product of caps of radius 1/40 about e at the 16 free sites, every edge has 1 - t_e = |y_i - y_j|^2/2 <= 2(1/40)^2, so M - G_2 <= 40 . 2/1600 = 1/20. A cap of radius 1/40 has mass >= (1/20)^3/(7 . 2 . 22/7) = 1/352000 (x^3/6 - x^5/120 >= x^3/7 for x^2 <= 120/42). Hence pi^(2){s_h <= 3/4} <= e^{-b(1/8 - 1/20)} 352000^16 = 352000^16 e^{-3b/40} <= 1/2 for b >= 2800, using e >= 1957/720 >= 2718/1000 and 2 . 352000^16 . 1000^210 <= 2718^210. On {s_h > 3/4}, lambda_max H_c - h >= (b/4)(3/4) - b/8 = b/16. So the excess mean is >= b/32.
**Lean.** The exact arithmetic in these two proofs (19 < 24; 8.7/8 - 1 = 6; 1/42 >= 1/120; 133/5280; 80/1600 = 1/20; 1/8 - 1/20 = 3/40; 20^3.2.22 = 352000; sum_{k<=6} 1/k! = 1957/720 >= 2.718; 2.352000^16.1000^210 <= 2718^210; 3.2800 = 210.40) is in `cmte-spinsew-opus/R2215.lean`, run on the Mac mini with Lean 4.36.0 (`lean -j1 -M 4000`, folder ~/lean-replay/r2215), closed by `decide`, 0.42 s. `#print axioms` output, verbatim (full log `cmte-spinsew-opus/R2215.lean.out`):
  'law1_gap' does not depend on any axioms
  'law1_floor' does not depend on any axioms
  'cap_poly' does not depend on any axioms
  'law1_cap' does not depend on any axioms
  'law2_deficit' does not depend on any axioms
  'law2_gap' does not depend on any axioms
  'law2_cap' does not depend on any axioms
  'e_partial' does not depend on any axioms
  'law2_threshold' does not depend on any axioms
  'law2_b' does not depend on any axioms
 The analytic steps (concavity, Taylor bounds for cos and sin, the cap density, the Laplace comparison) are hand proofs, not kernel-checked. Floating-point guides (not proof steps): BFGS gives sup G_1 = 7 at the checkerboard and about 4.50 on the bad set (bound used: 4.75); Metropolis at b = 5 and 20 gives pi^(1)(bad) ~ 0 and pi^(2)(bad) ~ 0.95 and 1.0 (`law1.py`, `mc.py`).

**What this refutes and what it does not.** It refutes the implication (Avg-1): an exponentially small excess on the first law coexists with an excess of order b on the law of the same cut after adding an exterior slab. It does not refute (Avg) under one fixed ambient law (§4, [2204]): in Lambda_2 the premise at this cell is simply false at h = b/8, and the induction in Lambda_2 would start from the bare bound.

**The second-law estimate that decides the attempt.** If exceptional probabilities are known only on the first law, the transfer step (4.1) of the two-step argument needs exactly this input, under the law pi^(2) of the system in which the second step's parents are sampled (the final ambient law), for every first-level square Q:
  sum_{c ⊂ Q} pi^(2)_c{lambda_max H_c > h + 1/8} <= e_2 L_1^{-q} / (8B),                                  (SL)
where e_2 is the excess the second step may start from (§4 then gives (4.1)-(4.2)). In first-law terms, by (2.4), pi^(2)_c(U_c) = ∫ pi^(1),tau(U_c) nu_2(d tau) <= eps + nu_2(T_1^c), where eps bounds the first-law risk for outer data tau in a set T_1. So the deciding number is nu_2(T_1^c): the second-law probability of outer data at which the first-law bound was never verified. A transfer through a density bound is not uniform in b: in the example, the bad set contains {s_h > 3/4}, so (7.1)-(7.2) force the plaquette-law density dpi^(2)/dpi^(1) to exceed pi^(2)(bad)/pi^(1)(bad) >= (1/2)(133/5280)^4 e^{5b/4} somewhere on the bad set (PROVED from (7.1)-(7.2)).

## 8. Answers to the brief

**The two conditional laws.** First cut at a sampled parent pin: K_Q^xi(d eta) = prod_c Z_c(omega_c) d eta / Z_Q(xi) (2.1). The same cut after the exterior is added: joint law Z_out,Q(xi) prod_c Z_c(omega_c) / Z_Lambda, boundary marginal pi_Q = Z_Q Z_out,Q / Z_Lambda (2.2)-(2.3); next cut K_P^zeta = prod_Q Z_Q / Z_P, and the composed law (2.4) has every intermediate partition function cancelled. PROVED.

**Strongest inequality they satisfy, with the loss at each use.**
- Under the first law, at a pin with risk r_Q(xi) <= L_1^{-q}: H_Q^xi <= (h - (log L_1)/pi + C_* log B) I. Losses: price B r_Q(xi) in the exact identity (3.1) (PROVED); gain errors P(B) L_1^{O(1)} (r_Q + e^{-B^3})^{1/2} (ARGUED, [2204] re-read against [O4] pp. 16-25).
- Under the second law: E_{pi_Q}(lambda_max H_Q - h_1)_+ <= 8 B L_1^{q+2} max_c E_{pi_c}(lambda_max H_c - h)_+ (4.1), and again with L_2 at the next step (4.2). Loss: a factor 8 B L^{q+2} on the excess tolerance per use; 64 B^2 (L_1 L_2)^{q+2} for two uses. The gain per use is OpenAI's (log L)/pi - C log B, for the same statistic and the same hypothesis. PROVED given the first bullet.
- The signed mean (Avg-mean) does not certify the conditional Gaussian (§3; [2204] re-derived). A first-law premise (Avg-1) does not survive adding an exterior slab (§7, PROVED, Lean-checked arithmetic).

**Positivity at each sampled boundary.** The published C_c can be indefinite at Gibbs-sampled rings with positive probability (§3). The replacement C^_c = f(C_c) >= I/8 exists at every ring; its excess E_c is supported where lambda_max(H_c) > h + 1/4 and costs at most B times the conditional probability of that set (3.1). PROVED.

**Symmetric sewing.** With mirror pins and the midline as the cut, the conditional twist current is zero at every midline (5.3), the parent stiffness is exactly the mu-mean of the pinned-midline child (5.6), and the matched difference G averages to zero (5.5). The long step bounds a different quantity: the ceiling slack h - H_Q, an envelope gap whose negative part is the charged excess (sign PROVED in §5). The (log L)/pi content must come from the finer cut inside each pinned-midline child, not from the matched comparison.

**O(2).** No premise changes. The final gain changes: the bracket term of (3.7) vanishes, there is no colour a perpendicular to A, and the numerator v I_chi T of (3.43)/(3.50) becomes O(B^{-N*}); the step then gives no decrease (§6).

**Can (Avg) replace uniform pinned control in the spin calculation?** For the running stiffness hypothesis of the long steps: yes, with three conditions. (i) The premise must be the positive excess (or a tail), not the signed mean. (ii) Every law must be a marginal of one ambient Gibbs field fixed before the first cut; a premise on a smaller system's law does not transfer (§7). (iii) The tolerance must shrink backwards by 8 B L^{q+2} per step. It does not replace the uniform crude estimates (3.10)-(3.15), (3.26), which the proof still uses at every ring; for spins these are free. It also does not yet feed OpenAI §3.9, whose (3.55) and (3.59) use pointwise or outside-conditional stiffness control (ARGUED, §4 remark).

**Relation to row 2204.** Independent derivations of (2.1)-(2.4), (3.1), (4.1)-(4.2) and the reflected identity agree with [2204]. New here: the reflected cut has zero conditional current and gives (5.6)-(5.7); the untwisted ferromagnetic counterexample to first-law transfer, with explicit constants and Lean-checked arithmetic; the deciding estimate (SL) in first-law terms; the note that the final tolerance must be B^{-D} and that §3.9 needs a conditional version. I found no error in [2204]; my check of its gain lemma is a reading check, not a re-derivation of (3.39)-(3.45).

RESULT: PROVED: the two cut laws (2.1)-(2.4) with every intermediate partition function cancelling; the exact priced augmentation identity (3.1) with a positive-definite replacement covariance at every sampled ring; the transfer (4.1)-(4.2) for the positive-excess premise under one ambient Gibbs law, with tolerance loss 8 B L^{q+2} per step (two long steps of size (log L)/pi - C log B follow once the §3 gain lemma holds); the reflected spin identity (5.1)-(5.5), zero midline current (5.3), and that the long step bounds the ceiling slack (5.6), not the mean-zero matched difference; a finite untwisted ferromagnet (strengths b/4 and b, pinned boxes 4x4 and 6x6) where the cell excess is <= (b/8)(5280/133)^4 e^{-5b/4} on the first law and >= b/32 on the second law for b >= 2800 (exact arithmetic Lean-checked, no axioms). FAILED: the signed-mean premise (indefinite covariance with positive probability) and any first-law-only premise. O(2): premises unchanged, the gain numerator of (3.43) vanishes. First unproved step: the gain at a parent pin with small conditional risk (the §3 lemma, from row 2204 plus OpenAI's (3.39)-(3.45)) is ARGUED, not re-derived; beyond it, the outside-conditional exceptional bound needed by OpenAI's (3.55)/(3.59), and every 4D counterpart, are open.
