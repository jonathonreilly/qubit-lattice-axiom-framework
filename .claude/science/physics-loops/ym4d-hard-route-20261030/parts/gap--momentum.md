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

18:11 UTC. Inventory job 1798566684-29239 returned 0. It exposed
pairJointSpectrum, isJointSpectrum_energyMomentumPair and
jointSpectralProperties_hold. Checking their types and how
the support statement is represented before using any of them.
The next test includes the combined Excitation source, pinned
by SHA-256 3b40c10f46b1d5c1b645003c231622b5d26016a966f0a9ec24224857ad11d386.
The new proofs remain drafts.

Added the time interpolation, passage to every centered positive
test and proposed phase statement. The proof of approximation
uses the same window for all terms of a linear combination.
For an independent check of the constant, on the sign-selected
space one has 2 Re ⟨x,Ax⟩ ≤ ‖x‖². For each point of the cone,
1 − cos u ≤ |u| by integrating sine, also ≤ 2. Hence
(1+2E)(1−cos u) ≤ (N+4)E ≤ (N+2)2E and the previous step
follows. This manual check shares the cone hypothesis. No
independent review or grant of scientific status.

18:24 UTC. The first operator test (1798567013-32455) failed.
Lean accepted the closed kernel, cutoff membership, time invariance
and positivity there. It rejected a trigonometric lemma application,
a coercion when using symmetry and two inner product rewrites. The
integrated estimate depends on the failed scalar proof. Replaced
the scalar estimate with the quadratic lower bound on cosine near
zero. The proof inventory (1798566889-31451) identified the
functional calculus on the extended pair measure. Checking which
provider facts give uniqueness and support for this measure. Probe
exits with errors are diagnostics only.

18:30 UTC. In the combined test (1798567611-36640), Lean
checked the spatial means estimate and the squared cutoff error
for each centered tuple. One time step on the window, interpolation
and the integral estimate still had errors or timeouts. New check
queued. The first spectral route attempted to identify the shift
measure chosen by the provider. The reconstruction at the limit
has direct identities for the two one-dimensional generators,
whereas properties_of_axis has hypotheses on an earlier version of
the reconstruction. The law probe 1798568619-42473 identified
GeneratorFlowTheorem and the two marginal uniqueness statements
despite two failed name lookups. Use calculus_imageMeasure on the
joint measure from energy domination. Identify its marginals using
only uniqueness of the one-dimensional coordinate spectral measure.
No change to the reconstruction hypothesis.

Investigating an additional test on one tuple at a time. For an
orbit with squared norms D(k) a ratio above r at any age propagates
to all later ages by curvature. If r ≥ 1 − 1/(4+2N), the cone
estimate would make the signed correlation above D(k)/2 for
*every* displacement |a| ≤ N at those later ages. Try to reduce
the missing lower edge to an upper estimate at just one such
displacement at arbitrarily late times per tuple. This would
still require new physical input.
