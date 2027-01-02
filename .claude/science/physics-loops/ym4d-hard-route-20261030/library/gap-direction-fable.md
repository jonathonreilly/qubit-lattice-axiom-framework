lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-12-01T12:06Z

# gap-direction-fable (row 1967): direction decision for the mass-gap lane

Started 2026-12-01T00:06Z at commit cc91bfc16. Worker: Claude Fable 5.2, high, Mac mini.
Research-stage working state. Nothing here is a public claim.

Labels: PROVED (argument written here in full), CITED (source and lines named),
ARGUED (argument given, a step is not written in full), GUESSED.

Credit: the consumer chain, the transfer operator and the lattice constructions are from
the account of Ethan Sussman and Levent Alpoge (with Claude and Codex). The
renormalization-group structure is Balaban's. Rows of FINISH.md are cited by number.

## 0. Reading log

- 00:06Z. File opened. No earlier run of this item is on the branch at cc91bfc16.
- 00:06Z to 00:28Z (date -u at both ends). Read in full: the brief (row 1967), `GOAL.md`,
  the header and the sections "Working efficiently" and "Rules" of `FINISH.md`,
  `library/gap-purity-crux-card.md`, `library/gap-band-ledger-opus.md`, the rows 1940 to
  1977 of `FINISH.md` (every RESULT and VERDICT text), `library/gap-crux-solve-fable.md`
  (row 1940), `library/gap-direction-astra62.md` L1-L262 (row 1968), section 8 of
  `library/gap-k3-tool-fable.md` (row 1942), Part 4 of
  `library/gap-purity-strategy-mine-fable.md` (row 1682), and the definition of
  `ExpClusters` in `lean/gapchain/GapChain/Stage0.lean` L208-L231.
- Read by RESULT line only: the nine earlier direction notes
  (`gap-direction-max.md` to `gap-direction9-fable.md`), `gap-avgcurv-max.md`,
  `gap-gamma2-astra.md`, `gap-novelty-opus.md`, `gap-strong-typical-fable.md`,
  `gap-annealed-opus.md`, `gap-purity-toy-first-fable.md`.
- Keyword counts over `library/*.md` (number of files that name the mechanism), run before
  any choice: step scaling 50, Luscher 130, small volume 89, vortex free energy 56,
  Tomboulis 136, 't Hooft 147, Mack-Petkova 105, Polchinski 46, Bauerschmidt 40,
  bootstrap 135, trace anomaly 38, electric flux 126, magnetic flux 110, twist eater 37,
  toron 105, finite-size criterion 43, Gopfert 36, monopole 111, Villain or heat-kernel
  action 276, instanton 55, theta = pi 29, Schrodinger functional 19, gradient flow 58,
  log-Sobolev 87, Langevin 155, large N 146, Knabe 40, Dobrushin-Shlosman 65, Lee-Yang 26,
  Chatterjee 114, sum of squares 74, Ozawa 1, intertwining 104, Helffer 36,
  Witten Laplacian 18, Bochner 49, Brascamp 44, semidefinite 168, Nishimori 12,
  stochastic localization 11, Fradkin 25, Higgs 121, Casimir 26, Migdal 88,
  hierarchical 57, computer-assisted 239, interval arithmetic 18, Positivstellensatz 0.
- 00:40Z. Sections 1 to 4 written (the target, what a proof must contain, the routes,
  the decision).
- 00:41Z. First float guide run under the numeric lock (Appendix A), memory free 67
  percent.
- 00:46Z. Sections 5 and 6 written (first lemma, kill tests, the proved component).
- 00:48Z. Second float guide run under the numeric lock (Appendix A.2). Section 7,
  the summary and the RESULT line written.
- 00:50Z. Own re-read of Sections 1 to 6; six wording corrections; the statement of
  Lemma D1 read at its source (`gap-shape-exercise-astra.md` L248-L267: 3 Var_h(f) <=
  int |grad f|^2 d nu_h on the unit sphere, for every h).
- 00:53Z. Late search for the component of Section 6 (rule 0a; I should have run it
  before Section 6, not after). It found the line itself on file: row 859
  (`gap-brainstorm-max.md` L277-L279 and L621-L625: "frustration bootstrap" with crux
  lemma (DIA), "covariant spectral edge", "chessboard for typical backgrounds"), row 936
  (`gap-cuttyp-max.md` Proposition M and Lemma W), C5 of `gap-invent-selective-max.md`
  L117-L119, and row 834's open inequality. Sections 4, 6, 7 and the summary were
  corrected to say so. Lemma FLOOR-C added.
- 00:55Z. Final corrections; the RESULT line rewritten. Run ends.
- Two float guide runs were made, each about a second, under the numeric lock. They
  are guides and carry no step. No Lean was written. All times are from date -u.

**Method note.** Row 1672 records that rows 1386 to 1672 used one method (write
candidates, then search the folder), and that the method returns the known table. I ran
the search above to obey rule 0a, and every mechanism I could name is on file. So this
note does not add a candidate list. It reads the target, derives what any proof must
contain, chooses on that basis, and then works on the first component.

## 1. The target, read first-hand

Three entries feed the kernel-checked consumer. All three are CITED.

- **(PUR-io)**, `library/gap-purity-crux-card.md` Section 1: for one admissible L, the
  calibrated M and g0, and one l with 1024 | l, the purity
  tr(P0 T^(2u)) / tr(P0 T^u)^2 is at least 457/625 at u = n/512 on every cube of side
  n = l L^k, at beta = betaAt L M k g0, for infinitely many k.
- **(CUB-SEED)**, `ym4d-term/GapChain/CubicSeed.lean` L144-L172 (row 1930):
  q^4 log Z(N^4) - log Z((qN)^4) <= (q - 1)/81 frequently along the calibrated cutoffs,
  N = n0 L^K, n0 even, q >= 256.
- **(EC)**, `lean/gapchain/GapChain/Stage0.lean` L228-L231, `ExpClusters L K nu m`: for
  every positive-time test combination Z, frequently in j, there is a C with
  latticeU (nu j) Z t <= C exp(-m t) for all t = (2n + 1) a_j, a_j = L^(-K j). The
  constant C may depend on j and on Z. The consumer is `massGap_of_expClusters`
  (`Stage2.lean` L588), used by both other entries (`Purity.lean` L131, `Final.lean` L62).

**Reading of (EC) (ARGUED, one step).** At a fixed cutoff j the state nu j is an
infinite-volume Wilson state at beta_j. With C free, the bound for all n says that the
reflected truncated autocorrelation of each smeared local observable decays at rate
m a_j per lattice time step. Since the transfer operator is positive, the spectral
measure of that observable then has no mass in (exp(-m a_j), 1). Consider this statement:

  (G) for infinitely many cutoffs K, the transfer operator of the infinite-volume Wilson
  SU(2) state at beta_K has no spectrum in (exp(-m a_K), 1) on the cyclic space of the
  positive-time local observables, with one m > 0 and a_K = L^(-K).

(G) implies (EC). (EC) is (G) read observable by observable, with the good cutoffs
allowed to depend on the observable. Since beta_K / (K log L) -> 11/(3 pi^2) (CITED:
`PurIo.lean` L172-L176, L353-L356), (G) is a lower bound on the lattice mass gap with the exact one-loop exponent,
m_lat(beta_K) >= m exp(-(3 pi^2/11 + o(1)) beta_K). This is on file in the box form
(CITED: `gap-crux-solve-fable.md` Section 2.1 item 3; `gap-mini-neutral2-fable.md`
L198). The form (G) has no box, no purity and no state count. (PUR-io) and (CUB-SEED)
are finite-box criteria for (G), through Theorem S.

## 2. What any proof must contain

Each item is forced by the target. Each is on file; I cite the row and do not claim it.

- **(N1) A confined box.** A seed forces at least 14.8 correlation lengths in the box
  (CITED: P1 of row 712, `gap-phys-seed.md` L29). A box in the account's range has levels
  at order 1/side, twisted or not (CITED: row 1940 Test B). So no statement inside the
  account's range feeds an entry. ARGUED there, and I agree.
- **(N2) The sharp rate.** (G) needs the exponent 3 pi^2/11 exactly. A gap bound with a
  larger exponent gives m = 0 in the limit.
- **(N3) Two zones of different kinds.** Between the release floor (inverse coupling above
  2^2800, CITED: row 1464, check 1467) and the proved exit (0.44 for effective actions,
  row 1912; 0.52 for the Wilson weight, row 1889) lie:
  - **(W), the weak zone.** The running is perturbative and the mechanism is known
    (Balaban; the account of Sussman and Alpoge). What is missing is a class that returns
    with an additive decrement, explicit constants and a floor far below 2^2800. Rows 1953,
    1959, 1962, 1963, 1969 (checks 1958, 1960, 1965, 1966, 1972) prove that no local
    certificate class returns. The class must be global.
  - **(M), the middle.** A compact window of effective couplings with no small
    parameter. Here the open content is the absence of a phase transition. The twins
    (TWIN, rows 1948 and 1953) show that weights within 2^(-369) of Wilson in sup norm
    have two Gibbs states. So the proof must read exact numbers of the law in the middle.
- **(N4) Typical, not worst case.** Every tool on file that takes a supremum over
  exteriors, tilts or backgrounds has a proved or measured ceiling: forest Dobrushin 1/3,
  vertex blocks 0.775, slabs 4 G_3 = 1.0109, curvature 17/9, the tilt-uniform covariance
  (refuted at GUIDE level at 2.5, row 970), Theorem WELL for sup-form block gaps (CITED:
  ledger Section 2.3). The annealed form exists as a conversion (Theorem AG, row 845) and
  stops at its input (SP-ext); row 1858 stops at (DEC).

**One remark of my own on the operator forms (ARGUED; I found no line on file that
states it in this form, and I do not use it below).** A Bakry-Emery or Witten-Laplacian
form of (G) at weak coupling must hide a cancellation at every order. On the lattice the
Ricci term of the group is of order 1 per link, which is a^(-2) in physical units. The
Hessian of the Wilson action at a typical field is beta d_A^* d_A plus the term
beta <F, [dA, dA]>, of order beta^(1/2) and with no sign. The true gap of the Langevin
generator is of order (m a)^2. So the positive curvature must cancel against the second
order effect of the indefinite term to all orders in the coupling, as a mass counterterm
does. A certificate in these variables can therefore work only at a coarse scale, after
the weak zone is crossed by a renormalisation group. It cannot replace (W).


## 3. The routes, set against Section 2

Written 2026-12-01T00:40Z. Every route is on file. The table says what each one needs
in the zones (W) and (M), and where it stopped. Chances are my own estimates (GUESSED);
they are not evidence.

| Route | Needs in (W) | Needs in (M) | Stopped at |
|---|---|---|---|
| K1, scale chain (row 1924) | a global returning class with additive decrement (GD-T-1)(b) | a block step at order-one coupling for a class of actions | (W): rows 1949-1972, only Balaban's representation is left, floor 2^2800. (M): no method; exit proved (row 1912), but entry carries no information (check 1964) |
| K2, transport in beta (row 708) | a level-rate bound with the sharp constant 3 pi^2/11 | any finite level rate | (VIR-band) open; kill test K2-TWIN (row 1927) |
| K3, seed certificate (row 1942) | the carrier, which is K1's class | a certificate for a class of actions | 2^97 amplitudes for the first target; (R-width): enclosure serves one action |
| Compactness (row 1017) | none stated | rigidity (LIOU) | Proposition NR: no rigidity on torus data |
| Marked cut (row 1968) | none stated | (14), stronger than (PUR-io) | closed in scope (rows 1975, 1977) |
| Typical exterior (rows 845, 1858) | not addressed | (SP-ext) or (DEC), a gap for all functions along a block dynamics | persistence of bad exteriors; gain guessed below 0.1 in beta |

Reading (ARGUED).

1. (W) and (M) are both in every route that reaches the consumer. No route removes
   either one. K2 merges them into one inequality, but its weak half is asymptotic
   scaling of every level and its middle half is the absence of a transition, so the
   merge is in the statement only.
2. (W) has a known mechanism and no feasible constants. (M) has no mechanism. So the
   zone that decides whether any route can close is (M).
3. In (M) the tools on file are of one kind: one block scale, with the exterior taken
   in the worst case (ceilings in the ledger, Section 2.3) or in the typical case
   (rows 845, 1858). Section 6 below proves a bound on what the typical case can gain at
   one scale: a factor at most sqrt 6 in the transmission norm of a layer, and a factor
   sqrt 2 through the plaquette floor. With the worst-case ceiling near 1 this cannot
   reach the upper end of (M) near 2.5 (GUIDE value, row 837). So (M) needs a tool that
   works on several scales at order-one coupling. The idea of one is on file (row 859,
   crux lemma (DIA); see D2). A proof of its step is not, and I found none in the
   literature notes (rows 1970, 1976).

## 4. Decision

**D1. No line has a first lemma that can be proved now and is not the seed.** I looked
for one from the target and found none. This agrees with rows 1597, 1672 and 1940. I do
not offer a new candidate.

**D2. The line with the best chance is the middle first, at a fixed order-one coupling,
aimed at the entry (EC), not at the purity.** Reasons:

- (M) decides (Section 3, item 2). Work on (W) has no consumer until (M) has a method.
- (EC) lets the prefactor depend on the observable. So clustering of named observables
  is enough for it. Row 1858 (its L112 and L132) set this class aside because it gives
  no gap for all functions and no seed. That objection holds for the purity entry. It
  does not hold for (EC). This is the one place where the target is weaker than the
  statements the lane attacked in the middle.
- A statement for named observables can be static. The annealed conversion of row 845
  needs a bound along a block dynamics, and stops at the persistence of bad exteriors
  in time. A static bound has no time. Its environment bounds can come from reflection
  positivity (chessboard constants are pressures of modified actions) and from Theorem
  GD of row 1949, at every coupling.
- The honest size of the chance (GUESSED): small. The tool does not exist. A fixed
  coupling is off the consumer's path until (W) is built. I choose this line because
  every other line needs the same tool, and this one states it in its weakest form.

**Match on file (found after Sections 5 and 6 were written; see the log at 00:53Z).**
This line is not new. It is the "frustration bootstrap" of row 859
(`gap-brainstorm-max.md` L277 and L621-L625, fourth of its top five), with its crux
lemma (DIA): for the O(4) spins of a layer in an SO(4) background, a bound on the
transported two-point function with a mass that grows with the disorder of the
background's loops at that scale, so that an area law at scale l gives one at scale 2l.
Row 859 also names the "covariant spectral edge" and the "chessboard for typical
backgrounds". The line was found again as C5 of `gap-invent-selective-max.md`, which
proposed no row on it. Row 936 wrote the exact law of a cut in this form and proved
Lemma W. Row 834 ends at "a nonlinear diamagnetic inequality, OPEN". I reached the
line from the target without these rows in front of me, so this is one more
independent arrival at it, not a candidate of mine. As far as I found, (DIA) was
never attacked as a proof row. What this row adds is the carrier (the entry (EC) and
named observables, in a static form) and the proved one-scale and linear pieces of
Section 6.

**D3. The missing tool.** Name: a static annealed criterion for named observables, on
several scales. It has three parts.

- (T-a) *Carrier.* The quantity carried is the covariance of two named gauge-invariant
  observables, not the purity and not a gap.
- (T-b) *Environment.* Expectations of products of local functions of the field are
  bounded by chessboard constants. No independence and no supremum over exteriors is
  used. (Row 859: "chessboard for typical backgrounds".)
- (T-c) *Transmission.* The response of a link to a far link is a sum over paths of
  products of rotation matrices, not of chord distances. This is the "vector-valued
  form of Lemma GF" that row 1858 names as not on file, and the "covariant spectral
  edge" of row 859.

Its first buildable component is (T-c) for one plaquette: the exact second-order
response of the Wilson plaquette, as matrices. Section 6 builds it.

**D4. What I do not claim.** I do not claim that this line reaches the target. I do
not claim that (T-a) to (T-c) compose. The second component, the multi-scale step, is
the crux lemma (DIA) of row 859. Its linear half is proved in 6.4 (Lemma FLOOR-C).
Its non-linear half is open, here as on file.

## 5. The first lemma of the line, and its kill tests

Written 2026-12-01T00:46Z (date -u).

**(M-1), stated exactly (OPEN; not proved here).** There are a rational beta_1 with
beta_1 > 1011/1000, an integer n_0 and a number m > 0 such that the following holds.
For the four-dimensional SU(2) Wilson law at beta_1 on every periodic torus with even
periods at least n_0, and for every pair of bounded gauge-invariant functions F, G of
the spatial links of one time slice with finite support,

  |Cov(F, G o tau_t)| <= C(F, G) exp(-m t)   for all t >= 0,

where tau_t is the shift by t time steps and C(F, G) does not depend on the torus.

Why this form.

- The threshold 1011/1000 lies above 4 G_3 = 1.0109, the proved ceiling of every
  exterior-uniform slab tool given the Frohlich-Simon-Spencer bound (CITED: ledger
  Section 2.3; rows 834, 857, 1867). So (M-1) is the first statement of its kind that no
  worst-case thin-block tool can reach. A statement just above the present edge 0.52
  would not test the tool: larger worst-case blocks may still reach it.
- It is a statement for named observables, the form (EC) reads (Section 1).
- It is not equivalent to the seed. The seed at beta_1 gives it through Theorem S. I
  know no converse: (M-1) has no state count and holds at one coupling only.
- It does not feed the consumer alone. It is the smallest output of the tool of D3.

Kill tests. A proof of (M-1) must fail at each of these, at a step that can be named.

- (k1) *Flat exterior.* With the spatial links of two neighbouring slices frozen at the
  identity, the time-like links between them are the three-dimensional O(4) model at
  coupling beta (Section 6.4), which has long-range order above 4 G_3 given the cited
  infrared bound. So no step may take a supremum over the spatial links of a layer.
- (k2) *TWIN and its variants* (rows 1915, 1948, 1953). At the coexistence weight there
  are two Gibbs states, and (M-1) fails. The proof must use a number of the Wilson
  weight at beta_1 that these weights do not have.
- (k3) *Wilson U(1) at weak coupling* (massless on the torus given (BRIDGE),
  `gap-u1-audit-opus.md`). The U(1) form of every proved step must stop before the
  conclusion.
- (k4) *Five dimensions.* The steps are the same in form. Their numbers must fail where
  the five-dimensional model has its bulk transition (a recalled GUIDE fact; a proof
  may not rest on it).
- (k5) *Spin twins* (SPIN, ANISO). They have no integrated spatial links. A proof must
  use the integration over the spatial links, not only the layer.
- (k6) *Griffiths regions.* A large torus has large regions where the layer is not
  frustrated (Remark G of Section 6.6). A proof may not claim a gap of the quenched
  layer that is uniform in the torus.

What changes with the outcome. If (M-1) is proved, the tool exists at one scale pair,
and the next unit is the same statement for a ball of effective actions (the middle of
route K1). If a second attack fails at the multi-scale step, the line is closed with
that step named, and the middle has no line at all.

## 6. First component: the transmission matrices of a plaquette and of a layer

Written 2026-12-01T00:46Z (date -u). Hand proofs, checked by no one. One float guide
run (Appendix A) compared Lemma HESS and Lemma SPEC with finite differences on 200
random plaquettes; the largest differences were 1.7e-8 and 1.4e-14. The run is a guide
and proves nothing.

### 6.1 Setting

SU(2) is the unit quaternions, S^3 in H = R^4, with <a, b> = Re(a conj(b)). The tangent
vectors at u are u xi, xi imaginary; the metric is that of the unit sphere, so Ric = 2.
For imaginary a, b: ab = -<a, b> + a x b. A plaquette p with links 1, 2, 3, 4 has
U_p = U_1 U_2 U_3^(-1) U_4^(-1), x_p = Re U_p = cos theta_p and Im U_p = v_p = sin
theta_p n_p, with theta_p in [0, pi] and |n_p| = 1. The action is S = -beta sum_p x_p.

### 6.2 Lemma HESS (the second variation of one plaquette). PROVED.

The form with its commutator part is on file (CITED: row 863,
`gap-crux-skeleton-max.md` L218-L226; row 1479, `gap-k2-signed-readout-fable.md` L242).
I restate it in transported coordinates because 6.3 needs them.

Vary each link along a geodesic, U_i(t) = U_i exp(t xi_i), xi_i imaginary. Put
g_1 = U_1, g_2 = U_2, g_3 = U_3^(-1), and

  a_1 = Ad(g_1) xi_1,  a_2 = Ad(g_1 g_2) xi_2,  a_3 = -Ad(g_1 g_2) xi_3,
  a_4 = -Ad(g_1 g_2 g_3) xi_4,   A = a_1 + a_2 + a_3 + a_4.

Each map xi_i -> a_i is an isometry of R^3. Then

  (d/dt)^2 x_p (0) = -x_p |A|^2 - 2 <v_p, sum_{i<j} a_i x a_j>.            (H1)

Equivalently, with the 3 x 3 matrix M_p = x_p 1 - [v_p]_x (where [v]_x b = v x b),

  (d/dt)^2 x_p (0) = -sum_i x_p |a_i|^2 - 2 sum_{i<j} <a_i, M_p a_j>.       (H2)

M_p has singular values |x_p|, 1, 1: it multiplies the axis n_p by x_p, and it turns the
plane orthogonal to n_p by the angle theta_p.

*Proof.* Moving each exponential to the left gives
U_p(t) = exp(t a_1) exp(t a_2) exp(t a_3) exp(t a_4) U_p. To second order the product of
the exponentials is 1 + t A + (t^2/2)(A^2 + sum_{i<j} [a_i, a_j]). For imaginary
quaternions A^2 = -|A|^2 and [a_i, a_j] = 2 a_i x a_j. For imaginary c, Re(c U_p) =
-<c, v_p>. This gives (H1). The curve is a geodesic of the product metric, so the left
side is the Hessian. For (H2), -Re(a_i a_j U_p) = <a_i, x_p a_j + a_j x v_p> =
<a_i, M_p a_j>, and M_p M_p^T = x_p^2 P + (1 - P), P the projection on n_p. QED

### 6.3 Lemma SPEC (the spectrum of the one-plaquette Hessian). PROVED.

I did not find this on file (searched "plaquette Hessian" and the files it returned).

Let Q_p(a) = x_p |A|^2 + 2 <v_p, sum_{i<j} a_i x a_j> on (R^3)^4, so that the Hessian of
the energy -x_p is Q_p. Its twelve eigenvalues are

  4 cos theta, 0, 0, 0      (variations along the axis n_p), and
  lambda_k = sin theta cot((theta + pi k)/4), k = 0, 1, 2, 3, each twice
                            (variations orthogonal to n_p).

The least eigenvalue is lambda_3 = -2 s (1 + s) with s = sin(theta/2) =
sqrt((1 - x_p)/2). It is negative for every theta > 0, and lambda_3 <= 4 cos theta.

*Proof.* Write a_i = s_i n + b_i with b_i orthogonal to n. Then
|A|^2 = (sum s_i)^2 + |sum b_i|^2, and <v, a_i x a_j> = sin theta <n, b_i x b_j>. Identify
the plane orthogonal to n with C so that <b, b'> = Re(conj(z) z') and
<n, b x b'> = Im(conj(z) z'). Then Q_p = cos theta (sum s_i)^2 + z^* H z, with H the
Hermitian 4 x 4 matrix H_ii = cos theta, H_ij = exp(-i theta) for i < j. The first part
has eigenvalues 4 cos theta, 0, 0, 0. For H take z_j = r^j. The sums of the geometric
series give (H z)_i = r^i [cos theta + (e^(i theta) - e^(-i theta) r)/(r - 1)] +
(e^(-i theta) r^5 - e^(i theta) r)/(r - 1). The last term vanishes when
r^4 = e^(2 i theta), that is r = exp(i phi), phi = (2 theta + 2 pi k)/4. Then the
bracket equals cos theta + sin(theta - phi/2)/sin(phi/2) = sin theta cot(phi/2). For
0 < theta < pi the four roots are distinct and differ from 1, so the four vectors are
independent. The cases theta = 0 and theta = pi (H = J and H = -J, J the all-ones
matrix) agree with the limits. A complex eigenvalue of H counts twice in the real form.
For k = 3: cot((theta + 3 pi)/4) = -cot(e/4) with e = pi - theta, and
sin e cot(e/4) = 4 cos^2(e/4) cos(e/2) = 2 c (1 + c), c = cos(e/2) = sin(theta/2).
The other transverse eigenvalues are larger, because cot decreases on (0, pi). Last,
lambda_3 <= 4 cos theta: for theta <= pi/2 the right side is not negative; for
theta > pi/2 the claim is 2c + 2c^2 >= 8c^2 - 4, that is (3c + 2)(c - 1) <= 0. QED

**Twin line (PROVED, one line).** For U(1) only the first family exists. So the U(1)
plaquette energy -cos theta_p has no negative Hessian direction while theta_p < pi/2,
and the SU(2) energy has one at every plaquette that is not flat, of size
beta (sqrt(2 (1 - x_p)) + 1 - x_p).

**Reading for the direction (ARGUED).** This is the lattice form of the spin term that
gives the sign of the one-loop coefficient. It has the sign that convexity methods
cannot use. A pointwise convexity argument (Bakry-Emery, Brascamp-Lieb, Bochner at a
point) is easier for the massless U(1) twin than for SU(2) at every field that is not
flat. So pointwise convexity cannot be the step that reads the group. The ceiling 17/9
of the curvature methods (row 1812, check 1819) is on file as a ceiling of the method;
Lemma SPEC says why no refinement of the same kind can be selective.

### 6.4 The layer (PROVED; the slab form is on file)

Fix two neighbouring time slices with spatial links A (lower) and B (upper), on a
spatial torus Z_n^3, n >= 3. Let u_x be the time-like link at x. The time-like plaquette
on the spatial bond (x, x + e_i) is A_(x,i) u_(x+i) B_(x,i)^(-1) u_x^(-1), so

  x_p = <u_x, R_(x,x+i) u_(x+i)>,   R_(x,x+i) w = A_(x,i) w B_(x,i)^(-1).

R_(x,y) lies in SO(4), and R_(y,x) = R_(x,y)^T. Each time-like link of the layer lies in
six plaquettes, all of this kind. So, given all other links, the law of the layer is

  mu_R(du) proportional to exp(beta sum_{bonds} <u_x, R_xy u_y>) prod_x sigma(du_x),

the O(4) model on Z_n^3 in the SO(4) connection R (CITED: Lemma S of row 825 and
Proposition SL of row 836, as quoted at `gap-blockcrit-opus.md` L283, give the layer law
as a three-dimensional model on S^3; I did not read row 825 itself. The form with the
SO(4) connection R_xy s = g s h^(-1) is (M3) of Proposition M of row 936,
`gap-cuttyp-max.md` L102-L105, written there for a cut, and "Lemma LAYER" in C5 of
`gap-invent-selective-max.md` L118). Put
(A_R psi)_x = sum_{y ~ x} R_xy psi_y on l^2(Z_n^3; R^4) and
<psi, Delta_R psi> = sum_{bonds} |psi_x - R_xy psi_y|^2. Then Delta_R = 6 - A_R, and

  the local fields are F = beta A_R u, exactly.                              (L1)

So A_R is the exact transmission operator of the layer. It is linear in the spins,
with rotation matrices as entries. The only non-linear step is the one-link law, which
is the von Mises-Fisher law with field F_x.

**Lemma ROT (PROVED).** Let a, b be unit quaternions with class angles alpha, gamma in
[0, pi]. The rotation w -> a w conj(b) of R^4 has eigen-angles alpha - gamma and
alpha + gamma (each plane once). The least distance of an eigen-angle to 2 pi Z is
|alpha - gamma|.

*Proof.* Conjugate a and b to exp(alpha i) and exp(gamma i). On H = C + C j the map
is z_1 + z_2 j -> e^(i (alpha - gamma)) z_1 + e^(i (alpha + gamma)) z_2 j, because
j e^(-i gamma) = e^(i gamma) j. Since alpha, gamma lie in [0, pi],
|alpha - gamma| <= alpha + gamma and |alpha - gamma| <= 2 pi - alpha - gamma. QED

So the holonomy of R around a spatial plaquette P is w -> A_P w conj(B_P), and the
layer is unfrustrated at P exactly when the two slices have the same plaquette trace
at P. Write D_P = |alpha_P(A) - alpha_P(B)| in [0, pi].

**Lemma CYC (PROVED; elementary).** On a cycle of N sites with fibres R^m and an
orthogonal connection of holonomy h, the form sum_b |psi_(b+) - R_b psi_(b-)|^2 has least
eigenvalue 2 - 2 cos(theta_min/N), theta_min the least distance of an eigen-angle of h
to 2 pi Z.

*Proof.* Put phi_k = (R_(k-1) ... R_1)^(-1) psi_k. The form becomes
sum_{k<N} |phi_(k+1) - phi_k|^2 + |phi_1 - h phi_N|^2. On an eigenvector of h with angle
theta this is the cycle Laplacian with twist e^(i theta), with eigenvalues
2 - 2 cos((theta + 2 pi j)/N), j = 0, ..., N - 1. QED

**Lemma FLOOR (PROVED).** Delta_R >= V_R as forms, with
V_R(x) = (1/2) sum_{P containing x} (1 - cos(D_P/4)). Also V_R(x) <= 3 (2 - sqrt 2).

*Proof.* Each bond lies in four spatial plaquettes, so
<psi, Delta_R psi> = (1/4) sum_P sum_{b in P} |grad_b psi|^2. Lemma CYC with N = 4 and
Lemma ROT bound the inner sum below by (2 - 2 cos(D_P/4)) sum_{x in P} |psi_x|^2. A
site lies in twelve plaquettes and D_P <= pi. QED

**Corollary BI (PROVED; a Bianchi inequality, a form of which is likely on file).**
Take psi = u in Lemma FLOOR, with |u_x| = 1:

  sum_{time-like p of the layer} (1 - x_p) >= sum_{spatial P} (1 - cos(D_P/4)).

**Lemma FLOOR-C (the floor at scale l; the linear half of (DIA)). PROVED.** Let C be
a finite family of simple cycles of the spatial lattice in which each bond lies in at
most M cycles. For a cycle c of length |c| let D_c = |alpha_c(A) - alpha_c(B)|, the
difference of the class angles of the Wilson loops around c in the two slices. Then

  Delta_R >= (1/M) sum_{c in C} (2 - 2 cos(D_c/|c|)) 1_c,

1_c the projection on the sites of c. For the family of all l x l squares (l below the
period), M = 4 l, a
site lies on 12 l of them, and for small angles the floor at x is about
(3/(16 l^2)) times the mean of D_c^2 over the squares through x.

*Proof.* <psi, Delta_R psi> >= (1/M) sum_c sum_{b in c} |grad_b psi|^2. The holonomy of R
around c is w -> A_c w conj(B_c), so Lemma ROT gives its least angle D_c, and Lemma
CYC with N = |c| bounds the inner sum below. A class angle does not depend on the base
point. A bond lies on the lower or upper side of l squares in each of two planes. QED

So the linear operator of the layer has a mass of order (loop mismatch at scale
l)/l. This is the statement (DIA) of row 859 for the linear model, with constants. It
does not bound the spins: above the one-site range of Theorem LAYER the layer is a
non-linear model, and a floor of order l^(-2) does not enter 3 - beta sigma(R) in a
useful way. The non-linear statement is open (row 834: "a nonlinear diamagnetic
inequality, OPEN").

### 6.5 Theorem LAYER (a vector-valued response bound). PROVED given Lemma D1.

On file: the idea of a criterion in the norm of the covariant adjacency (row 859,
`gap-brainstorm-max.md` L278), and its use through a cited theorem of Bauerschmidt and
Bodineau, with the condition beta (lambda_max - lambda_min) < 4 (row 936,
`gap-cuttyp-max.md` L177-L184; proof not re-read there). For a symmetric spectrum that
condition is beta sigma(R) < 2. The statement below is a direct proof of a Poincare
gap for beta sigma(R) < 3. I found no proof of it on file.

Lemma D1 (CITED: `gap-shape-exercise-astra.md` L266-L339; check
`gap-shape-check-opus.md` item 1, HOLDS): every law on S^3 with density proportional to
exp(<F, u>) has Poincare constant at least 3.

**Statement.** For every A, B and every n >= 3, the Langevin generator of mu_R on
smooth functions of the layer has spectral gap at least

  3 - beta sigma(R),   sigma(R) = sup spec A_R = 6 - inf spec Delta_R
                               <= 6 - min_x V_R(x).

For a flat pair (A, B) this is 3 - 6 beta. For a pair with D_P = pi at every P it is
at least 3 - 3 sqrt(2) beta.

*Proof.* Let L be the generator and H = -beta sum <u_x, R_xy u_y>. The integrated
Bochner identity on the product of unit spheres is
int (L f)^2 d mu_R = int [ sum_{x,y} |grad_x grad_y f|^2 + 2 |grad f|^2
+ Hess H (grad f, grad f) ] d mu_R. The Hessian of H has the diagonal blocks
<u_x, F_x> |xi_x|^2 and the off-diagonal part -beta <xi, A_R xi>, with the tangent
vectors read in R^4. Keep the terms x = y of the first sum. For fixed other spins,
g = f as a function of u_x obeys the Bochner identity on one sphere with the law
nu_x proportional to exp(<F_x, u>):
int [ |Hess g|^2 + 2 |grad g|^2 + <u, F_x> |grad g|^2 ] d nu_x = int (L_x g)^2 d nu_x
>= 3 int |grad g|^2 d nu_x, by Lemma D1 and the spectral theorem. The conditional law
of u_x under mu_R is nu_x. Summing over x and dropping the terms x != y,
int (L f)^2 >= 3 int |grad f|^2 - beta int <grad f, A_R grad f>
>= (3 - beta sigma(R)) int |grad f|^2. An eigenfunction of the gap lambda_1 then gives
lambda_1^2 >= (3 - beta sigma(R)) lambda_1. The bound on sigma(R) is Lemma FLOOR. QED

**Corollary DECAY (quenched decay in a frustrated layer). PROVED given Lemma D1.**
Let alpha > 0 with kappa_alpha = 3 - beta sigma(R) - 6 beta (cosh alpha - 1) > 0. Let f
and g be smooth functions of the layer spins in site sets X and Y at graph distance d.
Then |Cov_R(f, g)| <= exp(-alpha d) ||grad f||_2 ||grad g||_2 / kappa_alpha, with the
norms in L^2(mu_R).

*Proof.* Let -L phi = g - E g and omega = grad phi. Then Cov_R(f, g) =
int <grad f, omega> d mu_R. Differentiating the equation gives
(-L^(1) + 2 + Hess H) omega = grad g, with L^(1) the generator on one-forms. Let
w_x = exp(alpha rho(x)), rho the graph distance to Y. Pair the equation with w^2 omega.
The weights do not depend on the spins, so the diagonal terms are bounded below as in
the proof of Theorem LAYER, by 3 ||w omega||^2. The off-diagonal term is
-beta <w omega, (w A_R w^(-1)) (w omega)>. The symmetric part of w A_R w^(-1) has the
blocks R_xy cosh(alpha (rho(x) - rho(y))), and |rho(x) - rho(y)| <= 1 on a bond, so it is
at most sigma(R) + 6 (cosh alpha - 1) as a form. Hence
kappa_alpha ||w omega||^2 <= ||w omega|| ||w grad g||, and w = 1 on Y. Last,
|Cov_R(f, g)| <= ||w^(-1) grad f|| ||w omega||, and w^(-1) <= exp(-alpha d) on X. QED

**Proposition LIMIT (the most one scale can gain). PROVED. Part (a) is Lemma W of row
936 (`gap-cuttyp-max.md` L169-L176, stated there for degree 4), by the same trace
argument; I restate it for degree 6.**

(a) For every connection, the diagonal block of A_R^2 at a site is
sum_{y ~ x} R_xy R_yx = 6. So ||A_R|| >= sqrt 6. For even n the sign change
(-1)^|x| conjugates A_R to -A_R, so sigma(R) = ||A_R|| >= sqrt 6.

(b) The bound 6 - min_x V_R(x) of Lemma FLOOR is never below 3 sqrt 2.

So, for even n, frustration improves the transmission bound of a layer by a factor at
most sqrt 6 in any argument that reads sigma(R), and by at most sqrt 2 through the plaquette
floor. In Theorem LAYER the range of beta moves from 1/2 to at most 3/sqrt 6 = 1.2247,
and through the floor to at most 1/sqrt 2 = 0.7071.

**Twin line (PROVED by inspection).** Lemmas CYC and FLOOR, Theorem LAYER, Corollary
DECAY and Proposition LIMIT hold in the same form, with their own constants, for the
U(1) layer (spins on the circle, connection
e^(i (a - b)), D_P the difference of the two plaquette angles, Lemma D1 replaced by the
least Poincare constant of the tilted circle laws), and in every dimension, with 6
replaced by twice the dimension of the slice. So this component reads the
connection, not the group and not the dimension. By the card's twin test it is not a
gate instance. (C5 of `gap-invent-selective-max.md` says that the gain of the adjoint
hopping operator at a maximiser is zero for an abelian group. That is a different
operator. For the exact transmission operator A_R the U(1) layer has the same floor,
with D_P the difference of the two plaquette angles.)

### 6.6 What the component gives, and where it stops

- **Gives.** A response bound for a block in which the exterior enters through rotation
  matrices and can cancel. It is the L^2 form of the "vector-valued Lemma GF" of row
  1858 for the layer block. The frustration of a layer is a named field: the
  difference D_P of the plaquette class angles of two neighbouring slices.
- **Is weaker than the chord bound at a flat exterior.** Proposition SL of row 836
  gives the layer its own mixing for 6 beta/4 < 1, that is beta < 2/3. Theorem LAYER
  gives beta < 1/2 there. The loss is the constant 3 against 4. Theorem LAYER passes
  2/3 only when min_x V_R(x) > 3/2, and never passes 0.7071 through the floor.
- **A fully disordered exterior gains a factor near 1.34 (GUIDE, Appendix A.2).** For
  independent Haar slices A, B on tori of side 4 and 6 the run gave sigma(R) between
  4.32 and 4.47, against 6 for a flat pair and 2 sqrt 5 = 4.472 for a tree of degree 6
  (the value 2 sqrt 5 for Haar backgrounds is on file: `gap-brainstorm-max.md` L278).
  The plaquette floor captures almost none of it there (6 - min V_R was 5.96 to 5.99),
  because D_P reads only the difference of two class angles. So with typical exteriors
  Theorem LAYER holds about as far as the chord bound at a flat exterior, near 2/3.
- **Remark G (ARGUED).** On a large torus min_x V_R(x) is small with probability near
  one, because a finite-energy law has large regions with small D_P. So the quenched
  gap bound is not uniform in the torus for typical exteriors. A use of the layer bound
  must be local: decay of the kernel of the inverse of the form of Theorem LAYER between
  far sites, with the rare unfrustrated regions paid by their probability. That is the
  expansion for disordered systems with rare bad regions (Frohlich and Imbrie 1984;
  von Dreifus, Klein and Perez 1995; Bassalygo and Dobrushin 1986: recalled, not read
  for this note). There the disorder is independent. Here it is the field itself, and
  the bound on a product of bad events must come from reflection positivity. This is
  part (T-b) of the tool. It is not built.
- **Stops at one scale.** By Proposition LIMIT and the on-file ceilings, no one-scale
  form of this component reaches the upper end of the middle. The group and the
  dimension do not enter at one scale (twin line above). They can enter only when the
  step is repeated over scales, where the mismatch field D_c of the next scale is the
  output of this one. That step is (DIA) of row 859. Lemma FLOOR-C is its linear half.
  I have nothing for its non-linear half. This agrees with the advice at L141 of
  `gap-strong-typical-fable.md`.

## 7. What failed, and what is left

Written 2026-12-01T00:47Z (date -u).

**Attempts in this session that gave nothing (so that they are not repeated). Each
line is ARGUED; none is a proof.**

1. *A miracle inequality from convexity in the periods.* log Z is convex in each period
   (positive transfer in each direction). I looked for a quantity that is convex in a
   scale variable, has the one-loop sign as its initial slope, and whose growth is a
   seed. Separate convexity gives upper bounds on gaps only. The mixed second
   difference in two periods has no known sign (CITED: row 1682, Part 4, item 3).
2. *A continuation in beta.* The set of couplings with a strict seed on some box is
   open. Its radius at a box of side n is of order n^(-4) from the trivial derivative
   bound, and the radii sum to a finite length when the box doubles at each step. A
   radius that does not shrink is the level-rate bound (VIR) of route K2. Nothing new.
3. *An operator sum-of-squares certificate for the Langevin gap* (row 1682 names the
   class). By the remark in Section 2 it cannot work at weak coupling without a
   renormalisation group, and by Lemma SPEC its pointwise form is against the group.
   At a fixed order-one coupling it is a strong-edge tool with no carry.
4. *A static coupling by disagreement.* With total variation it loses far more than the
   chord bound (the one-link price is of order 1 where the chord price is beta/4). With
   chord or tangent couplings it needs a bound along a dynamics, which is row 845.
5. *The layer bound at the first lemma.* Theorem LAYER cannot reach beta_1 > 1011/1000:
   its range ends at 0.7071 through the floor and at 1.2247 for any connection, and a
   layer with sigma(R) below 2.97 at every late size is not to be expected (Remark G).

**What is left, in order.**

- (O1) The multi-scale step of the tool of D3: the non-linear half of (DIA) of row
  859. In the terms of Section 6: for the O(4) layer above its one-site range, a bound
  on the two-point function between sites at distance l in terms of the mismatch field
  D_c at scale l, of the size that Lemma FLOOR-C gives for the linear model. Three
  proved constraints on any proof: it is the step that must read the group and the
  dimension (twin lines of 6.3 and 6.5); it is not a pointwise convexity step (Lemma
  SPEC); it is not a one-scale transmission bound (Proposition LIMIT). I did not
  attack it. Row 936 names a necessary statement of the same kind for a cut, (OD),
  the decay of the replica overlap, and leaves it open (`gap-cuttyp-max.md` Section 6).
- (O2) Part (T-b): a chessboard bound for products of local functions of the
  frustration field D_P under the Wilson law, with constants. Its events are symmetric
  under the reflection that exchanges the two slices, so the estimate has the standard
  form. Not written. It has no consumer until (O1) exists.
- (O3) (M-1) itself.
- (O4) (W), unchanged: (GD-T-1)(b) with a global class.
- Open as before: (PUR-io), (CUB-SEED), (EC).

**For the lead (ARGUED).**

1. This is the tenth direction row. It finds, as rows 1597, 1672 and 1940 did, that no
   proof row on the crux has a first lemma that can close. The line it picks is on file
   (row 859). The new content is small: the reading that (EC) accepts named observables
   (so the objection of row 1858 does not bind that entry), Lemma SPEC, the exact
   mismatch field with Lemmas FLOOR and FLOOR-C, and Theorem LAYER with Corollary
   DECAY as written proofs.
2. A check of Section 6 is cheap (five short proofs and one cited lemma). It is worth
   doing only if the lead wants Theorem LAYER as the vector-valued block response for a
   later row. It moves no endpoint: its best range, 0.7071, needs a frustration that a
   large torus does not have, and the edge on file is 0.52 by other means.
3. I advise against a lane on (O2) or (M-1) now. The unit that would change the
   picture is (O1). As far as I found, (DIA) was named three times (row 859, C5 of
   `gap-invent-selective-max.md`, and here) and attacked as a proof row never; rows
   834, 845, 936 and 1858 attacked neighbouring forms (a single-site slab bound, a
   dynamic annealed gap, a typical cut gap, a chord criterion). If the lead opens one
   row on it, the brief should ask for one estimate only: the two-point function of
   the O(4) layer at one scale l > 1 above the one-site range, bounded through the
   field D_c, with the U(1) twin and the flat exterior as written kill tests. If that
   row returns no estimate, the middle has no line, and the honest product is the one
   row 1940 named: existence, plus the gap as a kernel-checked implication from one
   inequality.
4. A process slip of mine: I ran the search for the component after I had written it,
   and so re-derived the layer form and Lemma W before I found rows 859 and 936. The
   text now cites them. The time lost was about ten minutes.

## Appendix A. The guide run (float; not a proof step)

Run under the numeric lock (holder gap-direction-fable-1967, acquired and released
2026-12-01T00:41Z), memory free 67 percent, about one second. It compares the
finite-difference Hessian of x_p in the transported frame with (H2), and the
eigenvalues of the matrix of (H2) with Lemma SPEC, on 200 random plaquettes (seed 7).
Output: 1.66e-08 and 1.38e-14. Script, to rerun with python3 and numpy:

```python
import numpy as np
rng = np.random.default_rng(7)
def qmul(a, b):
    a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
    return np.array([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2,
                     a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0])
def qinv(a): return np.array([a[0], -a[1], -a[2], -a[3]])
def qexp(v):
    n = np.linalg.norm(v)
    return np.array([1.0, 0, 0, 0]) if n < 1e-300 else np.concatenate([[np.cos(n)], np.sin(n)*v/n])
def rand_u():
    v = rng.normal(size=4); return v/np.linalg.norm(v)
def xp(U, xi, t):
    g = [qmul(U[0], qexp(t*xi[0])), qmul(U[1], qexp(t*xi[1])),
         qinv(qmul(U[2], qexp(t*xi[2]))), qinv(qmul(U[3], qexp(t*xi[3])))]
    return qmul(qmul(g[0], g[1]), qmul(g[2], g[3]))[0]
def Ad(g, v): return qmul(qmul(g, np.concatenate([[0.0], v])), qinv(g))[1:]
def cr(v): return np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
e1 = e2 = 0.0
for trial in range(200):
    U = [rand_u() for _ in range(4)]
    g1, g2, g3 = U[0], U[1], qinv(U[2])
    Up = qmul(qmul(g1, g2), qmul(g3, qinv(U[3]))); x = Up[0]; v = Up[1:]
    G = [g1, qmul(g1, g2), qmul(g1, g2), qmul(qmul(g1, g2), g3)]; sg = [1, 1, -1, -1]
    def f(c):
        return xp(U, [sg[i]*Ad(qinv(G[i]), c[3*i:3*i+3]) for i in range(4)], 1.0)
    H = np.zeros((12, 12)); h = 1e-4; E = np.eye(12)
    for i in range(12):
        for j in range(i, 12):
            H[i, j] = H[j, i] = (f(h*(E[i]+E[j])) - f(h*(E[i]-E[j]))
                                 - f(h*(E[j]-E[i])) + f(-h*(E[i]+E[j])))/(4*h*h)
    M = x*np.eye(3) - cr(v); P = np.zeros((12, 12))
    for i in range(4):
        for j in range(4):
            P[3*i:3*i+3, 3*j:3*j+3] = -(x*np.eye(3) if i == j else (M if i < j else M.T))
    e1 = max(e1, np.abs(H - P).max())
    th = np.arccos(np.clip(x, -1, 1))
    pred = sorted([-4*np.cos(th), 0, 0, 0]
                  + [-np.sin(th)/np.tan((th + np.pi*k)/4) for k in range(4)]*2)
    e2 = max(e2, np.abs(np.array(sorted(np.linalg.eigvalsh(P))) - np.array(pred)).max())
print(e1, e2)
```

### A.2 Second guide run (float; not a proof step)

Run under the numeric lock (same holder, acquired and released 2026-12-01T00:48Z),
about two seconds. On spatial tori of side 4 (three laws of the links: Haar, and the
identity perturbed at scale 0.3 and 1.0) and side 6 (Haar) it builds A_R from random
slices A, B, and checks: Delta_R - V_R has no negative eigenvalue (least values found:
1.56, 0.59, 1.41, 1.41); Corollary BI on twenty random spin fields per case (it held
with a large margin); sigma(R) = 4.32, 5.37, 4.49, 4.47 against sqrt 6 = 2.449. The
script follows the definitions of 6.4 line by line: R_xy as the 4 x 4 matrix of
w -> A w conj(B), A_R as the block adjacency, D_P from the class angles of the two
plaquette holonomies, V_R(x) = (1/2) sum over the twelve plaquettes at x of
1 - cos(D_P/4), numpy `eigvalsh` for the spectra, seed 11.

## Summary

**Decision.** From the target, the open content is two statements of different kinds:
(W), asymptotic scaling with an explicit floor, and (M), the absence of a transition
across a compact window of order-one couplings. Every route on file contains both. (W)
has a mechanism and no feasible constants. (M) has no mechanism, so (M) decides. I
found no line whose first lemma can be proved now and is not the seed (D1). The line
with the best chance is the middle first, aimed at the entry (EC) for named
observables, by a static annealed criterion on several scales (D2, D3). This line is
on file as the "frustration bootstrap" of row 859, with crux lemma (DIA); it was never
attacked as a proof row. The tool does not exist. Its chance is small (GUESSED).

**First lemma, stated exactly: (M-1)** of Section 5, exponential decay of the time
covariance of named gauge-invariant observables at one rational coupling above
1011/1000, uniform in the torus. OPEN. Six kill tests are listed there.

**Built (hand proofs, unchecked; two float guide runs).**

| Item | Statement | Label |
|---|---|---|
| Reading of (EC) | (G), a lattice gap of order a_K at infinitely many cutoffs, implies it; (EC) is (G) read observable by observable, so decay for named observables with one rate suffices | ARGUED from the Lean definition (CITED) |
| Lemma HESS | second variation of a plaquette in transported coordinates; the pair matrix M_p has singular values abs(x_p), 1, 1 | PROVED; the form is on file (rows 863, 1479) |
| Lemma SPEC | the twelve eigenvalues of the one-plaquette Hessian: 4 cos theta, 0, 0, 0 and sin theta cot((theta + pi k)/4) twice each; least value -2 s (1 + s), s = sin(theta/2); the U(1) twin has no negative direction below pi/2 | PROVED; not found on file |
| Lemmas ROT, CYC, FLOOR | the layer of time-like links is the O(4) model in an SO(4) connection R (on file: rows 825, 936); it is frustrated at P exactly by D_P, the difference of the plaquette class angles of the two slices; Delta_R >= V_R | PROVED; elementary; the field D_P not found on file |
| Lemma FLOOR-C | the same floor for any family of cycles: a mass of order (loop mismatch)/l at scale l for the linear layer operator; the linear half of (DIA) of row 859 | PROVED |
| Corollary BI | sum over the layer of (1 - x_p) >= sum over P of (1 - cos(D_P/4)) | PROVED |
| Theorem LAYER | the quenched layer has Langevin gap at least 3 - beta sigma(R), sigma(R) <= 6 - min V_R | PROVED given Lemma D1 (CITED, checked on file); the criterion is on file as an idea (row 859) and through a cited theorem with the range beta sigma < 2 (row 936) |
| Corollary DECAY | exponential decay of quenched layer covariances at rate alpha when 3 - beta sigma(R) - 6 beta (cosh alpha - 1) > 0 | PROVED given Lemma D1 |
| Proposition LIMIT | sigma(R) >= sqrt 6 for every connection; the floor bound is never below 3 sqrt 2 | PROVED; part (a) is Lemma W of row 936 |

**What these show.** Theorem LAYER is an L^2 form of the vector-valued block response
that row 1858 named as missing, for the layer block, and a written proof of the
"covariant spectral edge" of row 859. It reads the connection only: it
holds verbatim for U(1) and in every dimension, so it is not a gate instance. One
scale gains a factor at most sqrt 6, and about 1.34 for a fully disordered exterior
(GUIDE). So no one-scale form reaches (M-1). Lemma SPEC shows that pointwise convexity
is easier for the massless U(1) twin than for SU(2), so it cannot be the step that
reads the group.

**Not done.** The non-linear half of (DIA), which is the multi-scale step (O1), was
not attacked. Part (T-b) is not written.
(M-1) is not proved. No Lean was written; nothing here is a proof step by computation.
I read the nine earlier direction notes by their RESULT lines only, and the matches in
Section 0 come from keyword counts, so a count shows that a mechanism is named on
file, not that I read its attack. Lemma D1 is cited from its row and check; I did not
re-derive it. The physics values 2.5 (upper end of the middle) and the five-dimensional
transition are recalled GUIDE values and carry no step.

**Credits.** The consumer, the release, the transfer operator and the account are the
work of Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their
text, on Balaban's renormalisation group method. Lemma D1 is from row
`gap-shape-exercise-astra` (gpt-6-astra), checked by Claude Opus. The slab form of the
layer is Lemma S of row 825 and Proposition SL of row 836 (Claude Opus). The
one-plaquette Hessian with its commutator part is row 863 (Claude Fable). The naming of
the vector-valued response as the missing piece is row 1858 (Claude Fable). The
frustration bootstrap, its crux lemma (DIA), the covariant spectral edge and the
chessboard for typical backgrounds are ideas of row 859 (Claude Fable and Claude
Opus). The cut law with its SO(4) connection and Lemma W are row 936 (Claude Fable).
The open nonlinear diamagnetic inequality is row 834 (Claude Opus). The
infrared bound behind the ceiling 4 G_3 is due to Frohlich, Simon and Spencer. The
integrated Bochner identity is Bakry and Emery's; the weighted covariance estimate
follows Helffer and Sjostrand.

RESULT: NOT SOLVED; no entry proved or refuted, no band endpoint moved. Direction: every route contains (W) (asymptotic scaling with an explicit floor) and (M) (no transition across a compact order-one window); (M) decides; no line has a first lemma provable now that is not the seed; the best chance is the middle first, aimed at (EC) for named observables by a static annealed multi-scale criterion. That line is on file as the frustration bootstrap of row 859 (crux lemma (DIA)), never attacked as a proof row; the tool does not exist. First lemma stated: (M-1), decay of named covariances at one coupling above 1011/1000, with six kill tests; OPEN. PROVED by hand (unchecked): Lemma SPEC (exact spectrum of the one-plaquette Wilson Hessian, least eigenvalue -2s(1+s), s = sin(theta/2); the U(1) twin has no negative direction below pi/2, so pointwise convexity cannot read the group); Lemmas ROT, FLOOR, FLOOR-C (a layer is frustrated exactly by the mismatch D_c of Wilson-loop class angles of neighbouring slices; the linear layer operator has a mass of order D_c/l at scale l, the linear half of (DIA)); Theorem LAYER with Corollary DECAY (given Lemma D1: quenched Langevin gap at least 3 - beta sigma(R), with decay); Proposition LIMIT (one scale gains at most sqrt 6, part (a) is Lemma W of row 936; about 1.34 at a fully disordered exterior, GUIDE). All of these hold for U(1) and in every dimension in the same form, so none is a gate instance. OPEN: the non-linear half of (DIA) (not attacked), (T-b), (M-1), (W), (PUR-io), (CUB-SEED), (EC).
