# Row 2256: running-coupling reference and the fine-shell residual of the open-cell Schatten route (form L)

Status: complete (author only, unchecked).

FINISH row 2256 (committee Phase H probe). Author: Claude Opus 5.5 (laptop subagent). No other model has
checked anything in this note. Record read: row 2045 (`library/gap-crux-sketch-astra62.md`, full), row 2066
(`library/gap-onevertex-astra62.md`, full), row 2069 (`library/gap-wholecell-astra62.md`, full), row 2073
(`library/gap-forml3-astra62.md`, full), leaves M3-L1..L3 (`library/gap-crux-skeleton-combined.md` L792-L813),
row 1953 statement (`library/gap-wpar-astra62.md` L19-L40), row 2241 FINISH entry.

## 0. GUIDE plan (written before any computation was run)

Observation that fixes the plan. In row 2073's frame presentation the tensor is diagonal in the loop labels
(copy wires), the frames drop out exactly (2073 (7)), and sewing is exact for any positive product
reference (2073 (1)). So the S_16 norm of D_{x,R} is the L^16 norm, under the product reference, of
f_x - E[f_x | labels of coarser shells]. Row 2073 (3) already showed that such residuals bound a physical
correlation from above. The first thing to decide is therefore not the order-g_r^2 coefficient but whether
the physical (Wilson) law correlates a finest-shell packet with coarser labels at order g^0 (tree level).
If it does, D_R has an order-g^0 term for EVERY product reference, and the order-g_r^2 question is moot.

GUIDE-1 (free field, exact Green's function, numeric). In the free 4D lattice gauge field (the order-g^0 term
of the weak-coupling expansion), let V(l) be the per-colour variance of the flux through an l x l square, in
units of g^2. Let kappa_l be the per-colour correlation between the flux of a stage loop of side l and the
stage loop of side 2l that contains it (the frame presentation's chord loops at two successive stages).
Compute kappa_1, kappa_2, kappa_4 (shell pairs (R,R-1), (R-1,R-2), (R-2,R-3)) on the infinite lattice by the
Bessel-integral Green's function. Fixed reading rule:
  - "geometric": kappa_{2l}/kappa_l <= 2^{-1/4} at both steps;
  - "harmonic": tree-level kappa cannot be harmonic in r (it has no g dependence); a harmonic term would have
    to come from the order-g^2 coefficient, read only if kappa is geometric;
  - "O(1)": all three kappa in [0.1, 1] and both ratios in [0.8, 1.25].
  Also check the exact values V(1) = 1/2 and kappa_1 >= 1/(4 sqrt 3) used in the proof below.

GUIDE-2 (toy sewing, numeric). Two cells sharing one fine packet X and one coarse packet Y, physical law
N(0, C) with the correlation kappa_l of GUIDE-1, share 1/2 each (2073 (1)), and three references:
(i) free: very wide product Gaussian (a Haar stand-in); (ii) running coupling: fine width at g_R, coarse width
at g_{R-1} from a one-plaquette density (variance 1/2 times g_{R-1}^2/g_R^2); (iii) product of the exact
marginals. Compute the relative last-shell residual ||f - E[f|Y]||_16 / ||f||_16 at the three kappa_l.
Fixed reading rule: if all nine values exceed 0.05, the toy shows an O(1) residual for all three references;
if any reference gives a value below 0.01 at all three l, that reference escapes the toy and the proof below
must explain why.

Neither GUIDE supplies a proof step. Item 3 of the brief (retained spectrum of B_0) is run only if item 2
leaves (G) alive.

## 1. GUIDE results (read after the plan above was written; none is a proof step)

Scripts and outputs are in `cmteh-windowtool-opus/` next to this note (`guide1_free_kappa.py/.out`,
`guide2_toy_sewing.py/.out`, `guide2b_toy_Lp.py/.out`, `guide3_test_value.py/.out`).

GUIDE-1 (free field, infinite 4D lattice, Feynman-gauge Green's function by the Bessel integral):

| loop pair (sides) | shells | V(l) | V(2l) | Cov = V(2l)/4 | kappa_l |
|---|---|---|---|---|---|
| 1 -> 2 | (R, R-1) | 0.500000 | 1.369312 | 0.342328 | 0.4137 |
| 2 -> 4 | (R-1, R-2) | 1.369312 | 3.261484 | 0.815371 | 0.3858 |
| 4 -> 8 | (R-2, R-3) | 3.261484 | 7.167860 | 1.791965 | 0.3706 |

Checks: G(0) - G(e_1) = 1/8 exactly, so V(1) = 1/2 (used in Proposition 2); the computed covariance equals
V(2l)/4 to all printed digits (the symmetry identity of Proposition 2); kappa_1 = 0.4137 >= 1/(4 sqrt 3) =
0.1443 (the proved bound). In 5D: kappa = 0.3986, 0.3729, 0.3619 (proved bound sqrt 5/16 = 0.1398).
Reading by the fixed rule: ratios 0.933 and 0.961, all values in [0.1, 1]. Verdict: **O(1)**, not geometric.
The flux variance grows like the perimeter (V(8)/V(4) = 2.20), so kappa_l tends to sqrt(2)/4 = 0.354.

GUIDE-2/2b (two-cell toy, one colour, shares 1/2): reference (i) gives a relative last-shell residual
r_16 = 0.868, 0.866, 0.865 at l = 1, 2, 4. For (ii) and (iii) the cell factor is NOT in L^16 of the
reference (b = infinity), because 16 times the share-1/2 tilt makes rho f^16 = q^8 rho^{-7} non-integrable
when the reference is not wider than the physical law (for (iii) this happens once kappa > 1/7). In L^2
the residual is 0.22, 0.20, 0.19 for (ii) and (iii); in L^4 it is 0.37, 0.35, 0.33 for (iii). The smallest
widening of (iii) that puts f in L^16 is about 1.22; there r_16 = 0.75, 0.74, 0.73. Reading by the fixed
rule: no reference gives a value below 0.01; every finite value exceeds 0.05. Verdict: **O(1) for all three
references** in the toy. Note for (ii): the stage-l loop label has physical angle variance g^2 V(l), which
grows linearly in l (perimeter law), while a one-plaquette density at g_r has variance about g_r^2/2 with
g_r^2/g_R^2 = 1 + O(g^2). The running-coupling reference is too narrow for every coarse loop label by a
factor sqrt(V(l)/V(1)) (1.65 at l = 2, 2.55 at l = 4).

GUIDE-3 (Monte Carlo check of the closed form used in Proposition 2 (P4)): E[phi . psi] = 0.0433, 0.0398,
0.0378 at kappa_1, kappa_2, kappa_4, against the formula 3 kappa (4 - kappa^2)^{-5/2} = 0.0433, 0.0398, 0.0379.

What the GUIDEs decide: the order-g^0 (tree-level) cross-shell correlation in row 2073's loop coordinates is
of order one and does not decay with the shell. The items below turn this into a lower bound on D_R for every
product reference.

## 2. The class C and the quantities

**Presentation (row 2073 L104-L138).** Periodic array of coarse cells of side N = 2^R >= 8 fine spacings, an
even number >= 6 per direction. Stage k of the dyadic coarsening (current spacing 2^k) stores frames P_v,
chord loops L_e (5) and, at the last stage, terminal coarse edges; padding frames K_v at final coarse
vertices; stored labels Khat, Lhat, Chat. Frames carry their physical Haar(-quadrature) weights and drop out
of every cell tensor exactly (2073 (7)). **Shell assignment:** the chord loops built at stage k form shell
R - k (finest loops: shell R).

**Class C.** All diagonal (copy-wire) presentations of the Wilson cell in these labels with:
(a) packets = any grouping of loop or terminal labels that have the same visiting set and the same shell;
(b) a product reference P = (x)_p rho_p over packets, with rho_p strictly positive and arbitrary inside a
packet (any correlations, any coupling, any cutoff dependence);
(c) nonnegative cell factors f_x, each a function of the labels of packets visiting x, with exact sewing:
P prod_x f_x / Z is the Wilson law of the labels, Z = E_P prod_x f_x. Row 2073 (1) (share tilts) is one
instance; any other exact factorization is allowed.
The free reference (i), the running-coupling reference (ii) (one-plaquette heat-kernel or Wilson densities
at g_r on the loop packets) and the product of sewn single-packet marginals (iii) are in C.

**Norms.** In the diagonal case the S_16 norm of a cell matrix is the L^16(P) norm of its normalized
function (2073 L29, 2069 (2)). With b_x = ||f_x||_16, fbar_x = E_P[f_x | labels at x of shells < R] and
d_x = ||f_x - fbar_x||_16, we have d_x = ||D_{x,R}||_16 exactly: Pi_R integrates the shell-R labels against
tau_R and J_R reinserts tau_R^{1/16}. **Colouring:** the 16 parity colours; cells of one colour share no
register (2045 L52, 2073 L125).

**The tested pair (Lean N1-N5).** Let p be the finest-shell packet of the face z_3 = 0 of a cell (all finest
loop labels in the face interior; visiting set A of 2 cells). Let P_1 be the elementary (1,2) plaquette with
corner (4,4,0,4) and W the 2 x 2 square with the same corner, both in that face. At stage 0 the four vertices
of P_1 have the anchor (4,4,0,4), and its right edge is the only chord, so its label is K P_1 K^{-1}
(2073 L144 for the same geometry). At stage 1 (coarse units) the square with corner (2,2,0,2) has the same
structure, its edges are the straight transports C, so its label is K W K^{-1}. Both use the frame K of the
vertex (4,4,0,4) and both loops start at that vertex with the same orientation. The P_1 label is in p; the
W label is in a shell-(R-1) packet, not in p. K is a product of frame registers, so under the Wilson law it is
Haar(-quadrature) distributed and independent of all loop labels.

## 3. Lemma 1 (decorrelation inequality). PROVED, exact

Let p be a finest-shell packet with visiting set A. Let phi be an R^m-valued function of the labels of p and
psi an R^m-valued function of the labels of the other packets, with |phi| <= 1, |psi| <= 1 (Euclidean), and
c = E_{rho_p} phi. Put h = (phi - c) . psi. Then for every presentation in C, every coupling, every cutoff
and every field (no chart):

$$ Z\,|E_W h| \le 2\sum_{x\in A} d_x \prod_{y\ne x} b_y . \tag{L1}$$

*Proof.* Z E_W h = E_P[h prod_y f_y]. Telescope prod_{x in A} f_x - prod_{x in A} fbar_x into |A| terms, each
with one factor f_x - fbar_x. In the fully replaced term no factor depends on the labels of p: fbar_x has
integrated all shell-R labels at x, cells outside A do not visit p, psi does not read p. Integrate the labels
of p first, under rho_p, independent under P: E_{rho_p}(phi - c) = 0, so this term vanishes. In a telescoped
term bound |h| <= 2 and group the remaining nonnegative factors and |f_x - fbar_x| by colour. Within a colour
they use disjoint registers, so under P the L^16 norm of their product is the product of the norms.
Hoelder over the 16 colours gives at most 2 d_x prod_{y != x} b_y, since ||fbar_y||_16 <= b_y by conditional
Jensen. Sum over x in A. QED.

This is row 2073 (3) with an arbitrary test pair; that row used the open-path pair (U, V).

**Corollary 1.** (a) With psi = 1, |E_W phi - E_{rho_p} phi| <= (2/Z) sum_{x in A} d_x prod b_y. (b) Hence
|Cov_W(phi, psi)| <= (4/Z) sum_{x in A} d_x prod_{y != x} b_y for scalar tests. (c) If E_W psi = 0, then
E_W h = E_W[phi . psi] and (L1) holds with E_W[phi . psi] in place of E_W h.

**Lemma 1' (local form). PROVED, given the Kotecky-Preiss theorem (CITED as used in row 2045 L69, Sussman-
Alpoge outline L1149-1175, L1271-1327, L1357-1372) and the count of connected k-sets <= (4D)^{k-1} (row 2045
L61).** Suppose every cell is in the ball of row 2045 (1), (4): ||f_y - 1||_16 <= eps_* = 1/(100(D+1)),
D >= 1 the neighbour degree. Let |A| = 2 and let h be a function of the labels of packets visiting A, with
E_{Q_0} h = 0, where Q_0 is the sewn law with f_x replaced by fbar_x for x in A. Then

$$ |E_W h| \le 2.13\,\sup|h| \sum_{x\in A} d_x . \tag{L1'}$$

*Proof.* For t in [0,1] put f_x(t) = fbar_x + t(f_x - fbar_x) for x in A and f_y(t) = f_y otherwise; Q_t is
the sewn law, Z_t its normalizer. All f(t) >= 0 and ||f_y(t) - 1||_16 <= eps_* (conditional expectation of
f_y - 1, then a convex combination). Then d/dt E_{Q_t} h = sum_{x in A} [N_x(h) - E_{Q_t}h N_x(1)] / Z_t,
N_x(g) = E_P[g delta_x prod_{y != x} f_y(t)], delta_x = f_x - fbar_x. Write f_y(t) = 1 + e_y and expand the
product over y != x. Group the selected cells into the components touching A (their union M) and the rest.
The rest uses registers disjoint from those of A and M, so under P it factorizes. This gives
N_x(g) = sum_M W_g(M) Z(Lambda'), where Lambda' removes A, M and their neighbours, and, by Hoelder over
colours, |W_g(M)| <= sup|g| d_x eps_*^{|M|}. Polymer weights obey |w(Y)| <= eps_*^{|Y|} (2045 (2)). With
a(Y) = 0.02|Y| the Kotecky-Preiss hypothesis holds: the sum over Y incompatible with X of |w(Y)| e^{a(Y)} is
at most |X|(D+1) eps_* e^{0.02} / (1 - 4D eps_* e^{0.02}) <= 0.0107 |X| <= a(X). So every cluster sum
incompatible with one cell is at most 0.02, and |log Z(Lambda) - log Z(Lambda')| <= 0.02(|M| + 2). Each
component of M is a connected set through one of at most 2(D+1) cells of A or its neighbours. Hence
|N_x(g)|/Z_t <= sup|g| d_x e^{0.04} prod_{roots}(1 + sum_{Y ni z} (eps_* e^{0.02})^{|Y|})
<= sup|g| d_x e^{0.04} (1 + 0.0107/(D+1))^{2(D+1)} <= 1.064 sup|g| d_x. Therefore
|d/dt E_{Q_t} h| <= 2 x 1.064 sup|h| sum_{x in A} d_x, and E_{Q_0} h = 0. Integrate over t. QED.

## 4. Proposition 2 (tree-level cross-shell correlation). PROVED

**The free model.** At order g^0 the rescaled field strength of the Wilson measure is the free lattice field:
per colour component, the law of F = dA on the periodic torus is the standard Gaussian on the subspace im d
of 2-cochains, i.e. covariance P = orthogonal projection onto im d (pushforward of exp(-|dA|^2/2) from the
quotient of 1-cochains by ker d). Colour components are independent and identically distributed. To this
order log P_1 = g F_1 and log W = g Phi, Phi = <v, F>, v = sum of the four oriented unit plaquettes of the
square (abelian Stokes).

(P1) Diagonal: <e_p, P e_p> <= 1/2 for every plaquette. The constant 1-forms dx_mu are closed and not exact
(their sum around a torus cycle is nonzero), so dim ker d_1 >= (V - 1) + 4 and tr P = rank d_1 <= 3V - 3.
Lattice translations, reflections and axis permutations act on 2-cochains by signed permutations that commute
with d and are orthogonal, so they commute with P and act transitively on the 6V plaquettes. Hence
<e_p, P e_p> = (3V - 3)/(6V) < 1/2.

(P2) |Pv|^2 >= 1/6. Let e be the outer edge from (4,4,0,4) in direction 1 and u = d(1_e). Then u is in im d,
|u|^2 = 6 (e lies in 6 plaquettes, Lean N1) and <v, u> = +-1 (exactly one of them is in the square, Lean N2).
So |Pv| >= |<Pv, u>|/|u| = 1/sqrt 6.

(P3) <e_{P_1}, Pv> = |Pv|^2 / 4. The reflection z_1 -> 10 - z_1 maps P_1 to the plaquette P_2 next to it with
reversed orientation and maps v to -v (Lean N5); z_2 -> 10 - z_2 does the same for P_3, and the composite for
P_4. Since P commutes with these maps, the four numbers <e_{P_i}, Pv> are equal; their sum is <v, Pv> = |Pv|^2.

Hence the per-component correlation is

$$\kappa=\frac{|Pv|^2/4}{\sqrt{\langle e_{P_1},Pe_{P_1}\rangle}\,|Pv|}
=\frac{|Pv|}{4\sqrt{\langle e_{P_1},Pe_{P_1}\rangle}}\ \ge\ \frac{1/\sqrt6}{4/\sqrt2}=\frac1{4\sqrt3},
\qquad \kappa^2\ge\frac1{48}\ \ (\text{Lean N6}). $$

This holds on every torus, so uniformly in R. The infinite-volume value is 0.4137 (GUIDE-1).

(P4) Test functions. Put xi_1 = log(P_1-label)/(g sigma_1), xi_W = log(W-label)/(g sigma_W) as vectors in
su(2) = R^3 (normalization of the free action |F|^2/2; set the test to zero on the cut locus), with
sigma_1^2 = <e_{P_1}, P e_{P_1}>, sigma_W^2 = |Pv|^2, and

$$\phi(\xi)=\xi\,e^{-|\xi|^2/2},\qquad \psi(\xi)=\xi\,e^{-|\xi|^2/2},\qquad |\phi|,|\psi|\le e^{-1/2}.$$

Both labels are conjugated by the same frame K, so phi . psi does not depend on K. For standardized R^3
Gaussians with per-component correlation kappa, E[x_a y_a e^{-(x^2+y^2)/2}] = kappa (4 - kappa^2)^{-3/2} and
E[e^{-(x^2+y^2)/2}] = (4 - kappa^2)^{-1/2} (det(I + C) = 4 - kappa^2 and the off-diagonal entry of
C(I + C)^{-1} is kappa/(4 - kappa^2)). Hence the tree-level value is

$$ E[\phi\cdot\psi]^{(0)} = 3\kappa(4-\kappa^2)^{-5/2}\ \ge\ \frac{3\kappa}{32}\ \ge\ \frac{\sqrt3}{128}=0.01353
\quad(\text{Lean N8 for the squared form}),$$

and 0.0433 at the infinite-volume kappa (GUIDE-3). Also E_W psi = 0 exactly at every coupling: K is Haar
(-quadrature) and independent of W, psi(K W K^{-1}) = Ad(K) psi(W), and E Ad(K) = 0 on su(2).

**General dimension d** (same proof; each link lies in 2(d - 1) plaquettes, rank d_1 <= (d - 1)V - (d - 1)):
kappa^2 >= d/(64(d - 1)); d = 5 gives kappa >= sqrt 5/16 (Lean N7). **Compact U(1)** (one colour, E_W psi = 0
by charge conjugation U -> U^{-1}): E[phi psi]^{(0)} = kappa (4 - kappa^2)^{-3/2} >= kappa/8.

**Remark on Lemma 1' for groups without frame averaging.** Use h = (phi - c) . psi with c = E_{rho_p} phi.
Under Q_0 the labels of p are independent of everything else with law rho_p, so E_{Q_0} h = 0 for every
psi, and E_W h = E_W[phi . psi] whenever E_W psi = 0. Then sup|h| <= 2/e and (L1') gives
|E_W[phi . psi]| <= 3.14 max_{x in A} d_x. For SU(2) the frame argument gives E_{Q_0}[phi . psi] = 0
directly (Q_0 keeps the frames independent and Haar), sup|phi . psi| <= 1/e, and

$$ \max_{x\in A} d_x \ \ge\ 0.638\,|E_W[\phi\cdot\psi]| . \tag{L1''}$$

## 5. Verdict on (G)

**Theorem 3.** Let the presentation be in C (any product reference, including (i), (ii), (iii)), on any
periodic array, at any coupling and cutoff.

(a) PROVED, exact. Z |E_W[phi . psi]| <= 2 sum_{x in A} d_x prod_{y != x} b_y (Lemma 1, Corollary 1 (c)).

(b) PROVED, exact. If every cell is in the target ball of row 2045 (1), (4), then
|E_W[phi . psi]| <= 1.567 max_{x in A} d_x <= 3.13 eps_* (Lemma 1'; ||D_{x,R}||_16 <= 2||E_x||_16, since
D_R = E_x - (Pi_R E_x) (x) tau_R^{1/16} and Pi_R is a contraction).

(c) PROVED, tree level. The order-g^0 value of E_W[phi . psi] is 3 kappa (4 - kappa^2)^{-5/2} >= sqrt3/128
on every torus, i.e. uniformly in R (Proposition 2). It is 0.0433 in infinite volume.

Consequences.
1. **(G) is false at tree level for every reference in C, and so is the harmonic target (7).** By (a), with
   b_y <= K and Z >= z_* on a fixed periodic 6^4 array (these follow from the ball, row 2073 L98-L100),
   max_{x in A} ||D_{x,R}||_16 >= z_* E_W[phi . psi] / (4 K^{n-1}), n = 6^4, an R-independent positive
   number at tree level. Any rate A 2^{-eta R} or A/(1+R) is eventually smaller.
2. **The target ball (1), (4) itself is unattainable at weak bare coupling in this presentation.** By (b) the
   ball forces E_W[phi . psi] <= 3.13 eps_* = 3.13/(100(D+1)). The tree-level value is at least 0.01353, which
   is larger as soon as D >= 2 (the frame presentation has D >= 15: a coarse corner is visited by all 16
   colours, 2073 L125). So in C the open-cell route cannot certify (1) at any fixed physical side b along a
   trajectory whose bare coupling tends to zero: the finest shell is always at the bare coupling.
3. **To one loop.** At fixed volume the weak-coupling expansion of E_W[phi . psi] starts with the order-g^0
   term of (c); the order-g and order-g^2 terms are corrections to it. They cannot cancel a nonzero
   order-g^0 term for small g. The brief's question "does an order-g_r^2 term c/(1+r) survive?" is
   overtaken: an order-g^0, shell-independent term survives, for every reference in C. This meets kill
   condition (K-a) for C at tree level (an R-independent lower bound is stronger than c/(1+r)).

**The first unproved step (nonperturbative transfer).** (CV): along the cutoffs used, the Wilson value
E_{W,beta}[phi_beta(P_1) . psi_beta(W)] stays above a fixed gamma > 0 on tori of every size (any gamma > 0
kills (G) and (7) through consequence 1; gamma > 3.13 eps_* kills the ball through consequence 2; for D = 15
this is 0.00196, about 4.5 percent of the tree value). (CV) is a statement about the Wilson measure alone, at
the lattice scale, where the bare coupling tends to zero. It is the leading term of weak-coupling
perturbation theory for one local observable pair. I did not prove it uniformly in volume. Note the logical
position: by (a) and (b), any proof of (G), or of the ball (1) at weak bare coupling, in this presentation
would itself prove that this lattice-scale covariance tends to zero, i.e. that leading-order perturbation
theory fails for a pair of loops of side 1 and 2 at vanishing bare coupling.

**Where the large-field region enters.** Nowhere in (a) or (b): Lemma 1 and Lemma 1' are exact identities and
inequalities for the full measure, all fields, no chart. It enters only (CV). The tests are bounded by 1/e,
so large fields change E_W[phi . psi] by at most (1/e) times the Wilson probability that P_1 or W has angle
above a fixed delta. By row 2073 (4) and Markov this probability tends to zero as beta -> infinity at fixed
delta (it is at most (1 - w_loop)/(1 - cos delta) for each loop). So large fields can neither rescue (G) nor
supply the obstruction.

**Other shells (ARGUED).** The same replacement at a shell s < R, with fbar replaced by E[f | shells < s],
bounds the stage-(R-s) cross-stage correlation by the tail t_{x,s} = ||f_x - E[f_x | shells < s]||_16, and
t_{x,s}^2 <= 15 sum_{s' >= s} ||D_{x,s'}||^2 by iterating the one-step inequality in the proof of row 2045
(6). GUIDE-1 gives tree-level kappa = 0.39, 0.37 for the next two stage pairs, tending to sqrt2/4 (perimeter
law). So the tail beyond any r_0 inherits an order-one tree-level lower bound as long as the stage loops are
still perturbative (g_0^2 times the loop side small). The global (torus) constant in (a) is tiny
(2^{-O(n)}); the local form (b) needs the ball.

## 6. The three references and the claimed mechanism

(i) Free (Haar-like) reference: covered by Theorem 3. In the toy it gives r_16 = 0.87 at three successive
shells (GUIDE-2).
(ii) Running-coupling reference (one-plaquette heat-kernel or Wilson density at g_r on every loop packet):
covered by Theorem 3. In addition (GUIDE only) it is too narrow for the coarse loop labels: a stage loop of
side l has physical angle variance g^2 V(l), V(l)/V(1) = 2.74, 6.52, 14.3 for l = 2, 4, 8, while
g_r^2/g_R^2 = 1 + O(g^2). With exact share sewing the L^16 norms b_y then become very large (infinite in the
Gaussian toy; in the compact group I expect growth like exp(c beta), not proved).
(iii) Product of sewn single-packet marginals: covered by Theorem 3. It passes every single-packet mean test
(row 2073 L164), but Lemma 1 tests joint laws across packets, which no product reference can carry.

**The committee mechanism, tested.** Claim: matching the marginal dimension-4 action across s -> s-1 cancels
the order-g cubic and the order-g^2 term, leaving dimension-6 remainders O(2^{-2s} g_s^2). **Refuted for C at
tree level.** The residual D_s does not measure a mismatch of single-packet laws; Lemma 1 shows it bounds the
physical dependence between a packet and everything else. In row 2073's coordinates the stage loops are
nested: the stage-(k+1) loop flux is the sum of the four stage-k fluxes inside it (Stokes). This gives a
scale-free (dimension-zero) order-g^0 correlation kappa ~ 0.4 at every stage. Matching marginals, at any
coupling, cannot remove it. The dimension-6 counting presupposes shells that are independent under the free
law; 2073's loop labels are not.

## 7. Tests T1-T4

**T1 (compact U(1), 4D, weak coupling).** Lemma 1, Lemma 1' and Proposition 2 apply verbatim (2073's frame
geometry works for any compact group, 2073 L168; E_W psi = 0 by charge conjugation; tree value
kappa (4 - kappa^2)^{-3/2} >= kappa/8 >= 0.018). The route fails for U(1) at **M3-L1**, and by consequence 2
the ball (1) is already unattainable, so M3-L3 (where the massless photon should show) is never reached. The
failure has the same cause and the same size as for SU(2). T1 is passed only in the trivial sense; it shows
the leaf does not separate a massless from a gapped theory.

**T2 (coexistence twin of row 1953).** The twin's normalized plaquette weight is within 2^{-369} of Wilson;
it has two coexisting phases (gap-wpar-astra62 L19-L40). A lattice-scale leaf with constants fixed before the
cutoffs (M3-L1) cannot tell the twin from Wilson, and Lemma 1 gives the same tree-level obstruction for it
(in each phase the lattice-scale law is again a weak-coupling law; ARGUED). The leaf that must detect
coexistence is **M3-L3**, with an M3-L2 enclosure that keeps both phase sectors: two translation-invariant
states give the retained operator a second leading direction, so ||B_0 - tau_0^{1/16}||_16 cannot fall below
eps_*. I could not find the brief's "row 2045 claims a rank-2 retained operator B_0" in row 2045's text
(searched for "rank"); I state the requirement without that citation. In C the question is moot, since both
the twin and Wilson fail earlier.

**T3 (5D SU(2), weak coupling, heuristic).** The coupling does not run: every fine shell sits at the bare g_0.
A would-be order-g^2 term c g_0^2 would be constant in r, and its square sum in (6) would grow like R (worse
than harmonic). In fact the tree-level obstruction is already there: kappa^2 >= 5/256 (Lean N7), GUIDE kappa =
0.399, 0.373, 0.362. (G) is false in 5D at tree level; the route fails at M3-L1. This is the expected verdict
for 5D (no gap is expected in its weak phase) but it comes from the presentation, not from the physics.

**T4 (bare coupling zero).** At beta = 0 the Wilson law of the labels is product Haar (the change of
variables preserves Haar, 2073 L116). Then E_W[phi . psi] = E[phi] . E[psi] = 0 and every lower bound above is
zero. With rho = the physical Haar weights the cell factors are constant (f_x = 1 after normalization), so
d_x = 0, eps = 0 and the register is effectively one-dimensional: row 2045 L297 is recovered. The bounds are
continuous in beta and impose nothing at strong coupling.

## 8. What this does to form L, and the next step

- In row 2073's frame-loop presentation, with any product reference, the open-cell Schatten route cannot
  reach its own target ball at weak bare coupling (tree level, Theorem 3 (b)-(c)); nonperturbatively this
  needs only (CV). The cause is not the cubic or the order-g^2 term but the order-g^0 correlation between
  nested stage loops.
- The same mechanism applies to any diagonal presentation whose labels are local functions of the lattice
  field with this nesting (row 2073 (2) found the raw-copy analogue). An open-cell presentation can avoid it
  only if the free law is nearly a product over its packets. The candidate on file is row 2045 (8): finite-
  range Gaussian decomposition with independent auxiliary noises as registers (Brydges-Guadagni-Mitter,
  Bauerschmidt), where the tree-level cross-packet covariance is exactly zero. That presentation is not in C
  and needs gauge fixing and a compact-group treatment. GUESSED: there Lemma 1' would test the order-g
  cross-shell three-point function generated by the marginal cubic vertex, which has an O(1) coefficient at
  every scale; a nonzero value would give tail >= c g_{r_0}, the harmonic scenario of the brief. This is the
  natural next test if the committee keeps an open-cell route.
- Item 3 of the brief (retained spectrum of B_0) was not run: item 2 did not leave (G) alive.

## 9. Verification

- Lean 4.36.0 kernel, Mac mini, `~/.elan/bin/lean -j1 -M 4000 R2256Nest.lean` in
  "/Volumes/SANDISK SSD/lean-replay/r2256" (memory free 67 percent before the run). Exit 0, 0.55 s. File SHA-256
  bdb65b2be4a7b3c190a6338113c5882282dc1dfd0ba77e89aaf5531dc267c22e (identical on laptop and Mini). Plain
  `decide`, no native_decide, no sorry. Statements the kernel checked:
  N1 `edge_in_six`: the edge from (5,5,1,5) in direction 0 lies in exactly 6 plaquettes with base in the
  candidate box (each base coordinate equal to the edge's or one less); N2 `edge_in_one_of_square`: exactly
  one of them is among the four plaquettes of the 2 x 2 square with corner (5,5,1,5) (the note's (4,4,0,4)
  shifted by (1,1,1,1)); N3 `fine_chord`: anchors and parents of the fine square at (4,4,0,4) (one anchor, the
  right edge is the only chord); N4 `coarse_chord`: the same for the coarse square at coarse (2,2,0,2), and
  2 x (2,2,0,2) = (4,4,0,4); N5 `reflect_swaps`: 9 - 4 = 5 and 9 - 5 = 4; N6 `kappa_sq_4d`: 6*16 = 2*48;
  N7 `kappa_sq_5d`: 8*16*2 = 256; N8 `test_bound`: 1024*48 = 3*16384. `#print axioms`, verbatim, for all
  eight: "'<name>' does not depend on any axioms". Record: `cmteh-windowtool-opus/verification.txt`.
- Not machine-checked: Lemma 1, Lemma 1' (hand proofs; Lemma 1' cites Kotecky-Preiss as used in row 2045),
  Proposition 2 (P1)-(P4) (hand proofs; the numbers are confirmed by GUIDE-1 and GUIDE-3 to 4 digits), the
  shell-s tail extension (ARGUED), T2's phase claim (ARGUED), (CV) (OPEN).
- No other model has checked this note.

RESULT: (G) is false at tree level for every product reference in row 2073's frame-loop presentation
(class C, which contains the free, running-coupling and single-packet-marginal references). PROVED: an exact
decorrelation inequality (L1) and its local form (L1'), which bound the physical correlation between a
finest-shell packet and the rest by the last-shell residuals; and a tree-level, volume-uniform correlation
between a finest plaquette and the next-stage 2 x 2 loop (kappa >= 1/(4 sqrt3); test value >= sqrt3/128,
0.0433 numerically). Hence, to leading order in g, ||D_R||_16 has an R-independent positive lower bound (not
c/(1+r): stronger), and the target ball (1), (4) is unattainable at weak bare coupling for D >= 2. The
committee's marginal-matching mechanism fails at order g^0, before any cubic or g^2 term. T1 (U(1)) and T3
(5D) fail at the same leaf M3-L1 for the same non-physical reason; T4 reduces correctly; T2 must be caught at
M3-L3 but is moot here. Kill (K-a) is met for class C at tree level. First unproved step: (CV), a
volume-uniform lower bound E_W[phi_beta(P_1) . psi_beta(W)] >= gamma > 0 for the Wilson measure at vanishing
bare coupling (gamma > 3.13 eps_* for the ball statement), i.e. leading-order perturbation theory for one pair
of lattice-scale loops.
