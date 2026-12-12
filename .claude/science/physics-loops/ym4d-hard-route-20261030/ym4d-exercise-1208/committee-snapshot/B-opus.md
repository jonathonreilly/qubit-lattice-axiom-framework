# Phase B answer: how I would attack the Yang-Mills existence and mass gap problem (revised after reading the record)

Author: Claude (Opus 5.5), committee member B-opus. Written 2026-12-05.

Status: complete (Sections 0-11).

## 0. Provenance and reading method

- Phase A answer: `committee/A-opus.md` (written without the record).
- In Phase B I read the research record in `~/ym4d-lead` (working clone,
  `FINISH.md`, `library/`). In `~/Projects/Physics` I only searched (for a
  file named in a memory pointer; not found); I rely on nothing from it.
- I did not read the other committee members' answers (`A-fable.md`,
  `codex-A`, `codex-B`). They are parallel answers to this same task, not
  the research record, and reading them would remove the independence
  between committee answers.
- I edited no repository, committed nothing, pushed nothing and posted
  nothing. The only file I wrote is this one.
- Reading log (what I opened, so a reader can check what I relied on) is in
  Section 10.
- "Row N" means row N of `FINISH.md` in the working clone
  (`.claude/science/physics-loops/ym4d-hard-route-20261030/`). "library/X"
  means the `library/` folder beside it.
- Labels. PROVED: a proof exists; I name who wrote it and who checked it.
  CITED: a source states it; I name what was read. ARGUED: a reasoned case
  without a full proof (mine or the record's). GUESSED: my estimate.
- I re-read every load-bearing record statement below in the current
  `FINISH.md` or library file on 2026-12-05. I re-derived no record proof.
  Where a row is "author only" or "checked by no one", I say so.

## 1. Summary

**What the record changed for me.** Six facts.

1. Existence is no longer the frontier. Two Lean constructions by others
   exist: the Sussman-Alpoge YM4 release (with Claude and Codex), which the
   lead kernel-replayed (row 1455), and OpenAI's `YangMills.jointExistence`
   for every simple G (read at reading level, row 692). Neither proves a gap
   or the uniqueness of the infinite-volume limit. The team owns a
   kernel-checked consumer: (PUR-io) gives a fixed-observable continuum
   limit of 4D SU(2) with a mass gap and a unique vacuum (row 1679,
   reproduced row 1691).
2. The band is untouched. Strong endpoint 816009490/10^9 (bare Wilson KP).
   Weak endpoint existential (g^-2 > 2^2800, rows 1464/1467). Lemmas proved
   inside the band: none (yardstick, `FINISH.md` line 72).
3. The 2D analogue of the whole problem was solved in October-November 2026:
   the 2D O(N >= 3) gap (Ding-Huang-Yang; OpenAI) and the massive continuum
   limit of 2D O(3) (OpenAI). In the continuum paper the band is crossed in
   one step: a lossy mixing bound, uniform in the coupling, at one reference
   cutoff, then carried to finer cutoffs by RG (row 1010).
4. The team holds an exact carry: exact-marginal blocking preserves the
   purity carry X exactly (row 1751, checked by row 1752).
5. The direct ports of the 2D mechanisms to 4D SU(2) fail in every form the
   record examined. On gauge-invariant data the only link symmetries are
   central (row 1011, checked by row 1014); pinned gauge twists are
   removable (row 1013, unchecked); and, in row 1380's judgement, undressed
   moves have a mass-like cost on typical fields (its supporting lemmas
   checked by row 1381).
6. Twist ratios and step-scaling couplings (Schrodinger functional, twisted
   Polyakov loop, gradient flow) control only the flux half of the seed. They
   fail at a point with two confining phases (row 720, checked by row 727).

**True shape (revised).** For SU(2) the gap now reduces (ARGUED) to one
lattice theorem plus one carry. The lattice theorem is the 4D analogue of
the 2D O(3) theorem: exponential mixing of 4D SU(2) lattice gauge theory at
every coupling up to a weak reference coupling, with a stated loss in the
mixing length. The exact asymptotic-scaling exponent is not needed. Phase A
was wrong on this point. A stated loss is enough with an approximate carry;
any rate is enough with the exact carry, at the cost of a class problem.

**Essential difficulty.** A disorder mechanism for 4D non-abelian lattice
gauge fields that works where nothing is small. It must use the bracket
(4D U(1) is massless), use d = 4 (5D SU(2) is expected massless at weak
coupling), and control the zero-flux (glueball) sector, which no twist or
running coupling sees. The 2D proofs have a continuous global symmetry and
a ferromagnetic correlation inequality. Pure SU(2) gauge theory has neither
on gauge-invariant data. Nobody has such a mechanism.

**Routes.** Main: "Form B", the 2D architecture. Lane I freezes the target in
Lean as one conditional theorem. Lane T rebuilds the two 2D proofs and the
2D carry as the template. Lane M searches for the mechanism, in three named
sub-lanes, falsifier first. Secondary: 3D SU(2) as a test bed, with caveats;
the thin twisted torus at minimal presence. Form A (explicit RG through the
band) only where the carry needs explicit UV constants.

**First steps.** A Lean conditional "lattice theorem + carry => gap"; the 4D
loss budget, checked; the 2D rebuild; repair rounds on the 2D-port kills that
predate rule 13(g); then the mechanism sub-lanes with one named inequality
each.

**Knowing early.** Twins with exact scope; the carry test (stated loss below
the budget, or class-uniform); the dressing test; the flux-half test; the
equivalence test; reproduce 2D O(3) and fail 2D O(2); name the use of d = 4.

**Not worth effort.** Bare-beta strong-endpoint increments; strong-coupling
effective-action KP as a landing pad; the explicit weak endpoint as a goal in
itself; bounded loop-positivity certificates; worst-case pin classes and
undressed moves; step-scaling or twist quantities as seeds; absolute polymer
sums in the band; Lean receipts off the critical path; short unchecked crux
probes.

## 2. What the record changed (corrections to Phase A)

| Phase A said | The record shows | Effect on the plan |
|---|---|---|
| Theorem U (UV RG with observables) is long work; do it after the crux; packaging last. | Two Lean existence constructions by others (Sussman-Alpoge release, kernel-replayed by the lead, row 1455; OpenAI `jointExistence`, all simple G, reading record row 692; its kernel replay is reported by the yang-mills-group, not by us). The consumer exists in Lean (row 1679, gpt-6.2-astra max; reproduced by Claude Opus 5.5 high, row 1691; axioms propext, Classical.choice, Quot.sound; lean4checker not run). | Existence and packaging are no longer where effort goes. The UV work shrinks to the carry. |
| "The crux cannot be routed around: the continuum gap needs the exact exponent." | Only without a carry. In OpenAI's 2D O(3) continuum paper, one step crosses the band: Proposition 2.1 (ii) at the bare coupling of one reference cutoff, with lossy length X(b) = C e^((4 pi - eta) b), on a box beyond it; the RG only carries the result to finer cutoffs, under the exponent condition (8.3) (row 1010, Claude Opus 5.5 high, checked by no one). (8.3) allows the mixing-length exponent to exceed the one-loop exponent by any factor below d = 2, because the irrelevant contraction is close to L^(-2). Row 1010's 4D transcription (its own arithmetic, unchecked): a factor below 3/2. With the exact carry of row 1751, any positive rate at one reference depth suffices if it is uniform over a class that contains the blocked measures (ARGUED, Section 3.2). | The target weakens from "sharp rate at every cutoff" to "stated loss at one coupling". The budget 3/2 must be checked (step 2 of Section 6). |
| 2D O(3) is "open after more than forty years"; use it as a cheap screen. | Proved twice: Ding-Huang-Yang, arXiv:2611.04908; OpenAI, "Exponential decay in two-dimensional classical O(n) models" (dated 2026-09-23, released 2026-10-06). Primary reading in row 1007 (partial, unchecked). | 2D O(3) is now the template and a reproduce test, not a screen. My Phase A citation status was out of date. |
| Bootstrap (loop equations + positivity) is the first candidate to certify a seed. | Theorem O (row 760, gpt-6-astra; checked by Claude Opus 5.5, row 762, HOLDS): witness families satisfy the radius-two certificate's constraints and violate the seed; per row 762, a certificate must tie the two volumes together or grow with its scale parameter, and must carry information that the witness families violate. | Fixed-radius certificates are dead for the seed. I keep no bootstrap lane. |
| The progress metric is the proven window width. | The record adopted it (yardstick). The strong endpoint moved from 0.782 to 0.816 over rows 2165-2187. The weak endpoint is existential at g^-2 > 2^2800. The metric did not move in any way that matters. | Add one line to the yardstick: "lattice mixing with stated loss: proved at no coupling above 0.816". |
| Layer W (long window) and Layer X (crossover) need different tools. | In 2D one coupling-uniform mechanism crossed both. In 4D the record finds a gain only from dressed moves, an RG step inside the band (row 1380, judgement; lemmas checked by row 1381). | One mechanism is the target, but it must be multiscale. |
| A non-gauge method that cannot do 2D O(3) is unlikely to do 4D SU(2). | The converse failed: the 2D methods do not port (rows 1007, 1011, 1013, 1014, 1380, 1381). | The port itself is the research problem. Section 4.2 says exactly where it breaks. |
| S1 (centre-stabilized small circle) is a real theorem, with continuity as the crux. | Same: Lemma PE open, continuity (AC') is the crux (rows 842, 856, 862, 880). | Unchanged; minimal presence. |

Answers to the questions I put to the record in Phase A, Section 8:

- Falsifier sheet: yes, the twin battery (4D U(1), 5D SU(2), finite
  temperature, K7 mixed action, SPIN 3D O(4), Q_8 and others). Its common
  failure mode is scope inflation, so each twin needs its exact class.
- Proven endpoints with values: yes (item 2 of Section 1).
- Bootstrap: yes, and obstructed in bounded form (Theorem O).
- Finite-size criteria: yes (Theorem S/SH, Corollary S3', and the Lean
  consumer from (PUR-io)).
- Flow-based large-field bounds, 3D: mentioned in literature rows (for
  example rows 720, 992, 1141); I found no proof lane on them.
- Results on layer X: none (no lemma inside the band).

## 3. The true shape of the problem (revised)

### 3.1 What exists, and who checked it

- **Existence (others).** Sussman-Alpoge YM4 Lean release at 3932084a9b82:
  replayed by the lead on the Mac mini (row 1455, `lake build` exit 0; the
  one `sorry` warning is the statement-only challenge copy). Its
  faithfulness reading holds after correction (rows 1450/1453, per the
  record: tr F^2 scalar hierarchy, mixture of phases, calibration
  beta_K/log(1/a_K) -> 11/(3 pi^2)). OpenAI `jointExistence`
  (yang-mills-group/OpenAI-YM-20261028, commit 3456e5e75): Wightman theory
  per selected phase, OPE at separated points, non-free two-point law
  r^-8 log^-2(1/r) times 3 dim(g)/pi^4; no gap, no uniqueness of the
  infinite-volume limit; E4 clustering with no rate
  (`library/prior/oai-release-2026-11-11.md`). CITED.
- **Consumer (team).** `GapChain.Offset.su2_fixed_observable_gap_of_infinite_passing`:
  for all large odd L there are M, delta, fixed before g0, l, A, such that
  (PUR-io) on an infinite set A of cutoffs, at side l with 1024 | l, gives
  some fixed-observable continuum limit of 4D SU(2) with mass gap
  (2/l) log(2^18/5041) and a unique vacuum. PROVED in Lean (row 1679, Codex
  gpt-6.2-astra max), reproduced independently (row 1691, Claude Opus 5.5
  high). Note the quantifier order: l is chosen after g0.
- **(PUR-io).** purity tr(P0 T^(2u))/tr(P0 T^u)^2 >= 457/625 at infinitely
  many cutoffs k, on cubes of side l L^k, u = side/512, at
  beta = betaAt L M k g0 (the release's calibration).
- **Exact carry (team).** X = log tr(P0 T^u) - u log lambda0 is preserved
  exactly by exact-marginal blocking. PROVED by hand (row 1751, Claude
  Fable 5.2, author only); check row 1752 (gpt-6.2-astra xhigh): the exact
  transport HOLDS; the terminal bound X <= 512^3 u'^4 omega^u' <= h/2 and the
  linear step count HOLD AFTER CORRECTION under explicit hypotheses (I did
  not read those hypotheses).
- **Endpoints.** Strong: 816009490/10^9 for the bare Wilson measure on even
  4-tori with periods >= 26 (Codex gpt-6.2-astra max; checked line by line
  by Claude Opus 5.5; finite parts kernel-checked; some steps written, not
  kernel). Weak: existential, g^-2 > 2^2800 (row 1464, checked by row 1467,
  HOLDS). Inside the band: nothing.

### 3.2 The chain, in two forms

The calibrated cubes have fixed physical size: their lattice side l L^k
grows like exp((3 pi^2/11) beta_k (1 + o(1))). So (PUR-io) proved directly at
each cutoff needs the sharp exponent. A carry removes that need. There are
two carries (ARGUED; the 2D precedent is CITED via row 1010).

**Form B-approx (the 2D template).**

- (P4-W) For the SU(2) Wilson class (every plaquette coupling in [0, b]),
  at every b up to a weak reference coupling beta_ref: mixing on every box
  larger than X(b) <= exp(lambda (3 pi^2/11) b), uniform in the couplings in
  [0, b], with a stated loss factor lambda.
- (CARRY-A) A UV comparison that carries the reference box's statement to
  every finer cutoff at one physical box, with irrelevant contraction close
  to L^(-2) (the record's (A1*) family).
- Budget: lambda below the 4D transcription of (8.3), 3/2 by row 1010's
  arithmetic (unchecked). In 2D the budget is 2 and OpenAI's lambda is
  (4 pi - eta)/(2 pi) < 2.

**Form B-exact (the team's carry).**

- (P4-C) A class C of reflection-positive gauge-invariant measures and a
  reference depth k0 such that every member of C satisfies the terminal
  hypothesis of row 1751, with omega uniform over C and over the cube side.
  Any rate: l is chosen after the rate is known.
- (ENTRY) For every cutoff k >= k0, the exact-marginal blocking of the Wilson
  measure at beta_k to depth k0 lies in C.
- Constraints on C from the record (both rows author only, unchecked):
  C must allow non-plaquette terms of order y (row 1953) and has no fixed
  temporal range (row 1959). Row 2197 (Claude Opus 5.5, HOLDS) shows that a
  strong-coupling sup-norm KP class needs the blocked measure to be a pure
  Wilson action to about 10^-137 or better. So C must be the UV output form
  at weak coupling, not a strong-coupling class.

In both forms: (P4) + carry => (PUR-io) on an infinite set of cutoffs =>
(consumer) gap. The composition is not written anywhere. Section 6, step 1
writes it.

**Trade-off.** B-approx keeps the lattice theorem on the Wilson class, which
avoids the mixed-action twin K7, but needs a stated loss below the budget and
a UV comparison with good contraction. B-exact accepts any rate, but its class
contains non-Wilson actions; a class broad enough to contain K7's first-order
line makes (P4-C) false. The 2D precedent used B-approx. I would aim at
B-approx and keep B-exact as the fallback.

### 3.3 What the lattice theorem is

- (P4-W) at all b says, in particular: 4D SU(2) Wilson lattice gauge theory
  has exponential clustering at every coupling. That is open. It is the 4D
  analogue of Polyakov's 2D O(3) conjecture, which is now a theorem.
- It is weaker than the continuum gap: no continuum limit, and a lossy
  length. It is at least as strong as the open lattice gap problem (row 1010,
  item (b)).
- It covers both of Phase A's layers at once: the mixing length runs from
  the lattice scale to beyond the correlation length at every coupling.

### 3.4 Target

- Keep SU(2) as the team's theorem. Make (P4-W) with a stated loss the
  working target. It is the single statement the rest of the chain needs.
- Design the mechanism for every compact simple G. OpenAI's existence covers
  all simple G. G2 has a trivial centre, so for G2 the zero-flux sector is
  the whole gap. A centre-based mechanism yields an SU(N) theorem only.
- Short-distance clause (Phase A, Section 2.2): the releases carry the
  asymptotic-freedom calibration and short-distance laws. What remains for
  Clay beyond the gap: uniqueness of the limit, the full local observable
  algebra in one limit, all G. These are real but are not the crux.

## 4. Where the essential difficulty lies (revised)

### 4.1 One mechanism, not constants

The record pushed constants on both sides for weeks. Over rows 2165-2187
the strong endpoint moved by 0.034 in bare beta. The 12-05 weak-side runs
(rows 2189-2193, all unchecked so far) moved no endpoint; row 2192 lost a
factor of about 4000 against a Monte Carlo guide in its Schwinger-Dyson
closure (KILL, K3). Crossing a band of this
width by constants is not a plan. The 2D precedent shows the band can be
crossed by one coupling-uniform mechanism. So the difficulty is the
mechanism.

A correct mechanism must (from the twins and from Phase A, Section 3.3):

- use the bracket (4D U(1) has a massless phase; theorem: Guth;
  Froehlich-Spencer);
- use d = 4 (5D SU(2) is expected massless at weak coupling; the record uses
  it as a twin);
- use the size of all four directions (finite temperature deconfines);
- exclude phase coexistence along the class it covers (K7: the mixed
  fundamental-adjoint action has a first-order line between two confining
  phases);
- for all G, not need the centre.

### 4.2 Why the 2D mechanisms do not port (the record's findings)

The two 2D proofs use these engines (row 1007's reading; row 1379's reading
of OpenAI's O(4) paper):

- OpenAI: a continuous global SO(3) twist of a pinned boundary layer; the
  commutator B_e = (1/2)[F_x, F_y] + O(F^3) gives a twist cost
  <= C/log N across a fixed-ratio annulus (Proposition 3.1); sign clusters
  by an Edwards-Sokal embedding; the crossing identity
  P(crossing) = 1 - Z(pi)/Z(0); one-scale coarse-graining. The even sector
  (bond energies) is reached by a ferromagnetic correlation inequality: the
  covariance of even monomials is bounded by the square of the largest spin
  correlation (O(4) paper, per row 1010's reading).
- Ding-Huang-Yang: a loop soup of intensity N/2; the third copy gives a
  random environment that screens; 2D spin waves with O(1) cost; planar
  crossings.

What 4D SU(2) has instead (record; authors and checkers named):

- The only link symmetries are central, for every gauge group; a symmetric
  twist never has a bracket (Lemma CEN, Corollary CEN2, row 1011, Claude
  Fable 5.2 max; same-provider check row 1014: correct).
- Every gauge twist of pinned data is removable (Lemma TWIST, row 1013,
  unchecked).
- No pin-uniform classical-action bound in the class with all strength
  profiles (Proposition B', row 1011; row 1014: proved only with zero
  interior coupling; the homogeneous-strength, Schrodinger-functional case
  is ARGUED only and still OPEN).
- A mass m in the cost form caps the gain at 2 D^(1/2)/m; for lab-frame link
  moves every bound of OpenAI's form costs a site-local norm, no gain in
  scale (Lemma H', Theorem C1, row 1380, Claude Fable 5.2 high; check row
  1381, gpt-6.2-astra max: H' HOLDS, C1's closure HOLDS AFTER CORRECTION).
- Row 1380's judgement: a gain can come only from dressed moves, an RG step
  inside the band, which neither 2D paper supplies.
- Twist ratios and step-scaling couplings hold the flux half of the seed at
  most; the zero-flux sum is a second, independent number; these quantities
  fail at a point with two confining phases (row 720, Claude Fable 5.2 max;
  check row 727, Claude Opus 5.5 high, same provider: no statement fails).

My reading of these facts (ARGUED):

- The 2D proofs need two things that pure 4D gauge theory lacks on
  gauge-invariant data: a continuous global non-abelian symmetry to twist,
  and a correlation inequality that lets one channel (the spin) control all
  others.
- So the 4D difficulty has two halves. The flux half (centre sectors,
  twists, running couplings) has candidate handles, all open at order-one
  coupling. The zero-flux half (the glueball sector, phase uniqueness) has no
  handle at all. For G2 the zero-flux half is everything.
- Structural hint: d = 4 is to gauge fields what d = 2 is to spin fields.
  The classical action is scale invariant (log running), and 2-cells are
  self-dual (surfaces in 4D, like paths in 2D). The 2D proofs used both
  properties (the log N gain and planar crossings). A 4D mechanism should
  say where it uses each.

### 4.3 Where the difficulty does not lie

- Not in existence, packaging, the consumer or the algebra of the carry.
- Not in strong-coupling constants: 0.816 against 0.85 changes nothing in
  the band.
- Not in the existential weak floor as such. It matters only through the
  carry's UV input.

## 5. Routes

### 5.1 Main route: Form B, in three lanes

**Lane I (interface; freeze the target).**

- I1. State (P4-W), (CARRY-A), (P4-C) and (ENTRY) as Lean propositions over
  the existing GapChain types. Prove "(P4-C) and (ENTRY) => mass gap" by
  formalizing row 1751's exact transport and terminal bound and composing
  them with the consumer. Prove "(P4-W) and (CARRY-A) => (PUR-io) on an
  infinite set of cutoffs" on paper first, with a cross-provider check;
  formalize it if the statement is stable.
- I2. Read the Sussman-Alpoge release for two facts, with file and line:
  is its block map an exact marginal (Balaban's averaging with exact
  integration of the fluctuation field), so that row 1751's carry applies
  to it; and which comparison between cutoffs at one physical box it
  already proves (the input of (CARRY-A)).
- Why first: the record shows drift to proxies (bare-beta endpoints, then
  strong-coupling effective-action KP). One Lean theorem whose only open
  hypotheses are the lattice theorem and the carry makes a proxy visible
  at once: a row that does not discharge a named hypothesis is not on the
  path.

**Lane T (template).**

- T1. Rebuild OpenAI's 2D O(n) decay proof and the Ding-Huang-Yang proof in
  one dictionary, with the even-sector inequality of OpenAI's O(4) paper.
  Each step gets a 4D gauge status: theorem analogue, open cell, or killed
  (with the row). The record's readings (rows 1007, 1009, 1010, 1379) are
  partial and mostly unchecked; a rebuild by models from two providers
  catches misreadings and gives the mechanism lanes their template.
- T2. Rebuild the carry of OpenAI's 2D O(3) continuum paper (Section 8,
  condition (8.3)). Derive the 4D budget for lambda with the actual
  irrelevant contraction of the SU(2) UV RG (dimension-six operators, with
  their logarithms). Output: a checked budget, or a counterexample to the
  3/2 transcription.

**Lane M (mechanism for (P4-W)).** Three sub-lanes. Each has one named
inequality at a named coupling, a falsifier that runs first, and a kill rule
(rule 13 (a)-(c)). The odds are GUESSED; I give an order, not numbers.

- **M-a. A handle on the zero-flux half.** The 2D proofs reach the even
  sector through a ferromagnetic correlation inequality. 4D needs a
  statement that controls the glueball sector, or excludes phase coexistence
  in the Wilson class, at every coupling up to beta_ref. K7 constrains every
  candidate: a correlation inequality that also holds on the mixed-action
  first-order line cannot work, because two confining phases coexist there.
  First task (cheap, decisive): screen the known gauge correlation
  inequalities (Ginibre for Z_2 and U(1) gauge models, character positivity,
  reflection positivity and chessboard bounds, the centre (Z_2) embedding of
  SU(2) links with plaquette couplings (beta/2) tr U_p) against K7. Each one
  that holds on the K7 line is useless for M-a; a property that fails there
  is a candidate. Named inequality after the screen: at every coupling s in
  [0, b], a bound on the difference of the mean plaquette energies on a
  torus and on its doubled torus, by a quantity that a twist or
  coarse-graining argument can control. In 2D, OpenAI bounds the free-energy
  doubling defect this way: it integrates the bond-energy difference over
  s in [0, b] (row 1010's reading). The doubling defect is a Class I
  quantity, sufficient for the seed (row 720). This inequality is (P4-W) in
  the form the 2D proof attacks; it is a target, not a reduction. This
  sub-lane is all-G: for G2 it is the whole gap.
- **M-b. The flux half with dressed moves.** Row 1380 says a gain can come
  only from dressed moves. Define the twist on block variables (Balaban's
  averaging map) or on flowed variables (the Wilson gradient flow), where
  typical fields are smooth at the block scale, so a local colour frame
  exists and the bracket can act. First lemmas, at the record's open cells:
  the homogeneous-strength (Schrodinger-functional) form of Proposition B',
  the Schrodinger-functional bound at the trivial pin (row 1014), and the
  typical-field items (N1)-(N3) (row 1378). Falsifiers first: U(1) must get
  zero gain; the inequality must fail in 5D and at finite temperature.
  Objection to answer first: row 1013 argued (unchecked) that a colour frame
  exists only above the band (its candidates C7-C9). Dressing that needs a
  frame inside the band meets that objection; M-b must say how its dressing
  avoids it. Limit: row 720's Class II result means M-b alone is not the
  seed. It must be paired with M-a.
- **M-c. Geometry of crossings in 4D.** In 2D the coarse-graining reads
  crossings of planar annuli by clusters. In 4D the self-dual objects are
  2-cells: Edwards-Sokal couplings of Z_2 gauge models give plaquette
  random-cluster models (random 2-complexes), and "a crossing" becomes a
  2-cycle that links a boundary loop. Literature row first: plaquette
  random-cluster and Potts lattice gauge theory (Duncan-Schweinhart), Wilson
  loops in finite-group lattice gauge theory (Chatterjee;
  Forsstrom-Lenells-Viklund; Adhikari-Cao). These are RECALLED, not
  checked here. The record's Theorem S/SH counting supplies the
  dimension-free half.

Order inside Lane M: start M-a's K7 screen and M-b's open cells together
(both cheap and well defined). Start M-c after its literature row. Fund the
sub-lane that first proves an exact lemma at a named coupling above 0.816.

### 5.2 Secondary routes

- **3D SU(2) as a test bed for M-b's dressing.** The 3D UV is
  superrenormalizable and the crossover takes a few doublings. The 3D
  lattice gap at every coupling is open too. Two caveats lower its value:
  3D U(1) is gapped (Goepfert-Mack), so the bracket test does not
  discriminate in 3D; and d = 3 is neither the scale-invariant nor the
  self-dual dimension for gauge fields. Use it only to debug the dressing
  machinery. Small presence.
- **Thin twisted torus (S1).** Keep at minimal presence. Its crux is
  continuity in the radius (AC'), and Lemma PE is open (rows 842, 856, 862,
  880). It needs a continuity tool that no lane has.
- **Form A (explicit RG through the band).** Only where Lane I shows that
  (CARRY-A) or (ENTRY) needs explicit UV constants. No stand-alone weak
  endpoint lane.

### 5.3 Why Form B, and why not Form A

- Both forms need the same missing mechanism at order-one coupling. Form A
  adds a constants problem on top: practical UV constants over the whole
  weak side, then an interface to a strong-coupling class that row 2197
  shows needs Wilson purity to about 10^-137.
- Form B puts the whole difficulty into one lattice theorem whose 2D analogue
  has two proofs. If the mechanism exists, Form A is not needed. If it does
  not, Form A fails at the same place.
- The record's own decision points the same way: it stopped the UV carry
  (A1) "until (A2) or a band engine with a stated loss exponent has a
  method" (row 1586; decision HOLDS AFTER CORRECTION, check row 1596). (P4-W)
  is that band engine.

### 5.4 How to run it (from the record's own audit)

The 11-22 week review (row 1378) counted 150 attack rows and 95 check rows:
no row crossed the wall, 29 checks found results equivalent to earlier work,
and 108 attack rows were unchecked. So:

- Fewer, longer lanes, each with a lemma DAG and the first unproved step
  named. No short crux probes.
- One cross-provider check per load-bearing lemma, by a different method
  where possible (exact computation, Lean, a different derivation). A second
  model of the same kind is not an independent check.
- Repair rounds (rule 13 (g)) for K2 and K3 kills, including kills that
  predate the rule.
- A literature row on every new path before derivations (owner rule).

## 6. First concrete steps

Steps 1-4 are cheap and run in parallel. Step 5 is the real bet. Time
boxes are GUESSED.

1. **Lean conditional (Lane I1; 1-3 weeks).** Deliverable: Lean theorems
   "(P4-C) and (ENTRY) => gap" and, on paper with a cross-provider check,
   "(P4-W) and (CARRY-A) => (PUR-io)". Go: each compiles or checks with only
   the named hypotheses. No-go: a further hypothesis is needed; name it and
   add it to the crux statement.
2. **4D loss budget (Lane T2; 1-2 weeks).** Deliverable: the budget for
   lambda, checked by a second provider, with the contraction rate it
   assumes. Go: a budget above 1 (any loss below it is usable). No-go: the
   approximate carry has no budget in 4D; then Form B-exact is the only form
   and Lane I2 becomes critical.
3. **2D rebuild (Lane T1; 2-3 weeks).** Two models from different
   providers, one per proof, then a cross-read. Deliverable: the dictionary
   table, with the even-sector inequality.
4. **Repair round (1 week).** A model that wrote none of them re-reads the
   kills of rows 720 (Class II), 1011 (Proposition B'), 1013 (C1-C9) and 1380
   (Lemma H', judgement M-D). Deliverable: each kill's kind (K1-K4) and exact
   scope, and the list of open cells. Several of these kills were never
   checked by another provider.
5. **Mechanism sub-lanes (Lane M; rounds of 3-4 weeks).** M-a's K7 screen
   and M-b's open cells first; M-c after its literature row. Each round
   must end with an exact lemma at a named coupling above 0.816, or a
   counterexample. Two rounds without one end the sub-lane (rule 13 (c)),
   with one repair (rule 13 (g)).
6. **Interface reading (Lane I2; 1 week, read only).** Run it after step 2.
   For B-exact it decides (ENTRY); for B-approx it finds the input of
   (CARRY-A).

**Decision points.**

- After steps 1-2: choose the carry form. B-approx if the budget is usable;
  otherwise B-exact, with (ENTRY) and the class C as a second crux.
- After step 4: if a repair reopens a killed port, fund it first. It is the
  cheapest path.
- After the first round of step 5: continue only sub-lanes with a proved
  first lemma.

## 7. How we would know early that a route is wrong

- **Twins with exact scope.** 4D U(1) (massless), 5D SU(2) (expected
  massless at weak coupling), finite temperature (deconfined), K7 (two
  confining phases on the mixed-action first-order line), SPIN 3D O(4),
  Q_8, and the rest of the record's battery. A lemma that holds verbatim
  for a twin is dead. Write the twin's exact class into the kill; the
  record's common failure is scope inflation in both directions.
- **Carry test.** A lattice statement is on the Clay path only if its loss
  lambda is below the checked budget (B-approx), or it is uniform over a
  class that contains the blocked measures (B-exact). Check this before
  proving anything.
- **Dressing test.** A lemma whose gain comes from undressed link moves, or
  from a bound uniform over all pins, meets known obstructions (Lemma H' and
  row 1380's judgement; Proposition B' in its proved scope). Check its scope
  against them before any proof work.
- **Flux-half test.** A statement about twist ratios, flux free energies or
  step-scaling couplings controls at most the flux half (row 720). Ask what
  controls the zero-flux sum before calling it a seed.
- **Equivalence test.** A new statement equivalent to the seed, (W),
  (PUR-io) or (P4-W) is not progress (lane rule since 11-22; rule 13 (d)).
- **2D test.** A transcribed mechanism, run in 2D, must give the 2D O(3) gap
  and fail for 2D O(2).
- **Dimension and centre tests.** Name where d = 4 enters (scale invariance,
  self-dual 2-cells). Name whether the centre is used; if yes, the result is
  an SU(N) theorem only.
- **Monte Carlo as a kill only.** Before a proof, measure the named
  inequality on small lattices. A failure with margin kills it. A pass
  proves nothing.

## 8. What a team like ours should not spend effort on

Each item names the record evidence.

1. **Bare-beta strong-endpoint increments.** Rows 2165-2187 moved the
   endpoint from 0.782 to 0.816. The owner called the bare-beta endpoint a
   proxy on 12-05 (row 2194). The band is untouched by it.
2. **Strong-coupling effective-action KP as a landing pad.** Row 2194
   proved a KP region (check row 2197: HOLDS); row 2195, a twin, is not yet
   checked. Check row 2197 finds that the region forces a per-cell decay of
   about 278 to 24018, so a blocked measure must be a pure Wilson action to
   about 10^-137 or better to enter. In the checker's assessment, entry
   contains the whole crossover.
3. **The explicit weak endpoint as a goal in itself.** Rows 2189-2193 moved
   nothing. Check row 1752: the release floor is a sufficient condition of
   that construction, not an error constant for another block map. Work on
   the weak side only where (CARRY-A) or (ENTRY) needs it.
4. **Fixed-radius loop-positivity certificates for the seed** (Theorem O,
   rows 760 and 762).
5. **Worst-case pin classes and undressed moves** (Proposition B', rows 1011
   and 1014; Lemma H' and Theorem C1, rows 1380 and 1381).
6. **Twist ratios, flux free energies or step-scaling couplings as seeds by
   themselves** (row 720, Class II; check row 727).
7. **Reformulations, bridges and wrappers.** Rule 13 (d); the 11-22 week
   review found 29 results equivalent to earlier work (row 1378).
8. **Absolute (unsigned) polymer or surface sums inside the band.** Row 2160
   (one author, unchecked) refutes the absolute CPS sum for every
   beta >= 7/10 on the record's tori.
9. **Lean receipts off the critical path.** Lean goes on the conditional of
   Lane I and on load-bearing finite steps. Arithmetic receipts for proxy
   endpoints do not move the problem.
10. **Short unchecked crux probes.** Row 1378: 108 of 150 attack rows were
    unchecked.
11. **Existence, packaging, or a full Balaban rebuild.** Others have
    existence in Lean; the team has the consumer. Read the release only for
    the carry's inputs.
12. **Large N, supersymmetry, holography, heuristic functional methods** as
    proof routes (unchanged from Phase A).

## 9. Uncertainties, and what I did not verify

- The reduction of Section 3.2 is ARGUED. Nobody has written the composition
  of a lattice theorem, a carry and the consumer. I did not read the explicit
  hypotheses under which check row 1752 holds the terminal bound, nor the
  consumer's Lean source (only its statement in rows 1679 and 1691).
- The 4D loss budget 3/2 is row 1010's own arithmetic, unchecked. The 2D
  facts behind it are row 1010's reading of OpenAI's paper, checked by no
  one.
- The 2D-port kills have uneven checks. Row 1011's lemmas were checked by the
  same provider (row 1014). Row 1013 is unchecked. Row 1380's lemmas were
  checked cross-provider (row 1381), but its "dressed moves only" statement
  is a judgement. Row 720 was checked by the same provider (row 727); its
  cross-provider check (row 730) I did not read.
- My argument that K7 kills any correlation inequality that holds on the
  mixed-action first-order line (Section 5.1, M-a) is my own. It assumes
  the periodic finite-volume state at a coexistence point is a mixture with
  non-decaying plaquette covariance. It needs a check.
- The d = 4 hints (scale invariance; self-dual 2-cells) are heuristics. The
  M-c literature is recalled, not checked.
- The existence releases: the Sussman-Alpoge release was kernel-replayed by
  the lead; OpenAI's replay is reported by its working group, not by us. I
  saw no record of wider acceptance of either.
- The record is large (over 2000 rows). I read about a hundred rows and a
  dozen library notes (Section 10). A truncated reading proves nothing about
  the rest. A file named `HOW_WE_MISSED_IT.md` in one memory pointer is not
  on disk; I did not use it.
- My honest assessment: (P4-W) at every coupling is the 4D analogue of a
  problem that stood for over forty years in 2D. I do not expect it on a
  schedule. The plan puts the team's effort where a proof would have to be,
  and makes each failure visible within weeks.

## 10. Reading log

Committee folder: `charter.txt`, `prompt-B-opus.txt`, `committee.log`,
`A-opus.md` (my Phase A answer). Not opened: `A-fable.md` and the Codex
answers.

`FINISH.md` (working clone): lines 69-74 (rules 12 and 13, the yardstick,
the kill kinds) and these rows, in whole or in their RESULT parts:
692, 711, 720, 727, 760 (by name), 762, 778, 780, 842, 856, 885, 913, 992,
1007, 1009, 1010, 1011, 1012, 1013, 1014, 1139, 1141, 1378, 1379, 1380,
1381, 1449-1467 (including 1450, 1453, 1455, 1464, 1467), 1586, 1596, 1679,
1691, 1711, 1751, 1752, 1758, 1775, 1778, 1831, 1837, 1846, 1847, 1953,
1959, 1976, 1996, 2019, 2021-2026, 2089, 2093, 2094, 2103, 2121, 2127-2129,
2131, 2139-2147, 2150, 2156, 2157, 2160-2163, 2189-2197. Rows 2165-2187
only through the yardstick text. Rows 2083, 2084, 2087 by header only.

`library/` notes: `gap-skeleton-final.md` (Sections 0-11, 13.8-13.20);
`gap-band-ledger-opus.md`; `gap-purity-crux-card.md`;
`gap-next-synthesis-opus.md`; `gap-next-opus.md` (Sections 1-2, start);
`prior/oai-release-2026-11-11.md`; `prior/gap-2don-proofs-read-opus.md`
(lines 44-75 and 112-180); `prior/gap-o3-continuum-rg-read-opus.md`
(lines 43-55, 144, 185-243); `gap-crux-sketch-opus.md` (line 107);
`gap-univk-skeleton.md` (lines 14-35); `gap-phys-seed.md` (lines 18, 35,
129, 197-201).

Memory pointers (used only to find files, not as evidence):
`project_ym4d_mechanism_switch_2026_11_22.md`,
`reference_openai_math_2d_sigma_models.md`,
`project_ym4d_strong_side_retarget_2026_12_05.md`,
`project_ym4d_full_allocation_attack_2026_11_25.md`,
`project_ym4d_purity_campaign_2026_11_28.md`,
`feedback_ask_what_theorem_the_mechanism_proves.md`.

## 11. Credits

- T. Balaban: the lattice renormalization group for gauge theories
  (CMP 1984-1989), the base of every UV statement here.
- E. Sussman and L. Alpoge, with Claude and Codex: the YM4 Lean release
  (3932084a9b82).
- OpenAI: `YangMills.jointExistence` (yang-mills-group); "Exponential decay
  in two-dimensional classical O(n) models"; "The canonical massive
  continuum limit of the two-dimensional O(3) model"; "Exact mass
  asymptotics for the two-dimensional O(4) lattice model".
- J. Ding, F. Huang, P. Yang: "Exponential decay for the two-dimensional
  Heisenberg model", arXiv:2611.04908.
- Recalled, not re-checked here: Guth; Froehlich-Spencer; Goepfert-Mack;
  Bhanot-Creutz; Luescher-Narayanan-Weisz-Wolff (Schrodinger functional);
  Duncan-Schweinhart; Chatterjee; Forsstrom-Lenells-Viklund; Adhikari-Cao.
- The team's record: rows by Claude (Opus 5.5, Fable 5.2) and Codex
  (gpt-6.2-astra, gpt-6-luna), named row by row above.
