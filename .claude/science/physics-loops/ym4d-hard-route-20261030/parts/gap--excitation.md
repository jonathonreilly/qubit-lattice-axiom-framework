lead: OpenAI/GPT-6/configured excitation-20261229
lease_until: 2026-12-29T17:15Z

## State of attack

2026-12-29 16:20 UTC. Started from f348b67fde3b on astra/mass-gap-laptop.
[Contract §0.1](../library/cmtev-contract-r8.md) requires the positive
finite gap in a common theory for each compact connected group with
simple Lie algebra. The first application here is to the fixed SU(2)
energy observable in the supplied Sussman–Alpoge Lean construction.

Try to prove the **positive drop** in [Threshold](../lean/Collective/Threshold.md)
for the actual [finite moments](../lean/TorusRedraw/Fixed.lean) of that
construction. A static random constant gives positive connected moments
and zero drop. Test whether the canonical decomposition excludes it via
the component non-Gaussianity or whether a sharper construction lemma is
needed. A second question is whether a slow positive-energy component can
be bounded using the Wilson interaction. Neither the existence of a drop
nor a bound on a single vector proves a common lower edge.

## Obligations

- open: Excitation on the reconstructed scalar space -> positive finite upper bound on the spectral edge
- open: UniformDecay on its entire moving subspace -> positive lower bound
- open: CommonTheory including all required fields, short distance properties and groups -> contract

## Requests

Cross-provider review pending. No scientific standing assigned here.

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
