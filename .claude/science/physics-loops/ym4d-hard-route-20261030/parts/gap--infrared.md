lead: OpenAI/GPT-6/configured infrared-2975
lease_until: 2026-12-29T21:30Z

## State of attack

The [Clay target](../library/cmtev-contract-r8.md) is open. Work on the
lower spectral edge in one canonical SU(2) plaquette-energy phase.
Fix a candidate physical rate m > 0 and set r = exp(−2m).
For a positive-time test Z let D(k) be the second difference of
its reflected correlation at times 2k, 2k+2 and 2k+4.
The immediate question is whether for each Z some phase satisfies
D(1) ≤ r D(0). Can the phase depend on Z?

## Obligations

- gap: Find one common positive rate for all tests. Keep zero-norm
  tests, continuous spectrum and non-atomic phase laws.
- gap: Prove the full field, short-distance and spectral statements
  on the same vacuum theory for each required compact group.

## Requests

Check the order of the phase and test quantifiers before relying on
any proposed change. No external review yet.

## Work log

2026-12-29 19:08–19:13 UTC. Started from 2975aac2b671a703d917b83440dada859e440585,
the tip of astra/mass-gap-laptop on the local origin. That remote
offers no main, ai/execution or PR refs. Used the workflow at this
tip and searched cached main 8b11ae2bb95e as history. Isolated
sparse worktree and branch lock. Preflight passed with no local
memory cap or worker floor check. Open-ended run, one shared Lean
queue. Version job 1798571350-54643 returned Lean 4.33.1 at
819816b2e0a3. The API probe is queued. No new Lean result yet.

The [existing test](../lean/Excitation/Four.lean) requires simultaneous
decay in all components. The [spatial estimate](../lean/Momentum/README.md)
leaves small momenta open. The [train construction](../library/plan-2524-D-astra63.md)
§5.1 selects a designated phase using distant words. Searched the pack,
including FINISH, open-core, l17c, the CA index and Lean, for selection,
gapped components, a common violation, optimal phase and phase per test.
No matching proof identified. CA-III 10.7 concerns decay given clustering
or a gap. No novelty claim. [Jaffe and Witten](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)
give the target. No web result enters the proof.

Use the supplied scalar construction by Ethan Sussman and Levent
Alpoge, with Claude and Codex credited on their release. Check each
new implication in Lean. No use of the framework axioms, registered
primitives, fitted scales, Monte Carlo estimates or assumed gap.

First test. With two sectors that exchange a fast and a slow coordinate,
each coordinate separately has a good phase. This says nothing yet
about linear combinations. Try to build a single bad linear combination
in every phase if none has the desired rate. Use compactness for finitely
many violations, late times to amplify them and spatial separation to
control cancellations. A useful output would be a common slow state
prepared by one test and a bound valid at every later time.

Next try to measure this condition using only products of separated
observables in the original mixture. The alternatives are a direct
estimate on the Wilson conditional means, or an estimate on the
small momenta missed by the spatial windows. An equivalent
reformulation alone earns no lower bound.

19:21 UTC. Drafts in lean/Phase. API probe 1798571494-56136
confirmed compactness, full support and integral_comp_prod for
canonical decompositions. Several guessed Mathlib names failed.
Two proof checks in the serial queue. No proof status yet.

For each Z and phase x use the normalized slope

    d(k) = (D(k+1) − r D(k)) / r^k.

It increases by the squared-norm identity in Excitation.curved.
If no component has rate m, positive initial slopes define an open
cover. Take a finite subcover. The sum of the positive parts has
a strictly positive minimum α. The sum of r D(0) has some finite
maximum B. The secant bound and the tangent bound give

    k α ≤ ∑ r D(k) / r^k ≤ B + k ∑ d(k).

Take k > B/α. At that fixed age, the total defect is positive in
every phase. Each cross term for two different tests can be made
small in every phase at once by separating their spatial positions.
This uses the same inverse-square constants across components.
Combine one pair at a time and finally shift the whole test
forward by k. A compact minimum then gives a uniform margin.

For f equal to a single test's excess, try to recover min f ≤ 0
from high moments of b − f. If f(x) ≤ 0, full support detects a
neighborhood where f < ε/2, even if x has measure zero. For b
larger than ε and max f, some moment should exceed the same
power of b − ε. The canonical product rule expresses each such
moment by iterated limits of the original functional. This
could eliminate the component variable from the physical question.
It would still leave a sign estimate for Wilson correlations.

19:28 UTC. Early check 1798571715-57773 accepted increasing and
secant. Fixed a failed lemma name in amplify by clearing the
positive denominator. Drafted the combined proof and a checker
based on Momentum/verify.py. The checker expects 106 base and 31
new axiom reports. No verification claim from a draft.

Different derivation. In the spectral measure of T(1)² on the
moved vector, the normalized slope integrates (s−r)(s/r)^k.
The positive contribution dominates the positive part of the
initial slope. The negative integrand has magnitude at most
r/(k+1), by the finite geometric sum. Thus even continuous
spectrum near r allows a common k on the finite cover.

The preliminary endpoint uses the minimum q of all feasible
squared contractions over phases. The common excitation gives
q > 0, in the opposite direction to the missing q < 1. For
r < q a common positive defect δ should give δ r^k at each k,
also detected in the original finite torus data for sufficiently
late cutoffs depending on k. Polynomial decay is compatible
with this lower bound at every r < 1. Next test whether even
the choice of a rate can depend on the prepared state when
arbitrarily small, summable additions of distant tests are allowed.
