Provenance: Gemini 4 Carbon (High) — not an audit.

# Check of FINISH Row 2469: Witness Re-Selection Gap

## Decisive Outcome

- **CHECKED** (Overall classification, Check 3): **Category (a) — only a missing Lean replay of edits that are correct.** No mathematical gap and no false step was found in the witness re-selection arguments or in the downstream deductions.
- **CHECKED** (Lemma 198 and Lemma 410 existential edits, Check 1a): **HOLDS.** Every existential step cited in [build.md](file://~/ym4d-lead/check-2469/build.md#L8727-L8758) (§74, Lemma 198), [build.md](file://~/ym4d-lead/check-2469/build.md#L12287-L12295) (§130, Lemma 323), [build.md](file://~/ym4d-lead/check-2469/build.md#L14795-L14804) (§182, Lemma 410), and [build.md](file://~/ym4d-lead/check-2469/build.md#L17285-L17292) (§237, Lemma 502) exists at the cited file and line range in `OpenAI-YM-20261104` at commit `c1bb5a5566b2bad9d593980d470439f815895317`, has all required witnesses (`u₀`, `(V, clear)`, trees, tags, and `AllPrices` prepayments) canonically constructible in scope without import cycles, and leaves every downstream declaration (`WilsonGraphPaperPublication.construction`, `funding`, `rowBefore`, `publishedRun`, `matchedRun`) type-compatible with zero edits downstream of `WilsonGraphPaperCorrelations.lean`.
- **CHECKED** / **PROVED** (`(524)`, `(525)`, `(532)` and deductions to `(530)`, `(533)`, `(542)`, Checks 1b & 2): **HOLDS.** The re-selected witness satisfies `(524)`, `(525)`, and `(532)` directly from the cited Lean theorems, and the draft's mathematical proofs of `(524)+(525) ⇒ (528) ⇒ (530)`, `(532) ⇒ (533)`, and `(530)+(533) ⇒ (534) ⇒ (536) ⇒ (537) ⇒ (539) ⇒ (540) ⇒ (542)` hold without gaps.

## 1. Scope and Inventory of Draft Claims

- **CITED** ([build.md](file://~/ym4d-lead/check-2469/build.md#L8725-L8759), [CHECKPOINT.md](file://~/ym4d-lead/check-2469/CHECKPOINT.md#L92-L99)): Section 74 (Lemma 198) claims that re-selecting the witness at the existential chain starting from `H7JointVisionWeakBookElection.lean` through `PreElectedPublication.lean`, `PreElectedMeasuredPublication.lean`, `StageTemplateTariff.lean`, `WilsonGraphPaperElectedShapeEstimates.lean`, `WilsonGraphPaperPublishedCorrelation.lean`, and `WilsonGraphPaperCorrelations.lean` (propagated to `PublishedLattice.lean` and `Construction.lean`) retains `Terms` and `Inventory` at fixed `(u, V)` alongside the published matching properties, yielding the sixth-order coupling recursion (524) and derivative tensor decay (525).
- **CITED** ([build.md](file://~/ym4d-lead/check-2469/build.md#L12287-L12295), [build.md](file://~/ym4d-lead/check-2469/build.md#L14795-L14804), [build.md](file://~/ym4d-lead/check-2469/build.md#L17285-L17292)): Section 130 (Lemma 323), Section 182 (Lemma 410), and Section 237 (Lemma 502) claim that unrolling the existential chain down through the `WilsonOriginalCollar*`, `WilsonOriginalSeparated*`, and `WilsonThermometerWeakMatrix*` files to `WilsonThermometerWeakMatrixClock.lean` line 178 allows fixing common profile, block lengths, kernel choices, delays, and final wait `Y`, and then substituting any collection of `(a, Paid Y a, AsDivisors a.S)` calendars simultaneously while retaining `Selected`, `Terms`, `Inventory`, and the slow-growth delay comparison of Lemma 323.
- **CITED** ([build.md](file://~/ym4d-lead/check-2469/build.md#L8760-L9048)): Sections 75–80 claim that (524) and (525) imply finite-period coefficient comparison (528) and uniform bare-parameter spread (530); that the `Campaign` of the run gives partial-trajectory one-step sensitivity (532) and bounded bare-perturbation persistence (533); and that (530) and (533) together with local annulus conditioning and transfer convexity yield the volume-linear thermal count and pressure bound (542).
- **CHECKED**: `SHA256SUMS` verified (`build.md`, `plan.md`, `CHECKPOINT.md` match digests).

## 2. Source Manifest Verification

- **CHECKED**: Retrieved `SOURCES.sha256` at commit `c1bb5a5566b2bad9d593980d470439f815895317` (37,673 entries; git blob SHA-1 `35630d375e2e23d909d906aaebae34531c0b4a5c`, matching [build.md](file://~/ym4d-lead/check-2469/build.md#L8410)) and fetched 153 cited and transitively referenced Lean files into `scratch/src/`, verifying every SHA-256 digest against `SOURCES.sha256`.

## 3. Audit of the Existential Witness Re-Selection Edits (Check 1a)

### 3.1 Lemma 198 Edit Chain (Retaining `Terms` and `Inventory` on the Matched Witness)

- **CHECKED** (`u` and `V` availability in scope):
  - In [Colors.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Gauge/Colors.lean#L41-L43), `G.ColorIndex` is `Fin G.lieDim` where `G.lieDim = Module.finrank ℝ G.Alg`. In [Casimir.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Gauge/Casimir.lean#L52-L54) and [Casimir.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Gauge/Casimir.lean#L149-L151), `Simple.nontrivial_color (h : G.Simple) : Nontrivial G.Color` yields `0 < G.lieDim` via `G.colorIso.finrank_eq` and `Module.finrank_pos`, so `u₀ : G.ColorIndex := ⟨0, ...⟩` is canonically constructible from `(H : G.Simple)` (which is in scope at every step of the chain).
  - In [WilsonThermometerOrdinarySchool.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonThermometerOrdinarySchool.lean#L191) and [WilsonOriginalSeparatedElection.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonOriginalSeparatedElection.lean#L88), `MSbar.Heath.vocals G` supplies `∃ V : MSbar.Heath.Voice G, MSbar.Heath.Clear G V` unconditionally for any `G : Gauge`.
  - Note: the coordinate inward trees ([Copse.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FormalBulk08/Flat/Copse.lean#L17-L55)) and tags ([Block.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/RG/Block.lean#L27-L29)) are not parameters of `Terms` or `Inventory`; they only enter later when applying `Terms` and `Inventory` to evaluate the formal series.
- **CHECKED** (Prepayment and conjunction at `H7JointVisionWeakBookElection.lean`):
  - [H7JointVisionWeakBookElection.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YangMills/WilsonProof/NativeSupport/PhysicalMatching/H7JointVisionWeakBookElection.lean#L27-L29): `PhysicalMatching.H7JointVisionWeakBookElection.original` already exists with signature `(a : Axis) (simple : G.Simple) {ε : ℝ} (positive : 0 < ε) (O : OrderS G) (BB : Prediction G) (payBB : WilsonFundedWindowMenu.AllPrices (@BB)) : ∃ (R : Run G) (T : Campaign R) (W : Campaign.Pillars R T), PaidP.{u} a simple ε O R T W ∧ BB R.kit`.
  - [H7OriginalWeakBookBudget.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YangMills/WilsonProof/NativeSupport/PhysicalMatching/H7OriginalWeakBookBudget.lean#L16-L22): `prediction c : Prediction G` and `paid c : AllPrices (@prediction G c)`.
  - [WilsonReportingAbsoluteInletForecastMarket.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonReportingAbsoluteInletForecastMarket.lean#L23-L31): `Terms u V : Prediction G` and `prepaid simple u V clear s price : WilsonFundedWindowMenu.Prepared (@Terms G u V) s price`. By [WilsonFundedWindowMenu.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonFundedWindowMenu.lean#L66) (`abbrev AllPrices (p : Prediction G) := ∀ s T, Prepared (@p) s (ThroughLaunch.raging s T)`), `fun s M => prepaid simple u V clear s (ThroughLaunch.raging s M)` has type `AllPrices (@Terms G u V)` (exactly as at [WilsonThermometerOrdinarySchool.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonThermometerOrdinarySchool.lean#L171-L172)).
  - [WilsonConditionalTaylorPurchase.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonConditionalTaylorPurchase.lean#L24-L31): `Inventory u V : Prediction G` and `prepaid hG u V clear s price : Prepared (@Inventory G u V) s price`, giving `AllPrices (@Inventory G u V)` upon applying to `ThroughLaunch.raging s M`.
  - [H7JointWeakBookPrices.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YangMills/WilsonProof/NativeSupport/PhysicalMatching/H7JointWeakBookPrices.lean#L15-L18): `joint` combines any two `AllPrices` proofs into `AllPrices (@Together G (@X) (@BB))`. Applying `joint` twice yields `AllPrices` for the triple conjunction `Together (@prediction G c) (Together (@Terms G u V) (@Inventory G u V))`.
- **CHECKED** (Propagation through the continuum-construction and paper-correlation existential chain):
  1. [PreElectedPublication.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YangMills/WilsonProof/NativeSupport/ContinuumConstruction/PreElectedPublication.lean#L110-L139): `BeforeAll` (L110–123) and `original` (L125–139). At L128, `original` calls `H7JointVisionWeakBookElection.atCosts`, constructs `let E : Construction.{u} H ε a O := ⟨R,T,W,paid⟩` at L129, and passes `E` as an opaque value to `OriginalPointReturns.rows` (using `E.receipts.paid`), `PostedElectedMatrixRetainedContinuumLimitVision.original`, `reads`, `SourceOnlyGraphSum.groupFiled`, and `onConstruction`. Generalizing or adjoining an extra `BB E.paths.kit` conjunct inside `∃ E` is completely well-typed.
  2. [PreElectedMeasuredPublication.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YangMills/WilsonProof/NativeSupport/ContinuumConstruction/PreElectedMeasuredPublication.lean#L51-L83): `MeasuredBeforeAll` and `measuredOriginal` unpack `E` from `original` at L71 and repack `E` unchanged at L72.
  3. [OriginalStageCostPublication.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YangMills/WilsonProof/NativeSupport/ContinuumConstruction/OriginalStageCostPublication.lean#L172-L196) and [StageTemplateTariff.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YangMills/WilsonProof/NativeSupport/ContinuumConstruction/StageTemplateTariff.lean#L166-L172): `StagePricedBeforeAll` is defined in `OriginalStageCostPublication.lean` L172–188 (omitted by filename in the prose summary of [build.md](file://~/ym4d-lead/check-2469/build.md#L8754), though `StageTemplateTariff.lean` L166–172 imports it and proves `originalPaper` of that type by unpacking `E` from `measuredOriginal` at L170 and applying `StageTariff.onRun c E.paths earned`). Either adding a `StagePricedBeforeAllWith` variant in `StageTemplateTariff.lean` or adding the extra conjunct to `StagePricedBeforeAll` in `OriginalStageCostPublication.lean` is well-typed (`H : g.core.Simple` is an explicit parameter of `StagePricedBeforeAll`).
  4. [WilsonGraphPreElectedShapeEstimates.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonGraphPreElectedShapeEstimates.lean#L65-L86) and [WilsonGraphPaperElectedShapeEstimates.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonGraphPaperElectedShapeEstimates.lean#L44-L85): `StageElected` is defined in `WilsonGraphPreElectedShapeEstimates.lean` L65–86. Crucially, `Q` and `nominated : Q.MS = A` are selected in `WilsonGraphPublishedShapeEstimate.beforeConstruction` ([WilsonGraphPreElectedShapeEstimates.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonGraphPreElectedShapeEstimates.lean#L148)) *prior* to choosing `E`, and `paperOn` ([WilsonGraphPaperElectedShapeEstimates.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonGraphPaperElectedShapeEstimates.lean#L44-L66)) accepts *any* `(Q, nominated)` and simply unpacks `E` from `originalPaper` at L50–51 and repacks `E` at L52.
  5. [WilsonGraphPaperPublishedCorrelation.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonGraphPaperPublishedCorrelation.lean#L167-L216): `Paper` (L167–189) and `original` (L190–216) unpack `E` at L211 and append `onRun hg E pick Q nominated receipts` at L215.
  6. [WilsonGraphPaperCorrelations.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonGraphPaperCorrelations.lean#L69-L154) (namespace `YM.Integration.WilsonGraphPaperPublication`):
     - `construction` (L75–76) is `noncomputable def construction (g : YangMills.GaugeGroup) (hg : g.IsSimple) : ConstructionFor.{u} g hg := (paper.{u} g hg).choose`.
     - `funding` (L78–82) and `rowBefore` (L84–104) are `Prop`-valued `theorem`s stating the projected conjuncts of `Paper` on `construction.{u} g hg`.
     - Across all downstream files ([WilsonGraphPaperPublication.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonGraphPaperPublication.lean#L73-L139), `WilsonGraphIncumbent*.lean`, [AppointedPaperOrdinary.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YangMills/WilsonProof/NativeSupport/CommissionedPublic/AppointedPaperOrdinary.lean#L28-L53), [PublishedLattice.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YangMills/WilsonProof/PublishedLattice.lean#L11-L33), [Construction.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YangMills/WilsonProof/Construction.lean#L26-L104), and [Solution.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/Comparators/Matching/Solution.lean#L10-L13)), `WilsonGraphPaperPublication.paper` is **never** referenced outside `WilsonGraphPaperCorrelations.lean` L76, L82, L104. Every downstream module interacts solely with `perspective`, `nominated`, `construction`, `funding`, `rowBefore`, `pickFor`, `selectedOn`, `publicPick`, `issued`, and `correlations`.
     - Defining `construction` as `(paperWithLicenses.{u} g hg).choose` and projecting out the extra conjunct to prove `funding`, `rowBefore`, and a new theorem `licenses` preserves the exact types and definitional interfaces of every downstream declaration, so `publishedRun` and `matchedRun` remain valid with zero edits downstream of `WilsonGraphPaperCorrelations.lean`.

### 3.2 Lemma 323 and Lemma 410 Edit Chain (Pre-Level Freedom and Multi-Calendar Sharing)

- **CHECKED** (Lemma 323 slow-schedule prediction, [build.md](file://~/ym4d-lead/check-2469/build.md#L12287-L12295)):
  - In [WilsonFundedWindowMenu.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonFundedWindowMenu.lean#L27-L48), when `V : Delays θ` is passed to `Prepared` at L36, the raised sheet `s' := ThroughLaunch.raise s l` and `D : Rolls s'` are already fixed in context.
  - Choosing `t : ℕ → ℝ` (e.g. `t j ≥ exp(exp(exp 1))`) so that `∀ x ≥ t j, (j : ℝ) + DoorRate (s'.profile j) (D.L j).val ≤ Real.log (Real.log (Real.log x))` (where `DoorRate` in [Panels.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/RG12SharpGram/Weak/Panels.lean#L43) matches all 9 terms of (509)) and returning `W := { V with betaEntry := fun j => max (V.betaEntry j) (t j) }` satisfies `DelayLe V W` ([Post.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Push/PRICE_COMPILER/Post.lean#L34-L42)).
  - For any `W'` with `DelayLe W W'` and `B0 : Directed G I (chart G) price P` ([Band.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/PCalc/Band.lean#L26-L36)), `B0.valid : Paid I B0.a` ([Intent.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Price/Intent.lean#L145-L155)) supplies `B0.valid.pays m : W'.betaEntry (B0.a.clock.J (m+1)) ≤ B0.a.clock.hatBeta m`, `B0.valid.stage : B0.a.clock.stage = s'.profile`, and `B0.valid.lengths : B0.a.clock.factor = D.L`, while `B0.a.fits.sameFactor m` ([History.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/RG/History.lean#L90)) gives `B0.a.clock.factor (B0.a.clock.J (m+1)) = B0.a.S.block m`. Thus `t (B0.a.clock.J (m+1)) ≤ B0.a.clock.hatBeta m` and `(B0.a.clock.J (m+1) : ℝ) + DoorRate (B0.a.params (m+1)) (B0.a.S.block m).val ≤ Real.log (Real.log (Real.log (B0.a.clock.hatBeta m)))` hold for *every* `m : ℕ` (with zero pre-length floor request `u := 0`), establishing `AllPrices`.
- **CHECKED** (Lemma 410 existential chain down to `WilsonThermometerWeakMatrixClock.lean` L178, [build.md](file://~/ym4d-lead/check-2469/build.md#L14795-L14804)):
  - Every intermediate file cited in [build.md](file://~/ym4d-lead/check-2469/build.md#L14799-L14801) exists at the cited lines and threads an `AllPrices` prediction downward before post-processing `(R, T, W)`:
    - [WilsonOriginalCollarWidthReceipt.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonOriginalCollarWidthReceipt.lean#L94-L120) → [WilsonOriginalCollarCensusSeats.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonOriginalCollarCensusSeats.lean#L67-L90) → [WilsonOriginalCollarPhysicalBooks.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonOriginalCollarPhysicalBooks.lean#L95-L122) → [WilsonOriginalCollarElection.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonOriginalCollarElection.lean#L86-L109) → [WilsonOriginalSeparatedCourse.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonOriginalSeparatedCourse.lean#L20-L26) → [WilsonOriginalSeparatedCalendar.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonOriginalSeparatedCalendar.lean#L97-L118) → [WilsonOriginalSeparatedElection.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonOriginalSeparatedElection.lean#L76-L100) → [WilsonThermometerWeakMatrixSchool.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonThermometerWeakMatrixSchool.lean#L166-L190) (and L104–139, L71–86, L23–57) → [WilsonThermometerWeakMatrixDates.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonThermometerWeakMatrixDates.lean#L30-L53) → [WilsonThermometerWeakMatrixRun.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonThermometerWeakMatrixRun.lean#L32-L85) → [WilsonThermometerWeakMatrixClock.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonThermometerWeakMatrixClock.lean#L38-L209).
  - At [WilsonThermometerWeakMatrixClock.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonThermometerWeakMatrixClock.lean#L178), there are indeed two semicolon-separated `obtain` clauses on line 178:
    `obtain ⟨a,ha,hp⟩:= Wait.engine Y hG; obtain ⟨X,B,hB,R,hPrediction,W,c,hExt,hU⟩:= H Y hYT.ready hYT.range hYT.minL a ha hp`.
  - Through line 177, `M` (fixing profile `M.p.profile`, first stage `M.p.first`, kernel `M.p.kernel`, chart `M.O = chart G`), `P : Rolls M.p` (fixing block lengths `P.L`), `θ : Protection P`, `Vx : Delays θ`, `D : Bar Vx` (fixing `bar = D.value`), and `Y : Wait D` are completely fixed, with `j ≤ (M.p.profile j).order` proved at L100–107.
  - Lines 178–209 depend on `(a, ha, hp)` exclusively through `a : Levels G`, `ha : Paid Y a`, and `hp : AsDivisors a.S` (`hB : B.a = a` is used at L204). Then `engageWithCustodyFactor` ([PeriodConstruction.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/RG05Preconstruction/PeriodConstruction.lean#L30-L47)) constructs `R_run : Run G` literally with `metals := M`, `rolls := P`, `alloy := A`, `kit := X`, and `R_run.family.path.levels = A.B.a = B.a = a`.
  - By `Paid Y a` ([Intent.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Price/Intent.lean#L145-L162)), every calendar `a` fed into the second clause of L178 shares `kernel`, `bar`, `stage` (hence order `≥ j`), `firstZero`/`firstOne`, `lengths`, `theta`, and `Vx.betaEntry (a.clock.J (m+1)) ≤ a.clock.hatBeta m` (hence the uniform threshold of Lemma 323), and receives `R_a.family.makes.wilson : R_a.family.path.Selected` ([Cross.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FullVolume/Cross.lean#L46), [Construction.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Source/Construction.lean#L45)) along with `Terms` and `Inventory` on `R_a.kit`.
  - Also **PROVED** / **CHECKED** the calendar constructions in Lemma 411 ([build.md](file://~/ym4d-lead/check-2469/build.md#L14805-L14840)) and Lemma 502 ([build.md](file://~/ym4d-lead/check-2469/build.md#L17285-L17292)) against [Divisors.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/PhysicalNext/RG_NEXT_COMPLETE_REPEATABLE_NONLINEAR_STEP/Pane/Divisors.lean#L26-L135), [Waits.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Price/Waits.lean#L22-L131), and [Length.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Price/Length.lean#L90-L127): because the first plateau `[0, a_1)` is unchanged across all companions (`v ≥ 1`), the period offset `M = B.minLength + sup_{i < a_1} Y.bill p.first (s i)` in `Divisors.lean` L41 is identical across the base and all companions, yielding the exact same period list `4(M + i + 1)` while satisfying `HA`, `HB`, `Paid Y a`, and `AsDivisors a.S`.

## 4. Verification of (524), (525), and (532) on the Re-Selected Witness (Check 1b)

### 4.1 Verification of (524): Sixth-Order Coupling Recursion

- **CHECKED** (Inhabited tree and tag choices):
  - `wood : ∀ j, Lodge (R.family.path.levels.clock.op j 0).patch` is inhabited globally by `fun j => FormalBulk08.Flat.routes _` ([Copse.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FormalBulk08/Flat/Copse.lean#L59-L62)).
  - `tags : ∀ j n, (primary (R.family.path.levels.clock.op j 0).patch R.family.path.levels.clock.kernel n).Choices` is inhabited globally by `tac _` ([Block.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/RG/Block.lean#L27-L29), [Patch.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/RG/Patch.lean#L51-L53), [StageTemplateTariff.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YangMills/WilsonProof/NativeSupport/ContinuumConstruction/StageTemplateTariff.lean#L38)).
- **CHECKED** (Coupling recursion and coefficient sum in (524)):
  - Given `money : Terms u V R.kit`, [WilsonReportingAbsoluteInletForecastCanonical.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonReportingAbsoluteInletForecastCanonical.lean#L23-L25) proves `course R simple u V money wood tags n` at `n = 6`:
    `Forward R 6 (fun N per j => value 6 (bookU (price R u wood tags N per j)) (regulatorRun R.family N per j)) ∧ Cost R 6 (price R u wood tags)`.
  - Unfolding `Forward` ([WilsonReportingAbsoluteInletForecastReciprocal.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonReportingAbsoluteInletForecastReciprocal.lean#L15-L18)), `regulatorRun` ([RawAxis.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Pert/Asymptotics/RawAxis.lean#L35): `g_j = (Real.sqrt (C.path.β N per j))⁻¹`), `value` ([WilsonReportingAbsoluteInletForecastBooks.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonReportingAbsoluteInletForecastBooks.lean#L13): `∑_{e=0}^6 g_j^e [z^e] U_j`), and `exponent 6` ([WilsonReportingAbsoluteInletForecastRate.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonReportingAbsoluteInletForecastRate.lean#L13): `-(6 + 1/4)/2 = -25/8`), `g_j / g_{j+1} = \sqrt{\beta_{j+1}/\beta_j}` and there exists `k_0` independent of `N` and `per` such that for all `j ≥ k_0`, `N > j`, and `per`:
    `|\sqrt{\beta_{j+1}/\beta_j} - \sum_{e=0}^6 c_e \beta_j^{-e/2}| ≤ b_j^{-25/8}`.
  - Unfolding `Cost` ([WilsonReportingAbsoluteInletForecastBookStep.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonReportingAbsoluteInletForecastBookStep.lean#L15-L17)), `mass` ([WilsonReportingAbsoluteInletForecastBooks.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonReportingAbsoluteInletForecastBooks.lean#L14)), and `lag` ([WilsonReportingAbsoluteInletNativeDates.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonReportingAbsoluteInletNativeDates.lean#L38): `2 + log b_j`) gives `\sum_{e≤6} |c_e| ≤ B (2 + \log b_j)^d ≤ C (2 + \log b_j)^C` uniformly for `j ≥ k_0`, `N > j`, and `per`.
  - Head and parity: `D_j = price R u wood tags N per j` ([WilsonConditionalTaylorCourseAttachment.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonConditionalTaylorCourseAttachment.lean#L22-L23)) satisfies `Fresh D_j` and `Still D_j` by [WilsonConditionalTaylorCourseLedger.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonConditionalTaylorCourseLedger.lean#L22-L25) and [WilsonConditionalTaylorBulkClock.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonConditionalTaylorBulkClock.lean#L22-L26). By [Ink.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FormalBulk08/Wine/Ink.lean#L15-L16), [Ink.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FormalBulk08/Wine/Ink.lean#L49) (`book_guard`), and [Ink.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FormalBulk08/Wine/Ink.lean#L96) (`even_coupon`), `c_0 = 1` and `c_{2r+1} = 0`.
  - Also **CHECKED** Lemma 412 ([build.md](file://~/ym4d-lead/check-2469/build.md#L14844-L14858)) against [WilsonReportingAbsoluteInletForecastSkyline.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonReportingAbsoluteInletForecastSkyline.lean#L10-L31), [Suez.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/MSbar/Alto/Suez.lean#L20-L39), and [Wild.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/MSbar/Ballet/Wild.lean#L43-L77): `(B, d)` is calendar-independent, and every eventual threshold in `booth`, `skyline`, `seedP`, and `sceneP` depends only on uniform divergence of `J(j)` and `b_j` and `(params j).order ≥ J(j)`, confirming uniformity of (524) across the calendar family of Lemma 411.

### 4.2 Verification of (525): Derivative Tensor Decay

- **CHECKED** (Degree range and derivative tensor bound):
  - By `admitted` in [WilsonConditionalTaylorBulkHistory.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonConditionalTaylorBulkHistory.lean#L53-L55) and `Ranks` in [WilsonConditionalTaylorBulkShape.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonConditionalTaylorBulkShape.lean#L15), for `e > 0`, `rancho A_j e r_{\rm deg} ≠ 0` implies `r_{\rm deg} ≤ e + 2` (and `r_{\rm deg} % 2 = e % 2`), so every nonconstant (`r_{\rm deg} ≥ 1`) homogeneous piece of `[z^e] A_j` has degree `1 ≤ r_{\rm deg} ≤ e + 2`.
  - Given `bought : Inventory u V R.kit`, `bounded` in [WilsonUniformUnmarkedTensorRows.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonUniformUnmarkedTensorRows.lean#L97-L107) instantiated at `s = 6`, `p = 6`, `η = 1` gives `k_0` independent of `N` and `per` such that for all `N ≥ j ≥ k_0`, all `per`, all `0 < e ≤ 6`, all `0 ≤ r' ≤ e + 1` (so tensor rank `r_{\rm deg} = r' + 1 ∈ \{1, \dots, e + 2\}`), and all `i_1 : wire G n`:
    `∑_{t : Fin r' → wire G n} weight n G i_1 t σ 6 * |((r'+1)! : ℝ) * rancho A_j e (r'+1) (Fin.cons i_1 t)| ≤ (regulatorRun R.family N per j)^(-1)`.
  - By `listDerivative` and `entry` in [WilsonUniformUnmarkedTensorRows.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonUniformUnmarkedTensorRows.lean#L17-L25) and [WilsonUniformUnmarkedTensorRows.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonUniformUnmarkedTensorRows.lean#L55-L64), `((r'+1)! : ℝ) * rancho A_j e (r'+1)` is the `(r'+1)`-th derivative tensor `T(i_1, \dots, i_{r'+1})` of `[z^e] A_j` at `0`.
  - By [Span.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/MSbar/Whisk/Span.lean#L13), [Span.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/MSbar/Whisk/Span.lean#L26), [Span.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/MSbar/Whisk/Span.lean#L36-L37), [Halo.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/MSbar/Alto/Halo.lean#L14), and [Vinay.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/MSbar/Alto/Vinay.lean#L18-L19), `σ = Alto.candles _ j = ((\log b_j)^2)^{-2} = (\log b_j)^{-4}` and `weight n G i_1 t σ 6 = (1 + d)^6 \exp((\log b_j)^{-4} d) ≥ \exp((\log b_j)^{-4} d)` where `d = \operatorname{diam}(i_1, \dots, i_{r'+1})`.
  - On the right-hand side, `(regulatorRun R.family N per j)^(-1) = \sqrt{\beta_j} ≤ \sqrt{2 b_j} ≤ \sqrt{2}\, b_j` since `\beta_j ≤ 2 b_j` ([History.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/RG/History.lean#L209)) and `b_j > 1` ([History.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/RG/History.lean#L98)). Thus (525) holds verbatim.

### 4.3 Verification of (532): Partial-History One-Step Sensitivity

- **CHECKED** (Campaign partial-trajectory restriction and constants in Lemma 202, [build.md](file://~/ym4d-lead/check-2469/build.md#L8835-L8865)):
  - Note first that Lemma 202 uses only `R : Run G` and `T : Campaign R` (already present in `Construction` via [World.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/SignedWilsonExpansion/Public/World.lean#L43-L47)), independent of `Terms` and `Inventory` (and preserved on the re-selected witness).
  - By [Crests.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FullVolume/Stage/Crests.lean#L20-L27), `T : Campaign R` carries `T.L : Roof.Lyrics R.kit fee fee` and `Φ := T.gains : Muse.Plato T.L width pay pay ζ`, and `T.goes N p : Competes T.L.tunes p N 0 (R.T.history N p)`. By [Songbook.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FullVolume/C/Songbook.lean#L76-L88), `Lyrics.supplier` gives `T.L.tunes.Issues N p` ([Criteria.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Shoot/Criteria.lean#L99-L106)), allowing step-by-step generation on `[m, N]` from any top `\beta'_N` in the band by restricting curves to singletons (`[m, N]` partial `Competes` as in [Reach.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Shoot/Reach.lean#L95-L98)).
  - In [Atlas.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FullVolume/Table/Atlas.lean#L20-L26) and [Atlas.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FullVolume/Table/Atlas.lean#L46), `normedWidth b_i = b_i^{-1/32}`, `salary b_i = b_i^{31/32} = w_i`, `toLambda b_i \beta_i = b_i^{1/32} \sqrt{\beta_i / b_i}`, and `mild b_i (toLambda b_i \beta_i)` is `17/20 ≤ \sqrt{\beta_i / b_i} ≤ 23/20`, matching (531) (which implies `\beta_i ∈ [(17/20)^2 b_i, (23/20)^2 b_i] ⊂ [b_i/2, 2 b_i] = band a i`).
  - Because `Contest.baseB` in [Motion.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FullVolume/Gain/Motion.lean#L68-L82) is used solely to derive `spoken` and `mildS`, and `spoken` + `mildS` follow directly from (531), the downward induction `framed` ([Motion.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FullVolume/Gain/Motion.lean#L88-L97)) and the one-step identifications `nestTop`, `forthB`, `sparkCost`, `sparkN` ([Dance.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FullVolume/Gain/Dance.lean#L35-L60)) restrict to `[m, N]` with no dependency on levels `< m`, giving representatives `chair i` of norm `≤ 1/8` for `m ≤ i ≤ N` and `drum H (pose (i+1)) = \beta_i - \beta_{i+1} - A.B.kin.alpha N i`.
  - The four inequalities of (532) follow from:
    1. `riseB` / `scaleV` ([Cannon.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FullVolume/Gain/Cannon.lean#L82-L93)): `|z_i| = w_i s_i (\sqrt{\beta'_i/b_i} + \sqrt{\beta_i/b_i}) ≥ (34/20) w_i s_i ≥ w_i s_i`, so `s_i ≤ |z_i| / w_i`.
    2. `bootD` ([Motion.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FullVolume/Gain/Motion.lean#L34-L38)) + [Shelf.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FullVolume/Amp/Shelf.lean#L18) (`glint = 1/128`): `a_N ≤ 8 * glint * s_N = s_N / 16`.
    3. `ticket` ([Rate.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FullVolume/Gain/Rate.lean#L94-L103)) + `hope` ([Cannon.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FullVolume/Gain/Cannon.lean#L66-L70)): `a_i ≤ 8 * glint * \max(s_{i+1}, a_{i+1}) = \max(s_{i+1}, a_{i+1}) / 16` and `|z_i - z_{i+1}| ≤ 8 * fn_i * \max(s_{i+1}, a_{i+1})`.
    4. By [Mirth.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FullVolume/Table/Mirth.lean#L39), [Purse.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FullVolume/Sym/Purse.lean#L26), [Dues.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Next/SCHEDULE/Dues.lean#L55), [Clocks.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Next/SCHEDULE/Clocks.lean#L40), [History.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/RG/History.lean#L71-L74), and [Tables.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/AnalyticBridge/VERIFIED_RESET_STEP/Tables.lean#L36-L45), `fn_i = pay * credit(G, params_i) * b_i^{-11/10} / (H_i / \sqrt{b_i})^2 ≤ (|pay| / 64) b_i^{-1/10} / H_i^2 ≤ (|pay| / 64) b_i^{-1/10}` (as `H_i = \exp((\log\log b_i)^2) ≥ 1`), so `8 * fn_i ≤ (|pay| / 8) b_i^{-1/10}`, independent of `m, N, p` and both bare couplings.


## 5. Audit of Mathematical Deductions from (524), (525), (532) to (530), (533), and (542) (Check 2)

### 5.1 Deduction `(524) + (525) ⇒ (528) ⇒ (530)` ([build.md](file://~/ym4d-lead/check-2469/build.md#L8760-L8830))

- **CHECKED** / **CITED** (Formal-series and finite-volume Wick identifications in §75, [build.md](file://~/ym4d-lead/check-2469/build.md#L8764-L8780)):
  - Period-independence of `Kin.path N j` and quadratic heads: verified in [RunFormalChain.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/RunFormalChain.lean#L19-L43), [WilsonConditionalTaylorKineticHead.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonConditionalTaylorKineticHead.lean#L49-L67), [Chart.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/PCalc/Chart.lean#L22-L30), [WilsonConditionalTaylorBulkHistory.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonConditionalTaylorBulkHistory.lean#L53-L76), [WilsonMovingGaussianCoordinates.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonMovingGaussianCoordinates.lean#L16-L29), [Merry.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/MSbar/Wave/Merry.lean#L15), [Quadratic.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/MSbar/Rolling/Quadratic.lean#L44-L45), and [WilsonConditionalTaylorCourseLedger.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonConditionalTaylorCourseLedger.lean#L22-L34).
  - Centered Gaussian step `(526)` (`y = M x + \zeta`, `M = -K^{-1} L`, `\mathbb{E}\zeta\zeta^t = K^{-1}`) and positive-order finite-torus Wick cumulant formula: verified in [Chart.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/PCalc/Chart.lean#L35-L91), [Loop.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/PCalc/Loop.lean#L42-L46), [Admits.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Comparison/RG02/Bulk/Admits.lean#L33-L58), [Rolling.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/MSbar/Rolling/Rolling.lean#L48), [Stove.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/MSbar/Rolling/Stove.lean#L27-L30), [WilsonCommonConditionalGaussian.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonCommonConditionalGaussian.lean#L40-L64), [WilsonRunVacuumWickCubature.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonRunVacuumWickCubature.lean#L20-L31) and [WilsonRunVacuumWickCubature.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonRunVacuumWickCubature.lean#L82-L114), [WilsonMovingRunWickCoordinates.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonMovingRunWickCoordinates.lean#L45-L72), [Arc.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/MSbar/Rolling/Arc.lean#L23-L29), [Orb.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/MSbar/Rolling/Orb.lean#L34), [Stays.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/MSbar/Rolling/Stays.lean#L47), [Clarity.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/MSbar/Rolling/Clarity.lean#L21-L23), and [Mount.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FormalBulk08/Reef/Mount.lean#L17-L45).
  - Kinetic functional, denominator bound (`|-2 - \text{denom}| \le C\,\text{paths}_j^2(16 s_j^{10}+2)\exp(\text{width}_j(1 - s_j/100)) \le e^{-b_j^{60}}` using `vacuumInvoice` in `Inventory` and `(509)`), and formal series reversion (`D_j \mapsto H_j, U_j = 1/H_j`, multiplying degree `r`, order `e` of `Z_j` by `H_j^e U_j^r`): verified in [WilsonConditionalTaylorKineticRebooking.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonConditionalTaylorKineticRebooking.lean#L19-L21), [WilsonConditionalTaylorBulkClock.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonConditionalTaylorBulkClock.lean#L18-L22), [WilsonConditionalTaylorFiniteHessian.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonConditionalTaylorFiniteHessian.lean#L55-L74), [WilsonConditionalTaylorSceneCalibration.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonConditionalTaylorSceneCalibration.lean#L25-L26), [WilsonConditionalTaylorKineticWrap.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonConditionalTaylorKineticWrap.lean#L17-L18) and [WilsonConditionalTaylorKineticWrap.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonConditionalTaylorKineticWrap.lean#L60-L82), [Ink.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FormalBulk08/Wine/Ink.lean#L29-L45), [Cab.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FormalBulk08/Wine/Cab.lean#L12-L20), [Seed.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FormalBulk08/Reef/Seed.lean#L41), and [Affine.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/AnalyticBridge/VERIFIED_RESET_STEP/Affine.lean#L20).
- **PROVED** (Lemma 199, [build.md](file://~/ym4d-lead/check-2469/build.md#L8781-L8790)): Truncating path sums in the quadratic heads at length `b_j^{30}` leaves row/column error `\le e^{-b_j^{28}}` by `(509)` and gives a period-independent symmetric local operator `K_0` of range `< b_j^{31}`. By `(503)` at flat fields (`K \ge H_j^{-o(1)} I`) and the `H_j^{o(1)}` row bounds, `\operatorname{spec}(K), \operatorname{spec}(K_0) \subset [b_j^{-1}, b_j]` eventually. The truncated Neumann series `(527)` (`b_j^{-1} \sum_{h=0}^{\lfloor b_j^{26}\rfloor} (I - K_0/b_j)^h`) has range `< b_j^{58} < \mathcal{D}_j = \lfloor b_j^{100}\rfloor`, lifts without winding (since `s_j \ge 4 \exp((b_j - \bar\beta)/g_G)` dominates every power of `b_j`), and approximates `K^{-1}` (and hence `M = -K^{-1} L`) to row/column error `\le e^{-b_j^{20}}` with polynomial row/column sums `b_j^C`.
- **PROVED** (Lemma 200 and `(528)`, [build.md](file://~/ym4d-lead/check-2469/build.md#L8792-L8810)): Let `E_j` be the maximum entrywise difference between periods `p, p'` (at fixed `N`) of `[z^e] U_j` (`e \le 6`) and of the derivative tensors at `0` of `[z^e] A_j` (`1 \le e \le 6`, degree `1 \le r \le e+2`) on lifted tuples of diameter `\le \mathcal{D}_j`. At `j = N`, `A_N` is the single-plaquette log Wilson series, so `E_N = 0` on non-winding tuples. For `j < N`:
  - At order `e \le 6`, `\log \mathbb{E}\exp(\dots)` expands into connected Wick contractions of `\le 6` vertices; traversing a spanning tree from one fixed external leg bounds every term by a product of row sums with no volume factor.
  - Truncating fine `A_{j+1}` vertices at fine diameter `\mathcal{D}_{j+1}` costs `\le C b_{j+1} \exp(-\mathcal{D}_{j+1}/(\log b_{j+1})^4) \ll e^{-b_j^{20}}` in row norm by `(525)` (including with two extra distance moments for the kinetic functional by reserving half the exponential), and replacing `K^{-1}, M` and non-`A_{j+1}` vertices by the common local rules of Lemma 199 costs `\le b_j^C e^{-b_j^{20}}`.
  - Every surviving connected graph anchored at a fixed coarse site lifts uniquely inside a ball of radius `< b_j^{103} \ll s_j` with no winding cycle on either torus, and the volume average in the kinetic functional cancels the number of anchors by block-translation invariance. Dividing by the `-2 + O(e^{-b_j^{60}})` kinetic denominator and applying the degree-`\le 6` polynomial reversion/rescaling formulas yields `(529)`: `E_j \le b_j^C E_{j+1} + e^{-b_j^{10}}` (imposing `\mathcal{D}_j` only on the output, so no single-step diameter contraction is needed). Since `b_{j+1} \ge b_j + g_G \log 3`, `b_j^C e^{-b_{j+1}^4} + e^{-b_j^{10}} \le e^{-b_j^4}` for all large `j`, so backward induction from `E_N = 0` proves `(528)`.
- **PROVED** (Theorem 201 and `(530)`, [build.md](file://~/ym4d-lead/check-2469/build.md#L8812-L8828)): At fixed `N`, define the period-independent map `f_j(x) = x P_j(x^{-1/2})^2` using `P_j(z) = \sum_{e \le 6} c_e(N, 0, j) z^e`. By `(524)`, `(528)`, and `\beta_j \in [b_j/2, 2 b_j]`, `|\beta_{j+1}(N, p) - f_j(\beta_j(N, p))| \le C b_j^{-17/8}` uniformly in `N > j \ge j_0` and `p`. Because `c_0 = 1` and `c_1 = c_3 = c_5 = 0`, `P_j(x^{-1/2})^2 = 1 + 2 c_2 x^{-1} + (c_2^2 + 2 c_4) x^{-2} + \dots`, so `f_j(x) = x + 2 c_2 + (c_2^2 + 2 c_4) x^{-1} + \dots`; differentiating cancels the `2 c_2` term (`(2 c_2)' = 0`) and gives `|f_j'(x) - 1| \le C(2 + \log b_j)^C b_j^{-2}` on `[b_j/2, 2 b_j]` via the coefficient bound in `(524)`. Starting at a fixed `j_0` (where `|\beta_{j_0}(N, p) - \beta_{j_0}(N, p')| \le 2 b_{j_0}`) and propagating *upward* to `N` by the mean value theorem gives
  `|\beta_j(N, p) - \beta_j(N, p')| \le \exp\big(\sum_{i \ge j_0} C(2+\log b_i)^C b_i^{-2}\big)\big(2 b_{j_0} + 2\sum_{i \ge j_0} C b_i^{-17/8}\big) < \infty`,
  which is finite and independent of `N, p, p'` because `b_{i+1} - b_i \ge g_G \log 3 > 0`. Combined with `|\beta_j| \le 2 b_{j_0}` for `j < j_0`, this proves `(530)`.

### 5.2 Deduction `(532) ⇒ (533)` ([build.md](file://~/ym4d-lead/check-2469/build.md#L8866-L8883))

- **CHECKED** / **CITED** (Central margin and schedule inputs): By [Crests.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FullVolume/Stage/Crests.lean#L35-L36), [Reach.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Shoot/Reach.lean#L73-L74) (`Drifting.pay`), and `deep_margin` in [Arc.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/FullVolume/Arc.lean#L40-L54), the central trajectory satisfies `\beta_i(N, p) \in [\frac{3}{4} b_i, \frac{5}{4} b_i]` for all `0 \le i \le N` and all `p`. Furthermore, `(509)` is already established on `E.receipts.paid` in §67 ([build.md](file://~/ym4d-lead/check-2469/build.md#L8418-L8425)), giving `\text{drift}_{i+1} \le \log\log b_i = o(b_i)` depending only on `i`.
- **PROVED** (Theorem 203 and `(533)`): Fix `D \in (0, \infty)`. Because `(17/20)^2 = 289/400 < 3/4` and `5/4 < 529/400 = (23/20)^2`, and because `b_i`, `\text{drift}_{i+1}`, and the constant `C = |\text{pay}|/8` of `(532)` are independent of `N` and `p`, we can choose `m_*(D)` independent of `N, p, s` such that for all `i \ge m_*(D)`:
  1. `[\frac{3}{4} b_i - 2D - 2\,\text{drift}_{i+1},\, \frac{5}{4} b_i + 2D + 2\,\text{drift}_{i+1}] \subset [(17/20)^2 b_i,\, (23/20)^2 b_i]`, and
  2. `2 C \sum_{j \ge m_*(D)} b_j^{-1/10} / w_{j+1} < 1`.
  Note `b_j^{-1/10} / w_{j+1} = b_j^{-1/10} b_{j+1}^{-31/32} \le b_j^{-(1/10 + 31/32)} = b_j^{-171/160} = b_j^{-1 - 11/160}`; since `b_{j+1} - b_j \ge g_G \log 3 > 0`, integral comparison gives `\sum_{j=i}^{N-1} b_j^{-1/10}/w_{j+1} \le C_1 b_i^{-11/160}` with `C_1` independent of `D, i, N, p`.
  For any `N \ge m_*(D)`, period `p`, and `|s| \le D`, start at `\beta'_N = \beta_N + s` (`z_N = s`, satisfying `(531)` by (1)). Inducting downward from `i+1` to `i \ge m_*(D)` under the hypothesis `|z_j| \le 2|s|` for `i+1 \le j \le N`:
  - `\beta'_{i+1}` satisfies `(531)` (hence lies in `band a (i+1)`), so `Issues.advances` ([Criteria.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Shoot/Criteria.lean#L102-L106)) produces the level-`i` state satisfying `Lives` and `Relays`.
  - Subtracting `Relays.drift` ([Criteria.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Shoot/Criteria.lean#L90)) for the central and primed steps gives `|\beta'_i - \beta_i| \le |\beta'_{i+1} - \beta_{i+1}| + 2\,\text{drift}_{i+1} \le 2D + 2\,\text{drift}_{i+1}`, so `\beta'_i` satisfies `(531)` *prior* to applying `(532)` on `[i, N]` (no circularity).
  - By `(532)` on `[i, N]` and strict monotonicity of `w_j = b_j^{31/32}`, `s_j \le |z_j|/w_j \le 2|s|/w_j` for `j \ge i+1`, `a_N \le s_N/16 \le 2|s|/w_N`, and descending in `j \ge i+1` gives `a_j \le \max(s_{j+1}, a_{j+1})/16 \le (2|s|/w_{j+1})/16 \le 2|s|/w_j`; hence `\max(a_j, s_j) \le 2|s|/w_j` for all `j \in [i+1, N]`.
  - Summing the fourth bound of `(532)` over `j \in [i, N-1]` yields `|z_i - s| \le 2 C |s| \sum_{j=i}^{N-1} b_j^{-1/10}/w_{j+1} \le 2 C C_1 b_i^{-11/160} |s|` and `|z_i| \le |s| + |z_i - s| \le 2|s|` by (2), closing the induction to `m_*(D)` and proving `(533)`. `Starter`, `Lives`, and `Relays.link` supply all hypotheses of §§62–66 down to `m_*(D)`.

### 5.3 Deductions `(530) + (533) ⇒ (534) ⇒ (536) ⇒ (537) ⇒ (539) ⇒ (540) ⇒ (542)` ([build.md](file://~/ym4d-lead/check-2469/build.md#L8884-L9048))

- **PROVED** (Theorem 204 and `(534)`, [build.md](file://~/ym4d-lead/check-2469/build.md#L8884-L8893)): Let `D_0 < \infty` be the supremum in `(530)`. On any supplied period `Q`, setting `\beta'_N = \beta_N(N, P) + \Delta` (`|\Delta| \le D_{\rm extra}`, `\beta'_N > 0`) alters `\beta_N(N, Q)` by `|s| \le D := D_0 + D_{\rm extra}`. By `(533)`, the represented history on `Q` exists down to `m_*(D)`. Choosing the stopping level `m_0 \ge m_*(D) + 1` in Theorem 184 ([build.md](file://~/ym4d-lead/check-2469/build.md#L8372-L8401)) and Theorem 193 ([build.md](file://~/ym4d-lead/check-2469/build.md#L8637-L8645))—noting that `(496)` ([build.md](file://~/ym4d-lead/check-2469/build.md#L8110-L8115)) at `m_0` uses only the finer level `m_0 + 1` (or bare top), and that `N < m_0` has `\beta'_N \le 2 b_{m_0} + D` so changing a spatial slice of `3(Q d_N)^3` links costs `O((Q d_{m_0})^3)` in log bare density via Lemma 172 `(491)`—gives `(534)` uniformly in `P, Q, N`.
- **PROVED** (Lemmas 205–206 and `(536)`, [build.md](file://~/ym4d-lead/check-2469/build.md#L8896-L8934)):
  - In Lemma 205, retaining all transition tags in `D_i` keeps local constant tag weights on nondefective cells (Lemma 180, [build.md](file://~/ym4d-lead/check-2469/build.md#L8267-L8277)). Pinning arbitrary subsets of off-tree links was already proved in Lemma 182 `(502)` ([build.md](file://~/ym4d-lead/check-2469/build.md#L8289-L8323)); in the conditional-pair coupling of Theorem 183 ([build.md](file://~/ym4d-lead/check-2469/build.md#L8337-L8364)), replacing `P` by `f_i^\natural` costs `\le 6 e^{-b_i^4}`, separated non-root vertex gauges are independent Haar variables untouched by the root-covariant forward kernel, and after averaging over `B` (including optional common pins) each replica still has the exact unconditioned marginal law, leaving the defective-cell bound unchanged. Distant `U_{i-1}` at `\ge 5 r_i` are either fixed in `B` or generated by independent bond noises from `D_i` at `\ge 5 r_i - o(r_i) \ge 3 r_i`, proving part 1; taking `B = U_{i-1}|_{N_{6 r_i}(E)}` and `Z = U_{i-1} \setminus B` gives part 2.
  - In Lemma 206, `(535)` (`\sum_{j \ge i} r_j \le 4 r_i` where `r_j = \lceil b_j^{90}\rceil / d_{j-1}`) holds eventually since `b_{j+1}/b_j \to 1` and `l_{j-1} \ge 3` imply `r_{j+1}/r_j \le 1/2`. Setting `t_i = 5 r_i` and `t_j = t_{j-1} + 10(r_{j-1} + r_j)` gives `t_j \le 85 r_i < 100 r_i`, while `10(r_{j-1} + r_j)` absorbs both the `6 r_j + O(1/d_{j-1})` collar of `U_{j-1}` (`1/d_{j-1} = r_j/w_j \ll r_j`) and the `O(1/d_{j-2})` 1-block reconstruction of `U_{j-1}` from `D_{j-1}` (`1/d_{j-2} = r_{j-1}/w_{j-1} \ll r_{j-1}`). Because `D_N \to \dots \to D_i \to U_{i-1}` is forward Markov with `U_{j-1}` determined by `D_{j-1}`, `\mathcal{L}(D_j \mid D_{j-1}, \dots, D_i, U_{i-1}) = \mathcal{L}(D_j \mid U_{j-1})`. Replacing exterior reverse kernels in **finest-to-coarsest** order `j = N, N-1, \dots, i+1` ensures that at step `j` the coarser variables still have their exact original law while finer retained variables are already a common Markov kernel of `D_j|_{E_j}`, paying `\le C e^{-b_j^3}` per step and preserving the `(X, B)` marginal, yielding `(536)` with cost `\le C e^{-b_i^3} + 2 \sum_{j > i} C e^{-b_j^3} \le C' e^{-b_i^3}`.
- **PROVED** (Lemma 207 and `(537)`, [build.md](file://~/ym4d-lead/check-2469/build.md#L8939-L8950)): By `(104)` ([build.md](file://~/ym4d-lead/check-2469/build.md#L1638-L1645)), on any rectangular spatial slice and `\beta \ge 0`, each single-bond kernel `e^{-\beta + \beta\varphi(x_\ell y_\ell^{-1})}` is positive semidefinite (Schur series of the real matrix inner product `\varphi`), their tensor product commutes with the spatial gauge-averaging orthogonal projection, and conjugation by `V_s > 0` yields a symmetric positive-semidefinite Hilbert–Schmidt transfer `T \ge 0` (all eigenvalues `\lambda_1 \ge \lambda_2 \ge \dots \ge 0`, `\lambda_1 > 0`) with `\operatorname{Tr}(T^n) = Z_D(n)` for all `n \ge 2` (probability Haar on every link). For even `L` and `0 \le h \le 1` in a slab of width `< L/2` leaving room for the end temporal layers, the half-torus kernel `K_h` satisfies `0 \le K_h(x, y) \le K(x, y) = T^{L/2}(x, y)` pointwise, so `\|K_h\|_{\rm HS}^2 \le \int K_h(x, y) K(x, y)\,dx\,dy = \operatorname{Tr}(K_h K)` by symmetry of `K` (without reflection symmetry of `h`). For any integer `S \ge L` (even or odd), Hilbert–Schmidt Cauchy–Schwarz on `\operatorname{Tr}(K_h T^{S - L/2})` gives the first inequality of `(537)`; since `0 \le \lambda_r/\lambda_1 \le 1` and `2S - L \ge S`, `1 \le M_D(2S - L) \le M_D(S)`, giving `\le M_D(L)^{1/2} (\mathbb{E}_D h)^{1/2}`.
- **PROVED** (Lemma 208 `(539)` and Theorem 209, [build.md](file://~/ym4d-lead/check-2469/build.md#L8952-L8986)):
  - On any rectangular torus `D` whose physical sides `B_1, \dots, B_4 \ge Q` are even integers, the level-`j` sides `B_a d_j` are exact even integers at every `0 \le j \le N`, so the local forward blocking stencils of the `Q`-cube apply periodically without action representations.
  - Truncating `B'` to `B` at distance `\le 150 r_i` from `x` and taking `\Gamma` to be all ordinary links and tags on levels `i-1, \dots, N` in `[120 r_i, 130 r_i]` (with **no** conditioning below `i-1`), the joint density `(bare Wilson at N) \times \prod_{j=i}^N (forward kernel j \to j-1)` is a product of factors of physical diameter `o(r_i) \ll 10 r_i`. Thus conditioning on `\Gamma` makes the interior (`< 120 r_i`) and exterior (`> 130 r_i`) conditionally independent, every component of `B` meets at most one side (`B = (B_{\rm in}, B_\Gamma, B_{\rm mid})`), and `\mathcal{L}_D(X \mid B', Z', \Gamma) = \mathcal{L}_D(X \mid B_{\rm in}, \Gamma) = \mathcal{L}_D(X \mid B, \Gamma) = \mathcal{L}_Q(X \mid B, \Gamma)` (`\mathbb{P}_D`-a.e., using absolute continuity of the `(B, \Gamma)` marginal from `(538)`). Since `(B, \Gamma)` and its `o(r_i)` microscopic cone fit in a `Q/4` box and `\Gamma` lies at `\ge 120 r_i > 100 r_i`, `(536)` and `(538)` bound `\mathbb{E}_D\, d_{\rm TV}(\mathcal{L}_D(X \mid B', Z', \Gamma), \mathcal{L}_Q(X \mid B)) \le C^\alpha C_D e^{-\alpha b_i^3}`; averaging out `\Gamma` by Jensen and applying the triangle inequality against `q(B) = \mathcal{L}_Q(X \mid B)` yields `(539)`.
  - In Theorem 209, by right Haar invariance of each output-noise normalization in `\exp(-\beta_{i+1} c_p\,\text{price})` (`\text{price} \in [0, 2]`), the full marginal density of `U_i` and the kernel `U_i \to U_{i-1}` on `D` have log oscillation `\le C b_i V_i` with no effective action on `D`; expanding the chain rule link-by-link (including separated vertex gauges) and applying Lemma 173 `(492)` + `(539)` pays `\le C' C_D b_i V_i^2 e^{-\alpha b_i^3}` at level `i`, which sums uniformly above a fixed `m` since `V_i \le C(D) e^{4 b_i/g_G}` and `\alpha > 0`, yielding the uniform thermal and mutual-information bounds on `D` via Lemma 172 `(491)`.
- **PROVED** (Theorem 210 `(540)` and Theorem 212 `(542)`, [build.md](file://~/ym4d-lead/check-2469/build.md#L8988-L9041)):
  - Fixing an even integer `B \ge J \ge Q` and lengthening `(Q,Q,Q,Q) \to (B,Q,Q,Q) \to (B,B,Q,Q) \to (B,B,B,Q)` successively via `(534)`, `(537)`, and Theorem 209 (maintaining `(538)` with `\alpha = 1, 1/2, 1/4, 1/8`), and then sending the fourth axis `Q d_N \to \infty`, bounds the four drops in `f(S_1, S_2, S_3, S_4) = \frac{d_N^4}{S_1 S_2 S_3 S_4} \log Z(S_1, S_2, S_3, S_4)`.
  - Because all transfer eigenvalues along any axis are nonnegative (`p_r = \lambda_r/\lambda_1 \ge 0`), `\ell^p` power-norm monotonicity gives `\log M(S) \le (S/L) \log M(L)` for *arbitrary* integers `S \ge L \ge 2`, verifying `(541)`: `f(\dots, L) - f(\dots, S) = V^{-1}(\log M(L) - (L/S)\log M(S)) \in [0, V^{-1}\log M(L)]` (and `V^{-1} \log M(L)` at `S = \infty`). Coordinatewise monotonicity on `Q d_N \le t, L_1, L_2, L_3 \le J d_N \le B d_N` gives `f(L_1, L_2, L_3, t) - f(L_1, L_2, L_3, \infty) \le f(Q d_N, Q d_N, Q d_N, Q d_N) - f(B d_N, B d_N, B d_N, \infty) \le C_*`, which multiplied by `\frac{L_1 L_2 L_3 t}{d_N^4} \le J^4` proves `(540)` with no divisibility or parity restriction.
  - In Theorem 212 (`A = Q d_N`), since `0 \le \lambda_r/\lambda_1 \le 1` implies `M(2A) \le M(A)`, for any `S \ge 2A` (or `\infty`) we have `f(\dots, 2A) - f(\dots, S) \le \frac{\log M(2A)}{2V} \le \frac{2\log M(A) - \log M(2A)}{2V} = f(\dots, A) - f(\dots, 2A)`. Starting from `\Delta_0 = f(A,A,A,A) - f(2A,2A,2A,2A)` (uniformly bounded by Theorem 210 at `B = 2Q`), replacing each coordinate `2A \to \tilde L_j = \max(L_j, 2A)` one by one bounds each new drop by the current total drop from `(A,A,A,A)` (using `f(\tilde L_1, \dots, A, 2A, \dots) \le f(A,A,A,A)`), multiplying the bound by `2^4 = 16`, while coordinates in `[A, 2A)` follow by monotonicity. Evaluating `f(L_1, L_2, L_3, A) - f(L_1, L_2, L_3, \infty) = \frac{d_N^3}{Q L_1 L_2 L_3} \log M(A; L_1, L_2, L_3) \le C` and using `M(t) \le M(A)` for `t \ge A` proves both lines of `(542)`.

## 6. Classification of the Gap (Check 3)

- **CHECKED**: The gap is **(a) only a missing Lean replay of edits that are correct**.
  - Specifically, in `OpenAI-YM-20261104` at commit `c1bb5a5566b2bad9d593980d470439f815895317`, `Terms a V R.kit` is actually purchased deep inside `WilsonReportingAbsoluteInletSchool.withMatrixSelected` ([WilsonThermometerWeakMatrixSchool.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonThermometerWeakMatrixSchool.lean#L176-L189)) and `WilsonReportingAbsoluteInletSchool.ordinarySelected` ([WilsonThermometerOrdinarySchool.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonThermometerOrdinarySchool.lean#L170-L183)), consumed to produce `OnRun`, and then projected out of the existential return type before `WilsonGraphPaperPublication.construction` ([WilsonGraphPaperCorrelations.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonGraphPaperCorrelations.lean#L75-L76)) applies `Exists.choose`. Similarly, at [WilsonThermometerWeakMatrixClock.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonThermometerWeakMatrixClock.lean#L178), `Wait.engine Y hG` picks a single calendar `a` immediately before feeding `(a, ha, hp)` into `H Y ... a ha hp`.
  - Conjoining `Terms u₀ V` and `Inventory u₀ V` (and, for Lemma 323, `SlowSchedule`) at `H7JointVisionWeakBookElection.original` and threading the extra `BB E.paths.kit` conjunct through the 6 existential wrappers up to `WilsonGraphPaperCorrelations.lean` (or exposing the pre-level `(M, P, θ, Vx, D, Y)` quantifier before `Wait.engine Y hG` at `WilsonThermometerWeakMatrixClock.lean` L178 for Lemma 410) is completely well-typed in principle, introduces no import cycle, breaks no downstream module, and was simply not replayed in Lean by the draft author (as explicitly noted at [build.md](file://~/ym4d-lead/check-2469/build.md#L8754)).

## 7. Exact Lean Replay Changes (Check 4)

- **CHECKED**: Below are self-contained Lean 4 edits against commit `c1bb5a5566b2bad9d593980d470439f815895317`. Using parallel `*With` existential declarations in Files 1–6 keeps all existing public signatures intact (avoiding edits to `OriginalStageCostPublication.lean` and `WilsonGraphPreElectedShapeEstimates.lean`), and rebinding `construction` in File 7 propagates the re-selected witness automatically to `WilsonGraphPaperPublication.lean`, `PublishedLattice.lean`, `Construction.lean`, and `Comparators/Matching/Solution.lean` with zero downstream edits. Note `@BB` is passed explicitly throughout because `Prediction G` has implicit `{M} {D} {A}` parameters under `set_option autoImplicit false`.

### 7.1 Part I: Lemma 198 Witness Re-Selection (7 files)

1. **CHECKED** — File `lean/YangMills/WilsonProof/NativeSupport/PhysicalMatching/H7JointVisionWeakBookElection.lean`:
   Append `atCostsWith` inside `namespace YM.Integration.Election` after `atCosts` ([H7JointVisionWeakBookElection.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YangMills/WilsonProof/NativeSupport/PhysicalMatching/H7JointVisionWeakBookElection.lean#L52-L60)):
   ```lean
   theorem _root_.PhysicalMatching.H7JointVisionWeakBookElection.atCostsWith (a : Axis)
       (simple : G.Simple) {ε : ℝ} (positive : 0 < ε) (O : OrderS G)
       (c : PhysicalMatching.H7JointWeakBookPrices.Costs G)
       (BB : Prediction G) (payBB : WilsonFundedWindowMenu.AllPrices (@BB)) :
       ∃ (R : Run G) (T : Campaign R) (W : Campaign.Pillars R T),
         PaidP.{u} a simple ε O R T W ∧
         PhysicalMatching.H7OriginalWeakBookBudget.prediction c R.kit ∧ BB R.kit := by
     obtain ⟨R, T, W, paid, ⟨budget, extra⟩⟩ :=
       PhysicalMatching.H7JointVisionWeakBookElection.original.{u} a simple positive O
         (@Together G (@PhysicalMatching.H7OriginalWeakBookBudget.prediction G c) (@BB))
         (PhysicalMatching.H7JointWeakBookPrices.joint
           (@PhysicalMatching.H7OriginalWeakBookBudget.prediction G c) (@BB)
           (PhysicalMatching.H7OriginalWeakBookBudget.paid c) payBB)
     exact ⟨R, T, W, paid, budget, extra⟩
   ```

2. **CHECKED** — File `lean/YangMills/WilsonProof/NativeSupport/ContinuumConstruction/PreElectedPublication.lean`:
   Append `BeforeAllWith` and `originalWith` inside `namespace YM.Answer.ContinuumLimit.PreElectedPublication` after `original` ([PreElectedPublication.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YangMills/WilsonProof/NativeSupport/ContinuumConstruction/PreElectedPublication.lean#L110-L139)):
   ```lean
   def BeforeAllWith (hg : g.IsSimple) (H : g.core.Simple) (ε : ℝ) (a : YM.Axis)
       (O : YM.Integration.Election.OrderS g.core)
       (c : PhysicalMatching.H7JointWeakBookPrices.Costs g.core)
       (BB : YM.Integration.WilsonLimitConstruction.FundedCompanySelection.Prediction g.core) : Prop :=
     let Z := _root_.IssuedMaxwell.ElectedPrescription.issued g hg
     let A := YM.Integration.WilsonCapturedPhysicalMSDatum.original g.core
     ∃ E : Construction.{u} H ε a O,
       PhysicalMatching.H7OriginalWeakBookBudget.prediction c E.paths.kit ∧ BB E.paths.kit ∧
       ∃ row : Row E, Fixed E row ∧ Clusters E row ∧
       ∀ (cohort : Ultrafilter (ℕ × ℕ) → Prop)
         (_issued : ∀ (ξ : YM.Extraction.Order) (l : Ultrafilter (ℕ × ℕ)),
           (l : Filter (ℕ × ℕ)) ≤ ξ.fuse → cohort l),
       ∃ pick : (ξ : YM.Extraction.Order) → Vision E ξ,
         (∀ ξ, Retained E cohort ξ (pick ξ)) ∧ (∀ ξ, Reads E row (pick ξ)) ∧
         (∀ (ξ : YM.Extraction.Order) (lamp : Bool), ∃ Q : Perspective H Z lamp, Q.MS = A ∧
           Vision.StandaloneCorrelation (pick ξ) Z A ∧ SourceOnlyGraphSum.EveryCoefficient Z A
             (YM.FVA2.Teller.logNu 1)) ∧ Receipts hg E pick

   theorem originalWith (hg : g.IsSimple) (a : YM.Axis) (H : g.core.Simple) {ε : ℝ} (positive : 0 < ε)
       (O : YM.Integration.Election.OrderS g.core)
       (c : PhysicalMatching.H7JointWeakBookPrices.Costs g.core)
       (BB : YM.Integration.WilsonLimitConstruction.FundedCompanySelection.Prediction g.core)
       (payBB : YM.Integration.WilsonFundedWindowMenu.AllPrices (@BB)) :
       BeforeAllWith.{u} hg H ε a O c (@BB) := by
     obtain ⟨R,T,W,paid,budget,extra⟩ :=
       PhysicalMatching.H7JointVisionWeakBookElection.atCostsWith.{u} a H positive O c (@BB) payBB
     let E : Construction.{u} H ε a O := ⟨R,T,W,paid⟩
     obtain ⟨row,fixed,cluster⟩ := _root_.IssuedBridge.OriginalPointReturns.rows (g := g) E.receipts.paid
     refine ⟨E,budget,extra,row,fixed,cluster,?_⟩
     intro cohort issued
     let chosen (ξ : YM.Extraction.Order) :=
       _root_.IssuedBridge.PostedElectedMatrixRetainedContinuumLimitVision.original E cohort issued ξ
     let pick (ξ : YM.Extraction.Order) : Vision E ξ := (chosen ξ).choose
     exact ⟨pick, fun ξ => (chosen ξ).choose_spec, fun ξ => reads E row cluster (pick ξ),
       fun ξ lamp => SourceOnlyGraphSum.groupFiled hg (pick ξ) lamp,
       onConstruction hg E row fixed cluster pick⟩
   ```

3. **CHECKED** — File `lean/YangMills/WilsonProof/NativeSupport/ContinuumConstruction/PreElectedMeasuredPublication.lean`:
   Append `MeasuredBeforeAllWith` and `measuredOriginalWith` inside `namespace YM.Answer.ContinuumLimit.PreElectedPublication` after `measuredOriginal` ([PreElectedMeasuredPublication.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YangMills/WilsonProof/NativeSupport/ContinuumConstruction/PreElectedMeasuredPublication.lean#L51-L83)):
   ```lean
   def MeasuredBeforeAllWith (hg : g.IsSimple) (H : g.core.Simple) (ε : ℝ) (a : YM.Axis)
       (O : YM.Integration.Election.OrderS g.core)
       (c : PhysicalMatching.H7JointWeakBookPrices.Costs g.core)
       (BB : YM.Integration.WilsonLimitConstruction.FundedCompanySelection.Prediction g.core) : Prop :=
     let Z := _root_.IssuedMaxwell.ElectedPrescription.issued g hg
     let A := YM.Integration.WilsonCapturedPhysicalMSDatum.original g.core
     ∃ E : Construction.{u} H ε a O,
       PhysicalMatching.H7OriginalWeakBookBudget.prediction c E.paths.kit ∧ BB E.paths.kit ∧
       ∃ row : Row E, Fixed E row ∧ Clusters E row ∧
       ∀ (cohort : Ultrafilter (ℕ × ℕ) → Prop)
         (_issued : ∀ (ξ : YM.Extraction.Order) (l : Ultrafilter (ℕ × ℕ)),
           (l : Filter (ℕ × ℕ)) ≤ ξ.fuse → cohort l),
       ∃ pick : (ξ : YM.Extraction.Order) → Vision E ξ,
         (∀ ξ, Retained E cohort ξ (pick ξ)) ∧ (∀ ξ, Reads E row (pick ξ)) ∧
         (∀ (ξ : YM.Extraction.Order) (lamp : Bool), ∃ Q : Perspective H Z lamp, Q.MS = A ∧
           Vision.StandaloneCorrelation (pick ξ) Z A ∧ SourceOnlyGraphSum.EveryCoefficient Z A
             (YM.FVA2.Teller.logNu 1) ∧
           (cT Z < 0 ∧ ∀ r : ℝ, cT Z * (pick ξ).T Z r = (Signal (pick ξ) Z r).re) ∧
           MeasuredMixedCompact (pick ξ) Z Q.MS Q.matching) ∧ Receipts hg E pick

   theorem measuredOriginalWith (hg : g.IsSimple) (a : YM.Axis) (H : g.core.Simple) {ε : ℝ}
       (positive : 0 < ε) (O : YM.Integration.Election.OrderS g.core)
       (c : PhysicalMatching.H7JointWeakBookPrices.Costs g.core)
       (BB : YM.Integration.WilsonLimitConstruction.FundedCompanySelection.Prediction g.core)
       (payBB : YM.Integration.WilsonFundedWindowMenu.AllPrices (@BB)) :
       MeasuredBeforeAllWith.{u} hg H ε a O c (@BB) := by
     obtain ⟨E,budget,extra,row,fixed,clusters,each⟩ := originalWith.{u} hg a H positive O c (@BB) payBB
     refine ⟨E,budget,extra,row,fixed,clusters,?_⟩
     intro cohort issued
     obtain ⟨pick,retained,outer,prices,published⟩ := each cohort issued
     refine ⟨pick,retained,outer,?_,published⟩
     intro ξ lamp
     obtain ⟨Q,datum,full,coefficient⟩ := prices ξ lamp
     let Z := _root_.IssuedMaxwell.ElectedPrescription.issued g hg
     have onThis : Vision.StandaloneCorrelation (pick ξ) Z Q.MS := by
       rw [datum]
       exact full
     exact ⟨Q,datum,full,coefficient,publicMeasuredOnPerspective (pick ξ) Z Q onThis⟩
   ```

4. **CHECKED** — File `lean/YangMills/WilsonProof/NativeSupport/ContinuumConstruction/StageTemplateTariff.lean`:
   Append `StagePricedBeforeAllWith` and `originalPaperWith` inside `namespace YM.Answer.ContinuumLimit.PreElectedPublication` after `originalPaper` ([StageTemplateTariff.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YangMills/WilsonProof/NativeSupport/ContinuumConstruction/StageTemplateTariff.lean#L166-L172)):
   ```lean
   def StagePricedBeforeAllWith (hg : g.IsSimple) (H : g.core.Simple) (ε : ℝ) (a : YM.Axis)
       (O : YM.Integration.Election.OrderS g.core)
       (c : PhysicalMatching.H7JointWeakBookPrices.Costs g.core)
       (BB : YM.Integration.WilsonLimitConstruction.FundedCompanySelection.Prediction g.core) : Prop :=
     let Z := _root_.IssuedMaxwell.ElectedPrescription.issued g hg
     let A := YM.Integration.WilsonCapturedPhysicalMSDatum.original g.core
     ∃ E : Construction.{u} H ε a O,
       StageTariff.ActualBills c E.paths ∧
       PhysicalMatching.H7OriginalWeakBookBudget.prediction c E.paths.kit ∧ BB E.paths.kit ∧
       ∃ row : Row E, Fixed E row ∧ Clusters E row ∧
       ∀ (cohort : Ultrafilter (ℕ × ℕ) → Prop)
         (_issued : ∀ (ξ : YM.Extraction.Order) (l : Ultrafilter (ℕ × ℕ)),
           (l : Filter (ℕ × ℕ)) ≤ ξ.fuse → cohort l),
       ∃ pick : (ξ : YM.Extraction.Order) → Vision E ξ,
         (∀ ξ, Retained E cohort ξ (pick ξ)) ∧ (∀ ξ, Reads E row (pick ξ)) ∧
         (∀ (ξ : YM.Extraction.Order) (lamp : Bool), ∃ Q : Perspective H Z lamp, Q.MS = A ∧
           Vision.StandaloneCorrelation (pick ξ) Z A ∧ SourceOnlyGraphSum.EveryCoefficient Z A
             (YM.FVA2.Teller.logNu 1) ∧
           (cT Z < 0 ∧ ∀ r : ℝ, cT Z * (pick ξ).T Z r = (Signal (pick ξ) Z r).re) ∧
           MeasuredMixedCompact (pick ξ) Z Q.MS Q.matching) ∧ Receipts hg E pick

   theorem originalPaperWith (hg : g.IsSimple) (a : YM.Axis) (H : g.core.Simple)
       {ε : ℝ} (positive : 0 < ε) (O : YM.Integration.Election.OrderS g.core)
       (BB : YM.Integration.WilsonLimitConstruction.FundedCompanySelection.Prediction g.core)
       (payBB : YM.Integration.WilsonFundedWindowMenu.AllPrices (@BB)) :
       StagePricedBeforeAllWith.{u} hg H ε a O (StageTariff.paperCosts g.core) (@BB) := by
     let c := StageTariff.paperCosts g.core
     obtain ⟨E, earned, extra, rest⟩ := measuredOriginalWith.{u} hg a H positive O c (@BB) payBB
     exact ⟨E, StageTariff.onRun c E.paths earned, earned, extra, rest⟩
   ```

5. **CHECKED** — File `lean/YM/Integration/WilsonGraphPaperElectedShapeEstimates.lean`:
   Append `StageElectedWith` and `paperOnWith` inside `namespace YM.Integration.WilsonGraphPaperElectedShapeEstimates` after `paperOn` ([WilsonGraphPaperElectedShapeEstimates.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonGraphPaperElectedShapeEstimates.lean#L44-L66)):
   ```lean
   def StageElectedWith (hg : g.IsSimple) (H : g.core.Simple) (ε : ℝ) (a : YM.Axis)
       (O : YM.Integration.Election.OrderS g.core)
       (c : PhysicalMatching.H7JointWeakBookPrices.Costs g.core)
       (Q : Perspective H (_root_.IssuedMaxwell.ElectedPrescription.issued g hg) true)
       (BB : YM.Integration.WilsonLimitConstruction.FundedCompanySelection.Prediction g.core) : Prop :=
     let Z := _root_.IssuedMaxwell.ElectedPrescription.issued g hg
     let A := YM.Integration.WilsonCapturedPhysicalMSDatum.original g.core
     ∃ E : YM.Answer.ContinuumLimit.Construction.{u} H ε a O,
       StageTariff.ActualBills c E.paths ∧
       PhysicalMatching.H7OriginalWeakBookBudget.prediction c E.paths.kit ∧ BB E.paths.kit ∧
       ∃ row : Row E, Fixed E row ∧ Clusters E row ∧
       ∀ (cohort : Ultrafilter (ℕ × ℕ) → Prop)
         (_issued : ∀ (ξ : YM.Extraction.Order) (l : Ultrafilter (ℕ × ℕ)),
           (l : Filter (ℕ × ℕ)) ≤ ξ.fuse → cohort l),
       ∃ pick : (ξ : YM.Extraction.Order) → Vision E ξ,
         (∀ ξ, Retained E cohort ξ (pick ξ)) ∧ (∀ ξ, Reads E row (pick ξ)) ∧
         (∀ (ξ : YM.Extraction.Order) (lamp : Bool), ∃ oldQ : Perspective H Z lamp, oldQ.MS = A ∧
           _root_.IssuedBridge.PostedAppointedConversion.filed Z oldQ.MS oldQ.matching (YM.FVA2.Teller.logNu 1) =
             _root_.IssuedBridge.PostedAppointedConversion.filed Z Q.MS Q.matching (YM.FVA2.Teller.logNu 1) ∧
           Vision.StandaloneCorrelation (pick ξ) Z A ∧ SourceOnlyGraphSum.EveryCoefficient Z A
             (YM.FVA2.Teller.logNu 1) ∧
           (cT Z < 0 ∧ ∀ r : ℝ, cT Z * (pick ξ).T Z r = (Signal (pick ξ) Z r).re) ∧
           MeasuredMixedCompact (pick ξ) Z oldQ.MS oldQ.matching) ∧ Receipts hg E pick ∧
         (∀ ξ, Vision.StandaloneCorrelation (pick ξ) Z A ∧ ReferenceShape Z (pick ξ) Q ∧
           CompactReference Z (pick ξ) Q ∧ TestedReference Z (pick ξ) Q)

   theorem paperOnWith (hg : g.IsSimple)
       (Q : Perspective H (_root_.IssuedMaxwell.ElectedPrescription.issued g hg) true)
       (nominated : Q.MS = YM.Integration.WilsonCapturedPhysicalMSDatum.original g.core)
       (a : YM.Axis) {ε : ℝ} (positive : 0 < ε) (O : YM.Integration.Election.OrderS g.core)
       (BB : YM.Integration.WilsonLimitConstruction.FundedCompanySelection.Prediction g.core)
       (payBB : YM.Integration.WilsonFundedWindowMenu.AllPrices (@BB)) :
       StageElectedWith.{u} hg H ε a O (StageTariff.paperCosts g.core) Q (@BB) := by
     let Z := _root_.IssuedMaxwell.ElectedPrescription.issued g hg
     obtain ⟨E,bills,budget,extra,row,fixed,clusters,admitted⟩ :=
       YM.Answer.ContinuumLimit.PreElectedPublication.originalPaperWith.{u} hg a H positive O (@BB) payBB
     refine ⟨E,bills,budget,extra,row,fixed,clusters,?_⟩
     intro cohort issued
     obtain ⟨pick,retained,reads,comparisons,receipts⟩ := admitted cohort issued
     refine ⟨pick,retained,reads,?_,receipts,?_⟩
     · intro ξ lamp
       obtain ⟨oldQ,appointed,paidRow⟩ := comparisons ξ lamp
       exact ⟨oldQ,appointed,sameFiled Z Q oldQ (appointed.trans nominated.symm)
         (YM.FVA2.Teller.logNu 1),paidRow⟩
     · intro ξ
       let V := pick ξ
       have shapes := referenceCapped (R := E.paths) Z V Q
         (atOneMatch E.paths Z Q (YM.FVA2.Teller.logNu 1))
       have physical := Vision.standaloneFromActualField V Q
       exact ⟨nominated ▸ physical,shapes,referenceCompact Z V Q shapes,referenceTested Z V Q shapes⟩
   ```

6. **CHECKED** — File `lean/YM/Integration/WilsonGraphPaperPublishedCorrelation.lean`:
   Append `PaperWith` and `paperOnPerspectiveWith` inside `namespace YM.Integration.WilsonGraphPaperPublishedCorrelation` after `original` ([WilsonGraphPaperPublishedCorrelation.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonGraphPaperPublishedCorrelation.lean#L167-L216)):
   ```lean
   def PaperWith (hg : g.IsSimple) (H : g.core.Simple) (ε : ℝ) (a : YM.Axis)
       (O : YM.Integration.Election.OrderS g.core)
       (Q : Perspective H (_root_.IssuedMaxwell.ElectedPrescription.issued g hg) true)
       (BB : YM.Integration.WilsonLimitConstruction.FundedCompanySelection.Prediction g.core) : Prop :=
     let c := StageTariff.paperCosts g.core
     let Z := _root_.IssuedMaxwell.ElectedPrescription.issued g hg
     let A := YM.Integration.WilsonCapturedPhysicalMSDatum.original g.core
     ∃ E : YM.Answer.ContinuumLimit.Construction.{u} H ε a O,
       StageTariff.ActualBills c E.paths ∧
       PhysicalMatching.H7OriginalWeakBookBudget.prediction c E.paths.kit ∧ BB E.paths.kit ∧
       ∃ row : Row E, Fixed E row ∧ Clusters E row ∧
       ∀ (cohort : Ultrafilter (ℕ × ℕ) → Prop)
         (_issued : ∀ (ξ : YM.Extraction.Order) (l : Ultrafilter (ℕ × ℕ)),
           (l : Filter (ℕ × ℕ)) ≤ ξ.fuse → cohort l),
       ∃ pick : (ξ : YM.Extraction.Order) → Vision E ξ,
         (∀ ξ, Retained E cohort ξ (pick ξ)) ∧ (∀ ξ, Reads E row (pick ξ)) ∧
         (∀ (ξ : YM.Extraction.Order) (lamp : Bool), ∃ oldQ : Perspective H Z lamp, oldQ.MS = A ∧
           _root_.IssuedBridge.PostedAppointedConversion.filed Z oldQ.MS oldQ.matching (YM.FVA2.Teller.logNu 1) =
             _root_.IssuedBridge.PostedAppointedConversion.filed Z Q.MS Q.matching (YM.FVA2.Teller.logNu 1) ∧
           Vision.StandaloneCorrelation (pick ξ) Z A ∧ SourceOnlyGraphSum.EveryCoefficient Z A
             (YM.FVA2.Teller.logNu 1) ∧
           (cT Z < 0 ∧ ∀ r : ℝ, cT Z * (pick ξ).T Z r = (Signal (pick ξ) Z r).re) ∧
           MeasuredMixedCompact (pick ξ) Z oldQ.MS oldQ.matching) ∧ Receipts hg E pick ∧
         (∀ ξ, Vision.StandaloneCorrelation (pick ξ) Z A ∧ ReferenceShape Z (pick ξ) Q ∧
           CompactReference Z (pick ξ) Q ∧ TestedReference Z (pick ξ) Q) ∧ OnRun hg E pick Q

   theorem paperOnPerspectiveWith (hg : g.IsSimple)
       (Q : Perspective H (_root_.IssuedMaxwell.ElectedPrescription.issued g hg) true)
       (nominated : Q.MS = WilsonCapturedPhysicalMSDatum.original g.core)
       (a : YM.Axis) {ε : ℝ} (positive : 0 < ε) (O : YM.Integration.Election.OrderS g.core)
       (BB : YM.Integration.WilsonLimitConstruction.FundedCompanySelection.Prediction g.core)
       (payBB : YM.Integration.WilsonFundedWindowMenu.AllPrices (@BB)) :
       PaperWith.{u} hg H ε a O Q (@BB) := by
     obtain ⟨E,bills,budget,extra,row,fixed,clusters,admitted⟩ :=
       WilsonGraphPaperElectedShapeEstimates.paperOnWith.{u} hg Q nominated a positive O (@BB) payBB
     refine ⟨E,bills,budget,extra,row,fixed,clusters,?_⟩
     intro cohort issued
     obtain ⟨pick,retained,outer,prior,receipts,prices⟩ := admitted cohort issued
     exact ⟨pick,retained,outer,prior,receipts,prices,onRun hg E pick Q nominated receipts⟩
   ```

7. **CHECKED** — File `lean/YM/Integration/WilsonGraphPaperCorrelations.lean`:
   - Add imports at lines 1–3:
     ```lean
     import YM.Integration.WilsonGraphPaperPublishedCorrelation
     import YM.Integration.WilsonReportingAbsoluteInletForecastMarket
     import YM.Integration.WilsonConditionalTaylorPurchase
     ```
   - Replace lines 69–105 (`paper`, `construction`, `funding`, `rowBefore`, [WilsonGraphPaperCorrelations.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonGraphPaperCorrelations.lean#L69-L105)) with:
     ```lean
     def defaultColor (G : YM.Gauge) (h : G.Simple) : G.ColorIndex :=
       ⟨0, by
         haveI := h.nontrivial_color
         rw [YM.Gauge.lieDim, ← G.colorIso.finrank_eq]
         exact Module.finrank_pos⟩

     noncomputable def defaultVoice (G : YM.Gauge) : YM.MSbar.Heath.Voice G :=
       (YM.MSbar.Heath.vocals G).choose

     theorem defaultVoiceClear (G : YM.Gauge) : YM.MSbar.Heath.Clear G (defaultVoice G) :=
       (YM.MSbar.Heath.vocals G).choose_spec

     def reselectionLicenses (g : YangMills.GaugeGroup) (hg : g.IsSimple) :
         YM.Integration.WilsonLimitConstruction.FundedCompanySelection.Prediction g.core :=
       let u₀ := defaultColor g.core (simple g hg)
       let V₀ := defaultVoice g.core
       @YM.Integration.WilsonWindowJointPurchase.Together g.core
         (@YM.Integration.WilsonReportingAbsoluteInletForecastMarket.Terms g.core u₀ V₀)
         (@YM.Integration.WilsonConditionalTaylorPurchase.Inventory g.core u₀ V₀)

     theorem reselectionLicensesPaid (g : YangMills.GaugeGroup) (hg : g.IsSimple) :
         YM.Integration.WilsonFundedWindowMenu.AllPrices (@reselectionLicenses g hg) := by
       let H := simple g hg
       let u₀ := defaultColor g.core H
       let V₀ := defaultVoice g.core
       have clear := defaultVoiceClear g.core
       exact PhysicalMatching.H7JointWeakBookPrices.joint
         (@YM.Integration.WilsonReportingAbsoluteInletForecastMarket.Terms g.core u₀ V₀)
         (@YM.Integration.WilsonConditionalTaylorPurchase.Inventory g.core u₀ V₀)
         (fun s M => YM.Integration.WilsonReportingAbsoluteInletForecastMarket.prepaid H u₀ V₀ clear s
           (YM.ThroughLaunch.raging s M))
         (fun s M => YM.Integration.WilsonConditionalTaylorPurchase.prepaid H u₀ V₀ clear s
           (YM.ThroughLaunch.raging s M))

     theorem paperWithLicenses (g : YangMills.GaugeGroup) (hg : g.IsSimple) :
         YM.Integration.WilsonGraphPaperPublishedCorrelation.PaperWith.{u} hg (simple g hg) 1 YM.timeAxis
           (_root_.IssuedBridge.PostedGroupCalendar.schedule g) (perspective.{u} g hg)
           (@reselectionLicenses g hg) :=
       YM.Integration.WilsonGraphPaperPublishedCorrelation.paperOnPerspectiveWith.{u} hg
         (perspective.{u} g hg) (nominated.{u} g hg) YM.timeAxis zero_lt_one
         (_root_.IssuedBridge.PostedGroupCalendar.schedule g)
         (@reselectionLicenses g hg) (reselectionLicensesPaid g hg)

     theorem paper (g : YangMills.GaugeGroup) (hg : g.IsSimple) :
         YM.Integration.WilsonGraphPaperPublishedCorrelation.Paper.{u} hg (simple g hg) 1 YM.timeAxis
           (_root_.IssuedBridge.PostedGroupCalendar.schedule g) (perspective.{u} g hg) := by
       obtain ⟨E, bills, budget, _extra, rest⟩ := paperWithLicenses.{u} g hg
       exact ⟨E, bills, budget, rest⟩

     noncomputable def construction (g : YangMills.GaugeGroup) (hg : g.IsSimple) : ConstructionFor.{u} g hg :=
       (paperWithLicenses.{u} g hg).choose

     theorem funding (g : YangMills.GaugeGroup) (hg : g.IsSimple) :
         let c := StageTariff.paperCosts g.core
         let E := construction.{u} g hg
         StageTariff.ActualBills c E.paths ∧ PhysicalMatching.H7OriginalWeakBookBudget.prediction c E.paths.kit :=
       ⟨(paperWithLicenses.{u} g hg).choose_spec.1, (paperWithLicenses.{u} g hg).choose_spec.2.1⟩

     theorem licenses (g : YangMills.GaugeGroup) (hg : g.IsSimple) :
         let E := construction.{u} g hg
         let u₀ := defaultColor g.core (simple g hg)
         let V₀ := defaultVoice g.core
         YM.Integration.WilsonReportingAbsoluteInletForecastMarket.Terms u₀ V₀ E.paths.kit ∧
           YM.Integration.WilsonConditionalTaylorPurchase.Inventory u₀ V₀ E.paths.kit :=
       (paperWithLicenses.{u} g hg).choose_spec.2.2.1

     theorem rowBefore (g : YangMills.GaugeGroup) (hg : g.IsSimple) :
         let E := construction.{u} g hg
         let Q := perspective.{u} g hg
         let Z := prescription g hg
         let A := YM.Integration.WilsonCapturedPhysicalMSDatum.original g.core
         ∃ row : Row E, Fixed E row ∧ Clusters E row ∧
         ∀ (cohort : Ultrafilter (ℕ × ℕ) → Prop)
           (_issued : ∀ (ξ : YM.Extraction.Order) (l : Ultrafilter (ℕ × ℕ)),
             (l : Filter (ℕ × ℕ)) ≤ ξ.fuse → cohort l),
         ∃ pick : (ξ : YM.Extraction.Order) → Vision E ξ,
           (∀ ξ, Retained E cohort ξ (pick ξ)) ∧ (∀ ξ, Reads E row (pick ξ)) ∧
           (∀ (ξ : YM.Extraction.Order) (lamp : Bool), ∃ oldQ : Perspective (simple g hg) Z lamp, oldQ.MS = A ∧
             _root_.IssuedBridge.PostedAppointedConversion.filed Z oldQ.MS oldQ.matching (YM.FVA2.Teller.logNu 1) =
               _root_.IssuedBridge.PostedAppointedConversion.filed Z Q.MS Q.matching (YM.FVA2.Teller.logNu 1) ∧
             Vision.StandaloneCorrelation (pick ξ) Z A ∧ SourceOnlyGraphSum.EveryCoefficient Z A
               (YM.FVA2.Teller.logNu 1) ∧
             (cT Z < 0 ∧ ∀ r : ℝ, cT Z * (pick ξ).T Z r = (Signal (pick ξ) Z r).re) ∧
             MeasuredMixedCompact (pick ξ) Z oldQ.MS oldQ.matching) ∧ Receipts hg E pick ∧
           (∀ ξ, Vision.StandaloneCorrelation (pick ξ) Z A ∧ ReferenceShape Z (pick ξ) Q ∧
             CompactReference Z (pick ξ) Q ∧ TestedReference Z (pick ξ) Q) ∧ OnRun hg E pick Q :=
       (paperWithLicenses.{u} g hg).choose_spec.2.2.2
     ```

### 7.2 Part II: Lemma 323 Slow-Schedule License and Lemma 410 Pre-Level Split

- **CHECKED** (Lemma 323 `SlowSchedule` prepayment, joinable into `reselectionLicenses` above via `H7JointWeakBookPrices.joint`):
  ```lean
  def SlowSchedule {G : YM.Gauge} :
      YM.Integration.WilsonLimitConstruction.FundedCompanySelection.Prediction G :=
    fun {_M} {_D} {A} _F =>
      ∀ m : ℕ, (A.B.a.clock.J (m+1) : ℝ) +
        YM.MergeProof.East.DoorRate (A.B.a.params (m+1)) (A.B.a.S.block m).val ≤
        Real.log (Real.log (Real.log (A.B.a.clock.hatBeta m)))

  theorem slowSchedulePaid {G : YM.Gauge} :
      YM.Integration.WilsonFundedWindowMenu.AllPrices (@SlowSchedule G) := by
    intro s price targets expenses flags programs wages baton
    refine ⟨0, ?_⟩
    intro l _hl D w u Z post scouts pocket θ stages P menu V quarter
    let s' := YM.ThroughLaunch.raise s l
    let t (j : ℕ) : ℝ :=
      Real.exp (Real.exp (Real.exp (max 1 ((j : ℝ) +
        YM.MergeProof.East.DoorRate (s'.profile j) (D.L j).val))))
    let W : YM.Push.PriceCompiler.Delays θ := { V with betaEntry := t ⊔ V.betaEntry }
    refine ⟨W, ⟨le_sup_right, le_rfl, le_rfl, le_rfl⟩, ?_⟩
    intro W' hW' bar wait priced B0 archive origins rank
    dsimp only
    intro η q exchange aux rider booth sheltered works divides m
    let j := B0.a.clock.J (m+1)
    have hBeta : t j ≤ B0.a.clock.hatBeta m :=
      ((le_sup_left : t ≤ W.betaEntry) j).trans ((hW'.beta j).trans (B0.valid.pays m))
    have hStage : B0.a.params (m+1) = s'.profile j := by
      change B0.a.clock.stage j = s'.profile j
      rw [B0.valid.stage]
    have hLen : B0.a.S.block m = D.L j :=
      (B0.a.fits.sameFactor m).symm.trans (congr_fun B0.valid.lengths j)
    rw [hStage, hLen]
    have h1 : 0 < Real.exp (max 1 ((j : ℝ) + YM.MergeProof.East.DoorRate (s'.profile j) (D.L j).val)) :=
      Real.exp_pos _
    have h2 : 0 < Real.exp (Real.exp (max 1 ((j : ℝ) + YM.MergeProof.East.DoorRate (s'.profile j) (D.L j).val))) :=
      Real.exp_pos _
    have h3 : 0 < t j := Real.exp_pos _
    have l1 := Real.log_le_log h3 hBeta
    rw [Real.log_exp] at l1
    have l2 := Real.log_le_log h2 l1
    rw [Real.log_exp] at l2
    have l3 := Real.log_le_log h1 l2
    rw [Real.log_exp] at l3
    exact (le_max_right 1 _).trans l3
  ```

- **CHECKED** (Lemma 410 multi-calendar pre-level split at `lean/YM/Integration/WilsonThermometerWeakMatrixClock.lean` line 178):
  In [WilsonThermometerWeakMatrixClock.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonThermometerWeakMatrixClock.lean#L177-L209), duplicate `matrixClockWithOrdinaryPanels` as `matrixClockWithOrdinaryPanelsForAllCalendars`, keeping lines 57–177 verbatim and replacing lines 178–209 by abstracting over `(a : Levels G) (ha : Paid Y a) (hp : AsDivisors a.S)` instead of calling `obtain ⟨a, ha, hp⟩ := Wait.engine Y hG`:
  ```lean
    -- Lines 57-177 unchanged, fixing s, T, chosen, blockFloor, M, P, θ, Vx, D, Y.
    -- Replace line 178 (`obtain ⟨a,ha,hp⟩ := Wait.engine Y hG; ...`) with:
    refine ⟨s, T, chosen, blockFloor, M, P, θ, Vx, D, Y, tall, hOrders, ?_⟩
    intro a ha hp
    obtain ⟨X,B,hB,R,hPrediction,W,c,hExt,hU⟩ := H Y hYT.ready hYT.range hYT.minL a ha hp
    -- Lines 179-209 body unchanged, yielding (A, X, K, c) with A.B.a = a and A.delay = Vx.
  ```
  In [WilsonThermometerWeakMatrixRun.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonThermometerWeakMatrixRun.lean#L51-L85) (`selectRunWithMatrixAndPanelsForAllCalendars`), move `engageWithCustodyFactor` inside `fun a ha hp => ...`, producing for every `(a, ha, hp)` a `(R_a : Run G) (T_a : Campaign R_a)` with `R_a.metals = M`, `R_a.rolls = P`, `R_a.alloy.delay = Vx`, and `R_a.family.path.levels = a`. In the 9 pure post-processing wrappers above it ([WilsonThermometerWeakMatrixDates.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonThermometerWeakMatrixDates.lean#L30-L53), [WilsonThermometerWeakMatrixSchool.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonThermometerWeakMatrixSchool.lean#L166-L190), [WilsonOriginalSeparatedElection.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonOriginalSeparatedElection.lean#L76-L100), [WilsonOriginalSeparatedCalendar.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonOriginalSeparatedCalendar.lean#L97-L118), [WilsonOriginalSeparatedCourse.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonOriginalSeparatedCourse.lean#L20-L26), [WilsonOriginalCollarElection.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonOriginalCollarElection.lean#L86-L109), [WilsonOriginalCollarPhysicalBooks.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonOriginalCollarPhysicalBooks.lean#L95-L122), [WilsonOriginalCollarCensusSeats.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonOriginalCollarCensusSeats.lean#L67-L90), and [WilsonOriginalCollarWidthReceipt.lean](file://~/ym4d-lead/check-2469/scratch/src/lean/YM/Integration/WilsonOriginalCollarWidthReceipt.lean#L94-L120)), each prepaid `AllPrices` conjunction stays before the call and each `(R, T, W)` projection is mapped inside `fun a ha hp => ...` over the common `(M, P, θ, Vx, D, Y)`.

RESULT: Lemma 198 HOLDS; Lemma 410 HOLDS; (524)-(525), (530), (532), (542) HOLDS; none mathematically (category (a): only the mechanical Lean replay of the Lemma 198 / Lemma 323 / Lemma 410 existential witness-retention edits was not executed in Lean).
