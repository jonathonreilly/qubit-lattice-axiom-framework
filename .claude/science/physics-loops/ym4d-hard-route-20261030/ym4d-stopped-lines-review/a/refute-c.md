# Hostile referee report on "Finish the Lean replay of the November edits"

Written 2026-12-23 by one referee, by reading and by small scripts over the source files. No Lean was run (no `lean`, `lake` or `elan` on the path). Nothing outside `review-a/` was looked at. `review.md` and the other files in `work/` were not opened.

**Labels.** VERIFIED: I saw it in the file at the cited line, or computed it from the release sources with the script named. NOT VERIFIED: my own judgement or inference, or something the files do not settle; then I say what would settle it.

**Short names of files.**

| Name | File |
|---|---|
| LOG | `record/FINISH.md` (line number, then row number) |
| FA | `record/ym4d-fresh-attack-astra63/build.md` |
| JOB | the folder `record/ym4d-lean-replay-astra63/` |
| PATCH | `JOB/draft-proposed.patch` |
| CHECK-2469 | `record/library/check-witness-reselection-carbon.md` (hand check of the edits; also the source of the Lean text of the first seven files) |
| FREE-B | `record/library/opus56-free-b.md` (row 2570b, Theorem S) |
| REF5 | `record/ym4d-opus56-free/b/ref5/report.md` |
| NOV | `_releases/OpenAI-YM-20261104/lean/` |

## Verdict

**Keep with corrections, at low priority. The next step (C3) has to be replaced, and the value claim (C4) has to be reduced.**

What survives:

- Nobody has compiled the edits, in row 2471 or later. VERIFIED (section C1).
- The patch applies cleanly; 2,349 files depend on the 18 changed ones; 11,645 baseline files are missing. VERIFIED (section C3).
- The plans of rows 2514 to 2579 do not rest on the edits. VERIFIED by a word scan of their 18 plan and check files (0 hits).
- The work does not move the main problem. VERIFIED as the record's own statement (LOG 2678).

What falls:

- **The patch does not compile as it stands.** One declaration uses a type name that does not exist in the release, and an earlier one very probably fails too. Both sit in a file that can be compiled only after 36,914 others.
- **"Extend the patch to Lemmas 1072, 1103, 1104" is not an extension.** The first two need new Lean statements, and Lemma 1072 alone reaches into 19 further files; the third is not an edit at all.
- **"Certified" is wrong.** A successful compile would confirm how one family is chosen. The gap on the small torus would still rest on long hand proofs.
- **The need is low.** No dependent is blocked by the missing compile (dependents table).
- **There is a cheaper route.** One new Lean file, without editing any release file, gives most of what is wanted (section "Cheaper route").

If the old build folder is gone, I would drop the item: a cold build of the release is not worth it for this purpose. NOT VERIFIED whether it still exists. To settle it, look on this machine for `(SSD)/Mac Storage/Work/Codex/ym4d/lean-replay-2471/` (path seen in JOB/commands.md:8235; I was not allowed to look). The last sign of life in the record is a git checkout in that folder at the time of row 2507 (`record/library/plan-S-astra63-check.md`:15-17). VERIFIED.

**Two quick checks that I could not do, and that decide a lot:**

1. Does the old build folder still exist, with its `_out/` folder and its compiled files? One directory listing on this machine settles it.
2. Does the four-line Lean test in the section "The first declaration likely to fail" compile? Any Lean 4 settles it in seconds.

## Corrections

### C1. What the edits are, and that nobody compiled them

1. The core is right. JOB/replay.md:478 calls the drafts "initial drafts with **no Lean verdict**"; JOB/checkpoint.md:5 says "26,012 successes … no source changes yet"; LOG 2577 (row 2469) says "compiled by no one yet"; LOG 2578 (row 2471) says "STOPPED … not DONE". A search of LOG 2572 to 2698 and of `record/library/` found no compile, no replacement and no explicit abandonment. FREE-B:1053 says the same: "Nobody has compiled the edits". VERIFIED.
2. FA describes the edits in prose only (FA:8754, "Nor do I claim a new Lean replay"). The Lean text of the first seven files and of the schedule condition comes from row 2469 (CHECK-2469:419-541); the Lean text for "all calendars" comes from row 2471 itself (PATCH:293-1078). VERIFIED.
3. Lemma 1104 is not an edit. It is a hand argument about calendars and bare couplings (FA:36469-36478). Two of the record's own lists of missing Lean work leave it out (FREE-B:976, FREE-B:1315); FREE-B:1052 includes it. VERIFIED.
4. Lemma 411 (FA:14805) is missing from the list. It builds the companion calendars and needs a version of the release's `Wait.engine` for a prescribed calendar (NOV `YM/PhysicalNext/RG_NEXT_COMPLETE_REPEATABLE_NONLINEAR_STEP/Pane/Divisors.lean`:26-135). Lemma 1072 builds on it (FA:35516). It is not in the patch. VERIFIED.
5. C1 leaves out that the edits have been checked by hand, by models other than their author (gpt-6.3-astra). Row 2469 (Gemini 4 Carbon) checked Lemmas 198, 323, 410, 411 and 502 against the sources, with the outcome "only a missing Lean replay of edits that are correct" (CHECK-2469:7-9, 62 and its last line). Lemmas 1072, 1103 and 1104 were read twice by Claude Opus 5.6, by the author of row 2570b and by one of its referees, with no failing step (FREE-B:961-976, REF5:65, 89, 121, 201-215). The log does not accept these last readings as the project's check (LOG 2678). VERIFIED.

### C2. What rests on the edits

6. The four dependents named are right, but only one is a live line of work, plan 2583; it uses theorems of row 2453 as inputs. Two dependents are missing: the reduction checked in row 2468 (LOG 2576) and the pressure criterion of row 2480 (LOG 2588; `record/library/check-november-pressure-carbon.md`:151). VERIFIED.
7. The record allows this dependence. The plans of rows 2498 and 2583 take the family as a named input ("It suffices to work conditional on explicitly named upstream construction results", `record/library/next-plan-astra63.md`:120, 146; "with no verification or replay of the construction", `record/library/next-plan-2583-astra63.md`:73). Rule 12(b) of the project lets reductions run ahead unchecked and asks for one check before an endpoint moves (LOG 69). VERIFIED.

### C3. The next step

8. The patch applies cleanly: `git apply --check` on a scratch copy of the 18 files passes (1,009 lines added, 7 removed). VERIFIED. **But it does not compile;** see the next section.
9. The count of missing files is right (37,657 − 26,012 = 11,645, JOB/checkpoint.md:5, 12). VERIFIED. But 3.54 seconds is not a recorded speed. JOB/checkpoint.md:12 says "Renewed budget at 07:54 UTC ~3.54s per remaining required module". VERIFIED. I read this as the time left until the deadline divided by the files left; that is NOT VERIFIED (the time logs of the old folder would settle it). The average speed that the record does show is 3.2 s per file (568 files at 19:15 UTC on 15 December, JOB/commands.md:13265; 26,012 at 17:51 UTC on 16 December, JOB/checkpoint.md:5). VERIFIED, my division. So 11.5 hours is the right order, but a lower bound: the files compiled last had about 34,000 imports, and each cold start took more than three minutes (JOB/replay.md:872, 907, 921). VERIFIED.
10. The baseline needs the old folder's own tools, not only its outputs. The job used a self-made compiler front end (last version 25) under a limit of about 4.5 GB; stock Lean did not fit into the job's limit of 4,600 MiB with all of Mathlib imported (JOB/commands.md:30498), and seven files needed special treatment (JOB/checkpoint.md:7). The front end is not in the record. JOB/replay.md:38 adds that a stock run "over the whole graph has not been performed". VERIFIED.
11. 2,349 is the right count of dependents (my script `work/refute-c/closure.py`; the job's own table agrees, JOB/commands.md:25287-25310). But recompiling them is the job's protocol, not a logical need: in 17 of the 18 files the patch only appends new declarations. Only `NOV/YM/Integration/WilsonGraphPaperCorrelations.lean` changes existing ones, and 121 files depend on it (that file included). VERIFIED.
12. The patch covers Lemmas 198 and 323 and only half of Lemma 410. The word `ForAllCalendars` occurs in the 11 calendar files and in none of the seven others; the chain ends at `WilsonOriginalCollarWidthReceipt.originalForAllCalendars` (PATCH:431) and is never joined to the published construction. Lemma 410 wants the base calendar to keep the matching conclusions while the companions share its data (FA:14795-14803). VERIFIED.
13. "Extend the patch to Lemmas 1072, 1103, 1104" is new work.
    - The patch fixes the starting value inside the existential (`D : Bar Vx` in PATCH:818-826), and the release fixes the first stage at 4 (NOV `YM/Integration/WilsonThermometerWeakMatrixClock.lean`:64) and takes the starting value at line 171. Lemma 1072 needs a first stage of at least 12, every large starting value, and a minimum length that stays exactly 0 (FA:35490-35516).
    - The proof names 19 further release files. Their lemmas about waits state only `minLength ≤`, not equality, so FA wants the equality added to each (FA:35498). Editing these files in place makes 25,313 files recompile (my script `work/refute-c/lemma1072.py`).
    - Lemma 1103 also changes the auctions and enlarges the block floor of the base construction (FA:36457-36463).
    - So the "all calendars" statements would have to be restated, not extended.
    VERIFIED.
14. C3 leaves out the file `ReplayClaims.lean`, which the job had written to draw (524), (525) and (532) from the two new licences (JOB/commands.md:22911-23041, 25457-25587; JOB/checkpoint.md:15). It is not part of the patch. Without it a successful compile certifies only the three selection conditions, not the estimates used later. VERIFIED.
15. The recommendation is not new, and the record is divided on it. VERIFIED:
    - For: FREE-B:1315 ("Finish the Lean replay of row 2471 and extend it to Lemmas 1072 and 1103"). Also `record/committee-Y/carbon/index.md`:19: resume row 2471 on its existing build folder if row 2480 confirms Theorem 1731, and "Do **not** launch a cold 37,657-module rebuild from scratch". Row 2480 did return HOLDS on it (LOG 2588; on the added condition of strict weakening the log says the check was not independent), but no later row resumes the job.
    - Against: `record/committee-Y/opus/index.md`:81-82 lists the replay under "Not briefed … before a crux form is proved on that family". `record/library/next-plan-astra63.md`:41 differs from "prioritizing replay now".

### C4. The value

16. "Certified" is wrong. A compile with `ReplayClaims.lean` would confirm the choice of the family and (524), (525), (532). Everything from there to a gap stays a hand proof: FA §§61-67, 74-80, 127-130, 609-664 and 713-724, and sections 12.3 to 12.5 of FREE-B. VERIFIED (FREE-B:961-976, 1023-1060).
17. The equation to check for a gap is (2397) in Theorem 1130 (FA:37344), with (2396) as input. (2406) is a sharper statement (the exact limit 2π/n of the first excited level). Its proof also uses §§651, 652, 660 and 661 (FA:37445-37473). REF5 read §§653 to 659 and found that (2396) and Theorem 1130 hold (REF5:117-119), but it did not read §§650 to 652 nor anything after §659 (REF5:326-328). VERIFIED.
18. (2397) and (2406) hold only for states without electric flux along the long circle (FA:37381). Flux sectors need Theorem S, which was read by one referee of the author's own model. LOG 2678 says NOT CHECKED, "not the check of this lane", and "nothing in the live plan (row 2583) uses these claims". VERIFIED.
19. Theorem S does need the edits, but mostly ones that are not in the patch. From the patch it can reuse the three conditions and their payment proofs (Lemmas 198 and 323). Its input (I1) needs auxiliary families of the kind of Lemma 1072; (I2) needs Lemmas 1103 and 1104 and is called "the most exposed input" (FREE-B:1041-1053). Parts (a), (b) and the upper bound in (c) are proved from (I1) (FREE-B:1058-1076); the lower bound on the string tension also needs (I2) and (I3) (FREE-B:1052, 1253). FA:36454 says that the auxiliary families need "no assertion about a continuum field", and FA:36457 builds them by reworking the proof behind the theorem `withMatrix`, not from the published construction. VERIFIED. So the chain of `…With` declarations in the first seven files matters for Theorem S only if one also wants its lattices to be those of the published theory. NOT VERIFIED, my reading.
20. Still missing for the small-torus statement after a successful compile: Lean text for Lemmas 411, 1072 and 1103 (nobody has written any); an independent check of the hand proofs in item 16, including §§651, 652, 660 and 661; a check of Theorem S; and a check of the public construction itself (FREE-B:976). Limits that stay in any case: SU(n) with a primitive twist, small windows of one family only, a very large starting value (REF5:317-319), and no continuum theory constructed (FREE-B:1035). VERIFIED.
21. One point in favour that C4 does not mention: I found no completed local build of the *unmodified* November release in LOG 2400 to 2698. The plans that use the release cite it as not replayed (for example LOG 2576). Finishing the baseline would close that. VERIFIED for the rows searched.

## The first declaration likely to fail

Both failures are in `NOV/YM/Integration/WilsonGraphPaperCorrelations.lean`, the first hunk of the patch. This file needs 36,914 other files first (JOB/commands.md, table at 25287-25310). VERIFIED. So with the plan of C3 the error shows up only after about 98 percent of the release is compiled.

**1. Very likely the first: `reselectionLicenses`, PATCH:30-36** (same text in `draft-part1.patch`:30 and CHECK-2469:419-425).

```lean
def reselectionLicenses (g …) (hg …) : …Prediction g.core :=
  let u₀ := …
  let V₀ := …
  @…Together g.core (@…Terms g.core u₀ V₀) (@…Inventory g.core u₀ V₀)
```

- `Prediction G` is a function type with three implicit arguments in front (NOV `YM/Integration/WilsonLimitConstruction/FundedCompanySelection.lean`:23). VERIFIED.
- When Lean meets a term at such a type it introduces the implicit arguments by itself, unless the term starts with `@`, `fun {…}`, `by` or a hole. A term that starts with `let` is not exempt. Then `@Together …`, which still has the three arguments open, does not fit the expected type. NOT VERIFIED: this is my knowledge of Lean, not a run.
- The release never writes such a `let`: of 168 terms given at this type, 113 start with `fun`, 28 with `@`, 27 with a plain application, none with `let` (script `work/refute-c/letpred2.py`). VERIFIED.
- Repair: remove the `@` in front of the outer `Together` and its argument `g.core`, or remove the two `let`s.
- Test in a few seconds on any Lean 4, with no project files. If `bad` compiles, I am wrong here:

```lean
abbrev P := {n : Nat} → Fin n → Prop
def both (p q : P) : P := fun {_} F => p F ∧ q F
def A (k : Nat) : P := fun {_} _ => k = k
def bad (k : Nat) : P := let u := k; @both (@A u) (@A u)
```

**2. Certain: `slowSchedulePaid`, PATCH:61.** Line 70 uses the type `YM.Push.PriceCompiler.Delays`. The release has exactly one declaration called `Delays`, in `NOV/YM/Price/Intent.lean`:115, namespace `YM.RG.Supply`, and no alias or export of it. The statement of the theorem is fine, its proof does not compile. The job suspected this ("suspected YM.RG.Supply.Delays", JOB/checkpoint.md:13) but the patch keeps the wrong name. VERIFIED. Repair: write `YM.RG.Supply.Delays`.

One error makes Lean reject the whole file. So the new `construction` (PATCH:136) is not available, and none of the 120 files above it can be built.

**The rest, by reading only (NOT VERIFIED by Lean):** I found no other failing step. With the name corrected, the proof of `slowSchedulePaid` goes through line by line, and `WilsonWindowReportingPace.prepaid` is a working model for it. In the parallel `…With` declarations and in the calendar versions, each new statement is delivered by its proof: they are copies of the old proofs with one more component carried along. Lower files should therefore compile before the two failures above.

**Which of the 18 files I read.** All 18 hunks of the patch: complete.

| Release source | Read |
|---|---|
| `WilsonGraphPaperCorrelations`, `WilsonGraphPaperElectedShapeEstimates`, `H7JointVisionWeakBookElection`, `PreElectedPublication`, `PreElectedMeasuredPublication`, `WilsonThermometerWeakMatrixClock`, `…Run`, `…Dates`, `…School`, `WilsonOriginalSeparatedCourse` | fully |
| `WilsonGraphPaperPublishedCorrelation` (1-30, 140-220), `StageTemplateTariff` (100-175) | in part |
| `WilsonOriginalSeparatedElection`, `…SeparatedCalendar`, `…CollarElection`, `…CollarPhysicalBooks`, `…CollarCensusSeats`, `…CollarWidthReceipt` | the theorem that the patch copies, not the rest |

## Cheaper route if any

**Yes: one new file, no edits.** Two theorems of the release already accept any extra condition that is paid in advance:

- `H7JointVisionWeakBookElection.original` (its file, lines 27-30) returns a run together with the extra condition;
- `WilsonReportingAbsoluteInletSimultaneous.withMatrix` (NOV `YM/Integration/WilsonThermometerWeakMatrixSchool.lean`:23-36) does the same lower down. It needs a "supply" argument, and `WilsonEmittedNestedPurchase.funded` (NOV `YM/Integration/WilsonEmittedNestedPurchase.lean`:22) provides one for every simple group.

(524) and (525) are then available, because `WilsonReportingAbsoluteInletForecastCanonical.course` (line 23) and `WilsonUniformUnmarkedTensorRows.bounded` (line 97) are stated for every run. VERIFIED for the statements. FA:8739-8752 and FREE-B:970 describe the same choice.

| Route | Files needed (of 37,657) | Release files recompiled | Gives |
|---|---|---|---|
| `slowSchedulePaid` alone in a new file | 5,485 | 0 | early test of the certain failure |
| New file on `withMatrix` | 22,420 | 0 | a run with all three conditions and (524), (525), (532) |
| New file on the election theorem | 27,838 | 0 | the same, plus the receipts of the published construction |
| New files with the parallel `…With` chain | about 36,920 | 0 | the same, with the matching conclusions |
| C3 as proposed | 37,657 | 2,349 | after repairs: the same, plus the public theorems on the new choice |

The counts are import closures from my scripts `chk4.py`, `chk5.py`, `chk6.py` in `work/refute-c/`, plus the new file. VERIFIED. How many of these files are already among the 26,012 compiled ones is NOT VERIFIED; a listing of the old build folder would show it.

- The "all calendars" theorem can go into the same new file. It must repeat one private lemma of the clock file (`joinMatrixNumericalRequests`, lines 26-36). A new file with the `…With` chain must repeat one local setting (`StageTemplateTariff.lean`:22). No other declaration of the patch uses a private name (script `work/refute-c/privs.py`). VERIFIED.
- For the small torus, write the versions of Lemmas 1072 and 1103 as new lemmas in new files, with "minimum length equals 0" in their statements. Then nothing in the release is recompiled. NOT VERIFIED that this is short; it is about 19 lemma chains.
- **A hand proof is already enough for the uses in the plans.** By the project's amended rule, one check by a model other than the author suffices (LOG 2599, row 2491), and row 2469 is that check for Lemmas 198, 323, 410 and 411. For Lemmas 1072, 1103 and 1104 one regular check is still open (correction 5). VERIFIED.
- **For one fixed tuning period no edit seems necessary at all.** Lemma 198 enters the uniform heat counts (540), (542) only through (530), which compares *different* tuning periods (FA:8812-8816, 8884-8894). For the published family itself FA has Corollary 185 (FA:8412) and Theorem 203, "in the matched family of §67, or that of Lemma 198" (FA:8866). The live plan lets the tuning period grow, so it does use (530) (`record/library/next-plan-2583-astra63.md`:73). NOT VERIFIED: this is my reading of these lines, nobody has written it out.

## Dependents table

Status is taken from the log up to LOG 2698 (23 December). All places VERIFIED.

| Dependent | Where the dependence is stated or used | Status |
|---|---|---|
| Row 2453, theorems on the re-selected family | FA:8812 (Thm 201), 8884 (204), 8990 (210), 9025 (212), 12287 (Lemma 323), 14795 (410), 26662 (794), 52501 (3459), 55119 (1731) | Hand results. The run stopped on 16 December and was not resumed (LOG 2561). Used as named inputs. |
| Row 2468, reduction to the cube test (not in C2) | LOG 2576; `library/check-cube-test-reduction-carbon.md`:15, 87, 166-167, 251 | Conditional on the edits, which it calls a gap; row 2469 answered it by hand. |
| Row 2480, pressure criterion (not in C2) | LOG 2588; `library/check-november-pressure-carbon.md`:151 | Holds given the named inputs. Used by plans 2498 and 2583. |
| Plan 2498, line A | `library/next-plan-astra63.md`:46, 120; `plan-A-astra63.md`:39; `plan-A-astra63-check.md`:33, 35, 162, 171; LOG 2609 | Open and parked. Blocked by (A) itself, not by the replay. |
| Plan 2498, line B | `library/next-plan-astra63.md`:146; `plan-B-astra63.md`:17; `plan-B-astra63-check.md`:632; LOG 2611 | Open and parked. Blocked by its estimate (44). |
| Plan 2498, line F | `library/next-plan-astra63.md`:166; `plan-F-astra63.md`:19, 21, 613; `plan-F-reopened-astra63.md`:16; LOG 2617, 2620-2622 | Open and parked, "no further F allocation". |
| Plan 2583 | `library/next-plan-2583-astra63.md`:73, 151, 201; check `library/next-plan-2583-astra63-check.md`:136-142, 388, 454 | **Alive.** Part X is running (LOG 2695), part R is being tried again (LOG 2697). R uses nothing from November (`library/plan-2583-R-astra63-check.md`:31). X and the final implication take the family as a named input. |
| Theorem S, row 2570b | FREE-B:982, 1037-1060; LOG 2678 | Not checked. Not used by any live plan. |

Lines A, B and F are parked, not dead: LOG 2696 (row 2588) reopened stopped lines for review, and row 2590 (LOG 2698) is reviewing them now. VERIFIED.

**Does anybody need the compile now?** No. The only live user is plan 2583, its texts ask for "No replay of the construction", and its open estimates R, X and H would stay open. The compile starts to matter if one of these lines comes close to a proof, or if a result on the matched family is to be made public.

## Not read

- No Lean run of any kind. The old build folder was not inspected.
- JOB/commands.md: only the parts found by searching (37,596 lines). JOB/replay.md: read in parts. Its linked logs are not in the record.
- FA: only the cited lines and their proofs. I did not re-derive any estimate. FA §§609-664 and 713-724 were not checked by me.
- FREE-B: sections 11, 12.1, 12.2 and the list of next steps. The proof of Theorem S (12.3 to 12.5) was not checked.
- REF5: about two thirds. The report of referee 4, the only outside reading of Theorem S, was not read.
- LOG: rows 2466 to 2590 by word search, with the cited rows read in full or in long extracts. Earlier rows only by search from line 2380.
- Other rows that touch the re-selected family (for example 2470, 2473, 2474, 2476) were not followed one by one.
- The seven files of the patch's first part and the clock files were read as text. Whether every implicit argument and `open` resolves is a question only Lean can answer.
