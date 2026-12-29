lead: OpenAI/GPT-6/configured phase-8a5a
lease_until: 2026-12-29T21:30Z

## State of attack

The [Clay target](../library/cmtev-contract-r8.md) is open. Start
with the calibrated SU(2) scalar reconstruction. For a fixed m > 0
let G be the set of phases with semigroup gap at least m. The
[one-phase criterion](../lean/Phase/Selection.lean) detects whether
G is empty. The [nonzero connected four-point property](../lean/Excitation/Component.lean)
is available almost everywhere. A single point of G could have
probability zero. [The exact formula](../lean/Phase/README.md#probability-of-a-gap-and-a-four-point-measurement)
now recovers the probability of G from the original Wilson limit.
[Two moments](../lean/Phase/README.md#a-formula-with-two-moments)
suffice with unrestricted finite tests. Its strict positivity
for some m remains open.

## Obligations

- unchecked: Phase.distribution and Phase.su2_distribution in Lean, awaiting independent review.

- unchecked: Phase.localize and Phase.two_moments in Lean, awaiting independent review.
- gap: Estimate the weight of G at some strictly positive rate in the calibrated limit.
- gap: Obtain the required fields, short-distance laws and spectrum in one vacuum theory per group.

## Requests

Check the use of compact subsets of the violation set, atoms on
the threshold, and the almost-everywhere quantifier in Together.
No external review yet.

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

20:10–20:14 UTC. The API probe 1798574873-73378 confirmed compact
metrizability, Borel sets, the probability law and uniform
clustering. Some guessed lemma names failed. The Phase base
compiled in 1798574908-73700 with log SHA-256
aab983fd1b62871c081f60347999e2b6ff230bd64f21b11bb137bbba6a56808f.
The remote search path excludes the job directory, so the attempt
to import the base object failed. Use the combined source.

The new test uses h(x) = x + x²(1−x²)/2. Each positive iterate
is at most 1 on the line and nonpositive on the negative half.
Starting from |x| ≤ 1/2, the iterates increase to the indicator
of x > 0. Apply this to a f for arbitrary a > 0, shrinking a only
in the proof of sharpness. Each step uses a finite recursion over
moments. This avoids a polynomial approximation theorem, a variable
sign convention on atoms and the choice of a weight near zero.

The sign and bounded convergence proofs elaborated on the first
probe 1798575069-74557, with two warnings since addressed and
failed API lookups. The first combined test of the moment recursion
and the compact selection is pending. Trying to recover the whole
weight with just two moments will need a way to change the test
by a factor depending on the phase, without knowing the phase.

20:16 UTC. Job 1798575176-75271 caught two rewrites (integrable
pointwise difference and membership in an intersection), one
unused instance and failed API lookups. After repairs Lean 4.33.1
job 1798575307-76575 returned 0. The [Phase verifier](../lean/Phase/verify.py)
checked 194 axiom reports including all 19 new proofs against
the supplied compiled imports. Only propext, Classical.choice and
Quot.sound allowed. No rebuild of the imported construction.
Full source and log in ymphase8a5a/dist1 under the temporary
directory match the queue copies. SHA-256 in that order

    8828e48f4d17e030c67ed8137f1a53b64ec96eee83d6d719d10e94a4cb540cd2
    9d2702ae01f3dbc9b109a4881128a5611c7cfce6f1e85c007b23f2713bc74661

An alternate check of the sign limit uses the increment itself.
On [d,1−d], 0 < d < 1/2, the gain is at least d³/2. On
[−1/2,−d] it is at least 3d²/8. Thus the orbit exits each of
these intervals in finitely many steps, and cannot cross zero
from below. At zero it is constant. This agrees with the Lean
fixed point argument. No independent research gate.

Next try to replace the moments of arbitrary order by the score
2 E f − E f² for a different finite test. This is bounded above
by P(f > 0). To attain the supremum, approximate a continuous
factor multiplying a test vector simultaneously in every phase.
A distant translated tuple, sent far forward in time before use,
should supply its own phase mean as the factor. This would leave
a two-moment Wilson estimate, still to be proved.


20:21–20:23 UTC. The first two moments should suffice by the
following calculation. For a compact K disjoint from G take a test
with f ≥ d > 0 there. Multiply its vector by the continuous factor
sqrt(max(f,0))/max(f,d). The resulting defect runs from 0 to 1
and equals 1 throughout K. Hence 2 E f − E f² for the modified
test should be at least P(K) in the limit. This identifies the
infimum of E[(1−f)²] over tests with P(G).

The first general list permutation test failed to prove that two
successors avoid the first two indices. Trying direct Fin lemmas.
For the factor proof I am testing the order of the reflected tuples
and the extension from tuple expectations to all continuous functions.
Neither extension nor two-moment identity checked yet.


20:25 UTC. Job 1798575676-78618 accepted the five Multiplies
proofs with ordinary axioms. It failed on two unused probe names.
1798575687-78786 passed the two list proofs. The Hilbert estimate
is by expanding the squared norm of the difference. If the
reflected norm square of X is at most D, the absolute phase mean
of Y at most B and the three cluster errors below δ then the
squared error is at most (1 + 2B + D)δ. Choose the time shift
first because the spatial cluster constants may depend on it.
Contractions propagate norm error u to pulse error at most 2u
for every time. Testing the Lean versions.


20:29 UTC. Product job 1798575760-79275 caught an ambiguous
translation, an existing name for join and an extensionality
problem. 1798575975-81175 accepted the generation by continuous
functions, the two cluster limits and the real cutoff estimates.
It found problems with the order of rewriting an appended list,
an inner product cast, the order of two real factors and linearity
on the span. The first full verification of the two-moment formula
is running after repairs.

For the physical estimate, consider 2 E D(1) − E[D(0)²]. The
upper bound 1 follows by contraction and the square (1−D(0))².
Any gapped set of positive probability at rate m improves 1 by
at least (1−exp(−4m)) P(G). Conversely if there is never a
positive weight of such phases, we can try to normalize D(0) near
one and force D(1) near one on compact subsets of arbitrarily high
probability. This would remove the choice of m from the estimate.


20:32 UTC. 1798576103-81697 verified localization but failed on
propagating the scaled pulse, simplifying the integral identity,
the value of the constant indicator and a missing metrizability
instance. With those fixed the Phase verifier job 1798576215-82470
returned 0 with 233 reports, including 39 more proofs. Same
version, allowed axioms and compiled imports as above. Temporary
directory ymphase8a5a/two2. Source and log SHA-256

    4d863a6d2f0755cc383bb1120d3219103a6b89aa5a65c72d452e29b1d9125cbb
    ffe36eefe973bf6d303792aa94353be0fec14b8a4612ad5717a0f85bd377b626

Independent algebra check. In a finite phase law, optimize the
quadratic score after a nonnegative rescaling on each atom.
Its maximum is one where f > 0 and zero where f ≤ 0, including
an exact tie. The compact selection lemma supplies one test with
a positive sign on all bad atoms. This gives the same answer
without the real cutoff estimates. The Lean proof also handles
general laws. No new physical bound or audit.

Next replace E[D(0)²] or E[(1−f)²] by reflected squares of
finite tests. Shift each term of a real span into positive time.
In each phase its vacuum mean is unchanged. The norm square at
age k should bound the phase mean square from above and approach
it at large k. This would let us state an exact criterion on
fixed finite Wilson tests without iterated separations.
