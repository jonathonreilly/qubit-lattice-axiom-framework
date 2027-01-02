<!-- Saved by the team lead from the checker's final reply. The harness refused the checker's own final write of this file. The RESULT line is verbatim. The rest is the checker's reply, arranged into sections by the lead. The lead made no change of content, verdict or scope, but some sentences are reworded, so the rest is not verbatim. The checker's working notes are in NOTES.md. -->

Provenance: Claude Opus 5.5 (claude-opus-5-5). The reasoning effort is inherited from the launching session and is not visible to me; the lead launched at xhigh. Read ~/ym4d-lead/clone at ce1183ac1288df41f34997ee57734c8ed0b19133. SA release at 3932084a9b82fc79466b4a2faad9ec032b637445 (clean tree). SA outline sha256 d7f77d4d…, the same as the run's. FINISH row 2356: cross-provider check of row 2355 (author gpt-6.2-astra, max). Not an audit.

RESULT: All eight PROVED/CHECKED claims of row 2355 hold; two hold only with narrower scope: the Wilson corollary (4) is proved at the (M, delta) of a re-run extraction, not at the seed consumer's (M, delta), and the Lean receipt checked closed-form arithmetic, not the shape reduction (now kernel-checked by me from 2x2 minors at the tested points). Tetrahedral values 0 and 2/3 and the line/circle agreement were confirmed by an independent exact method; both Lean receipts replayed identically. Routes: 1 survives (off path), 2 wounded (no two-scale estimate; SA test tuples have aspect ratio at most 10), 3 blocked-equivalent as a proof and unable to refute E(r) as a falsifier. No route attacks the infrared wall; the first unproved step on the wall is SeedSA (E(r)), unchanged.

## Claims of SUMMARY.md

1. The two free models agree at distinct points on one line or circle. **HOLDS.**
2. The tetrahedral values are 0 and 2/3. **HOLDS.** Recomputed by an independent method; the kernel checked the traces.
3. The distinction survives a small probe width. **HOLDS.** |J_F| ≤ 0.091 < 1/8 and J_s ≥ 0.625 > 1/2.
4. The Wilson corollary (4). **HOLDS WITH NARROWER SCOPE.** It is proved only at the (M, δ) obtained by re-running the release's private extraction with the extra condition AdditiveAt ∧ NoEscapingAtTables. It is not shown at the seed consumer's (M, δ). The limit is the smeared J_F of the chosen bump profile (|J_F| ≤ 0.091), not 0.
5. "CHECKED, Lean" for the shape calculation and the table combination. **HOLDS WITH NARROWER SCOPE.** The kernel checked arithmetic of the author's own closed form, not the reduction from the six-component kernel. It also checked the table combination and a least-root selection, but not that witnesses exist at that selection.
6. The free curvature that passes the test violates the proposed mass log(4/3) at depth 16. **HOLDS.**
7. Line data plus the two-point law do not identify the parent fields. **HOLDS.**
8. Equation (2) characterizes convergence, and (3) suffices. **HOLDS.** This is the elementary Cauchy criterion for unit vectors.

## Routes

- **Route 1, the tetrahedral discriminator.** Survives; off path. It passed this independent reading, with the narrower scope of claim 4. If it works, it adds one short-distance field-content fact on one SA family. The seed and the gap are unchanged.
- **Route 2, the two-scale angular pair.** Wounded; off path. It needs a two-scale estimate that SA does not supply: SA's separated test tuples have all points within 10 times their separation. Normalization and the Ward identification are also open. It is not dead: no model satisfies its hypothesis and fails its conclusion.
- **Route 3, the fixed time lag.** As a proof it is blocked-equivalent, because a common contraction bound on a dense domain is equivalent to the gap. As a falsifier it is off path. No Wilson values exist at finite physical separation, and a violation could refute only a specified rate, never the existential E(r).

## Test answers

**1. Tetrahedral values by another method.**

My exact computation (GUIDE grade):
- I built the curvature kernel from the Hessian of G (outline lines 1470–1476 and 1499–1503), with no Λ²R and no quaternions.
- I enumerated every Wick matching by brute force, with no pairing inside one vertex, and took cumulants from moments.
- Results: curvature κ4 = 0; signed-squares κ4 = 27/8388608; both pair cumulants 9/4096. Hence J = 0 and J = 2/3.
- I got the same values in a three-plane that contains the time axis, and after a generic rational similarity plus a shift.
- A generic quadruple gives different values in the two models.

My kernel check, in Lean 4.36.0 with `decide` (file `Exterior2356.lean`):
- Λ² is defined by 2×2 minors, as in the release.
- All three tetrahedral four-cycle traces are 0, in two embeddings.
- The author's closed form 2N(4P²−N) equals the trace from the definition at the tetrahedron and at three generic quadruples.
- `#print axioms` is `[propext]` for all six theorems.

**2. Line and circle agreement.**
- I re-derived the proof. Odd cycles vanish: for the curvature by Hodge anticommutation, and for the scalars because the signs cancel.
- An even product of reflections whose normals lie in one plane is a rotation by twice the alternating sum of the normal angles. For chords of one circle that sum is 0 mod π; on a line it is trivially 0.
- Exact check: the moments for n = 2 to 6 agree on a line, on a circle in a coordinate plane, and on a tilted circle.
- The scope is the one the run states: exact distinct positions only.

**3. The Wilson corollary (4).** Every cited SA source line says what the run says.
- **Order of limits: correct.** S is the limit of the raw torus Ursell functions, with no field renormalization (Stage0 lines 314–318). So the bounds hold at a fixed edge d first, and only then does d go to 0.
- **Common table: correct.** One coefficient `al k` and one coupling `x_k` serve both pairs and the quadruple. The tetrahedron at scale d/2 is an IsSeparatedTestTuple. The window holds because 1/100 < 1/95 < 1/90.
- **Existential selection: correct, as a written proof only.** The private theorem uses the full root data at the same M (FixedObservableContinuum.lean lines 100 and 108–110). It drops that data only from its exported statement. Any witness on (L, M, g0) lies on those runs. This link is not kernel-checked: `calibrated_roots` in WilsonWindow.lean is a separate call and yields no witnesses.
- **Strict positivity of the pair denominator: correct.** NoEscapingLevel bounds the terminal coupling P_K by some P_*(g0). The step bound and the linear descent then give x_k ≤ P_* + 2Bs. The pair lower bound is uniform in the cutoff, so the limit pair is positive.

**4. The Lean receipts.** I replayed both files in r2356. They are byte-identical to the lane's copies, and the logs match the run's.
- FreeControls.lean (Lean 4.36.0, 5 s): the kernel checked only the arithmetic of the author's closed forms.
- WilsonWindow.lean (Lean 4.33.1, 129 s, peak 6.64 GB, prebuilt release files not rebuilt): the kernel checked the table combination, a least-root selection, a definitional `rfl` and an elementary inequality.
- Not checked by the kernel: (4); (5); the geometry and the window membership; the witnesses at the selected (M, δ); the passage to the limit.

**5. Bearing on the wall.** No route attacks E(r)/SeedSA or the infrared gap.
- Route 1 works only in the weak-coupling window and then takes d → 0. It changes only the short-distance identification on one family.
- Route 2 concerns which states the scalar can reach. A gap proved on the scalar completion would already cover the vector it finds.
- Route 3, as a proof, is equivalent to the gap on its own domain. It is not equivalent to SeedSA or to a listed restatement (the fold form or the electric/neutral split).
- Route 3, as a falsifier, can refute only SeedSA(r) for the finitely many r with gapRate(2^15 r) ≥ m. Since gapRate(ℓ) = (2/ℓ)·log(2^18/5041) (Stage0 line 243) tends to 0, it can never refute the existential E(r).

**6. Rule fit.**
- 12(e), GUIDE first: met.
- 12(a) and 12(g): no obstruction was acted on, and nothing was steered.
- 13(a) and 13(c): no inequality is named at a coupling in the band, so nothing here counts on the yardstick line. The run reports the endpoints unchanged.
- 13(d) and "Equivalent is not progress": compliant. The run itself labels route 3 blocked-equivalent.
- 13(e): breached in wording; see defect 2.
- 13(g): the route dispositions carry no K1–K4 labels. That is the lead's job.

## Defects that break something

1. **The scope of (4) against the seed's family.** The seed consumer `su2_fixed_observable_gap_of_seed` makes its own existential choice of (M, δ), and nothing on file puts (4) and the seed on one M. So three things are unproved as worded: EXERCISE.md line 368 ("the selected Wilson scalar can be placed on one side of the test"), line 405 ("the selected Wilson field"), and any statement that combines (4) with the conditional gap. Possible repair, not attempted: carry the extra condition through the consumer chain's own extraction (Offset.su2_fixed_observable_gap_of_infinite_passing).
2. **Kernel-scope wording (FINISH 13(e)).** These lines say more than the kernel checked: SUMMARY.md line 11 ("the kernel verified the finite shape calculation"), EXERCISE.md line 286 ("certifies the two finite values") and line 373 ("the plane contractions"). The values themselves are right, and Exterior2356.lean now checks them in the kernel from the definition.

No defect found breaks a mathematical claim of row 2355. Nothing was committed, pushed or posted. The only files written outside my scratch folder are the r2356 replay folder on the Mini.
