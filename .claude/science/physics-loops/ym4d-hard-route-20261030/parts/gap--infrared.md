lead: OpenAI/GPT-6/configured infrared-2975
lease_until: 2026-12-29T21:30Z

## State of attack

The [Clay target](../library/cmtev-contract-r8.md) is open. The [phase selection result](../lean/Phase/README.md) concerns
the calibrated SU(2) scalar limit. For a fixed m > 0, one phase
has gap m exactly if every finite positive-time test satisfies
D(1) ≤ exp(−2m) D(0) in some phase, which can depend on the
test. D is the second difference of its reflected correlation
at times 2k, 2k+2 and 2k+4. The optimal squared contraction q is
attained and lies in (0,1]. Its strict upper bound remains open.

## Obligations

- argued: Phase.select, Phase.trial_iff and Phase.su2 for the SU(2) scalar limit.
- gap: Find one common positive rate for all tests. Keep zero-norm
  tests, continuous spectrum and non-atomic phase laws.
- gap: Prove the full field, short-distance and spectral statements
  on the same vacuum theory for each required compact group.

## Requests

Checker requested for Phase.su2. Review the phase and test
quantifiers, the use of clustering constants uniform in the phase,
the product formula at iterated infinite separation and the finite
torus cutoff order. No external review yet.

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

19:34 UTC. Partial check 1798571904-58967 returned 1 on the
old amplify name and an extra API probe. Clean reports for all
ten proofs of Shift, Mixing and Combine. The complete draft run
1798572219-61167 is still pending.

New test. Require normalized preparations Z_i, with the moved
norm of Z_j − Z_i at most 2^(−i) in every component for j ≥ i.
Allow the factor r < 1 and the prefactor B to depend on the
sequence. For arbitrarily late k, allow arbitrarily late i to
give D_x(Z_i,k) ≤ B r^k in some x that can vary with k and i.

To challenge such a rate let r_n = q − q/(n+2). Add a tiny
multiple of a test with positive defect at r_n everywhere.
The tangent estimate eventually beats 5(n+2) r_n^k in every
phase. Translate far enough at that fixed k, then keep the
total future norm below sqrt((n+2) r_n^k). Reserve half the
remaining budget at every step. For every later approximant
the readout then exceeds (n+2) r_n^k. The secant inequality
propagates this last bound to all later times. This would
give one preparation witnessing all rates below q. Draft only.

19:35–19:42 UTC. Check 1798572219-61167 returned 1. Fixed the
curvature rewrite at function type, the continuity induction,
subtraction congruence and membership in the compact feasible
set. Used a typed function equality in the new obs_curved.
A local script error interrupted adding the sequence extension,
so the next check covered exactly the nine original modules.

Lean 4.33.1 job 1798572953-64662 returned 0. Combined source
8572a1a855d29e9452e136a1de55ccb42e50f6a5e565c936ff593572d346188c
and log 7a8a0fddde449da489f14ab1f0024c1da1413034b6ee14b40ba038eb8f2503cb
match the runner copies byte for byte. Local files under
ymir-check/whole2 in the temporary directory.
138 axiom reports including all 32 new proofs. Only propext,
Classical.choice and Quot.sound allowed. The verifier rejected
a wrong version, a duplicate, an extra axiom, a warning and a
truncated log. Supplied compiled imports trusted, no rebuild
of the external construction. Lint skips the hidden pack.

This verifies Phase.su2 including the rate criterion, the moment
formula and the persistent lower witnesses for 0 < r < q. The
sign q < 1 stays open. No external review or promotion. Next
seek an unconditional quartic decay estimate for every fixed
test and a preparation respecting even that estimate.
