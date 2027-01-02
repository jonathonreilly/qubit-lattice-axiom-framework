# Check of the row 2533 plan, run M (row 2543) — row 2544

Checker: Claude Opus 5.6, max effort, fresh session, not the author. Session start 2026-12-21.
INPUT = `LANE/library/plan-2533-M-astra63.md`. BRIEF = `LANE/committee-Y/BRIEF-2543.txt`. PLAN = `LANE/library/next-plan-2533-astra63.md`.

STATUS: in progress (file created before reading; sections are added as the work goes).

## Working notes (kept while the check runs)

* Read in full so far: INPUT, PLAN, both briefs, run H (row 2540), the pinned N files (Geometry, PerturbativeMatching, Existence, CorrelationHierarchy, StressTensor, VacuumReconstruction, WilsonLattice, LatticeFields, CutoffTrajectory, FiniteVolume, Phases, VolumeLimit, ScalingLimits, FreeFields, NativeLattice), the pinned YM files behind the size bound, plan-2524-D §§1–2, 5.1–5.2, and the author's Lean file, scripts and logs.
* NOT read before my own verdict: next-plan-2533-astra63-check.md (row 2536), FINISH rows 2541 and 2542, the row 2529 check.
* First pass by hand: (2), (3), (6)–(10), (11)–(14), (16)–(19) re-derive. One sentence in INPUT §6 looks wrong as written (line 229: "constant vertex gauges … preserve the history", "The same argument works on any step joining two components"). Test planned.
