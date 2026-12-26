# Referee H report: dictionary between hypotheses H1 to H5 and the Lean releases

STATUS: finished. Sections 0 to 4: October. Section 5: November. Section 6: the four-part summary (table, first gap, November in short, undecided points). File and line references were checked by script (refH_check.py), the replay status of the cited declarations too (refH_usage.py, refH_usage2.py); the two trees were compared by script (refH_compare.py). Nothing was built.

T = record/ym4d-method-transfer-astra63/transfer.md. Oct = _releases/OpenAI-YM-20261028. Nov = _releases/OpenAI-YM-20261104/lean.
Paths such as `YM/Cells/Packing.lean` are relative to Oct unless said otherwise.

## 0. What the October headline theorem gives, and what "unconditional" means here

Root file `Construction.lean` 13-40, theorem `YangMills.constructed`. In words: for every simple gauge group G and every b > 0 there is ONE lattice family C (with the Makes conditions and the Wilson regularity statement), and then for EVERY extraction order p there are a refinement q of p, a limit table S and an `F : Final C (p.refine q) S`, together with an `L : EveryPhase.Almanac F`, an OPE reader Q, and proofs of `Independent.Core`, `Headline.Reconstruction F L`, `SeparatedOPE F Q`, `TraceExclusions F` and others. So the family does not depend on the order, but S, F and the set of phases do.

`F : Final C f S` (`YM/Spec/Closed.lean` 64-73) is a structure. Its fields are the statements used below. They are not hypotheses of the headline theorem: the theorem has only "G simple" and "b > 0" as hypotheses, and it produces F.

Evidence in the release itself: `verification/joint-check.log` reports the axioms of all 17 endpoints as `[propext, Classical.choice, Quot.sound]` and "REPLAY_PASS project=100168 external=14364 endpoints=17". `verification/build.log` reports "DECLARATION_SCAN declarations=249713 directSorryAx=0 projectAxioms=0". I did not rerun these checks (the build is huge), I only read the logs. My own text search over all 9,477 Lean files of the release finds one `sorry` in code, in `Challenge.lean` 6 (the reference statement, by design), and no `axiom`, `opaque`, `unsafe` or `native_decide` declaration, and no option that switches off or bypasses the kernel check (`skipKernelTC`, `implemented_by`, `reduceBool`).

**Two degrees of checking.** The kernel replay covers the 100,168 project declarations (of 250,319) that the 17 endpoints reach. `verification/declaration-usage.tsv` marks these "used". The others are marked "outside": they were compiled, without `sorry` and without project axioms according to `build.log`, but the replay did not cover them. I looked up the declarations on which the verdicts below rest, and everything else in the cited line ranges (scripts `refH_usage.py`, `refH_usage2.py`). The whole chain for (1254), from `Wcmain` and `gardena` to `producer` and `Almanac.priced`, is "used". "Outside" are:

* `ShortPrice`, `cost_funding`, `Dress`, `price_plot_M`: the input (1257) of (1256), section 2.9;
* `Orbits.all_rate` (its companion `algebra_rate`, `OPE/Orbits/Separated.lean` 30, is "used");
* `Almanac.copy` (a short proof from "used" lemmas), `ClassWords.transported` and `EveryPhase.allPlanes` (reflection positivity in rotated planes), and the summary theorem `Trace.Target.main`;
* accessors of structure fields that no endpoint happens to call, such as `Broad.trace`, `Broad.logBudget`, `Core.services`, `Completed.euclid`. This is harmless: the structures are built inside "used" proofs (`fromFunded`, `Core.of_receipts`, `all_characters`), so the facts in these fields are covered.

**Three levels of statement.** It matters which one a claim is read from.

* **Level A, the public theorem** `YangMills.jointExistence` (`Solution.lean`; statement in `ChallengeSpec.lean` 117-190). It gives the Wilson limit, the Wightman axioms with one vacuum for the SELECTED phase only (118 `axioms : T.theory.Axioms`), the separated OPE for all viewers, and the trace pair of the selected phase. It contains no stress tensor, no Ward identity, no other phase as a Wightman theory, and no cell bound. H1 cannot be read from it.
* **Level B, the detailed theorem** `YangMills.constructed`. This is the one T cites (T 14423). When I write "exported" below I mean level B.
* **Level C, the rest of the tree.** Theorems that are proved for the same family but are not part of the conclusion of `constructed`, for example `Trace.Target.Result`, `LogPackage`, `Bliss`.

## 1. Hypothesis H1, October

Notation. S = the unselected periodic limit table. For a character i of the compression algebra, `F.α.ensemble i` is the table of the phase i. All statements below are about continuum tables at finitely many distinct Euclidean points, unless I say "lattice".

### 1.1 The structure that carries the phase statements

`YM/Phase/Mixture.lean` 136-148 (a field of `Final` through `Spec/Closed.lean` 45-47, 69, `phase : Materializes ...`):

```lean
structure Selection.Certificate {P : DiffPlan S} (R : S.Rotation) (J : S.Stress) (C : Selection S) : Prop where
  lengths : Spread.Laws C.unselected P
  still : ∀ x : C.room.D, ∀ i, C.room.flow.U i x = x
  decomposition : C.space.Out
  chosen (i) : C.space.receives (C.ensemble i) i
  states (i) : (C.ensemble i).Hierarchy
  sym i : R.Oriented (C.ensemble i)
  retains i d : (C.ensemble i).null d=S.null d
  coordinates i : P.Inclusions (C.ensemble i)
  calculus i : P.Derivatives (C.ensemble i)
  flux i : Table.StressLaws (C.ensemble i) J P.deriv R.lie
  goes : Spread.Laws C.slabs P
  heat : C.leaps.UniqueHeat
```

Quantifiers: every line with `i` holds for EVERY character i (not almost every one). R, J and P (rotations, stress, derivatives) are the same objects for all i and for S. The last two lines are only for the selected point `atPoint`.

`Hierarchy` (`YM/Euclid/Words.lean` 141-148) is the list `laws : S.Basic, spin : S.RealSpin, translations : S.Homogeneous, positive : S.RP, onTests : S.RPSmear, smooth : S.Smooth, order : S.Capped`.

A second structure carries the real-time side: `EveryPhase.Completed F L` (`YM/EveryPhase/Extension.lean` 51-71). `constructed` exports it, because it is the field `reconstruction` of `Independent.Core` (`YM/Independent/Core.lean` 21). It also speaks about EVERY phase i, and it contains some facts that T derives by hand:

```lean
structure Completed (F : Final C f S) (L : Almanac F) : Prop where
  isTheory (i) : (L.actors i).Realizes (W:=(L.contours i).world) F.sector.turns F.room.kernel.spin
  into_onto (i) : Surjective (L.J i)
  euclid (i) : (L.chambers i).UniqueHeat
  ...
  continued_stress (i) : Stress.Force S (F.α.ensemble i) (L.contours i) F.sector.turns F.sector.derivatives
    F.room.kernel.spin (L.actors i) F.sector.energy
```

T does not cite this file (I searched T for its composite names). Where it is more direct than T's own source I say so below.

### 1.2 Atomic claims

* **Normalization and symmetry under permutations.** `YM/Euclid/Table.lean` 71-78 `Symmetric`, `Basic` (value 1 for the empty word; a unit label can be dropped). For S and for every i through `states i`. MATCHES.

* **Reality and translation invariance.** `Table.lean` 80-86 `RealSpin.real` (conjugated labels give the complex conjugate value), `Homogeneous` (all n, all distinct x, all real shifts, all labels). MATCHES.

* **Full O(4) covariance.** `YM/Euclid/Stress.lean` 46-48:
```lean
def Oriented (T : Table L) :=
  ∀ n (v : Fin n → S.Tag), ∀ x ∈ conf n, ∀ K : Ortho,
    S.useAt T (Points.move K x) (R.label K ∘ v) = S.useAt T x v
```
`Ortho` is `Matrix.unitaryGroup Axis ℝ` (`YM/Space/Orthogonal.lean` 20), so this is the full O(4), with reflections, and not only the hypercubic group. For every i through `sym i`, for S through `Locals.motion`. MATCHES.

* **Reflection positivity.** `Words.lean` 123-124 `RP`: every coordinate axis, every finite family of words at strictly positive time and all complex coefficients, the empty word included. `RPSmear` is the smeared form. For arbitrary planes (T uses rotated and shifted planes): `YM/Euclid/OtherPlanes.lean` 80-112, `ClassWords.transported`, a proved theorem whose hypotheses `T.Hierarchy`, `R.Laws P H`, `R.Oriented T`, `T.respects S` are exactly fields available for each i. The lemma `EveryPhase.allPlanes` (`YM/EveryPhase/Extension.lean` 85-88) puts them together: every phase i, every axis, every K in O(4), every shift. MATCHES.

* **Bounds and smoothness on separated points.** `Table.lean` 88-99:
```lean
def Capped := ∀ n (d : Caps n) (v : L.Vector d) (j : ℕ), ∃ A : ℕ, ∃ C : ℝ, 0 ≤ C ∧
  ∀ r : ℝ, 0 < r → r ≤ 1 → ∀ x : Points n, spaced r x →
    ‖iteratedFDeriv ℝ j (fun y => S.value d y v) x‖ ≤ C * r⁻¹ ^ A
```
The constants A, C depend on the table, hence in `states i` they may depend on the phase i. T only needs, for (772), a bound for each fixed list of labels in each phase: MATCHES. Where T needs the same constant for all phases it uses a slab bound instead, see 2.6 below.

* **Exactly one vacuum in each phase.** `YM/Nonperturbative/HeadlineSpec.lean` 70-71 and 79:
```lean
  unique (v : A.operators.H) : (∀ x, A.action.orbit.translation x v = v) →
    ∃ z : ℂ, z • A.operators.vacuum = v
  ...
  characters (i : F.α.space.X) : WightmanAxioms (L.actors i) (L.contours i).world
```
So in the headline theorem itself, for EVERY i, translation-invariant vectors of the Wightman space of phase i are multiples of the vacuum. T works in the Euclidean chamber of phase i; the transfer is by the next item. MATCHES. A more direct source, not cited by T: `Completed.euclid (i) : (L.chambers i).UniqueHeat`. It says, for EVERY phase i, that each heat-invariant vector of the EUCLIDEAN chamber of phase i is a multiple of the empty word (`UniqueHeat`, `YM/Phase/Mixture.lean` 35; proof `YM/EveryPhase/Vacuum.lean` 146-153). This is literally "the chamber ground space is one dimensional in each phase", T 14435, with no detour through (774). (The field `heat : UniqueHeat` of the Certificate is about the selected phase only.)

* **Identification of the energy spectral measures, T (774).** `YM/EveryPhase/Projection.lean` 97-100:
```lean
lemma bHeat_pair (I : Attachment X V J) (H : FieldCore W U h X) (s : ℝ≥0) (x : X.operators.H) :
    inner ℂ x (bHeat J s x)=(↑(∫ p, boltz s p ∂X.momentum.diagonal x):ℂ)
```
with `bHeat J s = J† ∘ V.flow.E s ∘ J` and `boltz s p = exp(-s p_time)`. The hypotheses `Attachment` and `FieldCore` are the fields `links i` and `cores i` of the Almanac L (`YM/EveryPhase/Pack.lean` 117-132), which the headline theorem produces. J is an isometry (`acts.scale`) and onto: `Projection.lean` 20, `reaches (i) : Surjective (L.J i)`. `YM/Next/BOUNDARY/Core.lean` 198-204 `Attachment.measures` gives even the equality of the joint four-momentum measures. MATCHES (stronger than used).

* **Forward cone and spectral condition.** `HeadlineSpec.lean` 68-69 `spectral`, `forward : A.momentum.region Mink.coneᶜ = 0`, for every i. MATCHES.

* **Locality.** `HeadlineSpec.lean` 63-65 `localFields`: for all labels x, y, all test functions f, g with causally separated supports (`Fields.causal`), on all vectors of the domain, for every i. MATCHES for smeared fields. (T also derives its own pointwise version in CLXV.1 from continuation; not checked here.)

* **Existence, symmetry, reality, conservation of J.** `Stress.lean` 57-62: `Stress S := Axis → Axis → S.Field 4` and
```lean
structure Conserved (P : DiffPlan S) (H : S.RealSpin) (J : S.Stress) : Prop where
  symmetric : ∀ a b, J a b = J b a
  real : ∀ a b, S.conj H 4 (J a b) = J a b
  divergence : ∀ b, ∑ a : Axis, P.deriv 4 a (J a b) = 0
```
These are identities in the label space S.Field 4 = Ref 4 / null, so they hold in every correlation at distinct points. Supplied by `Locals.conserved` in `Final.phase.transport`. MATCHES.

* **Tensor covariance of J.** `Stress.lean` 64-66 `Tensorial` for all K in O(4). Supplied by `Locals.spin`. MATCHES.

* **The same J in all phases.** J lives in `S.Field 4 = Ref 4 / S.null 4`; `retains i d : (C.ensemble i).null d=S.null d` makes this quotient the same for every i, and `flux i` states the charge law of phase i with the same `J`. MATCHES. (This also means: a combination of labels that is null in one phase is null in all. T uses this in CXII.4.)

* **Ward identity (772).** `Stress.lean` 79-94:
```lean
def shellGrad (χ : E4 → ℝ) (b : Axis) (x : Points (n+1)) (q : Fin n → S.Tag) (B : S.Field d) :=
  - ∑ a : Axis, ∫ y : E4, ((Analysis.D (basis a) χ y : ℝ) : ℂ) *
    S.useAt T (Points.cons y x) (Fin.cons ⟨4,J a b⟩ (Fin.cons ⟨d,B⟩ q))
  ...
  translation {n : ℕ} {x} (hx : x ∈ conf (n+1)) (q : Fin n → S.Tag) {χ : E4 → ℝ} (w : Window x χ)
    (b : Axis) (d : ℕ) (B : S.Field d) : shellGrad T J χ b x q B =
      S.useAt T x (Fin.cons ⟨d+1,Y d b B⟩ q)
```
`Window x χ` (72-73): χ smooth, compact support, equal to 1 near x 0, and the other points outside its topological support. All n, all distinct x, all labels, all windows, all b. For phase i through `flux i` with `Y = P.deriv`; `calculus i : P.Derivatives (ensemble i)` says that `P.deriv d b B` in a slot is the partial derivative in that slot. This is (772) letter by letter, after a permutation of slots. MATCHES. The rotation law 95-97 is the analogous statement for so(4). The real-time version is exported too, for every phase: `Completed.continued_stress (i)`, that is `Stress.Force` (`YM/EveryPhase/Implement.lean` 81-92). In words: in the Wightman theory of phase i the smeared J is symmetric, hermitian, conserved and Lorentz covariant, and the commutator of its charge (a unit-integral smearing in time, cut off in space only at points that are spacelike to the region of the test function) with any field is the infinitesimal translation or Lorentz transformation (`Generates`, 56-58). T derives its real-time version by hand (CLXV.1) and does not cite this one.

* **Nontriviality of each phase** (used in CXII.4 so that "gap" means a nonzero state). Lean gives a nonzero centered trace pair only in the SELECTED phase (`TraceExclusions.shortDistance`, `positive`). T extends it to every phase by the argument "if phase i factorizes, then trace minus its mean is null in phase i, hence null in the selected phase by `retains`". I checked this argument at statement level: `null` is the kernel of all pairings with words, and it is phase independent. MATCHES AFTER A SMALL ARGUMENT (the one T gives). There is a shorter one from an exported fact: `Realizes.faithful` (`YM/Fields/System.lean` 58, 131), which `Completed.isTheory i` gives for every i, says that a label which is not null has a nonzero field in phase i. The label Θ_J minus its mean in phase i is not null, because the centered trace pair of the selected phase is not zero. Its field has mean zero in phase i, so it would vanish if the Hilbert space of phase i were one-dimensional.

* **Not asked for, but exported and not cited in T:** a low-energy bound that is COMMON to all phases, `Completed.light` and `Completed.heat` (`EveryPhase/Extension.lean` 57-63, `EveryPhase/Light.lean` 221-222). For every finite sum A of products of fields smeared with compactly supported tests there is one M such that, for all phases i, the energy distribution of AΩ gives (0,u] at most M u² (0 < u ≤ 1), and ⟨AΩ, (e^{-sH} − P₀) AΩ⟩ ≤ M s^{-2} for s ≥ 1.

Verdict on H1: every atomic claim has a declaration, for every phase, inside the headline conclusion or in the structure `Final` which the headline produces. No missing piece found.

## 2. Hypothesis H3, October (deepest part)

### 2.1 The cell bound in the release

`YM/Extraction/Center.lean` 21-23 and 38-40:

```lean
def centeredBudget (v : C.book.Token) (A : ℝ) (m N p : ℕ) : Prop := ∃ h : m ≤ N,
    C.ref v.1 ≤ N ∧ ∀ o : Site (C.side N p), Interior ((center C.S p h o).chamber 0) (C.seen v o) ∧
    (center C.S p h o).rootTest (C.beta N p) (C.seen v o) ≤ A
def Wcmain (C : Family G) := ∀ d (R ε : ℝ), 0 < R → 0 < ε → ∃ A : ℝ, 0 ≤ A ∧ ∀ m,
    C.ref d ≤ m → ∀ᶠ N in atTop, ∀ p, ∀ v : C.book.Ref d, ‖v‖ ≤ R →
    centeredBudget C ⟨d,v⟩ (A*C.S.a m^(-(d:ℝ)-ε)) m N p
```

In words. It is a statement about the LATTICE theory (finite cutoff N, finite period p), about one family C, with no extraction order and no phase in it. For every cap d, radius R > 0 and ε > 0 there is ONE constant A. Then for every level m ≥ ref d there is a threshold N₀(m, d, R, ε), and for all N ≥ N₀, all periods p, all labels v in the ball of radius R and all lattice sites o: the cutoff field O_N(v, o) is supported strictly inside the cell of width a_m centered at o, is gauge invariant, bounded and measurable there, and its chessboard root norm is at most A a_m^{-d-ε}. A is chosen before m, N, p, v, o. Only the threshold depends on m.

The form that T cites, `YM/Cells/Packing.lean` 68-79:

```lean
structure CellHyp (C : Family G) (f : Extraction.Order) : Prop where
  all (N p) : Seam G (C.side N p) (C.beta N p)
  centered (d : ℕ) (ε R : ℝ) (hε : 0 < ε) (hr : 0 < R) : ∃ m₀ : ℕ, C.ref d ≤ m₀ ∧
    ∃ A : ℝ, 0 ≤ A ∧ ∀ m ≥ m₀, ∀ η : ℝ, 0 < η → f.late fun N p => ∃ h : m ≤ N,
      ∀ v : C.book.Ref d, ‖v‖ ≤ R → ∀ x : Site (C.side N p),
        Interior ((center C.S p h x).chamber 0) (C.O N p (d := d) v x) ∧
        (center C.S p h x).rootTest (C.beta N p) (C.O N p (d := d) v x) ≤ A * (C.S.a m) ^ (-(d:ℝ)-ε) + η
```

Same content along the order f, with a free additive η. `f.late` means: for all large period indices k, for all large mesh indices j (`Extraction/Orders.lean` 47). The comment in the file says "`A` here independent of m"; the quantifier order confirms it. `Wcmain.projects` (Center.lean 42-56) proves `CellHyp C f` for every order f with m₀ = ref d and the SAME A. So A depends neither on the order nor on the phase.

`Seam` (`Cells/Certificate.lean` 14-19) is the chessboard inequality |⟨∏_i copy_i(F_i)⟩| ≤ ∏_i rootTest(F_i) for functions F_i that are `Interior` to the base cell, plus reflection positivity and the triangle inequality for rootTest. It is a theorem for every β ≥ 0 (`laws`, 21-24).

### 2.2 Who proves it, and is it unconditional

* `YM/MergeProof/Gardens.lean` 19 `lemma gardena (hG:G.Simple)(hK:Mix.paidL C) : Extraction.Wcmain C`. Its other hypotheses are the renormalization-group data of the family (`Tabs`, `C.Makes`, `Geyser ...`, `∀ i, 1 ≤ r i`). In the proof (26-35) the constant is `y = 1 + Σ_{i<k} b i`: above a level k the ratio is ≤ 1, and the FINITELY many levels below k are absorbed in the sum. So the constant is honestly independent of m.
* `YM/SharpGram/Assembly/SameFactory.lean` 60-62 `havens_log` produces for the constructed run a `Barn`, whose field `sponsors` (`YM/UVExtension/Harvest/Barn.lean` 22) contains `Extraction.Wcmain X`. The only hypotheses that survive to the outside are `G.Simple`, a kernel choice with `Branches`, and orders with `Draft`; the run then supplies them.
* `Wcmain.projects` turns it into `CellHyp`, stored as `Spec.Seed.copies` (`YM/Spec/Closed.lean` 20-26), reached as `F.room.copies` for every `F : Final C f S`.
* `YM/TraceExtension/Endpoint.lean` 155-159, `Trace.Target.main`, states `Extraction.Wcmain C` as a conclusion with hypotheses only "G simple, b > 0".
* `verification/declaration-usage.tsv` marks as **used** by the headline: `Wcmain`, `Wcmain.projects`, `CellHyp`, `CellHyp.centered`, `Seam`, `seamless`, `center`, `Barn`, `Barn.sponsors`, `havens_log`, `gardena`, `EveryPhase.sameBound`, `Almanac.priced`, `OS.producer`, `admitted`, `phase_budget`, `viewer_cost`, `Cards.carrying`, `deck_limit`, `Slice.reflected_positive`. (`Almanac.copy` is marked outside: compiled, but not needed by the replayed endpoints.)
* I searched the folders Euclid, Phase, EveryPhase, OS, Cells, Extraction, OPE, TraceExtension, Nonperturbative, Spec, Independent, R2I, Slice, Lattice, RG, SharpGram, UVExtension, MergeProof for `sorry`, `admit`, `native_decide` and `axiom`: no occurrence in code (one English "admit" in a comment).

So the cell bound is not a hypothesis of the headline theorem. It is a field of the structure `Final` that the theorem constructs.

### 2.3 From the cell bound to B_m

`YM/OPE/Eye/Fast.lean` 22-31 (`admitted`) calls `U.room.copies.centered (x i).1 δ (R i) hd (hR i)` with `R i = 1+‖(x i).2‖` and closes with η = 1 (line 31, `hu j _ (hi j) 1 one_pos`). The price is `(1+Y j) * a_k^(-(d_j)-δ) + 1`. This is T's B_m = 1 + C a_m^{-d-δ}. MATCHES.

Two remarks. (i) `admitted` itself is only an instance at a moving level; for (1254) T uses `CellHyp.centered` directly, and that is enough. (ii) `viewer_cost` (55-57) gives near-canonical powers in every viewer, but only for VACUUM correlations of separated points; it is not an operator bound. `Spread.AllCopy` (`YM/OS/Slabs.lean` 111-113) is an operator bound uniform in the number of letters, but with an unspecified power A. So **(1254) is not a Lean statement**. It needs T's hand proof, checked next.

### 2.4 Line-by-line check of T 22052-22078 (the proof of (1254) and (1255))

Notation: D = side of the periodic box in lattice units, b = a_m/a_N (tile width), l = D/b, P = one-step transfer operator, Z = Tr P^D.

**22056 (fields fit in their tiles, adjoints).** Given by the first half of the cell bound: `Interior (center ...).chamber 0) (C.O N p v x)`. The reflected adjoint is again a cutoff field with a transformed label: `YM/Source/Construction.lean` 74 `reality`, 88 `rotated`; the label map is linear on the finite-dimensional space `Ref d`, so a larger R covers it. MATCHES.

**22058 (tiles).** "Odd width b and even number l". Odd: `Lattice/Scale.lean` 92 `toDepth_odd`. Even: the number of tiles per axis is `side m p = period p * denominator m`, and `side_four (m p) : 4 ∣ (S.side m p).val` holds for ALL m, p (line 76; it is built into `Schedule` by `period_four`). The structure `Tiling` even requires evenness (`even : period.val = 2*widthHalf.val`). So no parity or period condition is missing. Because b is odd the tile is centered at a lattice site, and because the tiling is of kind `.link` the seams are link planes, which is what the half steps P^{1/2} on both outer edges mean.

**22058-22062 (Tr (A*A)^{l/2}/Z ≤ B_m^l).** Take F_i = F for the l cells of one time column and F_i = 1 elsewhere in `Seam.inequality`; rootTest(1) = 1. The copies alternate reflection with complex conjugation (`Tiling.omega` 58, `copy` applies `star` on odd cells), so the left side is Tr(A A* A A* ...)/Z with l/2 pairs. Hence ‖A‖_l ≤ Z^{1/l} B_m. Correct. F need not be reflection even. The operator P and the formula Z = Tr P^D are NOT in the Lean release (Lean has reflection positivity and the chessboard inequality only). T proves them by hand in CLII.5: the temporal kernel is a product of exp(c Re Tr(π(g)* π(g'))) with c ≥ 0, hence positive semidefinite (the lattice coupling is nonnegative at EVERY cutoff and period: `seamless`, `Cells/Packing.lean` 81-84, gets 0 ≤ C.beta N p from `C.Makes`); it commutes with the gauge average; the half spatial weights are a congruence. I checked these three steps; P ≥ 0 holds. P is compact at fixed cutoff, so Schatten norms make sense.

**22064, first half (different widths, Schatten-Hölder).** Insertions with odd widths b_1, ..., b_q in disjoint time intervals and blanks of total length c = D - Σ b_i. Exponents 1/p_i = b_i/D and c/D add up to 1, ‖A_i‖_{D/b_i} ≤ Z^{b_i/D} B_{m_i}, ‖P^c‖_{D/c} = Z^{c/D}. Product: Z ∏ B_{m_i}. So the normalized moment is ≤ ∏ B_{m_i} exactly, with no volume factor. The same Z occurs for all widths because it is the same box. Each b_i divides D since D = side m_i p · b_i. Correct. A small spatial displacement of an insertion conjugates A_i by a unitary commuting with P and does not change the norms.

**22064, second half (passage to the limit, "every viewer").** Point limits are given only at grid positions without coincidences on ANY axis: `OPE/Cards/Pressure.lean` 25-27 `variation` needs `Order.grid C k b ∈ generic _`; labels may converge along the filter. The insertions of one time column coincide in the three spatial coordinates, so they must first be displaced in space by small grid vectors; T says "common grid" and "continuity". Then remove the displacements by continuity of the limit table on distinct points (`Table.Smooth`). The number of insertions is fixed during this limit. Correct.
For the phases T uses `carrying` (`Pressure.lean` 98-100). Its hypothesis is, literally, `∀ m : ℕ, ∀ᶠ t : ℕ in atTop, ∀ᶠ i in 𝓕, ‖deck C e m t (editorial E Y) i.1 i.2‖ ≤ c^(2*m)`. The translates in `deck` are by `Episode.step` (`YM/Bid/Fetch.lean` 43), which moves ALL FOUR coordinates by `count*(2*t*j)`, not only time as T writes at line 19195. This is harmless: the time separation is as T needs, and the extra spatial shift is again a unitary conjugation.

**22066-22071 (power argument).** Lean has exactly the needed lemma, `YM/OS/Train.lean` 70-71, 116-117:

```lean
def QRead (A : ℝ) (h : Slab a d w) := ∀ v : Future L a, ∃ B : ℝ, ∀ n : ℕ,
    ‖S.gram a (ride h v n).val (ride h v n).val‖ ≤ B*A^(4*n)
theorem producer {A : ℝ} (H : Slab a d w) (hv : S.Hierarchy) (ht : QRead S A H) (hA : 0<A) :
    ∃ P : V.GNS.H.Op, ‖P‖ ≤ A ∧ ∀ i, P (V.GNS.plant i) = V.GNS.plant (entering H i)
```

`B` may depend on the end word v, not on n. That is what T has: the prices of the end words are taken at their own small widths and do not depend on n. For each n a separate limit is taken, so no uniformity in n of any cutoff threshold is needed. (The limit is: mesh to zero at a fixed period, then period to infinity, `Extraction/Orders.lean` 47 and 61-64. So one chooses a large period first and a fine mesh after it.) T's sentence "I use no rate in the convergence of a growing number of correlation functions" is right. The insertions are spaced by 2t ≥ 2a_m, so the tiles of width a_m are disjoint with slack.

**22073 (choice of level).** The first m with a_m ≤ t satisfies t < a_{m-1} = L_{m-1} a_m. T bounds the block size L by `OnBudget.mesh : ((Q.S.block m).val:ℝ) ≤ Q.clock.hatBeta m` (`OPE/Log/Plans.lean` 16), with `hatBeta m = bar + slopeConstant * scale m` (`RG/History.lean` 79), so t/a_m ≤ C(1+log(1/t)). Correct. `OnBudget` is not visible in the statement of the headline theorem (it holds for the same run: `R2I/Campaign/Accepted.lean` 69 `tic`, 133 `logBudget`). It is also not needed: `Fits.mesh : S.schedule.Gentle` (`RG/History.lean` 98) is part of the type `Family`, and says log(block m)/scale(m) → 0. This gives t/a_m = t^{-o(1)}, which the loss δ < ε absorbs. For t between the first usable level a_{ref d} and 1: X_t = e^{-(t-t')H} X_{t'} e^{-(t-t')H} has norm ≤ ‖X_{t'}‖. Since a_0 = 1 and `ref d` is a fixed number, the constant stays finite.

**22073-22077 ((1255)).** (1255) is (1254) at t = 1/(1+u), because e^{-tH} ≥ e^{-1} on energies ≤ u+1. (T writes "use (858) with t = (1+u)^{-1}"; it means the conversion from slabs to energy blocks explained there, P_u X P_v = P_u e^{bH} X_b e^{bH} P_v.) The constant is e² times that of (1254). Phase means are bounded uniformly: `Out.weak` (`YM/Phase/Mixture.lean` 78-86) makes them continuous in the character, and the character space is compact.

**Result for (1254): MATCHES AFTER A SMALL ARGUMENT.** I found no gap in 22052-22078. (The rest of the range named in the task, up to 22085, is the statement of (1256); see 2.9.)

### 2.5 The four questions of the task

* *Is the constant independent of the level m?* Yes, by the quantifier order `∃ A, 0 ≤ A ∧ ∀ m ≥ m₀` and by the proof of `gardena`. It depends on d, δ, the norm radius R, the family and the group.
* *Is it independent of the phase?* Yes. The cell bound is a lattice statement and does not know the phase. See 2.6.
* *Is an even number of tiles or a period condition needed?* Evenness is needed and is automatic (`side_four`). The period must only be large compared with the fixed experiment. The order of limits allows that: the mesh goes to zero at a fixed period and the period goes to infinity last, so one can choose a large period first and then a fine mesh.
* *Are the physical fields covered, not only cutoff fields?* Yes. J_ab is an element of `S.Field 4 = Ref 4 ⧸ null`. Choose any representative v in `Ref 4` (the quotient map is onto). The cutoff field C.O N p v x converges to it in every correlation at untied points, the bound holds for every v of bounded norm, and by `retains` (section 1.1) the same v represents the same physical field in every phase. The lift is fixed, so R is fixed. For moving labels (used in (1256)) the bound is uniform on balls of `Ref d`.

### 2.6 The constant is common to all phases

`YM/EveryPhase/Pack.lean` 95-97 and 196-197:

```lean
lemma sameBound (H : S.Hierarchy) (hs : Steady V) (ho : P.Out) (hr : P.receives T i)
    (ht : T.Hierarchy) (Z : Chamber T timeAxis) (B : Spread Z) (h : Slab timeAxis d w) :
    ‖B.place d w‖ ≤ ‖A.place d w‖
lemma Almanac.priced {F : Final C f S} (L : Almanac F) (i : F.α.space.X) (h : ℝ≥0) : ∀ (u : C.book.Word), Slab timeAxis h u →
    ‖(L.spreads i).place h u‖ ≤ ‖F.α.unselected.place h u‖
```

In words: for EVERY character i, every slab width and every word of labels, the slab operator in the phase i has norm at most the norm of the same slab operator in the unselected periodic table. The headline theorem produces the Almanac L. So it is enough to prove (1254) in ONE table, the unselected one, and the constant C_{ε,X} is automatically common to all phases. This is shorter than T's route through `deck` and `carrying`, and it closes the phase question completely for operators of the form e^{-tH} (word) e^{-tH}.

For fixed words with an unspecified power the uniform statement is itself in Lean, `Almanac.copy` (202-204): `∃ C₀ Q, 0 < C₀ ∧ ∀ i, ∀ w d, ...`: C₀ and Q before ∀ i. This is T (858).

An extension that (1256) needs: `sameBound` is stated for one word, not for a linear combination of words. Its proof (24-74) uses only X(entering h v) = place(h)·X(v), adjoints, and that the character is a bounded linear functional. The same proof works word for word for Σ c_j place(d, w_j). This is my remark, not a Lean lemma. T does not need it, because T passes to the phases with `carrying`, which is stated for whole polynomials.

### 2.7 (1254) without a transfer operator (sketch, my own)

The only hand-made object in 2.4 is P with Z = Tr P^D. It can be avoided. Take t' = a_m/2 and the tiling at level m. Put one insertion in the centre of each cell of a time column (spacing exactly a_m = 2t'). Price each insertion at level m+1 or m+2 and move it slightly in space inside the margin: `PaidAt.smaller` (`OPE/Cards/Literal.lean` 45-48) says that the price does not change in the larger cell. The letters of the end words that fall in one cell are priced by `exterior` (70-76) with a finer inner tiling; this costs a constant depending on the end word only. Then `Seam.inequality`, the untied point limit, continuity and `OS.producer` give ‖X_{t'}‖ ≤ B_{m+2}. For t ≥ t' use contractivity. The loss a_m/a_{m+2} is t^{-o(1)} by `Gentle`. So (1254) follows from statements that are all in the release, with only bookkeeping by hand. I did not write the bookkeeping out in full.

### 2.8 The bound ρ([0,v²]) ≤ C v² for v ≥ 1 (T after (1347))

This is a consequence of the first line of (814), not of the cell bound: Z(1/v) ≤ C v⁸ gives, by the spectral formula (841), v⁶ ρ([0,v²]) ≤ C' v⁸. I re-derived this step: by (841) Z ≥ (4/15) A, where A is the integral of r⁴ against the whole measure ρ, and for s ≤ v² the momenta v ≤ r ≤ 2v alone give A ≥ c v⁶ ρ([0,v²]) at time 1/v. It is uniform in the phase because (814) is. Verdict: MATCHES AFTER A SMALL ARGUMENT, resting on 3.3 below. (T gives the same derivation from (814) at 29634.)

### 2.9 (1256), the expansion between heat buffers

(1256) is not a Lean statement. The Lean OPE (`SeparatedOPE.remainder`, 3.1 below) is about correlations with spectators at fixed distance c, uniform in the phase. It is not an operator bound. T builds the operator bound by hand. Its inputs:

1. **A cell bound for the DIFFERENCE product minus one field.** `YM/OPE/Log/Fees.lean` 53-58 `ShortPrice` and 66-69 `cost_funding`:

```lean
structure ShortPrice (C : Family G)(g o : ℝ)(Q : I→ℝ)(p:ℕ)(d:I→ℕ)(k m j:ℕ) : Prop where
    quote (N q:ℕ)(hn:j<N)(hu:k ≤ N) : ∀ (s:(i:I)→C.label (d i))(r:I→Site (C.side j q)), ... →
       ∃ z:C.label p, let g': Config G (C.side N q)→ℂ:= (fun u=>∏ i,f i u)-C.O N q z 0;
       Next.UVStress.quota C p m N q z ≤ g ∧ Cells.Interior (V.chamber 0) g' ∧ V.rootTest (C.beta N q) g' ≤ o
```

In words: for all cutoffs N > j, all periods q, all labels s of bounded quota and all screened sites r, there is a label z of cap p such that the product of the fields minus C.O z has root norm ≤ o in the cell of width a_k. `cost_funding` gives o with rate −((t+1/16)(a−b) − (Σd_i)a) in the scale T = log(1/r) when a_k, a_m, a_j have heights b < a, a, a. With a = 1 and t = d this is r^{(d+1/16)(1-b) - Σ d_i}. After T multiplies by ∏ a_j^{d_i} it is exactly (1257). MATCHES. The label z depends on N and q; T keeps it moving and passes to a finer filter (`Dress`, `price_plot_M`, `OPE/Log/PricePlot.lean` 23-46). This is what the Lean lemma gives. Status: these four declarations (files `OPE/Log/Fees.lean`, `OPE/Log/PricePlot.lean`) are compiled theorems, but no endpoint uses them and the kernel replay did not cover them (section 0).

2. **The column of differences (T CLXXXIV.1).** The root bound is taken on the difference itself, and the column is the one of 2.4. For fixed n the product of 2n differences is expanded into 2^{2n} words, each converging by `variation` with moving labels at untied positions; the bound was taken BEFORE the expansion. Then the power argument. This is sound. T correctly notes that ties inside one summand's own copy are excluded by the screening and ties between different copies are broken by translating whole copies. For the phases T needs `carrying` for a polynomial episode with moving labels, which is exactly its Lean form (`E : Episode`, `Y : Moving E`, `travel`).

3. **Replacing the limit label q by the fixed calibration B_d.** T uses (913), (917), (918), (921), which are hand statements built on:
   * ultraviolet frames for ALL caps d on S: `YM/TraceExtension/Atlas/Global.lean` 16-21 `Bliss.picks` (every sequence s_k → 0 has a subsequence with a scaling frame), `Chart/Time.lean` 52-59 `Scribe`, `Prom/Zoom/Running.lean` 19-23 `StarPath.approach`, and `YM/Next/UV_STRESS/Focus.lean` 208-212 `comparison_jets` (jets of all arities, caps and orders from `Approaches`). MATCHES T (906);
   * the two-scale remainder rate `YM/OPE/Orbits/Separated.lean` 27 `all_rate` (first form `YM/OPE/Exchange/Arrangement.lean` 68 `arrangement_cost`): rate `weight d*a - (D+1)*(a-b) + weight e*c`, for every choice of viewer along the filter. With a = 1, b = c = α this is the exponent in (917). Its hypothesis `Services C F S` (`Arrangement.lean` 56-60) is exported: it is the first field of `Independent.Core` (`YM/Independent/Core.lean` 20). MATCHES.

4. **Time ties for a pair (T CLXXXIV.2).** I read it in detail. New inputs are only: locality in every phase (`WightmanAxioms.localFields`, all i), continuity of two-letter slabs through a time tie (`Spread.Laws.regular`, `OS/Slabs.lean` 155-156: smooth on the whole set `{x | Slab a d (realize v x)}`, which has no time ordering; given for every phase by `storeys`, Pack.lean 134-155), and (1254). I checked the interpolation: the cardinal coefficient at the node jh is (N!)²/((N−j)!(N+j)!) · j/(j−1/2) ≤ 2, the nodal quotient is (C N h)^{2N} with N h = 2T^{-2}, so the contour error is T^{-4T(1+o(1))} e^{CT}, smaller than any power of r = e^{-T}. The gluing across the imaginary diameter by primitives and Morera's theorem is a standard one-variable edge-of-the-wedge argument; the polynomial blow-up |Re τ|^{-p} that it needs comes from (1254).

**What (1256) uses beyond the statement of the headline theorem:** `LogPackage` (hypothesis of `cost_funding`), `Bliss`, and for some estimates `Mantle`. The headline theorem does not mention them. (The exported `Services` contains the weaker `Package`; the four extra fields `lightCuts`, `money`, `spare`, `support` of `LogPackage`, `OPE/Log/Plans.lean` 29-33, are what is missing, and `cost_funding` uses `lightCuts` and `spare`.) They are proved for the same run: `R2I/Campaign/Accepted.lean` 100-106 `Funded.logPackage`, 135 `trace` (∀ f S F, Trace.Target.Result F h, which contains Bliss), 136-148 `refine` (contains `Mantle` for every ultrafilter below the fuse filter); and the headline's family is `(Independent.fundedRun hG hb).family` with `Funded` proved in `Independent/ConstructionRun.lean` 14-17. The statement of `constructed` hides this ("there is a family C"). The endpoint `continuum_with_position_tests` (`Nonperturbative/Continuum.lean` 28-39) does not: its statement names the family, see section 6 (2).

**Verdict for (1256): MATCHES AFTER A LONGER HAND ARGUMENT**, with inputs that are in the release but not in the exported statement. The hand steps (917)-(921) and CXXXIV-CXXXVI I have read but not re-proved.

### 2.10 Remark on H2

I searched TraceExtension, Nonperturbative, OPE, EveryPhase, Next, Mink, Spectral, Euclid, OS and Phase for null energy, light ray and similar words: there is no Lean statement about averaged null energy operators. H2 is T's hand work on top of H3, (1256) and locality. NOT FOUND in October, and T does not claim otherwise. The same search in November (public files and the whole tree) finds nothing either.

## 3. Hypothesis H4, October

### 3.1 The exported OPE

`YM/Nonperturbative/HeadlineSpec.lean` 24-38, part of the conclusion of the headline theorem:

```lean
structure SeparatedOPE : Prop where
  coefficient (I : Type) [Fintype I] (d : I → ℕ) (a : Labels S d) (M η ε : ℝ) :
    0 ≤ M → 0 < η → 0 < ε → ∀ (j : ℕ) (i : Q.channels j), ∀ᶠ r : ℝ in 𝓝[>] 0,
      ∀ (x : I → E4) (o : E4), WithinRoom r M η x o →
        ‖Q.coef j i x a o‖ ≤ r ^ ((j : ℝ) - weight d - ε)
  remainder ... (D : ℕ) :
    ∀ᶠ r : ℝ in 𝓝[>] 0, ∀ (x : I → E4) (o : E4) (y : J → E4),
      WithinRoom r M η x o → ClearOf o y c → ∀ s : Viewers F,
      ‖whole (spectator F s) x a y b - ∑ j : Fin (D + 1), ∑ i : Q.channels j.val, Q.coef j.val i x a o *
          whole (spectator F s) (sole o) (sole (Q.actor j.val i) : Labels S (fun _ : Unit => j.val)) y b‖
        ≤ r ^ ((D : ℝ) + 1 - weight d - ε)
```

In words. Fix finitely many labels a at the cluster and b at the spectators, and constants M, η, c, ε, D. Then there is r₀ such that for all 0 < r < r₀, all cluster positions within M r of o and mutually ηr apart, all spectator positions at distance ≥ c, and ALL viewers s (S itself and every phase), the error of the expansion through cap D is at most r^{D+1-w-ε}. The coefficients do not depend on the viewer. J may be empty (then `ClearOf` is void).

### 3.2 T (811): the difference between two phases

Take J empty, D = 5, subtract two viewers. **MATCHES AFTER A SMALL ARGUMENT**, namely T's: (i) one-point values factor through the average over the hyperoctahedral group; (ii) the invariant quotient labels through cap 3 are constants, at cap 4 they are 1 and Θ_J, at cap 5 nothing new. I checked the counting: at cap 4 the invariant quadratic expression is Σ_{i<j} F_ij², with one colour form because G is simple; at weight 5 the inversion x → −x gives a minus sign. Hence only j = 4, 5 contribute, F_χ − F_χ' = (m_χ − m_χ') b(r; x) + O(r^{6-w-ε}), |b| ≤ C r^{4-w-ε}. The threshold r₀ and the constants are common to all phases because `∀ s : Viewers F` stands after `∀ᶠ r`.

### 3.3 T (813), (814)

*The trace pair.* Exported by the headline theorem, `HeadlineSpec.lean` 92-95, but only for the SELECTED phase:

```lean
  shortDistance :
    Tendsto (fun s : ℝ => ((s^8 * (Real.log s⁻¹)^2) : ℝ) • euclidean F s)
      (𝓝[>] 0) (𝓝 (Trace.Verse.award G : ℂ))
  positive : 0 < Trace.Verse.award G
```

`award G = 12*(d2²/b0²)*lieDim/π⁴ = 3 q/π⁴` (`TraceExtension/Verse/Day.lean` 41 with d2 = −b0/2). This is the second line of (814) in the selected phase, for all real s → 0. With (811) for the word Θ_J Θ_J (weight 8) the difference between two phases is O(s^{4-ε}) after multiplication with s⁸, so the same limit holds uniformly in every phase and in S. **MATCHES AFTER A SMALL ARGUMENT, and it uses exported statements only.**

*The shear pair and all products of stresses.* T (813) and the first line of (814) (r⁸ Z(r) → 8q/π⁴) need more. T uses `Trace.Target.Result.stress` (`TraceExtension/Endpoint.lean` 99-107), in particular the fields of `FieldComparison` (37-64):

```lean
    positions : ∀ m : ℕ, ∀ᶠ s in trail, chores s (P' s) m
    measures : ∀ᶠ s in trail, Measures F s (P' s) (κ s) (d s) (e s)
    spinTwo : Tendsto κ trail (𝓝 1)
    centerComparison : ∀ᶠ s in trail,
        s^(4:ℕ) • TraceExtension.center F=
          (4*d s) • TraceExtension.centerIn S (selected F) (P' s (stepField C))
```

`trail = 𝓝[>] 0`, so these hold for all small real s, not along a sequence. `chores r p m` (`Atlas/Global.lean` 32-33) says: for all n ≤ m, all cap-4 basis labels, all derivatives of order ≤ m, on a window exhausting the distinct tuples as m grows, the moment of S at the points r x with labels moved by p differs from the free Maxwell moment by at most 1/(m+1). `Measures.reads` (`Pith/Wall.lean` 13-14) says s⁴ J_ij = P'(κ·J^M_ij + d δ_ij stepField + e δ_ij unit). All of this is about S. The other phases follow from (811).
`Trace.Target.Result F h` is a theorem for every `Final` on the constructed family (`Accepted.lean` 135, 153-154), but **it is not part of the conclusion of `YangMills.constructed`**. The headline exports only `TraceExclusions` (selected phase, trace pair) and `FirstExtension` (`Pert/FirstTarget.lean` 26-39: jets with stress insertions on S, but only along ONE discrete sequence of scales X.r k). T says this itself at line 15076 (it keeps the argument `trace` of the proof of the headline, and cites `Broad.trace` "for every `Final` on this funded family").
Two other exported statements could be thought to close this gap; they do not. `Independent.Core.trace` is the structure `Tests` (`Integration/ManuscriptTraceTests.lean` 62-75): it takes from `Result` the centering, the identity for the trace field, the trace asymptotics, the trace measure and the exclusions, but not the field `stress`. `Pert.Position.FourMeters` (`Pert/Position/Four.lean` 23-47, with `Crest.lean` 45-48) speaks about ordinary correlations read in the moving frames X.U k, with no marked stress slots, and only about limits k → ∞ along the same X. Nor does the field `fit : Stable ...` of `FirstExtension` bound the ratios of the scales (`Next/UV_STRESS/Invert.lean` 121-125: only reality, inclusions and units of the frames). The release states the limitation itself, `Pert/FirstTarget.lean` 60-61: "No claim that the measured weak sequence values interpolate to all sufficiently large real UV scales."
I checked the numbers: shear pair 8q/π⁴ = 2 C_T with C_T = 4q/π⁴ for q Maxwell fields; trace pair 3q/π⁴.
**Verdict: MATCHES AFTER A SMALL ARGUMENT with respect to the release; WEAKER THAN USED with respect to the exported statement alone.** Missing in the export: the limit of the shear pair for all real r → 0 (or a bound s⁸ Z(s) ≤ C uniformly for small s).

### 3.4 T (1597), "the trace is better than canonical"

(1597) says σ_l((r,∞)) ≤ C r^{-2}(1+|log r|)^{-2} for the trace column. T derives it from (1469), the logarithmic trace estimate. In each phase one can use instead the second line of (814): with P_tr = 9 D_0 in (841) and t = 1/v this bounds the ρ_0-mass of [v, 2v] in the variable m = √s by C v²/(1+log v)². Dyadic sums give (1597). T says the same at line 42864: "the phase version of (1597) follows by its proof using the second limit of (814), with no need for a selection of phases". **MATCHES AFTER A SMALL ARGUMENT**; by 3.3 it needs only exported statements (trace pair of the selected phase plus (811)). refE.md reports that (1597) is used only to make some quantities finite.

For the SELECTED phase there is even a direct Lean theorem on the spectral measure, which T does not cite. `YM/TraceExtension/Endpoint.lean` 67-82:

```lean
structure HighEnergy (μ : Measure E4) : Prop where
    spectral : TraceSpectrum F μ
    compact (φ : E4 → ℂ) (hc : Continuous φ) (hk : HasCompactSupport φ) :
        Tendsto (fun ρ : ℝ => Zlog ρ • ∫ p:E4, φ (ρ⁻¹ • p) ∂μ)
          atTop (𝓝 ((award G / (1536 * Real.pi)) • ∫ p:E4 in cone, Mink.m p^2 • φ p))
```

Here μ is the energy-momentum measure of the centered trace in the selected phase, `Zlog ρ = ρ^{-8} (log ρ)²` (`LogScaling.lean` 20), `m p` is the invariant mass squared, and the limit is over all real ρ → ∞. A test function φ that is at least 1 on {1 ≤ m ≤ 4, 1 ≤ |p| ≤ 2} gives the bound C v²/(1+log v)² on the ρ_0-mass of the shell [v, 2v] at once. The existence of μ is exported: `∃! μ, HighEnergy F hG μ` is the field `spectrum` of `Tests` (`YM/Integration/ManuscriptTraceTests.lean` 72), inside `Independent.Core.trace`.

## 4. Hypothesis H5, October

* **Common constant in (1254).** Yes, by `Almanac.priced` (2.6). MATCHES AFTER A SMALL ARGUMENT.
* **Common constant in (858)** (unspecified power). `Almanac.copy`: C₀, Q before ∀ i. MATCHES.
* **Common limits (814).** The selected-phase or S limit plus (811), whose threshold and constants are uniform over `Viewers F`. MATCHES AFTER A SMALL ARGUMENT (3.2, 3.3).
* **Inputs of the gap test (1698)** (table at T line 598: CXII.4, CXIV.1, CXXVII.1, CXXXVIII.1, CLXV.1 and (814)). CXII.4 and CXIV.1 are H1. CXXVII.1 is (858) with common constants. CXXXVIII.1 (two-letter slabs of J J through time ties) is `Spread.Laws.regular`, for every phase by `storeys`, and its bounds are common by `priced`. CLXV.1 (energy bounds (1159) and locality on the smooth domain): T proves this by hand from (858), the slab laws and the symmetry of the Euclidean functions; all those Lean inputs exist for every i. The release has its own locality statement for every i (`localFields`), for smeared Wightman fields; T does not need it. I did not re-prove T's continuation argument there. (814) as above. MATCHES AFTER A SMALL ARGUMENT for each.
* **The gap test needs H3 only in the weak form (858).** T 29634: "The one-curl proof does not actually require the operator improvement in (1254)". So (1698) rests on H1, on (858) (`Almanac.copy`, a common constant with an unspecified power), on the slab laws and on (814). The sharp bounds (1254) and (1256) enter (2405) through H2 (the sign (1249), T 22885) and through (2397), (2400).
* The "one constant for all phases" is a statement about ONE compactification: for fixed (G, b, order p) the headline gives one F and all its characters i. Different orders p may give different S and other phases. The family C is the same for all orders. By `Wcmain C` (level C: `havens_log`, `Trace.Target.main`) the constant A of the cell bound is then the same for all orders too; the exported field `F.room.copies : CellHyp C f` alone would allow A to depend on the order f. Whether the short-distance THRESHOLDS are the same for two different S is not stated. T needs neither.

## 5. The November release

Paths in this section are relative to `_releases/OpenAI-YM-20261104/lean`.

### 5.1 What is stated and how it is proved

`Comparators/Existence/Challenge.lean` 5-8 states the public theorem (its `sorry` is the placeholder of the reference statement; the proof is `Comparators/Existence/Solution.lean` 27-74):

```lean
theorem YangMills.jointExistence (g : YangMills.GaugeGroup) (simple : g.IsSimple) :
    ∃ (free : YangMills.Maxwell.Reference g) (run : YangMills.Wilson.Construction g),
      run.Realizes free
```

The only hypothesis is `IsSimple`. `Realizes` (`YangMills/Existence.lean` 41-46) says in words: one lattice family, one set of lattice fields and one table of finite-volume point values are fixed first (`FixedPointReturns`); then for EVERY strictly increasing sequence p of volumes there is a subsequence with a hierarchy T for which `ContinuumLimit` holds. `ContinuumLimit` (20-37) has these fields:

```lean
  smeared ... pointwise ... reconstruction : T.Reconstructed
  fieldSpace : Reconstruction.TableLaws T
  vacuumSectors : Nonempty (Reconstruction.Phases T)
  adjoints ... phaseCorrelations ... ope : T.OperatorProductExpansion
  coefficients ... fusionTrees ... ward : Nonempty T.StressWardLaws
  trace : T.TraceTest
  ultraviolet : ∃ coordinates : ShortDistance.Coordinates B T, ShortDistance.MaxwellLimit B T coordinates
```

`T.correlation none` is the unselected table S, `T.correlation (some i)` is the phase i, for i in a compact metric space `Character`. `separated n` (`Geometry.lean` 59) is the open set of configurations of n distinct points, with no further condition on the coordinates.

Status of the proof. The folder has no `verification/` directory and no logs. `NOTES.md` describes the checking procedure and refers to a companion record that is not in the folder. My text search over all 37,657 Lean files finds `sorry` only in the two `Challenge.lean` files and no `axiom`, `opaque`, `unsafe` or `native_decide` declaration (the word "axiom" at the start of a line occurs twice, inside comments). I did not build it.

### 5.2 H1 in November: in the public statement, for every phase

This is stronger than October's public theorem (level A) and has the content of October's detailed theorem.

* **Normalization, unit, permutations.** `VacuumReconstruction.lean` 25-31 `empty`, `unit`; `CorrelationHierarchy.lean` 126-128 `permutation`. All with `(s : Option T.Character)`, that is for S and every phase. MATCHES.
* **O(4) covariance.** `StressTensor.lean` 71-74 `covariance (s : Option T.Character) (n) (v) (x) (hx : x ∈ separated n) (R : Ward.Rotation)`, with `Rotation = unitaryGroup Axis ℝ`, the full O(4). MATCHES.
* **Wightman axioms in every phase.** `VacuumReconstruction.lean` 139-142 and 92-95:

```lean
structure Phases (T : Hierarchy C) where
  phaseTheory : T.Character → Σ H : HilbertSpace, WightmanTheory H T.labels
  continuedStress (i : T.Character) : ContinuedStress T (phaseTheory i).2
  source (i : T.Character) : PhaseSource T i (phaseTheory i).1 (phaseTheory i).2
structure PhaseSource (T : Hierarchy C) (i : T.Character) (H : HilbertSpace) (A : WightmanTheory H T.labels) where
  axioms : A.Axioms
  faithful : A.fields.Faithful
```

  `A.Axioms` (`Wightman.lean` 228-277) contains spectral representation, forward cone, domain, adjoints, Poincaré covariance, locality. MATCHES.
* **One vacuum in every phase.** `Wightman.lean` 234-236, for every i through `source i`:

```lean
  uniqueVacuum (state : H.carrier) :
    (∀ x, theory.translations.operator x state = state) →
      ∃ scalar : ℂ, scalar • theory.fields.vacuum.1 = state
```

  MATCHES.
* **The Wightman theory of phase i belongs to the Euclidean functions of phase i.** `VacuumReconstruction.lean` 115-118 `euclidean`: at strictly increasing times, `wave n (imaginaryTimes x) (spatialPoints x) ... = T.correlation (some i) v x`, and `boundary`, `tensor` (129-136) identify the boundary values of the same `wave` with the vacuum expectation values. MATCHES.
* **Translation invariance and reality.** Not literal for the Euclidean functions. Translations act trivially on labels (96-97), so W2 gives invariance of the Wightman functions and `euclidean` carries it over. Reality of J: 102-103 `stressAdjoint : A.adjointLabel (minkowskiStress T a b) = minkowskiStress T a b`, for every phase. MATCHES AFTER A SMALL ARGUMENT.
* **Reflection positivity and (774).** Not stated for the limit functions (the public files contain only the lattice time reflection, `LatticeFields.lean` 64-66). Both follow from `source i` by the standard direction "Wightman theory gives positive Euclidean functions": the vectors at positive imaginary times lie in the Hilbert space of phase i, the time shift acts as e^{-sP⁰}, and the vacuum is cyclic. MATCHES AFTER A SMALL (standard) ARGUMENT.
* **Power bound on separated points.** `sliceGrowth` (quoted in 5.3) with a rotation to a direction in which all points are separated gives the bound without derivatives, which is the one T uses in CXII.4. MATCHES AFTER A SMALL ARGUMENT.
* **J: symmetric, conserved, tensor, the same for all phases.** J is `Hierarchy.stress : Axis → Axis → Field 4` (`CorrelationHierarchy.lean` 48), one object for the whole hierarchy; `StressTensor.lean` 78-82 `symmetric`, `divergence`, `tensor`. MATCHES.
* **Ward identity (772).** `StressTensor.lean` 83-87:

```lean
  translation (s : Option T.Character) {n d : ℕ} (x : Points (n + 1))
      (hx : x ∈ WilsonFamily.separated (n + 1)) (v : T.Field d) (q : Fin n → T.Tag)
      (χ : Spacetime → ℝ) (window : Ward.Window x χ) (b : Axis) :
    T.translationFlux s x v q χ b =
      Ward.firstDerivative b (T.correlation s (Fin.cons ⟨d, v⟩ q)) x
```

  All phases and S, all n, all distinct x, all labels, all smooth compact windows (`Window` 30-32 is the same definition as in October), all b. The right side is literally the partial derivative. MATCHES. The commutator form in the Wightman theory of each phase is `ContinuedStress.implements` (`VacuumReconstruction.lean` 65-87).
* **Each phase is nontrivial.** `faithful`, for every i: a nonzero label has a nonzero field in phase i. It is the public form of October's `Realizes.faithful` (1.2), and nontriviality follows from it as explained there, without `retains`. MATCHES.

### 5.3 H3 in November: not in the public statement

I searched `YangMills/*.lean`, `YangMills/PerturbativeMatching`, `YangMills/PhysicalOPE` and the two challenge files for slab, chessboard, root norm, reflection positivity, semigroup, transfer operator, operator norm and energy bound. There is no operator bound of any kind. The closest statement is `VacuumReconstruction.lean` 119-124:

```lean
  sliceGrowth (n : ℕ) (v : Fin n → T.labels.carrier) :
    ∃ m : ℕ, ∃ K : ℝ, 0 ≤ K ∧ ∀ (height : Fin n → ℝ) (gap : ℝ),
      gap ∈ Ioc 0 1 → (∀ a b : Fin n, a < b → gap ≤ height b - height a) →
      ∀ x : Points n,
        ‖wave n (Hierarchy.complexShift 1 height x) (Hierarchy.spatialPoints x) v‖ ≤
          K * gap⁻¹ ^ m
```

In words: in each phase, for each n and each list of labels, the VACUUM n-point function is bounded by a power of the inverse gap. The power m and the constant K may depend on the phase, on n and on the labels. This is weaker than (1254) in three ways: it is about vacuum expectation values and not about an operator norm, its power is not specified, and its constants are not common to the phases. In the power argument (T 22066-22071) one needs C_W B^{2n} for all n with B independent of n. No public statement controls the growth in n: the OPE, the fusion trees, `mixed` and `phaseAgreement` all fix the number of insertions first and let the threshold in r depend on it. The lattice statement `FixedPointReturns.fixedPeriod` (`FiniteVolume.lean` 37-42) also fixes the number of insertions, and the period.

So (1254), (1255), (1256) and even the weak bound (858) are **NOT FOUND** in the public statement, and I know no derivation of them from it.

**Inputs of (1256) that ARE public in November.** The short-distance half of T's proof of (1256) has public counterparts, partly stronger than what T proves by hand:

* T (906) and (913), convergence of all products of transported fields of all caps to the free ones with all derivatives: `mixed` with unmarked slots (`ShortDistance.lean` 104-108), for all real r → 0 and uniformly in the phase. T has to pass from subsequences to all r by hand (CXXXIV.3).
* T (909), first limit, U_r^{-1}(r⁴ J_ab) → J^M_ab: `MaxwellLimit.stress` (101-103).
* T (911), the powers of U_r and of its inverse: `FrameBounds` (72-78): forward r^{e−δ} on rows that vanish below degree e, inverse r^{−d−δ}.
* The two-scale remainder, third line of (917). For spectators at a fixed distance it is the public OPE (`CorrelationHierarchy.lean` 84-88). For a cluster of size r next to one field w of cap l at distance s = r^α, 0 < α < 1, it follows from `PowerTreeExpansion` (`PhysicalOPE/PowerTrees.lean` 59-82). Take the tree with one inner vertex: the n cluster fields (total weight W) hang on the inner vertex with scale r, the field w hangs on the root with scale s; both centers are at o; no further spectators; a point mass as measure. (i) `spectators` through output degree h gives ⟨X w⟩ = Σ_{j ≤ h} (flat coefficient)·(one-point value) + O(s^{h+1-W-l-ε} (r/s)^{-W-ε}). (ii) `coefficients` replaces each flat coefficient by the nested one, with error s^{j-W-l-ε} (r/s)^{-W-ε} (r/s)^{D+1}, D = truncation at the inner vertex. (iii) By the definition of `iterated` (`PhysicalOPE/Tree.lean` 60-64) the nested sum is the outer expansion of Σ_{i ≤ D} (coefficient of X)·⟨(field of channel i) w⟩, up to O(r^{i-W-ε} s^{h+1-i-l-ε}) for each i, by the public OPE for two points. One-point values are bounded uniformly in the phase (compact character space, `characterContinuity`). For fixed α > 0 choose h so large that α(h+1) exceeds (D+1)(1-α); then the error of (ii) with j = 0 dominates and the total is r^{-W} s^{-l} (r/s)^{D+1} r^{-ε'}. These are exactly the exponents that T reads from `all_rate`. The bounds hold for all positions and all phases at once, since the quantifiers over them stand after `∀ᶠ r`. MATCHES AFTER A SMALL ARGUMENT.

What is missing is the other half: the cell bound of the difference (1257) and the column of 2n copies.

**In the tree the whole chain is there, unchanged.** `YM/Extraction/Center.lean` 38-40 is the same definition of `Wcmain`, character by character. The November public proof uses the same run: `Solution.lean` 32 `let R := YM.Independent.fundedRun nativeSimple one`, 34 `YM.R2IGoals.fromFunded`, 42-43 `broad.refine order` returns `F, X, L, Q, ...`, 57 `hierarchy F Q`. And `YangMills/WilsonProof/Hierarchy.lean` 13-29 sets

```lean
  Character := F.α.space.X
  correlation s v x := S.useAt (spectator F s) x v
  stress := F.sector.energy
```

So the phases and the stress tensor of the public theorem are those of a `Final` F, which carries `F.room.copies : CellHyp C f`, and `L` is an Almanac for it. T's proofs of (1254) and (1256) therefore apply word for word to a hierarchy built in this way. This is not a consequence of the public statement, which only says that some hierarchy exists. The right thing to cite is the structure `Broad` from which the public proof builds it, see section 6 (2)(ii).

### 5.4 H4 in November: in the public statement, and stronger than October's export

* **The shear pair and all products of stresses, first arrow of (813), first line of (814).** `ShortDistance.lean` 104-108, with 82-95:

```lean
  mixed (n j : ℕ) (fields : Fin n → Σ d, B.sector d) (marked : Fin n → Bool)
      (components : Fin n → Axis × Axis) (K : Set (Points n)) (compact : IsCompact K)
      (separated : K ⊆ YangMills.separated n) (ε : ℝ) (positive : 0 < ε) :
    ∀ᶠ r : ℝ in 𝓝[>] 0, ∀ s : Option T.Character,
      MixedMomentBound B T r (S.frame r) j fields marked components K ε s
```

  In words: fix the number n of insertions, the order j of derivatives, the components, a compact set K of distinct configurations and ε. Then there is r₀ such that for ALL real 0 < r < r₀ and ALL phases (and S), the j-th derivative in x of the correlation of the fields r⁴ J_ab at the points r x differs from that of the free Maxwell Wick moment by at most ε on K. (Unmarked slots carry other fields in the frame at r.) With all slots marked this is the first arrow of (813). With n = 2, j = 0 it is r⁸ Z(r) → 8q/π⁴, uniformly in the phase; the number follows from the Wick rule, and the sign of the free tensor is that of T (812) (`FreeFields.lean` 91-95 has the same minus sign). MATCHES.
  The Lean proof (`Solution/AllRadiiMaxwell.lean`, `Solution/AllRadiiBridge.lean`) starts from `trace.stress`, `Foundation` and `Final`, the same October inputs as T CXX.2. So T's hand step from `Trace.Target.Result` to the first arrow of (813) is now machine checked.
* **The trace pair, second line of (814).** `CorrelationHierarchy.lean` 195-196: `shortDistance : Tendsto (fun r => (r^8 * (Real.log r⁻¹)^2) • T.traceTwo r) (𝓝[>] 0) (𝓝 (3 * finrank g.lieAlgebra / π^4))`, for the selected phase. For the other phases `FieldMeasurements.lean` 19-22:

```lean
def PhaseBound : Prop :=
  ∀ (n : ℕ) (a : Fin n → T.Tag) (K : Set (Points n)), IsCompact K → K ⊆ separated n →
    ∀ δ : ℝ, 0 < δ → ∀ᶠ r : ℝ in 𝓝[>] 0, ∀ x ∈ K, ∀ s t : Option T.Character,
      ‖r ^ (∑ i, (a i).1) • (T.correlation s a (r • x) - T.correlation t a (r • x))‖ ≤ 2 * r ^ (1-δ)
```

  For two trace fields the left weight is r⁸, so the difference of two phases, times log², tends to 0. A different mean of the trace in another phase changes the pair by a constant, which r⁸ log² kills. MATCHES AFTER A SMALL ARGUMENT.
* **T (811).** The exponent 1−δ in `PhaseBound` is weaker than T's 4−ε, but enough for (814). The exponent 4−ε itself is a Lean statement in the second public theorem, `PerturbativeMatching/Correlations.lean` 56-64 `phaseAgreement`: for every γ with 0 < γ < 4, eventually in r, for all pairs of phases, all labels in the measured frame and each derivative order, the difference is ≤ r^γ ∏ norms. `MatchedRun.realizes` says that the same run also satisfies the existence theorem. MATCHES.
* **T (1597).** From the trace pair in every phase, as in 3.4. MATCHES AFTER A SMALL ARGUMENT. (The spectral statement `HighEnergy` is in the tree, not in the public statement.)
* The second arrow of (813) for products with trace slots, r⁴ log(1/r) Θ_J → −𝒫, is not literally public. H4 needs only the pair.

### 5.5 H5 in November

* The limits (814) are common to all phases: in `mixed` and `PhaseBound` the quantifier `∀ s` stands after `∀ᶠ r`. MATCHES.
* The common constant in (1254) or (858) is not public. NOT FOUND in the statement; in the tree `Almanac.priced` and `Almanac.copy` (`YM/EveryPhase/Pack.lean` 196-206, byte-identical to October).
* So the gap test (1698) cannot be run from the public statement alone: (858) with a common constant and the continuity of two-letter slabs through time ties (CXXXVIII.1) are missing there. H1 and (814) are there.

### 5.6 Comparison of the two trees

I compared the whole October tree `YM/` with the November files of the same names (script `refH_compare.py`; comments are removed before the code is compared). Of 9,457 October files:

* 8,130 are byte-identical, among them `EveryPhase/Pack`, `OS/Train`, `OPE/Eye/Fast`, `OPE/Log/Fees`, `MergeProof/Gardens`, `SharpGram/Assembly/SameFactory`, `UVExtension/Harvest/Barn`, `Independent/Core` and `Independent/ConstructionRun`;
* 1,234 have the same code and differ in comments, `#print axioms` lines or heartbeat numbers, among them `Extraction/Center`, `Cells/Packing`, `Phase/Mixture`, `Spec/Closed`, `Euclid/Stress`, `TraceExtension/Endpoint` and `R2I/Campaign/Accepted`;
* 22 differ only in `import` lines (one of them is `Cells/Corrected`);
* 62 have different code. I looked at 18 of these, all those near the H3 chain included: renamed or moved helper lemmas, `#check` lines, changed paths;
* 9 have no namesake, among them `Nonperturbative/Headlines.lean` and `Nonperturbative/Continuum.lean`, which `Comparators/Existence/Solution.lean` replaces.

None of the 62 and none of the 9 is a file that sections 1 to 4 cite for a hypothesis (checked mechanically over all Lean files named in this report, script `refH_cited.py`). So every tree-level verdict of sections 1 to 4 holds for November too. The one file cited in this report that November lacks is the endpoint `Nonperturbative/Continuum.lean`, which serves only as a citation, in 2.9 and 6 (2)(i).

## 6. Summary

### (1) Table: one row per atomic claim

How to read it. Lean paths are under `YM/` of the October release. "Exported" says whether the fact can be read from the statement of `YangMills.constructed` (level B in section 0), or is a general lemma that applies to the data it returns: "yes". "No" means that it is proved in the release for the same family but is not part of that statement. No row rests on an open hypothesis: every Lean fact listed is a theorem for the constructed family, with "G simple" and "b > 0" as the only hypotheses. SMALL ARGUMENT means MATCHES AFTER A SMALL ARGUMENT; the argument is in the section given in brackets. The last column is about the PUBLIC STATEMENT of November (paths under `YangMills/`). In November's internal tree every October verdict holds unchanged (5.6).

| # | Claim used in T | Lean location, October | Exported | Verdict October | Verdict November, public statement |
|---|---|---|---|---|---|
| 1 | H1 normalization, unit, permutations | `Euclid/Table.lean` 71-78, for every phase by `Phase/Mixture.lean` 136-148 `states i` | yes | MATCHES | MATCHES, `VacuumReconstruction.lean` 25-31, `CorrelationHierarchy.lean` 126-128 |
| 2 | H1 reality, translation invariance | `Euclid/Table.lean` 80-86 | yes | MATCHES | SMALL ARGUMENT, `VacuumReconstruction.lean` 96-103, 115-118 (5.2) |
| 3 | H1 full O(4) covariance | `Euclid/Stress.lean` 46-48 `Oriented`, by `sym i` | yes | MATCHES | MATCHES, `StressTensor.lean` 71-74 |
| 4 | H1 reflection positivity, all planes | `Euclid/Words.lean` 123-124 `RP`; all planes, every phase: `EveryPhase/Extension.lean` 85-88 | yes | MATCHES | SMALL ARGUMENT from the Wightman theory of each phase (5.2) |
| 5 | H1 bounds on separated points | `Euclid/Table.lean` 88-99 `Capped` | yes | MATCHES | SMALL ARGUMENT, `VacuumReconstruction.lean` 119-124 (5.2) |
| 6 | H1 exactly one vacuum in EACH phase | `Nonperturbative/HeadlineSpec.lean` 70-71 `unique`, 79 `characters (i)`; directly in the Euclidean chamber: `EveryPhase/Extension.lean` 54 `euclid (i)` | yes | MATCHES | MATCHES, `Wightman.lean` 234-236 |
| 7 | H1 energy spectral measures, (774) | `EveryPhase/Projection.lean` 97-100 `bHeat_pair`, `EveryPhase/Pack.lean` 117-132 | yes | MATCHES | SMALL ARGUMENT (5.2) |
| 8 | H1 momentum in the forward cone | `Nonperturbative/HeadlineSpec.lean` 68-69 | yes | MATCHES | MATCHES, `Wightman.lean` 229-233 |
| 9 | H1 locality | `Nonperturbative/HeadlineSpec.lean` 63-65 `localFields` | yes | MATCHES | MATCHES, `Wightman.lean` 268-269 |
| 10 | H1 J exists, symmetric, real, conserved | `Euclid/Stress.lean` 57-62 `Conserved`, by `Spec/Closed.lean` 41 | yes | MATCHES | MATCHES, `StressTensor.lean` 78-79; reality `VacuumReconstruction.lean` 102-103 |
| 11 | H1 J is a tensor under O(4) | `Euclid/Stress.lean` 64-66 `Tensorial` | yes | MATCHES | MATCHES, `StressTensor.lean` 80-82 |
| 12 | H1 the same J in all phases | `Phase/Mixture.lean` 136-148 `retains`, `flux` | yes | MATCHES | MATCHES, `CorrelationHierarchy.lean` 48 |
| 13 | H1 Ward identity (772), all smooth compact windows | `Euclid/Stress.lean` 72-73, 79-94 `translation` | yes | MATCHES | MATCHES, `StressTensor.lean` 83-87 |
| 14 | H1 each phase is nontrivial | `Nonperturbative/HeadlineSpec.lean` 92-95 with `retains`, or with `faithful` (`Fields/System.lean` 131) | yes | SMALL ARGUMENT, T's own or a shorter one (1.2) | MATCHES, `VacuumReconstruction.lean` 95 `faithful` |
| 15 | H2 null energy operators | none | - | NOT FOUND; hand work of T, not examined here | NOT FOUND |
| 16 | H3 cell bound, constant independent of m, N, p | `Extraction/Center.lean` 38-40 `Wcmain`; `Cells/Packing.lean` 68-79 `CellHyp`; proved by `MergeProof/Gardens.lean` 19 | yes, field `F.room.copies` | MATCHES | NOT FOUND |
| 17 | H3 chessboard inequality | `Cells/Certificate.lean` 14-24 | yes | MATCHES | NOT FOUND |
| 18 | H3 B_m = 1 + C a_m^(-d-δ) | `OPE/Eye/Fast.lean` 22-31 | yes | MATCHES | NOT FOUND |
| 19 | H3 odd tile width, even number of tiles | `Lattice/Scale.lean` 92, 76; `Cells/Tiling.lean` 19-25 | yes | MATCHES | NOT FOUND |
| 20 | H3 power argument for a long column | `OS/Train.lean` 70-71, 116-117 `producer` | yes | MATCHES | NOT FOUND |
| 21 | H3 choice of level, t/a_m = t^(-o(1)) | `RG/History.lean` 98 `Gentle` (T cites `OPE/Log/Plans.lean` 15-18, not exported, not needed) | yes | MATCHES | NOT FOUND |
| 22 | H3 operator bound (1254), T 22048 | no Lean statement | - | SMALL ARGUMENT: T 22056-22073, checked line by line (2.4) | NOT FOUND |
| 23 | H3 energy blocks (1255), T 22076 | no Lean statement | - | SMALL ARGUMENT from row 22 (2.4) | NOT FOUND |
| 24 | H3 ρ([0,v²]) ≤ C v² for v ≥ 1 | no Lean statement | - | SMALL ARGUMENT from row 33 (2.8) | SMALL ARGUMENT from `mixed` |
| 25 | H3 input of (1256): cell bound (1257) of a difference | `OPE/Log/Fees.lean` 53-58, 66-69; `OPE/Log/PricePlot.lean` 23-46 | no (`LogPackage`); compiled, not in the kernel replay | MATCHES | NOT FOUND |
| 26 | H3 input of (1256): frames at all caps, (906) | `TraceExtension/Atlas/Global.lean` 16-21; `Next/UV_STRESS/Focus.lean` 208-212 | no (`Bliss`) | MATCHES | MATCHES, stronger: `ShortDistance.lean` 72-78, 98-108 |
| 27 | H3 input of (1256): two-scale rate (917) | `OPE/Orbits/Separated.lean` 27; `OPE/Exchange/Arrangement.lean` 68 | yes (`Core.services`) | MATCHES | SMALL ARGUMENT, `PhysicalOPE/PowerTrees.lean` 59-82 with a two-vertex tree (5.3) |
| 28 | H3 expansion between heat buffers (1256), T 22088 | no Lean statement | - | LONG hand argument from rows 22, 25-27; I found no gap but did not re-prove all of it (2.9) | NOT FOUND |
| 29 | H4 OPE, uniform in the phase | `Nonperturbative/HeadlineSpec.lean` 24-38 | yes | MATCHES | MATCHES, `CorrelationHierarchy.lean` 80-88 |
| 30 | H4 difference of two phases (811) | row 29 with D = 5 | yes | SMALL ARGUMENT (3.2) | MATCHES, `PerturbativeMatching/Correlations.lean` 56-64; weaker power in `FieldMeasurements.lean` 19-22 |
| 31 | H4 trace pair, second line of (814), in every phase | `Nonperturbative/HeadlineSpec.lean` 92-95 (selected phase) with row 30 | yes | SMALL ARGUMENT (3.3) | SMALL ARGUMENT, `CorrelationHierarchy.lean` 195-196 (5.4) |
| 32 | H4 trace better than canonical (1597) | row 31; for the selected phase directly `TraceExtension/Endpoint.lean` 67-82 `HighEnergy` | yes | SMALL ARGUMENT (3.4) | SMALL ARGUMENT from row 31 |
| 33 | H4 all products of stresses (813), shear pair, first line of (814) | `TraceExtension/Endpoint.lean` 99-107 `stress`, 37-64 `FieldComparison` | NO | from the release: SMALL ARGUMENT; from `constructed` alone: WEAKER THAN USED (3.3) | MATCHES, `ShortDistance.lean` 104-108 `mixed` |
| 34 | H5 constant of (1254) common to all phases | `EveryPhase/Pack.lean` 95-97, 196-199 `priced` | yes | MATCHES, given row 22 | NOT FOUND |
| 35 | H5 constant of the weak bound (858) common | `EveryPhase/Pack.lean` 202-206 `copy` | yes | MATCHES | NOT FOUND |
| 36 | H5 limits (814) common to all phases | rows 30, 31, 33: threshold in r before the phase | as rows 31, 33 | SMALL ARGUMENT | MATCHES, `∀ s` after `∀ᶠ r` in `mixed` |
| 37 | H5 two-letter slabs through time ties (input of (1698)) | `OS/Slabs.lean` 155-156 `regular`, for all phases `EveryPhase/Pack.lean` 134-155 | yes | MATCHES | NOT FOUND |
| 38 | H5 all inputs of the gap test (1698) | rows 1-14, 31, 33, 35, 37 | all but row 33 | SMALL ARGUMENT for each input; T's proof of (1698) itself is hand work and not examined here | not all available: rows 35 and 37 are missing |

### (2) The first place where the hand argument uses more than the Lean statement gives

**(1254), the point you asked about most.** No gap. The constant of the cell bound is chosen before the level m, before the cutoff, the period, the site and the label; the phase does not occur in it. The number of tiles is even by construction (`side_four`). The period only has to be large compared with the fixed experiment, and the order of limits allows that (mesh to zero at a fixed period, then period to infinity). The physical stress tensor of every phase is covered, because it has a fixed cutoff representative which is the same in all phases. The step from the unselected table to the phases is a Lean lemma (`Almanac.priced`), so the constant is automatically common.

**Measured against the whole October release:** I found no place where T uses more than what is proved there.

**Measured against the statement of `YangMills.constructed`:** the first place, among the passages that feed H1 to H5, is **T 15076 and 15091-15107**, the proof of (813) and of the first line of (814), r⁸ Z(r) → 8q/π⁴ (row 33). T uses `Trace.Target.Result.stress`: all products, all derivatives, all real r → 0. The exported theorem gives the shear pair only along one sequence of scales (`Pert.FirstExtension`), and for all real r only the trace pair. A sequence alone does not suffice: Z is decreasing, so a bound along r_k extends to all small r if the ratios r_k/r_{k+1} stay bounded, but the exported `Climb.Scaling` (`YM/Climb/Cells.lean` 24-31) only says that r_k is positive, strictly decreasing and tends to 0.
*Repair:* the mathematics needs none, only the citation. `Broad.trace` (`YM/R2I/Campaign/Accepted.lean` 135) proves `Result` for every `Final` on the same family, as T says at 15076. The one difficulty is that `constructed` hides the family ("there is a C"). There are two clean ways around it, and neither needs opening a proof.

* (i) Cite `YM.Nonperturbative.continuum_with_position_tests` (`YM/Nonperturbative/Continuum.lean` 28-39) instead of `constructed`. It is one of the replayed endpoints, it has the same content for H1 to H5, and its statement NAMES the family: `let R := fundedRun hG hb`, then `F : Final R.family (p.refine q) S`. So `Broad.trace` and `Broad.logBudget`, which hold for `R.family`, apply to the F that it returns. (T 15076 cites these lines, but advises to keep an argument from inside the proof; that is not necessary.) This route exists in October only: November has no file of this name.
* (ii) Cite the structure `Broad` itself, that is `R2IGoals.fromFunded` (`Accepted.lean` 150-167) for the run of `constructionRun` (`YM/Independent/ConstructionRun.lean` 14-28). This single statement contains every Lean input of H1, H3, H4 and H5: `trace` and `logBudget` for the family, and, in the field `refine`, for every extraction order an F with its Almanac L, `EveryPhase.Completed F L` (from which `Core` gives the Wightman axioms of each phase), `Trace.Target.Result F h`, the OPE data and `Mantle`. **It is the best citation, because it is the same in both releases** (November: `YM/R2I/Campaign/Accepted.lean` 114-152, same code), and November's public proof is built from exactly this statement (`Comparators/Existence/Solution.lean` 32-43).

The second place is (1256), T 22094-22130 (rows 25, 26): `LogPackage` and `Bliss` are not exported. The same two citations repair it (`Broad.logBudget`, `Broad.trace`, and `Broad.refine` for `Mantle`). One reservation: the lemmas for (1257) are compiled but were not in the kernel replay (section 0).

**Measured against the public theorem `YangMills.jointExistence` of October** (the statement that is compared with the reference file `Challenge.lean`; the type match and the replay are recorded in `verification/joint-check.log`, and the README says that the standalone Comparator was not run): already the first use fails, T 14425-14433. That statement contains no stress tensor, no Ward identity and no Wightman axioms for phases other than the selected one. T does not claim to use it.

### (3) November in short

* **H1: yes, in the public statement,** for every phase, including one vacuum per phase, the same stress tensor for all phases, tensor law and Ward identity. Reflection positivity, reality and (774) follow by standard arguments.
* **H4: yes, in the public statement,** and better than October's export: the shear limit holds for all real r → 0, all products and derivatives, uniformly in all phases.
* **H5: half.** The limits (814) are common to all phases. The common constant of the operator bounds is not public.
* **H3: no.** The public statement contains no operator bound at all. Only the short-distance half of the input of (1256) is there: frames, their powers, and the two-scale remainder (5.3). The nearest item, `sliceGrowth`, bounds vacuum correlations with constants that depend on the phase and on the number of points.
* **First place where T uses more than the public statement:** T 22052, the cell bound. For the gap test (1698) alone, where (1254) is not needed (T 29634): the weak bound (858), T 15791-15802.
* **Repair:** cite `Broad` as in (2)(ii) and work with the F that `Broad.refine` returns. The public proof builds its hierarchy from such an F (`Comparators/Existence/Solution.lean` 32-57), F carries `F.room.copies : CellHyp`, and the Lean files of the H3 chain have the same code as in October. If one wants to use only the PUBLIC statement, it would need one more field in `ContinuumLimit`, for example the statement of `Almanac.copy` for the weak bound and of `Wcmain` for the sharp one.
* The two exports are complementary: October's `constructed` returns F with the cell bound but not the shear limit; November's public theorem gives the shear limit but not the cell bound.

### (4) What I could not decide

1. **Compilation.** I built and replayed nothing. For October I rely on the logs in `verification/`. Their kernel replay covers the declarations reached by the 17 endpoints (100,168 of about 250,000). The cell bound, the inputs of (1254), `Trace.Target.Result`, `Bliss` and `LogPackage` are among them. The lemmas behind (1257) are not; they are compiled only. November has no logs in its folder; I only know that the text contains no `sorry` outside the two reference statements and no `axiom` declaration.
2. **The proofs behind the cell bound.** I followed who supplies `Wcmain` down to `gardena` and checked there that the constant does not depend on the level. I did not read the renormalization-group files below it. Their correctness rests on the kernel check.
3. **T's hand proofs around (1256).** CXXXIV to CXXXVI, (917)-(921) and CLXXXIV: I read them and checked the parts named in 2.9, but did not re-prove them completely.
4. **H2** (null energy operators): no Lean counterpart, not examined.
5. **T's proofs of the gap test (1698), of (2397) and of (2400):** I only checked their Lean inputs.
6. **Section 2.7**, my route to (1254) without a transfer operator, is a sketch.
7. **Different limit tables.** By `Wcmain` the cell constant is the same for all volume sequences. Whether the short-distance thresholds are the same for two different limit tables S is not stated in Lean. T does not need it.
8. **A derivation of (858) from November's public statement by some other route:** I know none, and I cannot exclude one.
