lead: OpenAI/GPT-6/configured ym-patches-0101
lease_until: 2027-01-01T14:50Z

## State of attack

2027-01-01, started 14:02 UTC. [Full target](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
open. Source 0d22a12ae5a498b34f5b3fe77dc4bb19fb6969f4 on the local
remote's default branch astra/mass-gap-laptop. Research procedure and
premise registry from cached main 8b11ae2bb95e. Fetches of main and
ai/execution failed because neither ref is served here. Separate sparse
worktree made directly with Git, preflight passed without a worker or
model check. Open-ended solo research, checkpoints at most 30 minutes
apart. Local Lean queue reports 4.33.1, commit 819816b2e0a3.

## Obligations

- open: LocalDependence -> positive physical rate in the centred SU(2) scalar reconstruction
- open: CommonFieldsAndSpectrum -> Clay for every group in the contract

## Requests

Independent review outstanding. No change in scientific standing.

## Work log

14:06 UTC. [Prior work](../prior/patches.md). Started building the
Thermal source as a Lean module for development. SHA-256
`67dcd91a67d55e146457521625e7dcc4e1093253457751c5c099c47a785c916f`.
Use the supplied periodic SU(2) Wilson model. None of the framework
axioms, registered primitives, fitted values or hypothetical spectral
bounds enters the finite estimate.

At fixed physical times [the current test](../lean/Thermal/TurnWindow.lean)
needs a small sum over local positions after prefixes are integrated.
Try separating rare high-action patches from the dependence estimate.
A per-pair error must pay for both sets of positions. A single large
plaquette can cost only 2β in action, while the log of the number of
pairs grows like 6 log n. Try first to prove an exponential moment for
a whole set crossing one slice, using positivity of the derivative of
the reweighted Gaussian kernel. Then test how much can be discarded
after conditioning. The test must hold on the actual periodic law with
the sum over positions included. If the cost grows too fast, try a
comparison of whole amplitudes before erasing. An upper estimate on
the remaining mixed response would still be needed.

14:11 UTC. Drafted PatchJet and PatchKernel. For one coordinate vᵢ
contract the two jet slots with (−vᵢ,1). The kernel is the exponential
Gram kernel times a⁻¹ − (vᵢ(x) − vᵢ(y))². The squared variations
over the four real entries of row zero sum to twice the loss per
link. Summing the certificates and restoring the offset should give
positivity of the derivative of a^(2|s|) exp(−a Dₛ) for a > 0.
The comparison needed here is for a positive functional of kernels.
Its pointwise counterpart would fail at large Dₛ. Lean development
and logs under `$TMP/ym-gap.0FGuxD/proof`. Initial build in
flight. The first probe was submitted before the import was ready.

14:17 UTC. Initial.lean passed (Lean 4.33.1, 1305 reports, 79 warnings).
Attempts jet1/jet2 failed to import. The queue omits the working
directory from LEAN_PATH. Tested a local module setup file with Lean
and Mathlib imports. Jet3 and two short probes returned 70 without a
diagnostic. Compared SHA-256 and sizes. The runner copies the output
as soon as rc appears, before transfer of large files has finished.
The local Initial.olean was 11445248 bytes, later 186368 after another
round trip. Restored the 96151392-byte original from completed job
1798812387-31974, with cmp before submitting. No runner changes.
Source and logs for exploratory checks in proof/attempts. The final
check uses the usual source replay without these development imports.

14:22 UTC. Lean accepted wilson_patch_moment in attempts/jet7.log,
including arbitrary transverse directions, all rectangular periods at
least two and 0 < u ≤ 1. Three errors later in that job on the slice
specialization. Replaced the continuity argument there with a finite
sum of continuous maps. Earlier failures included nested product
sums, converting a membership proof through an iff, two reduction
timeouts, a derivative conversion and dependent indices in translation.
Proof source still subject to full replay.

For positive p ≤ k after prefix erasure, write b and a for their
respective RMS over the two active links. The affinity between p and
its conditionally independent version can lose a factor b/a when p is
replaced by k. Both squared marginals give the same integral against
1−b/a. The scalar inequality 2 b² (1−b/a) ≤ a²−b² should give
pairSquare(k) ≤ pairSquare(p) + 3(mass(k)−mass(p)).
This would allow the discarded part to depend on erased links and
each pair to use a different patch.

14:23 UTC. Development check attempts/jet8.lean, SHA-256
`e117abbc1cfc9080d9face6819f16ceded6bdf27bb18e893b43d4cc7ba1027d0`,
against Initial.olean from the source above. Exit 0. Script matched
all 31 reports in attempts/jet8.log to propext, Classical.choice and
Quot.sound only. Through PatchSlice and TrimOrder. Full clean Thermal
replay pending.

[wilson_patch_moment](../lean/Thermal/PatchAxes.lean) bounds the
integral of density times exp((1−u) β ∑ Dₚ) by Z / u^(2m) for m
distinct plaquettes crossing a common layer. Dₚ = 1 − halfTrace of
transport. No independence assumption. [slice_moment](../lean/Thermal/PatchSlice.lean)
is the first boundary version for the squared cylinder. At u = 1/2
the factor is 4^m. These statements leave the response on the
retained part open, and do not address the other field sectors.
