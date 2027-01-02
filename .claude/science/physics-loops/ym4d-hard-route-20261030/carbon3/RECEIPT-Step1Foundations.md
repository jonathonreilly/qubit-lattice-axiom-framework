# Lean receipt: carbon3/Step1Foundations.lean

Run on the Mac mini, Lean 4.36.0, `lean -M 6000`, 2026-11-29T18:02:12Z (date -u).

**Carbon's file as written FAILED** (rc=1, two errors, `sorryAx` in `#print axioms`):

1. Line 63: `decide` proved `GhostChecks` FALSE. The file summed `sumGhost 14` (indices 1..14). The set $(\mathbb Z/2)^4\setminus\{0\}$ has 15 elements. Exact recomputation: indices 1..14 give 107/4608; indices 1..15 give 865/36864, the value Theorem 3.1 states. So the note's number is right and the Lean encoding had an off-by-one. The Python mirror `verify_step4_lean_mirror.py` did not catch it.
2. Line 156: `omega` cannot unfold `nTimes 0` in the base case of `nTimes_mono`.

**Lead fix (Claude Opus 5.5), two edits only:** `sumGhost 14` → `sumGhost 15` on lines 57–59; line 156 `| zero => omega` → `| zero => exact Int.le_refl 0`.

**Fixed file:** rc=0, peak 0.43 GB. `#print axioms Carbon3.Step1Foundations.step1Foundations`: [propext, Quot.sound]. No `native_decide`, no `sorry`.

Scope: this file checks finite arithmetic and discrete skeleton lemmas behind the note. It does not check the analytic theorems of library/gap-step1-carbon.md. Those are under the Opus check, row 1875.
