lead: OpenAI/GPT-6/configured fold-20261229
lease_until: 2026-12-29T20:04Z

# Exchanging two directions inside the Wilson torus

## State of attack

Started 2026-12-29 17:14 UTC at 1b8db1bee20b28edb4f03dc138678c2c509abf58
on astra/mass-gap-mini, no user deadline. Keep the log here.
Target [contract §0.1](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
for every compact connected group with simple Lie algebra. Need a
positive gap on the full space and some positive spectrum in the same
phase as E, F and S. No change to those clauses or to the queue.

## Obligations

- gap: obtain a lower bound on the [signed Wilson sum](../library/oblique-sum.md)
  in the physical limit, or control the stress correlations directly.
  Keep the continuum construction, identification, common matching,
  positive-energy witness and charge hypotheses open.
- gap: derive the finite response to exchanging axes on nested sets
  directly from the ordinary Wilson law, including the periodic return.
  Test on constant fields, at zero coupling and across the wrap.

## 17:18 UTC · Sources and first choices

The sole advertised branch at local origin matched the base.
No main, ai/execution, current PR inventory or external posting here.
Read the workflow, skill and registry by matching Git blob IDs to
the base using local caches. Incomplete wider repo coverage, including
missing review queue and lane registry. No framework premise used
(Lattice, Qubit, Admissibility, Record or the scale, kinetic isotropy
and realized state primitives). No fitted inputs or numerical proof.
The sparse tree lacks lab_ops, automation_lock and vocab_lint. Use this
part lease in the dedicated checkout and the machine's serial Lean wrapper.

Searched the open lists, FINISH and library for diagonal layers, local
axis swaps, exchange on shells, Ising chains and tanh factors. The
[earlier two-copy argument](../library/gap-solve15-astra62.md#cutting-spatial-blocks-out-of-a-wilson-time-collar)
uses fixed-sided boxes and exchange of histories given a common exterior.
The [diagonal reflection](../library/oblique-seam.md) compares two periods.
The [existing finite identity](../library/oblique-wilson.md) uses four
positive integrals. I found no proof there of a response estimate by
nested direction exchanges on a single straight torus. [Port map F1](../library/port-map.md)
lists the gap outside CA-I Theorem 0. Checked the [problem statement](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)
and searched for Wilson plaquette decay and weak coupling. Context only.

1. First use depths given by distance of x₀+x₁ from zero on the
   periodic circle. Both offsets for a given n have the same depth.
   A face sees at most two consecutive depths of link origins. Try
   to extract one signed factor per separating cut, without absolute
   values on the two placements. A bound losing the whole area of each
   cut will not survive refinement.
2. Then integrate the intervening links before comparing the two
   choices. Test whether the cost can be bounded by an averaged
   partition difference on sparse shells. Keep signs across cuts.
3. Alternative for the angular test is to translate interior layers
   along a tangent and examine the resulting Fourier multipliers.
   Pure translations leave the constant mode. They need a separate
   argument for that mode.

All three are probes. No implication from the Wilson dynamics to the
required infrared rate established. Logs under /tmp/ym4d-fold.

## 17:24 UTC · Integrating first

Pushed b82ada73a. Wrote WilsonExchange, WilsonDepth, WilsonFaces,
WilsonParity. Awaiting diagnostics under the shared lock. The
declaration probe gave several name errors including ZMod.val_add_one.
Use the natural cast of the successor instead.

Take an arbitrary mirror-invariant integer depth with zero at the
origin, such that the three link origins of a plaquette differ in
depth by at most one. The diagonal circle distance works. Exchange
axes on all outgoing links at sites of depth ≤ i by Tᵢ. The Haar
reference should be invariant. The action difference for cut i
uses only depths i and i+1. Thus for distinct i,j the Boltzmann
weights obey w(TᵢTⱼU)w(U)=w(TᵢU)w(TⱼU). For F odd under all these
exchanges, integrate F times the product of signed ratios
(w−w∘Tᵢ)/(w+w∘Tᵢ) without changing its mean. Raw costs could
saturate at weak coupling.

Proposed way past that cost. Keep only some depths including the
marks and the cuts, integrating *all other links* with an independent
field V. Write m(U) for the resulting positive marginal density.
For i<j keep depth j. In the product m(TᵢTⱼU)m(U) introduce two
integration variables. Turn both inside depth j, exchange them
outside it. At the common retained layer j the prescribed fields
match. On the inside a plaquette and its mirror keep their combined
energy, on the outside the two copies exchange contributions.
This should give exactly m(TᵢU)m(TⱼU). It compares the two possible
orders after arbitrary thicknesses of integration on the straight
torus. Test the separator condition on three binary layers after
deleting the middle one. In a chain of two nonzero Ising bonds
the resulting effective bond sees both cuts, violating the identity.
So one must prove that the two cuts are separated on the retained
graph. No size estimate on the effective ratio yet.

## 17:30 UTC · Arbitrary thickness

ProbeFold3.log checked the source through Fold.marginal_flat,
including Fold.su_symm, Fold.splice and both Haar changes of
variables. Also checked the abstract Parity.Model.extract.
The next theorem fold_int still had two syntactic mismatches on
pointwise multiplication. Earlier diagnostics in WilsonExchange1/2,
WilsonParity1 and ProbeFold1/2 include a dependent unit vector,
a sorted direction pair, a product permutation and the boundary
case r=j. Do not use these failed builds as evidence. The individual
module build started after checking digests against 52 heat sources.

Lean 4.33.1 commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6.
Mathlib in the fixture manifest is 0df444a360eaa60ab8c11dca51a86af692955474.
Manifest SHA-256 1ce2275dec14d57fdbd5710d009d6854b79e0848d86c4e3b059d32a39e8bb6cf.
Finite model from Formulation/WilsonDefinitions.lean in the 3932084a
fixture, SHA-256 459555bb5c673a4d395d784b2e563dedcb99747299adee73d13fbe56b723c3f2.

Next use the ratio product as a prediction. Compare the mean
square after omitting more layers with that before omission.
Test the identity by direct finite orbit summation and a chain
with an exactly integrated two-bond segment.

## 17:35 UTC · Which boundary data matter

To test the response between **just two layers**, let Xᵣ denote
the prediction of M(0) given all outgoing links at depth ≥ r,
r>2. Use the explicit quotient of Haar integrals. When two
exteriors agree at r, the ratio of their weights is independent
of the interior by face locality. Thus Xᵣ is a function of
layer r alone. For r<R use the response q at r after keeping
only r and R. Seek

    E Xᴿ² = E (Xᵣ q Xᴿ) ≤ (E (Xᵣ q)² E Xᴿ²)^(1/2).

Here Xᴿ denotes the prediction at R. It is fixed when the inner
layer is turned, whereas Xᵣ is odd. The first equality should
follow by the marginal identity on these two layers. If it does,
one can estimate the loss at each step using only the mean of
q² biased by Xᵣ², allowing rare exterior values and discarding
no exterior fields. Compare [earlier §(5)-(6)](../library/gap-solve31-astra62.md)
which conditions on narrow cell labels outside an inner box.
The hits for concentric boxes in the library included [the cube
argument](../library/gap-cub6-astra62.md) using good plaquettes
in two copies. No such restriction is proposed here.

Planned test of usefulness. Predict at both ends to get a bound
on a distant pair by the prediction power. Try to prove that any
soft spectrum forces a nonzero lower limit of a geometric average
of rescaled powers on late grids. A quantitative estimate for the
actual Wilson law is still needed.

## 17:44 UTC · A test on one offset

ProbeFold5.log checked through step_cross and step, with two
unused-section warnings and two errors at the final translation
argument. Corrected for ProbeFold6, also testing a general chain
and a cubical depth. Each coordinate of a plaquette origin shifts
by 0 or 1. Thus the maximum of the four circle distances sees
at most two adjacent depths, even across the return. The first
coordinate of the first offset already separates two open boxes
of physical radius n once 5n+5 ≤ L^m. This avoids using layers
whose area grows with the total period for a fixed physical radius.

The separate build so far passed WilsonMarks, WilsonParity and
WilsonExchange with only propext, Classical.choice and Quot.sound.
The modules use Formulation.WilsonDefinitions from the fixture.
The lock is shared and the queue contains other jobs. The command
to inspect a process (ps) was denied. No policy changes.

Idea for a continuum test. With n = 2^j write tⱼ² = 50(n² + 3).
For j ≥ 7, the angular error n²(pair+V) ≤ F ≤ 3D and the tangent
estimate D(tⱼ) ≤ 4 V(tⱼ₋₁) would give

    n⁸ V(tⱼ) ≤ (n/2)⁸ V(tⱼ₋₁)/4 − n⁸ pairⱼ.

This even works with the signed last term. Pay the curl charge
from V four scales back. Try a weighted sum with geometrically
fading memory, so occasional sufficiently small values suffice.
Use a fixed reference pair at finite cutoff to cancel the unknown
normalization on passage to the limit. Need to prove an estimate
on the two-layer responses and enough control at a starting box.
No continuum matching or phase construction follows from locality.

## 17:52 UTC · What the cut can lose

Pushed a8e225e46. ProbeFold6 checked the translated pair and the
chain of ratios. It found a topology warning and errors in the
maximum and the periodic cast. ProbeScale1 had an early rewrite
of R(i+1) under the radius. ProbeFold7 checked box_pair after
those repairs, the signed Scale.finite and Bridge.gap_of_boxes.
That run also reported one unused simp lemma and a missing
nonzero proof in the extra isolated-scale argument, with a
misplaced end in its scratch wrapper. Testing those separately
from the successful declarations. suite1.log now through WilsonFaces.

At a fixed cutoff put P(r) = E Xᵣ², C(r,R) = E (Xᵣ q)².
Lean checked P(R) ≤ C(r,R) ≤ P(r), hence the product bound
using C/P with zero at P=0. This avoids a worst-case exterior.
A binary check shows a loss. Take x,z independent signs with
density (1+sxy)(1+tzw) at fixed y,w relative to uniform.
At s=0 the mean of x is zero, while the likelihood under
(x,z) ↦ (−x,−z) has square t² for any 0<t<1. No universal
converse by the cut response. This example is outside Wilson.

New route to remove that loss. Correct w M by a sum of terms
hᵢ−Jᵢhᵢ, with Jᵢ Haar integration on just layer i, i<r.
Divide the result by w to form a trial field. Expect its
mean square to bound P(r), with equality for a telescoping
choice of the hᵢ. Look for trials requiring only local data.
This by itself does not prove smallness.

For an isolated distance use the slope alternative. If
V(tⱼ)>−2 pairⱼ then n² V ≤ 6D, so the heat tangent with
tilt 64j at time 1 should force V(tⱼ) ≤ 2^(−64j)V(1).
Compare the charge at j+4+⌊j/b⌋ to times before and after
2^(j+4). Seek a test of one rescaled pair with loss of
10/b powers at arbitrarily sparse j when D>5(b+1). Searched
lean/heat and the oblique, charge and curl notes for prior
isolated, single-offset and lacunary variants. Coverage partial.

## 18:06 UTC · Signed tests, the minimum and a restricted regime

Pushed cd4bb89f7. ProbeFold8.log passed with 60 axiom reports
on 19 module bodies, all propext, Classical.choice and Quot.sound.
The isolated-distance estimate, conditional physical implication,
zero-coupling, missing-separator and spectator checks all passed.
This was a combined elaboration with WilsonRead and OffsetFinite
imported. Separate builds remain in progress under the shared lock.
ProbeTrial1.log checked the minimum over one-layer corrections with
one unused topology warning. Removed the unused instance.
Proofs and constants going into library/oblique-fold.md.

Testing two consequences. First, telescope to the last layer to
express the sign of a finite expectation by the existence of a
pointwise witness. This has to be equivalent to the finite test.
An uncontrolled witness can depend on the full field.
Second, try to combine the [gapless charge control](../lean/heat/StressControl.lean)
with the six shell coefficients and an explicit Gamma integral.
This tests whether a bounded rescaled pair alone can ever suffice
given just the numerical premises. No gauge theory assigned.

Also trying to prove actual exponential decay for small |β| by
a site update and weighted oscillations. Each source has at most
five possible predecessors, hence 25 neighbors and at most 80
affected faces. The full change of action costs at most 160.
A reversible Haar proposal with exponent βΔS/2−80|β| would reject
with probability at most 1/400 for |β|≤1/64000. At an interior
site, a weight growing like 2^depth increases by at most four
across an affected face neighborhood. Try to lower the weighted
oscillation sum by at least half the site's contribution. A
near-minimizer argument would then give a bound independent of
volume. This is strong bare coupling. No inference to the
required weak-coupling limit. Searched Lean for Dobrushin,
disagreement percolation, strong coupling and cluster expansion.
The uniform-in-volume hits in GapChain/Stage3 concern different
objects. No priority claim.

## 18:17 UTC · Tests with and without a signal

Pushed through db4d53f99. The [hand argument](../library/oblique-fold.md)
covers the results so far. ProbePoint2.log passed the minimum
and the equivalence to the finite signed test. ProbePlain1.log
checked the one-offset theorems and the gapless control together,
including the Gamma integral and all six shell entries. ProbePoint1
had a support rewrite and a misplaced doc comment. ProbeControl1
needed a beta reduction in the integral. These earlier probes
are failed builds. The per-file checks completed the first eight
modules and WilsonScale. Extended the working lease to cover
the remaining checks on the shared machine.

The control with V(t)=1/(3t⁸), H(t)=1/t⁸ shows that bounded
rescaled samples on every sufficiently late scale do not imply
a gap under the numerical premises. The actual field construction
and matching are absent in that example. Another check is to
compare any strong-coupling estimate to late-grid matching to a
live heat law. [Offset.endpoint](../lean/heat/OffsetMean.lean) and
[Offset.offset_limit](../lean/heat/OffsetRead.lean) give a strict
negative continuum pair for sufficiently large argument. A
volume-independent exponential bound **in lattice units** on fine,
growing grids would then force the same square normalization to
beat every fixed exponential in L^K on those grids.

ProbeLocal1.log found a negated equality rewrite and two shift
cancellations. ProbeLocal2 checked the near-minimizer comparison,
the site and face counts, initial oscillations, detailed balance
and the one-move estimate. Outstanding in that run were a continuity
rewrite, an elaboration timeout on the integrated bound, an instance
for the source sum and second countability for SU(r). Revised with
the direct continuity integral, scoped heartbeat increase on spread
and explicit instances. Waiting for ProbeLocal3 including the
refinement check. No license to infer anything for the required
large β from this estimate.

## 18:29 UTC · Testing the size of the response

ProbeLocal3 failed on the integrated one-site bound and SU topology.
ProbeLocal4 accepted the induced topology on the matrix subgroup
but still timed out at composition with a constant. Separated out
the continuity of a section on a general compact space. ProbeLocal5
queued. The standalone suite checked WilsonFold, WilsonLoss and
WilsonScore. All scratch diagnostics under /tmp/ym4d-fold.

Another attack at large β. Does (3) contract at all with every
single layer kept? The [box swap cost](../library/gap-solve15-astra62.md)
tests a two-history move, and the [bare plaquette moment](../library/gap-wpar-fable-check-astra62.md)
controls a single concentration scale. Neither would by itself
bound the cost with the prediction squared as weight. Searched
for related affinity estimates, including the adjacent-slab
comparison in the first reference. Trying the following test for
the actual SU(2) Wilson law on the straight torus.

Use a cubical cut. On its positive 0 face choose an exterior
tangent link at height r+1, far from corners. Try both a small
rotation of its value of chord 1/β and no rotation. Then make a
gauge change at its origin with each of the eight quaternion
units. The true density is independent of the second choice and
changes by at most a fixed factor under the first. In the
exchanged law exactly one plaquette containing this link crosses
the cut. Its normal staple comes from the other side of the mirror.
The mixed change of log weight should have magnitude at least
one for a suitable pair of gauge choices. Many separated patches
allow simultaneous changes. The squared prediction is unchanged.
If this works, the affinity divided by the prediction power is
exponentially small in the number of patches, so the paid ratio
in (3) is near one. This would constrain how the layers are
chosen. No obstruction to the physical gap follows. Started the
finite-product argument in WilsonOverlap.

## 18:33 UTC · Strong coupling proof

Pushed through c57749406. ProbeLocal5.log passed with 22 axiom
reports for the seven new module bodies, including SU(r), all
using propext, Classical.choice and Quot.sound. The comparison
gives |pair| ≤ 128000/2^depth at |β| ≤ 1/64000 uniformly in the
period. [Section 6](../library/oblique-fold.md#6-a-bound-uniform-in-volume-in-the-strong-coupling-region)
has the derivation, an alternate check by cyclic sweeps and the
refinement contradiction at bounded exponential normalization.
Both comparisons share the single-move inequality. No new
independent review. Standalone imports still pending.

For the adjacent-layer test, at fixed field take the finite sum
over simultaneous changes at all patches. Normalize the two
square-root vectors u,v on each patch separately. If the true
log weight has span ≤ 6 on 16 choices then u ≥ exp(−3)/4.
A difference ≥ 1/2 between two log likelihood ratios forces
the ratios v/u to differ by a factor at least 5/4. This gives
1 − ⟨u,v⟩ ≥ exp(−6)/3200. Sum over the choices first. Under
additive changes of both log weights the affinities multiply.
Then integrate over the field. The first combined check passed
the single-vector estimate and harmonic inequality, failing
at a parenthesis rewrite for the product. Testing again with
the log-weight lemma and the adjacent marginal identity.

## 18:50 UTC · Removing a mistake in the patch check

Pushed through 24fcb780e. ProbeOverlap4.log checked 12 reports
including the full-density identity for adjacent cuts, conditional
loss bound, 16-choice test and the Haar integral. ProbeGauge2.log
checked four reports including gauge invariance of the prediction.
All used only the three standard axioms. Earlier errors were the
square-root normalizer, integrability rewritten under composition,
an unexpanded prediction and loss of the Haar probability instance
after unfolding. Suite2 has checked each module through WilsonBox.

Ran python3 checks/oblique_fold.py. This check forms actual changed
face words on two patches in each of three fields with rational
unit quaternions. For every assignment it evaluates the full
change of log density in the original and exchanged arrangements.
It uses direct multiplication with rational entries, independently
of the tensor argument. The first test of the sum of squares
failed (quaternions1.log). The original crossing face contributes
a common shift. After centering, every sum of eight squares is
two. All six checks passed (quaternions2.log) including the
unshifted likelihood spans and additivity. Finite checks cannot
supply the hypotheses on every field. No Wilson integral estimated.

Next test the formal assignment on SU(2). For r ≥ 24 and period
at least 2r+6, take r centers with coordinates
(r+1,0,3+3(i mod 4),3+3⌊i/4⌋). On each patch use one of two
rotations of the forward 2-link and one of eight gauge choices.
One occurrence in six crosses the positive 0 face. The two last
coordinates are fixed by exchange, so distinct patches never
share a plaquette before or after exchange. Testing the packing,
matrix and interval estimates. The conjectured bound on an
entire interval of adjacent cuts is a fractional loss at most
ρ^r/(1−ρ), ρ = 1−exp(−6)/3200, provided the last power is
positive. A layer omitted between the two ends of a step would
invalidate the raw-density argument.

## 19:11 UTC · Combining the patches

Pushed through 0ce40dd1c. ProbeBarrier1.log and the first eleven
axiom reports in ProbeFaces2.log checked the interval estimate,
SU(2) frame, packing and six-face calculation. ProbeFaces3.log
failed on a redundant dsimp in the mixed-difference proof.
The dependent reports with sorryAx give no verification of the
conclusion. Removed that line and an unused hypothesis and
restarted. Individual module checks continue under the lock.

A refinement check can avoid an extra hypothesis of positive
power. In a live matched limit the angular theorem gives strict
negativity at each sufficiently large fixed dyadic index.
The same holds on sufficiently fine cutoffs for that index,
so the power at the final box is positive by the separated
pair bound. Start at the first physical box. If the interval
estimate holds, the consecutive-step upper estimate there
stays above half the absolute reference pair on late cutoffs,
even before multiplying by the large factor in (4). This
would rule out that choice of steps for this proof of (4).
The two-layer law at dyadic spacing is different.

## 19:15 UTC · Consecutive layers and a different test

Pushed through 37482993e. ProbeFaces4.log passed with twenty
reports, including Overlap.thin and Overlap.late. Only propext,
Classical.choice and Quot.sound. See §7 of the note. Independent
checks on selected fields as above. No independent review of the
proof. Standalone compilation continues.

A new candidate for the critical sum in §3. Use the Wilson
conditional projections P and Q retaining every second cubical
wall at alternating radii in physical units, and put
T=(2P-I)(2Q-I). This is an isometry. A source f at radius 4
reaches at most radius 4+2j in j steps. Its pairing with a
distant prediction should be unchanged up to that time.
Try f=X at radius 4. Seek u with f=(I-T)^4 u and
E u² ≤ C |g₀| uniform in cutoff. This asks for one estimate
for the marked source. No bound on all observables is assumed.

At n=2^k let Bₙ average the first n powers of T. Then
Bₙ^5 f=n^(-4) (1-T^n)^4 Bₙu. One factor on the right gives
||Bₙu||²-||B₂ₙu||² times four when squared. The others cost
at most four each. Up to radius 128n there is room to pair
this averaged field with the prediction without changing the
pairing. If this works, the critical sum of n^8 P(128n)
is bounded by 256 E u². I found prior block gap and Poisson
arguments by searching the library. I have no proof of the
uniform estimate and will test the exact finite implication
and the obstructions to obtaining it.

## 19:27 UTC · A finite trial using only positive moments

ProbeWalls2.log checked Wave.five, read_pow and critical, and
the projection identities tower, near and trim. The trace
calculation in the projection still failed on the measurable
space instance and the operator power needed a type. Correcting
these before using the new files. Individual lean modules
through WilsonRefine, WilsonSingle and WilsonBarrier passed.

Instead of asking for an exact fourth primitive, pay for
E u² + 2^(8m) E(f-(1-T)^4 u)² on a finite window of m
scales. A cost o(m)|g₀| along the same quantifiers as in (4)
should suffice. For a candidate use the positive moments
cⱼ = E[f (PQ)^j f]. On even-wall functions PQ is the restriction
of A=(2+T+T⁻¹)/4. Let J=4^m and S=I+A+…+A^(J−1). Take
u=T⁻² S² f / 16. Since (1-T)² T⁻¹=4(A−1), the residual
is 2A^J f−A^(2J) f. The squared norm of S²f counts quadruples
with maximum j at cost at most cⱼ each. The residual costs
at most 10 c₂ⱼ at j=J. Thus the desired bound follows from
a sublinear estimate on the sum of ((j+1)^4−j^4)cⱼ for j<J
in units of |g₀|. This is still an open normalized estimate
on the interacting Wilson dynamics.

Ran python3 checks/oblique_wave.py, log wave1.log. This
separate exact calculation on free-ended two-state chains
uses spin coefficients and the transition law. Three runs
at t=1/3, −3/4 and 31/32 passed including the moments through
16, trial residual, telescoping, and failure one site beyond
the protected range. Does not test large Wilson volumes.

## 19:39 UTC · The rate still needed

Pushed through a6f30a047. ProbeWalls3.log checked the finite
trial test and Wave.gap with the three standard axioms. Replaced
a proof-local letI with let. ProbeWalls4.log also checked
Wave.sweeps. It failed on two noncommutative identities in
WilsonGreen and a reserved token in WilsonReverse. The reports
of gap_of_sweeps and comparison in that run are invalid.
The full standalone checks for the first 44 modules are
complete. Of the new modules, the first individual passes are
WilsonMixed, WilsonPack, WilsonAverage, WilsonPrimitive and
WilsonProject.

On the same chain as the check, let each state also carry the
same random t with density 8(1−t)^7 on (0,1). This chain uses
a shared parameter, so the comparison to Wilson is limited to
the separation and projection identities. Prediction power
is 8! divided by (2r+1)⋯(2r+8). Conditioning a combination of
site signs on the opposite parity contracts its coefficient
one-norm by at least the factor 2t/(1+t²) in the sense that
the result is bounded above by that factor times the input.
Integrating gives cⱼ ≤ 24/j⁴. The predicted sum at distances
128·2^k grows linearly in the number of scales nevertheless.
The fourth power needs an improvement even with positivity
and exact conditional independence. This example is on paper.
No implication to the actual mass gap follows from it.

Next finish the two-sided finite comparison, check the standalone
module imports and test whether anything in the finite law
controls the normalized long-time tail of the alternating
averages. A finite-volume minorization from positivity alone
deteriorates with the total action range. Do not pass that
constant through a physical limit.

## 19:51 UTC · Two-sided comparison

Pushed through 7e0bb3e42. ProbeWalls5.log checked the reverse
bound for every trial. It failed on an operator-ring rewrite
of the square of a negative. Expanding on functions fixed it.
ProbeWalls6.log passed with 30 axiom reports including the
construction and Wave.gap_of_sweeps. Axiom reports in these
successful proofs list only propext, Classical.choice and
Quot.sound. All standalone modules through WilsonUnitSteps,
WilsonPropagation, WilsonSums and WilsonLazy passed.
See [§8](../library/oblique-fold.md#8-alternating-conditional-expectations-at-fixed-physical-spacing).

For the actual law the sum W of the positive moments on the
first 4^m updates is bounded by 12288 times the cost of *any*
continuous trial. The polynomial trial costs at most 11 W.
Thus optimizing over the trials cannot improve the order of
this condition. This is a comparison within one sufficient
test. It gives no lower estimate on actual long-range
correlations. To use it one still needs o(m) in units of
the absolute reference correlation, with the quantifiers in
§8. The mass gap and the construction and identification of
the continuum theory are still open.

## 20:04 UTC · Verification and handoff

Code through 7e0bb3e42, main note through b0acd93f2 on
astra/mass-gap-mini. Started from 1b8db1bee. The additional
strictly positive product-chain example in §8 removes the
shared parameter by using independent sign modes at dyadic
correlation lengths. It and the comparison from the full
Wilson density are hand checks, with no downstream Lean use.

The complete affected suite passed. All 60 files under
lean/oblique, including the two original modules, were checked
separately. A new joint import of all 60 reported the same
178 distinct declarations. Every report used exactly propext,
Classical.choice and Quot.sound. No error or warning in those
final compilations. The source scan found no proof holes or
new axioms. Verified the fixture and manifest digests above
again. Reused the prebuilt 52 heat objects after verifying
the 52 source hashes against their local manifest. No clean
rebuild of heat, Mathlib or the rest of the repository. No
independent review, audit verdict, landing or off-machine PR.

Reproduction guidance is in [§9](../library/oblique-fold.md#9-verification-instructions-and-scope).
Temporary logs are on this machine under /tmp/ym4d-fold.
The separate compiler logs are build/Wilson*.log. The build
batches are suite1.log through suite17.log. suite18.log
checks all source and dependency stamps and reuses the
unchanged passes. build/Final.lean is the combined import,
with output Final.log and summary join.log. The separate
rational checks are quaternions2.log and wave1.log. Earlier
failed probes and the failed uncentered check are retained.

**Open decision.** To advance §8 one needs an estimate using
the plaquette dynamics on the physical sequence, beyond the
Markov property and positivity. On each fixed period the global
density comparison gives exponential decay under the sweeps,
but its constant for even-period SU(2) is at most
exp(−2|β|N⁴). I do not have the required bound on the
source-weighted moments or the alternative signed test. Neither
the assumed common normalization nor the continuum premises
are constructed here. E, F, S and G on a common physical phase
for all required groups remain open. No claim of exhaustion
of other approaches.
