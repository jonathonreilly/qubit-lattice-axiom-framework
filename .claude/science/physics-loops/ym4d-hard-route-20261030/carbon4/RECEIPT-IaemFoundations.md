# Lean receipt: carbon4/IaemFoundations.lean

Run on the Mac mini, Lean 4.36.0 (arm64-apple-darwin24.6.0, commit 611c117bfaf7), command `lean -M 6000 IaemFoundations.lean` under `/usr/bin/time -l`, 2026-11-29T19:02:03Z (date -u). One Lean process at a time; memory free was 70% before each run.

**Carbon's file as written (Google Gemini) FAILED** (rc=1, 11 errors, `sorryAx` in `#print axioms`). SHA-256 of the file as written: `a4e7a8f76b47ebc8305a7388c5aad1b8d38fba39cdae9d7ee7927d6f302a456e`.

1. Lines 109, 117, 123, 137 (two `omega` calls), 155 (two), 177, 185, 198: `omega` failed. Each goal held `Int.ofNat n` terms. `omega` treats `Int.ofNat n` as an opaque atom. It does not read it as the cast `↑n`, so it lost every link between those atoms and the Nat facts in context.
2. Line 271: `decide +kernel` failed with "failed to synthesize `Decidable IaemAndQuaternionChecks`". The proposition is an 18-part conjunction whose parts are themselves conjunctions. Whole-proposition instance synthesis failed. Each of the 18 parts is decidable on its own.

No statement was found false. Every theorem now closes with its original statement.

**Lead fix (Claude Opus 5.5), tactic lines only.** No `def`, theorem statement or constant changed. No `sorry`, `axiom`, `admit`, `native_decide` or Mathlib. Line numbers refer to the file as written.

| Line | Old tactic | New tactic |
|---|---|---|
| 109 (`altStep_even`) | `omega` | `simp only [Int.ofNat_eq_natCast]` then `omega` |
| 117 (`altStep_odd`) | `omega` | `simp only [Int.ofNat_eq_natCast]` then `omega` |
| 123 (`altStep_nonneg`) | `omega` | `simp only [Int.ofNat_eq_natCast]` then `omega` |
| 137 (`altStep_hasAverageSlope`) | `exact ⟨by omega, by omega⟩` | `simp only [Int.ofNat_eq_natCast]` then `exact ⟨by omega, by omega⟩` |
| 155 (`altStep_odd_in_recordCutoffs`) | `exact ⟨by omega, by omega⟩` | `simp only [Int.ofNat_eq_natCast]` then `exact ⟨by omega, by omega⟩` |
| 177 (`signedStep_even`) | `omega` | `simp only [Int.ofNat_eq_natCast]` then `omega` |
| 185 (`signedStep_odd`) | `omega` | `simp only [Int.ofNat_eq_natCast]` then `omega` |
| 198 (`signedStep_odd_in_recordCutoffs`) | `omega` | `simp only [Int.ofNat_eq_natCast]` then `omega` |
| 271 (`iaem_and_quat_checked`) | `by decide +kernel` | `by refine ⟨?_, …, ?_⟩ <;> decide +kernel` (18 holes, one per top-level conjunct) |

Each `simp only` acts on the goal only, never `at *`. It rewrites `Int.ofNat n` to `↑n`, which `omega` understands. The first repair used the name `Int.ofNat_eq_coe`. It compiled, but Lean 4.36.0 marks that name deprecated, so the final file uses `Int.ofNat_eq_natCast` and compiles with no warnings.

**Fixed file:** rc=0, no errors, no warnings, 0.80 s wall, peak resident memory 436,289,536 bytes (0.44 GB). SHA-256 `3f17ead2fe8b9e9c81eda8b1e97ac36655b8a358a32e088f7d9615faccc7be32`.

`#print axioms` output (the file prints one theorem):

```
'Carbon4.IaemFoundations.iaemFoundations' depends on axioms: [propext, Quot.sound]
```

`iaemFoundations` bundles every theorem in the file: the ghost sum, the `altStep` and `signedStep` lemmas, the rational and quaternion checks, and the PCAE pigeonhole. So this axiom list covers all of them.

The file's header says it uses only `decide +kernel`, `induction`, `cases`, `match`, `change`, `rw`, `exact`, `have` and `omega`. That list is now out of date: the repaired proofs also use `simp only` and `refine`. The header comment was not edited, because the edits were limited to tactic proofs.

Scope: this file checks finite rational and quaternion arithmetic, the `altStep`/`signedStep` counterexample sequences, and a discrete pigeonhole skeleton. It does not check the analytic theorems of `library/gap-iaem-carbon.md`.
