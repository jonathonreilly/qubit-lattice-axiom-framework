# SU(2) excitation, 29 December 2026

Searched the target at f348b67fde3b for positive energy, static fields,
nontriviality, strict drops, IsNonGaussianOnSmoothQuadruple and
HasCumulants. Also searched the historical research/mass-gap snapshot
at cached main 8b11ae2bb95e. The remote only advertises this target.
No hosted PR search or independent literature verification of the
supplied construction was possible from that remote.

* GOAL.md, NT1, warns of a “static random constant field”.
* lean/gapchain/GapChain/Stage0.lean:298–340 gives “0 < S 2 le_rfl X₂”,
  convergence and a canonical decomposition. Inspect the full export
  before deducing time variation. Positivity at one tuple alone would
  not exclude a static contribution.
* lean/TorusRedraw/Fixed.lean:79–128 gives “values_limit” and the
  equivalence on the space with the single vacuum vector removed.
  It requires the same fixed-observable witnesses throughout.
* lean/Collective/Threshold.md, “The exact missing tests”, asks for
  “d_i(1,j)≥ w” in test 2. Its arbitrary measures do not by themselves
  represent the Yang–Mills dynamics.

Searched for Jaffe and Witten, the Sussman–Alpoge fixed observable,
non-Gaussianity and the mass gap. The [official description](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf),
p. 6, sets the problem. No external proof imported from the search.
The construction attributed to Ethan Sussman and Levent Alpoge with
Claude and Codex in the local sources is an input via the installed
Lean environment. No assertion about an independent rebuild.
