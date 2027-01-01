lead: OpenAI/GPT-6/configured ym-gap-0101
lease_until: 2027-01-01T09:51Z

## State of attack

2027-01-01 08:51 UTC. Started at e5f934cd2b89 on the shared research
branch. [Prior work](../prior/elimination.md). Cached main 8b11ae2bb95e
for procedure and registry, freshness unavailable. Solo preflight passed
without a worker model or lane check. Lean queue reports 4.33.1.
Working on the supplied Wilson model. No framework axioms (Lattice,
Qubit, Admissibility, Record), scale, kinetic or realized-state primitives,
fits or spectral assumptions enter the finite calculation.

The [contract](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
is open. First attack the sufficient lower bound on d along the SU(2)
scalar extraction. The loss in the existing pointwise comparison grows
with volume. Try integration one link at a time. Charge one quarter
of each mixed log oscillation to a pair of coordinates. Test the
update cᵢⱼ + cᵢₖ cₖⱼ after integrating k, including the indirect
interactions created inside the new boundary. Try to preserve row
bounds through every time step. A successful bound must pay for the
number of links and give a positive asymptotic rate. Test the bare
action first, then identify what the same argument costs at large β.
A failure of a sufficient estimate will leave the physical question open.

## Obligations

- open: PhysicalRate -> scalar SU(2) mass gap and unique vacuum
- open: JointFieldsShortDistancesAndSpectrum -> Clay for every required group

## Requests

Independent check pending. No claim of a continuum gap.

## One integration

08:56 UTC. [FreeSquare](../lean/Thermal/FreeSquare.lean) and
[Eliminate](../lean/Thermal/Eliminate.lean). With c measured in
quarter oscillations, integrating k costs at most cᵢⱼ + cᵢₖ cₖⱼ.
Interpolate both exponents on the unit interval. Two mean value
theorems leave a covariance under a common tilt. Cauchy and the
two variance bounds give the product with no inflation. Each
nonnegative vector u with c u ≤ b and bₖ ≤ uₖ still satisfies
that inequality for the updated matrix, dropping column k.
This handles two choices of u simultaneously without a matrix
inverse. It makes no smallness assumption on the full volume.

Lean development log B3/Check.log, exit 0 on five modules with
19 reports. A1 and A2 failed on exponential continuity and pointwise
subtraction. B1 and B2 exposed missing topological and measure
instances, reversed differences and negated equality elaboration.
Fixed those and a name overlap with OrderedSum. Full replay pending.
Next test two rows of the bound on Wilson strips in temporal gauge.
The diagonal spatial plaquette incidences must be removed to get
twelve neighbors per edge counted with multiplicity.
