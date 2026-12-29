lead: OpenAI/GPT-6/configured oblique-20261229
lease_until: 2026-12-29T17:12Z

# The two diagonal directions of the marked Wilson pair

## State of attack

Started 2026-12-29 15:39 UTC at 98b34e9461443c13e3217aa4f6d1b127d47e6ac7
on astra/mass-gap-mini. No user deadline. This is the checkpoint.
Target [contract §0.1](../library/cmtev-contract-r8.md#01-done-the-clay-contract),
including all compact connected groups with simple Lie algebra.
I want a gap for the full time generator in one physical theory.
Its positive spectrum must be nonempty. Require E, F and S there too.

## Repo search

- [Sign test](../library/face-sign.md), [time wall](../library/face-modes.md)
  and [quadratic estimate](../library/face-link.md#test-of-the-wall-comparison).
  The ordinary spatial mode support leaves the sign of the cosine sum open.
  Moving-ray hits would give the edge under matching. That equivalence
  by itself leaves the hard part intact.
- Searched FINISH, open-core, l17c, open-registry, library, fresh attacks
  and transfer for moving rays, diagonal time and reflections,
  transverse unimodality and diagonal transfer. [Row 2437 §6](../library/cmtew-crux-gpt-6.3-astra.md#6-removing-the-remaining-torsion-by-a-diagonal-transfer)
  already gives a diagonal operator with a glide. It distinguishes
  straight and rotated periods. Use that distinction for the marked pair.
  [Port map F1](../library/port-map.md) and CA index III 108223
  concern a construction and decay given clustering or a gap.
- Literature search on Wilson plaquette correlations, reflection positivity
  and the [Clay problem](https://www.claymath.org/millennium/yang-mills-the-maths-gap/)
  for context only. No external theorem of infrared decay imported.
  Fetched the sole advertised local branch. No current main,
  ai/execution or PR inventory here. Checked 23 cached methodology
  and registry blobs against the base. No framework primitives used.
  The sparse tree lacks lab_ops, automation_lock and vocab_lint.
  Use this attempt lease and the machine's serial Lean wrapper.
  No public posting, independent review or ledger edits.

## Obligations

- gap: derive a long-distance sign from the actual Wilson weight.
  First use the mirror that exchanges directions 0 and 1 with
  both signs reversed. Its normal is close to the moving direction.
  Determine what is positive at finite period and how much the
  half-period shift costs. Test using odd tangential momenta.
- gap: control the width of the negative part about that normal.
  Try integrating the transverse variables and use both mirrors.
  Compare the predicted width to the free stress and to an isolated
  massive shell. Then try local variations of the plaquette weight
  to control the difference across a diagonal cut.
- gap: product matching, nontriviality, spectral transfer and
  E, F, S in the same phase. Any use of these is conditional.
  Keep finite, iterated-limit and full-space statements separate.
  Write Lean proofs of mathematical steps and report the hypotheses.
  This attempt aims to support G. No result on G yet.

## 15:44 UTC · Repeated pairs

Let n = 2lm, m even, for the two ordinary sides in the
0,1 plane. Take height h=t+x and j=−x. In the diagonal
frame the straight torus closes with a shift by n/2 along
the length-n tangent circle. Call its partition Z. Omitting
the shift gives D with periods (n/2,n/2),(n,−n).
Odd translation modes of the far side enter with a minus sign.
Reflection positivity of the unshifted measure does not directly
give the sign of a straight-torus pair.

Place X=F θF about the center of one block of 2l heights.
Take |F|≤1 and put a translated copy in every block. Test
the product of 1−sX, 0<s≤1/2. Integrating a block gives
T−sB, where T and B are positive Gram operators from the half
blocks. They need not commute. The positive eigenvalues contribute
at most Tr T^m. The negative ones contribute at most s^m Tr B^m.
This can be checked by diagonal moments in an eigenbasis of T−sB.
Even m gives Tr B^m ≤ D by the bounded insertion. Jensen then
suggests pricing a negative mean by s + log(2D/Z)/(ms).
A separate half-block comparison should cost just the connected
four-mark reading times (D/Z)^2−1 in squared error. Try this for
normalized marks, since raw boundedness alone loses the scale.
Test the first inequality on a two-mode transfer with opposite
shift signs. A vanishing straight partition at fixed D should
make the estimate weak. No claim about the moving sign yet.

## 15:46 UTC · Spectral bound

Lean 4.33.1 verified Oblique.trace_bound. It uses real Hilbert
bases including zero modes and an arbitrary norm-preserving closure.
No simultaneous eigenbasis is required. The scalar tangent inequality
is by induction. Squared change-of-basis entries then give the trace
majorant. The spectral expansions and trace identities are inputs.
ObliqueTrace1.log in /tmp/ym4d-oblique had a summation rewrite error.
ObliqueTrace2.log passed with propext, Classical.choice and Quot.sound.
For the probability step I will keep the second moment and use
2s² E X² as the cost per block. This works with just sX ≤ 1/2.

## 15:51 UTC · Comparing the two geometries

ObliqueRing2.log and ObliqueCut2.log passed. First runs exposed
integral rewrites under function addition and an index reversal in
a double sum. Same three axioms. [The two estimates](../library/oblique-seam.md)
give a cost in terms of ordinary partitions and a reflected fourth
moment or, for bounded marks, a logarithmic price for many blocks.
The Wilson gluing is on paper. For a bare mark the latter price
can dominate the normalized signal. The former still needs
large-distance control of a connected four-mark reading.
Neither proves the off-normal sign.

The next comparison uses the diagonal displacement and a tangent
translation of order the square root of that displacement. The
ordinary angular pair has a cancellation at threshold equality,
explicitly left undecided in face-sign §1. Test whether it is
strictly positive even there. The shell measure suggests
D ≥ (ct+5/2)V by dilation of the excess energy. Need the
correlation between the spin-two moments A,B,C for the last
terms. Compare this approach with a direct radial integration
by parts. If this works, derive the cost of nearly invariant
diagonal predictions. A positive edge is still to be proved.

## 15:54 UTC · Dilation on one shell

Pushed d41271403. Oblique trace, probability and cut bounds.
Lean verified RadialFloor.strengthened in RadialFloor2.log.
The first attempt needed a nonnegative product, explicit membership
proofs and parentheses on a nested integral. A declaration search
in RadialProbe1.log used a wrong namespace for Haar scaling.
The new proof gets the rest mass bound from the energy bound
by testing the positive part with one unit of heat. Put E=m+x².
The density has the form x⁴ g(x²) with g positive and nondecreasing
away from zero. Dilating x and using a tangent gives
D ≥ (ct+5/2)V with these radial inputs.
Now combine with the angular mark. The residual after using
ct ≥ j²+3/2−9/(8j²) includes a negative spin-two B coefficient.
Use 2B ≤ A+C, from (s−q)² ≥ 0. The earlier equality question
concerns a positive trial c. This alone cannot produce that c.

## 15:55 UTC · Equality resolved under the shell inputs

RadialSign2.log passed with only the same three axioms. Run 1 had
a tactic scope error in proving the radius positive. For j≥2,
if the energy edge is at least c, the continuum reading times
(j²+3)² is ≥ 7 V/8. In particular a nonzero V gives strict
positivity at the exact calibration, at **every** j≥2. Under
matching this determines the finite signs at each fixed j in
the ordered limit. A nonpositive limit at even one j would
exclude that candidate c. This conclusion requires the shell
representation and the mixed moments. It leaves the existence
of any positive c open. Next test how small the difference of
two predictions along the tangent must be in a gapless phase.

## 15:58 UTC · Fixed offsets instead of a moving tangent shift

Search for fixed tangent offsets, angular differences, diffusive
translations and parabolic directions in the library, both fresh
attacks and the heat sources found no use of the following limit.
Row 2688 §29 instead moves links by an equilibrium diffusion.
Use n as the normal parameter and two shifts a=1,2 on
(5,−5,6,8). For normal distance d n the radius is
tₐ=d√(n²+3a²). In particular d=√50 works on exact integer sites.
Each coordinate difference is nonzero for n>2. Seek the limit of
n(G₂−G₁)/(−G₁). If m is the lower energy edge of V, the
angular terms should give 3 d m and the radial increment
(9/2) d m. No positive edge required for the limit. A positive
lower bound is a separate obligation.

OffsetMean2.log passed, including existence and convergence to
the lower edge. OffsetMean1 used ineffective field simplification
and LimitProbe1 missed some declarations. The proof rules out
recurrently high heat means by the integrated deficit. Secants
are squeezed between the two tangents.

## 16:04 UTC · Leading coefficient

OffsetAngle2.log and OffsetRead3.log passed, same three axioms.
The first angle proof needed function application and tactic fixes.
The reading proof needed a namespace, division and square-root
normalizations and removal of linter warnings. The result is
n(G₂−G₁)/(−G₁) → (15/2)d m. No isolation or assumed
positivity of m enters. Matching and obtaining any positive
lower bound remain open. Test the next scale n² in case m=0.
The Maxwell control gives 72 there, so positivity alone will fail.

An alternate plan to use P+Z−2V as a scaling derivative is
already covered by [§6.2](../library/astra63-angular-persistence.md#62-the-one-sign-boundary-including-equality).
That paper also gives a positive curl remainder if the Z
coefficient is decreased. A search for one exact integer vector
at that boundary with first component below 900 yielded none.
This numerical search is not a proof. Instead pursue a test
using only the difference of translates of the same two marks.

## 16:05 UTC · A signed sum at the scalar boundary

Pushed 086295a52. A direct integration check of the radial
bound needs the derivative of E−m. Replacing that by q/(2E)
loses a term. See [oblique-edge](../library/oblique-edge.md).

New direction. Set L=D−4P−2Z. Bound n²(G₂−G₁) above by
(15/2)D+18V−3L+O(n⁻²)D at t₁ using only monotonicity of
P,Z and the heat tangent. The homogeneous scalar gives 540/7
in units of V. Subtract exactly (540/7)V. The remainder seems
to equal (−t∂t−8)W−(12/7)H for the **positive** primitive
W=(15/2)V−(4/7)(a+2A/3)+(20/7)B. Here B is the spin-two
mixed moment, H the shell curl. Try absorbing the error in the
difference of (n+C)^8 W(t₁) at consecutive integers. This
could allow cancellations in a signed sum over ordinary fixed
offsets, with no required strict excess at the boundary.
It still needs a dynamical lower bound. Test against Maxwell
and the homogeneous scalar and verify all scalar steps in Lean.

## 16:08 UTC · Pointwise cost

OffsetTest2.log and OffsetCost2.log passed. In the first runs
the sign limit had an implicit endpoint and the cost proof
needed division distributed across addition. The matching
theorem gives a conditional bound δ b/(60πd) with the local
charge law and a passing raw test δ>0. In a separate calculation
I checked all six entries of the proposed identity with rational
arithmetic. Lean then proved it and an explicit finite error
≤(24/n²)(−t∂t)W. The extra heat rows are F=4P+2Z+6V
and W. No extra derivative on the original plaquettes.
Next try the exact polynomial weight (n+16)^7 for n≥7.

## 16:10 UTC · Telescoping and the charge

OffsetSum2.log and OffsetCurl1.log passed. Run 1 of the sum had
an unfolded reserve on just one side. SumProbe1.log contains the
unsuccessful declaration guesses. The exact weight works at every
n≥7. A subsequence of signed partial sums bounded below now
implies summability of the integer samples of (n+16)^7 H(t₁).
The block [2^i,2^(i+1)) lies between radii 2^i and 2^(i+4)
at d=√50. Monotonicity of the curl heat gives a comparison by
16^10 times each block sum. StressCharge.sparse applies with k=2,
D≥20. Offset.full_gap uses all of those conditional charge inputs.
Need to pass through the bare products with a common normalization
and check against gapless controls. No physical lower bound yet.

## 16:13 UTC · The raw sum and a finite test

Pushed 9fdedff0d. OffsetRaw1.log passed. A common scale on the
two families passes the sign of each selected finite sum. The
phase variant uses the identification of the averaged dyadic
curl, D≥40 and phase assumptions almost everywhere. It gives
no uniform gap over phases. Try lowering D and allowing unbounded
negative partial sums. With no gap the charge estimate forces
W_j above a positive floor, whereas W_{j+1} ≤ W_j/4+1024 r_j
for D≥6. Sum this directly to force a negative cost proportional
to log distance, or exclude a soft level by one finite test.
Here W_j is the charge majorant, distinct from the heat row W.

## 16:17 UTC · What follows without a mass floor

OffsetFinite2.log passed. The first run missed the explicit
charge parameter in one theorem. For D≥6 a single finite
comparison gives the quantitative bound 1/(4·2^(N+4)).
Without a full gap the signed sum to 2^N is ≤C−cN for some
c>0. This strengthens the qualitative criterion in one phase.

OffsetBase1.log passed. The lower tangent on V, monotonicity of
the mean of a second positive heat row, and integration of
(2q−9s)² give a pointwise lower bound with coefficient 60,
no charge or gap assumed. Both G₁ and G₂ are then negative on
the tail, with G₂−G₁ positive. The 60 remains below 540/7.
Check the physical meaning with Maxwell and a scalar/tensor
mixture, then examine whether a shift-energy lower bound on
the actual diagonal cut can provide the missing excess.

## 16:19 UTC · How much transverse change is needed

OffsetControl2.log passed. The first run needed simplification
of pointwise operations in the derivative check. SlopeProbe1.log
used one missing name. For a homogeneous shell mixture with
tensor share r of V the limit of n²(G₂−G₁)/(−G₁) is exactly
540/7−36r/7, hence 72 for Maxwell. Every smaller threshold
admits some positive tensor share at the level of this test.
This concerns the stress table only.

On the actual rotated Wilson geometry try the prediction u on
a diagonal cut. Use one physical tangent step U, squared norm
N and squared differences D1, D2 of orders one and two. The
critical combination at n becomes
(3n²+c)D1/2−n² D2/2−cN. A translation by floor(n/6)
that leaves overlap ≤N/5 forces D1≥(288/5)N/n².
If D2≤D1/4 this pays 2N beyond the critical value, which
could pay for the straight-period error. Try the finite inequalities
and check how much of this is forced by the transfer construction.

## 16:23 UTC · Review of the signed test

Recorded the constants, controls and non-uniformity in
[oblique-sum](../library/oblique-sum.md). The kinetic test uses
exactly the ordered limit at each fixed pair or finite prefix,
as indicated. All targeted checks for Offset have passed with
the three usual axioms. The next Lean check, ObliqueShift,
has been waiting on the serial wrapper. Process listing by ps
was denied. Checked lockf via lsof. No change to the lock.

## 16:26 UTC · Early terms cannot use this comparison

Pushed 75a7dfdb7. ObliqueShift1.log passed the finite
inequalities. The first draft tried a sum starting at seven.
But the inner product of the second difference with the middle
vector is −D1. Thus D1²≤N D2, and D2≤D1/4 forces 4D1≤N.
Together with the displacement bound this requires k≥3,
hence n≥18 for nonzero N. Fix by omitting a fixed prefix
and comparing the tail sum with its own seam cost. No change
to the threshold. Even for large n the homogeneous Maxwell
case gives overlap ≥2481408/4826809 of N throughout k≤n/6.
The critical scalar gives ≥16457472/33787663. The required
decorrelation at a fraction of n remains a physical condition.

The clean heat suite has been started using the serial wrapper
under /tmp/ym4d-oblique/verify.py. It waits on a ready file
for the final shift module. No passing module depends on that
file. The local shared lock is busy.

## 16:30 UTC · The finite implication

The final targeted shift run, ObliqueShift2.log, checked the
eight named declarations through Oblique.gap. It used the
revised source with Oblique.Orbit.obstruction and .start.
The queued draft with a fixed start at seven was replaced
before this compile. The clean check pointed at the final
source has now been released. See [oblique-shift](../library/oblique-shift.md)
for the hand connection to Wilson contractions, one signed
four-point comparison and the continuum control calculations.
A fixed prefix is subtracted in the ordered limit. The gap
theorem requires supplied cut data and a cofinal family of
inequalities. I cannot infer these from the hand gluing alone.

Current checks use Lean 4.33.1, revision
819816b2e0a3bf405af45ae5c7af2491d8f5bee6. Fixture lake-manifest
lists Mathlib 0df444a360eaa60ab8c11dca51a86af692955474.
Manifest SHA-256
1ce2275dec14d57fdbd5710d009d6854b79e0848d86c4e3b059d32a39e8bb6cf.
The wrapper serializes every invocation. Full build logs under
/tmp/ym4d-oblique/heat, progress /tmp/ym4d-oblique/verify.log.

## 16:39 UTC · Checking the November Wilson definitions

Pushed 588d4ffe1. I inspected the fixture's README, Challenge,
Formulation/WilsonSubsequence and compared its actual definitions
to the statement. Its observation volume is 2L^(m+K) with L
odd. The supplied convergence is for the smeared centered
**scalar** energy summed over orientations, in infinite volume
then continuum or along growing tori, for SU(2). Neither the
directional mark nor the matching or charge input in this
attempt can simply be cited from that theorem. Also the period
is twice an odd number. The initial gluing note assumed four
divided the period. Check the odd half-period in a separate
argument. The ordered filter used here is a deliberate input.

Testing actual finite observables by importing the fixture's
Formulation.WilsonDefinitions into lean/oblique, separate from
the pure Mathlib heat suite. Try an exact difference of four
positive local changes to the Wilson weight, keeping track of
the overall factor and lattice positions.

## 16:45 UTC · Positive changes of the finite action

WilsonMarks2.log passed. Run 1 needed explicit matrix coercions,
pointwise subtraction of integrable functions and linter cleanup.
Lean proved that for a second-countable fixture gauge with
continuous trace the actual law has mass one. For SU(r), r≥2,
the normalized trace is continuous and bounded by one in absolute
value. Each local multiplier lies between 1/2 and 3/2. The four
terms in their alternating combination give exactly the directional
pair divided by 16. This is a finite identity with strictly
positive reweightings. The sign of the alternating combination
still depends on the action between the marks.

## 16:55 UTC · Actual placements and the parity issue

WilsonRead2.log passed with the usual three axioms. Run 1
supplied an implicit exponent positionally. See
[oblique-wilson](../library/oblique-wilson.md). This checks
the exact lattice contrast, divisibility and transfer into
Offset.gap_of_sum for a supplied cutoff family. It does not
prove that any family passes. The two-boundary gluing and the
one-step Gram kernel for odd temporal half-length are on paper.
The original many-block statement has stricter divisibility.

The clean suite is sharing the one-job Lean wrapper with other
work. Eight heat modules checked so far. The separate fixture
check will use clean objects, not the targeted build cache.

## 17:12 UTC · Clean verification and remaining work

Pushed and verified 15dfbdf66a48a8187da3aa41532c00ce5925432a.
The following are reproducible checks of the affected modules,
with no local object reuse from the targeted runs.

- With Lean and the fixture above, make an empty output directory.
  Use it as LEAN_PATH ahead of the wrapper's package paths.
  Compile each lean/heat/*.lean in local import order with
  `lean -R lean/heat -o "$out/$module.olean" "lean/heat/$module.lean"`.
  Then use the analogous command with root lean/oblique for
  WilsonMarks and WilsonRead in that order. All 52 heat modules
  and both fixture modules passed. No warnings or errors.
- 222 axiom reports in heat and eight in oblique, including
  82 reports across the 19 new sources. A joint import of all
  heat files checked another 25 reports. Importing that bundle
  with WilsonRead checked six, including ObliqueWilson.gap,
  Oblique.gap, Offset.sublinear and RadialFloor.dichotomy.
  Only propext, Classical.choice and Quot.sound appeared.
  No proof holes, added axioms or native_decide found in new
  files. This checks the stated conditional conclusions.
- /tmp/ym4d-oblique/{verify,fixture-check,check-sources}.log
  and the per-module logs in its heat directory are machine
  artifacts. Checked SHA-256 against both working files and git
  blobs for all 54 sources. Digest of heat/sources.sha256
  89aed3ce90aee21c720ab7aedba7180dddc452b539e32b15ad898d3f2d6d8fa6.
  Digest of heat/fixture.sha256
  da186371f152910ed9e082855c71e18bf5af59d7ce832b71785966f320468e73.
  Installed Formulation/WilsonDefinitions.lean SHA-256
  459555bb5c673a4d395d784b2e563dedcb99747299adee73d13fbe56b723c3f2.
  The imported fixture and Mathlib were prebuilt. Did not
  recompile them or the other research directories. Checked
  changed Markdown file targets and git diff whitespace.
- Hand checks include radial integration by parts, direct mode
  and homogeneous controls, and an exact rational calculation
  of the six coefficients. Compilation with the same kernel
  is not an independent check. No second provider review,
  framework acceptance or public release. Local origin only.

### Open

**Yang–Mills existence and the mass gap remain unsolved here.**
The [signed test](../library/oblique-sum.md) gives a concrete
residual. Derive a lower bound for the weighted sum from the
actual non-Abelian action along one physical family. For example,
with the rotation inputs at exponent ≥6, it would suffice to
exclude a negative loss linear in N along every sufficiently
late dyadic prefix ending at 2^N. The new lower estimate with
coefficient 60 permits the Maxwell value 72. The required
coefficient in the cumulative test is 540/7. I have no estimate
bridging this difference. In particular positivity of the four
[modified partitions](../library/oblique-wilson.md) loses the
signed cancellations. The [cut route](../library/oblique-shift.md)
still needs a relative bound on transverse overlap and a
comparison between the two periodic geometries.

A next decision is whether one can control that signed sum
directly on straight tori by comparing the two local changes
at fixed normal distance. This would avoid assuming separate
overlap and period estimates. Control of just the marginal
of each mark would still miss their joint response.
Independently, construct and match the separated traceless
stress, implement the charge and identify a nontrivial full
energy spectrum, with E, F and S verified in the same phase
for every group in the contract. Nothing above supplies these
inputs from the scalar fixture. No ledger promotion claimed.
