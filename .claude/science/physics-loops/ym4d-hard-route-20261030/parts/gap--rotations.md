lead: OpenAI/GPT-6/configured ym-shell-0102
lease_until: 2027-01-02T01:25Z

## State of attack

The [Clay contract](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
is open. Target the [shell comparison](../lean/Thermal/ChannelMotion.lean)
for periodic SU(2) Wilson cubes at δ = exp(2ma) − 1, m fixed and
positive, a the mesh. [ChannelRate](../lean/Thermal/ChannelRate.lean)
needs all large volumes at infinitely many cutoffs on one extraction.
This would give decay for the supplied scalar sector. Joint fields,
short distances and the common theory for each group remain separate.

## Current result

[The proof guide](../lean/Thermal/Rotations.md) gives the two
classes of loop sums with a verified one-step rate. The
[block criterion](../lean/Thermal/ShellLimit.lean) needs only one
block length per cutoff. [Failure at a proposed mass](../lean/Thermal/ShellPersistence.lean)
forces a run at every length with slow predictions occupying
an arbitrarily high prescribed fraction. All statements use
the same supplied SU(2) scalar extraction.

## Obligations
- gap: Show ShellBlock at some m > 0 for all sufficiently large
  volumes at infinitely many cutoffs. The length may depend on
  the cutoff and must work for every time origin and starting shell.
- gap: Control the contributions of large supports and high degrees.

## Requests

Independent review pending. This is an internal attempt. No change to
the strong or weak endpoints.

## Work log

2027-01-02 00:33 UTC. Open-ended run on physics-loop/ym-shell-0102
from ca98a706d7b79a2c08af1b6e0df7aed2d1187351, the remote default.
The local research remote accepts forward pushes to astra/mass-gap-laptop
only. No hosted PRs, main or ai/execution there. Cached main is
8b11ae2bb95e641494fe75ed83d108ee712fa3a9. Used the rules and sources at
the research base. Preflight passed for the Lean queue. No other model
launched or model floor checked. Started a development build of the
551 Thermal modules and pinned earlier sources under
`$TMP/ym4-gap.ktpO7x/build`. Source SHA-256
192aee65dc640c73a6537af7d45357d157ad4bfb9f265a27323380bdc3a9f85a.
Wilson law and extraction as supplied. No framework premise from
Lattice, Qubit, Admissibility, Record, the scale reference, kinetic
isotropy or the realized state. No mass input, empirical fit or
additional primitive.

00:39 UTC. [ChannelSupport](../lean/Thermal/ChannelSupport.lean) gives
2 exp(−8β n) with n spatial labels. The Gram entries at disjoint
changes still involve the common interior law. The
[earlier pair estimate](../library/cmtei-boxgap-astra62.md) uses marks
sharing no face and a private term. The
[projection route](../library/gap-solve-fresh-astra62.md) asks for
a separate relaxation bound. Neither assumption will enter this test.
Searched the target including the account index, FINISH and library
for shell variance, likelihood, disjoint scores, detectability,
low degree, multiaffine, Remez and support estimates. The CA-III
index at 108223 concerns decay *from* a gap. No priority claim.
The [problem statement](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)
sets the goal. External search on periodic gaps and Poincaré bounds
supplied no proof input.

Try to bound the full oscillation of a sum of functions on at most d
links each, affine in each matrix, with n links in the union. Seek a
cost polynomial in n and β at fixed d, including overlapping terms.
Use small rotations about the same background. Extrapolate a single
link by doubling and the whole sum by taking differences that lower
the degree. The first test is an affine trace plus a constant on a
single link, including a change to the antipode. A linear interpolation
error for near-identity rotations would miss the quadratic loss there.
If degree reduction fails, keep the explicit mixed differences as an
error. Then test the cost at the calibrated mesh and seek an estimate
for unrestricted predictions. No global lower bound yet.

00:44 UTC. Base job 1798849995-60815 completed at 00:41:12.
Lean 4.33.1. All 2122 baseline reports accepted after changing
Base.lean locations to Check.lean. Base.olean from the queue output,
SHA-256 0e15ac3e610424a32ddbda008bf61000a25c8f9bcdfad3bb244530f5b8c0e606.
Trial a used the wrong option format for the wrapper. Trial b
rewrote the wrong power in the doubling argument. Trial c, job
1798850596-64789, passed 2135 reports including 13 new ones.
Combined source and log (same relabelling) hashes
41e117d951bc025dd990409b59048398f460ba48915635258b24c131ea1e87de
and 6a4c9b45b79b5ac57ace1ef1704c1ec3b33863ed514320a30e91333c09e7da22.
Development uses --setup to read the same job's Base.olean and
replay.build with the new names appended in memory. The final
check will use the committed order in a single assembly.

For a change from identity to the negative central element the
trace drops by two. The midpoint at the trace-zero side turn gives
the factor two for this deviation from the average. The doubling
bound 4 is consistent with 1−cos(2t) = 2(1−cos t)(1+cos t).
The cost to extrapolate from changes of at most d entries with
4^p(1−halfTrace u) ≤ 2 is (1+18 n 4^p)^d in amplitude. Next
use a bound on the change in action at a crossing. No need to sum
the off-diagonal Gram entries if this estimate succeeds.

00:46 UTC. Trial d failed on division by a variable power.
Trial e verified the cut comparison after changing to inverse
multiplication, then needed function extensionality for the
identity field. Trial f failed at beta reduction and association
in the variance bound. Trial g (1798850737-65508) passed, with
2144 axiom reports including 22 new ones. Combined source and
log SHA-256 in that order

    1dcac9700f74c0f4e5d87837a64b6d3767656aa50a369a44a5540ad523c8b203
    6dc71ed446ddb98977e20f7abcf37670e77ea48bb91031d6210f17405b348e9a

[rotate_poincare](../lean/Thermal/RotatePoincare.lean) holds
at every β ≥ 0 and V ≥ 2. For a centred RotateTest n d with
a majorant H, choose any p with 2^p ≥ 24 β d. Then

    E H ≥ 2 E g² / [exp(1) (1 + 18 n 4^p)^(2d)].

Here n counts spatial links including their times. Only the d
changed links enter the action cost. Holding the temporal gauges
fixed must suffice to reach each value of g from each background.
The bound still decays with n. Next verify the test for sums of
loop traces, then compare it with the physical rate. Full replay
and independent review pending.

00:50 UTC. Pushed the comparison at 14d35d6ebf. For a forward
factor, cycle the trace so the varying factor comes first. For
an inverse factor, invert the whole word before cycling. Trials
h and i exposed association and list-cardinality elaboration
errors. Trial j (1798850999-66818) passed 2149 axiom reports.
Combined source and log SHA-256

    e287514c2901342ba207980c85a633fd729d7886dd18d6b700f76d4dfcc2467d
    2b9b730e3674ddef5f7a5614fc55474ef659b62b9600e34de861a2773e2deae2

[rotate_loops](../lean/Thermal/RotateSums.lean) verifies RotateTest
for any continuous real g represented by a constant plus a weighted sum
of half-traces of oriented spatial words, each of length at most d
with distinct link indices within each word. At most n indices in
the union. A trace of the square of one link has a second harmonic,
so the distinctness assumption matters. A majorant and centring
are still needed for the inequality. Next seek the bound at physical
rate for (1+n)^(4d) ≤ 1/a, then a consequence for actual predictions.

00:53 UTC. Loop application at b190364cae. Trial k needed an
explicit cast after pulling a limit back to the cutoff subsequence.
Trial m needed the base of mul_pow, the sign of k and an elementary
square inequality. Trial n passed Lean, but comparing n's assembly
after adding RotateError failed the source and order guards.
Trial o (1798851178-67824) includes RotateError and passes all
2155 reports. Combined source and log SHA-256

    e80ca93baa17fa3b7a5f3da7df51ffb56b8925be4b4d05c2ca42fbe011641a35
    9e04670dab88df371f05a17f5cbf1439a0110ba8e1ee4a90ef3af45b4fa071a8

[rotate_rate](../lean/Thermal/RotateRate.lean) uses the fixed
observable witnesses, including calibration. Take K = cutoff index.
Then β ≤ (0.38 log L) K eventually. Choose 2^p between 24βd and
2(1+24βd). Squaring the required comparison spends a factor
(1+n)^(4d) a ≤ 1. The remaining constant times K^(8d) a tends
to zero. For every fixed d and m > 0 this gives 32 δ rotateCost ≤ 1
eventually, with the same p across volumes and all n in range.
[rotate_error_point](../lean/Thermal/RotateError.lean) tolerates a
uniform error in the approximate representation. Next use this for
conditional predictions, where the denominator depends on the shell.

00:54 UTC. Trial p (1798851228-68097) accepted all 2157 reports.
Combined source and log SHA-256

    a0c4702914285d9dec2d737e3a3f9a209ff795c23e0409e5049eca3fb953af3b
    e8c54490d7156ef7179483d3d114cc3d6a89b51cdb2756878b1e8934006269c6

[rotate_compare](../lean/Thermal/RotateCompare.lean) gives
32 δ E g² ≤ E H + 16 ε whenever T passes RotateTest, |g−T|² ≤ ε
everywhere and the rate budget holds. Only g needs a majorant.
Thus any failure at δ has a pointwise squared approximation error
above δ E g² somewhere, for every such T. This does not give an
integrated lower bound on the approximation error.

00:59 UTC. Starting at 643add2add, try to replace uniform error
by mean square error. For a spatial approximation T pair the
translated T(xz) against g(z) in the original Wilson law. If the
result as a function of x has bounded degree and zero spatial Haar
mean, extrapolate this single correlation. The small rotations
used in this step are fixed in advance. Changing variables then
only needs a density ratio at fixed x. For the full action, bound
each spatial orientation by four sums of a link cost over a layer.
Reindex the two shifted sums by axis translations. Include the
temporal costs from each of the consecutive layers. This gives
14 times the link cost in total. At 24βd ≤ 2^p the exponential
loss is at most exp(84/24) ≤ exp(4).

00:59 UTC. Trial q left an inverse-product identity. Trial r reduced
the cyclic permutation too far and selected a different sum lemma.
Trial s passed with unused simp arguments. Trial t passed Lean but
the checker rejected shortened printing of Classical.choice.
Localized the namespace and ordered the reports. Trial u
(1798851513-69721) passes all 2171 reports, including
[rotate_transport](../lean/Thermal/RotateDensity.lean).
Combined source and log SHA-256

    a3d504b34728f3b1399a6f929675d7afa68600ff57a33e5ac5efca4f5fa27f36
    8bcd24c993279aa70b688c1089a88bb666e910a789fedae904bdcc89e7509db1

Cache the tested Trial.olean for the next development builds.

01:03 UTC. Trial v needed the integrand written in the form used
by integral_add. Trial w verified the mean square comparison.
Trial x failed to infer right invariance on product Haar. Apply
the averaging argument to inverse rotations and use left invariance.
Trial y needed sum_empty in the constant case. Trial z
(1798851763-71009) passes all 2180 reports with u as prefix.
Combined source and log SHA-256

    54e6ff9e7ed0682aa28dfa076694abdb2bf9075d38b0765cc60c5d4ed4162af3
    0622267328e6398b3b084cccbd720271073a2a8dc70eb44e9cfa890381bb6153

[rotate_loop_probe](../lean/Thermal/RotateLoopProbe.lean) verifies
the correlation conditions for oriented loop sums.
[rotate_separation](../lean/Thermal/RotateSeparation.lean) now gives
a lower bound on the actual Wilson mean squared residual. If
E H < δ E g², E g² > 0 and the rate budget holds, then for every
such T, with B = (1+18n4^p)^d,

    E (g−T)² > E g² / (48 exp(4) B²).

Cauchy–Schwarz controls each translated pairing. Only the single
scalar pairing must have bounded degree and support. The integral
over inverse spatial rotations vanishes by centring g, since the
Haar average of T is independent of the background. This avoids
choosing rotations that depend on that background. Next extract
the actual predictions forced by failure of a scalar gap.

01:05 UTC. Mean square comparison at 6dd7945af0. Trial aa failed
on the negated let inside ChannelStepBound. Used lt_of_not_ge.
Trial ab verified the comparison with an arbitrary multiplier.
Trial ac (1798851883-71802) passes 2185 reports, 63 new, with
[su2_rotate_result](../lean/Thermal/RotateLimit.lean). Combined
source and log SHA-256

    532f9f7107e977403628b84bd14b71c1c6c5b9be7c0c19f1dcfa549601725542
    9b33766292187bad3e6957d047051bfaff697af50dfa6126800539fa59c4fd2d

On the supplied rich extraction, at any positive m where the scalar
conclusion fails, take any fixed d and R > 0. Eventually in cutoff,
on arbitrarily large cubes, there is a centred shell variable G
with next-shell prediction g and conditional variance H, such that

    E H < δ E g²,   E (g−T)² > R δ E g²

simultaneously for every RotateProbe T in the support range.
The first strict inequality forces positive variance. For the
second, use the estimate at comparison mass (1+4 exp(4) R)m.
Some positive m has this obstruction by the excitation ceiling.
This last existence statement is compatible with a positive gap.
The index at which the bound holds can depend on d, R and m.
The obstruction by itself gives no evidence of failure for small m.

01:10 UTC. Extraction comparison at 9c381ab2c1. Tested whether a
small set of links can replace the entire support. The answer is
yes for linear combinations of distinct-link traces with an exact
weighted cover. At each word let the weights on its marked links
sum to one and let the total absolute weight be at most n. Then
the weighted sum of differences under a single central flip equals
twice the nonconstant part. The factor at a backwards traversal
also changes sign. Apply one-link extrapolation after pairing
against a centred function. [RotateProbe](../lean/Thermal/RotateProbe.lean)
now accepts either the original degree and support conditions or
this balance identity with the single-link affine condition, at d = 1.

Trial ad failed to parse a sum inequality, ae simplified an unchanged
branch and af found two different decidable membership instances.
Specialized the cover to the Wilson indices. Trial ag passed, ah
simplified singleton membership too early, and ai passed the
examples and projection step. Trial aj (1798852200-73401) passed
all 2195 reports, 73 new. Combined source and log SHA-256

    79810a594c2b6ca2cedb9352df20dc4c8b41abe5025569635699a88c8962c9e4
    e7ad47481de62857810b62f3f157fd22c104b73bdb9f637c7d9c412ad6a6c395

[rotate_contract](../lean/Thermal/RotateContract.lean) proves
the one-step contraction on centred inputs satisfying the tested
conditions. For a common link, n = 1 regardless of total support.
For equal length l, n*l may cover the whole support. The admissible
range is (1+n)^4 a ≤ 1 in both cases. No closure under conditional
expectation used or obtained. Full replay started at 01:10 UTC.

01:16 UTC. The weighted cover and one-step contraction are at
08cb849a537b5179cb3a286bfe00448ac4911803. A direct dependency scan
found RotateFlip also uses RotateWord and RotateHaar. Added both
imports before that push. Fixed an escaping error in the scan.
The 582-module assembly remained byte-identical because replay
checks and then strips the module headers.

Iteration is the next issue. One fast initial step can discard
a component without controlling how the remaining component
decays. Try a criterion allowing a whole block of N steps at a
time. N may depend on cutoff. For centred input supported inside
radius a, first predict on shell a, then predict successively on
the next shell. Each projection preserves the pairing with all
later observations. If every length-N run has final squared norm
at most exp(−2tN) times the initial one, repeat it in blocks and
pay exp(tN) only once in covariance. This should suffice for
the scalar conclusion at t = m times mesh. A violating block
would have fewer than N/q steps contracting at rate qt, for any
chosen positive integer q. Try to force the rotation estimates
on every other step of the same run. The full replay through
RotateContract is still running. The block extension is separate
work in progress.

01:18 UTC. Full replay through RotateContract (1798852226-73575)
passed at 01:16:45 with the exact aj hashes and 2195 reports.
Trial ak passed the recursive prediction construction. Trial al
caught a leftover radial hypothesis in the transfer to windows and
untyped existential binders in the new statements. Trial am
(1798852693-76130) passed with 2211 reports. Source and combined
log SHA-256

    edc0f42e16160c3151a212635aad24faa1aecd0db7d6b4fe2336c5b291b111ac
    e8533a1df66b23479e3554cd35f13baa6c36fed1f285c875820af2142b0bb455

[shell_gap](../lean/Thermal/ShellLimit.lean) accepts one successful
block length per cutoff, possibly divergent, uniform over starts and
all sufficiently large volumes at that cutoff. No restriction on the
initial centred shell observable. The cost exp(tN) affects only the
covariance prefactor. [su2_shell_result](../lean/Thermal/ShellPersistence.lean)
gives the alternative on one supplied extraction. For each proposed
mass m > 0, failure forces, for any fixed positive integer q and
degree parameter d, at every sufficiently late cutoff and every
positive N, arbitrarily large volumes with a run of N steps retaining
more than exp(−2maN) of the initial second moment. Fewer than N/q
steps contract at rate qm. All remaining steps have small noise
and satisfy both rotation separation bounds at that rate.
Each run uses a single sequence of predictions. The result allows
different runs at different N. Full replay of the enlarged assembly
started at 01:18 UTC.

01:21 UTC. Block argument pushed at 475aae9dce. As a separate
derivation for the weighted case, symmetric rotations with
half-trace s = 1−2/4^p multiply the part using the chosen link by s.
Summing the differences gives (1−s) times the original nonconstant
part. The proof guide includes this calculation and a separate
inclusion-exclusion check on the degree dependence. A local exact
unit quaternion script (`$TMP/ym4-gap.ktpO7x/check_cover.py`, log
`check_cover.log`) checked the symmetric identity on 256 rational
inputs, with inverses, overlapping words and signed weights. A
double traversal is invariant under the central flip and can
still vary. Pairwise disjoint words require total absolute weight
at least their number. The resulting bound can degenerate as the
volume grows. This is a limitation of this estimate. It gives no
counterexample to the gap.

01:25 UTC. Final replay 1798852717-76292 exited 0. Lean 4.33.1,
589 Thermal modules plus the pinned prefix, all 2211 axiom reports
accepted. Reproduce from lean/Thermal in the Lean environment with

    python3 -B replay.py --memory 10240 /path/to/new-directory

The exact files for this run are `$TMP/ym4-gap.ktpO7x/Final/Check.lean`
and `Check.log` with SHA-256 in that order

    edc0f42e16160c3151a212635aad24faa1aecd0db7d6b4fe2336c5b291b111ac
    e8533a1df66b23479e3554cd35f13baa6c36fed1f285c875820af2142b0bb455

The assembly is identical to the one built from the committed
order at 214324f936. The original source through ChannelExtent
is an exact prefix. The log has the original 79 warnings, then
89 new reports with only propext, Classical.choice and Quot.sound.
Confirmed the old log is a prefix after relabelling the checked
source file, and that the set of new reports is exact. No new
warnings. The independent calculations are described in the
guide. No independent provider review, standalone module builds,
unrelated monorepo tests or hosted PR.

The next decision is how to control collective predictions over a
block. For example, with q = 4 it suffices to force at least N/4
steps at the faster rate for every run at one successful length,
by shell_sparse. This would require a uniform estimate that
survives the volume limit. No such estimate for unrestricted
inputs was found. The existence of persistent runs at some m
rules out using this argument to get every rate on the rich
extraction. The scalar gap and the full contract remain open.
