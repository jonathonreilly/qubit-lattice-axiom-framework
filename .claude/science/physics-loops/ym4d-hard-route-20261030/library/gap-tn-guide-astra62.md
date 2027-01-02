# Repo search

Row 2038, 2026-12-01. Numerical GUIDE at fe127f21cff1. The row-specific
prior guide is absent. The verdicts below use the product round metric.
This is research text with no proof weight.

On origin/main and pr/10114, pr/10133, pr/10134, pr/10141 I searched
Markdown and TeX for G-BN-N, alpha_far, far-end drawn and slab response.
The refs resolved, in that order, to 8b11ae2bb95e, f76f6c649cff,
89faef229ff6, 1e70c7211a2c and c73ad7b177d9. The broad search
(32-hit cap) finds copies of
`outputs/neutral_continuation6_review_2026_10_18/proofs/pr9789/FOUR_LAYER_COLLECTIVE_PROOF.md:115–136`
and the related pr9790 density check. The former computes the coefficient
of an inserted source on a thin four-layer model. The latter reports
Var(E)/N > 0.00928960 in its spin coefficient model at g=5, h=4.
The November 8 search
points to `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_LOCAL_BLOCK_ASTRA.md:106–149`
on pr/10114. Its simple loop gives a rank-one operator lower bound for
a one-step correlation. Neither quantity is a derivative of a pinned bridge.
The outline index (chunk 02, rows for GL8–GL10; obligations searched) leads
to Sussman and Alpoge with Claude and Codex, `YM4_sketch_500.tex:2313–2349`,
at 31a47c543775. GL8 identifies the torus partition function with a transfer
trace after gauge projection. The open registry has no slab-response entry.

The full exact-name search over all five refs (G-BN-N, gap-tn-guide,
alpha_far, far-end drawn) returned no hits. A second
method search (one-step plaquette witness, two-neighbour slab/bridge/
recursion, centre-neutral slab, slab response constant) also found
`research/mass-gap/library/gap-flux-exercise-check.md:462` on origin/main,
which identifies the same one-step witness on pr/10114 and pr/10133.

In this lane, Fable's `library/gap-crux-after-bn-fable.md:113–116` gives
the hypotheses a_N < 1/2 and b_N < kappa_+(a_N). For positive a_N,
kappa_+(a_N) = (1 + sqrt(1−4a_N²))/(2a_N). Together they give
a neutral gap of at least arcosh(1/(2a_N))/N. Its fixed-volume limit
gives no value of N on this grid. Fable's unchecked
`library/gap-direction-1201-fable.md`, sections 2.1–2.4, gives the two
averages and allows the eight centre translations. Row 2010
(`library/gap-gbn-scan-astra62.md`) found a five-SE lower endpoint 1.04679
for (2R)^2 at beta 3.00, side 4, rough pair 2. The fitted loop had gradient
cosine 0.989 with the centre-odd winding sum. Row 2012
(`library/gap-gbn-adv-astra62.md`) found (2R)^2 = 0.55272 at 2.30 on side
4, again led by that winding sum. Both used gauge averaging alone. We use
their ends and quaternion code and measure the new law.

## Frozen protocol before production

Use the unit round metric on each link. In each of the 27 cells test four
pairs. R uses row 2010's ID 2 with its original coupling- and side-specific
seed. B uses its ID 11 opposite bands. A uses row 2012's beta-2.30 winning
pair on the same side (IDs 18, 22, 35), frozen also at the two higher
couplings. C uses the equal noncommuting pin X(3/8,5/16) from row 2028,
equation (2), at the actual beta. Side 4 also gets a flat-pair null at each
coupling and N. These are selected members of the prior families.

At each pair take sums of half-traces for all plaquettes (P) and both
orientations of the 1-by-2 rectangles (D). For straight third-axis winding
lines with half-traces h_i use the sum of h_i squared (U) and the square
of the sum of h_i (W). All four tests are gauge and centre invariant.
Use as unit end directions the normalized gradients of P and W at the
first pin, plus a generator on the third-axis seam (band sign on B,
uniform elsewhere) and the constant axis-1 generator on direction 1.
Omit zero gradients. A unit tangent tests one component of the end
gradient. The observable and its gradient energy are invariant. No
training or sign fit enters these tests.

For invariant observables use the row 2033 one-end gauge choice. Fix x,
integrate the far pin z over a whole vertex gauge and the three independent
seam signs. With 2N time bonds there are 2N−1 free slices, each with full
spatial action. Measure slice N. A bond contributes beta times the link
inner product. The fixed-pin half-actions cancel. The first-end directional
score is beta times the first free slice dotted with the link derivative
of x. The deterministic pin derivative cancels in a covariance. Each
population ratio R = Cov(f,score)/sqrt(E|grad f|²) has |R| ≤ a_N.
There is no factor of two on this scale. Draw links and gauge spins by
their SU(2) heat baths and the three signs by their exact binary conditionals.

Use two independent starts (identity and Haar, opposite initial seam signs),
512 burn sweeps and 2048 measured sweeps per fixed start. Archive contiguous
16-sweep means. Pool within-start covariances and mean energies; do not use
variation between start means as signal. Use delete-block jackknife on the
signed ratio at both 64 and 256 sweeps. Take the larger SE and half the
absolute difference of start ratios as an additional SE floor. Use
max(0,|R|−5 SE) as the pointwise lower endpoint. Require hot and cold
estimates to agree within three combined separate-start SEs for a refutation.
Also require the matching side-4 flat control to cover zero at five SE for all
directions and a fresh independent repeat of any putative crossing to pass
the same threshold. Quote the best lower endpoint across the fixed tests.
These are Monte Carlo errors, with no rigorous control of equilibration or
simultaneous coverage. A crossing above 1/2 refutes only the round-metric
all-ends hypothesis on the specified torus, as a GUIDE. Otherwise the verdict
is “not refuted by the tested directions”.

For the optional MET test use side 4, m=1 in slab units and y=x=C.
Draw a free endpoint z with N bonds, half the spatial action at its free tip,
512 burn sweeps per independent draw. For each of 24 draws run a fresh
conditional bridge with two starts, 256 burn and 512 measured sweeps each.
Read scores at both endpoints. At z use unit directions built from z itself.
For each feature and direction pool conditional covariances across draws and
divide by the square root of the pooled conditional energy. By Cauchy–Schwarz
its absolute value bounds the corresponding alpha from below. This avoids
squaring a noisy response. Jackknife over the 24 complete endpoint draws;
take the larger SE of this and half the two start estimates' difference.
Use five-SE lower endpoints separately for far and near. Refutation requires
4 times the product of the lower endpoints to exceed one, with the same
independent-repeat requirement. Keep fixed pins out of this average.

Run serially under the shared numeric lock, with positive nice and one BLAS
thread. The sampler stops below 25% free memory, at 2 GB RSS, or at 1100 s.
Keep completed cells if a guard stops a run. No fit, spectrum, base estimate
or Lean calculation enters the verdict.

The data run acquired the shared
lock. The process inherited nice +15. Its first completed slabs passed
the gauge/centre and finite-difference gradient checks. The launcher emits a
priority warning on this host when it asks for an extra ten nice units.
Each sampler checks the effective value before it performs any sweeps.

All 27 rough-pair samples and all nine null samples finished. The first
attempt on (3.00, N=2, L=8, A) stopped when the memory probe read 23%.
The partial block file supplied no data. The lock was released. Sampling
resumed from that pair after free memory recovered to 47%.

Before inspecting response estimates, I extended the optional drawn-end
design to sides 6 and 8. The fixed-grid timings leave room for all three
sizes under the ceiling. Each added cell uses the same 24 independent
free-end draws and the same protocol as side 4. Products use far and near
endpoints from the same beta, N and side. I also retain the three relative
centre signs per block so a frozen auxiliary sign can be identified.

## Correction for centre-sector trapping, fixed before the new samples

In **every** non-flat fixed-pair run the two starts held opposite values of
at least one relative sign throughout measurement. The heat bath has the
correct conditional probabilities, but these runs give no check on the
physical weights of the eight sectors. The initial ratios, their five-SE
limits and the drawn-end estimates from that sampler are diagnostics only.
No decision uses them.

Sample each of the eight sign triples separately. Hold the sign fixed and
update every free link and the far gauge spins. In each fixed sector use two
fresh chains (identity and Haar), 512 burn and 2048 measured sweeps. Use all
four named families on the grid, plus side-4 flat controls. There is no
estimated centre-sector weight in the decision. Let c_i, F_i, S_i and H_i
denote the sector covariance, feature mean, score mean and mean energy.
For the true weights p_i the full covariance is the p_i p_j average of

    D_ij = (c_i+c_j)/2 + (F_i−F_j)(S_i−S_j)/2.

This follows by expanding the two independent sector draws in the covariance.
The full energy is at most max_i H_i. For either common sign of the response,
a positive lower bound for every signed D_ij, divided by sqrt(max_i H_i), is
a lower bound on a_N. Use the better sign. This discards information about
the weights and so can cost power.

For each component c, F, S, H, take five-SE limits with the frozen 64/256
sweep stratified jackknife and the half-start-difference SE floor. Propagate
the interval endpoints through the displayed formula, using an exact zero
difference on the diagonal. Use the maximum energy upper endpoint and clip
the result at zero. Also report the same calculation at the point estimates,
before the five-SE allowance. These many pointwise error bars are a GUIDE,
with no joint confidence guarantee. If a lower endpoint exceeds 1/2, require
a passing null, start agreement and a fresh run before calling a refutation.

For drawn ends, first use side 4 at all nine pairs; extend in order to 6
and 8 within the time ceiling. At each of 24 independent free ends use
two starts in each sign sector (256 burn and 512 measurements per start).
Average the lower covariance envelopes and the upper energy envelopes over
ends before dividing. Reserve five more outer-draw SEs on the signed mean
lower envelope and on the mean upper energy. This tests alpha_far and
alpha_near against the same product threshold as above. Report loss of
precision when the conservative interval reaches zero.

**Sharper sector envelope, fixed before reading sector results.** There is
a simple way to improve the minimum over the 64 coefficients above. Fix the
mixture mean of F at u. Its covariance then equals the linear expression
sum p_i [c_i + (F_i−u) S_i]. The feasible weights obey sum p_i = 1 and
sum p_i F_i = u. A minimum occurs at a vertex with at most two nonzero
weights (also when the F_i coincide). Thus it suffices to minimize over
each pair i,j and each t in [0,1]. For the positive sign minimize

    t c_i + (1−t)c_j + t(1−t)(F_i−F_j)(S_i−S_j).

Use the lower limits on each coefficient. For the negative sign negate c
and the product before taking their lower limits. Check both endpoints and
the interior vertex when the quadratic is convex. This bound includes every
physical weight vector. It replaces the looser minimum over D_ij in both
tables. The denominator, five-SE rules and decision thresholds stay as set.

## Replica exchange

**Physical-weight cross-check, fixed before its runs.** For the old rough
pair R, also sample the actual eight-sector mixture by replica exchange.
Use this grid if it fits the ceiling, with the three beta-3.00 side-4
thicknesses first. At level lambda multiply just the far-end hopping on the
three seam planes by lambda. At zero the signs are independent fair bits.
At one the exponent is the original bridge exponent. Run 2L+1 equally
spaced levels in one process. After one heat-bath sweep per level, propose
exchanges on alternate adjacent pairs. Accept with the exact ratio of the
two product densities. Measure only at lambda=1. Use two opposite starts,
512 burn and 2048 measured sweeps. Apply the frozen signed-ratio SE and
five-SE rules. Require minimum adjacent exchange acceptance of 5%, at least
two bottom–top–bottom trips in **each** start, and a difference below 0.30
between the two start means of each of the three target signs. Flag failed
diagnostics and withhold that lower endpoint. A new crossing also needs a
fresh independent repeat with the identical test and diagnostics. The
all-sector interval remains available even if this physical-weight test fails.

Before exchange production I also fixed a joint-sector check. In each pair
of starts the total variation distance between the two eight-bin sign
histograms must be at most 0.25. Matching three one-bit means alone can
hide a difference in joint occupancy. The direct exchange exponent check
uses the action evaluated before and after swapping two seam strengths.

If time permits, apply the same replica-exchange check to the beta-3.00,
side-4 drawn-end cells at all three thicknesses. This is where row 2033
asks whether the old crossing persists at typical ends. Use 24 fresh free
draws from C per cell and two 512-burn, 2048-measurement ladders per draw.
Keep the earlier outer-draw jackknife, five-SE rule and product test. Every
draw must pass the exchange diagnostics for the cell to enter this
cross-check. Retain all draws and report a failed cell as such.

**Long side-4 exchange pass, set before the fresh samples.** To improve
the N=2 and 4 measurements where the old crossing occurred, repeat all
nine side-4 rough-pair cells with new streams, 4096 burn and 32768
measurements per start. Use the same ladder, probes and mixing decisions.
Use deletion blocks of 64, 256, 1024 and 4096 sweeps, with the same
half-start-difference floor. Apply all five-SE and repeat conditions
unchanged. Give this precedence over the two supplemental fixed families.

If the full fixed and drawn grids finish with time left, add two fixed
families from row 2010, in this order. E is its ID 3, identical pins with
angle pi/4 about the three separate link axes. J is its ID 9, opposite
staggered seams with angles pi/2 ± 0.65 times the transverse parity
(the code uses pi/2 + 0.65p and pi/2 − 0.65p). Use the same eight-sector
protocol, error bars, directions and decision rule. The original held-out
tests had ID 3 as the strongest original family on L=8 at 3.00. The new
production seeds are distinct. Count only complete cells.

The corrected experiment acquired the machine lock at 15:10:36 UTC.
The rough-pair grid and all nine flat controls have finished in all eight
sectors. Each archive verifies the three fixed signs in every block before
installation. The script regenerates the old 3.00, side-4 rough pair with
end seed 200004020 and a separate production random stream. For each drawn
pair it constructs z once and uses that same z for both starts and all
eight sectors.

**Three prior seam pins give a null by symmetry.** Row 2007
(`library/gap-crux-after-bn-check-astra62.md`, section 4) uses the
stabilizer of the flat first pin to show its whole invariant gradient is
zero. The same test explains row 2010 IDs 1, 4 and 5 after adding the
centre. Off the third-axis seam their first pin is the identity. On it,
each link is k or −k for one quaternion unit k. Global conjugations about
k fix the pin. In left tangent coordinates they force every component of
the gradient into the k-axis. Conjugation by a perpendicular unit, followed
by the third centre translation, also fixes the pin and reverses that
axis. Only zero is fixed by both. The bridge mean of an invariant test is
separately invariant in its first pin, so its derivative there vanishes
for every far end and every N. This accounts for the old side-4 beta-2.30
winner, ID 4, without treating its centre-odd fit as a neutral measurement.

## Reproduction and data

The recorded versions were Apple clang 21.0.0, Python 3.13.5 and
NumPy 2.4.4 on Darwin. Start in
`ym4d-tn-guide/`. The sampler includes row 2008's `ym4d-gbn-guide/guide.cpp`. The R and B
pins follow `ym4d-gbn-scan/scan.cpp`. The A pin follows
`ym4d-gbn-adv/search.cpp` and reads the winning stored parameters.
The launchers use the shared
`ym4d-strong-planar/lock-source/lab_ops.py` lock. For the corrected runs
set STOP_UTC_EPOCH to the UTC epoch second at the wall ceiling, then run
`sh campaign.sh` and `sh campaign.sh exchange` in sequence. The first
writes eight-sector blocks in `sectors/`. The second writes physical-level
blocks and exchange diagnostics in `exchange/`. Run
`sh campaign.sh stage temper-long` for the long side-4 pass in
`exchange-long/`. The earlier sign-flip
diagnostics in `data/` are reproduced by `sh run.sh` followed by
`sh run.sh extra-typical`. Run `sh check.sh` to replay and reduce the data.
Launchers keep a finished archive on a retry. Use an empty output copy for
a fresh replay. All seeds depend only on the named design.

An archive name gives beta in hundredths, N, side, family, outer-draw
index and repeat index. For each 16-sweep block the columns hold four
feature means (P,D,U,W), four gradient energies, four scores and the
sixteen feature–score products in feature-major order. A drawn pair has
another four scores and sixteen products for the right endpoint. The last
three columns give the relative signs. The sector array puts the sign
triple first, then start and block. A set bit means the corresponding sign
is negative. Receipts give the seed key, free-memory minimum, RSS and
elapsed time for that split.

## Fixed-sector results

The original fixed panel has 117 complete pair and control archives. Each has eight
sectors and two starts per sector. Before adding E and J, three cells had a positive five-SE lower endpoint independent of the
sector weights. At beta 2.30, N=1, L=6, the rectangle sum along grad P at
R gives 0.002230. At beta 2.60, N=1, the plaquette sum along grad P at R
gives 0.011618 on L=4 and 0.001949 on L=6. The point envelopes for these
three tests are 0.060784, 0.043016 and 0.047385. The other 24 cells and
all nine flat controls have lower endpoint zero. A zero here includes
loss from five-SE uncertainty and from allowing unknown sector weights.
The scalar replay agreed on all 16 directions for the original crossing
pair. It checked the deletion errors on eight sectors, the minima on
all 64 ordered pairs and the point inequality on 400 trial mixtures.

The sector envelope for drawn ends is complete on L=4 (216 independent
draws). Before the five-SE allowance, the strongest N=1 far/near
envelopes are 0.02414/0.02892 at 2.30, 0.02484/0.02383 at 2.60 and
0.02064/0.02448 at 3.00. The five-SE lower endpoints are zero for
both roles at every tested N and beta on this side.

## Physical-weight results

The first exchange pass completed 27 rough pairs. Seven pairs passed the
joint-sector diagnostics. The largest usable lower endpoint rose to
0.11464 at beta 2.60, N=1, L=4, using W along grad W (signed ratio
−0.15224, SE 0.00752). The original beta-3.00, N=1, L=4 pair passed
and gave 0.02041 with D along grad W. Larger N on that beta and side
failed the sign-occupancy checks. Those runs contribute no exchange
endpoint. The eight-sector result still applies.

At beta 3.00 on side 4 the short drawn-end exchange runs passed the
occupancy checks in 18/24 draws at N=1, 14/24 at N=2 and 11/24 at N=4.
The protocol requires all draws. I excluded all three exchange averages,
including their positive N=1 point estimates. The sector-envelope estimates
use every draw. The run wrapper also needed restarts after shell errors
between stages. All completed archives survived. No partial split enters
a table.

All nine long side-4 runs passed the exchange and start checks. On the
original 3.00 rough pair, W along grad W gave the following signed ratios
and five-SE lower endpoints.

| N | Signed ratio | SE | Lower endpoint |
|---:|---:|---:|---:|
| 1 | −0.129128 | 0.004447 | 0.106895 |
| 2 | −0.109968 | 0.015843 | 0.030750 |
| 4 | −0.036063 | 0.007950 | 0 |

Here W is the square of the sum of the winding half-traces. The old
centre-odd test cannot enter this comparison. At 2.60 the same neutral
test gave 0.116567 at N=1 and 0.067782 at N=2 as lower endpoints.
At 2.30 the rectangle sum along grad P gave 0.051744 and 0.005447.
The long N=4 runs resolved no positive lower endpoint at any beta.
Direct differences of the separately coded action checked link and spin
forces, both end scores and the exchange exponent to 1.28e−7. The three
binary sign log odds agreed to 7.82e−13. These are floating-point checks.

The 6³ drawn-end grid is complete. Its strongest point envelopes at N=1
range from 0.02157 to 0.02868 for alpha_far and from 0.02622 to 0.03398
for alpha_near. All five-SE lower endpoints on this side are zero.

## Drawn-end result on the full grid

All 27 cells are complete, with 24 independent outer chains per cell.
This gives 648 drawn ends. For each end the corrected run measured both
derivatives in all eight sign sectors. At N=1 on 8³ the point envelopes
for alpha_far / alpha_near were 0.02736 / 0.03365 at 2.30, 0.02882 /
0.02895 at 2.60, and 0.02171 / 0.02725 at 3.00. For both roles the
five-SE lower endpoint was zero in **every** cell. Thus the test of
4 alpha_far alpha_near < 1 is “not refuted by the tested directions” for
every pair. These runs tested m=1 and the named anchor C. A zero endpoint
means the test did not resolve a positive lower bound. It gives no upper
bound on either supremum.

The scalar jackknife replay matched the stored estimates and SEs for all
nine long rough-pair runs. It also matched all 27 fixed and 54 drawn
winners of the original sign-flip diagnostic. The sector and exchange
tables keep their own screening flags. Each result is a finite-volume
floating-point GUIDE. Finite burn-in and slow modes can bias an estimate
beyond its block SE. There was no Lean calculation or status change.

With the main grid complete, E entered sampling at all thicknesses. For
the supplemental staggered family J, use the available time for N=1 at
all three betas and sizes. This reproduces the thickness of the prior
seam scan. Its thicker cases have lower priority than the wall ceiling.

## Completed runs and checks

The supplemental panel completed 27/27 cells for E (largest five-SE endpoint 0.03136) and 9/9 single-step cells for J (largest five-SE endpoint 0.00000). The E and J replays use `sh campaign.sh stage extra-ends E` and `sh campaign.sh stage extra-ends J`. The thicker J slabs were outside this supplemental panel.

The recorded splits ran at nice +15. The longest split took 130.59 s. The minimum sampled free memory on completed splits was 28%. Peak sampler RSS was 13,926,400 bytes. The resource receipts are in `ym4d-tn-guide/run.log` and `ym4d-tn-guide/sector-run.log`. The numerical checks are in `ym4d-tn-guide/checks.log`.

## Verdict per beta and N

Each entry is the strongest usable five-SE lower endpoint for a_N on that torus. The table rounds positive endpoints down to five decimal places. Zero means no positive endpoint was resolved. The threshold is 0.5. The drawn-end product has lower endpoint zero throughout. The archived table names the method, pin, feature and end direction for each entry. See `ym4d-tn-guide/verdicts.tsv`.

| Beta | N | 4³ | 6³ | 8³ | Verdict |
|---:|---:|---:|---:|---:|---|
| 2.30 | 1 | 0.05174 | 0.03135 | 0.02690 | not refuted by the tested directions |
| 2.30 | 2 | 0.00544 | 0 | 0 | not refuted by the tested directions |
| 2.30 | 4 | 0 | 0 | 0 | not refuted by the tested directions |
| 2.60 | 1 | 0.11656 | 0.03625 | 0.01332 | not refuted by the tested directions |
| 2.60 | 2 | 0.06778 | 0 | 0 | not refuted by the tested directions |
| 2.60 | 4 | 0 | 0 | 0 | not refuted by the tested directions |
| 3.00 | 1 | 0.10689 | 0 | 0.00223 | not refuted by the tested directions |
| 3.00 | 2 | 0.03075 | 0 | 0 | not refuted by the tested directions |
| 3.00 | 4 | 0 | 0 | 0 | not refuted by the tested directions |

RESULT: All nine (beta, N) pairs are not refuted by the tested directions. The largest five-SE lower endpoint was 0.11657 at beta 2.60, N=1, on 4³. The base condition and the uniform slab hypothesis remain open. Numerical GUIDE only.
