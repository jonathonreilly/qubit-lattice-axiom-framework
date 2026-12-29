lead: OpenAI/GPT-6/configured momentum-20261229
lease_until: 2026-12-29T19:50Z

## State of attack

The [target](../library/cmtev-contract-r8.md) remains open.
Start on the calibrated SU(2) scalar theory. Seek a positive rate
independent of temporal translates. An estimate for spatially filtered
states could give a partial result if it is uniform in time, holds on
actual nonzero states and specifies the unresolved low momenta.

## Obligations

- gap: Exclude arbitrarily small positive energies on the whole vacuum complement of one phase.
- gap: Establish all required fields, axioms and short distance predictions on one theory for each required group.

## Repo search

2026-12-29 17:46–17:50 UTC. Isolated worktree from 0412611778c0,
the tip of the sole advertised branch astra/mass-gap-laptop.
No time limit. The local remote lacks main, ai/execution and PR refs.
Used the workflow and references at that tip, searched cached
main 8b11ae2bb95e as history and checked the premise registry.
No framework axiom, primitive, fitted mass or assumption of a gap
enters this problem. Worktree lock acquired. Preflight accepted a
push dry run and flagged high load. No worker or numerical job.

Searched the pack for forward cone, high pass, momentum cuts, binomial
filters, spatial stencils and phase selection. The finite torus
momentum counts in gap-solve10-astra62 and the temporal symbol in
plan-2579-L-astra63 concern other estimates. The closest proof here
is [the spaced family](../lean/Excitation/README.md), a bound on
one time step. FourTimes in Four.lean requires every positive-time
test. Component.lean supplies a single phase with a moving vector
and a conditional conclusion. No matching proof identified. No
novelty claim. The [problem statement](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)
p. 6 gives the spectral target. The web search supplied no proof input.

## Work log

17:50 UTC. Confirmed Lean 4.33.1 at 819816b2e0a3. Probing the
forward cone and spectral measure API of the supplied construction
by Ethan Sussman and Levent Alpoge, with Claude and Codex credited
on their text. Test whether spatial differences give a contraction
uniform through repeated time steps. A bound on a changing test
would need control of its initial norm. A rate on any one momentum
band still leaves momenta near zero open. Alternatives are phase
selection from separated moments and a relative variance estimate
on Wilson links. An average over the full phase law could impose
a stronger condition than the requested single phase. No estimate
on that average is being assumed.

17:58 UTC. Drafted Cost, Window, Mean and Spatial. For N ≥ 1,
let A be the mean of shifts 0 through N−1 along one spatial axis.
Set B = I − A − A*. The candidate subspace is the kernel of the
negative part of B. It is closed and time invariant if the time
and space operators commute. On it the real correlation with A is
at most half the squared norm. On a joint spectral point with
|p| ≤ E, the inequality

    1 − cos(ap) ≤ (2 + N)(1 − exp(−2E))    for |a| ≤ N

follows from 1 − cos(ap) ≤ min(2,2NE) and 1+2E ≤ exp(2E).
Together these give squared contraction factor 1 − 1/(4+2N).
Try to approximate centered local vectors by applying the positive
part of B. The error is at most the norm of (A+A*)x. Inverse-square
clustering bounds its square by a constant depending on the tuple,
divided by N. The rate deteriorates as N grows.

The first Lean probe confirmed that EnergyDominatesMomentum is a
joint-spectrum inclusion for a pair of unbounded operators. It
failed on two name lookups. It does not by itself give the heat
and translation integrals against one scalar measure. More probes
and a preliminary proof check are in the serial queue.
