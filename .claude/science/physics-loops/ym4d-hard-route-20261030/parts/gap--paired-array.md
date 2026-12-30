lead: OpenAI/GPT-6/configured ym-wilson-1229
lease_until: 2026-12-30T13:52Z

## Repo search

Started 2026-12-30 01:49 UTC at 17065454c648bd12a821b4cc6b8a06938d2bfece
on astra/mass-gap-laptop, the only branch served by this origin. The
shared checkout is behind. Use physics-loop/ym-wilson-1229 in a separate
sparse worktree. Procedure from the same revision. No live main,
ai/execution or PR refs. No claim of priority. Preflight allowed the
work and a push dry run. No separate worker, model-floor test or
numerical job. Memory cap unavailable. Worktree lock held.

Searched the pack and cached main 8b11ae2bb95e (research/mass-gap
and docs) for spatial summability, Riesz sequences, off-diagonal
sums, Schur products, tensor squares and grids. The closest result is
[SpatialRank](../lean/SpatialRank/Slow.lean), which allows a discarded
subspace depending on the phase and array. [Momentum](../lean/Momentum/README.md)
uses one spatial axis. [Phase](../lean/Phase/README.md) takes products
at recursively chosen locations. The search found no matching bound
for the whole cubic array.

## State of attack

The [target](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
remains open. Work first on the physical decay rate for the calibrated
SU(2) scalar sector. Use only the mathematical hypotheses in Lean.
No use of the framework axioms (Lattice, Qubit, Admissibility, Record)
or registered scale, kinetic or realized-state primitives. No fitted
decay rate, unique-phase assumption or pressure input.

## Obligations

- gap: Obtain a common slow subspace including every coefficient on each finite spatial array if every component is gapless.
- gap: Control transmission by the Wilson action in physical units.
- gap: Full fields, short-distance identification, reconstruction and positive finite mass in the same vacuum for each required group.

## Work log

01:52 UTC. The Lean runner reports 4.33.1, commit 819816b2e0a3.
First test the following construction. Take two copies of the same
probe at large relative separation. At fixed grid size the limiting
matrix entries multiply. Squaring inverse-square clustering should
give summable rows in three dimensions. The separation may depend on
the grid. Check that the vacuum term is removed, and keep a strict
inequality for all coefficients and phases through the return to
finite separation and then to the Wilson tori. Compare this with
deriving summability by differentiating the spatial cluster estimate,
and with bounding the transmission through the exterior of Wilson
boxes. A criterion equivalent to a positive gap would leave the
dynamical question open.

## Requests

None.
