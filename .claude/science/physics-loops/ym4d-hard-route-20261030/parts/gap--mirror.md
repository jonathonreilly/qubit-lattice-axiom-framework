lead: OpenAI/GPT-6/configured mirror-20261230
lease_until: 2026-12-30T19:36Z

# Periodic cuts for the Wilson stress pair

## State of attack

2026-12-30 07:37 UTC. Starting at 1307a1b53709ba448c4ab89c0bc7720bbf19cba8
on astra/mass-gap-mini. No user deadline. Research only. The target is
[§0.1](../library/cmtev-contract-r8.md#01-done-the-clay-contract), including
a positive finite mass on the full physical space in the same theory as
E, F and S, for every compact connected group with simple Lie algebra.
The gap lies outside the claim of CA-I Theorem 0 per
[port map F1](../library/port-map.md). No change to the endpoints.

## Repo search

Searched the supplied branch with rg for opposite planes, projections onto
both planes, periodic predictions, reflection positivity and conditional
planes, including FINISH, open-core, l17c, open-registry, library, parts
and Lean. [WilsonPair](../lean/oblique/WilsonPair.lean) uses separated
supports. In the [last experiment](gap--front.md#0518-utc--why-two-opposed-planes-require-care)
the antipodal cuts interlace. The two-projection shortcut lost part of
the correlation on a sign ring. The missing Wilson estimate is open here.
Only the local campaign branch is advertised. No main, planning ref or
PR inventory available. Used methodology files matched by git blob hashes
to this revision. Checked the registry. None of Lattice, Qubit, Admissibility,
Record, scale reference, kinetic isotropy or realized state is a premise.
No fit, known mass or unproved physical identification allowed.
[Clay](https://www.claymath.org/millennium/yang-mills-the-maths-gap/) and
[Osterwalder and Seiler](https://www.sciencedirect.com/science/article/pii/0003491678900398)
were search context only, no external result used in a proof.

## Obligations

- gap: uniform control of the transverse signed pair in the Wilson
  refinement regime. First test the periodic correction on finite rings.
  Seek a bound using the same pair at macroscopic separation. Preserve
  the opposite path or move the conditioning surface if this fails.
- gap: simultaneous field normalization and charge estimates. Seek an
  exact normalization by reflection for the actual finite Wilson mark.
- gap: common continuum vacuum with field, short-distance and spectral
  identifications. A lattice bound alone gives none of these.

This attempt targets upstream support for G. Local build directory
/tmp/ym4d-mirror, machine Lean wrapper 4.33.1, branch-local lock.
Machine and push preflight passed, no model floor test or ulimit cap.
The vocabulary YAML is unavailable in this partial clone.

## 07:39 UTC · Finite tests to try

For a sign ring or a symmetric nonnegative transfer T on N=2H slices,
let X be one real site test, C(t)=E[X₀ Xₜ]. Take u=E[X₀ | 1,1+H],
v=E[X₄ | 3,3+H] with slice numbers after the bar. Test
|C(4)−E[uv]| ≤ C(H) with a nonconstant odd test, H even and at least 4.
A strict violation argues for keeping a conditional variance term.
Check the controls E[u²]=E[v²]=C(2), E[u X₄]=E[X₀ v]=C(4) first.
Tests are diagnostic only. Separately try to control every function of
a *single* distant plane by reflection through a closer pair of opposite
planes. This avoids interlacing. The open issue is joint dependence on
two planes even when predictions from either distant plane are small.

## 07:42 UTC · Dependence on two planes

The test script /tmp/ym4d-mirror/test.py uses powers of a transfer
matrix to sum the four retained slices with rational arithmetic.
All controls passed. No hit in the first generated cases, then a
violation at H=8 for rows (7,5,1,1), (5,7,1,1), (1,1,6,6),
(1,1,6,6) and f=(1,−1,2,−2). See log/test2.log. The even block
in the two pairs of states has diagonals 12 and off-diagonals 2,
the odd block has diagonals 2 and 0 with no mixing. Nonnegative
spectrum alone gives no immediate proof. This is a diagnostic,
no Wilson conclusion or decision to abandon the estimate. The
numeric lock worked, nice reported setpriority denied. Neither
this computation nor a search hit is a proof input.

New construction for the finite Wilson law, N=2H. Cut at s and
s+H with the origin in the open half between them. Use a Depth
whose layer 3 is precisely these walls. A full site layer includes
a time link on each wall, and these links do not stay fixed under
reflection. The proposed remedy is to gauge them separately from
the next slice. If the prediction really depends only on spatial
links, reflection exchanges the marks while fixing the prediction.
Then its exact squared norm should be the signed pair at 2s. This
would give normalization at every coupling without an input about
the power of a box prediction. Prove this first in Lean.

Checked all 221 heat and oblique source hashes against the previous
five batch manifests. Using their individual module caches in development.

## 07:45 UTC · Exact power of an antipodal cut

Lean 4.33.1 accepted [WilsonTime](../lean/oblique/WilsonTime.lean),
[WilsonTimeLaw](../lean/oblique/WilsonTimeLaw.lean),
[WilsonTimeSlab](../lean/oblique/WilsonTimeSlab.lean) and
[WilsonTimePower](../lean/oblique/WilsonTimePower.lean). All 14
axiom reports use only propext, Classical.choice and Quot.sound.
Passing files in log/ have suffixes 29R7ML, PXFMc4, 4AmLBa and
70myJW respectively. Earlier builds needed the second cyclic
permutation on a reflected face, explicit right Haar invariance,
annotations on site subtraction and qualification of Fold.gauge.

Let N=2H, 3≤a≤H−3, b=a+H. Use any second countable GaugeModel
with continuous cyclic inversion-invariant normalized real trace
and any real β. Write Mₜ for the mark at t e₂. Let F be the
prediction of M₀ given the link origins with time in [a,b].
Time.spatial makes F a function of spatial links on the two
walls only. Time.identity proves

    E[F²] = E[M₀ M₂ₐ].

A gauge one slice after each wall sets the outgoing time links
there independently. Reflection of a time link also shifts its
origin. Its inverse and the cyclic trace preserve the energy,
and the corner average removes the shift in the mark. Thus F is
fixed by reflection. Pair M₂ₐ against F using the exterior test
identity, then reflect back and use the projection identity. In
particular there is no assumption here on how well the second
wall predicts the first. One check by a different calculation in
the sign-ring tests summed the conditional squares using matrix
powers. This does not check SU(2) or supply cross-provider review.

Next quantify simultaneous use of two such cuts. The identity
only treats one at a time. Try to charge any loss to the excess
prediction from bringing the far wall closer, without the raw
variance of M₀. Physical decay, normalization and identification
remain open.
