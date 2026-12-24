# running notes (scratch)
- slowSchedulePaid: patch line ~ (draft-proposed.patch, WilsonGraphPaperCorrelations hunk) uses YM.Push.PriceCompiler.Delays; only decl named Delays in whole release: YM/Price/Intent.lean:115 in namespace YM.RG.Supply (line 19). No export / alias. => unknown identifier, certain failure. Trivial fix. checkpoint.md:13 suspected it.
- reselectionLicenses: implicit lambda; 85-90 %, untested
- clock files: read all 11 hunks; names Paid, AsDivisors ok (YM.RG.Supply, Intent.lean:145, Pane/Divisors.lean:21); structure copies ok by reading
- defaultColor: precedent YM/MS/Class/PairDetect.lean:27-28 OK
- Heath.vocals precedent OK (WilsonReportingAbsoluteInletSchool.lean:77)
- ForAllCalendars stops at WilsonOriginalCollarWidthReceipt; no declaration links it to construction/matchedRun; Lemma 410 (FA 14795-14803) "Only the original calendar needs the final matching conclusions" => base must share data with companions; not delivered by patch
- Lemma 1072 (FA 35490ff): needs minLength = 0 through ~18 more files + Divisors changes; Lemma 1103 (36452): auxiliary constructions with altered auction; Lemma 1104 programs
- Theorem S (library/opus56-free-b.md): statement L1023; inputs 12.2 L1036-1060: (I1) = (2366) FA L36815, (2393) L37287, Lemma 1129 L37324; (I2) = Lemma 1104 L36469 "most exposed input" (L1052); (I3) = FA §713-724.
  (a),(b), upper bound of (c) use only (I1) (sec 12.3); lower bound of (c) uses (I2),(I3).
  L18 "PROVED GIVEN ... not checked in Lean"; L976 "Still missing: a Lean replay of the edits behind Lemmas 198, 410, 1072 and 1103, and a check of the public construction itself"; L1256-1262 weak points; L1315 "What I would do next (i) Finish the Lean replay..." = same recommendation, already on file.
- FA (2397) Theorem 1130 L37346: gap uniform in refinement for family starting at B: only needs Lemma 1072-type family; (2406) L37469 uses Lemma 1104.
- Lemma 1072 proof: changes in Post, Fares, Snow, Postsale, Brigade, Possible, Voucher, Panels, Gran, Commerce, Shacks, State, Road, Panels(RG12SharpGram/Weak), Clock, Plateau, Slender, Cover, Divisors + clock file L63-82, L171.
- Lemma 1072 extension: 19 files named in FA 35500-35513 (Post, Fares, Snow, Postsale, Brigade, Possible, Voucher, WeakMatrixPanels, Gran, Commerce, Shacks, State, Road, RG12SharpGram/Weak Panels/Clock/Plateau, SharpGram/Dense Slender/Cover, Pane/Divisors). Editing in place: union of dependents = 25,313 of 37,657 (lemma1072.py). vs 2,349 for the patch.
- plan 2498: next-plan-astra63.md:41 "ahead of a cold build or a second review" ; "differs from ... prioritizing replay now" => replay explicitly deferred; :46 "Use the reselected matched Wilson family"; :120, :146.
- plan 2583: next-plan-2583-astra63.md:73 "Take one published matched run, its reselected family", "assuming the inputs for gap research, with no verification or replay"; R uses none of November (plan-2583-R-astra63-check.md:31).
- build folder: plan-S-astra63-check.md:15-17 git checkout ~/ym4d-runs/lean-replay-2471/release on the Mini existed at row 2507 (18-19 Dec).
