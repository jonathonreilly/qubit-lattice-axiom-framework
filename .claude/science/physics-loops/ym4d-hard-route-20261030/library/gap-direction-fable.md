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
- No numeric job was run. No numeric lock was taken. No Lean was written.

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
m a_j per lattice time step. So (EC) is this statement:

  (G) for infinitely many cutoffs K, the transfer operator of the infinite-volume Wilson
  SU(2) state at beta_K has no spectrum in (exp(-m a_K), 1) on the cyclic space of the
  positive-time local observables, with one m > 0 and a_K = L^(-K).

Since beta_K / (K log L) -> 11/(3 pi^2) (CITED: `PurIo.lean` L172-L176, L353-L356), (G)
is a lower bound on the lattice mass gap with the exact one-loop exponent,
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
   one scale: a factor below sqrt(2d) in the transmission norm of a layer, and a factor
   sqrt(2) from the plaquette floor. With the worst-case ceiling near 1 this cannot
   reach the upper end of (M) near 2.5 (GUIDE value, row 837). So (M) needs a tool that
   works on several scales at order-one coupling. No such tool is on file, and I found
   none in the literature notes (rows 1970, 1976).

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

**D3. The missing tool.** Name: a static annealed criterion for named observables, on
several scales. It has three parts.

- (T-a) *Carrier.* The quantity carried is the covariance of two named gauge-invariant
  observables, not the purity and not a gap.
- (T-b) *Environment.* Expectations of products of local functions of the field are
  bounded by chessboard constants. No independence and no supremum over exteriors is
  used.
- (T-c) *Transmission.* The response of a link to a far link is a sum over paths of
  products of rotation matrices, not of chord distances. This is the "vector-valued
  form of Lemma GF" that row 1858 names as not on file.

Its first buildable component is (T-c) for one plaquette: the exact second-order
response of the Wilson plaquette, as matrices. Section 6 builds it.

**D4. What I do not claim.** I do not claim that this line reaches the target. I do
not claim that (T-a) to (T-c) compose. The second component (a multi-scale step) is
not designed here.

