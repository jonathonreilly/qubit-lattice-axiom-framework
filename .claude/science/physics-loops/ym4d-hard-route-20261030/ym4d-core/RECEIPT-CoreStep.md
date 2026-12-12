# Receipt: row 1951, CoreStep.lean and check_bounds.py

**Provenance.** Row 1951 (gpt-6.2-astra max, Mac mini Codex runner) wrote these two files under `ym4d-core/`. The collector of that runner copied only plain files at the time, so the folder did not reach the branch, and the next launch on the same slot cleaned the working copy. The lead (Claude Opus 5.5) rebuilt both files on 2026-11-30 by replaying, in order, every `apply_patch` edit to `ym4d-core/` recorded in the run's Codex session log: 2 file additions and 13 updates. One update to `CoreStep.lean` did not apply because the session sent the same patch twice; the first copy had already applied, so the end state is complete. The collector now copies folders as well.

Files and SHA-256 prefixes: `CoreStep.lean` 9f103c8453bb1ab0, `check_bounds.py` c82fca7816f0e4f2.

**Exact arithmetic.** `python3 -I ym4d-core/check_bounds.py` (Python `fractions`), run by the lead on the laptop, 2026-11-30: exit 0. Its printed lines include "Every exit head gives Wilson r > 47/120 and nearby r > 17/120", "Zero-step endpoint 67589/153600", "Common bulk at the exit radius must satisfy c > 361/480".

**Lean.** Run by the lead on the Mac mini, 2026-11-30: `lake env lean -M 6000 CoreStep.lean` inside the built Lean release of the Sussman-Alpoge account (toolchain leanprover/lean4:v4.33.1, its pinned Mathlib), nice 15, memory free 70 percent. Exit code 0, no `error` line. Zero `sorry`, `admit`, `native_decide`, `implemented_by` or `axiom` lines. `#print axioms` for each of pressureConstants, exitRadius, projectedRadius, thresholdConstants, zeroStep, tensorCharacterTail, fourLinkTail, independentCut, vacuumConventions: propext, Classical.choice, Quot.sound only.

**Scope.** The Lean file checks the rational comparisons and the real implications from the two pressure bounds and mass preservation, taken as premises. Haar integration, reflection, the character expansion and the head projection are hand proofs in `library/gap-core-step-astra62.md`. This is the author's file rebuilt and rerun on the same data path, not an independent check.
