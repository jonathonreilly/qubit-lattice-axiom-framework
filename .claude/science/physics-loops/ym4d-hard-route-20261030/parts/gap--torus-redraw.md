lead: OpenAI/GPT-6/configured torus-redraw-20261229
lease_until: 2026-12-29T13:23:00Z

# From a prediction on a periodic cube to a mass gap

## State of attack

2026-12-29 12:28 UTC. Started at ffcbeae54b2b on astra/mass-gap-laptop.
The local origin exposes only this branch. Rules use the cached main
8b11ae2bb95e. Neither main nor ai/execution was fetchable. This is the
single live record for this attempt. No user time limit. Checkpoint every
30 minutes or at a change of direction. Lean reports 4.33.1, 819816b2.

Goal per GOAL.md and contract r8 §0.1 is a full positive finite mass gap in
one qualifying theory on four-space for every compact connected simple
Lie group in that contract. First try the Wilson SU(2) shear. Existing
fixed-observable Lean assembly requires a neutral seed that remains open.
See [prior work](../prior/torus-redraw.md).

First test the slab argument in 2732 §3 on a symmetric torus of time
period 2h. At fixed physical displacement d and age k, compare the
variance lost to a redraw with the decay of the reflected shear pair.
The cube gives exact reflected norms at opposite walls. After a shift the
exteriors need not be nested. Try to control the loss from the distant
wall, or cancel it exactly. Test identities on a small positive transfer
before generalizing. A bound charging the whole prediction to that wall
would be inconclusive. Next attack the required magnitude on Wilson data.

All physical and reconstruction inputs remain explicit. No framework
axioms or primitives, target values, numerical fits or new physical inputs
are used to justify estimates. No independent check yet.

12:35 UTC. Found that bounding the far wall via thermal trace curvature
or small communication has already been attempted (2717 §§86–87, 96–98
in `library/astra63-information.md.gz`). Those assumptions remain open.
A different calculation uses all predictions f_i on the same opposite
cuts. Write N_i for their squared norms and L_i for N_i minus N_{i+1}.
Reflection gives the square of f_i minus f_{i+2} as L_i minus L_{i+1}.
After redrawing the near wall with its new pin d steps back, the retained
square is at most the same difference at i+d by exterior nesting.
Summing m terms from k should therefore put the total redraw loss between
L_k − L_{k+m} − L_{k+d} + L_{k+d+m} and L_k − L_{k+m}. This changes the
tested observable and leaves the original far-wall question open.
Testing strict bounds at k=0, d=m=2 on a 16-site sign ring with stay
probability 3/4. A negative control tests the uncorrected redraw against
the reflected two-step drop. Lean run pending.

The stand-alone machine preflight passed. The worker launch preflight
requires a legacy model identifier and rejected the configured model
label. No workers launched or model settings changed. A numeric job
preflight also flagged machine load, so the control is exact Lean.

12:41 UTC. Lean accepted the strict control and the general two accounts,
bounds, finite error and one-age implication. See
[the proof, assumptions and full outputs](../lean/TorusRedraw/README.md).
No limit of conditional expectations is required. Next check the link
to spectral support and the size of the corrected redraw in the actual
stress channel.

12:47 UTC. Fixed m=d=1 and proved the support criterion in Lean.
If the reflected squares are Hausdorff moments on the unit interval, the
fraction stays above a positive constant at arbitrarily large ages iff
the chosen spectral measure stays below some r<1. This includes the
zero measure. It says nothing by itself about other states. The first
run failed on a noncomputable integral and a function subtraction in a
rewrite. After correction the second run checked the criterion, with
an unused parameter warning. Now testing a stronger one-age estimate
to avoid demanding a constant fraction. With a measured fraction δ²
at k and mδ ≥ 1−δ the conjectured sharp estimate is
N_k ≤ (1−δ)^(2m) N_{k−2m}. Also testing a universal lower bound in
the momentum channel, where the angular kernels of
`library/astra63-scalar-channel.md` (1) have a useful order.

12:52 UTC. Lean accepted the one-age estimate as stated, after
removing unused section variables and factoring the power before
integrating. The spectral criterion and both quantitative bounds now
check cleanly. See the Spectrum record. Working on the sizes of both
sides under the stress representation. The S3 estimate for every pin
in row 2615 line 725 has a constant depending on volume, as pointed
out in 2732 §4.4. Seek a replacement that uses only changes where
the signal is appreciable.

12:55 UTC. For the momentum density at unit offset I obtain a floor
of order 336/k³ from the two positive shells. The one-age threshold
can be taken to be B²(log k/k)² with B>2 and k sufficiently large,
under the stated VT inputs. The floor falls short. A power law with
exponent eight remains compatible. Checking the endpoint x=0 in Lean
matters because the multiplier can be unbounded there. I changed its
domain to (0,1] and added the reference coefficient.

Next use S1(b) from 2615 at a fixed physical size instead of S3 on
the whole wall. Reveal a sequence of spatially separated patches on
the near wall. In a martingale difference the probability comparison
cost should occur once per summand, with no product over the patches.
The insertion can be used directly since all data are on the
exterior of the positive arm. Check how much size is gained for Wilson.

12:56 UTC. Lean accepted the momentum comparisons including the
explicit coefficient. Earlier failures concerned derivative
normalization, order of factors under the integral, strict positivity
on (0,1] and noncomputability. The final run has no warnings.

12:59 UTC. The sequential comparison passes Lean. To avoid a
separate momentum lift I checked the kernel of the diagonal difference
X along its first axis (P of the scalar note). Its two spin densities
divided by E⁵ appear increasing in E. P also looks at least 3S at
the same time. Test before use on the spin-two shell near the
minimum at squared speed 1/2, then verify all speeds. This would
use a single grade-four token in the direction of the transfer.
Precheck criteria are 3S ≤ P and a positive derivative for both
polynomials at that speed.

13:04 UTC. At squared speed 1/2 the two P−3S weights after
division by z are 53/60 and 1/180, with derivatives of P in z
9/4 and 7/6. Lean accepted P ≥ 3S at each positive energy after
integrating the two mass measures. The first run needed the four
real polynomials marked noncomputable. I also recomputed P₂−4S₂
from the integrated-by-parts D_P identity in the scalar note §4.
This test now uses just the diagonal difference along its own axis.
The measured change still needs to be large. S1(b) controls the
single-patch likelihoods in the separated reveal calculation, not
the size of that response.

The runner lacks the YangMills.Existence and Comparators.Existence.Solution
modules used in the stress notes. The local generic Lean proofs use
Mathlib. Checking the distinct fixed-observable reconstruction interface
used by the earlier conditional SU(2) gap chain. Do not conflate the two
constructions or their fields. No change to the yardstick.

13:10 UTC. Confirmed the installed fixture exports
`YangMills.su2_fixed_observable_continuum_limit` with the three
standard axioms and a positive-time reconstruction interface. Its
fields are generated by one fixed observable. For that setting I
am checking a separate implication. If every test in the dense
complex span has at least one integer age with the same positive
fraction of its squared norm charged, log convexity should imply
uniform contraction at time one. Iteration and the semigroup at
remainder times should then give the real-time-parameter bound on
the OS completion. This would require a whole family of tests.
It neither transfers the diagonal estimate from the other construction
nor supplies the missing common positive fraction.

13:12 UTC. After correcting the complex real-part normalization
and a scalar-multiplication rewrite, Lean verified both directions
of the dense-family statement for any such contraction semigroup.
The application to the actual Sussman–Alpoge witnesses is in the
runner. For direct use of the report bound I tried to apply S1(b)
to every revealed piece and use density to get a common fraction.
It controls probabilities relative to a fixed reference, while the
relevant functions are conditional means, with the unrevealed
variance still present. No bound converting a local insertion's
ordinary variance to its centered reflected norm has been proved.

13:14 UTC. The first full bundle passed on the actual supplied
SU(2) fixture, including the two implications for arbitrary admissible
readings and uniqueness under the common positive fraction. The
bundle used exactly the reconstruction declarations from the local
GapChain stages and excluded their placeholders. Next replace the
abstract readings in a separate criterion by two explicit values
on the original finite Wilson tori, at times 2k and 2k+2. Check
both directions, allowing the age to depend on the test and the
cutoffs to depend also on the absolute tolerance. The aim is to pin
the missing estimate to actual measures without any assertion of
a full Yang–Mills construction from this restricted observable.

13:17 UTC. To test whether patch likelihood bounds alone can
supply a common fraction, try a reversible transfer with n observed
signs that are noisy readings of one hidden sign. Use two product
laws (biases 9/10 and 1/10) and the Markov step that resamples
the hidden sign then all n readings. Criteria fixed before running
the test are a conditional likelihood ratio at most 9³ per changed
coordinate and a squared-difference fraction smaller than 9⁻³ at
n=10. Compare the exact binomial sum with the product affinity.
This checks a proposed implication about patch data only. It cannot
decide the Wilson bound. No closure or rejection is based on it.

13:19 UTC. The sharpened statement passed Lean, with an unused
simp argument removed for the final build. For the same six
witnesses and every m>0, the fixed-observable gap of size
m is equivalent to the TwoValues test on the actual finite-torus
centered moments. The test needs a single fixed k per span element,
then for every tolerance arbitrarily late cutoffs. A passing
reading at common rate m is unproved. See Fixed.finite_iff and
Fixed.su2. The exact ten-sign enumeration met both criteria. Its
Lean check is running.

13:21 UTC. The sign model passed the separate rational enumeration
and the Lean estimate after a Boolean sum rewrite. At n=10 the
squared difference fraction on the nonconstant eigenfunction lies
strictly below 1/729, while all one-coordinate conditional
probabilities dominate 1/729 of the fair law. The model has spatially
nonlocal interactions. The new Pins section gives the proof and
scope. It does not rule out use of the specific Wilson interaction.

13:23 UTC. Combined Lean check passed on the nine sources using
the supplied fixed-observable fixture, with 30 axiom reports. All
list only propext, Classical.choice and Quot.sound. Source, hashes,
script, exact statement and full output are in
[the proof directory](../lean/TorusRedraw/README.md).
The combined source has 69,690 bytes. Regeneration matched exactly.
The preexisting GapChain declarations used in the bundle are pinned
in the script. The full unrelated project and the missing stress
release were not built. No other-provider review. No registry decision,
post or PR. The completed part is the tested analysis of the two
criteria. The physical estimates remain open.

## Decision and remaining work

The priority is a bound using the pure gauge interaction that is
uniform in the test, on the **same** finite Wilson moments as
`Fixed.values`. Merely replacing the time unit or changing the order
of a difference does not address this. Given m>0, for every span
element Z one needs an age k fixed before taking cutoffs such that
C_j(Z,k+1) ≤ exp(−2m) C_j(Z,k) + η at arbitrarily late cutoffs for
every η>0. This is exactly equivalent to the gap on that restricted
space, so the equivalence earns no change to the physical yardstick.

Three attempted estimates leave the size problem unresolved.
The positive stress kernels give order k⁻³ in the redraw fraction,
compatible with a gapless power law. The all-pin estimate S3
deteriorates with the size of the wall. S1(b) keeps a uniform
comparison on separated patches, but does not estimate the changes
of conditional means or the variance left in unreported links.
The next substantive question there is whether the Wilson plaquette
interaction gives a lower bound on that sum for the actual diagonal
representative, at a sufficiently late age. It would need to use
more than the single-patch probabilities. The two constructions
must still be kept separate. Even success on the restricted SU(2)
space would leave the full field content and other groups to prove.

## Obligations

- argued: CubeLoss given reflected squares and nested projections -> one-age test for the changed probe
- argued: Support given moment bounds -> spectral criterion for one measure
- argued: Momentum given the positive shells -> fixed-age lower bound and conditional one-age threshold
- argued: Diagonal given angular representation -> one transfer direction suffices
- argued: Reports given S1(b) -> sum with one comparison cost per report
- argued: Transfer given the common test on a dense family -> all semigroup times
- argued: Fixed given the supplied SU(2) release -> exact equivalence on its OS space
- open: TwoValues for any common m>0 on the calibrated witnesses
- open: WilsonLoss -> sufficient decay for a stress component
- open: FullGap -> clause (G) on the same phase as (E), (F) and (S)

## Requests

None yet. No change to the endpoints recorded in FINISH.md line 73.
