lead: OpenAI/GPT-6/configured translate-20261229
lease_until: 2026-12-29T15:35Z

# Can local translations detect the light states?

## State of attack

Research on astra/mass-gap-mini, base efab94432069d359ccd967e9c6f4be0839330abb,
2026-12-29 14:39 UTC. No user deadline. One log in this file.
Use the [contract](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
for every compact connected group with simple Lie algebra. Require E, F, S
and G in the same phase. No axiom changes or numerical fits.

## Repo search

Read the [edge test](../library/face-sign.md), the last wall attempt
and the support proof in [I.1](../ym4d-fresh-attack-b-astra63/build.md#L690)
with [AT.1](../ym4d-fresh-attack-b-astra63/build.md#L4123).
The sign on the moving ray is already equivalent to a positive
stress edge under matching and nonvanishing. A quadratic estimate
of the cosine missed the sign. No new sign estimate yet.
The full-space comparison there uses an auxiliary wave equation
and jets of words. [B](../ym4d-fresh-attack-b-astra63/build.md#L62)
uses continuation of a Euclidean flux. Lean FaceTest takes detection
as a premise. Searched the queue, open lists, transfer and second
fresh attack for superoscillations and momentum or binomial
extrapolation. No direct match found. Port map F1 and the index entry
CA III 108223 give no proof of an unconditional gap used here.

The sole advertised local branch is current. No main or execution
branch on that remote. Methodology and registry read via local blobs
matching this base. A cached main at 8b11ae2bb9 and a proof draft
gave partial search coverage only. No current main or PR check.
The sparse checkout lacks lab preflight, automation lock and
vocabulary lint. Use this attempt file and the serial Lean wrapper.
No external post, change to the queue or independent provider review.

## Obligations

- gap: prove the large-distance Wilson estimate for G. The author
  of [the sign test](../library/face-sign.md#1-one-mark-and-two-tests)
  left the signs open. Keep field matching and the other clauses open.
- unchecked: derive a quantitative full-space bound from a vacuum
  gap M for a local implementing charge, with no jets or need
  for a cyclic stress field. First target is some universal c > 0
  with every positive excitation at least cM. Test against two
  particles of equal mass. A c above 1/2 would need special care.
- Next try to localize in momentum by repeated compact time averages,
  then use spatial translates to expose locality. Compare a low
  transfer with the cost of continuing from outside the light cone.
  A second approach is complex momentum continuation of the compact
  commutator. If quantitative, test the same bound at finite scales
  for the Wilson readings. None of these implications supplies a
  physical stress spectrum.

## 14:41 UTC · A discrete propagation estimate

Pushed a2500a64b. First probe. A charge cut off at radius of order
nT commutes with the local word after any j ≥ n shifts by 4T,
if all time tests lie in [−nT,nT] and the local region is small
enough. The commutator C(j) at zero shift is the fixed charge
matrix element. If D is the forward difference with either sign,
backward summation gives
    |C(0)| ≤ 4^n max_{0≤j<n} |D^n C(j)|.
Test on an array supported at j=0 and on constant values up to n−1.
The first gives a unit difference and the second has last difference
of modulus one, both consistent. The characteristic plane wave
at frequency k pays |1−exp(4iTk)| for each difference.

Thus seek a compact time kernel with Fourier transform W, W(0)=1,
such that |(1−exp(4iTk)) W(w)| ≤ 1/8 whenever w ≥ M or
w ≤ b−|k|. Use the nth convolution. A simple time average cannot
both attenuate at w ≈ −1/(32T) and pass zero. The earlier
[first fresh attack](../ym4d-fresh-attack-astra63/build.md#L128)
already uses a compact cosh time window and harmonic comparison.
I will use a polynomial of a shifted sinc so the time support
can be verified recursively. Normalize M = π. Take s=π/2,
a=s−d, and W proportional to T_m(s sinc(w−a)), where T_m
is Chebyshev with m a power of two. Outside [−d,π] the input
has modulus at most one. At zero it is above 1 by order d.
Take d ≪ 1/m with m²d large. Also need an upper bound near
zero for w ≤ b. The cost to check is finite without large powers
of a field. This would give a proof from a fixed smeared word
and finite translations, and a quantitative test for a small
but nonzero low-energy tail. It would lose the sharp constant
of the hand proofs. No claim of a new threshold statement.

## 14:44 UTC · A verified filter

Lean 4.33.1 accepted ChargeWindow.lean. d = 1/262144,
b = d/16, m = 2048 and T = m. For w ≥ π or w ≤ b−|k|
the scalar multiplier has modulus at most 1/8. The filter is
normalized at zero. The proof uses doubling and the ratio
(x−1)/(x+5) near 1. FilterProbe{1,2}.txt in /tmp/ym4d-slab-sign
include a root path error and failed API searches. ChargeWindow1.txt
caught a mismatch in d and rewriting the wrong power. ChargeWindow2.txt
reports propext, Classical.choice and Quot.sound, no diagnostics.

Next prove propagation for complex spectral amplitudes. For tempered
commutators first smear in position by a fixed compact test, then
multiply by a slowly varying function with compact Fourier support.
This preserves exact vanishing at the distant shifts. Arrange high
moment cancellation so the change to the charge is small after
filtering. A cost exponential in n with base strictly below 2
is affordable. Test against an approximate commutator with a
separate low-energy error term.

## 14:51 UTC · Support and the cost of recovering the charge

ChargeTime3.txt and ChargeGrid1.txt passed with the three usual
axioms. The time lemma verifies the compact support estimate on
arbitrary finite exponential sums with a uniform error. It integrates
the seed on [−1,1] and composes the error estimate, including the
subtracted constant. The first two runs on ChargeTime had a norm
rewrite issue, implicit type mismatches and deterministic timeouts.
Abstracting the induction over the multiplier and cost fixed it.
The grid proof propagates from the edge r=n of the difference table
and the edge j=n of the translation table. It requires the unfiltered
readings only at j=0 and j=n,…,2n. No accuracy demanded between.

For the full-space application use the energy density itself.
Row A of the [charge note](../library/heat-stress-charge.md#2-the-contraction)
satisfies 4A ≤ 3V, since the differences in each shell are nonnegative
multiples of sq. This makes time translation available directly,
without the comparison of the spatial curl to the full energy.
The earlier Theorem 92 in the first fresh attack has a power estimate
for small low spectral mass. Here I seek a finite inequality using
only bounded translations and explicit constants, allowing errors
in both the charge and the locality law.

14:52 UTC. ChargeDetect1.txt passed. Packet.estimate gives
|v| ≤ 2⁻ⁿ ∑|aᵢ| + 2(8 cost)ⁿ ε, for n ≥ 0. Here ε includes
the uniform time errors at the named shifts and the aᵢ are arbitrary
complex weights with the two frequency branches in ChargeWindow.
Theorem vanish gives v = 0 on any sequence along which this upper
bound tends to zero. A packet is allowed to change at every length.
No existence of packets for physical words is assumed as a fact.
The estimate has no dependence on the number of frequencies.
Logs remain in /tmp/ym4d-slab-sign. Next connect the estimate to
FaceTest.sound through the two orders of a commutator.

## 14:57 UTC · From signs to the full energy set

Pushed 543e6a690. Lean 4.33.1 now also accepts ChargeGap.lean,
against FaceTest and ChargeDetect. In gap_from_sign a positive
calibration c, matching and frequent signs give c/(2^25 π) as
a lower bound on all positive energies, given the local charge
law and a positive excitation. This proof takes no comparison
between the V threshold and the full energy as input. It has
a much weaker constant than the paper comparison. The local law
and [its sufficient commutator inputs](../library/charge-translate.md#3-how-a-tempered-commutator-gives-the-finite-sums)
still require physical verification. The construction of the
finite sums for tempered commutators is on paper only.

ChargeGap{1,2,3}.txt failed on implicit arguments, a remaining
number equality and function coercions. ChargeGap4.txt passed
including the separate support lemma. Only propext,
Classical.choice and Quot.sound in the five printed checks.
Used the earlier FaceTest objects for development. The hashes
for FaceRay, FaceEdge and FaceTest match proofs.tsv there.
The fixture lake-manifest.json git blob is
4ca120c1aadc78f20e360233d6855fc6ec7009c3. Logs as above.

Next return to the actual sign. Test disintegration with respect
to center flips on parallel Wilson links. A useful inequality
must control the part invariant under those flips as well as
the fluctuations. Compare its length scale at large β with a
physical displacement before using it.

## 15:06 UTC · What is left by the signs

Pushed e270faab4. Search covered center and centre sign changes,
disagreements, slow sampling, the detectability lemma, Chebyshev
filtering and columns. The [existing switch](../library/gap-solve7-astra62.md#L386)
already controls the center at fixed adjoint data, including the
winding issue. It leaves the adjoint correlations. Markov averaging
on a single row of links can use the minorization exp(−2β) at
each step because the individual normalized plaquette traces lie
in [−1,1]. Even erase both rows independently and the conditional
means still remain. The [existing projection argument](../library/gap-purity-strategy-mine-fable.md#L107)
and [§356](../ym4d-fresh-attack-astra63/build.md#L23297) already
use polynomials in a sampling operator. I tried to combine this
with [the wall norm](../ym4d-fresh-attack-b-astra63/build.md#L1435).
The two half-period interiors needed for that norm cannot be
made disjoint with gaps on a single circle. No decay proof.

Test a different observation of **all** the links. Hide each link
among N−1 independent Haar samples in a uniform random position.
Search for decoys, candidate lists, planted links, unordered lists,
dummy links and Haar candidates turned up no implementation I
could use. Compare [Group synchronization on grids](https://arxiv.org/abs/1706.08561)
for a different experiment with noisy vertex differences.
For a fixed open cube with L vertices per side, average coordinate
trees. A link lies on at most a fraction (L+3)/(4L) of them.
Thus among m changed slots, at least (3/4)(1−1/L)m have a
flatness test against some tree. With the Haar volume of a small
ball this suggests a threshold N = β^(9/8) up to powers β^ε.
Try to transport distant correlations below it by the conditional
swap on a collar. Above it try an independent calculation with
two posterior indices and the Haar density on their common links.
A successful local recovery need not give a positive two-point
sign. Quantify this before using any argument based on weak signals.

## 15:10 UTC · Two finite counts

Lean passed HaarTree3.txt and HaarStrip2.txt, only the standard
axioms. Earlier runs had sum and induction rewrite errors,
a deprecated import and a power identity left to rewrite.
Use a whole transverse slice plus all lines perpendicular to it
as the known links. March away from the slice. Each new changed
link has one plaquette check with three known inputs. Tests on
other faces can be dropped. The opposite calculation keeps only
parallel lines with a seam removed, an actual forest. One-link
density costs are then needed on at most (3L+1)/(4L) of any
specified set in the torus. Neither calculation needs a tree
packing theorem. The one-link probabilities still need the
geometric and Gibbs argument. For the high noise side, work
with the exponential moment of the number of common slots in
two posterior samples. Cauchy should cancel the random likelihood
denominator completely.

## 15:11 UTC · Open boxes instead of unknown exterior laws

HaarPosterior3.txt passed. Runs 1 and 2 exposed a rewrite of
the wrong square, tactic goal order and the cast of N > 0.
With likelihood times prior w_i and Z = ∑w_i, the integrand
(∑ w_i w_j t^overlap)/Z squared is at most ∑w_i w_j (t²)^overlap.
Integrating over independent lists gives a bound by
(1+(Dt²−1)/N)^m for the square of the planted moment on
m links. D pays for the shared links. No reciprocal estimate
for Z is needed.

Improvement for recovery. Use the actual Wilson weights of just
the internal faces as the decoder, with free boundary. For each
fixed disagreement component and assignment compare to erasing
that component. Use an eighth power of the weight ratio. Pay
(9) of [solve7](../library/gap-solve7-astra62.md#L130) on the
true configuration. Average the alternative slots by Haar,
dropping all but the spine tests. Their integrals are the
one-link normalizers z(β/8). Hence the rate is a constant
times N β^(−9/8+9/(8L)), with no penalty growing with L. Need
L at least of order log β. This also reaches a small constant
times β^(9/8). Next check the exact discrete switch and erasure.

## 15:18 UTC · Which correlations and which guesses

Pushed 83198bc28. HaarSwitch1.txt, HaarContour3.txt and
HaarSigns2.txt passed. HaarContour first warned on unneeded
arguments, then needed an explicit weight positivity proof.
HaarSigns1 used an invalid constant name for π. The deterministic
switch selects reached differences, checks the common faces,
leaves a boundary cost untouched and charges escapes. The
erasure inequality also covers components hitting the boundary.
Tail.bound and Transfer.matching require the actual component
price and a vanishing scaled error. No noisy signs proved.

HaarGuess2.txt and HaarRange1.txt passed. First guess run had
an exponential rewrite on the wrong side. For any rule finding
a fraction p of positions in mean, 2p² ≤ (D exp(2)−1)/N.
On a short open cube keep an extra family of lines in one
slice. The exponent 3/4 is reduced by 1/(4L). This prevents
success by *any* rule on boxes of side o(log β) at fixed
N/β^(9/8) > 0. A small enough positive value of this ratio
allows high success on boxes of side O(log β) by the component
bound. Drafting the hand proof, including an alternate proof
of the joint action estimate by pressure and unit tiles. This
one needs even periods and log(1+β) at most a period. Started
a clean, serial suite in /tmp/ym4d-slab-sign/heat.

## 15:22 UTC · Clean build and current boundary

The complete lean/heat directory passed from source in a clean
object directory, including the older imports used by ChargeGap.
Lean 4.33.1 commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6.
32 modules, 136 printed axiom lists, then a separate import of
all 32 with ten key results. No errors or warnings. Only
propext, Classical.choice and Quot.sound. Script verify.py,
complete.txt, heat/sources.sha256, heat/Joint.lean, heat/Joint.log
and per-module logs in /tmp/ym4d-slab-sign. No repository-wide
Lake run in the sparse pack. These are kernel checks of the
statements with their hypotheses. No cross-provider review.

[Haar lists](../library/haar-lists.md) now records the wider
pressure proof. For a fixed faithful representation use h for
the group dimension. This gives 3h/8 on even cubes with
log(1+β) ≤ side. The three transverse families of plaquettes
in the pressure upper bound have independent successive Haar
integrals. The lower bound first fixes a tree by vertex gauges.
These steps and the reflection argument are on paper.
The unplanted list law would give a zero two-point product.
The true joint list likelihood remains in the expectation.
Check that term directly before inferring any infrared result.

## 15:26 UTC · Taking the list likelihood directly

Pushed bb1a9d098. Test the unknown sign on the two boxes
directly by integrating one slot per face edge. First check
N=1, where the reading is just the raw mark. For N=2 there
are 16 selections. Put the true elements first on each link,
allowed for any symmetric list reading. Every choice except
the all-first choice uses a fresh Haar variable on each
plaquette. For SU(2), order links of every marked face by
incident or opposite and by the direction groups {0,1},
{2,3}. Flipping the center sign at a chosen nonfirst slot
in a single category changes the whole mark's sign. The
product picks out just the true term. Check the size of this
reading under independent lists as well. If the surviving
term contains the full raw likelihood, this linear test still
needs a signed estimate on it at the moving placements.

## 15:29 UTC · Try to locate the sign at the time wall

HaarRead2.txt passed. First run mixed inner and outer sums
and needed explicit integrability for a difference. A symmetric
unbiased reading under the independent reference law pays at
least N^4/4 in second moment. It reproduces the original product
under the true law before any scale limit. The direct reading
still integrates against the unknown joint likelihood.

In [the time-wall comparison](../library/face-link.md#L388)
try proving strict positivity in each spatial momentum other
than an identifiable kernel, directly on the periodic action.
Take direction 0 as time. For a real spatial linear combination
of marks test the two-step insertion with a character of a
spatial rectangle in the 12 or 13 plane. If an irreducible
representation first occurs in tensor power k, its convolution
coefficient has logarithmic derivative at least k/β−1. Magnetic
multiplication is bounded. Look for two parallel edges whose
electric coefficients sum to a nonzero number. The exact small
case with alternating signs in both directions 2 and 3 kills
both the electric and magnetic insertions, so that mode must
be excluded. This checks for a real wall signal. To get the
sign one would still need quantitative control of its location
in momentum. Compare the usual transfer construction of
[Lüscher](https://doi.org/10.1007/BF01614090).

## 15:35 UTC · Surviving modes and open obligations

[Face modes](../library/face-modes.md) records the actual
transfer calculation. For finite volume and positive coupling,
every spatial mode of the mark has positive time correlation
at 2 through n−2 steps, except the modes alternating along both
directions 2 and 3. The proof tests with loop characters and
does not control the size of the resulting norm at small mesh.
It is a hand proof. Lean checks the nonnegative-series estimate,
operator contradiction and preservation by time evolution
given the specified inputs. WallCharacter1.txt had a bad index
type and binder notation. Run 2 warned on a deprecated theorem.
Run 3 needed the operator norm import. WallCharacter4.txt passed.
WallBoundary2.txt passed after removing unused instances. The
two signs of the boundary tilt use auxiliary couplings only.
Neither one changes the sign question for the full Wilson law.

The combined suite now has 35 sources and 148 axiom prints,
including the three new modules. Checked unchanged source hashes
for the 32 already built. The first inventory script for the
expanded suite flagged a verb inside a comment. Verified that
single match, then restricted that scan to code. The new import
of all 35, with 15 key checks, also passed. Same Lean version
and three standard axioms. Logs and scripts more.py, all.txt,
all2.txt, heat/AllHeat.lean and heat/AllHeat.log in
/tmp/ym4d-slab-sign. For reproduction, compile the sources
in lean/heat in local import order with Lean 4.33.1 and the
matching Mathlib, a common output directory in LEAN_PATH,
and -R lean/heat. Each file contains its printed checks.

**Hardest remaining step in this attack.** For the actual Wilson
coupling of the two boundaries prove (7) in the face modes note
at the [placements (1)](../library/face-sign.md#1-one-mark-and-two-tests)
for some d and unbounded j with arbitrarily late periods and fine
meshes. Equivalently one needs the cosine average of the
relative weights in (6) to be nonnegative. To test a proposed comparison, integrate
the links in the complement of the two boxes with their
boundaries held fixed. The required sign concerns the centered
part of this exterior kernel against the two predictions.
The component swap cancels interior errors before that integral.
The two opposite tilts in §3 agree on every single-box
experiment above, so an argument based on these estimates has
to use a property of the intervening Wilson weight.

This remains a gap. LocalLaw, nontriviality, product matching
and the same-phase E, F and S obligations have not been supplied
here either. No G, endpoint move, general exclusion, acceptance
of a prior claim, or independent review is recorded.
