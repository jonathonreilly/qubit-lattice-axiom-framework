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

Lead rerun from the committed sources: see the section added below when it finishes.
