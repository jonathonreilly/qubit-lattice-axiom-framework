lead: OpenAI/GPT-6/configured ym-band-0101
lease_until: 2027-01-01T23:00Z

## State of attack

The [full problem](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
is open. I am trying to prove a physical decay rate for the SU(2)
scalar construction. Start at the Wilson law on n by (2n)³, n even,
n ≥ 800, along the fixed observable extraction. The hardest step is
controlling dependence of two distant bands at a fixed physical size
uniformly at late cutoffs. The [previous estimate](../lean/Thermal/Collars.md)
keeps all but half of the direction 1 links in each band.

Try a different exchange time in every spatial block. The goal is
to control the cost of freeing three directions in all block interiors
at once. If two replicas agree on the walls and on direction 1,
compare the transverse links by summing losses back to a wall.
For a bounded joint test the exceptional set only costs its mass.
The challenge is to pair the right fraction of the weight when the
cuts vary across blocks. Then try removing the axial links by gauge
invariance. A full slice swap without agreement pays for the area of
the slice. A small error after conditional exchanges still leaves
all dependence on the retained data to estimate.

## Obligations

- gap: simultaneous exchanges in the Wilson measure -> dependence on the walls
- gap: uniform physical bound on the remaining dependence -> scalar gap
- gap: common continuum theory, fields and gap for all groups -> Clay contract

## Requests

None yet. No independent review.

## Work log

2027-01-01, 21:06 UTC. Source 946631dd01344f3fd10862d73bb79e485eb11705.
Open-ended, one shared target checkpoint here. Separate worktree
physics-loop/ym-band-0101. The local remote takes fast-forwards only
to astra/mass-gap-laptop. It serves neither main nor ai/execution
nor pull refs. Cached main 8b11ae2bb95e641494fe75ed83d108ee712fa3a9.
No framework axiom or primitive used. Supplied model and inputs as
in Thermal. No fitted parameter, mass gap, clustering assumption or
external theorem used to pay for the exchanges.

Searched the target for sparse pins, tree gauge, swapping, Hellinger
and conditional mixing and cached main filenames for related work.
[Replica exchange](../library/gap-conv-in-law-astra.md) and
[finite groups](https://arxiv.org/abs/2202.10375) for context,
[prior strip proof](../lean/Thermal/Ribbons.md) for cancellation.
The [Clay statement](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)
sets the target. No priority claim or hosted review inventory.

Preflight passed without launching another model. Lean wrapper
reports 4.33.1 at 819816b2e0a3bf405af45ae5c7af2491d8f5bee6.
Started a fresh development build from Thermal/replay.py in
`$TMP/ym-band.0qBizr/proof`, Base.lean SHA-256
d0e7c96222ab388096d25a700c94beb744fb3693b83e956f9d67298e4d2bea1a.
Next prove the first-success identity for all choices of cuts.
For the alternative spectral argument test k/(k+p) against k² and
p² where p is the independent marginal amplitude at the same mass.
The pointwise product of the difference with this test is k²−kp.
This would connect a bounded test directly to thermal_overlap.
