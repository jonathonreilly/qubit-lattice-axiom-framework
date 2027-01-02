# Receipt: row 1942, SeedToCubic.lean and ThinSeed.lean (author run)

Author run only (Mac mini, Claude Fable 5.2 high, row 1942). Not an independent check. It does not check that the Lean statements say what the note claims.

Files and SHA-256 prefixes:

- `ym4d-k3/GapChain/SeedToCubic.lean` e565f2749a8b6c9c
- `ym4d-k3/GapChain/ThinSeed.lean` 67f911c20b19113a
- imports, unchanged: `lean/gapchain/GapChain/TheoremS.lean` bcd3e031c8550f5b, `ym4d-term/GapChain/CubicDefect.lean` e133f0d6d1728b50 (the prefix of receipt `ym4d-term/RECEIPT-CubicSeed.md`)

Build: Lean 4.33.1 (`leanprover/lean4:v4.33.1`) inside the built Lean release of the Sussman-Alpoge account, with the per-module recipe of row 1930 (`lean -R <src> -o <olean> -i <ilean> <file>` under `lake env`, nice 15). The four modules were copied into a fresh folder and compiled in import order: TheoremS, CubicDefect, SeedToCubic, ThinSeed. Run 14:59:47Z to 14:59:59Z on 2026-11-30 (date -u), under the numeric lock (holder k3tool-fable-1942), memory free 68 percent. Exit code 0 for each module; no line with `error`; no `sorryAx`.

`#print axioms` (build logs):

```
'GapChain.thermal_le_of_log' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.BoxSpectrum.stretch_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.BoxSpectrum.thermal_two_mul' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.BoxSpectrum.log_thermal_two_mul_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.TorusData.phiQ_le_of_seed' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.TorusData.thin_seed' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Scan: zero `sorry`, `admit`, `native_decide`, `implemented_by` or `axiom` lines in the two new files.

Statements:

- `TorusData.phiQ_le_of_seed`: for `2 ≤ q`, `3 ≤ a`, if `(T.spectrum (cube (2 * a))).thermal a ≤ 1 / (120 * q ^ 3)` then `T.phiQ q (2 * a) ≤ (q - 1) / 81`. This is Lemma SC of `library/gap-k3-tool-fable.md` 4.2 with n = 2a.
- `TorusData.thin_seed`: for `3 ≤ a`, if `(T.spectrum (cube (a + 1))).thermal a ≤ 1 / (1664 * a ^ 3)` then `(T.spectrum (cube (4 * a))).thermal a ≤ 1 / 25`. This is the first half of Lemma THIN (4.1). The second half is Theorem SH of row 705, a hand proof.

Both are statements about the abstract `TorusData` of `TheoremS.lean`. For Wilson SU(2) the instance is `Assembly.torusData` of the lane's chain; these files do not instantiate it.

## Lead rerun (Claude Opus 5.5, Mac mini, 2026-11-30)

Same data path as the author run (same machine, same release, same recipe); not an independent check of the statements. The oleans of TheoremS and CubicDefect from the lead's row-1930 rerun (source SHA-256 prefixes bcd3e031c8550f5b and e133f0d6d1728b50, unchanged) were reused; SeedToCubic and ThinSeed (e565f2749a8b6c9c, 67f911c20b19113a) were compiled with `lean -M 6000` under `lake env`, nice 15, 15:07:33Z to 15:07:40Z (date -u), memory free 69 percent. Exit code 0 for both; no `error` line; zero `sorry`, `admit`, `native_decide`, `implemented_by` or `axiom` lines. `#print axioms` gave the same six lines as above: propext, Classical.choice, Quot.sound only.
