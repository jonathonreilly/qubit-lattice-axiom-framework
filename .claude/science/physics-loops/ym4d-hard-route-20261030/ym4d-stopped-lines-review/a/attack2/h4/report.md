# H4: "one new Lean file instead of edits to the release" (row 2471)

Independent referee report, 2026-12-23. Status: final.
**[C]** = I checked it myself (read the source text, or ran a script or Lean). **[R]** = I only read somebody's statement.

Short names: REL = `_releases/OpenAI-YM-20261104/lean/`, INT = `REL/YM/Integration/`,
H7 = `REL/YangMills/WilsonProof/NativeSupport/PhysicalMatching/H7JointVisionWeakBookElection.lean`,
SCHOOL = `INT/WilsonThermometerWeakMatrixSchool.lean`, CLOCK = `INT/WilsonThermometerWeakMatrixClock.lean`,
BUILD = `record/ym4d-fresh-attack-astra63/build.md`, OLD = `record/ym4d-lean-replay-astra63/`, LIB = `record/library/`,
HAND = `LIB/check-witness-reselection-carbon.md` (row 2469), CYM = `work/outside/nov15-text/cym.txt`.

## Verdict: correct with changes, and worth little

The core survives. The types fit, both file counts are right, and "do not edit the release" is good advice: the old plan
would recompile 2,349 files (OLD`report-start.md` L11), a new file none of those. But:

1. **It is not new.** BUILD already feeds these conditions to both theorems: to `original` in L8746-8752 (Lemma 198) and
   L12289-12294 (Lemma 323), to `withMatrix` in L36457 (Lemma 1103). The Lean text is written too, but never compiled:
   HAND section 7 (from L156), and OLD`draft-proposed.patch` L16-110 (status "no Lean verdict", OLD`replay.md` L478).
2. **There is a cheaper theorem.** `select` (`INT/WilsonConditionalTaylorPosterior.lean` L86-100) already returns a run with
   `Inventory`, the main condition of Lemma 198, and has a free slot for more. The release's price theorem
   `INT/WilsonConditionalTaylorThreshold.lean` L19-61 covers Lemma 323. Import set 16,846 files instead of 22,396 or 27,837.
3. **"Recompiles none of them" hides a cost.** Nothing already built is built again. But `original` needs 27,837 files and the
   old build finished at most 26,436, so at least 1,401 files must still be compiled for the first time. For `withMatrix` the
   logs leave it open (1,670 files not shown as built).
4. **It leaves out the part that somebody uses:** the freedom to change the calendar after the common choices (Lemmas 410,
   411, 1072, 1103). The slot does not give this (section 1.5). The recommendation should say so.
5. **The matching conclusions do not need "a longer chain of new files".** They need a longer chain of theorems, which is
   already drafted; by reading, one new file can hold it. The price is the import set: 36,915 files, nearly the whole release.
6. **The existing text must be repaired first.** It uses three names that do not exist (section 6).

Worth: a kernel check of a step that two hand checks found correct (HAND L7-8; `LIB/opus56-free-b.md` L965-970) and that the
public text itself allows, on a run without the matching conclusions. No line of the live plan waits for it. I would not do it now.

## 1. Do the types fit? Yes

### 1.1 The two theorems [C]
- `withMatrix` (SCHOOL L23-32): inputs `cap`, `mono`, `hG`, `hε`, a `Supply G claim`, then `(p : Prediction G)` and
  `(credit : AllPrices p)`. Output `∃ R T W, … ∧ (claim R.kit ∧ p R.kit) ∧ … ∧ FundedOriginalProperties hG ε W ∧ …`.
  A `Supply` must be handed in as well. The existing one is in `INT/WilsonPositionProgramNestedElection.lean`, used in
  `INT/WilsonOriginalSeparatedElection.lean` L88-92. This explains the 22,400.
- `original` (H7 L27-29): inputs `(BB : Prediction G) (payBB : AllPrices BB)`. Output `∃ R T W, PaidP … ∧ BB R.kit`.

### 1.2 The exact form of the extra condition [C]
- `Prediction G := {M : Metals G} → {D : Rolls M.p} → {A : Alloy M D} → Roost.Factor A → Prop`
  (`INT/WilsonLimitConstruction/FundedCompanySelection.lean` L23-24): any statement about the finished factor.
- `AllPrices p := ∀ s T, Prepared p s (raging s T)` (`INT/WilsonFundedWindowMenu.lean` L66), `Prepared` = L27-48.

| Step | Chosen here | Paid here? |
|---|---|---|
| 0 | the condition p, before everything else | |
| 1 | sheet s (kernel, orders per stage), map price T, targets, expenses, programs, baton | |
| 2 | **∃ floor u for the block lengths**, then ∀ l ≥ u | yes |
| 3 | block lengths D, register, scouts, protection θ, post costs P, menu, first delays V | |
| 4 | **∃ delays W ≥ V**, then ∀ W' ≥ W | yes |
| 5 | ∀ starting coupling (`Bar`), waits and least period (`Wait`), calendar, periods, refinement levels (`Directed`), rest | no |
| 6 | the tuned bare couplings (`Run`, `REL/YM/FullVolume/Cross.lean` L30-41) | cannot be mentioned |

So p may speak about every level m and every period i. But it must be secured by a floor that knows step 1 and by delays that
know steps 1 to 3, whatever is chosen in step 5.

### 1.3 The three conditions in the same variables [C]
- `Terms u V` (`INT/WilsonReportingAbsoluteInletForecastMarket.lean` L23-27): `Reports M.K M.p M.O A.B.a ∧
  Load M.K M.p.kernel M.O A.B.a u V ∧ (∀ j, hatBeta (j+1) ≤ 2 * hatBeta j) ∧ (∀ j per, hatW (hatBeta j)^4 ≤ side j per)
  ∧ Hoard F.shape A.delay`.
- `Inventory u V` (`INT/WilsonConditionalTaylorPurchase.lean` L24-25): `M.O = chart G ∧ packetInvoice … ∧ vacuumInvoice …`.
- `SlowSchedule` (HAND L500-505; BUILD (509) at L8423 is the same sum, `DoorRate` in `REL/YM/RG12SharpGram/Weak/Panels.lean`
  L43): `∀ m, J (m+1) + DoorRate (params (m+1)) (block m) ≤ log (log (log (hatBeta m)))`.

**None depends on data chosen later.** For the first two the release proves `Prepared … s price` for every sheet and price
(`prepaid`, L29-48 and L29-53), so `AllPrices` is one line. The release writes that line itself (SCHOOL L177-178, and L98 of
the file with `select`). For the third the bill of stage j is `exp exp exp (max 1 (j + DoorRate (profile j) (L j)))`: steps 1
and 3 only. It goes into `betaEntry`, and `pays` (`REL/YM/Price/Intent.lean` L154) turns it into a bound at every level. The
colour u and the voice V are fixed before the call (`vocals`, `REL/YM/MSbar/Sat/Probe.lean` L25).

**Two conditions are enough.** `vacuumInvoice` (`INT/FVA1Physical/Round2/VacuumInvoice.lean` L24-27) contains all five parts
of `Terms` (`Estate`, `REL/YM/MSbar/Ballet/Bequest.lean` L24-30, and `Hoard`) once the orders grow, and they grow on every
run (VacuumInvoice L58-62). So `Inventory` implies `Terms`. I compared the types and proved this step in the model.

### 1.4 Lean test [C]
`lean/Model.lean` compiles with Lean 4.36: exit 0, no error, no `sorry`, standard axioms only (`lean/Model.log`). It copies the
structures and the quantifier order, with abstract data types. Proved there: `joint`; `selector` (the selection theorem, from a
construction with the same order of choices); `slowPaid`; `slow_of_fare` (Lemma 323 is one case of the release's own price
theorem); `termsPaid`, `inventoryPaid` (the release's two proofs, repeated from inputs of the same shape);
`terms_of_inventory`; `one_file` (one run with all three). A toy world shows that the hypotheses can be met.
Limits: Mathlib is not available here, so the real file is not compiled. The side premises of `Prepared` (L29-30, L34, L37,
L39-40, L43-46) are left out, which only makes paying harder.

### 1.5 What the slot does not give [C]
- The calendar is picked after the slot, by `Wait.engine` in CLOCK L178. In the toy world no prepaid condition can prescribe
  even its second entry (`calendar_not_payable`), nor put a ceiling on the coupling (`coupling_ceiling_not_payable`).
- Lemma 410 says that after the common choices "any Levels satisfying Paid … may be used" (BUILD L14795). I see no way to get
  this through the slot. It needs a copy of the clock proof that stops inside L178 (BUILD L14801). The model has this
  version (`all_calendars`); it works with the same slot.
- That copy is already drafted, not compiled: OLD`draft-proposed.patch` L576-1080.

## 2. Is it already delivered by the release? Lemma 198 yes, Lemma 323 almost [C]

- `select` returns `more R.kit ∧ Inventory u V R.kit ∧ … ∧ FundedOriginalProperties …`. Its comment says "Select alongside any
  other prepaid physical data". The same with more output: `INT/WilsonPosteriorProjectionRootedSchedule.lean` L30-40,
  `INT/WilsonSelectedMarkedHistory.lean` L29-34, `INT/WilsonPhysicalMarkedDefectSelectedHistory.lean` L51-56. The last one
  also has `purchased` (L79-82), with no free input at all. So on a plain run Lemma 198 needs no new proof, only a call.
- The release feeds `Terms` for all colours into the slot of its own main chain and has `money : Terms a V R.kit` in hand
  (SCHOOL L176-188). `original` runs through this step (`INT/WilsonOriginalSeparatedElection.lean` L89). The final
  statement just does not report it.
- Lemma 323: no triple logarithm occurs in the release (text search). The general tool does: `Paid fare` with its `prepaid`
  accepts **any** fee of price, two neighbouring stages, patch and kernel. With the fee
  `fun _ _ H P _ => exp (exp (exp (max 1 (P.J + DoorRate H P.L.val))))` only three logarithms remain. This text is my
  proposal and is not compiled.
- None of these theorems returns the matched family. Like `withMatrix`, they return a plain run.

## 3. Does anybody need it?

### 3.1 Later lines, rows 2472 to 2590 [C: script `scripts/users.py`, then the lines named here]
- 68 of these rows, or their notes, match a search for the November or matched family (an upper bound; I did not open all).
  Those I opened take it as an assumption, for example `LIB/plan-F-reopened-astra63.md` L16,
  `LIB/plan-B-astra63-check.md` L642-644, `LIB/plan-A-astra63-check.md` L33.
- The briefs of the live plan rule a replay out: `LIB/next-plan-2583-astra63.md` L195 ("No base replay"), L201 ("No replay
  of the construction"). Earlier plans too: `LIB/next-plan-2524-astra63.md` L121, `LIB/next-plan-2579-astra63.md` L167.
  `record/committee-Y/opus/index.md` L81-82 postpones it until a crux form is proved on that family.
- **Two places want a replay, and both want more than this file gives.**
  (a) Theorem S of row 2570: "Finish the Lean replay … and extend it to Lemmas 1072 and 1103" (`LIB/opus56-free-b.md` L1315).
  It uses two auxiliary families on the lattices of one matched family (L1052-1053), which is the calendar freedom. Its
  referee calls this the most exposed input (`record/ym4d-opus56-free/b/ref4/report.md` L22). The log says that Theorem S is
  unchecked and that nothing in the live plan uses it (`record/FINISH.md` L2678).
  (b) A checker says that milestone MS2 needs "H2 replayed" (`LIB/check-astra-thread-tr42-fable.md` L385). H2 includes the
  companion calendars and the matched run (`LIB/check-cube-test-reduction-carbon.md` L15, L87).
- An opposite wish exists: finish the replay on the old build (`record/committee-Y/carbon/index.md` L19).

### 3.2 The public November text already allows the re-selection [C, pages checked by script]
- §16.1, p. 194 (CYM L11663-11666): the schedule is fixed first, "allowing a finite list of additional requirements at each
  smoothing index".
- p. 196 (L11780-11788): "Every finite list of such conditions at j holds once β_{m−1} exceeds a finite entrance threshold,
  which may use neighboring L-values." This is exactly the kind of condition in Lemma 323. "Each plateau can be extended to
  meet the additional finite requirements": this is the substance of Lemma 410.
- §19, p. 217 (L13085-13091): the additional conditions go "into the schedule at every level and uniformly across cutoff
  depths". Also §34, p. 340 (L20374) and §48, p. 400 and 402 (L23710-23715, L23840-23843).
- §94, p. 758 (L43768-43777): "one Wilson family on which the finite requirements of all five parts hold simultaneously". So
  in the text the freedom holds **together with** the matching conclusions, which the recommended file cannot offer.
- §64.1, p. 531 (L31231-31240): norms are registered "before the block and coupling choices", then an order-p formula for
  adjacent couplings. This is the text's own form of (524). I did not look for a counterpart of (525).
- Caveat: the freedom stands in the proof, not in the statement of Theorem 4.2 (L1204). The exact form "every calendar with
  `Paid` and `AsDivisors`" is not in the text.

### 3.3 Is a replay then worth anything?
Only as a certificate. If somebody wants to say in public "this step is checked by the kernel", hand checks and the text are no
substitute. For research decisions it changes nothing, and it does not touch the construction itself.

## 4. File counts [C: own script `scripts/closure.py`, Mathlib not counted]

| Route | Files | Not shown as built in the old logs |
|---|---|---|
| `withMatrix`, own `Supply` still to be written | 20,841 | 179 |
| `withMatrix` with the existing `Supply` (recommended) | **22,396** | 1,670 |
| `original` (recommended) | **27,837** | 3,949 |
| `select` + `DoorRate`, enough for Lemmas 198 and 323 (with `Terms` by name: 16,855) | **16,846** | 0 (9) |
| clock and run files + the three conditions (Lemma 410, own `Supply`; with the existing one 18,381) | 16,824 | 24 (1,515) |
| everything drafted, with matching (`WilsonGraphPaperCorrelations`) | 36,915 | 13,013 |

- The three conditions add no file to the first three routes. Where they overlap, my counts equal those of the old replay
  (OLD`commands.md` L2800-2814).
- "Not shown as built" is an upper bound: I took every module that the logs name as built, plus its imports (23,907 files).
- Old build: 26,012 successes and no source change (OLD`checkpoint.md` L5), plus at most 424 direct ones
  (OLD`report-start.md` L22). So the matching route needs at least 10,479 files that were never compiled.
- Old pace: 26,012 files in about 23 hours. At that pace a cold start takes roughly 15 h for `select`, 20 h for `withMatrix`,
  25 h for `original`, 33 h for the matching route.

## 5. What the recommendation should say instead

"Do nothing now. The step has two hand checks, and the public text allows it. If a compiled statement is ever needed, write one
new file and do not edit the release. (a) Lemmas 198 and 323 on a plain run: call `select` with the price theorem, about
30 lines, 16,846 files; by the logs all of them were built. (b) For Theorem S: put the calendar part of the old draft into one
file. (c) For the matched family: put the whole draft into one file that imports `WilsonGraphPaperCorrelations`, 36,915 files."
Only (b) has a customer, and that customer is an unchecked note.

Why one file is enough for (b) and (c) [C, by reading]: in the draft 17 of the 18 touched files only gain declarations. The 18th
loses 7 lines, because it redefines `construction` (`scripts/patchstat.py`); a new file gives the new witness a new name. Only a
private helper (CLOCK L25-33) and one local instance (`StageTemplateTariff.lean` L22) have to be repeated.

"Only if the old build folder still exists" is a fair test of cost, not a reason to do it. The source checkout existed on
2026-12-19 (`LIB/plan-S-astra63-check.md` L16). I did not look; the folder is outside the area I may read.

## 6. Errors found, and what I could not settle

**I found an error**
- In the recommendation: point 5 of the verdict is wrong, point 3 is misleading, point 4 is an omission.
- In HAND, in text marked CHECKED: `YM.ThroughLaunch.raging` (L437, L439), `YM.ThroughLaunch.raise` (L512) and
  `YM.Push.PriceCompiler.Delays` (L516) do not exist. The release declares `YM.PhysicalNext.ThroughLaunch.raging`
  (`REL/YM/FullVolume/Roll/Fiscal.lean` L12, L18), `YM.PhysicalNext.ThroughLaunch.raise`
  (`REL/YM/PhysicalNext/UNMASKED_THROUGH_LAUNCH/Merchant.lean` L30, L36) and `YM.RG.Supply.Delays` (`REL/YM/Price/Intent.lean`
  L17, L115). The old draft repeats them (L48, L50, L66, L70); its author suspected only the last (OLD`checkpoint.md` L13).
  Easy to repair, no mathematics involved, but the text does not compile as printed. `lean/Names.lean` shows the failure.
- In `record/committee-Y/carbon/index.md` L19: "17,810-module" build. The logs say 26,012.

**I could not settle**
- Whether the real new file compiles, for any route. I compared types and tested the logic in the model.
- The Lean proofs below the statements I quote. I read statements, definitions and the proofs named above, not their inputs.
- Whether all 22,396 files of the `withMatrix` route were built.
- Whether the calendar draft is right in detail. I read it and saw no wrong step, but it is about 500 lines without a compile.
- Theorem S beyond the passages quoted.

Files here: `lean/` (model, log, name test), `scripts/`, `counts*.txt`. A short probe file was in /tmp for a moment by mistake and
is deleted. Nothing else outside this folder was changed; nothing was posted.
