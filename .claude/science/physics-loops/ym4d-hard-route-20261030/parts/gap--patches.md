lead: OpenAI/GPT-6/configured ym-patches-0101
lease_until: 2027-01-01T16:28Z

## State of attack

2027-01-01, started 14:02 UTC. [Full target](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
open. Source 0d22a12ae5a498b34f5b3fe77dc4bb19fb6969f4 on the local
remote's default branch astra/mass-gap-laptop. Research procedure and
premise registry from cached main 8b11ae2bb95e. Fetches of main and
ai/execution failed because neither ref is served here. Separate sparse
worktree made directly with Git, preflight passed without a worker or
model check. Open-ended solo research, checkpoints at most 30 minutes
apart. Local Lean queue reports 4.33.1, commit 819816b2e0a3.

The [sign reduction](../lean/Thermal/Patches.md) and the
[interacting strip estimate](../lean/Thermal/Ribbons.md) passed
one combined replay in Lean. The background covariance below is
open. Unchecked in the obligations list means awaiting independent
scientific review.

## Obligations

- unchecked: local_reduction -> local adjoint replacement error at every fixed physical rate
- unchecked: ribbon_mixing -> exponential decay of absolute conditional covariance averaged over exteriors
- open: BackgroundCovariance -> decay of the replacement observables in the Wilson law
- open: LocalDependence -> positive physical rate in the centred SU(2) scalar reconstruction
- open: CommonFieldsAndSpectrum -> Clay for every group in the contract

## Requests

Independent review outstanding. No change in scientific standing.

## Work log

14:06 UTC. [Prior work](../prior/patches.md). Started building the
Thermal source as a Lean module for development. SHA-256
`67dcd91a67d55e146457521625e7dcc4e1093253457751c5c099c47a785c916f`.
Use the supplied periodic SU(2) Wilson model. None of the framework
axioms, registered primitives, fitted values or hypothetical spectral
bounds enters the finite estimate.

At fixed physical times [the current test](../lean/Thermal/TurnWindow.lean)
needs a small sum over local positions after prefixes are integrated.
Try separating rare high-action patches from the dependence estimate.
A per-pair error must pay for both sets of positions. A single large
plaquette can cost only 2β in action, while the log of the number of
pairs grows like 6 log n. Try first to prove an exponential moment for
a whole set crossing one slice, using positivity of the derivative of
the reweighted Gaussian kernel. Then test how much can be discarded
after conditioning. The test must hold on the actual periodic law with
the sum over positions included. If the cost grows too fast, try a
comparison of whole amplitudes before erasing. An upper estimate on
the remaining mixed response would still be needed.

14:11 UTC. Drafted PatchJet and PatchKernel. For one coordinate vᵢ
contract the two jet slots with (−vᵢ,1). The kernel is the exponential
Gram kernel times a⁻¹ − (vᵢ(x) − vᵢ(y))². The squared variations
over the four real entries of row zero sum to twice the loss per
link. Summing the certificates and restoring the offset should give
positivity of the derivative of a^(2|s|) exp(−a Dₛ) for a > 0.
The comparison needed here is for a positive functional of kernels.
Its pointwise counterpart would fail at large Dₛ. Lean development
and logs under `$TMP/ym-gap.0FGuxD/proof`. Initial build in
flight. The first probe was submitted before the import was ready.

14:17 UTC. Initial.lean passed (Lean 4.33.1, 1305 reports, 77 warnings).
Attempts jet1/jet2 failed to import. The queue omits the working
directory from LEAN_PATH. Tested a local module setup file with Lean
and Mathlib imports. Jet3 and two short probes returned 70 without a
diagnostic. Compared SHA-256 and sizes. The runner copies the output
as soon as rc appears, before transfer of large files has finished.
The local Initial.olean was 11445248 bytes, later 186368 after another
round trip. Restored the 96151392-byte original from completed job
1798812387-31974, with cmp before submitting. No runner changes.
Source and logs for exploratory checks in proof/attempts. The final
check uses the usual source replay without these development imports.

14:22 UTC. Lean accepted wilson_patch_moment in attempts/jet7.log,
including arbitrary transverse directions, all rectangular periods at
least two and 0 < u ≤ 1. Three errors later in that job on the slice
specialization. Replaced the continuity argument there with a finite
sum of continuous maps. Earlier failures included nested product
sums, converting a membership proof through an iff, two reduction
timeouts, a derivative conversion and dependent indices in translation.
Proof source still subject to full replay.

For positive p ≤ k after prefix erasure, write b and a for their
respective RMS over the two active links. The affinity between p and
its conditionally independent version can lose a factor b/a when p is
replaced by k. Both squared marginals give the same integral against
1−b/a. The scalar inequality 2 b² (1−b/a) ≤ a²−b² should give
pairSquare(k) ≤ pairSquare(p) + 3(mass(k)−mass(p)).
This would allow the discarded part to depend on erased links and
each pair to use a different patch.

14:23 UTC. Development check attempts/jet8.lean, SHA-256
`e117abbc1cfc9080d9face6819f16ceded6bdf27bb18e893b43d4cc7ba1027d0`,
against Initial.olean from the source above. Exit 0. Script matched
all 31 reports in attempts/jet8.log to propext, Classical.choice and
Quot.sound only. Through PatchSlice and TrimOrder. Full clean Thermal
replay pending.

[wilson_patch_moment](../lean/Thermal/PatchAxes.lean) bounds the
integral of density times exp((1−u) β ∑ Dₚ) by Z / u^(2m) for m
distinct plaquettes crossing a common layer. Dₚ = 1 − halfTrace of
transport. No independence assumption. [slice_moment](../lean/Thermal/PatchSlice.lean)
is the first boundary version for the squared cylinder. At u = 1/2
the factor is 4^m. These statements leave the response on the
retained part open, and do not address the other field sectors.

14:28 UTC. Pushed through TrimOrder at e3ea67aeba after masking
the scratch path flagged by pre-commit. The first trim probe failed
on addition of integrable functions. Typed the integrands explicitly.
Lean accepted the combined development file attempts/trim3.lean
`15f75ec524aa39e4b4c082106030bf9461cfe17dd309168eebeffe388579ff53`.
All 42 reports in attempts/trim3.log matched, no warnings. Full
replay remains due.

[trim_square](../lean/Thermal/TrimSquare.lean) proves the proposed
constant 3. In [TrimSum](../lean/Thermal/TrimSum.lean) write r for
the list length. Choose any patch at each end per pair and any
0 < u ≤ 1 per pair. Their normalized scores
u^(2m) exp((1−u)β ∑Dₚ) have expectations at most one apiece.
Replace k by any positive continuous p ≤ k agreeing with k where
the sum of the two scores is ≤ B = 1 + 33600 r². Then the total
increase from restoring k is bounded by 6 r² Z/B ≤ Z/5600.
The prefixes may intersect the patches. Only the sufficient
implication from a bound of Z/5600 on the retained sum to a
scalar gap was proved. No choice of p that meets this bound
has been established.

Next try all layers in one direction. On an even time circle
cut opposite bonds. Apply positivity to reflect either half,
replacing both cut kernels by the unmodified kernel. If the
word maximizes the integral with the fewest marked plaquettes,
a cut through any mark should contradict minimality. The extra
issue is operator order for a full layer. Merely multiplying
positive kernels in time need not preserve positivity.

14:36 UTC. Pushed the two-prefix comparison at fb6085afb4 after
a whitespace fix. Lean attempts/cone6.log checks the Gram order,
reflection, finite maximum and period-two-inclusive temporal result.
Developing a generalization with a separate continuous weight per
slice. Spatial plaquettes would then be reflected with their slices.
The maximization only needs the location of temporal marks to be
penalized. Copying spatial weights cannot introduce any previously
removed direction. Development failures so far were name clashes,
unused section variables, dependent index simplification, a sum
over a reversed half and beta reduction under the integral.

14:47 UTC. Generalized reflection to arbitrary spatial weights and
removed one marked direction per application, with previous directions
kept clear. [MaskMoment](../lean/Thermal/MaskMoment.lean) now controls
any subset of geometric plaquettes. The condition is two or more
sites and even length on at least one axis of each plane. A global
condition of this form allows one odd period. The ratio boxes use
length 2n on each spatial axis. This proves the common-u bound of
[the written result](../library/gap-wpar-fable.md#31-setting-and-statement)
on a larger class of periods. The proof first differentiates in Gram
order and then reflects gauge-averaged kernels. It does not require
the two crossing link sets to form a forest.

The auxiliary query after weight6 failed on an unknown library name.
The proofs through wilson_joint_moment checked there. Attempts/region2
then checked those proofs together with the general restricted ratio
test, exit 0. Replaced two deprecated names for replay. Earlier
failures included an if with a dependent decision procedure, an
implicit shape parameter and rewriting inside an applied lambda.

Next make the restricted domain explicit. For each size m count
plaquette sets reached by a walk with 2m steps. There are at most
48 n^4 choices for the first face in the ratio box. Exponential
budgets in m should then give one bound simultaneous over all such
sets. Aim to leave only a comparison of integrals on this region.

14:55 UTC. Pushed c9fe7725ce. Build source through RestrictedRatio
has SHA-256 `daff1ae5c30c90f6d193248d8e07f340413768660bd7ee7ad7cce686efcc03db`.
The three failures in region3.log were library queries after the
proofs. The general restricted criterion uses a total exclusion budget
of 1/1000 and requires 50 Z_restricted² ≤ 51 Z_double. The implied
multiplier 1.02/(0.999)² fits 1 + 42/1765.

Development attempts/walk3.log checked the count and the mass bound.
Walk4 also checked the conditional gap criterion. The new graph
specialization had errors on step inverses and cardinal reduction.
Earlier walk2 failed on a syntax error, an abbreviation and a query.
For each nonempty connected set of m faces, insert a two-step
excursion every time a new face is joined. At most 512 moves
give at most 48 n^4 times 2^(18m) possible sets. Budget
a^5 2^(−19m) per set with mesh a. Set u = 1/16 in the moment.
The retained region simultaneously satisfies
β totalLoss ≤ 16β + 20m for every such set, losing relative
weight at most 96 T^4 a when a(n+4) ≤ T and log(1/a) ≤ 3β.
The last condition holds eventually on the calibrated sequence.
This does not yet bound the ratio of the retained integrals.

Next investigate whether control of curvature transported in an
axial gauge can help. [The coherent field example](../library/gap-wpar-fable.md#61-remark-opt-theorem-fs-is-the-limit-of-every-argument-that-reads-only-gd1-proved)
warns that diagonal action estimates allow coherent addition of
many small angles. Need a check of what can actually be extracted
from transfer positivity for a long strip.

14:56 UTC. Lean development check walk5.lean
`b30265164ad5acc35e03954d1196d1af77c931c86ba2b407dd59e75c74b9d5f2`
passed. All 99 reports in walk5.log use only the three standard
axioms (nine omit choice). [linked_faces](../lean/Thermal/FaceWalk.lean)
identifies the corner move graph, including identifications on short
periods. [walk_gap](../lean/Thermal/WalkGap.lean) still requires a
comparison with the doubled period for infinitely many cutoffs.

15:02 UTC. Pushed eefb5cefc6. Investigated long holonomies. The
time-frame source bound, the first moment and the weaker rectangle
exponent were already in the [conjunction study](../library/gap-conj-astra62.md#the-time-reserve-on-the-bare-wilson-torus)
and [rectangle note](../library/gap-par-wilson-astra62.md). A
midpoint shift depending on both endpoints is outside the space
of contractions of the half-layer. No new rectangle theorem.
A search on Gaussian overlap and lattice rectangle estimates did
not supply the missing inequality.

Pursuing the centre ambiguity in a different way. For A = log(1/a)
and β ≥ 0.37 A, choose u = 1/256. Give m faces a budget
exp(−4.02 A) 2^(−19m). When A ≥ 10000 and m ≥ 11, the
retained mean normalized trace is ≥ 0.001. The margin uses
11 × 0.999 × 0.37 × 255/256 > 4.05. The total excluded fraction
is at most 96 T^4 exp(−A/50). This threshold is asymptotic only.

[SignRegion](../lean/Thermal/SignRegion.lean),
[SignBox](../lean/Thermal/SignBox.lean). Development sign2.log
passed, including sign_box for every fixed ε > 0. Attempt sign1
failed on subset coercion and a library query. Two retained fields
cannot have opposite traces on a connected set of size 11. Compare
[the earlier lifting argument](../library/gap-solve12-astra62.md#deleting-plaquettes-incident-to-one-direction)
using directional deletion. Try to turn this simultaneous result
into a bound on the covariance contributed by the unresolved link
signs. For this, a small connected component of their relative
plaquette signs needs to be realized by a change of link signs.

15:10 UTC. Pushed 97875f0982. The build inventory refused an
unlisted draft, then passed with it outside the pack. Through
SignBox the source hash was
`8698e53e9a762dd077348fea57b75829a23f9409d37e78d125d3ecb145f2fb9b`.
[FluxFill](../lean/Thermal/FluxFill.lean) fills a closed mod-two
plaquette cochain when every axis has a slice with vanishing
transverse part. Sum on a coordinate interval, subtract the
value on the empty slice and take the curl. The remainder on
transverse pairs is constant in that coordinate by closure,
hence zero. Later sweeps preserve the earlier vanishings.
Three axes exhaust all planes. No choice of a lift to the cover
and no classification of torus cohomology needed.

Use the graph on plaquettes joining all base points in
{x, x+e₀, x+e₁, x+e₂, x+e₃} at any x, in any planes. This
includes opposite faces in a three-cube. Each component of
a relative curvature separately obeys the cube equations.
[FluxCluster](../lean/Thermal/FluxCluster.lean) realizes its
signs alone by a link change when the component has fewer
faces than every period.

For each relative link field c use the density w(U) w(cU) /
∑_z w(zU) with respect to product Haar and counting measure
on c. [LiftPair](../lean/Thermal/LiftPair.lean) proves that
summing gives the original Wilson density and that a simultaneous
sign change supported in the relative curvature preserves the pair
weight. Attempts/flux5 and lift1 passed. Earlier problems included
step simplification, surplus tactics and failed library queries.
Lift2 proved cancellation on small components and failed on
unfolding the trace in a sum over a large one. Next try a tail
budget depending on separation and extract an estimate on the
actual two-point function.

15:17 UTC. Pushed 050b66b12a. [LiftSwitch](../lean/Thermal/LiftSwitch.lean)
cancels the pair integral of the product of two trace differences
for each relative sign field whose cluster at p has size below k.
Here every connected set joining p and q has at least k faces and
k does not exceed any period. Fix the start of the walk at p. The
volume factor in the earlier draft drops out. For β ≥ 64,
use u = 1/2 and budget exp(−β k/4) 2^(−19m) for each connected
m-set containing p. Any retained set of size ≥ k has positive
total trace. The two copies have identical Wilson marginals and
cannot both be retained in the presence of such a disagreement.

[LiftCorrelation](../lean/Thermal/LiftCorrelation.lean) and
[LiftDistance](../lean/Thermal/LiftDistance.lean). Writing M for
Wilson averaging over signs with the raw adjoint links fixed,
the difference Cov(w_p,w_q) − Cov(Mw_p,Mw_q) is bounded in
absolute value by 8 exp(−β k/4), with k up to one plus the
periodic distance along any one coordinate, subject to the period
cap above. [LiftPhysical](../lean/Thermal/LiftPhysical.lean) makes
this ≤ a^r eventually for any fixed natural r when a k ≥ δ > 0
on the calibrated sequence. This does not localize M as a function
of adjoints. No estimate on Cov(Mw_p,Mw_q) has been proved.

Attempts/lift8.lean
`60dbc762cfe36de00bec7ce234a0eefd9c3d9b1be8bcc6f9fa40d18641113bc7`
passed, 178 matching standard-axiom reports. Earlier failures in
lift3 to lift6 included indicator simplification, a timeout, a
finite sum divided by a constant, a leftover volume factor and
a name collision. Build through LiftPhysical has SHA-256
`899bba2a0a1a948df159fdb2d5534dbe88c683e22ee40ad3d11fc802bff67308`.
Full clean replay due after testing higher products.

15:28 UTC. Pushed e5fe0a9a8a. Extended the cancellation to bounded
continuous tests invariant under short switches at p. Replacing
traces one at a time gives 8 m exp(−β k/4) error in any product on
m mutually separated faces, even against a continuous function of
all links modulo signs bounded by one. Attempts remote1 to remote4
included failed library probes, simplification and rewriting errors.

For fields U,V with equal plaquette traces in the coordinate box
of radius k−1 around p, compare M w_p(U) to M w_p(V) by coupling
independent sign sums. Short components cancel again. A long
component has a rooted k-subset in the common box. Hence the
difference is at most 2 MR(U) + 2 MR(V), where R is the sum of
budget times score over rooted connected sets, E R ≤ 2 exp(−β k/4).
[LiftStability](../lean/Thermal/LiftStability.lean) through LiftWindow
passed, attempts/remote6.lean SHA-256
`6a2d19c38049dc44f249d14889ce3dfb963595f66b9f751ab596e196ddb2b73d`,
207 matching standard-axiom reports. Testing the minimum of
M w_p + 2 MR over all exteriors, clipped at one, as a local
replacement. Next bound its errors in all separated moments.

15:33 UTC. [LiftLocal](../lean/Thermal/LiftLocal.lean) through
[LiftGauge](../lean/Thermal/LiftGauge.lean) passed. Lₚ depends just on
links with starting points in the box or its positive one-step shifts,
modulo arbitrary signs. It is continuous, gauge invariant and bounded
by one. |Mwₚ − Lₚ| ≤ 2 MR, with Wilson mean ≤ 4 exp(−β k/4).
The product estimate with L in place of M costs 12 m exp(−β k/4).
[local_power](../lean/Thermal/LiftScale.lean) gives m a^r eventually
at fixed k = 12(r+1), uniformly in the volume and with the same
multiplier as above. The function can depend on the torus sides.
It does not bound correlations intrinsic to the links modulo signs.
Remote7 and remote8 failed on a missing argument and a function
product in a rewrite. Attempts/remote10.lean SHA-256
`ffd49789115e79b7ee328b555bbd7d8f65c9cad70b0334f8a278dcb510103e81`,
227 matching reports. Thermal build
`dc2d9a804662c24784b1669b542c24da90074f7c9cac81444441fe4c26086894`.
Next try arbitrary bounded continuous functions of two blocks of
traces, allowing all internal separations down to zero. Switch
all disagreement components meeting the first block at once. Then
bound the exceptional pairs by a union over roots in that block.
Full replay remains due.

15:39 UTC. Pushed 0b2a5142fa. [LiftBlock](../lean/Thermal/LiftBlock.lean)
unites arbitrary numbers of small components meeting a block A.
The union can be larger than a period. For f determined by the
traces on A and g invariant under flips with curl in the union
of the coordinate boxes of radius k−1, both bounded by one,
[LiftBlockCost](../lean/Thermal/LiftBlockCost.lean) estimates
|M(fg)(U) − Mf(V) Mg(U)| by half the sum of the two bounds
B(U), B(V) whenever traces agree on those boxes. Here
B = 4∑_{p∈A} MRₚ is independent of f and g.

With V = U, [conditional_mixing](../lean/Thermal/LiftMixing.lean)
gives E |M(fg) − Mf Mg| ≤ 8 |A| exp(−β k/4) for continuous
tests. Applies to any g made of traces strictly outside those
boxes. Remote adjoint data can also enter g. The absolute value
precedes the average over backgrounds. Attempts/block4.lean
`8382d986d3a3c02563060aa0197cad2ffe6b2bb46cc1ae8cb225148bff10febb`
passed against NewBase.olean (remote10), 18 matching reports.
Block2 failed on rewriting with decidable membership, block3
left an unnecessary tactic. Testing the local infimum and the
equivalent covariance criterion for this larger class.

15:45 UTC. [local_block_cov](../lean/Thermal/LiftBlockCov.lean)
compares Wilson covariances with two local replacements, including
the change of both centering constants. For f,g bounded by one on
A,B with B outside the union of k-boxes around A, the absolute
difference is ≤ (2|A|+|B|) 8 exp(−β k/4). Each replacement is
continuous and invariant under site gauge transformations and
independent link signs. Its links start in the union of boxes or
one step forward. The two enlarged supports can overlap if k is
too large. [block_rate](../lean/Thermal/LiftRate.lean) eventually
bounds the absolute difference multiplied by |c| by a^r exp(−m t)
for every fixed m > 0 and natural d,r, simultaneously for
24(d+r+1) ≤ k ≤ min period, t ≤ a k, |c| (2|A|+|B|) a^d ≤ 1.

Block5 failed on a library name and block8 on the representation
of pointwise function addition. Block9 returned 70 with empty log
and truncated scratch object files. Restored both from their
original builds and checked equality of the copies. Block10 passed,
43 matching reports, SHA-256 of attempts/block10.lean
`3e9fcbdb2ce2c5a45af7ddaebf4fa3c00c28f0cbfefb6dce7f882d60df3868fe`.
Thermal build through LiftRate
`ebd321f961afcdad5cbfd9a45208706b44f04b8083af4cb64a620e6cc445cfb2`.
Full replay due. Current moment input still needs three even
directions. Trying one fixed vertex and an opposite cut bond on
an odd circle, to include odd cubic volumes. Even if successful,
decay of the gauge invariant sign averages remains open.

15:51 UTC. Pushed block estimates at 11e18216be. Odd periods
admit a cut through the vertex at zero and its opposite bond.
There is just one central spatial weight, nonnegative for our
masks. Conditional on the central vertex, the form has one seam,
and reflecting either half uses the same central vertex. This
gives the same extremal argument as for even periods. The least
marked maximizer cannot contain a temporal mark. [OddRing](../lean/Thermal/OddRing.lean)
through MaskMoment and RestrictedRatio passed in attempts/odd4.lean
`ab74cd67b66e8165fc03022ebb635e4c42c8b1947f9b90e94e98e73d1a2a049e`,
100 matching reports. Earlier probe failures concerned guessed
library names, a binder and equality of partially applied maps.
The geometric joint moment now covers all tori with each side
at least two. Testing the separation of the two enlarged link
supports and then the full chain under the weaker hypothesis.

15:56 UTC. [local_reduction](../lean/Thermal/LiftReduction.lean)
separates the actual enlarged supports by k when input blocks
are at distance 3k. The rate applies for t ≤ 3 a k. Odd5 failed
because omega treated the unreduced let-bindings for cyclic distances
as independent numbers. Odd6 passed, 293 matched reports, SHA-256
`5a2c103601350e87891430e7de4879e27d9588b089c8b4db3a8ccc0d4ae10960`.
The other 17 new proofs are the Trim files. Started clean Thermal
replay at 15:53 UTC. [Proof guide](../lean/Thermal/Patches.md).

Cross-checks outside Lean under `$TMP/ym-gap.0FGuxD` follow.
These check parts of the reasoning through different calculations.

- check_cycles.py and cycles2.log. Exact transfer matrix traces on
  two states for lengths 2 to 7, 335916 cycles. Diagonal weights
  (1,2) or (3,1). Start with symmetric matrix (8,3,7) in upper
  triangle order, subtract either zero or the outer square of
  (1,2) or (1,−1) at each edge. The maximum with marks never
  exceeds the unmarked maximum. First trial cycles.log failed the
  input positivity assertion for a different matrix (4,5,6).
- check_components.py and components.log. Direct elimination over
  the binary link-face incidence matrices for periods (4,4,4,4),
  (7,7,7,7) and (8,7,7,8) gives ranks 765, 7200 and 9405.
  All 64 components from pairs of distant single-link flips in
  the two larger boxes are individually curls. On each torus take
  the 01 faces with x₀ fixed and x₁ = 0, varying x₂ and x₃.
  Two such parallel winding sheets, separated by half the first
  period rounded down, together are a curl.
  Neither alone is a curl. This tests the need for a condition
  excluding nontrivial flux on an individual component.
- Check of the sign tail by a second estimate. Given the links
  modulo signs, draw two sign assignments independently. Each
  marginal is Wilson after averaging backgrounds. On a fixed
  connected rooted k-set where all traces are opposite, the two
  losses sum to 2k. Apply Cauchy–Schwarz to the expectation of
  exp(β (D₁+D₂)/4) with D₁,D₂ the set losses. The joint moment
  with u = 1/2 gives at most 4^k. The event thus costs at most
  4^k exp(−β k/2). Grow a k-set within any larger disagreement
  cluster and sum over at most 2^(18k) choices, giving at most
  exp(−β k/4) per root at β ≥ 64. This checks the decay scale
  without requiring independence of the two Wilson marginals.

The limiting issue is visible already for the squared trace.
It is exactly invariant under every link sign by lift_value,
so conditional covariance with any test vanishes. The ordinary
covariance of squared traces is left entirely in the background.
Moment bounds alone provide no decay estimate in the argument.

16:01 UTC. Source pushed at
`9e30c8fed20de73dbeb67b6189b82c8760fca37d`. Lean 4.33.1 completed
the full Thermal replay with exit 0. The exact command from this
pack was `python3 -B lean/Thermal/replay.py --memory 10240 DIR`
with a fresh directory. Logs and sources under
`$TMP/ym-gap.0FGuxD/Final`, driver output in `../Final.run.log`.

- Check.lean SHA-256
  `52e47bb2ddec8c3305884122de70691496b298ac83cc26e1fe33253765983b00`.
- Check.log SHA-256
  `c998f76ec76feff1207aa45ff1c73a17993d503c8ee8102f223050203992df6e`.
- 1615 axiom reports matched. The 72 added files occur once each
  in the assembled input. All 310 names in new-statements.tsv
  matched their reports in Check.log. 289 use propext, Classical.choice
  and Quot.sound, 18 use propext and Quot.sound, 3 use propext alone.
  No errors. The inherited warning prefix matches the verifier's
  pinned digest. Corrected my earlier count of 79 to 77 actual
  warnings plus two hints mentioning the word warning.
- The replay checks the flattened Thermal and ShortSteps proofs
  with selected GapChain and Excitation sources. The bundler omits
  unfinished roadmap proofs from Stage0. Imported Mathlib, fixed
  observable formulation and cubic transfer dependencies were used
  as installed. No separate rebuild of those dependencies, global
  repository suite, provider review or independent research gate.

### Next decision

A test of the remaining dependence is the correlation of wₚ²
and w_q² on parallel faces. As a paper check, putting u = 1/2
in the single-face result gives E exp(β D/2) ≤ 4. The elementary
bound exp(x) ≥ x²/2 for x ≥ 0 gives E D² ≤ 32/β². Since
1 − w² ≤ 2D, Cauchy–Schwarz only gives 128/β² for the absolute
covariance this way. It has no dependence on separation. Sign
switches leave w² unchanged, and the other approach via trimming
needs a small bound on the retained response. None supplies
the needed decay.

The next estimate to seek is a bound on |c Cov(F,G)| for the
explicit replacements in local_reduction, uniform in larger
volumes and exponential in physical time for the reflected tests.
The comparison permits a polynomial cost in the mesh in the
prefactors, within its stated hypotheses. One must also connect
such bounds to the actual smeared tests and infinite-volume states.
An alternative sufficient target is the retained ratio in walk_gap,
50 (walkZ)² ≤ 51 Z on the doubled box along the named cutoffs.
There is no proof here of either estimate. Even the centred scalar
gap remains open. No conclusion about all fields or all groups.

16:06 UTC. Reopened this same checkpoint from 498862ac88. Testing
the remaining sign-invariant terms by conditioning on links outside
a strip of parallel spatial links. [Adjacent columns](../library/gap-blockstep4-astra62.md#adjacent-columns-and-the-remaining-normalization)
and [conditional endpoint density](../library/cmtei-boxgap-astra62.md)
treat worst-case exteriors. Their direct contraction scale for m
adjacent columns involves exp(2mβ).

Let direction 0 be time. Leave links in direction 1 free on a set E
of sites where x in E implies x+e₂ outside E. There can be strong
couplings among these variables along 3. Two replicas given the
exterior can exchange their free links at times up to distance i
from a reference slice. Only temporal faces across this boundary
change the joint action. Bound the cost by their endpoint
differences. The two links at x can be compared through the shared
three-link path on the 12 face at x. Hence the sum of costs for d
different boundaries should be controlled by the summed 12-face
losses in the replicas. Try the joint moment estimate on this sum
after integrating the exterior. The aim is uniform exponential
decay of the absolute conditional covariance for each fixed strip
width, even for squared traces. Dependence through the exterior
would still be present.

16:13 UTC. Use distance from one time on the periodic circle as
the height. Cut i exchanges all free links at heights ≤ i. Write
Dᵢ for β times the increase in the two actions together. Cancelling
the common density of each pair and its exchange leaves a factor
1 − exp(−max(Dᵢ,0)). The other Dⱼ are invariant because one temporal
face crosses at most one cut. The product of the remaining factors
is at most exp(−d exp(−b)) if ∑ max(Dᵢ,0) ≤ d b, by the tangent
bound on exp. The two-point loss satisfies
loss(a,d)+loss(c,b)−loss(a,b)−loss(c,d) ≤ loss(a,c)+loss(b,d).
Each endpoint can be used twice. Compare its two copies by the
common staple on the 12 face at that site. This should give
∑ max(Dᵢ,0) ≤ 4β (sum of all anchor losses in both copies).
Trying b = 32w+16 with |E| ≤ wd. The scale would be uniform in β.

Development attempts/zone0 to zone5 checked the swap integration,
cancellation, normalized conditional law and four-point inequality.
Initial failures included guessed library names, rewriting integrals,
simplification with function products, a Fin bound, a proof of two
conjuncts and a duplicate name. Testing the simultaneous cost now.

16:19 UTC. Through [ribbon_bound](../lean/Thermal/RibbonEnvelope.lean)
the development check zone11 passed with one tactic style warning.
The bound is pointwise in the exterior, with an additional term
4 exp(−d) times the conditional expectation of the anchor score.
Testing its exterior average. Zone6 to zone10 included a sum
over an equivalence, a wrong library name, a rewrite in a dependent
if, two elaboration timeouts on expanded expressions, and an extra
tactic after field_simp. Corrected with explicit comparison terms,
composition and simplification. The proposed decay does not apply to
the covariance of the two conditional means.

16:21 UTC. [ribbon_mixing](../lean/Thermal/RibbonMixing.lean)
checked against the development module. Zone12 failed rewriting
partition, then zone13.lean passed, SHA-256
`b3a9d1c22435579c74e96d9b311b9ff5c4cee2f3d80b6c02d356d61eb146efff`,
63 matching axiom reports. A fresh replay from source with the
odd-period extension is in flight. The development module has the
older canReflect definition. The strip proof uses only the hypothesis
of wilson_joint_moment, without unfolding that condition.

16:24 UTC. [Strip proof guide](../lean/Thermal/Ribbons.md). External
arithmetic check only, not an input to the proofs. Under
`$TMP/ym-gap.0FGuxD`, check_strips.py, strips.log and strips2.log.
For time periods 4 and 5, other periods 2,2,3, take two neighbouring
columns at the same 1 and 2 coordinates, and β = log 2. Allow
the two link values 1 and i. Compute the Wilson weights by multiplying
the four quaternion entries about each affected face. For squared
normalized traces on 12 faces in different columns on opposite
slices, the covariance from four direct sums matched the paired
sum with the product of cancellation factors. Checked the increase
of action by recomputing the full affected action at both exchanged
fields. Tested all 65536 and 1048576 pairs per exterior respectively.
The increase bound held at every pair.

With identity exterior and with the first change to j,k and −i, the
covariances were identical. On these two-state inputs the change
subtracts a constant from the sum of traces. The second change uses
j,j and i at another anchor, giving a different nonzero covariance
at each period. For example at period four the values were
4850196570/367579809761641 and 4151871864/115499378251445.
These finite tests exercise the switching identity on an interacting
strip. They cannot test a continuous Haar integral.

The cost with free links at every time and m sites per time at
period 2d gives w = 2m. A single exchange of the entire set loses
its useful bound when m grows faster than log d. Keeping m small
and eliminating strips repeatedly has another problem. The first
conditional mean can read exterior links at all times, so its
restriction to a second strip need not satisfy ribbonReads. Integrating
out the first strip instead changes the second strip's law. Even
at one column the marginal can have interactions of every temporal
range as in the calculation in [prior](../prior/patches.md#interacting-strips).
The derived mixing estimate cannot simply be multiplied over strips.

16:28 UTC. The verified sources are pushed at
`aeffa8c5a4559d8cd7039c47e3fe198c3436a09b`. Full Thermal replay in
a new directory `$TMP/ym-gap.0FGuxD/Ribbon` with the same Lean
4.33.1 command and scope as at 16:01. Exit 0. The 405 Thermal
sources and the selected dependencies give 45499 lines.

- Check.lean SHA-256
  `0313ada89349ae8b71d6a4d35cd683ddc513f650f956c11d308daf9f8571bb90`.
- Check.log SHA-256
  `a4182f92424355e8c0f37c1de860833f331659a423cf77355283185cedf34d88`.
- 1678 reports checked, zero errors, same 77 inherited warnings.
  The previous replay source and output are exact prefixes.
  check_thermal.py matched all 87 new Lean files and all 373 new
  theorems from 0d22a12ae5 to the bundle and reports. Of those,
  351 use propext, Classical.choice and Quot.sound, 19 omit choice,
  and 3 use propext alone. See scope.log and new-statements.tsv.
  No promotion or independent proof review.

### Next decision after the strip estimate

The needed physical estimate is still [the one above](#next-decision).
In the strip approach, a useful next test would bound the effect
of jointly integrating the exterior, including the conditional
normalizers. For a repeated conditional expectation approach, one
would need an estimate on the dependence of the new functions on
the next strip and on how previously eliminated links reappear in
later averages. Localizing only in time would still leave the
second problem. For a single simultaneous exchange, the proven
rate tends to zero too quickly with the number of free columns.
The proof makes no claim that these difficulties are necessary
for other methods. Neither the retained ratio nor a continuum
spectral gap follows from the estimates obtained here.
