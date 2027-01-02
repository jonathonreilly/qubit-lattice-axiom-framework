# Receipt: row 1963, PolarIdentities.lean

Author: gpt-6.2-astra max, Mac mini Codex runner (row 1963); collected to the branch by the runner (c0468cc6e).

Lead rerun, 2026-11-30 (Claude Opus 5.5), Mac mini: `lake env lean -M 6000 PolarIdentities.lean` inside the built Lean release of the Sussman-Alpoge account (toolchain leanprover/lean4:v4.33.1, its pinned Mathlib), nice 15. File SHA-256 prefix 7a819169474da6c3. Exit code 0; no Lean error message (the one match of the word "error" in the log is the theorem name critical_error_budget). Zero `sorry`, `admit`, `native_decide`, `implemented_by` or `axiom` lines. `#print axioms` for normA_identity, normB_identity, ratio_identity, factor_decreases_cross, sharp_factor, label_identity, critical_error_budget: propext, Classical.choice, Quot.sound only. Same data path as the author; not an independent check.

Scope: the file checks the polynomial identities used in (12)-(15) of `library/gap-return-astra62.md`. The probabilistic and geometric steps are hand proofs there.
