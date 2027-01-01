lead: OpenAI/GPT-6/configured ym-band-0101
lease_until: 2027-01-01T21:56Z

## State of attack

The [full problem](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
is open. [Proof guide](../lean/Thermal/Rooms.md) and
[su2_room_conclusion](../lean/Thermal/RoomConclusion.lean).
The SU(2) result uses the fixed scalar observable and one fixed
extraction. On the n by (2n)³ Wilson torus with n even, compare
the law of two distant bands of original wall links with the
product of the marginal laws. The walls are boundaries of spatial
blocks of side k+1. A single bounded test of these data recovers
the large-volume decay rate of the thermal pressure, including when
the rate is zero. Fix k and the band proportion, take the volume
limit at each sufficiently late cutoff, then vary the cutoff.

The bounded-size alternative is to find one physical T > 0 and
b < 1/200 for which the difference V of the two expectations is
at most b for admissible choices at infinitely many cutoffs.
See [the exact constraints](../lean/Thermal/RoomPhysical.lean).
This would give the scalar gap log(2)/T. The proved lower bound
exp(−DT)/200 at each fixed T permits such a b. For any prescribed
fraction of spatial columns and any prescribed positive physical
thickness there are admissible panels that small with positive
signal. The test changes with the box. The uniform upper
estimate V ≤ b remains open.

## Obligations

- Lean verified the exchange, support, pressure comparisons and rate identity. See the work log for the scope of each build.
- Open. Control V on the calibrated Wilson law in the regime above, or establish a strictly positive physical limsup of the wall exponent.
- Open. Establish the joint fields, short distances and spectrum on a common vacuum theory for each group in the contract.

## Requests

Independent review requested. Check the corner rule for an
entering link along a short last block, the conditional centering
in the two-copy cancellation, the identification with the original
wall links and the order of the two limits. No reviewer assigned.

## Work log

2027-01-01, 21:06 UTC. Source 946631dd01344f3fd10862d73bb79e485eb11705.
Open-ended, one shared target checkpoint here. Separate worktree
physics-loop/ym-band-0101. The local remote takes fast-forwards only
to astra/mass-gap-laptop. It serves neither main nor ai/execution
nor pull refs. Cached main 8b11ae2bb95e641494fe75ed83d108ee712fa3a9.
No framework axiom or primitive used. Supplied model and inputs as
in Thermal. No fitted parameter, mass gap, clustering assumption or
external theorem used to pay for the exchanges.

Searched the target for sparse pins, tree gauge, swapping, Hellinger
and conditional mixing and cached main filenames for related work.
[Replica exchange](../library/gap-conv-in-law-astra.md) and
[finite groups](https://arxiv.org/abs/2202.10375) for context,
[prior strip proof](../lean/Thermal/Ribbons.md) for cancellation.
The [Clay statement](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)
sets the target. No priority claim or hosted review inventory.

Preflight passed without launching another model. Lean wrapper
reports 4.33.1 at 819816b2e0a3bf405af45ae5c7af2491d8f5bee6.
Started a fresh development build from Thermal/replay.py in
`$TMP/ym-band.0qBizr/proof`, Base.lean SHA-256
d0e7c96222ab388096d25a700c94beb744fb3693b83e956f9d67298e4d2bea1a.
Next prove the first-success identity for all choices of cuts.
For the alternative spectral argument test k/(k+p) against k² and
p² where p is the independent marginal amplitude at the same mass.
The pointwise product of the difference with this test is k²−kp.
This would connect a bounded test directly to thermal_overlap.

21:12 UTC. Wrote RoomSwap through RoomSwitch in lean/Thermal.
One choice function f selects a cut height in each block. Its weight
is the product of the acceptance factors and the rejection factors
at earlier heights. Summing over all choices should give the product
of the individual success probabilities. When the two copies agree
on the walls, every active link in a plaquette uses the same block
label, so that each chosen jump changes sign and the other jumps
are unchanged. This avoids assuming that block interiors remain
independent after freeing both bulks. The Lean base build is running.
Next bound the sum of positive jumps by the action in each block.

21:17 UTC. Base.lean compiled with the pinned imports. Job
1798837561-39503 returned before the olean copy was complete.
Runs a and c exited 70 with empty logs. The driver now copies and
hashes the 115472280-byte olean from that job before each probe.
The exploratory Names.lean lookup found Fintype.prod_sum and some
guessed names failed. Runs b and d found missing type annotations,
a rewrite loop, a reversed distance, and sum and order goals.
Run e, job 1798838179-50664, passed through room_toll_mean with
59 new reports. Combined source matched replay.build() at SHA-256
b3c49533b1db6dbd6f6cc8b0a71bea0745d265148e9120f24738e8939072369f.
Log runs/e.log 959b247f102fef85fc135526d55819363b2bb1671ad1bba9df10d9f6840de287.
The verifier accepted all 1917 reports with Base locations relabelled
Check.lean. A one-piece replay is pending.

The spatial price is quadratic in the depth. For the squared chordal
loss, t times a link discrepancy is at most (t+1) times the next
discrepancy plus 2t(t+1) times the two face losses. After summation,
translation is injective. At rank k the cost is at most 2k(k+1)
times the local sum of losses. Run f timed out in type inference and
caught a reversal in the second projection. Use the complement of
the cut to exchange the far argument. Swapping both replicas globally
leaves every jump unchanged.

21:20 UTC. Run g timed out reducing the swap of both copies.
Separated symmetry of the summed action change and run h passed
room_two. Job 1798838372-52001, 1925 reports with no new warnings,
assembled source 2a306733f5f5f5cac64f93ef03410da22a7f5ed85a5f3f5154777312c683b007,
runs/h.log 09e5a2c9063a3b1db65504259a6cc492787c5f0ff1b7d0a6ac419ef0a233a874.
For a continuous joint test with values in [0,1], its diagonal
expectation minus its expectation under independent draws is
bounded by the corresponding difference for the two projections
plus 8 times the number of blocks times exp(−d roomRate). This holds
for every β > 0. Next instantiate cubes and transfer a bounded
witness for the thermal sum.

21:22 UTC. Run i needed an explicit application of pin_law.
Run j accepted room_independent, room_overlap_identity, room_thermal
and room_pass. Combined source
09858dbe77b19e3775db08ac183bc28a393eb148e0857467d2a39b7352549952,
runs/j.log b95f999dca54ee111ef44d2f3a288a9814fd9da3ee777bf31181635321030fc1.
1934 axiom reports checked. For the specific test k/(k+p) of the two
slices, with p² the product law times the common mass, write B for
its excess over independent draws. Then sqrt(1+s_n)(1−B) ≤ 1.
At 0 < u ≤ 1, B ≤ u/100 gives P_n ≤ log(1+84u/1765).
This requires neither approximation by separated functions nor a
bound on their number. Trying blocks of side k+1 with incomplete
last blocks and free links at sites strictly inside.

21:26 UTC. Run k corrected modular arithmetic at wraparound.
Run l verified the bound through room_cost_small. The partition is
into intervals of side k+1 in each spatial coordinate, allowing short
last intervals. Each block meets at most 4d(k+1)³ sites of a band for
d > 0. Treat all plaquettes at those sites as the patch. The number of
block labels in the upper bound is overcounted by using every spatial
site. Run m needed the explicit value of k in the spectral step.
Run n, job 1798838722-54725, passed su2_room_limit and all 1951 reports.
Source 512cb9bba97c7bf1484b6b277a11f42449d3ace7e95f96e1d3f3ff7be0d779f8,
runs/n.log 3351a7cd0edaab771d17c466b49c64a8f2451e23dbcb74fee752f9c1bf30c85e.

For each fixed block size, the minimum band thickness ceil(16β/rate)
has vanishing physical size. For any k and any thicker band the error
goes to zero uniformly at bounded physical size. For some D > 0, each
T > 0 and each fixed k, all sufficiently late cutoffs have a placement
separated by at least T/8 where the projected bounded statistic has
excess above exp(−DT)/200. An upper estimate strictly below 1/200
at some fixed T for infinitely many cutoffs in allowed boxes would
give a scalar gap of log(2)/T. No estimate like this yet. Next
eliminate all internal axial links from the statistic by transporting
along their lines. The wall links then include axial products.

21:28 UTC. Pushed 9d31ec6994. Gauge argument in progress.
The cylinder and its two marginal amplitudes are separately gauge
invariant. Room means inherit this by the two Haar translations.
Use a site gauge equal to one on each wall, defined backwards
along direction 1 in each interior. Every surviving internal link
in the two bands is then one. Keep the transported links based at
walls. Some contain products of axial links in the interior.
Run o required explicit gauge arguments. Run p passed invariance
and found incorrect rewrites of the recursive definition. Testing
the support count via the two boundary residues and the period end.

21:32 UTC. Run q needed the right pairing of three conjuncts
after simplification. Run r passed room_sparse_survival including
the partial blocks. Job 1798839091-56734. Assembled SHA-256
fbecf6edb94230d79ad01323d5a907b14ff4cd2cd43c0d8d6748f6bb2da8558f,
runs/r.log 0a53a40a245ee3f608d2a322c8e906608af24cd78986c65cb950c5e0e080163e.
1972 reports checked. For each T, δ > 0 and positive integer m,
eventually there are two panels of physical thickness ≤ δ, separated
by ≥ T/8, with at most fraction 1/m of the spatial columns in each
band carrying data. The bounded test still has excess above
exp(−DT)/200 with D independent of all three choices. The number
of time slices grows. No claim of a smaller total array than one
full spatial slice. Next test the need for an absolute upper bound
using the thermal spectrum and the aspect ratio.

21:36 UTC. Pushed 16f3148228. Increasing the time length
with the same cross section can improve a small eigenvalue
bound, but restoring the required aspect costs spatial growth
and no initial small bound is available. Instead compare the
two observables at the same size in both directions.
For K the half cylinder, M its marginal amplitude and Z = ∫K²,
write L for the kernel of its square. Then L ≤ M ⊗ M by
Cauchy–Schwarz. Integrating L² gives at most ⟨M,LM⟩, and
KM ≤ √Z M gives an upper bound by √Z ⟨M,KM⟩ = Z²(1−B).
The left hand side is Z(2n). Runs s and t found proof errors
in the row integral and rewrites. Run u passed room_fold, but
the partition cast and the projection of 1−H needed separate
arguments. Trying to recover the *exact* bare decay exponent
from the transported data at all late cutoffs. No lower bound
on that exponent in physical units yet.

21:37 UTC. After extracting room_back, run v left only a
rewrite at the wrong occurrence of 2. Run w verified the
purity upper comparison. Run x verified the full pressure
comparison. Runs w and x stopped at an inverse lemma name
and a multi-line tactic in a subsequent proof respectively.
With P = log(Z(n)²/Z(2n)), C = roomCost and V = roomValue,

    1 − exp(−P/4) − C ≤ V ≤ 1 − exp(−P) + C.

For t ≥ 0 and p ≥ 0 take n = 2(p+3)(t+1), d = t+1, bands
at the two ends. The design speed ρ = roomRate / (2(p+3))
is positive and independent of β. The error is 64 n³ exp(−ρ n).
The pressure exponent is at most a constant times the mesh
on the extraction. Therefore it is eventually less than ρ
for each fixed k and p. Checking the two limits in this order.

21:39 UTC. Run y needed the argument of the exponential in
room_trace_lower. Run z passed the criterion. Run aa,
job 1798839552-60277, checked su2_room_conclusion and 1999
reports on the combined path. Source SHA-256
48e1e5f4402840ec9d0737a7da678c56827fb67b0955a8739e863501a58e3f90,
runs/aa.log eda185c38d4a70bfceff39c19bea81adf1141983e9bb12e5b3095ba708ce0005.
For each k and p, at every sufficiently late j, the uncorrected
wall statistic is eventually positive in t and its negative log
divided by n converges to the existing thermal exponent at j,
even when the exponent vanishes. A positive physical limsup of
these exponents suffices for the scalar gap. No positive limsup
established. Next run the full replay and check the argument by
finite orbit averaging. A search for calibrated bounds, including
[aspect ratios](https://rstation.ai/problems/yang_mills/papers/4)
and [curvature](https://rstation.ai/problems/yang_mills/papers/11),
provided no estimate I could use for the missing step.

21:42 UTC. Pushed 4efa45fbbe28a2e0a97a6ff36e0fc26b4dffd90e.
Started full replay in $TMP/ym-band.0qBizr/Full. Found the earlier
[box calculation](../lean/Collective/Boxes.md) on checking for
alternatives to the residual estimate. It proposes using only raw
wall links in a different norm with a hand argument based on convexity.
The earlier search for sparse pins missed this reference. I will try
to remove every transported path from the Lean theorem. This changes
the source after launch, so the full run above checks the path version.

For the stronger test resample every link entering an interior from
a wall. The argument for transverse discrepancies still works by
following direction 1 at either endpoint. For a resampled link in
direction 1, go up the wall in direction 2. The opposite rail is now
a transverse discrepancy, already controlled in sum. A second stack
of face bounds should suffice. Expect a quartic spatial price in
place of a quadratic one. This input would remove hidden axial paths
from the observed data. It gives no new joint law estimate by itself.

21:46 UTC. Full replay of 4efa45fbbe at job 1798839610-60912
returned 0. Command from lean/Thermal
`python3 -B replay.py --memory 10240 "$TMP/ym-band.0qBizr/Full"`.
Check.lean SHA-256 equals the aa assembly. Check.log SHA-256
3d833661e8fb587303a84ab120f141258febb02aa97c11aa4efc9f109968f592.
The log matched the combined development reports byte for byte.
1999 reports accepted, 79 inherited warnings. Raw wall version
in development. Run ab queued against the verified baseline.

21:49 UTC. Run ab needed a local proof that a wall link was
fixed at a face corner. Run ac passed the exchange and rate
proofs but failed an extra support check in the omitted-link case.
Run ad passed room_data_raw, room_sparse_survival, room_trace_limit
and su2_room_conclusion. Job 1798840123-64822, 2008 reports.
Source SHA-256 27ee0902bc9bb7913bc48f5f5e0f6c0121dcbfa2fb72aabfce95db1d72ed694f,
runs/ad.log 7165532de60ce68fe5cee78980f6e7c8d862662b5d0028d2ce0ab02b86ffabd8.
Started one-piece replay in $TMP/ym-band.0qBizr/Walls.

Every retained value is an original link between wall vertices.
For f = 2k(k+1) the sum of discrepancies at the far rails is
at most f times the two-copy loss of the patch. The new charge
for axial links is at most 2f(1+f) times this same patch loss.
The earlier price in 4efa45fbbe remains available for transported
links. The raw result here uses the larger price throughout.
The thickness and rate formulas use this changed constant.
An alternative check of cancellation by parity on the finite
group of exchanges is in the [guide](../lean/Thermal/Rooms.md).
It uses the same face geometry but avoids ordered acceptances.

21:53 UTC. Pushed 96ae6c460be234eaa6b68d48c8d2714a0dc3f584
with the stronger proof and the guide. Inventory of the input to
the full replay matched the working assembly byte for byte. It
covers 503 Thermal files. All 150 theorem names in the 45 new
Lean files have reports in the expected list. There are also
inherited declarations in the source without separate reports.

Second hand check of the pressure comparison. Write A = K/√Z,
h = M/√Z and let a_i, f_i be its eigenvalues and orthonormal
eigenfunctions, using the positive self-adjoint transfer. Then
Σ a_i² = 1 and Σ a_i⁴ = exp(−P). For any finite subfamily,
Bessel on each row of A gives h(x)² ≥ Σ a_i² |f_i(x)|²
almost everywhere. By Cauchy–Schwarz the product h(x)h(y)
dominates Σ a_i² |f_i(x) f_i(y)|. Integrate against the
nonnegative kernel A. The result 1−B is at least the sum of
a_i³ over that subfamily, hence at least Σ a_i⁴ in the limit.
Also 1−B ≤ ‖A‖ ≤ (Σ a_i⁴)^(1/4). This check uses spectral
coordinates in place of the folded row integral. The replay
uses the latter and does not rely on this calculation.

Tried a direct common lower density on the walls. One link
enters six faces, each ranging over [0,2] in loss. Holding the
rest fixed gives a density at least exp(−12β) against Haar.
For q recorded links the same argument gives exp(−12β q)
against product Haar, uniformly after averaging over all other
links given the second panel. The marginal has this lower
density too. Removing that common part bounds V by
1−exp(−12β q). Even at q = 1 this bound tends to one, and
the actual panels have growing q. A hand diagnostic only.
Changing partitions repeatedly also gives no contraction
from the exchange error. The earlier box argument leaves the
dependence of the two predictions on the same walls open.

21:55 UTC. Next decision. The common conditional density is
too small, and using the ordered exchanges again needs agreement
on a further wall. The two-sided pressure estimate leaves zero
as a possible exponent. Enlarging time alone has no initial
smallness estimate at the required spatial size. Another choice
of block aspect or a sharper polynomial face charge would give
no reason for the physical rate to be strictly positive.

The most useful missing input is an estimate on the signed
difference of the two wall expectations at one bounded physical
scale on the calibrated sequence. A possible route is to compare
the gauge-invariant joint density on the wall links to the product
law via the action induced after integrating each interior. It
would have to control correlations between different blocks, with
signs, and exploit the SU(2) interaction. I do not have that
estimate. The [earlier approach](../lean/Collective/Boxes.md)
bounds conditional interior transmission and still requires
control on the exterior. The [phase approach](../lean/Collective/Threshold.md)
would require a limiting spectral detection and a signed estimate
for its generating family. The results here supply neither input
for a full local field algebra. I have no argument that any of
these remaining estimates is impossible.

21:56 UTC. Clean replay of 96ae6c460b. Job 1798840176-65124,
Lean 4.33.1, exit 0. Command in lean/Thermal
`python3 -B replay.py --memory 10240 "$TMP/ym-band.0qBizr/Walls"`.
The full Check.lean and Check.log are there. SHA-256 in that order

    27ee0902bc9bb7913bc48f5f5e0f6c0121dcbfa2fb72aabfce95db1d72ed694f
    caed04c6299726537410b285ad18ee48c5f10cc11f7431e4ee36132790ac9a7a

2008 axiom reports checked, including all 150 new theorems.
Only propext, Classical.choice and Quot.sound. No new warnings.
All 79 warnings and every report matched the combined development
log. The verifier checks the assembled source against its input
pins and the permitted reports. It uses compiled Mathlib,
Formulation.FixedObservableContinuum and
YangMills.Construction.TransferOperators.FactsOfTheOperatorsOfACubicTorus.
No fresh build of those imports, separate Lake builds or unrelated
monorepo suite. No numerical evidence. No independent review or
hosted PR. The local research remote is the delivery point.
