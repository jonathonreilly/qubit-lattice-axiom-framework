lead: OpenAI/GPT-6/configured excitation-20261229
lease_until: 2026-12-29T17:44Z

## State of attack

**The mass gap remains open.** The [proofs and their scope](../lean/Excitation/README.md)
at 02ad525f1f cover the vacuum and excitation in the calibrated
SU(2) energy construction, a uniform one-step estimate on spaced
sums, the failure of global compactness and a scalar comparison.
The four-time criterion is proved. Its positive-rate inequality
for all tests is open. The last section ranks what is missing.

2026-12-29 16:20 UTC. Started from f348b67fde3b on astra/mass-gap-laptop.
[Contract §0.1](../library/cmtev-contract-r8.md) requires the positive
finite gap in a common theory for each compact connected group with
simple Lie algebra. The first application here is to the fixed SU(2)
energy observable in the supplied Sussman–Alpoge Lean construction.

The **positive drop** question comes from [Threshold](../lean/Collective/Threshold.md)
for the actual [finite moments](../lean/TorusRedraw/Fixed.lean) of that
construction. A static random constant gives positive connected moments
and zero drop. Test whether the canonical decomposition excludes it via
the component non-Gaussianity or whether a sharper construction lemma is
needed. A second question is whether a slow positive-energy component can
be bounded using the Wilson interaction. Neither the existence of a drop
nor a bound on a single vector proves a common lower edge.

## Obligations

- argued: Excitation on the reconstructed scalar space -> positive finite upper bound on any common semigroup gap
- argued: Uniform one-step bound on all spaced translates of one test -> restricted four-time estimate
- argued: Failure of compactness for every fixed time -> test of one proposed argument
- argued: Polynomial comparison kernel -> separated sums alone cannot certify exponential decay
- open: UniformDecay on its entire moving subspace -> positive lower bound
- open: CommonTheory including all required fields, short distance properties and groups -> contract

## Requests

- Checker: Review Excitation.component and Excitation.su2 in c02627286b
  against the scalar part of contract MS1 and the fixed-observable
  limit, especially same-phase scope, time units and the order of
  quantifiers in FourTimes. These feed the rate question, without
  proving MS1. Cross-provider review pending.
- Checker: At 02ad525f1f review Excitation.line_tests for the
  four-time estimate, Excitation.noncompact for the compactness
  argument, and sample_passes plus sample_fails for the scope of
  that estimate. Check the order of the spacing and coefficient
  choices, passage from the phase integrals to torus differences,
  the subtraction of the vacuum and the time units. Check the
  separate cone representation by hand. These results bear on
  UniformDecay. The comparison is external to Wilson theory.

## Work log

16:16–16:20 UTC. Fresh worktree from the local remote's sole branch.
Cached main 8b11ae2bb95e for methodology, 41 files differ per preflight.
Live main, ai/execution and open PRs unavailable. No framework axioms or
primitives used. Lean 4.33.1 (819816b2e0a3), runner with Mathlib and the
November imports. Queried the definitions before using the export.
No time limit requested. One record updated here as the work proceeds.

16:21–16:30 UTC. Preflight accepted the local environment and digest.
Its optional worker-role check refused the label GPT-6@configured.
This session continues directly as the configured author, with no
worker dispatch or claim of a different model. API lookups Facts and
Components found some unknown names. In particular the component
callback yields a Schwinger representative, not equality of tuple
functionals. The membership and rank fields are in the stronger
ergodic theorem before projection. I am retaining the first-passage
pair for the original six witnesses and rebuilding Q on positive
indices to access that theorem. Lean jobs are serialized here.

The source comparison in library/sa-ym4-lean-trajectory-check-astra62.md
lines 76–84 pointed out this distinction. Read the fixed-observable and
frequent-passage proofs in local copies of Formulation, and inspected
the installed ComponentProperties. The latter includes inverse-square
clustering and a kernel assertion. Neither implies a rate on a moving
subspace. There is also a useful positive result to seek for the lower
bound question. Allow *arbitrary* static correlation. A second
difference of the squared orbit is a squared norm after applying
1−T². If this new sequence is O(r^k) at unbounded ages in the mean,
try to force the sharp first-step inequality on **every** canonical
component. Test by integrating the positive part of a tangent bound.
Full support and continuity must both enter. Compare the different
finite-character, two-level argument of row 2675, lines 701–755.
No finite number of components is intended here.

16:31–16:37 UTC. First selection build failed on the positive-integer
to natural-number cutoff coercion. Added the explicit composition.
Trial and Mix1 confirmed the fixed-vector and scalar tangent lemmas,
but failed on dimension, continuity and the type of a positivity
hypothesis. Retained the failure logs outside Git. The current source
works with an affine combination of three *raw* correlations. Prove
that it equals the limit of second differences of the centered torus
values and the integral of the corresponding phase observables. This
avoids interchanging a product and an integral. Reverse implication to
be checked by integrating a bound with amplitude equal to the zeroth
value in each phase. Neither direction supplies the missing estimate.

16:38–16:42 UTC. The runner now checks recover, select, the original
rich projection, barycenter and average. In job 1798562119-2336 their
axiom lists were propext, Classical.choice and Quot.sound. The job
also contained failed API lookups, so this is not a clean suite run.
The construction contains a stronger quantitative result to extract.
For each permitted separated bump pair, write the mixture and phase
two-point cumulants as one common main term times correction factors.
For error e between zero and 1/3 the upper factor is at most
(3/2)(4/3)^4, the lower at least (1/2)(2/3)^4. Their ratio is 48.
The mixture value is strictly positive, whence the common main term
is positive too. Prove the phase bound, then place two translates of
a single bump in the two time half-spaces. This could rule out a
purely static signal without any assumed purity for the mixture.

16:43–16:49 UTC. Job 1798562157-2627 checked tangent and separate
together, orbit_diff, fixed_of_equal, range_full and from_moved. Two
type issues and one name error in other lemmas failed the job. Use
real convergence for the dyadic times, the rank-one characterization
and explicit complex casts for curvature. The installed
vacuum_clustering_in_time statement concerns FunctionalReconstruction.
I am using a direct argument for the other reconstruction. It suffices
to take a time-fixed w orthogonal to the vacuum and pair it with each
positive-time basis vector. After shifting and centering the latter,
the square of the pairing is bounded by a constant times t⁻². Hence
it is zero. Use density. I also drafted the conversion of the
two-point connected function to a non-vacuum vector and the common
positive finite upper bound.

A check on the remaining lower bound uses the exact sequence
1/((k+1)(k+2)), the moments of (1−q)dq on [0,1]. Its second
differences have numerator 6 and denominator the four successive
integers starting at k+1. Successive ratios (k+1)/(k+5) tend to 1.
This does not describe the Wilson law. It tests the inference from
an inverse-square estimate and spectral positivity in isolation.

16:50–16:56 UTC. In job 1798562666-6345, rich with the sharpened
error bound and positive_pairs checked, including the constant 48.
The same holds for exp_readout and all_iff, which identifies the
criterion for all components under fixed-vector uniqueness. The build
failed on a name collision for the ambient space, ambiguous center,
a pointwise congruence treated as an eventual equality, and exploratory
lookups. Isolated the source sections and corrected the proof calls.

The additional four-lag condition compares the two successive
second differences at physical lags 0, 2, 4, 6. It should be automatic
with a rate depending on each fixed finite-dimensional test subspace,
by compactness after removing the null space. Check that in Lean.
Independent arithmetic in checks.py (local Checks.log) passed on
3,179 exact rational two-atom examples with an added static part,
200 integrals of the cubically weighted scalar moments, and the error
ratio at 101 points including the endpoint. These are finite checks of
normalizations only. An alternate argument for phase separation uses
Cauchy–Schwarz to give $a_{k+1}^2≤a_k a_{k+2}$. A strict first-ratio
violation persists on an open neighborhood with both $a_0$ and the
ratio excess bounded below. Its positive mass forces the integrated
normalized tail to diverge geometrically. The formal proof instead
uses the tangent estimate.

16:57–17:00 UTC. In job 1798563230-9125 the cutoff passage
readout_limit and test_iff, the four-time criterion four_iff,
motion, mean_motion, ceiling and the inverse-square example checked.
This build failed on support geometry, simp calls under the inner
product, partition enumeration, order embeddings and the final
witness assembly. The nonzero-vector target of contract §0.3 MS1
calls for the same phase as the scalar Euclidean data. Added an
explicit selection using the export's full-measure smooth
non-Gaussian condition. Test the resulting vector at every finite
time. No assertion of the full (E) or (G).

17:02 UTC. Main3 verifies the direct fixed-vector argument in
unique and the compactness estimate finite_rate. It failed in
translating a supremum, computing the partition predicate with a
noncomputable decision instance, and transferring finite generation
to the Hilbert image. Use the explicit predicate for covering two
entries, and Module.Finite for the algebraic domain. Submitted the
whole development without the exploration commands through verify.py.

17:06 UTC. Proof1, job 1798563731-11425, failed only on identifying
the partitions of a two-element set. The equality used a classical
decision procedure for a finite union. Switched to the elementwise
statement of coverage. In this run positive_cross and restricted both
passed with the standard three axioms. Proof2 adds the positive
first-difference statement at every fixed lag for the same test
used in the selected component. It is still in the queue.

17:09 UTC. **Lean passed**, source at c02627286b, runner job
1798563958-12430 returned 0. [Reproduction](../lean/Excitation/README.md).
The complete new suite including all 20 files gave 55 reports here
and 8 from local dependencies. Each lists exactly propext,
Classical.choice and Quot.sound. No warnings. Checked that the
combined source includes the 20 proof bodies verbatim and matches
the index. Tested the log parser against both the failed run and
a report with a placeholder axiom. It rejected both. SHA-256 below.

- source `d7d4b448e8bfa622b7028aba0f00723a9e10ff7869fe94560f83f2fc7df88acb`
- log `8ea16b28a56d3cb1f1adaaf107078330a5dcb27802e172a5b53c1bdd6c214028`

The physical conclusion here is a strictly positive first drop for
a common test on the calibrated torus sequence and a non-vacuum
vector in the selected non-Gaussian component. Every canonical
component has a unique time-fixed vacuum and a nonzero signal.
All these statements hold without assuming a gap. The bound from
two successive second differences goes in the **upper** direction.
The four-time criterion gives a common positive rate on all phases
if established for every test. Every fixed finite-dimensional space
does admit a rate, possibly different for each space.

17:12 UTC. Try to extend the compactness step. Test whether spatial
translates of the common excitation preclude compactness even after
a fixed time step. This test concerns the actual SU(2) phases.

17:19 UTC. The reconstruction supplies spaceShift, a unitary
representation fixing the vacuum and commuting with timeShift.
Retained the actual upper tuple in common_entry. After subtracting
the vacuum, its spatial translates have the same nonzero norm even
after evolving for a fixed finite time. At fixed k the real pairing
between images k and n should tend to zero as n tends to infinity,
by the inverse-square bound at spatial separation n−k and time 2t.
A strongly convergent subsequence would give a limit orthogonal
in the real inner product to itself. This would rule out a compact
time step on the vacuum complement in every canonical component.
Proof3 submitted. Probe logs Spatial and Unitary include the unknown
lookup names as well as the declarations used.

17:22 UTC. New decision. Compactness can fail without small
energies. Try a bound on all complex linear combinations of the
translated states at once. The clustering estimate gives summable
off-diagonal Gram entries for sufficiently widely spaced points
on a line. If the fixed one-step drop dominates both Gram errors,
the rate for a single step stays positive even as the number of
translations grows. A proof must exhibit a lower norm bound on the
whole family. The test is stronger than checking individual
translates. Extending it to repeated time steps or to arbitrary
shapes is a separate question.

17:25–17:27 UTC. Proof3, job 1798564766-16092, failed on a
coordinate reduction, the final contradiction at the supposed
maximum, missing imported names and the limit comparison.
escape, shift_pair, shift_ortho and shift_norm checked. The next
build expresses the complex pairing in terms of real correlations
and translates the actual test tuples. For translated Z use the
vector T(k)(1−T(2))x as in the four-time test. The expected
off-diagonal bound for the squared-norm matrix is
4C/(L² |i−j|²) at spacing L above the clustering radius. This
allows summation with arbitrary coefficients even as the number
of terms grows. Proof4 and the separate Gram estimate are queued.

17:31 UTC. Gram1 job 1798565080-17756 found issues with a
subtraction injectivity lemma, summability of the integer kernel
under unfolding, and the order of a double sum. Fixed these for
the joint run. Independent stress test for the next implication:
at times 2k and squared distance r² use the scalar kernel
1/((k+1)(k+2)+r²/4). At zero distance this is exactly the sequence
in Tail. Its off-diagonal entries are bounded by 4/r², so the
spaced tests should all pass despite the failure of any positive
exponential rate. Check that claim separately from the SU(2)
construction.

17:33 UTC. Exact rational checks outside Lean (arrays.py,
Arrays.log) used spacing 32, transverse offsets optional. All
3,125 coefficient choices among 0, ±1, ±i on five locations,
then 200 irregular arrays with Gaussian-integer coefficients,
passed both expected inequalities. At k=995 the singleton ratio
is 249/250. This is a test of the attempted inference, with no
physical conclusion from sampled cases. The analytical comparison
uses the full quadratic form, including off-diagonal terms. Wrote
the separate forward-cone calculation by hand in the README. I
also found that two auxiliary lemmas checked as part of the proof
had no individual axiom request. Added requests for coord, advance
and a complete coverage check to the runner.

17:34–17:35 UTC. Proof4 job 1798565215-18652 checked the
conditional compactness proof compact_rate but failed on the
centered pairing, the representation of a spatially shifted test
and rewriting vacuum invariance. To identify the shifted vector,
apply the reconstruction law also at spatial shift zero to that
translated test. Proof5 includes the bounds for sums in arbitrary
locations with one spaced coordinate, the finite cutoff assertion
and the scalar comparison, with 106 requested reports.

17:39 UTC. Proof5 job 1798565706-21823 verified noncompact,
vector_shifted, signal_sub, the summable kernel proof, batch_estimate
and both sample_passes and sample_fails. The full build failed
because uniform_margin required a Nonempty instance for the phase
space. Obtain a member explicitly from the probability law in
arrays. Started Proof6. All prior logs are retained with the
combined sources outside the repository.

17:43 UTC. **Full excitation suite passed** at 02ad525f1f,
Proof6, job 1798565992-22821, status 0. All 27 sources and 98
local theorem reports, plus 8 reports for local dependencies.
No warnings. Every report lists exactly propext, Classical.choice
and Quot.sound. The input and log match the runner copies byte
for byte. All source bodies match the staged versions. Checked for
placeholders, new axioms and native decision procedures.
Reproduce with `python3 verify.py "$(mktemp -d)/proof"` from
[the proof directory](../lean/Excitation/README.md).

- source `3b40c10f46b1d5c1b645003c231622b5d26016a966f0a9ec24224857ad11d386`
- log `d8870f40f901a4a309c856592e4608fcba27f1ff15263e38806f4fa0d3887511`

The scope is the combined proof on the supplied Lean 4.33.1
installation. The imported November construction and Mathlib
were not rebuilt. Unrelated repository projects were not run.
The only advertised local origin branch is astra/mass-gap-laptop.
No hosted PR, outside posting, cross-provider check, finding on
other groups or review of the entire campaign. Returning the part
for independent review.

## Ranking and next decision

1. **Common lower edge for the calibrated scalar observable.** The
   strongest remaining target here is a Wilson estimate which
   survives changing the temporal shape of the test. Already for
   one tuple, include every positive-time translate of that tuple
   with the *same* rate. At integer translates this would require
   $D_X(k+1)≤r D_X(k)$ for all $k$, for a single $r<1$. Even this
   is open. The scalar comparison passes the separated-sum test
   and violates this requirement. For the full four-time route
   the rate must also be independent of the tuple and valid on
   all positive-time linear combinations. The common-phase
   conclusion here would be stronger than the request for one
   gapped phase of this observable.
2. **Physical input.** The main alternative is to use a
   conditional variance inequality for the actual Wilson
   transfer. The unresolved step is uniform suppression of the
   collective conditional means on retained links. The individual
   patch comparisons in [TorusRedraw](gap--torus-redraw.md) and
   the retained-link tests in [Separation](gap--separation.md)
   do not furnish this estimate. One would need to match the
   estimates to this observable and limit. The direct physical
   estimate through the regime of order-one coupling remains the
   hardest untreated step. There is no argument here to extend
   strong-coupling bounds through it.
3. **Full theory.** Even a positive answer to 1 would leave the
   construction and identification of the full field content on
   the same phase, the required short-distance assertions and
   the other compact simple groups open here. No assertion of
   MS1 or a change to the campaign endpoints.

After review, test a relative loss estimate on the finite Wilson
observables at increasing time shifts, using the plaquette
interaction. The clustering constant bounds absolute errors.
These can be much larger than the quantity being tested. Taking
more spatial translates or increasing the spacing leaves the
singleton test unchanged. Further iterations of that summation
argument alone give no evidence of a lower edge.
The obstructions are scoped checks of particular inferences.
No route is being retired by this part.
