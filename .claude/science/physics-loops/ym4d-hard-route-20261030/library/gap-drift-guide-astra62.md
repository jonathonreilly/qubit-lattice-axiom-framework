## Repo search

FINISH row 2042, Mac mini Codex runner. Bare Wilson research guide, pinned at
`fc5a83f78`. The November 8 digest searched main and PRs 10114,
10133, 10134 and 10141. It predates this test. The row-specific prior
file is absent. Row 2039 is unchecked. It gives the bridge identity (1), two necessary
energy bounds (4), and a sufficient marked-link test (5). It leaves
the Wilson velocities open. The registry search found no other owner
for this measurement.

The main run tested 27 bare Wilson boxes. Neither weight gave a
refutation. The clearest local velocity was at beta 2.30 and N=1.
No computation in this guide has proof weight.

PR 10114, `MASS_GAP_LOCAL_BLOCK_ASTRA.md` 106–149, bounds a stationary
one-step plaquette correlation from below. Rows 2008 and 2012 sample
fixed pairs of pins and use a hopping score. We reuse their quaternion
heat bath, staples and end score. Row 2038 owns a fixed-pair slab
response test. Its `ym4d-tn-guide/` is absent at this pin. Our third
slice is drawn. Its law and the two end weights matter. The finite
layers and gauge projection are due to Ethan Sussman and Levent Alpoge,
with Claude and Codex as authors of their text. See their outline
GL8 (2313–2335) and GL14 (2475–2503), indexed in chunk 02.
CA-I 2697–2712 states the limits of their continuum result.
The outline index, obligations and CA-I 4.12–4.19 index gave no
match for the marked-velocity test. We use no RG estimate here.

## Design fixed before production

Use spatial sides 4, 6 and 8. Use each requested beta and N. One
transfer is the Nth power of the symmetric bare Wilson transfer.
Use vertex gauges and all three spatial centre cuts. Set h=1, m=1.
Fix x on every link of direction a to the unit quaternion
(1+e_a)/sqrt(2). It has nonzero plaquette gradient and spatial
translation symmetry. Draw the endpoint Z of a free path of 2N
steps from x. Its last spatial action has half weight. Given Z,
two independent pinned paths of 2N steps sample the middle W.
Thus the joint orbit law is exactly the one in row 2039 (4) with n=2
at equilibrium. Given W, Z has law Q_1(W). Each run estimates this law
by heat bath. Finite burn-in can introduce error.

Use disjoint oriented 01 plaquettes with even first and second
coordinates at their base, on each spatial plane. Mark the first
positive 0-link i at each end and the same link j in the middle.
Write θ=acos(Re plaquette), with unit round link metric. At each end
move link i along its unit gradient of θ. Its length is one away
from the two central holonomies. Use the zero vector at those two.
For each bin I use F_I(θ)=length([0,θ] intersect I). Use the whole
interval and its three equal subintervals. The latter localize the
velocity to smooth, intermediate and rough middle plaquettes. These
Lipschitz probes follow by smoothing the bin edges. All edge sets
have probability zero.

For either end a=x,Z let S_a be the derivative of the boundary
hopping action in this marked direction, including beta. A fixed
endpoint spatial term drops out of its conditional covariance.
At fixed pins C_a=Cov(F_I,S_a | x,Z) is the expectation of the
angular velocity times the bin indicator, by (1). Compute it with independent bridge
replicas as (F_1-F_2)(S_1-S_2)/2. Average pairs, outer draws and
marked sites. Divide the unweighted result by Pr(θ in I) to measure
the signed mean angular velocity inside the patch. No density
estimate at one field is needed.

Use u=1 and u_i=(1+beta sum of four adjacent (1-Re plaquette))^-1
(row 2039 with eta=1). Put D_a=E[sqrt(u_i(a)) C_a]. In the free
three-slice law define the two denominators

    H_all = E[1_I sum over the four middle links k of u_k(W)]
    H_j   = E[1_I u_j(W)].

For any admissible velocity, (4), Cauchy–Schwarz and
|grad_k θ|=1 imply A >= |D_x|/sqrt(H_all) and
B >= |D_Z|/sqrt(H_all). This uses the marked input in the end
gradient. Each spatial mark has its own test function. Cauchy–Schwarz
also allows their averages with equal weights.

There is a second, more local test of (5). Choose a representative
whose velocity vanishes on the other three links of each marked
plaquette. Those links form disjoint trees. For each velocity vector,
solve successively for infinitesimal vertex gauges along each tree,
with zero gauge at its root, and subtract the resulting vertical
field. Gauge invariant reads have the same derivative. In this
representative C_a measures the bin integral of the radial component
of the actual block J_ji applied to the marked tangent. Its sign
is the sign of increasing θ. The correction can change (5).
Write r for that radial component. In the joint law,
Cauchy–Schwarz gives

    |D_a|² <= H_j E[u_i(a) r² / u_j(W)].

Conditional on W, (5) bounds the second factor by A² or B²,
since p_ij <= 1. This tests a particular choice of representative.
The four-link denominator applies without that choice.

**Error and decision rules.** Use separate hot and cold starts and
two independent halves for each start. In each half use 16 independently
seeded outer paths with fresh bridge replicas. The outer path is the
error unit. All times, marks and replicas inside it stay together.
Burn 128 sweeps outside and in each replica. Use 32 paired measurements
two sweeps apart. Use delete-one-outer-path jackknife SEs for ratios.
Freeze every bin, weight and direction here. Require confirmation
in both halves and both starts. For each estimate take its mean plus
or minus five SE in each group. Require overlapping intervals between
halves and starts (a common intersection). Use the smallest of the four
lower absolute endpoints, clipped at zero if an interval crosses zero.
For each weight and denominator, take the largest such lower bound
over bins for each end. Their product times four at or above one
refutes 4AB<1 numerically for that weight and box. Otherwise report
“not refuted by the tested directions.” Report missing or inconsistent
controls as unresolved. For a beta,N pair a single reliable box can
refute a uniform claim. A refutation only for H_j is restricted to
the tree representative. No estimator gives a supporting upper bound.
The intervals are descriptive Monte Carlo intervals.

As a null, replace the marked direction by an infinitesimal vertex
gauge at the base, along the first quaternion axis. Include all six
incident links. The conditional derivative of every F_I is then zero.
Check the signed full-interval null at both ends in all four groups.
Check agreement of the full-interval mean plaquette between groups.
Report failures, without deleting an inconvenient start. Even a clean
result tests one m, one pin family and a finite list of directions.
It cannot determine the free base, the trace budget in (13), or any
calibrated blocked action.

**Patch readout fixed before production.** Also split the drawn end
by its marked-link roughness. Call it high when the sum of the four
incident plaquette defects is at least four. Cross this split with
each middle angle bin. Record the signed angular velocities and the
conditional mean of v_i(Z)/v_j(W), where v=1/u for the roughness
weight. The mean is an ordinary return diagnostic in the sampled law.
A value below one has no direct implication for (5). These finer bins
describe the velocity and do not enter the frozen decision.

## Production record

The protocol was committed locally at `d8b6047976` before production.
The repository lock command needs the local copy of its Python helper
from `ym4d-strong-planar/lock-source/` on this checkout. The runner
uses the shared machine lock. One launch used the wrong relative
path to its command. Both setup errors were fixed before sampling.
Row 2041 held the lock at the first successful status check.

The sampler keeps the temporal links at identity up to the last
boundary gauge integral. Inside a pinned path the last hopping term
pairs the penultimate slice with gZg* and one sign per centre cut.
It updates the three signs from their conditional odds, then the
vertex spins, then the spatial links. Free paths need only the spatial
links. This temporal gauge gives the projected law on orbit reads.
It need not give an independently gauge-random representative of W.

To replay on Darwin, run `sh ym4d-drift-guide/run.sh` from the lane.
The script retains each completed group. Its compiler products stay
in scratch. It checks at least 50% memory free on entry, stops below
40% or at 2 GB RSS, and sets a 1,120-second alarm per sampling run.
Each CSV row stores an outer-path block, seed and bin, followed by
the moments in the order given by `FIELDS` in `analyze.py`.
Bin zero is the whole angle interval. The three positive bins are
in increasing angle order. The fields dx and dz are the two response
numerators. The fields wx and wz include the end weight's square
root. The fields uj and us are the two middle energies on the bin.
The centre diagnostic is the mean of the
three signs over both replicas. Different values between starts can
flag slow movement between centre sectors.

The runner acquired the lock and began production at 16:53 UTC.
The independent whole-action check changed individual links and
differenced both boundary scores. It also checked a unit angle
derivative and a finite boundary gauge change. Its largest residual
was 1.4e-8 (tolerance 2e-7). The build used Apple Clang 21.0.0
with C++17 and -O3, Python 3.12.8, and NumPy 2.4.1.

## Main measurements

All 27 cells completed. The table gives the full-angle marked velocity
at side 8, per radian of end-link rotation. Parentheses give five
pooled SE. The last two columns give the largest confirmed lower
product across sides 4, 6 and 8 for an arbitrary representative.
The refutation threshold is 1. Zero means that at least one end did
not clear zero in all four groups. It does not measure a zero speed.

| beta | N | Fixed-end velocity | Drawn-end velocity | Lower 4AB, unit | Lower 4AB, rough |
|---:|---:|---:|---:|---:|---:|
| 1.02 | 1 | 0.00263 (0.00265) | 0.00316 (0.00298) | 0 | 0 |
| 1.02 | 2 | -0.00037 (0.00289) | -0.00003 (0.00261) | 0 | 0 |
| 1.02 | 4 | -0.00043 (0.00263) | 0.00005 (0.00282) | 0 | 0 |
| 1.60 | 1 | 0.01553 (0.00389) | 0.01277 (0.00352) | 0.0000205 | 0.0000209 |
| 1.60 | 2 | 0.00032 (0.00400) | -0.00067 (0.00381) | 0 | 0 |
| 1.60 | 4 | 0.00076 (0.00360) | 0.00001 (0.00380) | 0 | 0 |
| 2.30 | 1 | 0.03521 (0.00382) | 0.02749 (0.00468) | 0.000443 | 0.000319 |
| 2.30 | 2 | 0.00036 (0.00350) | 0.00016 (0.00432) | 0 | 0 |
| 2.30 | 4 | 0.00032 (0.00372) | -0.00176 (0.00380) | 0 | 0 |

In the tree representative the largest confirmed product was 0.001771
with the unit weight, and 0.001276 with the roughness weight. Both
occurred at (2.30,1,8). No positive product survived the four-group
rule at N=2 or 4 for either weight or representative. This says how
much the probes resolved. It gives no upper limit on other velocities.

At (2.30,1,8) the middle angle entered the roughest bin on 1.04%
of reads. There the fixed-end velocity was 0.0769 [0.0497, 0.1040].
In the smooth bin it was 0.0258 [0.0225, 0.0291]. The drawn-end
values were 0.0486 [0.0218, 0.0755] and 0.0202 [0.0159, 0.0244].
These are signed means. An individual field can have a larger speed.
The joint high-roughness end and rough middle had only 0.12% of reads.
Its fixed-end interval included zero. The main run thus resolved
variation with the middle angle more clearly than with both patches fixed.

The main-run lock log is `ym4d-drift-guide/run.log`. It records
108 groups, 1,728 independent outer paths and two bridges per path.
The longest group took about 10 s. Minimum sampled free memory was
64%. Peak reported RSS was 3,719,168 bytes. The raw groups in
`blocks.zip` retain all printed digits. `estimates.tsv.gz` gives
both halves, both starts and the pooled five-SE intervals. The rows
`patch_x_h` and `patch_z_l`, for example, give velocities from
the fixed end on high-Z patches and from the drawn end on low-Z
patches. The rows `patch_r_h` and `patch_r_l` give the return ratio.
`controls.tsv` lists the nulls and the two start diagnostics.
`decisions.tsv` lists all weights, representatives and sides.

## Centre-sector follow-up fixed after the main run

All 108 primary decisions were “not refuted.” The two gauge nulls,
the plaquette control and the response split checks passed in every
cell. The separate centre-sign check failed in seven cells. They are
(1.60,1) on sides 6 and 8, (2.30,1) on all three sides, and
(2.30,2) on sides 6 and 8. At (2.30,1,8) the cold signs averaged
1 in both halves. The hot means were -0.125 and 0.021.

Keep the original data and decisions. Repeat just these seven cells
with fresh seeds. In each conditional bridge, put 13 copies in one
serial replica-exchange chain. At level k multiply the last hopping
term on the three centre cuts by k/12 (k=0,...,12). All other
terms keep their Wilson coefficient. At zero the signs are fair
coins. Alternate odd and even adjacent exchange proposals after
each sweep. Use their joint density ratio. Measure only at level
12. Use 384 burn sweeps per ladder. Keep the outer path design,
replica pairing, sample count and error units. Keep the original
five-SE tests. Also require overlap of the four centre-sign intervals.
In each group at least 24 of the 32 ladders must deliver a configuration
from level zero to level 12. Count visits after initialization and
include the burn. Report any persistent difference or missing visit.
The comparison tests a sampling error. It supplies no upper bound.

## Follow-up measurements

All 896 ladders delivered a configuration from level zero to the Wilson
level. The observed adjacent exchange rates ranged from 28% to 74%
across groups and edges. All seven cells passed the declared centre,
gauge-null, plaquette and response checks. The pooled five-SE intervals
for every reported velocity and return ratio overlapped their main-run
intervals. At (2.30,1,8) the four centre means were still 0.300, 0.350,
-0.104 and -0.031. Their five-SE intervals had a common intersection.
This diagnostic leaves finite-burn error possible.

At that cell the repeat gave fixed- and drawn-end velocities of
0.0337 [0.0290, 0.0385] and 0.0263 [0.0218, 0.0308] over all angles.
The next table resolves the middle patch. Intervals are pooled five-SE
intervals. The final two columns give the ordinary return ratio
v_i(Z)/v_j(W), conditional also on the drawn end's roughness class.

| Middle angle bin | Frequency | Fixed-end velocity | Drawn-end velocity | Return, low Z | Return, high Z |
|---|---:|---:|---:|---:|---:|
| Smooth | 65.41% | 0.0244 [0.0203, 0.0286] | 0.0192 [0.0148, 0.0236] | 1.648 | 2.654 |
| Intermediate | 33.55% | 0.0502 [0.0425, 0.0579] | 0.0392 [0.0327, 0.0457] | 1.248 | 2.005 |
| Rough | 1.04% | 0.0858 [0.0572, 0.1145] | 0.0543 [0.0299, 0.0787] | 0.902 | 1.437 |

On a rough middle patch the two return intervals were [0.878, 0.926]
and [1.377, 1.498]. Conditioning also on Z can change which side of
one this ordinary mean occupies. Equation (5) includes the squared
velocity and sums over input links. These return means alone do not
test that inequality.

The largest repeat lower products for an arbitrary representative were
0.000302 with u=1 and 0.000216 with the roughness weight. In the tree
representative they were 0.001207 and 0.000865. All four came from
(2.30,1,8). The smaller lower product for a weight cannot establish a
smaller supremum. The remaining signed components, other pins, other
tail lengths m and velocities off the measured patches remain open.

Replay the follow-up with `sh ym4d-drift-guide/run-temper.sh`.
The 28 groups took at most 102 s each. Minimum sampled free memory
was 65% and peak RSS was 8,437,760 bytes. The `temper-` files contain
the separate raw blocks, exchange counts, estimates, controls,
decisions and log. The runners use one nice process for sampling,
with BLAS threads set to one. To reduce only the archives, use
`analyze.py` or `analyze.py --temper` inside the data folder through
the same numeric lock. The final sampler reproduced the complete
side-8, beta-2.30, N=4 hot held-out group byte for byte. A separate
scalar implementation recomputed both endpoint bounds and their
product in all 136 decision rows. Its largest difference from the
printed tables was 4.9e-12. See `check-floors.py` and `checks.log`.

## Verdict

For **each** of beta 1.02, 1.60 and 2.30, and **each** of N=1, 2
and 4, the Wilson drift condition is **not refuted by the tested
directions** on sides 4, 6 and 8. This applies to the roughness weight
with eta=1 and the unit weight. No pair has a supporting upper bound.
The larger signed speed on rough middle plaquettes is a measured
local effect. The uniform marked-velocity bound in (5), the free
base, and the early trace budget in (13) remain open for the
calibrated Wilson slab.

RESULT: All nine (beta,N) pairs are unresolved. Neither weight was refuted by the tested directions. No pair was supported. No proof step or status changed.
