lead: anthropic/claude-fable-5-2/medium mac-mini-worker
lease_until: 2026-12-01T00:30Z

# gap-wraph-fable (queue row 1938): the history part (WRAP-H) of lemma WRAP

Started 2026-11-30T12:30Z (date -u) at commit c8c7c124c, branch claude/ym4d-hard-route.
Author only; nothing here is checked. Labels: PROVED, CITED, ARGUED, GUESSED.

## 0. Plan

Target: (WRAP-H) of row 1934 (library/gap-wrap-fable.md section 4.1) as corrected by
check 1935: on the smaller torus T_m, Z_WR(T_m) <= (exp(hbar(m)) - 1) Z_NW(T_m), with
hbar(m) fixed before K and L^(4i) hbar(m) -> 0.

Steps, one per response, each appended here before the next:

1. Read row 1934 section 4, check 1935 section 5, reading 1936. Restate the target exactly.
2. Read CA-II Proposition 8.6 and Theorem 8.7 and the label sum (CA-I Def. 4.20, Thm 4.33).
3. Task (1): the conditional local floor (r2) for an arbitrary large-field region. Try to kill first.
4. Task (2): the majorant (r1) or a weaker priced majorant.
5. Task (3): WR => priced objects, sum, compare in the same exterior. Or a changed route.
6. Summary and RESULT line.

(sections follow as the work proceeds)

## 1. Reading done and what it changes (step 1, written 12:33Z)

Read in full: FINISH row 1938 (the brief), GOAL.md, `library/gap-wrap-fable.md` (row 1934),
`library/gap-wrap-fable-check-astra62.md` (check 1935), `library/gap-wrap-r1r2-read-luna.md` (reading 1936).
Read first-hand in the account (Sussman and Alpoge, with Claude and Codex as authors of their text; local copy
`~/ym4d-papers/sa-ca/theorem_0_complete_account_raw_II.tex`, CA-II): 106120-106660 (Definition of creations and
blobs, Proposition 8.6 and its route, Lemma "Peeling", Lemma "Blob chains", Theorem "Young labels and two-cell
decay"). Read in Balaban CMP 122b (`~/ym4d-papers/cmp122b.txt`, OCR) lines 1380-1700: (1.77)-(1.89).

Facts taken from that reading (CITED; none re-proved here):

- **(F1) The account already holds the Peierls chain argument, conditional on Proposition 8.6.** CA-II
  106291-106351 (Lemma Peeling, PROVED there from Prop. 8.6 and mass conservation): for pairwise distinct
  creation sites s, nu~(A and all E_s) <= nu~(A) * prod C_cr q_(j(s)), q_j = C_q exp(-c_q p_0(g_j)).
  CA-II 106353-106442 (Lemma Blob chains): a component present at level n that meets two n-cells at
  n-distance D contains N >= ceil(D/(2 C_G M R^_n)) distinct creations whose level-n blobs form a chain;
  given one cube, the next is one of at most (4 C_G M R^)^4 L^(4(n-j)) cubes of the step-j partition.
  CA-II 106444-106653 (Theorem Young two-cell, (d)): for components ALL of whose creations are young
  (age <= T_1(x_n) = R^(x_n) + T_0), nu~(some all-young component meets e and e') <= 2 eta^(J_0),
  eta <= q_n^(3/4) <= (1/2) exp(-kappa_c), J_0 = max(1, ceil(D/(2 C_G M R^_n))).
- **(F2) The entropy of an old creation is the unpriced object.** In the chain count each creation of age
  a = n - j costs entropy L^(4a) against the price q_j, and q_j improves only like
  exp(-c (log(x_n + lambda a))^(p_0)). So the chain sum converges for young creations only. The account's
  own statement for old ones is "Survival bound for long-lived creations. Proof outstanding" (CA-II 106818,
  index row 979 OUTSTANDING).
- **(F3) The account itself argues that the field-conditioned floor fails** (CA-II 106254-106270, "an
  indication and is not proved here"): with the exterior field in the small-field window but near its edge,
  the minimiser extension has interior curvature of order eps_k, far above the creation threshold of the
  next step, so a creation is likely. This is aimed at (r2) "for any exterior allowed by the label".
- **(F4) Balaban's per-region factor** CMP 122b (1.79)-(1.89): the bound (1.79) "holds for all large field
  regions, not only for the regions satisfying the conditions (i), (ii)"; the numbers kappa_j(Z) of (1.80),
  (1.85) carry y_0 A_1 p_0^2(g_(j+1)) (d'_(j+1)(Z_i) + 1) + 2 p_0(g_(j+1)) for each NEW region Z_i, and lose
  O(1) M^d R^d d'(S^n(Z)) per quiet step; d'_n(Z^(n-j)) <= L^(-(n-j)/2) d'_j(Z) (cmp122b.txt 1545-1560). This
  is an absolute operator-norm majorant (sup over the exterior function), not a relative statement.
- **(F5) Non-wrapping** (check 1935 section 2): containment in a closed coordinate cube of side s_j/4,
  s_j = l L^(K-j). The half-path picture of row 1934 is refuted there; (n1) is the quarter-side test.

Consequence for the plan. Tasks (1)-(3) of the brief are the content of CA-II Proposition 8.6 plus the old-
creation problem (F2). So the work splits into:
 (A) a conditional theorem: (Prop. 8.6 for all n) + region rules => bound on the (n1) part of WR, all ages;
 (B) the (n2) part;
 (C) Prop. 8.6 / (r2) itself: prove, or locate the failure (F3).

## 2. Region axioms and the creation bound (step 2; inputs, CITED with the reading risks stated)

Everything in Sections 3-5 is proved from the following inputs. None is proved here.

**Measure.** nu~ is the normalised measure on label histories h = h_K of one torus T: nu~(h) = m(h)/Z, m(h) the
mass of the term of h (CA-II Lemma "Conservation of mass along the history tree", 104465, PROVED there, under the
positivity dichotomy = CA-I Proposition 4.32, proof outstanding). So P_T(S) of row 1934 is nu~, and
Z_WR/Z = nu~(WR), h(T) = -log(1 - nu~(WR)).

**Sites.** A site is s = (j, box, kind): a level 1 <= j <= K, a cube of the step-j partition of that kind, and one
of n_kind kinds (CA-II 106092-106122). Cr(h) is the set of sites at which h has a creation. p(s) is the centre
of the cube of s in level-j lattice units; its tau-image for tau >= j is p_tau(s) := p(s) L^(-(tau-j)), a point of
the torus in level-tau units (side s_tau = l L^(K-tau)). dist is the maximum-norm distance on that torus.
Level-j partition cubes have side >= 1 in level-j units.

**(PEEL)** For every finite family W of pairwise distinct sites, nu~(W inside Cr(h)) <= prod over s in W of
rho_(j(s)), rho_j := C_cr q_j, q_j = C_q exp(-c_q p_0(g_j)). This is CA-II Theorem "Young labels", clause (b)
(106500-106507, proof 106586-106594), which the account proves from its Lemma Peeling, i.e. from
**CA-II Proposition 8.6 (proof outstanding)** and mass conservation. (PEEL) is the only probabilistic input.

**Region axioms.** For each history h and level tau there is a set Pres_tau(h) of present creations, inside
{s in Cr(h): j(s) <= tau}, and for s in Pres_tau a closed cube B_tau(s) (its blob), with:

- (G0) s in Cr(h), j(s) = tau => s in Pres_tau. If s in Pres_tau and j(s) < tau then s in Pres_(tau-1).
- (G1) p_tau(s) in B_tau(s), and every point of B_tau(s) is within a_tau of p_tau(s).
- (G2) The large-field region of h at level tau is LF_tau := union of B_tau(s), s in Pres_tau. Its components are
  its connected components; C_tau(Z) := {s in Pres_tau : B_tau(s) inside Z}.
- (G3) If s, s' in Pres_tau lie in one component at level tau and s in Pres_(tau+1), then s' in Pres_(tau+1) and
  they lie in one component at level tau+1.
- (G4) (healing) Let s in Pres_(tau0) and Pres_(tau0+1), W its component at level tau0. A predecessor of W at a
  level tau <= tau0 is a component W' at level tau with C_tau(W') meeting C_(tau0)(W). Then (a) or (b):
  (a) there is s'' in Cr(h) with level j'' in [tau0 - N_(tau0) + 1, tau0 + 1] that lies in one component with s
      at the level tau1 := max(j'', tau0);
  (b) for some tau in [tau0 - N_(tau0), tau0], some predecessor of W at level tau is contained in no cube of
      side sigma_tau.
  Moreover, if (b) fails and j'' = tau0 + 1 in (a), then dist(p_(tau1)(s''), p_(tau1)(s)) <= sigma_(tau0).
- (G5) 2 a_tau < sigma_tau; put delta_tau := sigma_tau/2 - a_tau > 0.

Sources and reading risks. (G1), (G2): CA-II region rule (a) (106124-106137) after CMP 122b section 1; in
Balaban's text S^(n-j)(box) is a cube inside the 31-layer enlargement of the M R_n-cube that contains the box
(cmp122b.txt 1535-1545, OCR partly illegible), which gives a_tau about 32 M R_tau. (G4) is the contrapositive of
Balaban's rule for the R operation: components with "(i) it is contained in a cube of the size 100 M R_k,
(ii) in the preceding N renormalization steps no new large field regions were created inside this component,
and the previous regions contained in it satisfy the condition (i) on the corresponding scales" are acted on by R
(cmp122a.txt 104-116), except those where the internal decomposition 1 = chi^(0) + (1 - chi^(0)) introduces a new
large field (cmp122a.txt 292-301); the account lists these internal functions among the kinds (CA-II
106098-106101), so such a choice is a site of level tau0 + 1. So sigma_tau = 100 M R_tau and (G5) reads
64 < 100. N = R_j in CMP 122b (cmp122b.txt 1524-1528). (G3): R acts on whole components and S(Z) of a
connected Z is connected. I read these passages in the OCR text only; that a healed component leaves the
large-field region of every later level, and the location clause of (G4), are my reading (ARGUED). The account's
own rules (b)-(d) (lifetime Delta(Z), merging, monotonicity) are not used.

**Not in the axioms:** any bound on ages. Old creations are allowed; Section 3 prices them.

## 3. Theorem SV: live cells of every age are priced (step 3; PROVED from (PEEL) and (G0)-(G5))

This is the survival statement the account leaves open (CA-II 106818, "Survival bound for long-lived creations.
Proof outstanding"), in a multi-point form and by another route than its (s1)-(s5): a recursion over levels with
two-fold branching, in place of a Kruskal tree with a truncation at N_dagger. No truncation is needed.

### 3.1 Parameters at a level t

Fix Lambda >= 1. For a level t let a, sigma, N (integer >= 1), delta > 0 be numbers (they may depend on t) and put

  r_0 := 2a + sigma L^N + sigma/2,   r := 2 r_0 + 1,   S := r + 1,
  k := the least integer >= 1 with delta L^k >= 2 Lambda r + 3 and L^(k+1) >= 2 Lambda,   A := N + k + 1.

**(PAR)** For every level t <= K these numbers can be chosen so that, for every level tau in [t - A, t]:
a_tau <= a, sigma_tau <= sigma, N_tau <= N, delta_tau >= delta, and r(tau) <= Lambda r(t), where r(tau) is the
number r chosen at level tau. (R varies with log g^(-2) only; I did not verify (PAR) for Balaban's R: ARGUED.)

Counts at level t: Lam_t := n_kind (A + 1) ((S + 2 r_0) L^A + 1)^4,
B_t := A ((S + 2a) L^A + 2 sigma L^A + 3)^4 ((sigma + 2a) L^k + 4)^4,
eta_t := Lam_t * max over j in [t - A, t] of rho_j,   etahat_t := max over tau <= t of eta_tau.

**(SM)** 4 B_t etahat_t <= 1 for every level t <= K. (A one-sided smallness condition on the coupling of the
same kind as the account's (8.6:eq-young-two-cell-1): L^(O(R)) times powers of M R against exp(-c_q p_0(g)).)

### 3.2 Definitions

A cell at level t is a subset c of the level-t torus of diameter <= S(t). G_t(c) is the event (set of histories)
that some s in Pres_t has dist(p_t(s), c) <= a_t. A cell that meets LF_t satisfies G_t, by (G1), (G2).
Cone_t(c) := {sites s : j(s) <= t, dist(p_t(s), c) <= r(t)}.

Witness trees. W_t(c) is defined by recursion on t as the set of the following formal trees:
- a leaf (s), for a site s with j(s) in [t - A, t] and dist(p_t(s), c) <= r_0;
- a node (t'', c_1, c_2; T_1, T_2), where t'' in [t - A, t - 1 - k], t'' >= 1, c_1 and c_2 are unit cells of the
  level-t'' lattice with dist(c_1, L^(t-t'') c) <= a L^(t-t'') + sigma L^(N+k) (the dilated cell),
  dist(c_1, c_2) <= (sigma/2 + a) L^k and dist(c_1, c_2) >= delta L^k - 2, and T_i in W_(t'')(c_i).
The weight w(T) is the product of rho_(j(s)) over the leaves of T. Psi_t := sup over cells c of the sum of w(T)
over T in W_t(c).

### 3.3 Lemma W (deterministic) — PROVED from (G0)-(G5), (PAR)

If h is in G_t(c), there is T in W_t(c) whose leaves are pairwise distinct sites, all in Cr(h) and in Cone_t(c).

Proof. Strong induction on t. Take s in Pres_t with dist(p_t(s), c) <= a_t <= a.

Case 0: t - j(s) <= A. T := leaf (s). Its site is in Cone_t(c) since a <= r_0 <= r.

Case 1: j(s) <= t - A - 1. Then s is in Pres_(t-1) by (G0). Apply (G4) with tau0 = t - 1; N_(tau0) <= N. Let W be
the component of s at level t - 1.

(1a) (b) fails. Then (a) gives s'' in Cr(h), j'' in [t - N, t], in one component with s at tau1 = max(j'', t-1).
If j'' <= t - 1: s'' is in C_(t-1)(W), and W, which is a predecessor of itself, lies in a cube of side
sigma_(t-1) <= sigma, so dist_(t-1)(p(s''), p(s)) <= sigma. If j'' = t the location clause gives the same at
level t. In both cases dist(p_t(s''), p_t(s)) <= sigma, so dist(p_t(s''), c) <= a + sigma <= r_0. T := leaf (s'').

(1b) (b) holds. Let tau be the LARGEST level in [t - 1 - N, t - 1] at which some predecessor W' of W lies in no
cube of side sigma_tau. Choose s_1 in C_tau(W') and in C_(t-1)(W); if tau = t - 1 then W' = W and we take
s_1 := s. If tau < t - 1, W lies in a cube of side sigma (maximality of tau), so
dist_(t-1)(p(s_1), p(s)) <= sigma and dist_tau(p_tau(s_1), p_tau(s)) <= sigma L^(t-1-tau) <= sigma L^N. (s is in
Pres_tau by (G0), since j(s) <= t - A - 1 < tau.)
W' is not inside the cube of side sigma_tau centred at p_tau(s_1), so some x in W' has
dist(x, p_tau(s_1)) > sigma_tau/2; x lies in a blob B_tau(s_3), s_3 in C_tau(W'), and by (G1)
dist(p_tau(s_3), p_tau(s_1)) > sigma_tau/2 - a_tau = delta_tau. The graph on C_tau(W') whose edges are pairs of
intersecting blobs is connected (otherwise W' would be the union of two disjoint non-empty closed sets). On a
path from s_1 to s_3 let s_2 be the first vertex with dist(p_tau(s_2), p_tau(s_1)) > delta_tau. Its predecessor
on the path is within delta_tau of p_tau(s_1) and its blob meets that of s_2, so by (G1)
  delta <= delta_tau < dist(p_tau(s_2), p_tau(s_1)) <= delta_tau + 2 a_tau <= sigma/2 + a.
Put t'' := tau - k, in [t - A, t - 1 - k].
 - If j(s_i) > t'' for i = 1 or 2: T := leaf (s_i). Its level is in [t - A + 1, t - 1], and
   dist(p_t(s_i), p_t(s)) <= (sigma L^N + sigma/2 + a)/L, so dist(p_t(s_i), c) <= r_0.
 - Otherwise s_1, s_2 are in Pres_(t'') by (G0). Let c_i be the unit cell of level t'' that contains
   p_(t'')(s_i). Distances at level t'' are L^k times those at level tau, so
   delta L^k - 2 <= dist(c_1, c_2) <= (sigma/2 + a) L^k, and dist(c_1, L^(t-t'') c) <= a L^(t-t'') + sigma L^(N+k).
   G_(t'')(c_i) holds (s_i itself). By induction there are T_i in W_(t'')(c_i) with distinct leaves in Cr(h) and
   in Cone_(t'')(c_i). T := node (t'', c_1, c_2; T_1, T_2).
   Disjoint cones: a site in both cones would give dist(c_1, c_2) <= 2 r(t'') <= 2 Lambda r, but
   dist(c_1, c_2) >= delta L^k - 2 >= 2 Lambda r + 1. So all leaves of T are distinct.
   Cone containment: for a site s° in Cone_(t'')(c_i),
   dist_(t'')(p(s°), p_(t'')(s)) <= Lambda r + 1 + (sigma/2 + a) L^k + sigma L^(N+k); dividing by
   L^(t-t'') >= L^(k+1) >= 2 Lambda gives dist(p_t(s°), p_t(s)) <= r/2 + 1/2 + (sigma L^N + sigma/2 + a)/L, hence
   dist(p_t(s°), c) <= a + (sigma L^N + sigma/2 + a)/L + r/2 + 1/2 <= r_0 + r/2 + 1/2 = r, because
   r = 2 r_0 + 1. (If t'' < 1 the first alternative holds, since every level is >= 1.) QED

### 3.4 Lemma PSI — PROVED from (PAR), (SM)

(i) The number of leaves (s) allowed at (t, c) is at most Lam_t; the number of triples (t'', c_1, c_2) is at most
B_t. (ii) Psi_t <= eta_t + B_t max over t'' < t of Psi_(t'')^2. (iii) Psi_t <= 2 etahat_t.

Proof. (i) For a level j = t - e, 0 <= e <= A, the centres p(s) of the allowed sites lie, in level-j units, in the
L^e-dilation of the r_0-neighbourhood of c, a set of diameter <= (S + 2 r_0) L^e; step-j cubes have side >= 1 and
disjoint interiors, so at most ((S + 2 r_0) L^e + 1)^4 of them have their centre there; times n_kind kinds and
A + 1 levels. For the triples: at most A levels; c_1 lies within a L^(t-t'') + sigma L^(N+k) of a set of diameter
<= S L^A, so in a set of diameter <= (S + 2a) L^A + 2 sigma L^A + 2; c_2 lies within (sigma/2 + a) L^k of c_1.
(ii) Split W_t(c) into leaves and nodes; the sum over nodes factorises into the two subtree sums.
(iii) Induction on t: Psi_t <= etahat_t + B_t (2 etahat_(t-1))^2 <= etahat_t (1 + 4 B_t etahat_t) <= 2 etahat_t;
at the lowest levels there is no admissible t'' and Psi_t <= eta_t. QED

### 3.5 Theorem SV — PROVED from (PEEL), (G0)-(G5), (PAR), (SM)

Let c_1, ..., c_m be cells at level t with pairwise distances > 2 r(t). Then
  **nu~( G_t(c_1) and ... and G_t(c_m) ) <= (2 etahat_t)^m.**
In particular nu~(a given cell meets LF_t) <= 2 etahat_t, at every level t <= K and for creations of every age.

Proof. On the event, Lemma W gives trees T_i in W_t(c_i) with leaves in Cr(h) and in Cone_t(c_i). The cones are
pairwise disjoint (a common site would give dist(c_i, c_i') <= 2 r). So the leaves of all the T_i together are
pairwise distinct sites of Cr(h). By the union bound over the tuples (T_1, ..., T_m) and (PEEL), the probability
is at most the sum over tuples of prod w(T_i) = prod over i of (sum over W_t(c_i) of w) <= Psi_t^m. QED

What is used and what is not. Positivity enters through nu~ >= 0 (union bound) and (PEEL). The branching step
converts "old and still present" into two separated present creations k levels earlier; the leaf entropy is
bounded because a leaf is always found within A levels and within r_0 of the cell. Remark (ARGUED): the event
"not healed" is used only through (G4); if the true rule has more exceptions, each must be added as a further
leaf or branch type.

## 4. The (n1) part of WR: a large-field component of large diameter (step 4; PROVED from Theorem SV)

### 4.1 Theorem DIAM

Fix a level t, with r = r(t), S = S(t), etahat = etahat_t of 3.1, and put Q := 2r + 1. Partition the level-t torus
into boxes that are products of intervals of lengths in [Q, 2Q) (possible when s_t >= Q); two boxes are adjacent
if they touch, so a box has at most 80 neighbours. Let F_t(D) be the event that some component of LF_t contains
two points at distance >= D. Assume 13122 etahat <= 1 and put theta_t := 80 (13122 etahat)^(1/81). Then

  nu~(F_t(D)) <= (s_t/Q)^4 theta_t^(n_D),   n_D := ceil(D/(2Q)) - 1.

Proof. Let Z be the component, x, y in Z with dist(x, y) >= D. The boxes that meet Z form a connected set under
adjacency (Z is connected and the boxes are closed). A shortest path in that set from the box of x to the box of
y is self-avoiding and has at least D/(2Q) - 1 boxes, since each box has diameter < 2Q; keep its first n := n_D
boxes b_1, ..., b_n. Scan them in order and select b_i if it is adjacent or equal to no box selected before; every
box is within one adjacency step of a selected one, a selected box has at most 81 boxes in its closed
neighbourhood, so m >= n/81 boxes are selected, and two selected boxes are separated by a third box in some
coordinate: their distance is >= Q > 2r. In each selected box choose a cell c_i of diameter <= S that meets Z;
cutting the box into products of intervals of length in [S/2, S] gives at most (4Q/S)^4 <= 9^4 = 6561 candidates
(Q = 2S - 1). Each c_i satisfies G_t (3.2), and the c_i are pairwise at distance > 2r. By Theorem SV the
probability for one choice of (path, cells) is at most (2 etahat)^m. There are at most (s_t/Q)^4 first boxes,
80^n paths, the selection is determined by the path, and 6561^m cell choices. So
nu~(F_t(D)) <= (s_t/Q)^4 80^n (13122 etahat)^m <= (s_t/Q)^4 80^n (13122 etahat)^(n/81). QED

Remark. The exponent 1/81 is crude (theta_t < 1 needs etahat < 80^(-81)/13122). It is a one-sided condition on
the coupling of the same form as (SM); a count along a chain at mutual distance exactly Q would improve it. Not
optimised.

### 4.2 Corollary N1 (the (n1) part of the wrapping histories)

Inputs beyond Section 2: (SHARP) for a component Y of level j, the set (Y^sharp)^(+1) of row 1934 (n1) lies in
the e_j-neighbourhood of Y (e_j a number of level-j units; I did not read the definition of Y^sharp in CA-I:
named input); (COMP) the large-field components of a label at level j to which (n1) refers are components of
LF_j, or regions of diameter <= sigma_j (the islands on which R has acted; see 5.1).
(UNI): there are numbers Qbar >= 1, ebar, thetabar < 1, fixed by (L, M, p, g), such that for every K >= K_0 and
every depth u = K - j >= 0: Q(j) <= Qbar L^(u/2), e_j <= ebar L^(u/2), sigma_j <= Qbar L^(u/2), theta_j <= thetabar.
(ARGUED: the scales are powers of R(g_j) times L^(O(R(g_j))), and R grows like a power of log(x_K + c u); the
prices improve with depth. Not verified against Balaban's constants.)

Let WR_1 be the set of labels for which (n1) fails at some level (non-wrapping = containment in a closed
coordinate cube of side s_j/4, check 1935 section 2). Put tt := l log(1/thetabar)/(8 Qbar) and assume
tt (sqrt(L) - 1) >= 4 log L + log 2 and l/4 > 2 ebar + 2 Qbar. Then for every K >= K_0

  nu~(WR_1) <= p_wr(l) := 2 l^4 thetabar^(-ebar/Qbar - 1) exp(-tt).

Proof. If (n1) fails at level j for a component Y, then (Y^sharp)^(+1) has two points at distance > s_j/4, so Y
has two points at distance >= D_j := s_j/4 - 2 e_j; by the assumption on l this exceeds sigma_j, so Y is a
component of LF_j by (COMP), and the label is in F_j(D_j). With u = K - j, s_j = l L^u:
n_(D_j) >= (l L^u/4 - 2 ebar L^(u/2))/(2 Qbar L^(u/2)) - 1 >= l L^(u/2)/(8 Qbar) - ebar/Qbar - 1. By Theorem DIAM,
nu~(WR_1) <= sum over u >= 0 of l^4 L^(4u) thetabar^(-ebar/Qbar - 1) exp(-tt L^(u/2)). The ratio of consecutive terms
is L^4 exp(-tt L^(u/2)(sqrt(L) - 1)) <= 1/2. So the sum is at most twice its first term. QED

## 5. The (n2) part of WR is empty for a smaller threshold (step 5; PROVED from the account's tree-length definition and (ISL))

### 5.1 Proposition N2 (deterministic)

Setting: CA-I Definition 1.5 "Tree domains and the tree length" (CA-I 945-984). At a level j: islands are
pairwise non-touching boxes, W their union; X in D^I (X a domain of D_j, X cap W a union of islands, X minus W
non-empty); T_X a tree attaining the relative length d_(j,W)(X); X^theta the union of the cubes of pi_j met by
T_X; d^theta(X) = d_j(X^theta) <= d_(j,W)(X) <= d_j(X); N(X^theta) <= c_d (d^theta(X) + 1), c_d = 2 * 3^4 = 162.
Inputs: (TREE) T_X meets every cube of X minus W (this is how CA-I 63394-63400 describes the relative length:
"the least length of a domain of D_l containing every cube of X outside W"); (CUBE) the cubes of pi_j have
side M in level-j units; (ISL) every island (live second-class region) has diameter <= sigma_j. (ISL) is
Balaban's condition (i) for the components on which R acts (cmp122a.txt 113; first and second class are
both classes of such components, cmp122b.txt 1189-1200), taken at the level where R acted; that the bound
persists at later levels in later units is my reading (ARGUED).

Claim. If X is contained in no closed coordinate cube of side s_j/4, then
  d_(j,W)(X) >= d^theta(X) >= (s_j/4 - 2 sigma_j)/(162 M) - 1.
In particular, with D_j = s_j/(4M) - 2 (row 1934) and D_j >= 4 sigma_j/M + 324: d^theta(X) >= D_j/324.

Proof. X is the union of X minus W, which lies in X^theta by (TREE), and of the islands inside X. X is connected,
the islands are pairwise non-touching and X minus W is non-empty, so every island inside X touches a cube of
X minus W, hence touches X^theta. X^theta is a connected union of N(X^theta) cubes of side M, so its diameter is
at most M N(X^theta) <= 162 M (d^theta(X) + 1). Hence diam(X) <= 162 M (d^theta(X) + 1) + 2 sigma_j. A set of
diameter <= s_j/4 lies in a closed coordinate cube of side s_j/4; so diam(X) > s_j/4, which is the claim. The
last line: (D_j + 2)/162 - 2 sigma_j/(162 M) - 1 >= D_j/162 - D_j/324 when D_j >= 4 sigma_j/M + 324. QED

### 5.2 Consequence for the split of row 1934

Replace (n2) of row 1934 (threshold D_j/2) by **(n2'): delta_S(X) >= D_j/324** for every wrapping X that carries
a boundary term at S, where delta_S is the term's guaranteed decay length (d_(j,Z) or d^theta, check 1935
section 2). By Proposition N2, (n2') holds for EVERY label once D_j >= 4 sigma_j/M + 324 at every level, whichever
of the two lengths is the guaranteed one. So with (n2') the wrapping histories are WR = WR_1, and no
probability estimate is needed for the boundary terms. This answers the point of check 1935 that a small
d^theta need not come with a long path of bad cubes: for a WRAPPING support it cannot be small at all.

Price in Theorem WT of row 1934 (term part): in its proof the boundary terms use delta_S(X) >= D_j/2; with (n2')
the same lines give C_b K_b exp(-c_b D_j/648) per root, so c_* becomes min(kappa/2, c_b/648). e(l) keeps its form
2 C_* exp(2 c_*) l^4 exp(-c_* l/(4M)) and L^(4i) e(l) + e(L^i l) -> 0 as before (PROVED as the same
implication; the count (BD-B), a gap named by check 1935, is untouched by this row). Theorem W and Corollary
W-cub of row 1934 do not depend on the threshold.

## 6. Theorem H: (WRAP-H) from Proposition 8.6; and the status of (r1), (r2) (step 6)

### 6.1 Theorem H — PROVED as an implication

Assume: (POS) = CA-I Proposition 4.32 (proof outstanding there), which makes nu~ a probability measure on labels;
**(PEEL)**, i.e. CA-II Proposition 8.6 for every n (proof outstanding there) through the account's proved Lemma
Peeling; the region axioms (G0)-(G5); (PAR), (SM), (UNI); (SHARP), (COMP); (ISL), (TREE), (CUBE). Define the
wrapping histories with (n1) of row 1934 and (n2') of 5.2, and let l = 2 L^m satisfy the two conditions of
Corollary N1 and D_j >= 4 sigma_j/M + 324 at every level. Then for every K >= K_0, on the torus T_m,

  **Z_WR(T_m) <= (exp(hbar(m)) - 1) Z_NW(T_m),   hbar(m) := -log(1 - p_wr(2 L^m)),**
  p_wr(l) = 2 l^4 thetabar^(-ebar/Qbar - 1) exp(-l log(1/thetabar)/(8 Qbar)).

hbar(m) is fixed by (L, M, p, g) through (Qbar, ebar, thetabar) before K, and L^(4i) hbar(m) -> 0 for every fixed
i (p_wr decays exponentially in l = 2 L^m). This is (WRAP-H) of row 1934 section 4.1 in the corrected form of
check 1935, for the split (n1), (n2').

Proof. WR = WR_1 by Proposition N2 and 5.2. nu~(WR_1) <= p_wr(l) by Corollary N1. With P := nu~(WR) =
Z_WR/(Z_WR + Z_NW) one has Z_WR/Z_NW = P/(1 - P) <= p_wr/(1 - p_wr) = exp(hbar) - 1. QED

Not equivalent to its hypothesis (rule "Equivalent is not progress"): Proposition 8.6 is a one-step, local,
conditional statement on every torus and every past; (WRAP-H) is one global probability on one torus. I see no
way from (WRAP-H) back to Proposition 8.6, and claim none. The reduction is to a statement the account
already names as open; this row adds no new analytic hypothesis, but it adds the geometric inputs of
Section 2 and the parameter conditions, which need a reading check.

### 6.2 What happened to tasks (1)-(3) of the brief

- Task (3) (from the actual event WR to priced objects, the sum, the comparison): DONE as Sections 3-5, in
  annealed form. The priced objects are creation sites; the price is (PEEL); the sum is the witness-tree sum
  (Lemma PSI) and the path sum (Theorem DIAM). No comparison "in the same exterior" is made or needed: WR is
  an event of the label alone, and (PEEL) conditions on past labels only.
- Task (2), the majorant (r1) with a factorised exterior: NOT proved and not used. Balaban's (1.79)-(1.89)
  (F4) is an operator-norm majorant with a supremum over the exterior function; reading 1936 stands.
- Task (1), the field-conditioned floor (r2) "for any exterior allowed by the label": NOT proved, and by the
  account's own indication (F3, CA-II 106254-106270) it should fail in the uniform form: an exterior field at
  the edge of the level-k window forces, through the maximum principle for the minimiser, an interior
  curvature of order eps_k, above the next step's creation threshold, so the conditional probability of a
  creation given that exterior is not small. I did not turn this into a proof (ARGUED, after the account);
  the exact threshold comparison eps_(k+1)/(C_B C_av L^2) versus eps_k is the account's.
  The point of this row is that (r2) in that form is not needed: the annealed Proposition 8.6 suffices.

### 6.3 What Proposition 8.6 itself needs (CITED; nothing proved here)

The account proves a reduction for the basic kind (CA-II Proposition "Reduction of creation rarity to a local
exponential moment", 106878-106990): under its hypotheses (i) (Balaban's bound of the block field by block
variables) and (ii) (the averaging energy inequality, "not proved here" for the non-abelian map),

  P(creations of basic kind at n cubes | h_k) <= exp(n (C_M n_box - theta_0 c'' p_0(g_(k+1))^2))

if the **local exponential moment** holds: < exp(theta_0 x_k sum_i A(U_k(V_k)) restricted to the enlarged cubes) >
<= exp(C_M n n_box) in the normalised measure of the parent term, uniformly in the past h_k (display
8.6:eq-exponential-moment-a, "is not proved"). So the open analytic core behind (WRAP-H) is:
 (E1) that exponential moment for an arbitrary past; (E2) hypothesis (ii); (E3) the kinds other than basic
 (fluctuation-field restrictions, chi^(0), chi^(1), the preparatory list).

One attack on (E1), stopped (GUESSED as a route, nothing proved). log < exp(theta X) > is convex in theta with
derivative < X >_theta, so (E1) follows from a first-moment bound < x_k A restricted to R >_theta <= C #cells(R)
in the tilted measures, theta <= theta_0: a local equipartition bound. A dilation of the gauge-fixed
small-field variables on R gives a virial identity whose boundary term has a sign if the small-field domain
is star-shaped in those variables. It stopped at three points: the minimiser U_k(V_k) is a non-local function
of V_k, so the dilation of the variables in R changes the action outside R; the plaquettes across the boundary
of R; star-shapedness for the non-abelian tests. Two cheaper routes fail: (i) bounding the tilt of the level-k
action by a tilt of the whole bare action of the block over-tilts the fluctuation variables and costs
exp(C L^(4k)) per cell; (ii) the chessboard estimate on the bare torus for the event "block field large in n
blocks" needs the ratio (all blocks large)/(all configurations) per block, i.e. a pointwise upper bound of
rho_k on all-large fields, which the account does not have (CA-I 61108-61112: only the integrated bound).
(FINISH has rows on virial identities for the band engine, e.g. VIR_K in rows 1818 and 1867; this use, a
local equipartition bound for (E1), I did not find on file: grep "exponential moment" below.)

## 7. Summary (step 7)

### 7.1 Answer

(WRAP-H) is not proved outright and not refuted. It is **reduced to the account's own open Proposition 8.6**
(CA-II, "Conditional rarity of simultaneous creations", proof outstanding), by a proof that prices large-field
components of every age:

1. **Theorem SV** (Section 3): from the annealed creation bound (PEEL) and Balaban's healing rule (conditions
   (i), (ii) of CMP 122a), any m cells of one level at mutual distance > 2r are simultaneously large-field with
   probability <= (2 etahat)^m. Old creations are included; the account's "Survival bound for long-lived
   creations" (proof outstanding, CA-II 106818) is not used and no truncation occurs.
2. **Theorem DIAM, Corollary N1** (Section 4): a large-field component of diameter >= D at level t has
   probability <= (s_t/Q)^4 theta^(D/(2Q) - 1); summed over the levels, the (n1) part of the wrapping histories
   has probability <= p_wr(l), exponentially small in l, uniformly in K.
3. **Proposition N2** (Section 5): with the threshold D_j/324 in place of D_j/2, condition (n2) holds for every
   label deterministically (a wrapping support has tree length >= D_j/324 because the islands are small). The
   term part of row 1934 keeps its form with c_* = min(kappa/2, c_b/648).
4. **Theorem H** (Section 6): Z_WR(T_m) <= (exp(hbar(m)) - 1) Z_NW(T_m) for every K >= K_0, hbar fixed before K,
   L^(4i) hbar(m) -> 0.
5. (r1) and the field-conditioned (r2) are not proved and not needed; (r2) in uniform form is expected to
   fail by the account's own mechanism (6.2). The open analytic core is the local exponential moment (6.3).

### 7.2 Labels

| Statement | Label |
|---|---|
| Lemma W, Lemma PSI, Theorem SV | PROVED (hand) from (PEEL), (G0)-(G5), (PAR), (SM); author only |
| Theorem DIAM, Corollary N1 | PROVED (hand) from Theorem SV, (SHARP), (COMP), (UNI) |
| Proposition N2; new constant c_* in Theorem WT | PROVED (hand) from CA-I Definition 1.5 (tree length), (TREE), (CUBE), (ISL) |
| Theorem H | PROVED as an implication from all of the above and (POS) |
| (PEEL) = CA-II Theorem Young labels (b) | CITED; rests on CA-II Proposition 8.6, proof outstanding in the account |
| (POS) = CA-I Proposition 4.32 | CITED; proof outstanding in the account |
| (G0)-(G5) | CITED from CMP 122a (conditions (i), (ii); chi^(0)) and CMP 122b section 1 via CA-II region rule (a); OCR text; the location clause of (G4) and "a healed component leaves LF" are ARGUED |
| (PAR), (SM), (UNI) | ARGUED (one-sided conditions on the coupling; slow variation of R); not verified with Balaban's constants |
| (SHARP), (COMP), (ISL), (TREE), (CUBE) | named inputs; (TREE), (CUBE) CITED from CA-I 945-984, 63394-63400; (SHARP), (COMP), (ISL) ARGUED |
| field-conditioned (r2) fails uniformly | ARGUED, after CA-II 106254-106270 ("an indication") |
| (r1) | open, not needed |
| local exponential moment (E1), (E2), (E3) | OPEN; virial route GUESSED |

### 7.3 What breaks if an input is wrong (ranked)

1. Proposition 8.6 false for adjacent cubes or for a non-basic kind: Theorem SV loses (PEEL) and everything
   after it. This is the one analytic input.
2. (G4): if a component that satisfies (i), (ii) and has no new creation can stay in the large-field region
   (for example as a second-class region that later merges with new creations without a site being recorded),
   Lemma W needs a further leaf type. I did not read how a second-class region re-enters the region at later
   levels (cmp122b.txt 1196-1200 only).
3. (ISL) at later levels: if a live second-class region can grow in later units, Proposition N2 needs
   its true diameter bound in place of sigma_j.
4. (UNI): if Q(j) grows faster than L^(u/2) in the depth u (it is M R L^(O(R)) with R = R(g_j)), the sum over
   levels in Corollary N1 must be redone; any bound Q(j) <= Qbar L^(c u) with c < 1 serves.
5. The constant 1/81 in theta_t makes (SM)-type smallness very strong (etahat < 80^(-81)/13122). It is a
   condition on g only; whether the calibrated first-passage coupling of the consumer satisfies it is the
   (ADM) question of check 1932, untouched here.

### 7.4 Not done

- No Lean file: the proofs are combinatorial and by hand; `ym4d-wraph/` was not created. No numeric job was run
  (none needed; the numeric lock was not taken).
- I did not read: CA-II Theorem 8.7 and its lemmas; the proofs of Lemma Peeling's inputs (mass conservation);
  CMP 122a beyond lines 96-132, 292-304, 1456-1480; CMP 122b beyond 1186-1216 and 1380-1700; the definition
  of Y^sharp; Balaban's relative length (1.67) itself (used through CA-I's description).
- (PAR), (SM), (UNI) are not verified for Balaban's R(g), p_0(g).
- Nothing here was checked by another model.

### 7.5 For the lead (ARGUED)

1. Check row for Sections 2-5: first the axioms (G3), (G4) against CMP 122a section 1 (PDF, not OCR), then
   Lemma W's case analysis.
2. Ladder TERM-cub: "open: WRAP-H" can become "open: CA-II Proposition 8.6 (all n, all kinds) + region-rule
   reading + (POS)"; (n2) is replaced by (n2').
3. Next lemma, if the owner wants the last link closed rather than cited: the local exponential moment
   (8.6:eq-exponential-moment-a) for an arbitrary past, together with hypothesis (ii) of the account's
   reduction and the non-basic kinds.
4. Theorem SV also gives the account's one-point live-cell bound for all ages from Proposition 8.6 alone
   (no removal domination, no translation covariance); that may serve rows that cite CA-II Theorem 8.7.

### 7.6 Rule 0a grep (run from the lane folder before calling anything new)

`grep -c -i` in `library/open-core.md` and `FINISH.md`: "creation rarity|rarity of simultaneous": 0 and 2 (rows
1936, 1938: the reading and this brief); "Proposition 8.6": 0 and 4 (same rows); "peeling": 0 and 4, "blob": 0
and 3 (rows 686, 687, 1458, 1936, 1938: readings and one check, none with a bound for old creations);
"survival bound|long-lived": 0 and 0; "witness tree|multi-point live|live cell": 0 and 0; "exponential moment":
0 and 2 (rows 1405, 1406: a moment under the restricted A law, a different object). `library/td2.md` and
`library/tp1.md` mention creation rarity as an input that is not sufficient alone ("persistence rather than
creation rarity alone", tp1.md 583); Theorem SV is the persistence statement derived from it, for the region
rules as read here. I did not search the PR branches (check 1935 did, for (WRAP-H) and wrapping polymer
bounds, with no hit).

### 7.7 Credits

Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text: the complete account (CA-II
Definition of creations and blobs, Proposition 8.6 and its routes R1-R3, Lemma Peeling, Lemma Blob chains,
Theorem Young labels, the survival route (s1)-(s5), the reduction to the exponential moment, the indication
against field conditioning; CA-I Definition 1.5 tree length, Theorem 4.20). Tadeusz Balaban, CMP 122 (1989)
175-202 and 355-392: the R operation, conditions (i), (ii), the operation S, (1.79)-(1.89). Row 1934 (Claude
Fable 5.2): the split and (WRAP-H); check 1935 (Codex gpt-6.2-astra): the quarter-side reading of (n1), the
correction of (n2), the requirement of an implication from the actual event; reading 1936 (Codex): the pointer
to Proposition 8.6.

RESULT: (WRAP-H) REDUCED, not closed. PROVED by hand as implications (author only, unchecked): Theorem SV (any m separated cells of one level are large-field with probability <= (2 etahat)^m, creations of every age included, from the annealed creation bound and Balaban's healing conditions (i), (ii)); Theorem DIAM and Corollary N1 (the (n1) wrapping histories have probability <= p_wr(l) = O(l^4 exp(-c l)), uniform in K); Proposition N2 (with threshold D_j/324 the boundary-term condition (n2) holds for every label, so no estimate is needed there); Theorem H: Z_WR(T_m) <= (exp(hbar(m)) - 1) Z_NW(T_m) with L^(4i) hbar(m) -> 0. OPEN: the single analytic input, CA-II Proposition 8.6 (proof outstanding in the account; its core is the local exponential moment 8.6:eq-exponential-moment-a for an arbitrary past, plus the non-basic kinds); the reading of Balaban's region rules behind axioms (G0)-(G5) and the parameter conditions (PAR), (SM), (UNI); inherited (POS) = CA-I Proposition 4.32. (r1) and the field-conditioned (r2) are not proved and not needed; (r2) is expected to fail uniformly. No Lean, no numerics.
