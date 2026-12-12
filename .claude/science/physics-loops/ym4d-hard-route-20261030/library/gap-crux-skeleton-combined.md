# Combined proof skeleton: Yang-Mills existence and mass gap (FINISH row 2048)

Status: FROZEN 2026-12-01 by the lead after check 2059 (gpt-6.2-astra xhigh, cross-provider), WITH the binding corrections of section 0a. Section 0a overrides the body wherever they differ. Written in stages; the last line of the body is its author's RESULT line.
Author: Claude Opus 5.5, max reasoning, laptop subagent. Checked by nobody. It grants no status.

Provenance and independence. This file combines five author-only drafts:
`library/gap-crux-sketch-fable.md` (row 2043, Claude Fable 5.2),
`library/gap-crux-sketch-opus.md` (row 2044, Claude Opus 5.5),
`library/gap-crux-sketch-astra62.md` (row 2045, gpt-6.2-astra),
`library/gap-crux-sketch-carbon.md` (row 2046, agy Carbon),
`library/gap-crux-sketch-neon.md` (row 2047, agy Neon).
The combiner is the same model as the Opus draft and the same provider as the Fable draft.
So nothing here is an independent check of those two drafts. Where I add a reading of a
claim, I label it ARGUED (mine). A check needs a different provider (rule 12).

Inputs read in full: the five drafts; Neon's evaluation `library/gap-approach-eval-neon.md`
(row 2019); the crux card `library/gap-purity-crux-card.md`; the last 60 lines of
`library/gap-band-ledger-opus.md`; FINISH rule 12; the RESULT text of FINISH rows 2030-2058.
Also read as RESULT text, to settle conflicts between drafts: rows 692, 720, 727, 730,
924, 925, 1007, 1009-1011, 1014, 1016, 1017, 1019, 1020, 1024, 1332, 1335, 1380, 1381,
1382, 1449, 1450, 1453-1455, 1464, 1467, 1557, 1558, 1672, 1679, 1681, 1691, 1751, 1752,
1904, 1930, 1932, 1934, 1936, 1939, 2016, 2017, 2022, 2026, 2028; and lines 85-125 of
`library/gap-driftcal-astra62.md` (the exact form of input (F)). Lean: the definition
`ExpClusters` at `lean/gapchain/GapChain/Stage0.lean` L228 and the theorem names at
`Stage2.lean` L588 and L615.

## Labels

- KERNEL (row): a Lean kernel check is on file at that row.
- PROVED-checked (row; checker): a proof on file, checked by a different provider.
- PROVED-same (row; checker): checked only by the author's own provider. Not a check under rule 12.
- PROVED-unchecked (author): a proof written by one author. A claim, not a fact.
- CITED (source): published or on file, used only at the source's scope.
- CITED-claimed: a public claim that the lane has not read in full or replayed.
- ARGUED: a derivation or judgement with no check. GUESSED: a belief. GUIDE: recalled or
  numerical; it steers and carries no weight. OPEN: nobody has proved it.
- Restatement risk: R0 none; R1 a sufficient form of comparable strength; R2 equivalent to
  its parent or to an open input (not progress by itself).

Nothing recalled or numerical is load-bearing. Monte Carlo rows are read only in the
direction they bound (rule 12 (h)). An obstruction steers nothing until a different provider
checks its truth and scope (rule 12 (g)).

Draft codes used in tables: F = Fable, O = Opus, A = Astra62, C = Carbon, N = Neon.

## 0. Verdict in brief

1. **Not solved.** No draft proves the gap for any group. No band endpoint moves. All five
   drafts locate the one real difficulty in the same place: an estimate at order-one
   coupling that crosses the band of scales between weak-coupling control and an infrared
   exit. No draft has a method with a proved first lemma for it.
2. **SU(2), tr F^2.** Every node except the band and its ultraviolet leg is KERNEL on file:
   existence with the OS axioms (the release of Ethan Sussman and Levent Alpoge, with
   Claude and Codex as authors of their text, built on Balaban's method; replay row 1455),
   and three consumers that turn one finite-volume estimate into a gap and a unique vacuum
   (ExpClusters, rows 1679, 1681, 1691; Theorem CUB, rows 1930, 1932; (PUR-io), Offset.lean L701).
3. **The full Clay statement.** Three more blocks are open and large, but of known kind:
   every compact simple G (existence, consumer port); the wide field content (composite
   fields, stress tensor, OPE); the ultraviolet carry with a scale lock.
4. **Best decomposition (combined).** Work with the simply connected group G~ and descend
   (node Q). Use ExpClusters as the formal end of the gap chain. Enter it through the cubic
   defect (Theorem CUB) for seed-type engines, and through the slab bridge SLAB-EC for
   contraction-type engines once SLAB-EC is checked. Retire (PUR-io) as a target of new
   rows. Keep every step centre-free.
5. **The crux is an OR-node** with five sufficient forms: A (IR-LOSSY with UV-RATE),
   B (BAND with a weak step), C (SIGN with RIGID), L (Astra62's one-cell estimate),
   F (Neon's slab flux). They state one fact in different variables. The recommended
   engine is a scale-stepping monotone stated on the calibrated trajectory (a dressed
   stiffness, a Schrodinger-functional coupling, or the cubic defect itself), with a gain
   above a fixed fraction of the one-loop rate: above 2/3 with the standard L^(-2) carry.
6. **Next three rows (section 7):** the Gaussian gain screen P-b (crux); the scale lock
   M2a (the weak-side decision that check 2057 asked for); the E2 reading of OpenAI's
   all-group existence claim. A consolidated Codex check of the agy consumer claims runs
   before any row builds on them.

## 0a. Freeze corrections from check 2059 (binding; overrides the body)

Source: `library/gap-skeleton-combined-check-astra62.md` (row 2059, gpt-6.2-astra xhigh,
cross-provider for the Opus synthesis and the Carbon and Neon claims; same provider as the
Astra draft). Its finite integer checks `ym4d-skeleton-check/FiniteChecks.lean` were
replayed by the lead on the Mac mini under Lean 4.36.0 (four theorems; axioms at most
propext, Quot.sound; file SHA-256 de4d36cf...c6f1e8). The lead applied the corrections
below and did not re-derive them. Each line names the body location it overrides.

**Section 5 verdicts.**
- C1. Item 1, OS-UNIV and CUB-UNIV (Neon's centre-free cubic estimate): HOLDS WITH
  CORRECTION. The finite trace identity, the five PairWeight fields and the seed bound hold.
  The rate must use the bound at the earlier time: 5041 s < 5041^(1-q) gives the uniform
  rate 0.04/(qN). A gap at infinitely many raw cutoffs must still be matched to the
  continuum witnesses (M0-G stays open).
- C2. Item 2, SLAB-EC: the stationary-cylinder decay is PROVED. The step to periodic SU(2)
  witnesses (Carbon 238) is a GAP: the conditional law on a time circle carries a return
  pin, K^s(x,y)K^(v-s)(y,x)/K^v(x,x), which the free-end law does not control. Row 2055's
  (F) on one prescribed side does not supply it. A sufficient repair: a pinned comparison,
  cutting on both sides of the read at distance of order v, with v^p r^(cv) -> 0, at the
  chosen cutoffs and slab thickness. Until it is proved, SLAB-EC is not an entry.
- C3. Item 3, G-DESCENT: HOLDS WITH CORRECTION, for a covariant local vacuum field family
  closed under adjoints; a finite torus needs a partition-function normalization. Centre
  invariance alone gives neither. Q1 is a statement about the chosen local vacuum fields.
- C4. Item 6, L-HYP: HOLDS. Read "spectrum above Delta" (line 106) as nonvacuum spectrum
  in the region p^2 >= Delta^2 of the forward cone, with a nonzero centred vector from O5.
- C5. Item 7: part (1) and the Wilson Gram positivity HOLD; the heat-kernel form needs the
  factor d_lambda (Carbon 173). Part (3a) FAILS: on SU(2) the claimed convexity radius
  r < pi/2 is false (data and test points at distance in (pi/2, pi)). Replace it with a
  small strongly convex ball, or the contraction iteration whose radius is independent of
  the number of contours. The account's QC1 already proves the local mean; a mean does not
  port the outer block map QC3.

**Section 6 decisions.**
- C6. D1, consumer: keep ExpClusters as the formal end and the cubic route (CubicSeed.lean
  with n_0 > 0 even, q >= 256; good indices frequent on the chosen K_j). The original
  (q-1)/81 threshold suffices for the centre-free route at even q >= 256.
- C7. D1, (PUR-io): the blanket retirement in 0.4 and at lines 262-265, 869-872 and 930-935
  is WITHDRAWN. (PUR-io) stays a live entry and the outlet for (F) (row 2055), on its own
  cutoffs, l divisible by 1024 and its prescribed cubes. Substituting its quantifier into
  CUB or Stage 2 needs an extraction theorem first.
- C8. D2, the centre: G2, F4 and E8 have trivial centre (Cartan determinants 1). A common
  proof for them cannot use a nonidentity central twist. At line 1028 read "the target
  requires a gap", not "have a gap".
- C9. D3, the torus warning: it holds for Carbon's flat cochain sum, normalization and
  limits, along that sequence. It does not follow from pi_1(G) != 0 alone, and it does not
  exclude every side or calibrated subsequence. Apply the finite consumer to the actual
  trace partition function.

**Tree arrows (sections 2, 3, 4).**
- C10. 0.5 and lines 65-67, 328-332: the five forms of the crux are alternative SUFFICIENT
  forms with no converse known. They are not "one fact in different variables". Row 2055
  separates (F) from PUR in a comparison model.
- C11. Remove M2b -> E4 (and the claims at 120, 308, 654, 903, 954). M2b gives a Cauchy
  sequence of the named defects at fixed L and calibration, nothing about marked moments.
- C12. M3-A + M2b: fix the seed tolerance delta <= (q-1)/81 with a strict carry margin IN
  ADVANCE, and an admissible N = n_0 L^(K_*) with n_0 even, fixed before the finer cutoffs.
- C13. M3-B needs an initial upper bound and a reached last weak side with Phi <= D_0.
  M2a controls a coupling, not that pressure level.
- C14. M3-C: the sign needs an oriented nonnegative integral per adjacent increment; PurIo's
  asymptotic ratio does not give it. Specify the size and observable comparison; under
  BDD, RIGID is a restatement of (W).
- C15. M5 P4: the required condition is a NET gain kappa - C/log L above the threshold,
  not a condition on kappa alone; P3 must initialize the class reached by P1; M4 is still
  needed at the exit side.
- C16. R2-R4, O4: order the stress route as Euclidean marked decay, Ward identity,
  rotations, multifield reconstruction, then C4. A scalar gap gives no mixed bound.
- C17. M1f: a common DLR specification does not identify the selected law with the cubic
  volume-limit witness; M0-G asks for that match. M2a's two descriptions need an
  error-controlled relation between the box coupling and the bare trajectory.
- C18. N1: the word "positive" belongs to the mixture (rows 1450, 1453).

**What this changes in the next rows (section 7).** Rows 2060 (P-b), 2061 (M2a) and 2062
(E2) stand. The contraction-type entry now needs the C2 pinned comparison as its own leaf
(SLAB-PER); it is worth a proof row only if P-b or a later engine is contraction-type.
No band endpoint moves; check 2059 changes no scientific status.

## 0b. Steering from checks 2074 and 2076 (addendum 2026-12-02; binding like 0a)

Both items below passed a targeted cross-provider check, so they may steer (FINISH rule 12 (g)).

- S1 (check 2074, item 1, of row 2068). The symmetric opposite-face Schrodinger-functional move has Weyl-conjugate wall holonomies: the unanchored slab loses half its curvature even at finite coupling, and a single anchored line costs a near-Weyl field only O(beta). It refutes none of rows 2064/2067's inequalities. New P4 classes should move one wall against an identity wall, or use non-conjugate wall holonomies in a controlled fundamental domain (row 714, Luscher-Narayanan-Weisz-Wolff), or prescribe relative transport; the start, the step and the exit must all use that law. Row 2068's sharp-pin start bounds FAIL (counterexample in check 2074); the valid start is H_0 <= beta N_t^(-1) sum_j max(1, 4 delta_j^2).
- S2 (check 2076, item 2, of row 2072). A slab stiffness bounds only the nonsinglet wall fraction (by 2H); excited wall singlets exist at every beta > 0, and a neutral spectator factor can raise the cubic defect by (q^4 - q^2) D^2 log(3/2) at H = 0. Hence no monotone determined only by normalized wall-response data gives a universal cubic exit (scope: classes closed under such factors). Form A's engine must therefore either (i) run on a monotone that measures neutral data, for example the cubic defect Phi itself, which bypasses M4; or (ii) pair the stiffness engine with an action-specific relation between neutral and charged weights for pure Wilson (row 2072's exit (11) is one sufficient form, rated R1). Rows 2067, 2071, 2077, 2078 remain valid engine results; their use for the gap needs (i) or (ii).
- S3 (check 2074, item 4). The consumer bridge of row 2068 (Theorem 4.1) holds as a conditional; it freezes n_0, so its carry needs the fixed-side M2b case (row 2075's (J), open; row 2079).

## 1. The target, as all five drafts read it

Source: A. Jaffe and E. Witten, "Quantum Yang-Mills theory", the Clay problem text, read by
the Fable, Opus and Astra62 authors (CITED there; not re-read here).

All five drafts agree on the boxed statement: for every compact simple G, a non-trivial
quantum Yang-Mills theory on R^4 with axioms at least as strong as Osterwalder-Schrader or
Wightman, and a mass gap Delta > 0. They also agree on four consequences:

- (T-a) m < infinity: the spectrum above the vacuum is not empty (F T-a; A U3; lane NT1).
- (T-b) Two readings of "exists". Narrow: the boxed sentence (axioms for a non-empty family
  of fields). Wide: the paragraph before it (fields for every gauge-invariant local
  polynomial in F and its covariant derivatives, agreement with asymptotic freedom, a stress
  tensor, an operator product expansion). F, O, A, C and N all list the wide reading as
  open. The owner decides which reading the lane claims (F section 6).
- (T-c) "Every compact simple G" includes G_2, F_4, E_8 (trivial centre) and quotients
  G = G~/Z_0 with pi_1(G) = Z_0 nonzero (SO(3), PSU(N)). A centre-based engine cannot be
  the universal proof (F, O, C, N; A's test "makes sense for a group with trivial centre").
- (T-d) Footnote 2: a limit by compactness alone does not settle existence unless other
  techniques establish its properties (O, Y5). A proof of the gap at the lattice level,
  uniform in the cutoff, also yields the unique vacuum of the limit (N; KERNEL for SU(2)
  through ExpClusters).

**Theorem YM(G) (combined statement).** For each compact simple G there are Schwinger
functions on R^4 for a non-empty family of gauge-invariant local fields (narrow reading:
it contains tr F^2; wide reading: a generating set of all gauge-invariant local
polynomials with renormalised mixing, and a stress tensor) such that:
(OS) E0' growth, E1 invariance under R^4 x O(4), E2 reflection positivity, E3 symmetry,
E4 clustering; (NT) the theory is not Gaussian and its short-distance law is the
asymptotically free one, b_0(G) = 11 h^v(G)/(48 pi^2); (MG) the reconstructed Hamiltonian
has a unique vacuum, no spectrum in (0, Delta), and spectrum above Delta.

## 2. The combined tree at a glance

```
YM(G), every compact simple G
|-- Q   global form: G = G~/Z_0 -> simply connected G~, descent by local fields  [PROVED-unchecked C, A]
|    `-- Q2  torus warning: bundle-summed cubic defect floor 3(q^4-1)log|Z_0|   [PROVED-unchecked C; not acted on]
`-- YM(G~), for each of the nine simply connected families
     |-- E   existence with the OS axioms
     |    |-- E0  lattice positivity, transfer operator, every compact G~          [PROVED-unchecked N, C, A; CITED OS 1978]
     |    |-- E1  SU(2), tr F^2: the Sussman-Alpoge release                        [KERNEL 1455; reading 1450, 1453]
     |    |-- E2  what OpenAI's all-group Lean claim covers                        [OPEN, reading]
     |    |-- E3  port of E1 to the groups and fields E2 does not cover            [OPEN]
     |    `-- E4  unique limit (not needed for the boxed sentence)                 [OPEN; follows from M2b]
     |-- N   non-triviality                                                        [KERNEL SU(2); OPEN other G]
     |-- R   invariance, reconstruction, Minkowski spectrum
     |    |-- R1  SU(2), tr F^2                                                    [KERNEL]
     |    |-- R2  O(4) for tensor fields and other G                               [OPEN]
     |    |-- R3  multi-field reconstruction                                       [CITED OS II; details OPEN]
     |    `-- R4  Euclidean gap + Lorentz covariance -> hyperboloid                [PROVED-unchecked C, A]
     |-- O   wide field content (owner decides the reading)
     |    |-- O1 composite fields   O2 stress tensor   O3 OPE, AF coefficients     [OPEN]
     |    |-- O4 the gap on the wide algebra, C-odd sector included                [ARGUED F; Lean test class narrow]
     |    `-- O5 m < infinity                                                      [KERNEL SU(2)]
     `-- M   mass gap and unique vacuum
          |-- M0  ExpClusters -> gap + unique vacuum                               [KERNEL SU(2); port OPEN]
          |-- M1  entries: M1a CUB [KERNEL]  M1b PUR-io [KERNEL; retire]  M1c SLAB-EC [PROVED-unchecked C]
          |       M1d CUB-UNIV(G) [PROVED-unchecked N]  M1e Theorem S, SH [checked]  M1f one-cell decay [PROVED-unchecked A]
          |-- M2  UV leg: M2a scale lock  M2b UV-RATE  M2c K-uniform class (alt.)  M2d weak step + WRAP-H   [all OPEN]
          |-- M3  THE BAND (OR): A IR-LOSSY | B BAND | C SIGN + RIGID | L one-cell | F slab flux        [all OPEN]
          |-- M4  exit: small monotone -> an M1 entry (stiffness forms only)       [OPEN]
          `-- M5  engine: scale-stepping monotone, gain above a fixed fraction of one loop   [OPEN; screen P-b]
```

How the leaves combine (ARGUED; each arrow is a conditional implication on file or in a draft):
Q1 and YM(G~) give YM(G). For G~: E + N + R (+ O in the wide reading) + M give YM(G~).
For M: one M3 form + the UV leg it needs (+ M4 if its monotone is not the cubic defect)
gives an M1 entry; M1 gives M0's hypothesis; M0 gives the gap and the unique vacuum.
For SU(2) and tr F^2 the only open nodes are M2 (the leg the chosen form needs), M3 and,
for stiffness forms, M4.

## 3. Node by node: where the drafts agree, where they conflict, which split is best

### 3.1 Node Q: the global form of G

| Draft | What it does |
|---|---|
| F | Not treated. Notes only that G_2, F_4, E_8 have no centre (T-c). |
| O | Remark (ARGUED, not load-bearing): the global form changes flux sectors and line operators only; build the simply connected group. |
| A | Lattice proof (PROVED-unchecked): for B = delta(eta) the change of variables U_e = eta_e V_e maps the quotient theory in the bundle sector [B] = 0 to the cover theory, moment by moment, at every cutoff. Cites Aharony-Seiberg-Tachikawa and Kapustin-Seiberg. |
| C | Continuum proof, Theorem 2.3 G-DESCENT (PROVED-unchecked): the Wightman theory of G~ restricted to the span of its Ad-invariant local fields is a Wightman theory for G with the same vacuum and gap at least Delta(G~). Theorem 2.4 G-TORUS-WARN (PROVED-unchecked): on T^4 the bundle-summed quotient has cubic defect tending to 3(q^4 - 1) log abs(Z_0) when all twists screen. |
| N | Lists the quotients in the target. Claims Theorem CUB-UNIV(G) covers SO(3) "identically". |

Agreement: F, O, A, C agree that the local theory on R^4 sees only the Lie algebra, so the
simply connected group is the object to construct. Conflict: N's SO(3) clause against C's
Theorem 2.4.

My reading of the conflict (ARGUED). Both statements can hold at once. CUB-UNIV(G) is an
implication; it holds for SO(3). Theorem 2.4 says its hypothesis is expected to fail for
the bundle-summed SO(3) theory on T^4. I re-did the arithmetic of 2.4 (2): the coboundary
count gives -3(q^4 - 1) log abs(Z_0), the six screened twist classes give
+6(q^4 - 1) log abs(Z_0), total +3(q^4 - 1) log abs(Z_0). The physical reading is
standard: in a confining regime the abs(Z_0)^3 magnetic flux sectors on T^3 are nearly
degenerate, so log Z carries the constant 3 log abs(Z_0). The conclusion needs the
screening hypothesis, which is the expected confined behaviour, not a theorem here.

Best split: Q1 = C's Theorem 2.3 for the continuum statement, with A's lattice transfer for
finite cutoffs (they are two derivations by two providers of one reduction; neither was
checked line by line). Q2 = C's Theorem 2.4 as a scope note: apply finite-volume consumers
to G~, or to the sector [B] = 0 (A). Not acted on, so no check is ordered for steering
(rule 12 (g)). C's sentence "any valid proof must work on the covers first" is too strong:
A's [B] = 0 sector of G does the same job.

### 3.2 Node E: existence with the axioms

| Draft | Position |
|---|---|
| F | E, R, N are KERNEL for SU(2) and tr F^2 (release; replay 1455; readings 1449, 1450, 1453). Leaf G1: port to every G; first unit is a list of SU(2)-specific steps (quaternion formulas, Bessel character coefficients, flat-connection zero-mode counts). Leaf E-uniq: unique limit, from (UV-RATE). |
| O | Same for SU(2). Adds E2.b: OpenAI's Lean submission (row 692) claims, for every gauge group with a nonabelian simple Lie algebra, a Wightman scaling limit per selected phase, an OPE at separated points and a non-free two-point law; no gap, no uniqueness of the infinite-volume limit. E2.c (OPEN): read whether that covers every compact simple group, which axioms, which fields. |
| A | Finite-regulator positivity for every compact simple K (PROVED-unchecked, polynomial weights w_{t,M}); UV obligations U1 (calibration, running (10)) and U2 (marked bounds (11)) on one common trajectory; gap-first ordering. |
| C | LEAF-1: port the release to all nine families with Karcher block averaging (Prop. 3.1 (3), PROVED-unchecked) and all-mirror Gram positivity (Prop. 3.1 (2), PROVED-unchecked). |
| N | Module B (UV-L1): the account's open analytic leaves for general G; A2 OS-UNIV(G) (PROVED-unchecked); A3 LG1(G) "routine". Gap-first bypasses the phase decomposition (PL3, PH1). |

Agreement: E1 is KERNEL for SU(2) and tr F^2. Lattice positivity for general G is standard
(Osterwalder-Seiler 1978, CITED by N) and was re-derived three ways (N, C, A; O's E1.c by a
Schur-product argument). Conflict: F, C and N treat all-group existence as an open port.
O alone notes that OpenAI publicly claims it (row 692 is a reading record, not a check;
PublicWilson.lean and PublicTheory.lean are unread).

Best split: E0 (positivity, every G) | E1 (SU(2), KERNEL) | E2 (read OpenAI's claim first:
cheap and decisive) | E3 (port only what E2 does not cover) | E4 (unique limit, from M2b).
Reason: if E2 confirms OpenAI's statement at the needed scope, most of E3 becomes a
faithfulness reading and a kernel replay, not a constructive port. Design note for E3
(GUIDE, F (G-f)): SU(N) with N >= 5 is believed to have a bulk first-order transition for
the Wilson action, so statements must be made at trajectory couplings or for blocked
actions, not in bare beta; C's heat-kernel weight and A's polynomial weights are the
alternatives on file.

### 3.3 Nodes N (non-triviality) and R (invariance, reconstruction)

Agreement: N1 and R1 are KERNEL for SU(2) and tr F^2 (S_2 > 0, positive fourth cumulant,
O(4), reflection positivity per component). For other groups they come with E2/E3.
Distinct ideas kept:

- A's stress-tensor route to O(4) (PROVED-unchecked, given (5), (11), (13)): with
  exponential decay, the far-sphere flux of a rotation is at most C(1 + R)^4 exp(-m(R/2 - c)),
  so the Ward identity (13) with a renormalised stress tensor gives O(4) without any
  continuum rotation. It needs the gap first, then the stress tensor (O2).
- N's RECON-L1 (port SA's rotation engine UI -> PD -> AK -> TU -> AC to tensor fields).
- C's Lemma 3.2 and the same remark in A (PROVED-unchecked, standard): a Euclidean gap plus
  Lorentz covariance puts the whole spectrum on Omega-perp on p^2 >= Delta^2.
- N's NT2(G): a three-point test that sees f^abc; A's projected probes for each field class.

Best split: R2 has two routes (port SA's engine, or A's stress route after M and O2); keep
both. R3 = OS II reconstruction (CITED) with the tensor bookkeeping (A, N). R4 standard.

### 3.4 Node O: the wide field content

All five drafts list it open. The most exact statements are A's:
U2 (11), marked bounds on lattice moment densities of a renormalised basis with factorial
growth and a separation singularity; U3, short-distance coefficients that agree with the
Yang-Mills ones through each fixed order; U4 (13), a renormalised symmetric stress tensor
whose Ward identity holds with an error that vanishes in the limit. Distinct ideas kept:

- C: for SU(N >= 3), Spin(4m+2) and E_6, tr F^2 is even under charge conjugation, so its
  cyclic space misses the C-odd sector; the wide reading needs a C-odd field (for example
  the d_abc cubic). C's claim that these fields need "no new running couplings" is too
  strong: composite fields mix with lower-dimension fields and need power subtractions
  (A's U2 includes them).
- F O4 (ARGUED): the finite-size criteria act on the whole periodic transfer operator, so
  every field that is a limit of local lattice observables inherits the lattice gap. The
  Lean ExpClusters quantifies over tr F^2 tests only; its test class must be widened.
- A: the OPE remainder can be tested first on nested collars by conditional expectation
  (a smaller test than U3 against all spectators).

Best split: O1 = A's U2; O2 = A's U4; O3 = A's U3 (or OpenAI's claimed OPE, after E2);
O4 = F's bridge plus a widened ExpClusters; O5 KERNEL for SU(2). Rank after M3 and E2.

### 3.5 Node M, part 1: the consumer (M0) and the finite-volume entries (M1)

| Entry | Status | Centre | Geometry | Extra cost | Drafts that aim at it |
|---|---|---|---|---|---|
| M0 ExpClusters (Stage 2) | KERNEL for SU(2) (rows 1679, 1681 part B, 1691) | free | none: decay of reflected tr F^2 autocorrelations at one physical rate, constants per cutoff | test class is tr F^2 only | C (through SLAB-EC), A (its (5) is direct decay), card section 1 |
| M1a Theorem CUB | KERNEL by the author (row 1930); check 1932 (gpt-6.2-astra) HOLDS WITH CORRECTION | free | two untwisted cubic tori, N = n_0 L^K, q >= 256, n_0 even | a positive torelon energy (row 1930, ARGUED) | F, O, N |
| M1b (PUR-io) | KERNEL (Offset.lean L701; rebuild 1691) | reads the neutral projection | aspect 512, 1024 divides l | an early trace bound when fed by slabs (row 2055); thin direction (F, ARGUED) | none of the five |
| M1c SLAB-EC | PROVED-unchecked (C, Thm 3.3) | free | slab of physical thickness tau_* | hypothesis (H-slab) is a volume-uniform transfer gap at each cutoff | C |
| M1d CUB-UNIV(G) | PROVED-unchecked (N, Section 4.2) | free | cubes, q >= 3, threshold (q-1)/(27 x 5042) | PairWeight axioms for Z_G (N's OS-UNIV(G)) | N |
| M1e Theorems S, SH | checked (rows 698, 699; SH rows 705, 707, 959); Lean `wilson_theoremS` (rows 1508, 1525) | free | cube seed | deep infrared seed | F, O |
| M1f one-cell decay | PROVED-unchecked (A, (1)-(5)) | free | one open cube, register prescription | the certificate itself (A shows it is not necessary for a gap) | A |

How deep in the infrared each entry sits (GUIDE only): (PUR-io) at aspect 512 needs m l of
about 12,000 (row 1672, GUESSED there); Theorem S's seed needs m n of about 12 on side 2n
(O, a free-particle count); for CUB with q = 256 my free-particle count (GUIDE) gives
Phi about q^4 (mN)^(3/2) exp(-mN), so mN of about 25-30.

Agreement: none of the five aims at (PUR-io). Reasons given: it reads the centre (F, O, C,
N); its aspect sends the box through the deconfinement temperature (F, ARGUED); it is far
deeper in the infrared (O); fed by slab contraction it needs the early trace bound s(u_0)
(C, N's evaluation, row 2055); its 1024 | l geometry broke the TERM port (rows 1825, 1828).

Conflict: which entry is primary. F, O, N: the cubic defect. C: ExpClusters through
SLAB-EC. My reading (ARGUED): there is no real conflict. The entry depends on what the
engine produces. A seed-type engine (a bound on a free-energy defect) enters by M1a. An
operator-contraction engine (slab, drift, MET) enters by M1c and needs no trace bound,
because ExpClusters allows a cutoff-dependent constant and Stage 2 removes it by
log-convexity (SequenceLemma).

Caution on M1c (ARGUED). (H-slab) asks for an operator-norm contraction of the slab
transfer at physical thickness tau_* on gauge-invariant functions, uniformly in the
spatial volume, at infinitely many cutoffs. That is a lattice mass gap at those cutoffs
in operator form, F's (LMG). So M1c is a consumer, not a reduction (R2 as an input). Its
value is that it removes the s(u_0) obligation and the 1024 | l geometry from slab routes.

Best: M0 is the formal end for every engine. M1a is the primary entry. M1c is the entry
for contraction engines once a different provider checks it. M1b is kept as a Lean
theorem but is retired as a target of new rows. M1d is the general-G form of M1a.

### 3.6 Node M, part 2: the ultraviolet leg (M2)

| Draft | Its UV leaf | Exact content |
|---|---|---|
| F | (UV-RATE) = (UNIV-K) in rate form | exact block-step laws rho_K at spacing L^(-k_T) with Phi_K(l) = F_l(rho_K) and abs(F_l(rho_(K+1)) - F_l(rho_K)) <= C_U (l L^(k_T))^4 L^(-2(K - k_T)); also (WEAK-STEP-U) for form B |
| O | M2.a shooting; M2.b difference contraction; M2.c partition-function comparison | effective actions from depths N >= K differ by L^(-(c - v)K) per unit terminal volume, large fields included (c = 2); abs(log Z_1 - log Z_2) <= C_H V delta_K with chessboard bounds at seams and a refill that respects pi_3(G) = Z winding |
| A | U1 calibration and running; test 2 enclosure | tune bare couplings so a background-field coupling at l_0 equals g_*; dyadic running (10) with error C_K (g^2 + (a/r)^eta); a uniform finite enclosure of the retained open-boundary matrix |
| C | LEAF-3 | an L_0 = 3 exact-saddle flow to an explicit x_pert(g) with a K-uniform presentation cone at a fixed physical scale |
| N | UV-L2 (+ CORE-L1) | one-loop running per step and an O(1) lock of beta_K to the physical box coupling u_t; a perturbative shelf down to y_pert |

On file (CITED): rows 924, 925 (UNIV-K open; its lemmas hold, cross-provider check);
row 1454 (no Lean statement gives (A1) in rate form; missing clause (A1-LEAN)); rows 1557,
1558 (the per-cell bound (4) is needed only for the absolute target); rows 1751, 1752 (the
carry X is preserved exactly by exact-marginal blocking, HOLDS); row 1847 with its Grok
check (no step of the release's form below 2^2881); check 1752 (the release floor is not an
error constant for another block map); check 2057 (no row ties u_t to beta_K).

Agreement: every draft needs a UV statement that is uniform in the cutoff at a fixed
physical scale. Conflict: whether an explicit weak floor is needed. C needs explicit
numbers for its certified plan; O and N's evaluation say no; check 1752 agrees with them.

Best split (combined):
- M2a scale lock (N's UV-L2, A's U1, check 2057): the smallest piece, needed by every
  calibrated weak-coupling statement on the release's trajectory.
- M2b UV-RATE (F) = O's M2.a-c: needed by form A; it also gives E4 (a unique limit).
- M2c K-uniform class (C's LEAF-3): an alternative to M2b; useful only with a band
  statement that is uniform over the class, and then the class must exclude the checked
  examples of rows 1953 (check 1958) and 1963 (check 1966) (two-Wilson laws with
  coexisting phases; laws close in total variation that fail).
- M2d (WEAK-STEP-U) with (WRAP-H): form B's weak leg only (rows 2032, 2035, 2049, 2054;
  check 2057; rows 1934-1936; check 1939).
No explicit floor unless a certified band step needs one.

### 3.7 Node M, part 3: the band (M3), an OR-node

| Form | Drafts | Shape | UV leg it needs | On file |
|---|---|---|---|---|
| A IR-LOSSY | F (form A), O (M1 with M1.c, architecture (A)) | one lossy estimate at weak bare coupling: a seed at size at most exp(kappa beta) with kappa < (3/2) kappa_1 | M2b | Theorem T (row 1332; check 1335 HOLDS AFTER CORRECTION); 2D template (rows 1009, 1010, readings of unrefereed preprints, GUIDE) |
| B BAND | F (form B), C (LEAF-4 + LEAF-5), N (CORE-L1, L2, L3), O (route P as an iteration) | K-free crossing of the band by a fixed number of scale steps | M2a + M2d, or M2c | (EB-cub) of row 1930; weak start rows 2032 (check 2034), 2035-2054 (check 2057) |
| C SIGN + RIGID | F only | trajectory sign times interaction-measure sign, plus no recurrent critical element | none beyond (SV1) | (MONO-Delta) row 720; Theorem CR row 1017 (checks 1019, same provider, and gpt-6-astra, HOLDS AFTER CORRECTION; "the limit forgets the UV data" not established); row 1028 (unchecked): the UV-keeping version is (PLATEAU), OPEN |
| L one cell | A only | an open Wilson cube at fixed physical side is S_q-close to a product of register densities | A's U1 and test 2 | A's (1)-(8); no lane row |
| F slab flux | N (C-II), lane rows 2033-2055 | a moment-flux bound at fixed physical slab thickness b_0 on infinitely many calibrated cutoffs | none (bare trajectory) | rows 2033, 2039, 2050 (checks 2052, 2053); row 2055 unchecked; GUIDE 2056 running |
| minor | O (Z, T, R, Q), C (Alt-A, Alt-B) | zeros; thin twisted torus; positive random surfaces; certified computation; trace-anomaly lower function | various | C flags Alt-A and Alt-B as restatements; T is centre-based |

Agreement (all five): the forms state one fact in different variables. F: "every route has
exactly one leaf that nobody knows how to attack". O: every route meets the same wall.
C: "a single finite-window scale-bridging problem". N: "one colossal core". A: test 3 "is
where order-one nonabelian dynamics must enter". None of the five has a proved first lemma
for any form.

Ranking of the forms (my judgement, ARGUED):
1. A, with M2b. It is the only form with a solved twin of the same shape: in the 2D O(3)
   continuum preprint the band is crossed once, by a lossy mixing bound at weak bare
   coupling, and the renormalisation group carries the box to finer cutoffs (row 1010,
   GUIDE). Its infrared estimate concerns one finite lattice system per reference cutoff
   (F, remark 1). O's form of it (decay at every coupling s <= beta) also contains the
   fixed-coupling band, because Theorem D (f) integrates over all couplings.
2. B. The same engine in cutoff-free form; no rate needed. But its legs have checked
   trouble: the weak chain's inputs are strictly stronger than what they imply (check
   2057); the reduction of (WRAP-H) to Proposition 8.6 FAILS (check 1939); class-uniform
   versions meet rows 1953 and 1963.
3. C. (SIGN) is the smallest order-one statement on file (a comparison of one local mean on
   two periodic boxes). (RIGID) has no mechanism: row 1017 shows the soft rigidity seeds
   fail; its cross-provider check (gpt-6-astra) struck the claim that the limit forgets the
   ultraviolet data, and row 1028 (unchecked) turns the version that keeps it into
   (PLATEAU), OPEN with no mechanism. Use (SIGN) as a cheap refutation guide only.
4. L. A genuinely different idea, robust to many ultraviolet states on short circuits, with
   a cheap first test (the open-face one-vertex response). Risk: A proves the certificate is
   not necessary for a gap (its example (9)), so the Wilson law may fail it.
5. F. Concrete, and the chain is checked end to end at beta = 1/4 (checks 2052, 2053). But
   (F) at one b_0 is nearly as strong as the gap (N's own note), and the hierarchical form
   (CORE-L5) is not yet stated exactly. Wait for GUIDE 2056.

### 3.8 Node M, part 4: the exit (M4) and the engine (M5)

Exit. O's P5, C's LEAF-5 and N's CORE-L3 each turn a small monotone into a consumer input.
F says the exit is not a separate leaf: row 1957 with check 1964 shows that entry into the
effective-action ball carries no information by itself. Best (ARGUED): use the cubic defect
as the monotone, so no exit is needed; if a stiffness is used, state the exit as a
quantitative implication into M1a or M1c (for example "stiffness at most h_exit at side R
implies Phi <= (q-1)/81 at side C R"). An exit of the form "the action enters a ball" is R2.

Engine. Four drafts name the same kind of object: a non-perturbative running coupling that
keeps running at a fixed fraction of the one-loop rate through the band.

| Draft | Monotone | Per-scale requirement |
|---|---|---|
| O | dressed stiffness H_c(omega; m) = d^2/de^2 F_c(omega_e), moves that change block-averaged boundary data | H <= h N at side R implies H <= (h - kappa log L + C) N at side L R, with gain rate kappa > (2/3) g_1 (P4), where g_1 = 1/kappa_1 = 11/(3 pi^2) is the one-loop rate (O calls it kappa_1) |
| C | Sigma_v(m): inverse angular variance of coarse Karcher block-surface holonomies | Sigma_v(m) >= x_cross implies Sigma_v(m+1) <= Sigma_v(m) - (1/2) b_0 log 2 (LEAF-4), uniformly over a class |
| N | K_SF(r): Schrodinger-functional magnetic stiffness, response to a Cartan boundary background | K_SF(L r) <= K_SF(r) - delta_G with inf delta_G > 0 on [K_crit, y_pert], uniformly in K (CORE-L2) |
| F | the cubic defect Phi as a Lyapunov function | (SIGN) on the trajectory window plus a quantitative no-stall (form C) |

The selective input they name is the same: the bracket term of the Ward identity (O,
Proposition W of row 1011), the negative Landau mode of the spin coupling (N, PARAMAG(G),
textbook), the split 11/3 = 4 - 1/3 of the one-loop coefficient into a paramagnetic and a
diamagnetic part (F, O, N; GUIDE). The twins that a proof must not cover: 4D compact U(1)
(no bracket, zero gain), 5D (no logarithm), an asymptotically free theory with an infrared
fixed point (same sign, no gap).

Gain thresholds. PROVED-checked as arithmetic: Theorem T (row 1332; check 1335 by
gpt-6.2-astra) gives the window c < (log L)/kappa + log(1/q)/(4 kappa); with q = L^(-2)
this is c < (3/2) kappa_1. F (Proposition 2L) and O (Section 4) re-derive it (same provider
as each other). As a gain fraction f of the one-loop rate: f > 2/3 with the L^(-2) carry,
f > 1/2 with an L^(-4) carry; in dimension d the loss allowed is (d + 2)/d. C's and N's
architectures need only some f > 0 because they move the cutoff-uniformity into the UV leg
(M2c or a K-uniform shelf); the threshold does not vanish, it moves.

Conflict: F (4.7) argues that the 2D engine has no gauge analogue, since the symmetries of
a gauge theory that can be twisted are abelian one-form symmetries; O (Sections 5, 6)
argues that only the uniform soft move is missing and that dressed moves are unexcluded.
Resolution by rule 12 (g): the checked obstructions cover undressed moves only
(Proposition B', HOLDS in the gpt-6-astra check of row 1011; Theorem BH, HOLDS AFTER
CORRECTION in the gpt-6-astra check of row 1016; Lemma H' and the closure of C1, check 1381
by gpt-6.2-astra). Lemma CEN of row 1011 FAILS in its cross-provider check; the corrected
Lemma CEN+ of row 1016 stands with scope corrections in its gpt-6-astra check, but that
check records that "no other rigid group exists" and the broad no-go for exact
reformulations are NOT proved (the reformulation route is unresolved, not closed). So
dressed moves on block-conditioned classes stay open, and F's argument (one-form
symmetries are abelian, hence no gauge analogue) steers nothing beyond undressed moves.
F and O agree on the fact that matters: an engine of the 2D kind needs dressed moves, which
are a renormalisation step inside the band. Keep the route; screen it first (P-b).

### 3.9 Admissibility checklist for any band candidate (merged)

Merged from F's R1-R7, N's F1-F6, C's kill tests and the lane's rules. A candidate states
in writing how it meets each item before a proof row runs. Twins are guides: a proved
counterexample rejects exactly the implication it violates; a measurement only suggests a
comparison (checks 2022, 2026).

| # | Requirement | Basis |
|---|---|---|
| K1 | Annealed: no supremum over boundary pins or slab ends | F R1; row 1011 B, B'; checks 1983, 2025; row 2028 scope (round metric, worst ends, N = 1) |
| K2 | Stated on the calibrated trajectory, or for a class that provably excludes the two-Wilson and close-in-variation examples | rows 1953 (check 1958), 1962-1966; F R3 |
| K3 | Reads the Wilson weight quantitatively, not only locality, positivity, reflection positivity and gauge symmetry | F R3; N F5; rows 1948, 1952 |
| K4 | Centre-free (meaningful for G_2, F_4, E_8) | all five drafts; T-c |
| K5 | Fails for an asymptotically free theory with an infrared fixed point (same one-loop sign) | F R5, N F4, C (GUIDE) |
| K6 | Uses positivity of the measure in the band (theta = pi twin) | F R6 (GUIDE) |
| K7 | Fails (as a proof) for 4D compact U(1) and for 5D; says where | N F1, F2; card section 3 (guides) |
| K8 | Gain or loss written as a fraction of the one-loop rate, with the threshold of its UV leg | 3.8; F R7; O Section 4 |
| K9 | Exact at order-one coupling, or sign-only; nothing numerical load-bearing | F R2; rule 12 (h) |
| K10 | Not equivalent to its parent or to an open input; first estimate written out | crux card section 3; check 1677 |

### 3.10 Ideas kept from one draft only; nodes dropped as restatements

Kept, each from a single draft (labels as in the source):

- F: the identity (I2) splits the cubic step into the trajectory sign (asymptotic freedom,
  KERNEL) and an interaction-measure sign at fixed lattice size, so the group may enter
  through the trajectory alone (R4); the conformal-window twin (R5); "two-thirds of
  asymptotic freedom" as a gain fraction; the no-exact-stall fact; "the infinite family of
  cutoffs is not the difficulty"; class twists (a side object, not an engine).
- O: the 2D architecture transcribed to 4D (M1-M4); the gain-fraction reading of Theorem
  T's window, calibrated on the 2D engines (O(4) full rate, O(3) half; GUIDE); the cheap
  screen P-b; the positive control on thin boxes (Lemma EMB); OpenAI's all-group claim (E2);
  "the template needs a difference contraction, not an explicit floor".
- A: the one-cell Schatten criterion with registers; square-summed ultraviolet residuals by
  noncommutative martingale smoothness (an O(g_r^2) residual sums, an O(g_r) one does not);
  the centred cubic-vertex test; example (9) (the criterion is not necessary for a gap); the
  lattice quotient transfer; the exact Fejer decomposition (8); U1-U4 with the stress route
  to O(4); a collar test of the OPE remainder.
- C: simply connected first, with the torus warning; the C-odd sector; the trace-free slab
  bridge; the exact-saddle head (keep the full constrained classical minimum, as Balaban
  does) as the class that the fixed-range obstructions of rows 1953 and 1959 do not cover;
  the finite stopping lemma; a general-G one-loop cubic slope (ARGUED); certified
  computation at fixed explicit couplings as a possible exit tool.
- N: OS-UNIV(G) and CUB-UNIV(G) (a centre-free consumer for every G); the six filters;
  gap-first ordering (a uniform lattice gap gives the unique vacuum without the phase
  decomposition); the Schrodinger-functional stiffness route; from its evaluation, the
  three breaks of the bare-beta band picture.

Dropped or demoted as restatements (R2), with the reason:

- F's (LMG) and C's (H-slab), as inputs: the target in lattice words.
- O's M1 alone, and P4 alone: O says each is not progress by itself; kept as targets.
- (BAND), (EB-cub) as stated: the crux in cutoff-free form (row 1930); kept as a frame.
- (RIGID): equivalent to (W) given (BDD-Delta), by Theorem CR.
- C's Alt-A (zeros on a strip) and Alt-B (a lower function for the trace anomaly): C flags
  both itself.
- An exit stated as entry into an effective-action ball (row 1957, check 1964).
- (F) at one b_0, by N's own note; its hierarchical form is kept, to be stated.
- Further reductions of the weak chain: each new input is strictly stronger (check 2057).

## 4. The leaf ledger

Format per leaf: statement; status; drafts (F, O, A, C, N); restatement risk (R0-R2);
closest material on file; kind of tool. Units for SU(2) follow the card: beta = g^(-2) in the
release's convention, kappa_1 = 3 pi^2/11 with L^K = exp(kappa_1 beta_K (1 + o(1))).
Phi_K(l) = D_q(beta_K, l L^K) with D_q(beta, n) = q^4 log Z(beta; n) - log Z(beta; q n) on
untwisted periodic tori, normalised Haar measure, Z(0; n) = 1.

### 4.1 Global form and existence

**Q1 Descent to the simply connected group.** (a) Continuum (C, Thm 2.3): if a Wightman
theory for G~ has a unique vacuum, gap Delta, and contains a generating family of
Ad-invariant local curvature fields with a nonzero connected four-point function and the
asymptotically free short-distance law, then the closed span of that family applied to
the vacuum carries a Wightman theory for G = G~/Z_0 with the same Schwinger functions, a
unique vacuum and gap at least Delta. (b) Lattice (A): with a flat Z_0-valued plaquette
field B and weights w(B_p^(-1) U_p), every redundancy-invariant marked moment in the sector
[B] = 0 equals the cover theory's moment, at every cutoff.
Status: PROVED-unchecked (C for (a); A for (b): two providers, two derivations, no line
check). Drafts: C, A; O (remark). Risk R0. On file: A cites Aharony-Seiberg-Tachikawa and
Kapustin-Seiberg. Tool: one item of a short cross-provider check.

**Q2 Torus warning.** (C, Thm 2.4) For the flat-Z_0-lifted weight on (Z/N)^4:
Z^flat(N^4) = abs(Z_0)^(3N^4 - 3) sum over w_2 in H^2 of Z^(w_2)(N^4), and along any sequence
on which the cover's untwisted defect tends to 0 and every twist ratio Z^(w_2)/Z^0 tends to
1 at sides N and qN, the cubic defect tends to 3(q^4 - 1) log abs(Z_0) > (q - 1)/81. Status: PROVED-unchecked (C; cochain ranks for N = 2, 3
by exact script, replayed by the lead); the conclusion needs twist screening (ARGUED, the
expected confined behaviour). Risk: a scope note. Not acted on. Tool: a quantifier check only
if a row applies a cubic consumer to a group with pi_1 nonzero.

**E0 Lattice positivity for every compact group.** For compact G~ and faithful unitary rho
(dimension d >= 2), on a periodic spatial torus B: the Wilson time transfer T_B is
self-adjoint, positive and trace-class, Z(beta; a, B) = Tr T_B^a, its kernel on
gauge-invariant functions is strictly positive, its top eigenvalue is simple; link, site
and diagonal-mirror reflection positivity hold; Z satisfies the PairWeight axioms (pos,
swap, submul, logConvex, lower). Status: PROVED-unchecked (N OS-UNIV(G); C Prop. 3.1 (1)-(2);
A for polynomial weights; O E1.c ARGUED); CITED Osterwalder-Seiler 1978. Risk R0. Tool: one
item of the consolidated Codex check.

**E1 SU(2) existence.** KERNEL: `YangMills.wilson_subsequence` and
`su2_fixed_observable_continuum_limit` (axioms propext, Classical.choice, Quot.sound; replay
row 1455); meaning read in rows 1449, 1450 (gpt-6.2-astra, HOLDS AFTER CORRECTION), 1453.
Content: Wilson SU(2), large odd L, least-root calibration, a subsequence limit S of centred
tr F^2 moments with growth, O(4), symmetry, reality, reflection positivity, S_2 > 0, a
positive fourth cumulant, components with the full OS axioms. Not given: a gap, uniqueness
of the limit, any step at order-one coupling (floor above 2^2800: rows 1464, 1467).

**E2 What OpenAI's all-group claim covers.** Settle by reading and replay: (i) does
`YangMills.jointExistence` (yang-mills-group/OpenAI-YM-20261028, commit 3456e5e75) range over
every compact simple Lie group, the exceptional ones included, or over a matrix family;
(ii) do its Wightman axioms include vacuum uniqueness, locality and the spectrum condition
for the whole limit or for one selected phase; (iii) which local fields it carries;
(iv) the scope of its OPE and non-freeness clauses; (v) does a lane kernel replay pass.
Status: OPEN (reading); the claim itself is CITED-claimed (row 692 is a reading record;
PublicWilson.lean, PublicTheory.lean and the working group's assessment are unread).
Drafts: O (E2.b, E2.c) only. Risk R0. Tool: a cheap reader row, then a Lean replay.

**E3 Port of existence.** For each simply connected compact simple G~ that E2 does not
cover: the analogue of `su2_fixed_observable_continuum_limit` for the tr F^2 hierarchy (and
O1's fields in the wide reading) on a calibrated asymptotically free trajectory with slope
beta_K/(K log L) -> 11 C_2(G) d_rho/(24 pi^2 T_rho) (F's formula on textbook inputs, GUIDE),
for the Wilson weight in a faithful rho, or a heat-kernel (C) or polynomial (A) weight.
Status: OPEN. Drafts: F (G1), C (LEAF-1), N (UV-L1, B1, B2), A (U1, U2). Risk R0. On file:
the account; Balaban's papers (for which groups they state their theorems is unchecked, F);
C's Karcher block average (Prop. 3.1 (3), PROVED-unchecked). Tool: port of a constructive
renormalisation proof (large). First unit: the list of SU(2)-specific steps (F G1).

**E4 Unique limit.** The limit does not depend on the subsequence, on L or on the
calibration distance. Status: OPEN; follows from M2b for the functionals M2b covers. Drafts:
F, O (I(G)). Not needed for the boxed sentence. Tool: the same UV theorem as M2b.

**N1** KERNEL (SU(2), tr F^2): S_2 > 0, positive fourth cumulant, short-distance law per
component. **N2** other groups: non-Gaussian, the asymptotically free law with b_0(G), and
(N's NT2(G)) a three-point test that sees f^abc. OPEN, comes with E2/E3. Tool: UV comparison.

**R1** KERNEL (SU(2), tr F^2). **R2** O(4) for tensor fields and other groups: either port
SA's rotation chain UI -> PD -> AK -> TU -> AC (N RECON-L1), or A's stress route (given decay
(5), marked bounds (11) and the stress Ward identity (13), the far-sphere flux is at most
C_X (1 + R)^4 exp(-m(R/2 - c_X)) and the limit is O(4); PROVED-unchecked given its inputs).
OPEN. Tool: OS and harmonic analysis. **R3** Multi-field OS II reconstruction on the
diagonal-flat domain with E0' growth (A, N RECON-L2). CITED (OS II) plus OPEN bookkeeping.
**R4** A Euclidean bound on exp(-t P^0) by exp(-Delta t) on the vacuum's complement, with a
positive-energy unitary Poincare representation, puts the spectral support in
{p^0 >= Delta, p^2 >= Delta^2}. PROVED-unchecked (C Lemma 3.2; A, same argument); standard.

### 4.2 Wide field content (only in the wide reading)

**O0** Decision: narrow or wide reading of "exists". Owner (F section 6).

**O1 Composite fields.** (A U2, (11)) For each dimension cutoff d: a renormalised basis of
invariant local tensor polynomials of dimension at most d, with real mixing matrices
Z(a, mu) and power subtractions, such that the lattice moment densities obey
abs(G^(j)_(alpha_1...alpha_n)(x)) <= C_d^n (n!)^(p_d) [1 + (max{a_j, min_(i<l) abs(x_i - x_l)})^(-1)]^(k_d n)
uniformly in j; and separated projected probes with a nonsingular leading pairing on each
field class (so no field vanishes in the limit). C adds a C-odd field for SU(N >= 3),
Spin(4m+2), E_6. OPEN. Drafts: A, N (UV-L3), C (LEAF-2), O (E4), F (O1). Tool: constructive
renormalisation with marked insertions.

**O2 Stress tensor.** (A U4, (13)) A normalised symmetric dimension-four tensor T^a among
O1's fields whose charge generates translations with coefficient one, and
<delta_v X>_a + <T^a (d v); X>_a = e_(a,v,X) -> 0 for each compact vector field v equal to a
translation or rotation near supp X. OPEN. Drafts: A, F (O2), O (E5.c). Tool: lattice Ward
identities with renormalisation.

**O3 OPE.** (A U3) Coefficients c_AB^C with remainder of order r^(d' + 1 - d_A - d_B - delta)
against separated spectators, agreeing with the Yang-Mills coefficients for g through each
fixed perturbative order. OPEN (OpenAI claims an OPE: settle in E2). Tool: marked flow, or
A's collar contraction test first.

**O4 The gap on the wide algebra.** (F O4, ARGUED) The lattice gap of M1a, M1c or M1e acts
on the whole periodic transfer operator, so every field that is a limit of local lattice
observables inherits it (C-odd fields included). Formal part: widen ExpClusters' test class
from tr F^2 products to O1's basis. ARGUED; Lean OPEN. Tool: Lean generalisation.

**O5** m < infinity: KERNEL for SU(2), tr F^2 (S_2 > 0 per component).

### 4.3 The consumer and its entries

**M0 Consumer, SU(2).** KERNEL: `Stage2.massGap_of_expClusters` (L588) and
`uniqueVacuum_of_expClusters` (L615), with (Stage0.lean L228)
`ExpClusters L K nu m := forall Z : PositiveSpan, frequently j, exists C, forall n,
latticeU (nu j) Z t_n <= C exp(-m t_n)`, t_n = (2n + 1) a_j. Rows 1679, 1681 part B, 1691.
**M0-G** Port M0 to each G~, for the witnesses of E2 or E3, on the same trajectory as the
band input (O, M4 and M4.a). OPEN. Tool: Lean port.

**M1a Theorem CUB.** (CUB-SEED) q^4 log Z(N^4) - log Z((qN)^4) <= (q - 1)/81 on untwisted
cubic tori, N = n_0 L^K, q >= 256, n_0 even, at infinitely many calibrated cutoffs, implies
the consumer's gap (`massGap_of_cubic`, `su2_fixed_observable_gap_of_cubic`). KERNEL by the
author (row 1930); check 1932 (gpt-6.2-astra) HOLDS WITH CORRECTION: `CubicSeedAlong` is
(CUB-SEED) exactly, at betaAt L M (K j) g_0, frequently in j. The single open hypothesis of
the SU(2) gap chain on this entry.

**M1b (PUR-io).** KERNEL (Offset.lean L701; rebuild 1691). Kept; retired as a target.

**M1c SLAB-EC.** (C, Thm 3.3) If at infinitely many calibrated cutoffs, for all large
spatial periods v, the slab Doob kernel at physical thickness tau_* satisfies
abs(P_v^(N_j) on the invariant complement of the constants) <= kappa_* < 1 together with a
free-end gradient contraction with a constant independent of the slab length and of v, then
ExpClusters holds at m = log(1/kappa_*)/tau_*, hence M0, with no early trace bound and no
1024 | l condition. Status: PROVED-unchecked (C). Risk: R0 as a consumer; its hypothesis is
the lattice gap in operator form (R2 as an input). Points to check: whether Theorem MET and
the drift theorem (rows 2033, 2039) deliver both clauses (C's remark); the torus-to-cylinder
passage; the match with Stage0's `Inputs` and `ExpClusters`. Tool: Codex check (agy-written,
rule 12 (d)); then Lean.

**M1d CUB-UNIV(G).** (N, Thm CUB-UNIV(G)) For compact simple G with faithful rho:
Phi_G(beta; N, q) <= (q - 1)/(27 x 5042), N >= 3, q >= 3, implies the Theorem S seed
theta_((2qN)^3)(qN) < 1/5041 and log(lambda_0/lambda_1) >= 0.04/(qN) on every cube of side
2^(k+1) q N. Status: PROVED-unchecked (N); it rests on E0 and on the Lean theorems CP,
lemmaE' and S being stated for abstract TorusData (to verify). Scope: simply connected G~ or
the [B] = 0 sector; for a bundle-summed quotient the hypothesis is expected to fail (Q2).
Tool: Codex check; Lean instantiation for G.

**M1e Theorems S, SH.** Checked (rows 697-699; 705, 707, 959); Lean `wilson_theoremS`
(rows 1508, 1525).

**M1f One-cell decay.** (A, (1)-(5)) On a torus tiled by coarse cubes of side b with a
register prescription of degree at most D, if each open-boundary cube tensor satisfies
T_x = W_x^- (sigma_x^(1/q) + E_x) W_x^+ with norm of E_x in S_q at most
epsilon <= 1/(100(D + 1)), then connected correlations decay like exp(-kappa dist), and
with reflection positivity 0 <= C_F(k a) <= exp(-m (k - k_0) a) C_F(k_0 a), m = kappa/b_+.
Status: PROVED-unchecked (A). Risk R0 as a consumer; A's example (9) shows the certificate
is not necessary for a gap. Tool: check only if route L is chosen.

### 4.4 The ultraviolet leg

**M2a Scale lock.** On the release's calibrated trajectory beta_K = betaAt L M K g_0, the
physical box coupling that rows 2032-2054 use (u_t = 4/x_t at physical side t) stays in a
fixed compact interval of the weak regime for all K >= K_0, and the chain's constants are
uniform on that interval; equivalently, beta_K minus the one-loop value at the physical
scale t L^K is O(1) once the two-loop logarithm is accounted for. Exact form to be fixed
against check 2057 section 1.5 and row 1940 (Test A). Status: OPEN. Drafts: N (UV-L2),
A (U1, (10)), F (inside UV-RATE). Risk R0. On file: PurIo.lean gives only
beta_K/(K log L) -> 11/(3 pi^2); the calibration is a least root of one tr F^2 covariance at
a fixed physical distance (row 1449), which is a physical renormalisation condition (ARGUED:
this is why a lock is plausible). Tool: a weak-coupling theorem from the release's
first-passage calibration and the account's trajectory bounds; a decisive yes or no.

**M2b UV-RATE.** (F (U1)-(U2)) There are k_T, C_U and, for K >= k_T, a law rho_K of block
fields at spacing L^(-k_T), obtained from the Wilson law at cutoff K by exact block steps,
such that for every admissible physical side l: Phi_K(l) = F_l(rho_K) with F_l independent
of K, and abs(F_l(rho_(K+1)) - F_l(rho_K)) <= C_U (l L^(k_T))^4 L^(-2(K - k_T)). O's split:
M2.a shooting to a terminal coupling; M2.b difference contraction L^(-(c - v)K) per unit
terminal volume, large fields included; M2.c abs(log Z_1 - log Z_2) <= C_H V delta_K with
chessboard bounds at seams and a refill that respects winding (pi_3(G) = Z). Status: OPEN.
Drafts: F, O. Risk R0 (a weak-coupling statement). On file: rows 924, 925 (lemmas hold,
cross-provider); 1332, 1335 ((A1) inside Theorem T); 1454 ((A1-LEAN) missing; split into
(M1) local parts and (M2) vacuum part); 1557, 1558; 1751, 1752 (exact carry of X). Tool:
constructive renormalisation of Balaban's kind; it also yields E4.

**M2c K-uniform class.** (C LEAF-3) The pushed-forward coarse law at a fixed physical scale
lies, for every calibrated cutoff, in one presentation cone (head x A_cl(V) with x in
[x_pert - B, x_pert], polymer norm at most x_pert^(-1/3), wild-history weights at most
exp(-c x_pert^(1/2) abs(X))), with conditional small-field floors next to large-field
islands (CA-II Proposition 8.6, route R1). Status: OPEN. Drafts: C. Risk R0. Use: only with
a band statement uniform over the cone, which must then exclude the examples of rows 1953
and 1963 (checks 1958, 1966). Tool: constructive renormalisation with explicit constants.

**M2d Weak step.** (F WEAK-STEP-U; row 2032 (6)) A cutoff-independent negative step
Phi_K(L s) - Phi_K(s) <= -a_s (3q^4/4 - 5/2), a_s = 11 x_s log L/(8 pi^2), at every late
calibrated cutoff for s in the weak zone; reduced conditionally (check 2057 HOLDS) to
(S) <= (A) <= (P), each input strictly stronger than the one it implies; plus (WRAP-H) (the
relative mass of wrapping large-field histories on the smaller torus; needs CA-II
Proposition 8.6; the reduction of row 1938 FAILS, check 1939), (REP) and (POS).
Status: OPEN. Drafts: F (rank 3); C and N's evaluation say stop. Risk R1. Tool: weak-coupling
renormalisation; chain extension stopped by the lead after check 2057.

### 4.5 The band (M3): one leaf per sufficient form

**M3-A IR-LOSSY.** (F 4.4) There are kappa < (3/2) kappa_1 and delta > 0 such that, for
infinitely many K, D_q(beta_K, N) <= delta/2 for some admissible N <= exp(kappa beta_K).
With M2b and delta = (q - 1)/81 this gives (CUB-SEED) at every late cutoff (Theorem T,
check 1335; F Proposition 2L; O Section 4). O's equivalent target (M1 with M1.c): for every
beta >= beta_0, every coupling s in [0, beta] and every periodic Wilson state at s,
abs(Cov(F, G)) <= C (1 + abs(supp F) + abs(supp G) + d)^p norm(F) norm(G) exp(-d/X(beta)),
X(beta) = C exp(r alpha_1 beta), r < 3/2, plus a torus comparison of plaquette means.
Status: OPEN. Drafts: F, O. Risk R1 (O: "a lattice-level, quantitative form of the gap
problem"). On file: the 2D template (rows 1007, 1009, 1010; readings of unrefereed
preprints, GUIDE). Tool: a new non-perturbative inequality (M5).

**M3-B BAND.** (F form B; (EB-cub) of row 1930) There is J, the same for every late cutoff,
such that Phi <= D_0 at the last weak side l_gamma implies Phi <= (q - 1)/81 at side
L^J l_gamma. Engine versions: C (LEAF-4 then LEAF-5), N (CORE-L1, CORE-L2, CORE-L3), O (P4
then P5). Status: OPEN. Risk R2 as stated (the crux in cutoff-free form, row 1930); progress
only through a scale-stepping inequality (M5). Tool: M5.

**M3-C1 SIGN.** (F 4.5) I_q(b, n) = 6(qn)^4 [u_(qn)(b) - u_n(b)] >= 0 for every K >= K_0,
every b in [beta_K, beta_(K+1)], n = l L^(K+1), every physical side l >= l_w (u_n is the mean
of 1 - (1/2) tr U_p on the n^4 torus). By the identity (I2) it gives
Phi_K(L l) <= Phi_(K+1)(l), hence with a cutoff-uniform bound at l_w (SV1) a bound at every
larger side ((BDD-Delta)); not the seed. Status: OPEN (one-loop in the weak zone; open in the
band). Drafts: F. Risk R0 (strictly weaker than the seed). On file: (MONO-Delta) of row 720;
(I1) is Theorem D (f) (rows 697, 699); (I2) re-derived independently by C (Prop. 5.1 (2)).
Tool: a refutation-only GUIDE first, then an exact comparison of one local mean on two tori.

**M3-C2 RIGID.** No uniformly recurrent critical element in the limit set of the trajectory
((LIOU)). Status: OPEN. Risk R2: by Theorem CR (row 1017; cross-provider check HOLDS AFTER
CORRECTION), (W) holds iff (BDD-Delta) holds and no such element exists. On file: row 1028
(unchecked): the version that keeps the ultraviolet data is (PLATEAU), OPEN, no mechanism.
Tool: none known.

**M3-L1 Fine modes.** (A (7)) After an exact open-index recoding of the Wilson cube into
scale factors, every fine shell r > r_0 has conditional matrix residual
norm(D_r) in S_16 <= A_K (2^(-eta r) + (1 + r)^(-1)), constants fixed before r_0, j, M,
large fields included. First test: the open-face one-vertex response, where the term linear
in g_r must cancel with the same matrix on both sides of a wire (an upper bound C g_r alone
gives a harmonic majorant, which (6) cannot sum). Status: OPEN. Drafts: A. Risk R0. On file:
A's (6) (square-summed residuals; PROVED-unchecked, after Ricard-Xu), (8) (free Fejer
decomposition; PROVED-unchecked) and the cubic-vertex variance test. Tool: an exact
perturbative computation with open colour indices, then constructive renormalisation.

**M3-L2 Enclosure.** (A test 2) A retained space of dimension at most N(K, b, r_0),
independent of j and M, and a finite matrix C enclosing B_0 - tau_0^(1/16) with S_16 error at
most epsilon_*/4, uniformly on the required cutoffs. Status: OPEN. Risk R0. Tool:
renormalisation with open indices up to a fixed weak scale, then finitely many contractions.

**M3-L3 Crossover size.** (A test 3) norm(C) in S_16 <= epsilon_*/2 on each enclosure; with
(6) this gives norm(E_x) < epsilon_*. Status: OPEN. Risk R1: the order-one content sits
here. Tool: a certified finite matrix inequality (exact or outward-rounded, Lean-checked).

**M3-F1 Slab flux (F).** (row 2055, input (F)) There are b_0 >= 1 and infinitely many
calibrated cutoffs such that, on every cube of the prescribed side, for the moment
polynomials Q and G_(i,v) of row 2055's (7) (degree cutoff v_* = 2048 s + 1,
s = 1 + ceil(beta) + ceil(log_2 d)), there are a pin-independent array h_ji >= 0 with row and
column sums at most 1/16 and entries at most 1/(16 b^3), and fluxes with
-sum_j div_(w_j) F_(ji,v) = G_(i,v) and abs(F_(ji,v)(w)) <= h_ji Q(w) abs(v). Row 2055
(PROVED-unchecked, astra) gives from (F) both calibrated drift inputs and, with Corollary
PUR, (PUR-io). Drafts: N (C-II), lane. Risk R1-R2 (N: (F) at one b_0 is nearly as strong as
the gap; row 2055 shows passing purity does not imply (F)). GUIDE 2056 is running.
Tool: a new non-perturbative inequality.

**M3-F2 Hierarchical slab doubling.** (N CORE-L5) A doubling inequality that takes the
flux bounds at slab thickness b to thickness 2b with contraction. OPEN; not yet stated
exactly; must be written before any proof row. Risk unknown until stated.

**M3-F0 Channel anatomy (diagnostic).** (N CORE-L4; N's evaluation, rank 1 (b)) The exact
mode in which (F) fails for 4D compact U(1) at physical slab thickness, and the
non-abelian term that enters that mode for SU(2). OPEN. Tool: an exact computation (a GUIDE
in role; it rejects only the implications it violates).

### 4.6 The exit (M4) and the engine (M5)

**M4 Exit.** For a stiffness monotone X of M5: if X <= x_exit at physical side R at
infinitely many calibrated cutoffs, then (CUB-SEED) holds at side C R (or (H-slab) at
thickness C R) at those cutoffs. Status: OPEN. Drafts: O (P5), C (LEAF-5), N (CORE-L3).
Risk: R2 if stated as entry into an effective-action ball (row 1957, check 1964); R1 if
quantitative. On file: exits up to 11/25 and 123/250 at fixed coupling (rows 1912/1916,
2016/2017). Tool: order-one statistical mechanics (C proposes certified SDP or interval
bounds at fixed explicit couplings). Avoided altogether when the monotone is Phi itself.

**M5-0 Gain thresholds.** PROVED-checked as arithmetic (Theorem T, row 1332, check 1335 by
gpt-6.2-astra): kappa < (3/2) kappa_1, i.e. a gain fraction f > 2/3 with the L^(-2) carry;
f > 1/2 with an L^(-4) carry (O); loss (d + 2)/d in dimension d (F). Two conventions meet
here: F's kappa_1 = 3 pi^2/11 is a size exponent (log size per unit beta); O's "kappa_1" is
its inverse, the one-loop gain rate g_1 = 11/(3 pi^2) per unit log-scale. "Size exponent
below (3/2) kappa_1" and "gain rate above (2/3) g_1 = 22/(9 pi^2)" are the same condition.

**M5-P Dressed stiffness (route P).** (O 3.3) P1: a class of (cell, boundary data,
strengths) closed under conditioning on the 3-skeleton of a tiling, exactly or up to paid
events. P2/P-c: a dressed normalisation N_c, additive over tilings, equal to the curl
energy on smooth data, with a roughness weight read on block-averaged data. P3/P-a: the
start H_c(1; a theta) <= b times the curl energy of the classical harmonic extension at the
trivial pin (a Schrodinger-functional bound). P4: the gain, H <= h N at side R implies
H <= (h - kappa log L + C) N at side L R with kappa > (2/3) g_1. P5 = M4.
P6: uniformity in strengths in [0, b]. P-b: the Gaussian-order gain fraction of one design,
the logarithmic coefficient of Cov(X, Y)^2/Var(Y) against N, compared with (2/3) g_1.
P-d: on thin boxes the design must reduce to the 2D gain (Lemma EMB, HOLDS cross-provider).
Status: all OPEN. Ingredients on file: Proposition A (exact Hessian), Proposition W (Ward
identity with bracket), the 4D shell sum (1/(8 pi^2)) log (row 1011; A and W HOLD in the
gpt-6-astra check). Risk: P4 is strictly stronger than M3-A (O says so); it is the target of
a method, not a reduction. Tool: P-b is an exact Gaussian computation; P4 is new mathematics.

**M5-Sigma Holonomy stiffness.** (C LEAF-4) Sigma_v(0) <= x_pert + 1; if
Sigma_v(m) >= x_cross and v_c >= 16 x 2^m then Sigma_v(m + 1) <= Sigma_v(m) - (1/2) b_0 log 2,
for every law in C's cone. OPEN. Risk R0 (C: a theory with an infrared fixed point below
x_cross satisfies it, so it is weaker than the gap). Caution K2: uniform over a class.
C's kill test: run Sigma on 4D U(1) and 5D SU(2).

**M5-SF Schrodinger-functional stiffness.** (N CORE-L1, CORE-L2) Shelf:
K_SF(L r) <= K_SF(r) - c_1 while K_SF(r) >= y_pert, uniformly in K. Crux:
K_SF(L r; beta_K) <= K_SF(r; beta_K) - delta_G(K_SF(r)) with the infimum of delta_G over
[K_crit, y_pert] positive, uniformly in K. Then CORE-L3 = M4. OPEN. Risk R0 for the shelf,
R1 for the crux. On file: none in the lane; the SF coupling and its step-scaling function
are standard lattice objects (GUIDE, recalled). Tool: new inequality; N's lines: a
variational trial measure for an upper bound, slab composition, orbit-space curvature.

## 5. Unchecked claims the combined tree relies on, ranked by load

Rank by how much of the tree rests on the claim. "Check" says what a different provider
must verify. Rule 12 (d): agy- and Claude-written notes are checked on Codex; Astra-written
proofs get batched Claude Opus checks.

| # | Claim (author) | What rests on it | What to check | Checker |
|---|---|---|---|---|
| 0 | OpenAI's all-group existence (CITED-claimed; row 692 is a reading record) | E, N, part of O3 for every G other than SU(2), unless E3 ports them | not a proof check: read the definition files and the assessment, answer E2 (i)-(iv), replay the kernel | cheap reader, then Opus applicability read; lead replay |
| 1 | OS-UNIV(G) and CUB-UNIV(G) (N) | M1d and E0: the centre-free consumer for every G other than SU(2) | the five PairWeight axioms for Z_G; that Lean's CP, lemmaE' and S are stated for abstract TorusData; the constants ((2q/(q-1))^3 <= 27 for q >= 3; exp(1/5042) - 1 < 1/5041; the 0.04/(qN) gap); the scope (G~ or [B] = 0) | Codex xhigh |
| 2 | SLAB-EC, Thm 3.3 (C) | M1c: the entry of every contraction engine (route F, MET and drift exits, C's LEAF-5); the removal of s(u_0) | that MET and the drift theorem deliver both clauses of (H-slab) uniformly in the spatial period; the torus-to-cylinder passage (the gradient clause against the v^(3/2) diameter); the match with Stage0's Inputs and ExpClusters (frequently-in-j per test, odd times, tr F^2 supports) | Codex xhigh |
| 3 | G-DESCENT, Thm 2.3 (C), with A's lattice transfer | Q1: YM(G) for every group with pi_1 nonzero | the reducing-subspace argument and the spectral compression; equality of local moments with the cover (A); the discrete theta choice in the [B] = 0 sector | Codex (C); batched Opus (A) |
| 4 | Row 2055: (F) gives both calibrated drift inputs and (PUR-io) (astra) | M3-F1 and route F | only when a row builds on (F) (after GUIDE 2056); if item 2 holds, narrow it to (F) giving 4AB <= 1/4 and the angular remainder (10) | Claude Opus |
| 5 | A's (2), (3), (5), (6), (9) and the cubic-vertex test (astra) | M1f and route L | (6), the even-q martingale inequality (A cites Ricard-Xu); the polymer count (3); the spectral step (5) | batched Claude Opus, only if route L is chosen |
| 6 | L-HYP, Lemma 3.2 (C), and A's same remark | R4: the Minkowski form of the gap | the boost argument for null and timelike points | one item of the Codex check |
| 7 | Prop. 3.1 (1)-(3) (C): all-mirror Gram positivity, Karcher block average | E0 (diagonal mirrors), E3 (block averaging for general G) | the positive-definite Gram series for every mirror type; convexity radius and equivariance | Codex, with item 1 |
| 8 | G-TORUS-WARN, Thm 2.4 (C) | nothing (a scope note) | quantifiers and normalisation, only if a row acts on it | none now (rule 12 (g)) |
| 9 | LIFT-GOLDSTONE, NEUTRAL-CEIL (N's evaluation) | nothing: the bare one-step rows stop for consumer reasons (check 2017) | only if a row uses them to steer | none now |
| 10 | PARAMAG(G) (N) | motivation only | textbook background-field computation | none |
| 11 | (I0)-(I2) and the no-exact-stall fact (F) | M3-C1 | (I1) is Theorem D (f), checked (rows 697, 699); (I2) re-derived independently by C (Prop. 5.1 (2)) | none needed |
| 12 | The window r < 1 + (c - v)/4 (O Section 4) | M5-0 | it is Theorem T's window, checked (row 1335) | none needed |

Lane rows the tree uses that remain author-only: row 1028 ((PLATEAU); form C only);
row 1672 (the purity size estimate; GUIDE in the consumer comparison only); rows 1007,
1009, 1010 (readings of unrefereed 2D preprints; template only, GUIDE).

**Claims that look too strong, and what would have to be checked.**

1. N: CUB-UNIV(G) "covering G_2, F_4, E_8, and SO(3) identically". The implication holds
   for SO(3), but for the bundle-summed SO(3) theory its hypothesis is expected to fail
   (Q2). Check: restate the scope as simply connected G~, or the [B] = 0 sector.
2. N (Theorem ASSEMBLY) and C ("THM-JW proved from LEAF-1..LEAF-5"): a gap "for every G".
   No single seed or single estimate serves all groups. Per group one must check: the
   existence theorem on that group's trajectory (E2 or E3); the consumer port on its
   witnesses and the compatibility of the two trajectories (M0-G; O's M4.a); the positivity
   axioms (E0); the slope formula; and, for pi_1(G) nonzero, the torus scope (Q2).
   Constants depend on G (dim g, h^v, convexity radius). GUIDE: SU(N >= 5) Wilson is
   believed to have a bulk transition, so the bare-coupling path differs by group.
   F's hope (R4) that one group-blind estimate serves every G is the same claim in a
   weaker form; it needs the same per-group checks.
3. C 4.2: the UV flow "isolates the entire non-perturbative content ... onto the single
   terminal coarse marginal". ARGUED; true only given LEAF-3 (M2c), and then its band
   statements are uniform over a class (K2).
4. C LEAF-5 "escapes every checked obstruction on file". A scope claim. The two-well kill
   test passes (row 2039, check 2053); class-uniformity still meets rows 1953 and 1963.
5. C LEAF-1: "only Lie-algebra dimension factors change" in the port. GUESSED; F lists
   SU(2)-specific steps that must be replaced.
6. C LEAF-2: the C-odd and higher fields need "no new running couplings". Composite fields
   mix with lower-dimension fields and need power subtractions (A's U2).
7. C: an explicit perturbative threshold of 10^4-10^5 "witnessed by row 1922". Row 1922
   bounds one chart's linear price (CURV-L), not a general threshold.
8. C 1.1: proofs "must" work on the covers first. The [B] = 0 sector of G does the same.
9. N 2.2: paramagnetism is "the ONLY mechanism" shared by every G. GUESSED. N 2.2: a
   cutoff-independent window of "4-6 dyadic doublings". GUIDE.
10. N 1.2: a uniform lattice gap "immediately gives unique infinite-volume limits". It
    gives a unique vacuum of the constructed limit (KERNEL for SU(2)); uniqueness of the
    infinite-volume limit across sequences needs more (N's own qualifier).
11. O 0: "Existence is no longer the open half". Conditional on E2.
12. C Thm 3.3 "removes s(u_0) from the critical path". True only if the slab tools deliver
    (H-slab) uniformly in the spatial period (item 2 of the table); otherwise the
    hypothesis is the gap itself.

**Citation statuses corrected here.** F calls Theorem T author-only; check 1335
(gpt-6.2-astra) HOLDS AFTER CORRECTION. F reports no verdict on Lemma CEN+; its
gpt-6-astra check keeps it with scope corrections and leaves the broad no-go unproved.
F says the cross-provider check under Theorem CR was never run; row 1017 records a
gpt-6-astra check, HOLDS AFTER CORRECTION (row 1024's remark predates both that check and
row 730's cross-provider check of ZD and ZD-c). O is right that Lemma CEN of row 1011 FAILS
cross-provider.

## 6. Conflicts that need a decision, with my recommendation

Each recommendation is ARGUED. None rests on a numerical result.

**D1 Which consumer.** Options: (PUR-io); (CUB-SEED); ExpClusters directly; C's
slab-to-ExpClusters bridge. Recommendation: ExpClusters is the formal end of every route.
Seed-type engines enter by Theorem CUB (KERNEL; check 1932). Contraction-type engines enter
by SLAB-EC after the Codex check of section 5, item 2. (PUR-io) stays a Lean theorem but no
new row targets it: it reads the centre, is far deeper in the infrared (row 1672, GUESSED),
needs an early trace bound when fed by slabs (row 2055), and its 1024 | l geometry broke the
TERM port (rows 1825, 1828). None of the five drafts aims at it.

**D2 A centre-free route.** Needed for G_2, F_4, E_8, and harmless for SU(N): ExpClusters
and Theorem CUB are already centre-free. Recommendation: every new band row is stated for a
general simply connected G~ and instantiated for SU(2) first (O's advice); centre devices
(neutral projection, twists, vortex free energies) may serve only as SU(N)-specific aids,
never as a load-bearing step of the universal route.

**D3 Does (CUB-SEED) fail on T^4 when pi_1(G) is nonzero?** For the bundle-summed theory,
yes in the expected confined regime: I re-did C's arithmetic (section 3.1), and the floor
3(q^4 - 1) log abs(Z_0) is the count of nearly degenerate magnetic flux sectors on T^3. The
hypothesis "all twists screen" is physics, not a theorem here. Recommendation: accept Q2 as
a scope note; route around it by Q1 (construct G~; on tori use G~ or the [B] = 0 sector);
correct N's SO(3) clause; order no check now, because no row acts on Q2 (rule 12 (g)).

**D4 Existence for every G: a port or OpenAI's claim?** Recommendation: run E2 (a reading
and a replay) before any port work. The answer sets the size of E3 and part of O.

**D5 An explicit weak floor?** Recommendation: no. O and N's evaluation agree; check 1752
says the release floor is not an error constant for another block map. Explicit numbers are
needed only if a certified band step needs them (C's plan); decide then.

**D6 The weak side after check 2057: prove (S) or (6) directly, or tie u_t to beta_K?**
Recommendation: tie u_t to beta_K first (leaf M2a). Reasons: every calibrated weak-coupling
statement needs it (the weak chain, form B, N's initialisation C-I.1, C's starting
coupling); it is a decisive yes-or-no question inside the release; (S) and (6) test the same
signed contrast to about 1/128 relative accuracy (check 2057), which is hard and serves only
form B's weak leg. Park direct (S) or (6) attacks until form B is chosen over form A.

**D7 Form A or form B as the primary band form.** Recommendation: A primary (the solved 2D
twin has its shape; its UV leg M2b is a weak-coupling theorem and also gives the unique
limit E4); B is the cutoff-free frame for the same engine. Revisit after P-b and M2a.

**D8 Is route P (a dressed stiffness iteration) alive?** Yes, by rule 12 (g): the checked
obstructions cover undressed moves only (section 3.8). Recommendation: screen designs with
P-b before any proof row.

**D9 Bare fixed-coupling strong-edge rows.** All five drafts (and N's evaluation) say stop:
no consumer reads bare beta below the release floor (check 2017, "meaning of the band"),
and entry into the effective-action exit carries no information (row 1957, check 1964).
Recommendation: stop.

**D10 Class-uniform statements (C's LEAF-3, LEAF-4, LEAF-5) or trajectory statements.**
Recommendation: trajectory statements, or a class that provably excludes the two-Wilson
weights of row 1953 and the laws of row 1963 (requirement K2).

**D11 Which monotone for the engine.** Recommendation: prefer the cubic defect Phi when
two candidates tie, because the consumer reads it directly and no exit leaf is needed.
P-b measures the efficiency of a lower-bound method (a test current) for a given monotone;
run it first for the dressed stiffness (O) and for the Schrodinger-functional coupling (N).

**D12 Route L (A's one-cell estimate).** Recommendation: keep it as an exploratory
alternative; run its first test (M3-L1, the open-face one-vertex response) when a strong
slot is free after P-b. No other draft has this idea; it is the only local form.

**D13 Wide or narrow reading.** Owner's decision. Recommendation: the skeleton aims at the
wide reading; milestones for SU(2) are stated in the narrow reading.

**D14 Neon's three proposed rows.**
(1) Check row 2055 and compute the U(1)-versus-SU(2) anatomy of (F). REFINE: wait for
GUIDE 2056; run the anatomy (M3-F0) before any proof row on (F); check row 2055 only when a
row builds on (F), and narrow the check to the late-time drift part if SLAB-EC holds, since
then the early trace part is not needed. (F) at one b_0 is nearly as strong as the gap
(N's own note), so it does not lead the queue.
(2) Lock betaAt to u_t at O(1) and decide (WRAP-H). AGREE on the lock (my row 2, leaf M2a).
DEFER (WRAP-H): it serves only form B's weak leg through the account's terminal
representation, and check 1939 found the reduction to Proposition 8.6 fails.
(3) A non-abelian centre-flux or vortex free-energy scale-doubling inequality. DISAGREE for
the universal path: it reads the centre, so it fails K4 (G_2, F_4, E_8), and the published
vortex inequality it would revisit is disputed (row 1904: Tomboulis's large-beta step is
unproved outside high temperature). REFINE to a centre-free scale-doubling screen (P-b),
whose controls are 4D U(1) and 5D. A centre-flux version may run as an SU(N)-only side lane.

## 7. Open leaves ranked by what a proof would move, and the next three rows

Rank first by what a proof would move toward the full problem, then by whether a proof is
possible in kind today.

| # | Leaf | A proof would give | Kind | First unit of work |
|---|---|---|---|---|
| 1 | M3-A IR-LOSSY (M3-B is its cutoff-free twin) | with M2b: (CUB-SEED) at every late cutoff, hence the SU(2) gap; with E2/E3 and M0-G: the gap for every G | new non-perturbative inequality; no method known | the engine screen P-b |
| 2 | M5 engine: P4 (dressed stiffness gain above (2/3) g_1), or CORE-L2 (SF decrement), or Phi as a Lyapunov function | the proof of 1 | new mathematics | P-b; then P-a and P-c with P1 |
| 3 | M2b UV-RATE, with M2a | form A's leg; the unique limit E4; cutoff continuity | weak-coupling constructive theorem, provable in kind | M2a; then (A1-LEAN)'s parts (M1), (M2) (row 1454) |
| 4 | E2, then E3 | existence with the axioms for every compact simple G | reading and replay; then a port | E2 |
| 5 | O1 and O2 (composite fields, stress tensor) | the wide reading of "exists"; R2 by A's stress route | constructive QFT of composite operators | the owner's decision O0; then A's U2 at dimension at most 4 |
| 6 | M0-G with M1d | the consumer for every G | Lean port; check | the Codex check of section 5, item 1 |
| 7 | M4 exit | needed only for stiffness monotones | order-one statistical mechanics | state it quantitatively for the chosen monotone |
| 8 | R2 | O(4) for tensor fields and other G | OS and harmonic analysis | after M and O2 (A's route) |
| 9 | M2d with (WRAP-H) | form B's weak leg | weak-coupling theorem plus an open item of the account | parked (D6) |
| 10 | M3-L1 to L3; M3-F2 | the alternative forms L and F | perturbative test; then new inequality | M3-L1 one-vertex test; write M3-F2 exactly |

Leaves 3, 4, 5, 6 do not depend on leaf 1 or on each other, except that 3 and 9 read the
same open statements of the account, and 6 needs the witnesses of 4.

**The next three rows I would run.**

1. **P-b, the engine screen (crux; feeds leaves 1 and 2).** Target: for 4D pure Yang-Mills
   with group G~ (SU(2) first, formulas kept general), compute at Gaussian order around the
   classical background the gain rate of the Cauchy-Schwarz current-variance lower bound for
   at least two dressed move designs: (i) a change of block-averaged boundary data along a
   constant Cartan background (the Schrodinger-functional direction); (ii) a design of the
   author's choice. Compare the logarithmic coefficient with (2/3) g_1 and with g_1/2.
   Controls: 4D U(1) must give zero (no bracket); 5D has no logarithm; on thin boxes the
   design must reduce to the 2D gain (Lemma EMB; GUIDE: the 2D O(4) engine takes the full
   rate, O(3) half, row 1009). Criterion fixed before the run: a design survives for form A
   only if its fraction exceeds 2/3. Exact symbolic work; any proof step checked by exact
   arithmetic or Lean. This is the GUIDE-role row that rule 12 (e) asks for before a proof
   attack on P4. A strong model (Fable 5.2 or gpt-6.2-astra max).
2. **M2a, the scale lock (the weak-side decision check 2057 asked for; first unit of leaf 3).**
   Target: decide whether the release's first-passage calibration (betaAt L M K g_0) holds
   the box coupling u_t of rows 2032-2054 in a fixed compact weak interval for all late K,
   and state the lock in the exact form the weak chain needs; or prove a drift and give its
   size. gpt-6.2-astra max on Codex, then a Claude Opus check (rule 12 (a), (d)).
3. **E2, the reading of OpenAI's all-group claim (first unit of leaf 4).** Target: read
   PublicWilson.lean, PublicTheory.lean and the working group's assessment
   (yang-mills-group/OpenAI-YM-20261028, commit 3456e5e75) and answer E2 (i)-(iv); also
   record for which groups Balaban's papers and the account state their theorems. Then the
   lead replays the kernel on the Mac mini. A cheap reader for the files, an Opus
   applicability read after; downloads in their own empty folders, nothing committed.

Side row, before any row builds on them: one consolidated Codex check (xhigh, targeted) of
section 5, items 1, 2, 3 (C's part), 6 and 7. Running now: GUIDE 2056 (on (F)) and GUIDE
2058 (on (P)); read them only in the direction they bound (rule 12 (h)).

Comparison with N's evaluation (D14): its row 2 is my row 2 without (WRAP-H); its row 1
waits for GUIDE 2056; its row 3 is replaced by a centre-free screen (my row 1).

## 8. The real difficulty, as the five drafts jointly see it, and the distance to a solution

**In one sentence (ARGUED; the joint view).** One must prove that some non-perturbatively
defined running coupling of four-dimensional Yang-Mills (a dressed stiffness, a
Schrodinger-functional coupling, a finite-size free-energy defect, a slab flux or a
one-cell norm) keeps running, by at least a fixed fraction of the one-loop rate per scale,
through the band of scales where the coupling is of order one, until the theory clusters;
and the inequality must be exact at order-one coupling, uniform in the cutoff, annealed,
centre-free, and false for the twins that have no gap.

Why each property is forced (drafts and checked rows):

1. No small parameter. Weak-coupling control (Balaban; the release) needs a small
   coupling; the strong exits on file stop near beta = 1/2 at fixed bare coupling. Between
   them the coupling is of order one over a finite but not small number of scales (all five).
2. The exact tools are blind. Reflection positivity, chessboard bounds, Gaussian
   domination, transfer positivity, convexity, the doubling identities and the
   kernel-general slab criteria also hold for 4D U(1), for 5D, and for weights with a
   first-order transition (F R3; N F1-F5; rows 1382, 1948, 1952, 1953, 1958). So the
   estimate must read the Wilson weight quantitatively.
3. The one-loop sign does not decide. Asymptotically free theories with an infrared fixed
   point share it (F R5, N F4, C; GUIDE). The estimate must use what pure gauge theory has
   and they lack (positivity of the measure in the band, F R6), beyond any finite order of
   perturbation theory.
4. The two-dimensional tool does not transfer as it is. Its soft move is a global symmetry
   whose cost is uniform over every boundary condition; Yang-Mills has no continuous global
   symmetry on gauge-invariant data, and every undressed move costs like a mass on rough
   data (checked: B', BH, H', C1). So the move must be dressed, which is a renormalisation
   step inside the band (F, O, row 1380). O names this the one missing ingredient of three.
5. No centre. G_2, F_4 and E_8 have a gap and no centre, so the mechanism cannot be flux
   confinement (all five).
6. No worst case. Pin-uniform and end-uniform forms fail at their checked scopes (F R1).

What is not the difficulty (F, O, C, N agree): the infinite family of cutoffs (with the UV
constants fixed, the infrared estimate concerns one finite system, F remark 1); sharp
constants (a loss up to the power 3/2 of the true size is allowed); the centre; existence
for SU(2) and tr F^2; the consumer algebra.

A second difficulty of a different kind is size: existence for every G (unless E2 shows
OpenAI's claim covers it), the wide field content with a stress tensor, and the UV carry
are large constructive builds of a known kind.

**How far the lane is from a solution (ARGUED, with anchors).**

- SU(2), narrow reading: two leaves separate the record from the gap: the band (M3) and
  its UV leg (M2b, or M2a with M2d). On the band the lane has no proved step on the
  calibrated trajectory. The strong side is a fixed-coupling exit (123/250, and 1/2 when two
  planar periods are at least 14, for the bare Wilson weight and terminal effective-action
  exits; the polymer ball 11/25; rows 2016/2017, 1912/1916) with no trajectory consumer. The
  weak side is existential above 2^2800 (rows 1464, 1467). The only trajectory-specific
  facts are the one-loop sign of the cubic step (row 2032, check 2034) and conditional weak
  chains whose inputs are strictly stronger than what they imply (check 2057). No draft has
  a design with a proved first lemma. The crux is at the design-screen stage, not at the
  lemma stage. The UV leg is provable in kind but has stayed open since row 924.
- The full Clay statement: add E2/E3, M0-G, O1-O3 and R2: known kind, large, possibly
  shortened by E2.
- In one line: one missing idea (an order-one engine), plus three large builds of a known
  kind.

## 9. Reading state, method and non-claims

- Read in full: the five drafts; N's evaluation; the crux card; the last 60 lines of the
  band ledger; rule 12; the RESULT text of rows 2030-2058. Read as RESULT text only: the
  rows listed in the header. Read in part: `library/gap-driftcal-astra62.md` lines 85-125;
  `lean/gapchain/GapChain/Stage0.lean` near L228 (the ExpClusters definition).
- Not read: the drafts' scripts and Lean files (the lead's replays are recorded in rows
  2043-2047); the notes behind the cited rows; the Jaffe-Witten text; OpenAI's and the
  release's Lean sources; Balaban's papers.
- No new theorem is claimed. My own derivations are labelled ARGUED: the arithmetic check
  of C's Theorem 2.4 (2) and its physical reading (3.1, D3); the reading that SLAB-EC's
  hypothesis is the lattice gap in operator form (3.5); a free-particle size count for the
  cubic entry (3.5, GUIDE); the resolution of the conflicts in section 6.
- No script, Lean run or numerical run was made, so `ym4d-skeleton-combined/` is not created.
- Checks of this file: none. The combiner is the same model as the Opus draft and the same
  provider as the Fable draft; a cross-provider reading of sections 5 and 6 is advised
  before the skeleton is frozen.
- Credits: Ethan Sussman and Levent Alpoge (with Claude and Codex as authors of their text)
  for the account and the Lean release; Tadeusz Balaban for the renormalisation group on
  which it rests; OpenAI, and Ding, Huang and Yang, for the two-dimensional proofs as read
  by rows 1007, 1009, 1010; OpenAI for the all-group Lean submission (row 692); the authors
  of the five drafts and the lane rows cited by number.

RESULT: Combined skeleton written (row 2048; Claude Opus 5.5, author only, unchecked; nothing proved, no endpoint moved). All five drafts agree: the gap is open for every G, and the one real difficulty is an order-one estimate across the band; for SU(2) and tr F^2 everything else except the UV leg is KERNEL. Tree: descent to simply connected G~ (Carbon's (CUB-SEED) failure for pi_1 != 0 is a scope note, routed around); existence for every G via a reading of OpenAI's claim, then a port; ExpClusters as the end, Theorem CUB as primary entry, SLAB-EC after a check, (PUR-io) retired; the band as an OR-node (IR-LOSSY primary), its engine a centre-free, trajectory-stated monotone with gain above 2/3 of one loop. Check 2057's question: tie u_t to beta_K first. Next rows: P-b engine screen, M2a scale lock, E2 reading.
