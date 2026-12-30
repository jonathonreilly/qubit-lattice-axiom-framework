lead: OpenAI/GPT-6/configured response-20261230
lease_until: 2026-12-31T01:23Z

# Spatially varying Wilson response

## Repo search

Start fd6f20f77795559f6c0e1ac035a5328b3d1f0989, 2026-12-30 13:23 UTC.
The sole advertised branch is astra/mass-gap-mini on a local remote.
No main, planning ref or PR inventory here. Search in parts, library,
FINISH and Lean for annular tests, WilsonTimeSmooth and inhomogeneous
sources led to [mirror](gap--mirror.md#0859-utc--verification-and-open-work).
[Contract §0.1](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
requires E, F, S and G in one theory for each group. All remain open
here. Research only. No endpoint or audit change.

## State of attack

Target the signed correlation of two local marks under the Wilson
measure. Test a spatially varying coupling directly against the
two-scale source. Seek either a scale improvement or a proved new
estimate on this pair with explicit losses. Check the force identities,
boundary terms and normalization on the actual lattice. A change of
criterion alone would leave the main estimate open. Physical field
matching and transfer to the full space are separate obligations.
Use Lean for proof and record failed attempts and independent checks
here. Build logs in /tmp/ym4d-response/log.

## 13:28 UTC · First test

Search at 4930d426a for plaquette contact terms, covariance lower
bounds, score variances, two outgoing links, Ward identities and
arbitrary sources. [Upper chain §3](upper-chain.md#3-the-contact-term-is-a-theorem)
uses six equally weighted staples and gives a large-β bound for scalar
block sums. Those signs and the conditional radial law are special.
[WilsonSingle](../lean/oblique/WilsonSingle.lean) changes a single link.
[WilsonFrame](../lean/oblique/WilsonFrame.lean) gives SU(2) coordinates.
No matching proof seen for arbitrary signed sources. Context only,
[Jaffe and Witten](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)
p. 6. No imported physical estimates.

Try an all-β bound on the *entire* plaquette covariance matrix with
no hypothesis on a mean plaquette, on every N⁴ torus, N ≥ 2. For
F = ∑ c_p energy_p and arbitrary real b, seek

    E[(F−b)²] ≥ c (1+|β|)⁻² ∑ c_p²,   c > 0 absolute.

This targets the part of an inhomogeneous source response that can
be subtracted exactly before testing long-range correlations.
First use mixed rotations of both outgoing links of p. The four signs
kill a plaquette that sees at most one of those links. For the shared
face contract against the four real coordinates of its unrotated
holonomy. Require an identity even when its trace vanishes. Next
bound the L² cost of the change of density by the *second* difference
of the action, allowing rotation angle of order 1/√β. Finally check
whether witnesses from separated sites are orthogonal. A successful
test must keep a volume-independent constant for arbitrary c_p,
including alternating signs. Try to extend it to prediction error
from outside a region, then test whether it yields a spatial drop.
A lower bound on local noise alone gives no such drop. Alternative
routes are a mixed Ward identity for the remaining nonlocal response
and a direct attack on the scale comparison by reflection.

Workflow and physics-loop references matched to the starting git
blobs via the local slab-sign snapshot. Main freshness unverifiable.
No registered framework premise from axiom_premise_nodes.json enters
this Wilson problem. No mass input or fit. Campaign branch lease and
local guard, machine and push preflight passed with matched lab_ops,
no model floor or ulimit test passed. Local wrapper limits Lean to
one job and 7000 MB. Repo scripts and vocabulary YAML absent in this
sparse tree. No public posting or PR to this local-only origin.

## Finite difference on SU(2)

[Spin](../lean/oblique/WilsonResponseSpin.lean),
[Corner](../lean/oblique/WilsonResponseCorner.lean) and
[Faces](../lean/oblique/WilsonResponseFaces.lean) compiled, logs
Spin.pJ528e, Corner.yJ7piV, Faces.pOBWiU. Earlier failures involved
a group instance hidden by the gauge model, simplification under a
conditional, signs and rebracketing.

Write τ for the normalized real trace. At the base of p=(z,a,b),
multiply its two outgoing links on the left by x+s y A and x+u y B
respectively, s,u signs, 0 ≤ x ≤ 1 and x²+y²=1. Use (A,B) in
(i,i),(j,k),(k,i),(i,j) in the quaternion frame of WilsonFrame.
For holonomy P, the new trace on p is τ((x−u y B)(x+s y A)P).
The coefficient of su is y² τ(−BA P). The four readings τ(−BA P)
have squares summing to one. Every other face sees at most one
of the signs, since e_a, e_b and zero are distinct for N ≥ 2.
Thus for each coordinate the signed sum of F is exactly −4 y²
times c_p times that coordinate. Simultaneous reversal inverts
the move. The central second difference of the *total action* is
at most 640(1−x) in absolute value, using at most 80 affected faces.
This estimate is pointwise. Next pass to probability and estimate
the response of each local signed change of density.
