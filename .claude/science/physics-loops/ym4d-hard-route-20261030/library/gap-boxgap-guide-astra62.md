# Repo search

Row 2001, research guide at `8f336d2e9`. The lead's [November 8 search](prior/repo-search-2026-11-08.md) covers older targets, including free Gaussian covariance. The row-specific prior file is absent. [Row 1999, equation (15)](gap-bnfull-astra62.md) supplies the box and threshold. [Row 1474, §2.2](gap-k2-t2-representation-fable.md) describes a conditional finite-size criterion. [Row 1992, §5](gap-ec-fable.md) samples the same torus law, measures static covariance and reports about one sweep of integrated autocorrelation. Its sweep uses alternating sets of links. [Row 1994](gap-bn-astra62.md) freezes horizontal links throughout the volume to exhibit a sheet. These are the closest local inputs I found. I found no competing registry row or measured random-scan gap for this box in the lane.

The lead's closest hits on the other branches are the four-dimensional cube coupling on main (`research/mass-gap/library/gap-ds-gauge.md`, lines 83–99), free covariance on PR 10141 (`tp1.md`, lines 71–88), and a one-step transfer correlation on PRs 10114 and 10133 (`MASS_GAP_LOCAL_BLOCK_ASTRA.md`, lines 106–149, identical blob). I checked these passages and searched main and PRs 10114, 10133, 10134, 10141 and 10144 for the box label and random-scan heat bath. A separate hit concerns Ising spins on a cycle. [Row 750](gap-crux-exercise-astra.md) treats conditional projections. None of the inspected passages gives the gap measured here.

Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, define and diagonalize a one-bond convolution at outline lines 2197–2226. Their CA-I lines 47616–47634 use coercivity at the identity background. I located both through their indexes at commit `31a47c543775`. The box measurement uses neither as a gap estimate. [Outline index](sa-index/chunk-02.md) · [CA-I index](sa-index/ca-4.12-4.19/chunk-04.md)

**Finding.** The flat, zero-field corner test rejects equation (15) at every integer side 9–16. Its largest estimate plus five standard errors is 0.5058. The smallest required gap in that range is 0.8097.

## Protocol fixed before production

Use beta = 51/50. A box contains all three positive links at each of its m cubed tails. All of them move. Count each plaquette that touches the box once in the density, including those across a face. Each link update reads its four incident plaquettes. On a torus wrap every coordinate. One sweep is N independent uniform link choices with replacement, where N = 3m³. Time units give each link rate one.

**Primary test.** With every exterior link equal to 1 and zero field, sum the three outgoing quaternions at the upper corner. Each of the three positive plaquettes between these links has its other two links fixed to 1. It therefore couples the two corner links directly. Use the same three-link sum at every side from 9 through 16. The first decision test is its variational quotient. This choice precedes all data.

**Other fixed tests.** Use single vertical links, the sum of vertical links in each horizontal plane, the sum in the top plane alone, and the corner sum. On the torus use the same tests at periodic coordinates. Pool components and, for the first two tests, sites or planes, by summing their energies and variances. This still gives an upper bound since the gap inequality holds for each scalar component. A second test uses the one- and two-sweep autocorrelations of each family. No fitted asymptotic tail enters a decision.

For a family h, use two independently updated copies at the same fixed exterior. At a measurement time let d = h(first) − h(second). Estimate the variance by the mean of |d|²/2. Estimate the single-link Dirichlet sum by half the summed squared changes of h during a sweep, averaged over the two copies. At stationarity the old and redrawn values are independent given the other links. Their expected squared difference is twice the conditional variance. The ratio of the two estimates targets an upper bound on the gap. For lag k compute r = sum E[d(t)·d(t+k)] / sum E|d|². In the sample denominator average the squared norms at both ends of each lag pair. Keep the endpoints in the same measurement half. The random-scan operator P is the average of conditional expectations. Its centered spectrum lies in [0,1−gap/N]. Thus positive r gives another population upper bound N(1−r^(1/(kN))). Report sample values as estimates of those upper bounds. The smallest resolved value probes the slowest measured mode.

**Cases.** Screen every integer side 9–16 for the primary case. At 9, 12 and 16 also use the uniform real field 2 beta, pattern a, a frozen horizontal exterior, a Wilson exterior, and an adversarial field. Pattern a and the staggered-centre pair define the same field, beta(1 + g_x g_y) with g_x = (−1)^z. Test it once per geometry. The field is well defined in a box of odd side. Test the distinct fields on periodic sides 6, 8 and 12. Draw a zero-field Wilson torus exterior before fixing it. Keep it fixed for all measurements at that side. Include a sheet with all horizontal links fixed as a diagnostic if feasible. It is a different state space.

**Error and decision.** Use at least 12 independent pairs per case. Burn in at least 48 sweeps from contrasting starts. Use at least 128 measured sweeps per pair. Keep lag pairs within each replica. Use a delete-one-pair jackknife of the ratio, including the lag transformation. Check the first and second halves separately and inspect controls at beta zero. Use one fixed corner test across all eight sides for the primary decision. DEAD at GUIDE level requires an admissible case at every side 9–16 with upper-bound estimate plus five standard errors below its threshold. Sides at most 8 already fail the necessary condition in row 1999. ALIVE at GUIDE level requires all tested box cases to stay above their thresholds with resolved errors. Mixed or unresolved results give UNDECIDED. An upper bound above threshold can only leave the route open. A finite scan cannot exclude larger untested boxes. No numerical result here carries proof weight.

**Case details fixed before production.** Use 16 pairs, 64 burn-in sweeps, and 512 measured sweeps for the primary case. Use 12 pairs, 64 burn-in sweeps, and 256 measured sweeps for the other cases. Start each pair once at identity and once at independent Haar links. For the Wilson exterior, equilibrate a periodic side m+2 at zero field for 256 sweeps from Haar. Draw one exterior per side and use it for both zero field and pattern a. For the frozen horizontal exterior keep the horizontal exterior links at 1, retain the vertical links of that same Wilson draw, and use pattern a. Also test two fields on the flat exterior and on each torus. The first puts 2 beta on every link except vertical links in the top plane, which have zero field. This favors the side links around the unforced vertical links. The second puts 2 beta times the quaternion units i, j, k on the three directions. Row 1992 introduced this frustrated field. Run row 1994's zero-field, whole-horizontal frozen-sheet control on the three periodic sizes, with only vertical links active. Its rate normalization uses the number of active links.

## The boundary test

**DEAD at GUIDE level for the tested sides.** A flat exterior and zero field suffice. The table uses only the fixed corner quotient. Each error is one replica-pair standard error. The last column adds five such errors. There was no search over fields or observables in this decision.

| Box side | Required gap | Corner quotient | Quotient + 5 SE |
|---:|---:|---:|---:|
| 9 | 0.9815 | 0.4644 ± 0.0070 | 0.4992 |
| 10 | 0.9422 | 0.4635 ± 0.0080 | 0.5037 |
| 11 | 0.9101 | 0.4745 ± 0.0054 | 0.5017 |
| 12 | 0.8833 | 0.4651 ± 0.0064 | 0.4972 |
| 13 | 0.8607 | 0.4643 ± 0.0038 | 0.4834 |
| 14 | 0.8413 | 0.4836 ± 0.0044 | 0.5058 |
| 15 | 0.8245 | 0.4614 ± 0.0057 | 0.4899 |
| 16 | 0.8097 | 0.4722 ± 0.0055 | 0.4998 |

The three outgoing links at the corner are free. For any two directions i,j the plaquette through both is Re(q_i q_j⁻¹). Its other two links have tails outside the box. Thus the corner sum tests a common motion which a single-link update can change only in part. On a torus the same two opposite links fluctuate. The primary test uses the full equilibrium law of all 3m³ box links, including the incoming corner links.

## Sampler and checks

For a positive link (x,i) write U_j(x) for the positive link from x in direction j. Its conditional parameter is the external field plus beta times the following sum over j distinct from i.

$$
b_{x,i}=\theta_{x,i}+\beta\sum_{j\ne i}
\big[U_j(x)U_i(x+\hat j)U_j(x+\hat i)^{-1}
 + U_j(x-\hat j)^{-1}U_i(x-\hat j)U_j(x-\hat j+\hat i)\big].
$$

Each term is a three-link path from x to x+i. This is the quaternion staple formula used in [row 1992's sampler](../ym4d-ec/bn_guide.py). Put k = |b|. The axial coordinate u has density proportional to exp(ku) sqrt(1−u²) on [−1,1]. Draw from the truncated exponential and accept with probability sqrt(1−u²). For k < 0.1, propose uniform u and accept with probability exp(k(u−1)) sqrt(1−u²). Both envelopes give the same target, including k = 0. Draw an independent uniform direction v on the two-sphere. Rotate (u, sqrt(1−u²)v) by quaternion multiplication to put its pole at b/k. At k = 0 any pole suffices. This is an exact conditional sampling algorithm in real arithmetic. The implementation uses double precision and pseudorandom draws.

The code embeds a box in a torus of side m+2. Its two extra sites per coordinate keep the opposite collars distinct. On arbitrary Haar data I compared b·(q'−q) against the change in the full log weight, using a separate loop over all plaquettes plus the field term. I tested every active link on a box and a torus of side 3 with frustrated fields. The largest absolute difference was 1.6 × 10⁻¹⁴. For k = 0, 0.03, 1.02 and 6.12, 200,000 independent draws per pole reproduced the first two axial moments from polar quadrature to within 0.0024. The largest transverse mean had norm 0.0024 or less.

At beta zero, all four test families consist of linear functions of independent Haar links. Each centered scalar test has one-update eigenvalue 1−1/N, so all twelve population readings equal 1. The corner quotient was 1.0088 ± 0.0099. Its lag-two reading was 0.9883 ± 0.0207. The pooled single-link quotient was 0.99902 ± 0.00065. These controls also check the factor N and the variance normalization.

## Other fields and exteriors

Each cell gives two estimates of upper bounds, the variational quotient followed by the two-sweep decay reading. Each number is the smallest among the four test families for its method. This choice can shift a sample minimum downward. The tables describe the screen. The fixed corner test above decides the verdict. The full table gives each observable, its pointwise standard error, and both time halves. [All screen estimates](../ym4d-boxgap/data/screen-estimates.csv)

| Exterior and field | Side 9 | Side 12 | Side 16 |
|---|---:|---:|---:|
| Flat, zero | 0.464 / 0.433 | 0.465 / 0.431 | 0.472 / 0.430 |
| Flat, uniform real | 0.603 / 0.540 | 0.609 / 0.557 | 0.621 / 0.556 |
| Flat, pattern a (staggered pair) | 0.504 / 0.471 | 0.476 / 0.447 | 0.467 / 0.427 |
| Frozen horizontal exterior, pattern a | 0.497 / 0.461 | 0.510 / 0.459 | 0.468 / 0.418 |
| Wilson exterior, zero | 0.805 / 0.733 | 0.640 / 0.566 | 0.709 / 0.627 |
| Wilson exterior, pattern a | 0.670 / 0.613 | 0.655 / 0.598 | 0.653 / 0.596 |
| Flat, vertical field off on top plane | 0.484 / 0.450 | 0.480 / 0.442 | 0.482 / 0.431 |
| Flat, frustrated | 0.552 / 0.521 | 0.547 / 0.504 | 0.541 / 0.519 |

On the flat exterior, the top-plane sum gave the smallest quotient and decay reading for pattern a at all three sizes. With the Wilson exterior and pattern a, pooling all plane sums gave both minima. The Wilson errors condition on one sampled exterior per side, with seed 900000+m. They omit variation between exteriors. At side 9 the source torus has side 11. Its collar also embeds in a larger even torus.

| Periodic field | Side 6 | Side 8 | Side 12 |
|---|---:|---:|---:|
| Zero | 0.785 / 0.706 | 0.780 / 0.697 | 0.795 / 0.718 |
| Uniform real | 0.688 / 0.627 | 0.695 / 0.626 | 0.683 / 0.617 |
| Pattern a (staggered pair) | 0.620 / 0.568 | 0.617 / 0.561 | 0.621 / 0.566 |
| Vertical field off on top plane | 0.629 / 0.566 | 0.632 / 0.568 | 0.603 / 0.548 |
| Frustrated | 0.787 / 0.713 | 0.805 / 0.727 | 0.802 / 0.719 |
| Frozen-sheet control, zero | 0.182 / 0.182 | 0.178 / 0.176 | 0.188 / 0.186 |

There is no exterior on the periodic torus. The first five rows update all links. The sheet control fixes all horizontal links at 1 and updates only the vertical links. Its generator has N = m³. Adding the horizontal field of pattern a to that control changes the action by a constant. The sheet control yields a two-sweep reading near 0.18. The corresponding full tori in pattern a give readings near 0.57.

## Fresh periodic runs

**Follow-up fixed after the screen, before fresh draws.** In pattern a, the screened plane-sum lag-two readings on periodic sides 6, 8 and 12 were 0.568, 0.578 and 0.577. These are near the global comparison value beta/sqrt(3) = 0.58890 in row 1999. Repeat that one observable and lag on all three tori. Use fresh seeds, 24 independent pairs per size, 256 burn-in sweeps and 2048 measured sweeps per pair. Report this follow-up separately. It has no role in the box decision.

| Torus side | Plane-sum two-sweep estimate | First half | Second half | Estimate + 5 SE |
|---:|---:|---:|---:|---:|
| 6 | 0.57487 ± 0.00173 | 0.57392 | 0.57583 | 0.58354 |
| 8 | 0.57506 ± 0.00152 | 0.57432 | 0.57580 | 0.58269 |
| 12 | 0.57308 ± 0.00134 | 0.57190 | 0.57426 | 0.57979 |

All three fresh readings lie more than five standard errors below 0.58890. They estimate a spectral upper bound for that torus and field. Equation (15) would imply a global lower bound only for periods at least 2m+4. These three periodic sizes cannot by themselves decide that implication. [Fresh-run estimates](../ym4d-boxgap/data/torus-repeat-estimates.csv)

## Verification and verdict

The two halves of the eight primary runs gave corner quotients from 0.4527 to 0.4854. The smallest clearance of a primary point estimate from its own threshold was 59.6 standard errors. Each jackknife drops a whole independent pair, keeping its time correlations intact. Finite burn-in can bias the estimates. A slow mode that none of the test families sees can lower the true gap further. A five-error margin measures Monte Carlo precision. It has no formal confidence guarantee.

The single-threaded run held the lane's numeric lock, used nice priority 10, and set the BLAS thread counts to one. Each process started with 64 percent memory free. The code checked free memory and peak RSS during the runs. It would stop below 40 percent free or above 2 GB RSS. All 48 screen cases (including the Haar control) and three fresh cases finished. The lock was released.

The data store the energy, variance and lag products for each independent replica pair and each half. These sums suffice to recompute the tables and errors. To replay on the Mac mini, call the shell script from the repository root with a new empty scratch directory. It uses the pinned lock helper, takes the numeric lock, and places all new output in that scratch directory by default. [Sampler](../ym4d-boxgap/boxgap.cpp) · [Run script](../ym4d-boxgap/run.sh) · [Analysis](../ym4d-boxgap/analyze.py) · [Screen data](../ym4d-boxgap/data/screen.csv.gz) · [Fresh data](../ym4d-boxgap/data/torus-repeat.csv.gz) · [Control checks](../ym4d-boxgap/data/checks.txt)

**Verdict. DEAD at GUIDE level for every tested box side.** The same admissible zero field, flat exterior and local test give the obstruction throughout 9–16. Row 1999 already excludes sides at most 8. Sides above 16, including its proposed side 64, remain untested. The data bear on the sufficient box condition. The full input (BN′) remains open. No computation here was checked by Lean or used as a proof step.

RESULT: DEAD at GUIDE level through side 16. The fixed corner quotient at side 16 is 0.4722 ± 0.0055 against 0.8097 required. All eight sides clear five standard errors.
