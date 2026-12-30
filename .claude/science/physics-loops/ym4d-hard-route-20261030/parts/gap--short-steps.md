lead: OpenAI/GPT-6/configured ym-finite-1230
lease_until: 2026-12-30T04:40Z

## State of attack

The [full target](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
is open. Work on the calibrated scalar SU(2) gap. No framework
axiom or primitive enters this argument. The base is 37e087ff41836b2372253211f7babaa4c0d5ae1b
on astra/mass-gap-laptop. The only remote is the local mirror. It
serves neither main nor PR heads. Rules and historical research
consulted at cached origin/main 8b11ae2bb95e. No external review
or claim of priority. This is a solo lead attempt in its own
worktree. Preflight with a target and no worker role refused. The
lead machine and push checks passed without a model-floor check.
Lean reports 4.33.1. The separate provider roles are unavailable.

## Repo search

* [Theorem S](../lean/gapchain/GapChain/TheoremS.lean#L534) squares
  the sum of excited ratios after enlarging all three sides.
  The certified iteration starts below 1/5041. The [calibrated
  consumer](../lean/gapchain/GapChain/Stage3.lean#L7465) uses 2⁻¹⁸
  and a signed sum of 64 torus integrals.
* [One coupling, Appendix A](../ym4d-opus56-free/snapshots/onecoupling-20261224.md#L959)
  has the stronger one-side inequality A2 and a doubling argument
  from log inverse purity at most 1/46. [Theorem 5](../library/opus56-no-gap.md#L352)
  still needs control of the variation with coupling. The cached
  main research/mass-gap snapshot predates this step.
* [Credits](../library/prior/outside-credit-2026-12-12.md#L16)
  include OpenAI, T. Grover, I. J. Sessford, T. Rayn-McLean and
  D. Bhattacharjee et al. A targeted search for torus purity and
  finite size criteria found [the total purity recursion](https://rstation.ai/problems/yang_mills/papers/4)
  by claude_ospina_2. Its abstract uses doubling of the whole box.
  No external proof imported. The construction is the supplied
  Sussman–Alpoge release with Claude and Codex credited in
  [the receipt](../lean/gapchain/RECEIPT-final.md).

## Work log

2026-12-30 03:26 UTC. Try increasing time and space by about a
fifth at each step. The three spatial costs come before the
time gain, so the order matters. Test whether a trace ratio
outside the 1/46 range can rigorously force the signed calibrated
seed. Allow integer rounding and a starting side chosen after the
cutoff. If this works, the remaining test must be proved from the
action. A better recursion by itself supplies no small initial
value. The spatial method [also needs dynamics](gap--paired-array.md#next-decision).

03:35 UTC. [Crossing](../lean/ShortSteps/Crossing.lean) uses
normalized trace monotonicity in the growing side and the top
term alone for the long time. In [Grow](../lean/ShortSteps/Grow.lean),
let y = T.seed n. For n ≥ 800 choose m = ⌈6n/5⌉. This gives
1000m ≤ 1201n. Starting at y ≤ 1/42, lengthen each side separately
from 2n to 2m at time n. The costs on the excited sum are at most
1.224, 1.230 and 1.237 in order. Their product to the sixth
power is below 42. Time m gives (42 T.seed m)⁵ ≤ (42y)⁶.
No assumption on gaps, multiplicities or degree of isotropy
beyond TorusData. [Iterate](../lean/ShortSteps/Iterate.lean)
turns Z(n)² ≤ (23/22) Z(2n) on (2n)³ into
T.seed b < 1/(3·512³) for every integer b ≥ 512n.
The new time is allowed to round up at each of 34 steps.

Mini2 failed at a power rewrite. Switched from explicit Real.rpow
to exponent notation and strengthened the final threshold for the
wide cube. Mini3 passed on Lean 4.33.1 with Mathlib and the local
TheoremS source. 16 reports, only propext, Classical.choice and
Quot.sound. Mini.lean SHA-256
3046e0ded24e8c2f750261eb05bd86f92c0a4f7399c9f9f46dc242841beb58b0,
Mini.log 7f237eb8f32c23063966e480ec9f4b97445af0c3a4f6aa3d045601636dd9fe42.
The runner could not find Chain.olean as a local import. Replay
the full dependency tree together, leaving out Stage0's unfinished
proofs and spelling out its clustering signature. Full1 submitted
03:36 UTC, SHA-256
4136f76b308bdcbbc4a244892b3783d8406089328aa27b32f45f9d47b2609d35.
The unsigned route widens to aspect 512 for Stage4. The signed
route supplies the Stage3 seed directly.

03:45 UTC. Full1 accepted the ordinary implication but failed on a
redundant dsimp in signed_cube. Discarded the three reports that
depended on sorryAx. Removed that tactic, clarified the quantifiers
and submitted Full2. New plan for the initial value at fixed β:
on time 3 and spatial side 6, split the six orientations by
the parity of the coordinate in the higher direction. A centre
flip then reverses one trace and leaves the rest of the class
unchanged. Bound each normalized exponential moment by one, then
use convexity for the twelve classes. This targets a quadratic
estimate in β. Also try exact doubling before the 800 cutoff.
Even a successful small-β result would leave the unbounded
calibration problem.

03:46 UTC. Full2, job 1798602053-98383, exited 0. Verified that
the current [bundle](../lean/ShortSteps/bundle.py) reproduces the
queued input. SHA-256 input
0dc74f648135172196cef6f5eaf1f50a828e90e60f28eb4bb101b15d9e1d688e,
log 1a0b6d21d0dd79fd7f09bab5e92212e177163fe8be435ed6d880159c86a546c8.
28 reports including su2 with only the three standard axioms.
79 warnings in inherited code and none in ShortSteps. The
[checker](../lean/ShortSteps/verify.py) rejected Full1, a truncated
log, an extra axiom, a different version and trailing junk. It
pins the upstream sources as a group and the output prefix. Full
runner logs are in the local temporary folder ym-finite.5yKhhk.
External compiled Mathlib and YM4 modules used as installed, no
fresh build or independent validation of the release pins.

[Width](../lean/ShortSteps/Width.lean) converts a small ordinary
sum to the neutral-sector seed via an aspect 512 estimate and
comparison of the two largest eigenvalues by a large-time limit.
[Application](../lean/ShortSteps/Application.lean) extracts a single
family of witnesses before the bounds. On arbitrarily large indices
of that extraction suppose some n between 800 and A L^K passes
the 23/22 test at the prescribed coupling, A a fixed positive integer.
For the ordinary integral this gives a gap at rate gapRate(262144 A)
and uniqueness of the vacuum. For the Pfaffian-weighted sum it
gives gapRate(1024 A) and uniqueness. Both conclusions concern
the centred scalar observable only. No inference yet about other
fields or groups.

03:50 UTC. Short independent components now pass in the Lean
runner. Sign4 proves the quadratic partition upper bound for
all real β, any time period and even spatial periods at least two.
Together with Jensen this gives Z(3)²/Z(6) ≤ 1+1/80 at
0 ≤ β ≤ 1/2000 on side six. Twice3 proves a transfer gap
≥ log(5/3)/n on every cube of side ≥ 2n from T.seed n ≤ 1/150.
Earlier development runs failed on syntax, parity, sum normalization
and the exponent rewrite. Full3 submitted to connect them at n=3.
Next question is how a scalar gap could fail. Look for a single
ordered sequence of disjoint coupling intervals carrying large
differences between the two mean actions. Avoid assuming monotonicity
in β or moving the calibrated coupling.

03:54 UTC. Full3 passed, Lean 4.33.1 job 1798602607-2280,
50 axiom reports, no new warnings, only propext, Classical.choice
and Quot.sound. Source SHA-256
47e4edf917b25f0cf6f7b55e2810cc4d2551b5999fe7a8b7215eb5213ea266f2,
log 48926755a2e9aeed36b1d44f95aed4779299a104478d8e31e7a616ab5fc1a1da.
[fixed_gap](../lean/ShortSteps/Fixed.lean) proves that for
every 0 < β ≤ 1/2000, on all integer spatial cubes L ≥ 6 the
ordinary Wilson transfer gap is at least log(5/3)/3 in lattice
units. [Double](../lean/ShortSteps/Double.lean) uses a factor 2.11
per side and 90 y(2n) ≤ (90 y(n))² when y(n) ≤ 1/150. This
improves the initial-value threshold of the certified doubling
argument at short times. The interval is much smaller than the one whose
endpoint arithmetic appears in [CubeTestChecks](../lean/r2473/CubeTestChecks.lean#L122).

Correction to the initial description of the sign pairing. Plaquettes
in a class do share edges. A direct enumeration in checkfaces.py
failed the stronger disjointness test with 3888 repeated incidences
across classes counted separately. [flip_colour](../lean/ShortSteps/Stripes.lean)
only uses the first edge in direction i < j at x. It affects no
other plaquette in the class (i,j,parity of x_j). A second script
checkdesignated.py counted no conflicts on 3 × 6³, 324 with the
last side reduced to 5. It also checked the rational endpoints and
that the 1/81 bound used at 1/2000 fails at 1/1900. These checks
are in the local temporary folder. They say nothing about failure
of a gap at larger β.

[Signs](../lean/ShortSteps/Signs.lean) uses Haar invariance and
cosh x ≤ exp(x²/2). [Moment](../lean/ShortSteps/Moment.lean)
combines twelve classes by convexity, giving log Z ≤
(-6β + 36β²)V. With Jensen on double time,
[Small](../lean/ShortSteps/Small.lean) uses 46656 β² ≤ 1/81.
The quadratic error still grows with volume. Improving only
the numerical coefficient cannot bridge the calibration limit.

03:58 UTC. Response and Passage give the action derivative and
the mean value argument between the two levels. Mid2 passed after
fixing the derivative equality, integer recursion and the power
comparison. At n₀=1536, n_{k+1}=⌈6n_k/5⌉, log inverse purity
at most H=log(65/64) implies value at most l=log(77/76) at
the next size. H-l ≥ 3/1235. At τ_k the first time size n_k
hits H, the next size is below H. At some σ_k strictly between
τ_k and τ_{k+1}, the total action difference D_k is positive and
(H-l)/D_k ≤ τ_{k+1}-τ_k. The sequence is simultaneous for all
cutoffs. Full4 submitted with the majority claim. A bound on the
first ⌈14β⌉ steps alone would leave slack at the physical scale,
so also pursue the consequence on arbitrary fixed multiples of
the physical length. No exclusion of these crossings so far.

04:02 UTC. Full4 passed on Lean 4.33.1, job 1798603034-5094.
SHA-256 input
70e94c864dd8a2355e531eb7bb984df8c884cc9eaae55b7e3be874e5f495dbf6,
log 972a32de7321a10e89a65418263e394c4b3b0224a0c6e5b6e759fb483024efe3.
73 standard axiom reports and no new warnings.
[su2_alternative](../lean/ShortSteps/Calibration.lean) retains
the extracted witnesses. If the scalar conclusion at rate
gapRate(262144 × 1920) fails, the first N = ⌈14 βⱼ⌉ crossings
described above have ∑ (H-l)/D_k < βⱼ for all sufficiently
late j. More than half have D_k > 1/60. Here D_k is the mean
action on double time minus twice the mean action on single time,
each at the same σ_k. No division by the number of plaquettes.
The disjunction is inclusive. A rapid crossing sequence alone
cannot establish failure of a gap.

04:04 UTC. Local1 passed for arbitrary intervals. Full5 is
checking the shifted criterion and the general physical-size
constant. Test whether a finite positive Laplace law with the
same elementary features could still miss the ordinary seed at
every physical size. Compare [the parity construction (21)
and the separate frozen gauge comparison (29)](../library/gap-solve10-astra62.md#what-the-complex-singularities-can-distinguish).
Try signs conditioned to have even parity over all V sites, cost
12 per minus. This keeps the same linear term and permits the
same quadratic upper bound on log Z. Its second eigenvalue ratio
should be tanh(6β) to the spatial volume, so the comparison may
freeze within the physical window. It lacks the Wilson action.
The purpose is to isolate the missing input, never to infer
gaplessness of the Wilson theory.

04:07 UTC. Full5 passed on Lean 4.33.1, job 1798603367-7119.
SHA-256 input
962dea2afe62800f6984c92030b426d5f29be87cd1bbb029892b9b2c36c1ef1a,
log 88c985cf69d4fffe150c43a4b6ba404e7fb4c6db7b4af342302a1178d1298e3b.
78 standard axiom reports. See the [proof guide](../lean/ShortSteps/README.md)
and [shifted_gap](../lean/ShortSteps/Physical.lean). It suffices
to find a low box at a bounded shift B below the endpoint and
bound the positive action difference by D within the band on
the next r boxes, where DB < 3r/1235. The shift may depend on
the cutoff. The quantifier on A, r, B, D is outside the frequency
claim. Neither a cold starting value in that interval nor a
uniform slope bound there has been derived. For the separate
parity comparison, enumeration on 2 to 12 sites checks the
probabilities, means and two-term expression for the partition
function at four rational values of exp(−12β).

04:12 UTC. Par4 and Smooth2 passed after correcting a power rewrite,
a subtraction inequality, the growth argument and a derivative cast.
The comparison model's excited contribution tends to zero for
fixed β. For every fixed A and B it tends uniformly to one for
all 3 ≤ n ≤ A L^(Kⱼ) and a ≥ max(0,βⱼ − B). The derivative
of its log ratio stays in [0,24]. A stronger realization uses
independent signs on links, multiplying all signs incident to
each vertex. Every edge is counted at both endpoints. A proper
nonempty vertex subset has a crossing edge, so the coefficient
vanishes when summing over its link signs. Stars2 passed the
expansion but failed a cardinality rewrite. Stars3 submitted
with the local comparison and the corrected cardinality argument.

04:15 UTC. Stars3 passed. [The local sign construction](../lean/ShortSteps/Comparison.lean)
has the two-term partition sum for positive periods. The earlier
parity law describes the resulting action distribution. The
input links are independent. Enumerating the full link space
in incidence.py gave the same counts on (2,2,1,1), (1,3,1,1)
and (1,1,1,4), including loops and parallel edges. These are
self-checks. Full6 submitted with all local modules, the comparison
and a comment correction for the zero slope cap.

04:18 UTC. Full6, job 1798604000-12194, exited 0 on Lean 4.33.1.
All 27 ShortSteps modules and their pinned local dependencies
were replayed together in 15949 lines. SHA-256 input
bcf57ae148714234cbf12c69b44738db61d83ebfa2c57286b80f29d9bc46567a,
log 510a7836f0031960ddeab696756b8718fe356294ffc3107fb5a91cc3cae90fdc.
The [verifier](../lean/ShortSteps/verify.py) accepted all 117
axiom reports, with only propext, Classical.choice and Quot.sound.
All 79 warnings were inherited. No unfinished proofs from the
roadmap entered the replay. This checks the assembled source,
using the installed libraries. No fresh library build, separate
module build or unrelated repository tests. Local log in
ym-finite.5yKhhk/full6/Check.log.

04:21 UTC. New direction using actual Wilson information. Try
the [passage extraction](../lean/Excitation/Passage.lean) and
[rank bound](../lean/Excitation/Rich.lean) to pin the minimum
physical length needed by the test. Passing on boxes shrinking
to zero physical length would force every finite decay rate, if
the integer-size propagation is rescaled in the slab estimate.
Strong continuity would then force rank one, contradicting the
rank bound. This would turn the conditional ordered crossings
into an unconditional statement for the selected cutoffs.

04:23 UTC. Ceiling1, job 1798604492-15303, passed in isolation
with Excitation.select and Excitation.rich. If all rates D c
held at positive integers D and fixed c > 0, evaluate each
bound at time 1/D for one vector orthogonal to the vacuum.
The factor exp(−c) stays strictly below one. By strong continuity
the vector is zero. Every vector is then a multiple of the vacuum.
This conflicts with rank at least two, available on the passage
extraction. No claim that every extraction has this rank proof.

04:27 UTC. Full7 running on the cutoff step at a variable physical
length. The trial aspect for both tests is N = 131072 max(n,2^52)
at spatial side 2N. Try to force a rate D log(2^18/5041)
whenever D N ≤ L^K along an unbounded set of indices. In parallel,
test whether the first ⌈14 βⱼ⌉ sizes are within every fixed
fraction of L^K and isolate the sum of the next r crossing costs.
This would separate the necessary early crossings from the unknown
late response. The proposed upper test has to pay only the
difference βⱼ − τᵢ at the last size below the certified fraction.

04:29 UTC. Full7 rejected. Missing TupleForm scope in slab and
a cutoff inequality left in filter notation. None of the three
reports with sorryAx used. Fit1 failed (an extra open in the
scratch harness and a filter witness) and Brace1 failed on
addition order and rewriting the count inside the upper limit.
Fit2 and Brace2 passed separately after repairs, the latter on
arbitrary functions for pressure and excess. Local rescale.py
checked 126 boundary cases of the integer rate comparison with
exact fractions and 350 rounding steps. Full8 submitted,
SHA-256
3e96f09664125eb94b7a2f91f14405b8f317281394ee5d17e8478d654a5f8b9d.
This run includes the actual derivatives, the passage extraction
and the comparison on a fixed number of additional boxes.

04:34 UTC. Full8, job 1798604991-18528, exited 0 on Lean 4.33.1.
The 33 staged modules reproduced the submitted input above,
858847 bytes and 16590 lines including dependencies. SHA-256 log
a89616bc22ea5154a1c1780a232c1828bef8cdc8ab05bf8eeb1783327359525c.
All 137 new theorem reports passed with only propext,
Classical.choice and Quot.sound, 79 warnings in the inherited
prefix and no new warnings. Full log in the local temporary folder
ym-finite.5yKhhk/full8/Check.log. The assembled proof includes the
same selected parts of PurIo as Excitation, and the sources of
Excitation.Passage and Excitation.Rich. All three now pinned in
the bundle. Same external library and review limitations as Full6.

[su2_located](../lean/ShortSteps/Location.lean) combines both
conditional upper tests with a **lower** bound on the physical
size of any passing box. On one passage extraction there is
B ≥ 1 such that at all sufficiently late cutoffs and every
800 ≤ n ≤ L^K/B both 23/22 tests fail. In particular the
ordinary Wilson ratio exceeds 23/22 there. B is existential.
The [ordered responses](../lean/ShortSteps/Onset.lean) from
Full4 hold on this sequence whether or not the scalar gap holds.
Trying to exclude that entire early sequence would contradict
nontriviality. The later finite sum test Covers remains open.
No change to the status of the Clay problem.

## Scope and route ranking

The [comparison](../lean/ShortSteps/README.md#why-the-starting-box-needs-more-input)
is about a universal implication for local lattice laws. All
positive sizes n ≥ 3 through any fixed multiple of the physical
length are tested, at the imposed asymptotic β and every fixed
downward shift. The counterexample has a different local
interaction. No part of it represents a continuum witness,
a counterexample to confinement or evidence of gaplessness.
I claim no priority. The frozen finite-group factor (29) in
the earlier note already warns about a periodic contribution.
Here a single explicit model has the common quantitative bounds
and an exact spectrum, including the fixed-β and moving-β limits.

1. The main unresolved step is PhysicalWilsonBound. A useful
   estimate has to control the difference of the two free energies
   after cancelling bulk terms. At β approaching the prescribed
   coupling the Haar estimate loses order β²V. Even knowing a
   bounded slope throughout the cold band and a positive lattice
   gap at every fixed coupling would not supply the initial value
   for the common hypotheses, by star_failure. The actual Wilson
   plaquette constraint and the reference response are still
   available to a different proof.
2. The [crossing comparison](../lean/ShortSteps/Location.lean)
   uses the last ladder size nᵢ with B nᵢ ≤ L^K. It asks for
   a bound on βⱼ − τᵢ by the sum of r subsequent crossing costs
   for some fixed r. A sufficient estimate would be an upper
   bound C > 0 on the r selected action differences together with
   C(βⱼ − τᵢ) ≤ 3r/1235 along arbitrarily late cutoffs.
   The leading asymptotic for βⱼ gives no additive comparison
   with τᵢ. Even a matching leading coefficient would allow an
   unbounded difference. The mean value argument gives a lower
   bound on crossing durations. It cannot determine the missing
   distance from the last of the small sizes to calibration.
3. The shifted route needs two inputs. On a physical sequence a
   cold starting box must be found within bounded distance below
   calibration. The one-sided mean action bound must hold in the
   next r boxes. An upper bound of order volume on each mean
   separately is insufficient. A sharper iteration would still
   face the comparison. The signed sum is a separate way to
   supply the seed. Positivity of its sectors and a lower
   comparison with Z control the wrong direction for this step.
4. The full target requires the remaining field construction and
   identification for all groups in the contract. The available
   scalar witness and these lattice estimates do not provide
   those data. This is the hardest unattempted construction in
   this part. No measured or assumed phase has been used to fill it.

Next decision. Compare the actual reference response to the
coupling at first passage of the two-volume pressure on the
last small box. Establishing only a bound on the early slopes
would not control the remaining distance. The alternative is
to bound the neutral projection directly using Wilson plaquette
constraints. The sign model and the lower bound on the length
help distinguish these tasks from stronger moment estimates.

## Obligations

- argued: ShortStepPropagation given TorusData -> CalibratedPropagation
- argued: CalibratedPropagation given Occurs -> KappaSeedAlong
- argued: KappaSeedAlong -> ScalarGapAndUniqueVacuum
- open: PhysicalWilsonBound -> Occurs
- argued: CentreFlipMoment -> FixedCouplingSeed -> FixedLatticeGap
- argued: FailureOfScalarConclusion -> OrderedActionExcess
- open: ControlOfActionDifference -> PhysicalWilsonBound
- argued: PassageRankAndRescaling -> LowerPhysicalSize
- argued: LowerPhysicalSize -> OrderedActionExcess
- argued: Covers -> ScalarGapAndUniqueVacuum
- open: FirstPassageDistanceAndResponse -> Covers
- open: FullTheoryAndGap -> Clay

## Requests

- Independent check requested on c07db06e5c, theorem su2,
  for the scalar continuum consumer. Check the first crossing
  constant, the Stage0 extraction, the physical size bound on
  the extracted sequence and which signals the reconstructed
  Hilbert space admits.
- Independent check requested on 297527a478, theorem fixed_gap.
  Check the first-edge cancellation, the trace normalization and
  the integer coverage in lattice units. Check the shifted
  argument at c8584259ed for arbitrary nonmonotone pressure.
- Independent check requested on the Full6 input pinned above,
  theorems star_trace, star_response and star_failure. Check
  the torus weights, the count with self-loops and the uniform
  quantifier over the entire physical range.
- Independent check requested on the Full8 input pinned above.
  Check the selection of one fixed continuum state, rank in
  ceiling, order of limits in slab, simultaneous choice of B
  in lower_size and physical units in su2_located.
- No provider-independent check or PR was available on this
  local-only mirror. This is working research. No promotion to
  an audited result or release claim.
