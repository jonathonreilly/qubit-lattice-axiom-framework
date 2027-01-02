# Receipt: row 1934, WrapSplit.lean

File `WrapSplit.lean`, SHA-256 prefix 79e6b3ad255cd401. It imports Mathlib only. The lead copied it byte for byte from the Mac mini worker checkout. The source has no `sorry`, `admit`, `native_decide`, `implemented_by` or `axiom` (the only match is the header comment that says so).

- Author run (row 1934): one compile on the Mac mini, 08:35Z to 08:36Z, exit code 0.
- Lead rerun (2026-11-30, Mac mini): `lake env lean -R <src> WrapSplit.lean` inside the built Lean release of the Sussman–Alpöge account (Lean 4.33.1, its compiled Mathlib), nice 15. Exit code 0.

Axiom report from the lead rerun:

```
'YM4DWrap.sup_lower' depends on axioms: [propext, Classical.choice, Quot.sound]
'YM4DWrap.sup_upper' depends on axioms: [propext, Classical.choice, Quot.sound]
'YM4DWrap.sum_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'YM4DWrap.split' depends on axioms: [propext, Classical.choice, Quot.sound]
'YM4DWrap.h_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]
'YM4DWrap.cub' depends on axioms: [propext, Classical.choice, Quot.sound]
'YM4DWrap.cubSeed' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Scope: the file checks only the abstract measure comparison of Theorem W and Corollary W-cub. It does not check the inputs (REP), (POS), (LOC), (BD), (BD-B) or (GEO), nor the link from `cubSeed` to `CubicSeedAlong`. Same machine and kernel as the author, so this is a reproduction, not an independent derivation.
