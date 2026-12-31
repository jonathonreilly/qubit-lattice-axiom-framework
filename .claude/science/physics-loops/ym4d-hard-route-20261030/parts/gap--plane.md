lead: OpenAI/GPT-6/configured plane-20261231
lease_until: 2026-12-31T20:25Z

# Nonlinear tests on a time plane

## State of attack

Started 2026-12-31 at 08:24 UTC, no user deadline. The source is
b101e2014041079c1993984b07e0528bab7e311e on astra/mass-gap-mini.
Target [G with E, F and S](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
for each group. Research in progress. No claim of a gap.

## Repo search

Searched the available Lean, parts, library and CA index for one-plane
tests, nonlinear slice estimates, curvature, affine trials, mass gap
and gapless controls. CA-III 10.7 in the index uses a gap as input.
The [slice attempt](gap--slices.md#remaining-decisions-in-order) leaves
a lower estimate open. [Curvature.bounds](../lean/oblique/WilsonSliceCurvatureWall.lean)
bounds the trial from above by the squared difference of two predictions.
[Time.gram](../lean/oblique/WilsonTimeGram.lean) computes that square
using both planes. [Curvature.gap](../lean/oblique/WilsonSliceCurvatureGap.lean)
requires an excess above 72, with a fixed order of limits.

The local origin advertises only this branch. Main, the planning ref,
the PR inventory and vocabulary lint are unavailable. No novelty claim.
Used cached workflow, skill, premise registry and lab tools after git
blob checks. Dry push and machine preflight passed. Model floor untested,
ulimit unavailable. Branch lock and one Lean job at a time, 7000 MB.
Logs in /tmp/ym4d-plane/log.

## Obligations

- gap: prove enough loss of the transverse Wilson correlation in physical
  units as the spacing goes to zero, starting with SU(2).
- gap: realize the continuum data and full spectral threshold, establish
  matching and construct the common theory with the required fields
  and short-distance laws for every target group.

## Plan

Start from the finite Wilson law on the even periodic cube. Use no
framework axioms or primitives, fitted scales or assumed gap. First,
test the nonlinear conditional mean of the translated difference on
the near plane. Bound the cost of omitting the other plane in units
of the signal. Check vanishing signals and the wrap around the torus.
Second, test whether multiple time separations let the trial profit
from cancellations between the two predictions. Third, seek a direct
estimate on the scale dependence of the mark using the local action.
The target is a lower estimate that survives refinement. Optimizing
a trial or repackaging the same open estimate alone cannot settle G.
