lead: OpenAI/GPT-6/configured radius-zsj4Ql
lease_until: 2027-01-01T18:00Z

# A pinned comparison in both directions

## State of attack

1 January 2027, 16:45 UTC. Started at b6fc8f07a698fc70ee53323d9428b6f6aba0cd91
on astra/mass-gap-mini. No user deadline. Target [G](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
with E, F and S in the same theory for each compact connected group
with simple Lie algebra. This attempt starts with the SU(2) periodic
Wilson lattice. The full construction and gap are open.

## Obligations

- gap: A dynamical estimate for the physical clover, strong enough for
  [OneLag](../lean/oblique/ArmTen.lean) on the matched mesh.
- gap: Construct the theories and establish the common field, short
  distance, heat, rotation and matching hypotheses, including those
  used in [spectral_of_eleven](../lean/oblique/ArmPhysicalScale.lean).

## 16:50 UTC · Plan and first discriminator

The [previous criterion](../lean/oblique/StapleOrigin.lean) uses
a fixed outward comparison and enough additional comparisons on
a return arc. Can the return tests do both jobs? Write N=2B,
u(t)=V(2t), P(A) for the prediction of an odd source on planes
A and Q for its squared norm. At offset i the return test
compares planes B+(i+1)s and B+is with 0 held fixed. For the
other direction translate that pin to H=B+t−is. Interchange
the two predictions. The geometry to test is

    Q(P(t+s)) ≤ r u(t) + (1−r) u(a),   t+s ≤ a ≤ B/2.

For this try screening through t,H and then bounding the prediction
on H by screening through a,B+a. Use a much later fixed dyadic
lag for a, then the short tables and the decrease of the continuum
heat law. Success removes the unpinned comparison whenever one
of the return comparisons has bounded constant. Test first on
small positive transfer kernels including the skew insertion in
[Cycle](../lean/oblique/StapleCycle.lean). A violation triggers
a check of the pin placement and direction of the inequality.
Keep the periodic contribution. No infinite cylinder substitution.

Next allow an additive error on binary decisions, to cover rare
cuts and atypical pin values. Test for contraction toward a common
error floor, so the errors need not be summed over the offsets.
Then seek a Wilson estimate of these errors at positive coupling.
A comparison that assumes decay of the clover itself will not
supply the missing physics.

Searched the current branch with rg for opposed and antipodal
planes, conditional losses, returns, balanced cuts, weak Poincaré
inequalities and information in lean, parts, FINISH, the open
registries, l17c and the SA index. Closest are
[the three planes](gap--staple.md#1158-utc--three-planes-suffice-and-the-return-may-be-sparse)
and [information on slabs](gap--slices.md#2319-utc--reduction-to-ordinary-information-at-large-separation).
[Port map F1](../library/port-map.md#0-four-facts-that-shape-the-map)
quotes CA-I 2706–2710. Its Theorem 0 does not assert the gap.
CA-III 10.7 in the index starts from clustering or a gap.
[Clay statement](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6)
and searches on boundary mixing and lattice decay for context only.
No literature lemma, fitted data or gap assumption is an input.
The separate Lattice, Qubit, Admissibility and Record framework
and its scale, isotropy and realized-state primitives supply no
input. No priority or status claim.

The local mirror offers only this branch. No main or planning
ref, live PR inventory or vocabulary lint. Direct methodology
retrieval failed. Cached workflow, physics-loop references, registry
and lab tools match Git blob IDs in the starting tree. Branch lock
and machine preflight passed, model floor untested, ulimit
unavailable. Serial Lean 4.33.1 with 7000 MB cap. Scratch and
full logs under /tmp/ym4d-radius.zsj4Ql.

## 16:53 UTC · Exact finite diagnostic

Scratch diagnose.py SHA-256
c535a4029a232d61e757df1e40a3d85ee847c896a06a32e0cb19a166c00d3883.
For three integer transfer matrices on three states (including
the cyclic example above), three skew insertions, N=64, s=1 to
4, i=0 to 3 and 4≤t≤16−s, computed conditional event risks
by exact column minima and predicted squares by direct products
of ordinary and marked matrices. Checked 432 cut risks, 378
opposed identities, 1512 paired screening estimates and 1512
estimates in each direction. Repeated geometries are counted.
No failures. These checks concern the recurrence only. They do
not verify a Wilson hypothesis. Numeric preflight passed. Lock
acquired and released, nice adjustment denied, peak RSS 19415040.
See log/diagnose.log and log/diagnose-lock.log.

For the proof allow the comparison to miss by δ in probability.
For a centered score bounded by 4 the signed square has range
inside [−16,16]. A discrete layer sum should therefore cost
32δ plus arbitrarily little. The desired variance bound is
Q(x) ≤ 16 K² Q(x−y) + 128δ with Q(y) ≤ Q(x).

## 16:55 UTC · Tolerating a small probability of failure

Lean checked [Cuts](../lean/oblique/RadiusCuts.lean),
[Loss](../lean/oblique/RadiusLoss.lean),
[Projection](../lean/oblique/RadiusProjection.lean) and
[Screen](../lean/oblique/RadiusScreen.lean). For times or regions
A,B with common H, the comparison asks for a decision Z from H
with Pr[X≠Z] ≤ K Pr[X≠Y] + δ for every threshold pair on A,B.
It is automatic if the constant minority error for X is at most
δ. Reversing A and B costs K+1 by the triangle inequality.
For |f|≤2 on A set v=Q(P_H f) and q=1−1/(16K²). Then

    Q(P_B f) − v − 128δ ≤ q (Q(f) − v − 128δ).

Apply the signed square argument above to f−P_H f and
P_B f−P_H f. The boundedness persists when f is the prediction
of the clover on both ends of a slab. Screening transfers the
same inequality to the readings on the interior plane and pin.
Logs RadiusCuts.cz0bnnkt, RadiusLoss.3_v4un3k,
RadiusProjection.b2kd9363 and RadiusScreen.dw1w3udq.
Earlier drafts failed on unfolding Decisions, nested absolute
values and an ambiguous name in RadiusCuts.rcljs8m_,
RadiusLoss.h7_54mn3 and RadiusLoss.p39o492v.

## 16:56 UTC · A return offset supplies the outward estimate

Lean verified [around](../lean/oblique/RadiusPin.lean) and
[forward and backward](../lean/oblique/RadiusForward.lean).
For N=2B, |f|≤2, f in oddSlab and s≥2, fix d with
2(d+s)≤B. Use the comparison on 0 and B+d+s versus 0 and
B+d with 0 shared, constant K≥1 and tolerance δ. The outward
estimate above holds with r=1−1/(16(K+1)²), replacing u(a)
by u(a)+128δ. For 4≤t and 2t+6≤B the return estimate
contracts the excess over Q(P(t))+128δ by 1−1/(16K²).
This uses the same comparison. The proof needs no lower bound
on the cut probabilities and δ may be zero. Logs
RadiusPin.fac9cs0i and RadiusForward.hkrt9hse.

Next combine sparse return steps. Use the common floor before
taking a product, and control the distant u(a) using the
matching on a later dyadic lag. No estimate of K on the
physical Wilson sequence has yet been proved.
