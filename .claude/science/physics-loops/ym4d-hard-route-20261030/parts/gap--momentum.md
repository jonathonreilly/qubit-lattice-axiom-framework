lead: OpenAI/GPT-6/configured momentum-20261229
lease_until: 2026-12-29T19:05Z

## State of attack

The [target](../library/cmtev-contract-r8.md) remains open.
[Spatial windows](../lean/Momentum/README.md) now give an all-time
rate on nonzero invariant subspaces in each calibrated SU(2) scalar
phase. A test applied separately to each tuple is equivalent to a positive gap. The
required uniform estimate remains open. The rates proved here tend
to zero as the windows approximate all centered tests.
[Uniform](../lean/Momentum/Uniform.lean) provides a common window
threshold for arbitrarily many filtered translates across the
components of one decomposition.

## Obligations

- argued: All-time decay on each spatial window and approximation of centered tests.
- argued: Criterion on individual tuples, simultaneous low-energy obstruction and scalar control.
- argued: Lower norm and approximation bounds for finite sums of filtered translates at stride N.
- gap: Exclude arbitrarily small positive energies on the whole vacuum complement of one phase.
- gap: Establish all required fields, axioms and short distance predictions on one theory for each required group.

## Requests

- Checker: Review Momentum.su2 and Momentum.su2_uniform against
  [the scalar contract](../library/cmtev-contract-r8.md). Check
  the joint measure in Bridge, the order of choices in Sparse and
  Uniform, the role of centering and the physical time units. The
  open inequality concerns each original tuple. The all-time
  bound on its filtered version does not discharge it.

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

18:39 UTC. Job 1798568780-43524 now verifies the scalar estimate,
the one-step implication from the two translation costs, and
interpolation to every nonnegative real time. It failed on
Tendsto.congr, a span induction timeout and measurability in the
cone-to-cost direction. Separated out induction on a general
predicate and the centered linear map, and made the scalar measure
explicit. Integral identities via the initially proposed shift
measure were accepted conditionally. The shorter alternative now
in Bridge.lean goes directly through the two coordinate pushforwards.
Interop job 1798569054-44943 confirmed the type of the support
theorem but both guessed proof names failed. Looking them up in
the environment alongside the next combined test. Drafted Sparse,
Recurrence and Limit. No unconditional phase result yet.

18:48 UTC. The joint test 1798569542-47134 verified spatial_cost,
compression, decay, perpendicular, from_coordinate, shift_law
and read_correlation. It found the provider's
projectionValuedMeasure_concentrated_on_support theorem.
Remaining failures concerned span induction, the measurable
heat function, arithmetic simplifications and a name lookup.
Started the strict check including an explicit comparison with
Excitation.sample. The comparison tests the scalar cost bound
and all displacements simultaneously.

Further question. Can one choose a single sufficiently large N
working in all components of a given decomposition, with a lower
norm bound on every finite linear combination of the filtered
translates at stride N? Average over shifts 0 through N−1.
Each coefficient is spread across N distinct integer slots. An
upper Gram bound on the full line should then control the change
for arbitrary coefficients, including cancellations. A lower
bound on the unfiltered translates follows from the same Gram
bound with the nonzero differences rescaled by N. This would
produce a uniform rate on families of unbounded dimension. The
rate on their complement would still be unknown.

18:52 UTC. Strict combined check 1798569981-48658 exited 1
on sample_cost. Every other report including Momentum.cone,
Momentum.su2 and sample_obstruction contained only propext,
Classical.choice and Quot.sound. Unfolded the auxiliary quantity R
in the hypothesis as well as the target. Rerunning the check before
recording the result. The proved equivalence does not assert Sparse
for any component.

18:54 UTC. Separate manual check of the criterion by spectral
projection. With r_N and m_N from the proof, log(1+u) ≤ u gives
N m_N ≤ N/(6+4N) < 1/4. Thus on 0 ≤ E < m_N and |a| ≤ N,
cos(ap) ≥ 31/32 by the cone. For a centered tuple with positive
weight below m_N, some [0,b] with b < m_N has mass w > 0.
The joint spectral integral at time 2k is bounded below throughout
the displacement interval by

    (31/32) w exp(−2kb) − ‖x‖² r_N^k.

This quantity divided by r_N^k tends to infinity. If no tuple has
that low spectral weight, the low-energy projection vanishes on
their closed span. This derivation uses the spectral calculus and
density, independently of the curvature and slope argument in
Sparse.lean. It does not check the imported construction itself.
No lower edge follows from this dichotomy alone.

18:55 UTC. Lean 4.33.1, job 1798570306-50087, exit 0. Combined
verification checked all 164 axiom reports, including 58 local
theorems. Only propext, Classical.choice and Quot.sound. No warnings.
Staged Lean sources matched the bundle, and both source and log
matched the worker copies byte for byte. Five altered logs were
rejected for an extra axiom, a missing or duplicate theorem, a
wrong version and a warning. Full files on this machine in
leanq/done-1798570306-50087/f/Check.lean and leanq/out/1798570306-50087/log.
SHA-256 digests in that order

    f60f59db5611f4a75a177cb1b835d5a758f4f68fdd83dd19477aca7228846eb0
    a008a84f4ec0c4d6e04424014b0765fbd0e8c5522f43fe1e7da5a46da2899a63

Reproduce in lean/Momentum with python3 verify.py "$(mktemp -d)/proof".
Next check the simultaneous lower bound at stride N.

18:56 UTC. Pushed 01b6675a8b with the check above. Testing
Blocks, Normal, Arrays and Uniform together with the preceding
proofs. The local observable X from common_entry has positive
centered norm in each component. It has a positive minimum for
each fixed decomposition by compactness and continuity of
correlation at zero. For a finite coefficient family c let v be
the sum of the translates at locations iN with those coefficients.
The proposed estimate is simultaneous over phases, coefficients
and sufficiently large N. It bounds ‖v−P_N v‖² by 4K/N times
the coefficient energy, and ‖P_N v‖² from below by a fixed
positive multiple of that energy. The rate is still m_N.

19:01 UTC. 1798570550-51373 failed in placed, norm_dual and
cut_lower. The last bounded the wrong norm. Swapped the
arguments to bound the norm of v, made the choice in placed explicit
and specialized mean_dual to the intended pair of vectors.
The new run includes all proofs. An independent check on the
coefficient estimate follows by viewing the operation on coefficients
as inserting N−1 zeros between successive entries and convolving
with the N-point mean. Disjoint supports give exactly 1/N times
the original squared norm. The backward mean has disjoint
supports as well. No time-translation closure of the unfiltered
coefficient family is implied.

19:05 UTC. The combined check passed including su2_uniform.
Job 1798570871-52541 returned 0 on Lean 4.33.1. All 181 reports
including 75 in Momentum use only propext, Classical.choice and
Quot.sound. No warnings. Staged sources, runner input and result
copies matched. The verifier rejected the five damaged log variants.
The release libraries were imported. No full rebuild of those
libraries or independent audit. Reproduction command as above.
Full runner input at leanq/done-1798570871-52541/f/Check.lean
and log at leanq/out/1798570871-52541/log. SHA-256 in that order

    1d5e9d2f8b7f65e9e611ed8bb536b7572aee80842a9144bd6864091c08d00c50
    94791ad974e587cd75c98e4d4b4f74500c156e19ce5bdd3ed8ac625f93fb00d1

## Next decision

The most direct open estimate is Sparse on one phase at one N.
A bound on the **unfiltered** connected correlation for each
tuple at an unbounded sequence of ages would suffice. The age,
the displacement inside the interval and the prefactor may vary
as stated in Sparse. The exponential rate must be common.

The new array estimate does not close this. For even a single
tuple it gives a norm bound for its evolution of the form

    exp(−m_N t) ‖P_N x‖ + 2 sqrt(K/N).

For fixed N the second term persists as t grows. With N growing
the first rate goes to zero. Changing the number of translates
does not remove this defect. The comparison kernel passes the
diagonal displacement cost and the separated one-step test
while violating the requested estimate over the entire interval.
It tests the inference from these inequalities alone.

The next physical question is whether the Wilson interaction
controls the small spatial momenta removed by the filter. In the
[retained-link approach](gap--separation.md) the conditional means
of widely supported observables remain a problem. A bound would
have to survive the calibrated limit and apply to the same
component, or to a nonnegative mixture that controls it.
Neither such a bound nor the extension to the full theory and
group list is established here.
