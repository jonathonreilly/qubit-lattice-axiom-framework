lead: OpenAI/GPT-6/configured phase-8a5a
lease_until: 2026-12-29T21:30Z

## State of attack

The [Clay target](../library/cmtev-contract-r8.md) is open. Start
with the calibrated SU(2) scalar reconstruction. For a fixed m > 0
let G be the set of phases with semigroup gap at least m. The
[one-phase criterion](../lean/Phase/Selection.lean) detects whether
G is empty. The [nonzero connected four-point property](../lean/Excitation/Component.lean)
is available almost everywhere. A single point of G could have
probability zero. Try to recover the probability of G from the
original Wilson limit and bound it away from zero for some m.

## Obligations

- gap: Estimate the weight of G at some strictly positive rate in the calibrated limit.
- gap: Obtain the required fields, short-distance laws and spectrum in one vacuum theory per group.

## Requests

No interface change. The missing estimate concerns long distances.

## Work log

2026-12-29 20:05–20:09 UTC. Origin offers just astra/mass-gap-laptop,
at 8a5a62de52b628ca95cc230265fc8daa484064c0. Sparse worktree
feature/ym4d-phase, local lock, open-ended work, preflight passed
without a memory cap or worker model check. No ai/execution or main
on that remote. Used the workflow from this tip. Searched cached
main 8b11ae2bb95e and the pack for gapped phase weights, positive
measure and the distribution of gaps. Earlier weight estimates
include the pressure test and the neutral torus alternative of
row 2297. I found no matching identity for a single scalar test.
No claim of novelty. [Jaffe and Witten](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)
supply the target. No external gap theorem assumed.

Use Sussman and Alpoge's scalar construction as supplied to Lean
and check the new bridges. No use of the framework axioms (Lattice,
Qubit, Admissibility, Record), registered scale, kinetic or realized
state primitives, fitted scales, purity, atomic phase law or mass gap.

First attempt. For each finite positive-time test Z let
f = D(1) − exp(−2m) D(0), using the reflected second differences.
A positive value detects failure. Try to show

    P(G complement) = sup_Z P(f > 0).

One test should suffice on any compact part of the failure set.
Apply amplification there, then combine by translating the terms
far apart with common error bounds. Check the topology of the
phase law. For a test using only moments try the sharp constant
in (E[f p(f)²])₊² ≤ C E[f² p(f)⁴] for all polynomials p.
An independent check is to maximize the ratio over measurable
weights, isolating the positive sign and normalizing by f there.
A successful formula would still require a bound C < 1. Other
routes are to localize to a finite non-Gaussianity witness or
to control the low momentum contribution by spatial estimates.

Lean API probe and compilation of PhaseBase from the combined
source f159344d79dc0e69d6e799da845e192d4d5148c5a53424bf4ef71aeb567f96b2
are in the serial queue. No new checked theorem yet.
