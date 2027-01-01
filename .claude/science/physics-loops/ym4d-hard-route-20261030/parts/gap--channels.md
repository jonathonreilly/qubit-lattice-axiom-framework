lead: OpenAI/GPT-6/configured ym-walls-0101
lease_until: 2027-01-01T23:39Z

## State of attack

The [contract](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
remains open. See the [proof guide](../lean/Thermal/Channels.md)
and [su2_channel_result](../lean/Thermal/ChannelResult.lean).
The proof concerns the supplied SU(2) limit of the scalar action
density. It uses a static comparison on radial time layers of
periodic Wilson cubes. Choose the reference coupling and extraction
once. Write a for the mesh and β for the calibrated inverse squared
coupling at a cutoff. The origin is arbitrary. Each shell consists
of all time layers at one cyclic distance from it.

The immediate open estimate is
[ChannelPoincare](../lean/Thermal/ChannelMotion.lean) at
δ = exp(2 m a) − 1 for some fixed m > 0. At infinitely many
cutoffs it must hold for every sufficiently large box in the
volume sequence, with all origins, radii and shell tests. This
suffices for a scalar gap m and uniqueness of the vacuum.
Alternatively it suffices to bound the variance of every
alternating layer sum below by (m a)² times that of the ordinary
sum. The [thermal wall route](gap--rooms.md) stays open too.

## Obligations

- Lean verified the finite comparisons, conditional transfer and
  upper constraints at the scopes recorded below.
- Open. Prove a volume-independent lower bound at the required
  physical scale. The coefficient 2 exp(−8β |s|) for support s
  deteriorates for growing supports. The optimal uniform
  four-weight constant exp(−24β V³) also vanishes as V grows.
  These facts leave the averaged inequality undecided.
- Open. Construct the joint fields and verify their short-distance
  behaviour and the gap within a common vacuum theory for each
  group in the contract.

## Requests

Independent review requested for the two-layer boundary data,
the Gram condition on simultaneous moves, the terminal coefficient
in the alternating sum, and the quantifiers of the two limits.
No reviewer assigned.

## Work log

2027-01-01 22:47 UTC. Open-ended request. Base a105b2b49b359652a91df2c65e4869c233b65518,
worktree physics-loop/ym-walls-0101. The local remote only accepts
fast-forwards to astra/mass-gap-laptop. No remote main, ai/execution
or pull refs. Used cached rules at 8b11ae2bb95e641494fe75ed83d108ee712fa3a9,
the target files at the base above and the configured session.
Preflight for the build passed. No extra model launched or model
floor tested. Plain git worktree from the local remote default.
Lean 4.33.1 at 819816b2e0a3bf405af45ae5c7af2491d8f5bee6.
Started compiling the assembly of 503 Thermal modules and its
pinned dependencies in `$TMP/ym-jan1.80wksl/build` for development.
SHA-256 27ee0902bc9bb7913bc48f5f5e0f6c0121dcbfa2fb72aabfce95db1d72ed694f.
The model is supplied. No framework axioms or primitives enter,
and no fitted couplings, spectral assumptions or observed mass
will be used as proof inputs.

22:52 UTC. Decision after checking the alternatives. The state
count in [Sparse](../lean/Thermal/Sparse.lean) is essential to
that proof. The [stratified example](../library/gap-seed-audit-fable.md#4-step-3-the-stratified-model-st_q-a-uniform-gap-on-every-box-no-seed-no-gap-of-the-limit)
separates a cube spectral estimate from small thermal weight
in the abstract class. It has hard constraints. The
[third-law converse](https://rstation.ai/problems/yang_mills/papers/4)
also has an extra entropy hypothesis. No inference against
the strictly positive Wilson density. Searched the target,
including library and lean, for entropy, conditional mixing,
alternating projections, odd and even updates, and state counts.
Related [slab method](../library/gap-mini-solve-q-fable.md#3-new-choice-a-line-by-line-check-of-as-route-from-slab-decorrelation-to-the-cube-condition)
uses block resampling and finite speed. Checked cached main paths
for Thermal and room proofs. The [problem statement](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)
sets the goal. No comprehensive priority search or PR inventory.

Try instead the variance of additive functions of concentric
pairs of layers in the actual periodic measure. For a centred
window f take h_i to be its mean given the exterior at radius i.
The Gibbs product should make this a function of just that shell,
and E(h_i h_j) = E(h_j²) for i ≤ j. Compare ordinary and
alternating sums of the same weighted h_i. Proposed sharp
exponential rate log r for the comparison factor
((r−1)/(r+1))². The weights start at 1 and r, then use
(r²−1) r^i, with a final (r−1) r^i. First prove the variance
implication, then try to bound the comparison itself. A
nontrivial continuum limit should force an upper bound of
order mesh squared on admissible factors. No uniform lower
bound yet. Base job 1798843602-29675 in progress.

22:54 UTC. Base compilation passed at 22:53:35. Base.log SHA-256
afa6b3fad21593b37e348ada20c61b3a3e491c1ea7fcacf471f396248120ca5f,
2008 reports accepted after replacing Base.lean locations by
Check.lean. The verifier rejected new files outside the order and
one incorrect import prefix before this check. The wrapper returned
a partial olean. Copied the completed artifact from the queue,
SHA-256 990675aac5bc9f2dee130ceb7f6b23a90e127adcd86f270866aa9f1212ed3fa6.
Trial a could not locate the module. Using --setup with the
explicit artifact path. ChannelForm and ChannelTrain in progress.
The proposed identity is that for the ordinary and alternating
sums P,Q through shell n+1, (r+1)² E Q² − (r−1)² E P² is
4r E(h₀²−h₁²). The terminal weight gives a negative term involving
only E h_{n+2}². This should retain the full log r rate.

22:56 UTC. Trials b and c. The first failed on a division by
the inner product and rewriting the wrong power. Trial c
verified channel_schwarz, channel_train and channel_stop. It
failed on typeclass synthesis for the product of all layers.
Now working on the conditional means with the joint Haar
coordinates in Stage3. The power inequality is

    (r−1)² r^(2n+2) E h_{n+2}² ≤ r E h₀².

It assumes the variance comparison only on sums with one
function per shell. No conditional comparison on arbitrary
fixed boundary links is required.

23:00 UTC. Trial d resolved typeclass searches with a larger
synthesis size and found a function-composition mismatch under
the product integral. Trial e verified the Haar fill identities
and failed on an extra tactic. Trials f and g needed an explicit
test for membership, reassociation of a product and a real
scalar in the projection inequality. Trial h passed through
channel_radius_pos with 29 reports. The Gibbs calculation uses
the four products obtained by inserting independent interiors
y,w into two backgrounds that agree on the exact shell. Every
factor sees two adjacent time layers, so either the factor is
unchanged or the two factors exchange. This proves the conditional
support without assuming a Markov property for smeared fields.
Trial i specializes the variance hypothesis to actual radial
distances and adds the covariance bound. Testing the window
interface next.

23:04 UTC. Trial i failed on beta reduction of a window mark
and on expanding the wrong product square. Its proof source
uses radial distances only. An additive test has one continuous
centred summand on each pair of layers at a prescribed distance
from the origin, with the singleton cases at the centre and
antipode. Each step adds the new summand to P and subtracts the
old Q from it. Trial j includes the finite windows and passage
to an infinite-volume subsequence. Need to prove the variance
floor on that sequence. An additional test is whether an update
of one parity at a time can contract all these sums. Any such
move changes P and Q by the same amount in absolute value.

23:06 UTC. Lean verified channel_cov. It bounds the covariance of
a bounded window in radius ≤ a with any bounded test at radius
≥ a+n+2 by KM exp(−mn)/(exp(m)−1) under Radial with r = exp(m).
This is a statement about actual periodic Wilson cubes. K,M
are the sup norm bounds. The cost is independent of the volume.
Trial j job 1798844550-36119 failed after this proof in the
short-distance prefactor in channel_shift. Its assembled prefix
agrees byte for byte through ChannelDecay with replay.build()
on the first 11 modules. The verifier accepted 2043 reports on
this prefix, 35 new. Source and combined Prefix.log SHA-256

    073d11385cf1e3448102d35d683eb9b6fc1ddf544804d8a2ba6c3ba3600e8813
    2063e5f2d2fcc596776a9bf75c0ea36d6c6c040b8a871aaaaba8afa861c4099d

The log combines Base with locations relabelled as above and
the first 35 lines of j.log. Full logs in the build directory.
Trial k in progress with a specified comparison term and
the infinite-volume and continuum arguments. No independent
check or one-piece replay yet.

23:11 UTC. Pushed the finite result in 2d3aefe629. Trial k
failed on rewriting a Pi multiplication under the integral.
Explicit integrability types fixed it. Trial l (1798844959-38448)
passed with 2059 reports across the two parts (51 new), including
su2_channel_conclusion, channel_dynamics and channel_dichotomy.
Combined source and log hashes in that order

    13caa473d50d88a35fae295d784d6ea37f66cacb335fce4c80a059b31c9f7718
    7b3b5efb89bb9dd70d4f6e3006ec89f3a27d76153b845ec3ed6f4e0958f749e6

The gap implication still requires a comparison at scale mesh².
For the rich extraction, some D > 0 forces a witness against
D² mesh² at every sufficiently fine cutoff on arbitrarily large
boxes. A single P works for all stationary moves on one radial
parity at the witness origin, with half the mean squared change
less than 2 D² mesh² times the variance. Even a configuration
dependent choice of parity is allowed. The converse reasoning
would need small D, not supplied by the upper bound.

Next try a lower bound via contraction of one shell onto the
next, and prove as much of the contraction as possible in the
actual density. Elementary lower comparison should cost the
area of a time slice in the exponent. Need a method that
controls the mode carried across the boundary.

23:17 UTC. Pushed 68ef21482e. Trial m needed the finite measure
instance. Trial n (1798845192-39781) checked the two inequalities
yielding channel_step_floor. If the L² contraction from one
shell to the next is at most q, then the alternating second
moment is at least ((1−q)/(1+q))² times the ordinary one.
The proof keeps two shell predictions, adding their squared
norms to the costs with opposite signs. This gives the
exponential rate −log q without a loss in the rate.

Trials o and p failed on rewriting under integrals and function
subtraction. p checked the count of the two time interfaces
and the individual temporal weight bound. Trial q now includes
the pointwise density estimate. Test the exact exponent by
choosing opposite central signs on all the spatial links in
two copies with unit temporal gauge. A spatial weight cancels
in the comparison and the two temporal faces per spatial edge
can attain both extremes at once.

23:21 UTC. q failed on the name of an exponential identity.
r and s failed on simplification in the extremisers. Trial t,
job 1798845622-42053, passed the three-part development check
with 2088 reports, 80 new. Combined source and report hashes

    f71f76f79901c26cf01cf469b320555d1254c52a1047cff2032d1b8ca08fb3cc
    e1afa82ccbc460472d62fad16f232a8664c8e0f883ef71e07bea65130ebda82b

channel_cube_floor proves ChannelFloor β V (c/(2−c)) on
every periodic cube with β > 0 and V ≥ 2 for c = exp(−24βV³).
channel_ratio_iff proves sharpness of c for the uniform
four-weight comparison itself. This leaves the optimal variance
floor open. Constant spatial links ±1 on two copies, all
temporal links 1, attain that four-weight ratio when the
central layer trades places. This checks the coefficient by
a different calculation. No independent provider check and
no rule 14 verdict or adverse use. One-piece replay pending.

Next test an averaged comparison. For a family of moves on an
outer shell, consider the Gram matrix of the likelihood changes
of the conditional interior law. Can a bound on this matrix
together with a Poincaré inequality on the shell alone give a
volume-independent bound? Need to charge predictions against
their residuals and avoid the number of moves in the cost.

23:26 UTC. Pushed 7c35826593. Let p_z be the conditional
density of the interior at boundary z, relative to the original
Haar fill. With s_u = (p_u − p_z)/√p_z the difference of two
predictions is the inner product of s_u with the residual
√p_z(f − E_z f). A Gram bound by I for a weighted family of
scores allows all corresponding squared differences to be paid
out of the same variance, regardless of family size. The
integrated variance is exactly E f² − E (E_z f)². Thus a
Poincaré constant exp(2 m mesh) − 1 for these changes suffices.

Trial u failed on a redex, v on the growth hypothesis 1 < L,
w at the denominator rewrite in the single-change estimate.
w checked channel_motion_gap. x splits the uniform ratio
proof at the two temporal cuts so the same calculation can
also handle changes in a single spatial column. A uniform
lower bound for all shells on the physical scale remains open.

23:29 UTC. x passed with one unused simplifier argument,
removed before y. Job 1798846052-44267 passed with 2118
reports, 110 new. Combined source and log SHA-256

    e4b5171bf2f934523012c986bc41aadd13bf081f71c16ed4e7ff880bba212f77
    92fb1c5cd5715da72529406639082cafca13b7e8f1401aca3b68f6d33d78c750

su2_channel_result gives the averaged sufficient condition and
the existence of a centred, positive-variance test on a single
outer shell with small cost for all simultaneous changes obeying
the Gram bound. The sufficient inequality still needs a fixed
positive m on the extraction. For one column of spatial links
with temporal gauges unchanged, channel_column_bound proves an
exp(−8β) bound independent of V. Next extend it to windows of
spatial links and the temporal gauges whose incident links lie
in the window, at fixed β. Also determine which boundary data
any finite-cost test must actually read.

23:32 UTC. z checked the comparison allowing up to |s|
changed spatial labels on each of the two cuts. At a cut
the relevant edge field is either the raw outer spatial slice
or its rotation by the outer temporal links, according to
orientation. Trial aa (1798846256-45229) passed with 2122
reports, 114 new. Combined source and report hashes

    192aee65dc640c73a6537af7d45357d157ad4bfb9f265a27323380bdc3a9f85a
    4add2cd975befac364ed918ce5a58ed5f2376da19647a32c030282c7e097f6d4

channel_border_read forces finite-cost tests to factor through
these boundary data. channel_local_poincare gives a positive
bound 2 exp(−8β |s|) independent of volume on tests reading
the spatial labels s and the temporal links with all incident
spatial edges in s. It is uniform in the number of time slices
read. No claim of uniformity in β or |s|. For a witness at δ,
channel_extent forces 2 exp(−8β |s|) < δ for every such support.
The local inequality alone allows collective low modes. Started
the entire Thermal replay, including the pinned earlier chain.

23:36 UTC. Pushed 0f0ce704cc15180c11904cf4a28c80c1b4f29354.
In the guide, checked the balance independently by expanding
in orthogonal differences. Lean uses induction on the sums.
The two-state example checks the constants by direct algebra.
Both are hand checks, outside the formal dependencies. The
guide's 60 local file links resolve. Source inventory has 551
Thermal modules, including 48 Channel modules.

Next decision. For a large shell take changes in disjoint
spatial blocks. The off-diagonal Gram entries are conditional
covariances of the corresponding likelihood ratios. The row
sum test in ChannelRows is sufficient for adding their costs.
One must both bound these covariances and show that enough
such changes detect the variance of a collective shell test.
Disjoint plaquette support alone gives no factorisation of
the conditional integral. I do not have either estimate at
the required scale. The finite calculation places no lower
bound on a physical mass.

23:39 UTC. Full Thermal replay of 0f0ce704cc, job
1798846312-45594, Lean 4.33.1, exit 0 at 23:38:23. From
lean/Thermal with TMP set to the machine's short temp root

    python3 -B replay.py --memory 10240 "$TMP/ym-jan1.80wksl/Full"

Full source and log in that directory, Check.lean and Check.log.
SHA-256 in that order

    192aee65dc640c73a6537af7d45357d157ad4bfb9f265a27323380bdc3a9f85a
    4add2cd975befac364ed918ce5a58ed5f2376da19647a32c030282c7e097f6d4

Verified 2122 reports, all 114 new theorems present exactly once.
Only propext, Classical.choice and Quot.sound. No sorryAx. The
entire log equals the combined development output byte for byte,
including all 79 inherited warnings. Each new proof file matches
its git blob and its body appears once in the assembled suffix.
The full replay compiled the entire pinned assembly without
loading the development Base or Trial artifacts. The worker used
the installed Mathlib, Formulation.FixedObservableContinuum and
YangMills.Construction.TransferOperators.FactsOfTheOperatorsOfACubicTorus.
No fresh compilation of those imports, standalone Lake builds,
unrelated monorepo suite, cross-provider review or hosted PR.
No computational estimates enter the argument. Delivery is to
the local research remote. The positive physical gap remains open.
