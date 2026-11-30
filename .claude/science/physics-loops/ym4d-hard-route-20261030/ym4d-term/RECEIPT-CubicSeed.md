# Receipt: row 1930, CubicDefect.lean and CubicSeed.lean (author run)

Files: `GapChain/CubicDefect.lean` (SHA-256 prefix e133f0d6d1728b50) and `GapChain/CubicSeed.lean` (SHA-256 prefix 7f240917c46ac2ff). The lead copied both byte for byte from the Mac mini worker checkout. The prefixes match the author's note.

Author run (row 1930, Mac mini, Claude Fable 5.2): Lean 4.33.1 inside the built Lean release of the Sussman–Alpöge account. The fifteen modules of `lean/gapchain/GapChain/` were compiled from the committed sources in import order, and then the two new files. The build ran 07:30:59Z to 07:45:29Z, with memory free 61% or more at each launch.

`#print axioms` (author build logs):

```
'GapChain.CubicSeed.phiQ_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.CubicSeed.neutralPhysicalSeed_of_cubic' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.CubicSeed.kappaSeedAlong_of_cubic' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.CubicSeed.massGap_of_cubic' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.CubicSeed.su2_fixed_observable_gap_of_cubic' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Lead scan: zero `sorry`, `admit`, `native_decide`, `implemented_by` or `axiom` lines in the two new files. Note: the release's `Stage0` reports `sorryAx` for its own `expClusters_of_mNeutral`, `massGap_of_mNeutral` and `su2_fixed_observable_gap_of_mNeutral`. The new theorems do not depend on them; their axiom lists above contain no `sorryAx`.

## Lead rerun from the committed sources (2026-11-30, Mac mini)

The lead copied the 17 committed modules of `lean/gapchain/GapChain/` and the two new files at commit 928e03b6c into a fresh folder. It compiled them with the author's recipe, one module at a time in import order, inside the same built release, at nice 15. The build ran 07:59:58Z to 08:13:59Z, and all 17 modules compiled with exit code 0. Memory free stayed at 62% or more at each launch.

The axiom reports for the 13 new declarations all read `[propext, Classical.choice, Quot.sound]`: `log_weight_mul`, `log_space_mul`, `thermal_le_phiQ`, `log_enlarge_side`, `seed_of_phiQ`, `wilsonWeight_eq`, `wilsonTop_le_norm`, `neutralTail_of_wilsonThermal`, `phiQ_eq`, `neutralPhysicalSeed_of_cubic`, `kappaSeedAlong_of_cubic`, `massGap_of_cubic` and `su2_fixed_observable_gap_of_cubic`. The only `sorryAx` reports are the root-namespace skeleton declarations of `Stage0` (`GapChain.massGap_of_mNeutral` and its kin). `CubicSeed` uses the sorry-free `Stage2`, `Stage3b` and `Stage4` versions instead, as its own axiom lists show.

Scope: the rerun is on the same machine with the same kernel and release build as the author's run. It confirms that the committed sources reproduce. It is not an independent derivation, and it does not check that the Lean statements say what the note claims; that is row 1932.
