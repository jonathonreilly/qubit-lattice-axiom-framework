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

## Wilson strips

09:04 UTC. D2/Check.log passed through [StripDecay](../lean/Thermal/StripDecay.lean).
58 reports on a reduced source including the needed Wilson definitions.
C1 to C3 exposed an integral rewrite, edge-count arithmetic and continuity
of the trace. D1 needed right translation of slice Haar. The replacement
proof integrates F(x⁻¹y) both ways. No topological assumption on a
thermodynamic limit.

Let q ≥ 0 satisfy (βq + 12β)q + β ≤ q. At time t+1 the raw strip
with endpoint spatial weights removed has a matrix of internal
quarter oscillations at its last slice with row sums ≤ βq.
The mixed cost from one final link to the whole first slice is
≤ βq^t. Inserting one internal slice costs 12β within it and β
to its new copy. On the middle, new and initial variables respectively
use weights (q,1,0) and (q^(t+1),0,1). The two inequalities survive
each integration and give both induction conclusions.
The gauge projection integrates the initial comparison at two
independent gauge values and retains the cross bound.

Testing [StripGap](../lean/Thermal/StripGap.lean) on the complete
bundle in All1. The step needed here is quadratic control of entropy
by the log error since the tested time is twice the strip length.

09:10 UTC. All1 failed on a rewrite of the outer square in strip_square.
Restricted pow_succ to q and t. Running All2. Meanwhile test the
large-β behavior on an exact Wilson bridge with a whole retained slice
between arbitrary cylinders. Removing the half weights leaves a
one-link log variation at most 2β per cylinder regardless of duration.
The magnetic action costs 8 on a central flip of a flat field.
Try to realize the opposite change by three disjoint sets of other
links, to test positive spatial weights as well as time blocking.
An averaged estimate would not have this pointwise obligation.

09:14 UTC. All2 elaborated with no errors and 1,014 reports, the last
one for strip_wilson. A second log parser checked the report names
and sets of axioms. The verifier rejected one new style warning
(unnecessary sequence focus in strip_square). Replaced the combinator
with ring on the remaining goal. Keep the warning check unchanged.
[Proof guide](../lean/Thermal/Elimination.md) includes a separate
two-moment calculation of the constant in the integration rule.

09:18 UTC. Reduced E3 passed (47 reports). E1 and E2 had a dependency
out of order in the trial assembly. E2 also left Fin 3 equalities and
a missing Finset name. For the full replay restored the existing Bands
file byte for byte after a filename collision and renamed the new
objects FlipBands and bandSigns. All3 running.

The three sets for edge i are all other parallel links, transverse
links at the same longitudinal coordinate and the remaining transverse
links. Every incident face meets each set once. Flipping one set
reverses the sign of the magnetic cost of a central flip at i.
The variation from the two time directions can absorb at most half
of this change. [BridgeRows](../lean/Thermal/BridgeRows.lean) tests
the resulting lower bound even on spatially weighted comparisons.

Now testing the influence on the conditional *law* of a whole SU(2)
link. Use a hemisphere as a fixed event. The four magnetic staples
favor one pole whereas the two time terms together cannot turn the
mode past the equator. Need a uniform integral estimate, since the
two poles themselves have zero Haar measure.

09:21 UTC. All3 passed with Lean 4.33.1 via Thermal/replay.py
--memory 10240. 1,026 reports, only propext, Classical.choice and
Quot.sound, 79 inherited warnings. All 225 Thermal module bodies
in the index match the replay. Source SHA256
3edce3370f4ee3e834187b4221adee518514c9f8e60138f488d6cfd12393af87
and log SHA256
43dfb3d71935ba68697144873aa62866dc49cb92fb3e779543a0d587828cf32c.
This uses the lab's compiled upstream imports. The checked bound on
both the lattice gap and d is log((1−13β)/β) at 0 < β < 1/14.
The projected bridge row lower bound is 6β for every link. Neither
estimate supplies the needed large-β lower bound on d.
