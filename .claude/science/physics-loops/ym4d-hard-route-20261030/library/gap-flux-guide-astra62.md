# Repo search

Row 2056. Numerical guide at `61b71dee1`. The lead's November 8 search covers main and PRs 10114, 10133, 10134 and 10141. The main mass-gap skeleton at `8b11ae2bb95e`, lines 190–196, asks for uniform hypercontractivity. The lead located a one-step loop correlation on the soft route. Neither gives the derivative of a middle plaquette at fixed end orbits. The target-specific prior file is absent. The registry has no separate owner for this numerical test. [Lead's search](prior/repo-search-2026-11-08.md) · [Row 2055](gap-driftcal-astra62.md)

Measure equation (16) with independent selection and evaluation samples. Use the incidence factor of four in that equation to turn each plaquette response into a lower witness for the corresponding flux budget. Record the geometry, error tests and decisions before production. This guide has no proof weight.

PR 10114 at `f76f6c649cff`, `MASS_GAP_LOCAL_BLOCK_ASTRA.md` 106–149, treats one loop with vacuum weights. Its `MASS_GAP_CONSTRUCTION_ASTRA.md` 170–215 gives a volume-dependent minorization. GUIDE 2038 tested loop combinations. GUIDE 2042 tested a plaquette angle and drift weights. Reuse their Wilson sampler and endpoint projection. Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, give gauge projection and the two-neighbour density in GL8 and GL14 (outline 2313–2335 and 2475–2498, commit `31a47c543775`, index chunk 02). CA-I 2697–2712 leaves the mass gap open. The identity-background coercivity statement at CA-I 47616–47634 (4.12–4.19 index, chunk 04) estimates another operator. [GUIDE 2038](gap-tn-guide-astra62.md) · [GUIDE 2042](gap-drift-guide-astra62.md)

**Finding.** On side 3 at b=1, the noncommuting pin violates the row and column budgets at all four tested couplings under the five-SE rule. The entry budget is not refuted by the tested pins. The measured-scale series resolves a fall in all three local witnesses through beta 2.60. The fourth point failed its mixing check.

## Protocol fixed before production

**Geometry.** The exponent per plaquette is beta times half the real trace. Use the lane's one-loop Wilson spacing proxy, with reference spacing one at 2.30 and inverse spacing ratio exp[(beta − 2.30) 3π²/11]. Test (beta, half-length b, side n) = (2.30,1,3), (2.558,2,6), (2.708,3,8). These give nearly the same physical distance from the marked pin to the middle. Spatial sides in the same units are about 3, 3 and 2.67. Also test beta 3, 4 and 6 at (1,3) to check the short-slab response. Those three points have different physical lengths. The actual reference-observable calibration is unavailable. Row 2055 uses n = 65536 b and infinitely many cutoffs. These are small periodic spatial cubes with open time extent 2b. At n=3 short winding loops coexist with the tested contractible plaquettes. [One-loop shift used in this lane](gap-suscept-guide-astra62.md) · [Cutoff definition](../lean/gapchain/GapChain/Stage0.lean#L151)

**Pins.** For each geometry draw a pair R from two separate periodic four-dimensional Wilson simulations on the n-cube, one Haar-hot and one identity-cold. Use time slice zero after 1024 heat-bath and over-relaxation cycles. Freeze the pair for every subsequent chain. These are approximate Wilson draws. Pair A has equal, homogeneous, noncommuting links (1 + e_mu)/√2 at each end. Pair D equals the identity except for one marked x-direction link at the origin, set to e₀ (the first imaginary quaternion) at both ends. This concentrates a large plaquette angle on four faces. Pair Z has central links at the marked end and A at the opposite end. Its entire population force is exactly zero by (14). Do not set the measured score to zero.

**Observables.** Fix the near link i₀ from the origin along direction 0, and face P₀ in plane 01 at the origin. Take four pin links bounding P₀ and all four middle faces incident to i₀. For each of the 16 pairs measure the three left-frame components of c = Cov(S, Re W_P) from (16). Here S is beta times the imaginary part of the first interior link times the inverse near link. Temporal gauge absorbs the left orbit into the interior fields. Sample the relative vertex gauges and all three cut signs on the right. To aid sign mixing use replica exchange in the coefficient of the last hopping terms on the three cuts, from zero to one. Only the level at one supplies observations.

Let C denote the largest row sum of h when the row is indexed by a middle **link**, D the largest column sum and E its largest entry. For any chosen face, the sum over the four tested input links of their force norms is at most 4C. For any chosen input link, the sum over the four tested faces is at most 4D since each middle link occurs in at most four faces. Each force norm is at most 4E. These bounds follow from (16) for every unit direction. We may choose a separate direction per pair because h is common. Divide each witness by four before comparing with 1/16, 1/16 and 1/(16 b³). The three witnesses need not use the same indices. A sample estimate can fluctuate either way. It is the population witness which lower-bounds the supremum.

**Selection and errors.** Use four separately seeded ladders per pin, a hot and a cold start in each of two independent halves. On half 1 pool the two starts to choose the direction of each covariance vector and the best tested face, link and entry for the three quantities. Freeze them. On half 2 take signed projections on these directions. Sum projections before estimating the error. For each start form the covariance from block sums of S, f and Sf. Use the 16-batch bias-corrected delete-one-batch estimate and the larger SE from 8 and 16 contiguous batches. Report pooled means with five SE (independent start errors in quadrature, divided by two). Also keep both starts separate. Use one set of directions for each pin. For the geometry summary select the strongest non-null pin per quantity on half 1 alone. Report other pins separately. For the beta trend compare adjacent selected, held-out witnesses by the difference and five independent SE. The trend applies to this search and its scale proxy.

**Decision.** Require the five-SE lower endpoint to clear the budget at *both* held-out starts of a pin. The two starts must agree to five combined SE on that witness and on the mean of the four face traces. Require at least one measured round trip from the zero seam to the physical seam and back on every ladder. At Z require all three selected held-out projections to contain zero within five pooled SE and pass the same start and round-trip checks. Failure makes that comparison unresolved. Otherwise use “not refuted by the tested pins” in the absence of an excess. No finite test settles the infinite-cutoff condition. Select neither runs nor cutoffs by observed force size. Timing-only reductions, if necessary, must be fixed before measurements. Use 64 stored blocks per stream, no saved configurations other than the small fixed pins. Set the run counts from timing before production.

A timing-only pass ran 32 sweeps at the three initial matched geometries and at beta 6 on side 3. It discarded the fields. Fix 64 blocks of 512 sweeps for n=3, 128 for n=6 and 128 for n=8. Burn 2048, 1024 and 1024 sweeps respectively. The ladder has 1 + ceil[2n √(beta/2.30)] equally spaced levels. Average the local moments over spatial translations for the homogeneous pairs A and Z. Translation leaves these pins fixed and a shifted right cut differs by a right vertex gauge. R and D use the specified origin alone. The two halves have separate starts, warmups and seeds. If a control fails, publish the affected estimates with that flag. No remeasurement selected by force or significance.

### Measured-scale series, fixed before its runs

The checkout also contains the Wilson SU(2) spacing data of A. Athenodorou and M. Teper, Appendix Table 1, transcribed in the lane. Use these published string-tension units for the primary trend. Keep the initial one-loop series as a separate comparison. This addition was fixed before any half-1 selection or half-2 force analysis. Its trigger was the spacing table. Reuse the beta 2.30 cell and add (2.509,2,6) and (2.600,3,8). Use the same pins, controls, selection, seeds rule and per-side counts as specified above, regenerating R at each beta. Compare adjacent pairs and the two endpoints. [Source transcription](prior/gap-seed-size.md) · [Athenodorou and Teper, Table 1](https://arxiv.org/abs/2106.00364)

| beta | b | n | a√σ used | ba√σ | na√σ |
|---:|---:|---:|---:|---:|---:|
| 2.300 | 1 | 3 | 0.3663 | 0.3663 | 1.099 |
| 2.509 | 2 | 6 | 0.18011(22) | 0.36022 | 1.081 |
| 2.600 | 3 | 8 | 0.13283(30) | 0.39849 | 1.063 |
| 2.700 | 4 | 11 | 0.09737(23) | 0.38948 | 1.071 |

At 2.300 use local linear interpolation between the published points 2.2986 and 2.3714. These reference lengths span about 11% from smallest to largest. The physical cube sides span about 3.4%. The scale measurements use larger volumes. They set units for our guide and do not identify the release's reference observable.

## Run record

Production acquired the machine's numeric lock at 19:01 UTC on December 1. Every stream checks the near-link score against the central difference of the actual hopping exponent in all three tangent directions. The reported Monte Carlo errors are conditional on the frozen pin pair. They cover sampling fluctuations to the extent captured by the batch sizes. They do not cover scale-setting, finite-volume or residual mixing error.

A fourth string-tension point extends the same series to beta 2.700. Use b=4 and n=11. Table 1 gives a√σ=0.09737(23), hence ba√σ=0.38948 and na√σ=1.0711. The four-point ranges of physical length and side remain as above. Use 1024 burn sweeps and 64 blocks of 48 sweeps per independent ladder on this largest box. Add the last adjacent difference and the four-point endpoint difference. This point and its counts were fixed from the published spacing and volume cost, before any force analysis. [Table 1 transcription, row L2](gap-measured-assumptions-opus.md)

The 11-cube has a timing-only fallback to enforce the three-hour ceiling. Before its first measurement, time 64 unmeasured sweeps. Allow 15% overhead for all 16 ladders and reserve 150 seconds for replay. Choose the largest common block width among 48, 32 and 16 which fits the remaining time with the 1024-sweep burn. If none fits, omit this fourth point and disclose it. All pins, witnesses and decision thresholds are fixed under each width.

The four short-slab cells completed all 64 streams. The sampled center signs can concentrate at high beta. The replay retains the eight physical-level sector counts and the round trips through the seam ladder for each stream. A round trip checks exchange through all levels. It does not bound mixing bias.

### Full sums on the three-site cube, independent follow-up

The first held-out read gave A a local row witness of 0.04732 ± 0.00046 at beta 6 (five SE), against 0.0625. The four-link test omitted 77 pin links. This observation prompted a second experiment. Freeze its scope *before any of its draws*. At each of 2.30, 3, 4 and 6 use the same four pin pairs as before. Measure one complete row (all 81 links against P₀) and one complete column (all 81 faces against i₀). They represent all spatial separations on this cube. Also select the largest vector norm in the union for an entry test. Use new seeds, offset by one billion, and four independent ladders with the same starts, null and decision rules. Keep 16 batches of 2048 sweeps after 2048 burn sweeps. Read every fourth sweep. Train each unit tangent separately on half 1, freeze it and contract on half 2. Use the same 8/16-batch errors and divide by four. For A and Z average over translated origins. For R and D keep the prescribed origin. Make a separate decision on the full sums. The short-slab follow-up cannot establish a physical-length trend.

At the first finer one-loop point (beta 2.558, b=2), the selected row, column and entry contrasts all fell relative to 2.30. Some selected signed estimates are negative on the independent half. Zero is the available deterministic lower bound in those cases. A decrease in the selected projection does not establish a decrease in the actual supremum. The final tables retain the raw signs.

### Complete spatial sums on the measured-scale series

Before its finer points and the fresh three-site streams, add two signed tests on the complete cube. They cost one spatial sum of scores and one of face traces per read. Use them at each string-tension-matched point and in the independent three-site follow-up. Let X be the sum, over all pin links, of the near score along the fixed colour axis e_mu of each positive link. Let F be the middle trace of P₀. Let s be the score along e₀ on i₀. Let Y be the sum of all elementary middle face traces. Use |Cov(X,F)|/4 for the row and |Cov(s,Y)|/4 for the column. At A and Z take the translation average of F and s first. Each translated term has the same population value. At R and D use the origin. All spatial terms enter. Cancellation can reduce these witnesses. Select just the sign of each covariance on half 1. Use the same independent held-out starts, trace check, central null, trip test and five-SE decisions. Take 16 equally sized batches with a read every four sweeps. Report this series alongside the local index search.

**Replay.** The sampler is C++17, Apple clang 21.0.0 on arm64 Darwin. The reduction uses Python and NumPy. From the [run directory](../ym4d-flux-guide/), run `sh locked.sh sh replay.sh` against the saved batches. To generate new batches, make a fresh scratch directory under the system temporary directory. Pass it to `sh locked.sh sh run.sh "$scratch"`, then `sh locked.sh sh run.sh "$scratch" measured`. The final launcher archives and replays the batches under the production lease. The open-slab sampler includes all eight relative centre sectors. The two unprojected outer spatial weights cancel at fixed pins. The pin generator, compact batch data and seeds allow replay without storing per-sweep link fields.

The 64 independent full-sum streams ran between two original-grid streams under the same lock. Each stream used its assigned seed. A exceeded both sum budgets at all four beta values on n=3, b=1. At 2.30 the full row was 0.07295 ± 0.00459 and the full column 0.07420 ± 0.00505 (pooled five SE). Their smaller separate-start lower endpoints were 0.06575 and 0.06626. At beta 6 the corresponding pooled estimates were 0.12519 ± 0.00604 and 0.12675 ± 0.00481. The entry test had no excess. This is a finite-box numerical refutation of the two uniform-sum requirements on the stated trials. At 2.30 the training-based choice across pins favoured D or R for the sums. A passed the separately specified per-pin refutation rule on fresh held-out data. [Per-pin results](../ym4d-flux-guide/full-witnesses.tsv)

A separate scalar contraction of the saved full-cube batches reproduced every hot and cold estimate and SE in the 81-term tests. The largest absolute difference was 5.3 × 10⁻¹⁴. This checks the reduction algebra on the same samples. It is no independent draw or formal certificate.

All 96 streams from the original grid finished and wrote 64 batches each. At shell exit the first launcher encountered a trailing quote after its on-disk file had been edited during execution. The error occurred after the final completed stream. The lock released. All 96 block files and diagnostic logs were present, the corrected launcher passed its shell syntax check, and the measured-scale campaign acquired the lock.

At the second measured-scale point, beta 2.509, the A pin gave local row, column and entry witnesses of 0.001153, 0.001290 and 0.0002605. All three fall below their budgets. The signed full-cube row and column tests at A gave 0.00378 ± 0.01329 and 0.00038 ± 0.01614. On the three-site cube their raw moments agreed with sums of individually stored face-link moments within 6.3 × 10⁻¹³. Fixing the same colour axis along each link direction permits cancellations, which explains why this full-cube test can be weaker than fitting every tangent separately.

## Why the complete sum matters

Each entry below is a signed held-out witness divided by four. The table uses the same A pin family at every beta. Each sum uses all 81 terms on n=3, b=1 and fits a separate tangent to each term on the training half. Each error is five pooled SE. All limits in this table equal 0.0625.

| beta | Full row witness | Full column witness | Entry witness |
|---:|---:|---:|---:|
| 2.30 | 0.07295 ± 0.00459 | 0.07420 ± 0.00505 | 0.00869 ± 0.00080 |
| 3.00 | 0.09820 ± 0.00684 | 0.09875 ± 0.00640 | 0.01029 ± 0.00062 |
| 4.00 | 0.11345 ± 0.00559 | 0.11358 ± 0.00608 | 0.01115 ± 0.00055 |
| 6.00 | 0.12519 ± 0.00604 | 0.12675 ± 0.00481 | 0.01185 ± 0.00042 |

The short-slab sum can fail through many small responses. At beta 6 the four-link row test gave 0.04732. Adding the other tested links and fitting their directions raised the witness to 0.12519. Using just the preassigned colour axes on all 81 links gave 0.02710 ± 0.00356. A single collective direction misses much of the response. The four couplings in this table hold lattice length fixed. The measured physical-length comparison follows below. [Full coefficient estimates](../ym4d-flux-guide/full-coefficients.tsv) · [Start-specific decisions](../ym4d-flux-guide/full-witnesses.tsv)

**Reading the coefficient tables.** Each coefficient is in raw c units before division by four. The three direction columns give the unit tangent fixed on half 1. The signed coefficient and SE use half 2. In the local array, pin links follow the boundary of P₀ in the order bottom, right, top, left. Scores always use the positively oriented stored link. The four faces are the 01 face at the origin and at minus direction 1, then the 02 face at the origin and at minus direction 2. In the full array, site number is x + n(y + nz). Index 3·site + a uses directions 0, 1, 2 for pin links and planes 01, 02, 12 for faces. The common anchor appears in both complete sums.

In the local table the columns held_x, held_y and held_z also give the three unprojected held-out components, with a separate SE for each. Use their stored joint batches to estimate the error of another linear combination.

The beta 2.600, b=3 cell finished all 16 streams. The A local row witness was 0.0000743 ± 0.000233 (five SE). The 11-cube timing pass took 5.059 s for 64 unmeasured sweeps. The frozen deadline rule selected width 16 for every ladder at beta 2.700. Each has 1024 burn sweeps and 1024 measured sweeps.

The first two central-control ladders at beta 2.700 made zero measured round trips. The mixing rule therefore excludes this whole cell from decisions and trend significance, even if a reported interval is narrow. The remaining streams used their assigned seeds and counts.

## Trend at roughly fixed physical length

From beta 2.30 to 2.60 the training-selected local row witness changed by −0.03305 ± 0.00527, the column by −0.03529 ± 0.00602 and the entry by −0.00903 ± 0.00298. These are differences between independent held-out estimates, with five SE. Each change also resolved downward within R, A and D when the pin family was held fixed. R uses a new Wilson draw at each beta. At A the row and column also fell from 2.509 to 2.600. The entry change on that last step was −0.0002234 ± 0.0002236, which includes zero. A trend in these lower witnesses leaves the trend of the true suprema open. [Differences by pin and by training selection](../ym4d-flux-guide/trend.tsv)

The table gives local witnesses for all three noncentral pin families. Each row uses the held-out five-SE interval. The row and column limits are 0.0625 throughout. The entry limit tightens with b. A dagger marks the failed 11-cube control. [Local coefficients](../ym4d-flux-guide/coefficients.tsv) · [Separate starts and decisions](../ym4d-flux-guide/witnesses.tsv)

| beta | Pin | Row witness | Column witness | Entry witness | Entry limit |
|---:|:---:|---:|---:|---:|---:|
| 2.300 | R | 0.01042 ± 0.00361 | 0.02140 ± 0.00307 | 0.00774 ± 0.00154 | 0.062500 |
| 2.300 | A | 0.03475 ± 0.00073 | 0.03467 ± 0.00062 | 0.00859 ± 0.00027 | 0.062500 |
| 2.300 | D | 0.02535 ± 0.00288 | 0.03525 ± 0.00329 | 0.00914 ± 0.00158 | 0.062500 |
| 2.509 | R | -0.00018 ± 0.00504 | -0.00097 ± 0.00600 | -0.00001 ± 0.00238 | 0.007812 |
| 2.509 | A | 0.00115 ± 0.00028 | 0.00129 ± 0.00041 | 0.00026 ± 0.00016 | 0.007812 |
| 2.509 | D | -0.00020 ± 0.00532 | 0.00115 ± 0.00600 | -0.00029 ± 0.00257 | 0.007812 |
| 2.600 | R | -0.00001 ± 0.00526 | -0.00004 ± 0.00504 | 0.00011 ± 0.00252 | 0.002315 |
| 2.600 | A | 0.00007 ± 0.00023 | 0.00002 ± 0.00035 | 0.00004 ± 0.00016 | 0.002315 |
| 2.600 | D | 0.00170 ± 0.00522 | 0.00094 ± 0.00524 | 0.00038 ± 0.00258 | 0.002315 |
| 2.700 | R | 0.00334 ± 0.01286† | 0.00139 ± 0.01791† | 0.00034 ± 0.00875† | 0.000977 |
| 2.700 | A | -0.00001 ± 0.00049† | 0.00002 ± 0.00037† | -0.00002 ± 0.00023† | 0.000977 |
| 2.700 | D | 0.00066 ± 0.01456† | -0.00285 ± 0.01587† | -0.00316 ± 0.00880† | 0.000977 |

All four central ladders on the 11-cube had zero measured round trips. Their local held-out row, column and entry projections were compatible with zero, but the exchange failure controls the decision. All nine local geometries and the four independent full-sum cells have complete samples. The 144 local ladders each supplied 64 batches. The 64 full-sum ladders each supplied 16 batches. Intervals are pointwise Monte Carlo error estimates. The procedure gives no simultaneous coverage guarantee for the untested pins or indices.

For the separate one-loop series, the strongest training-selected held-out estimates at beta 2.558 were 0.00134, −0.00006 and −0.00056 for row, column and entry. At 2.708 they were 0.00119, 0.00075 and −0.00047. None cleared its budget. Those two couplings use the one-loop spacing proxy. The physical trend above uses the string-tension data. [One-loop and short-slab selections](../ym4d-flux-guide/selected.tsv)

**Controls and resources.** At eligible geometries the largest absolute central estimate was 1.01 SE in the local tests and 1.61 SE in the independent 81-term tests. The minimum measured trip counts over all 16 local ladders at beta 2.30, 2.509 and 2.600 were 1097, 82 and 39. At beta 2.700, 14 of 16 ladders had zero. Across the 208 production ladders the longest run took 162.7 s, peak reported RSS was 29,917,184 bytes and the minimum observed free memory was 62%. One numerical process ran at a time at nice +10 with one BLAS thread. Positive exchange rates alone did not qualify a cell. [Run log](../ym4d-flux-guide/run.log) · [Pin hashes](../ym4d-flux-guide/pins.tsv)

**Complete spatial sums in fixed colour directions.** These are held-out witnesses at A. Each uses every link or every face on the stated cube. When half 1 selected the pin from R, A and D, the change from beta 2.30 to 2.60 was unresolved for both sums. Holding A fixed, the row changed by −0.03430 ± 0.01166 and the column by −0.03404 ± 0.01863. The change from 2.509 to 2.600 was unresolved for both. No eligible fixed-axis test crossed a budget at both starts. [All pins](../ym4d-flux-guide/sums-witnesses.tsv) · [Trends](../ym4d-flux-guide/sums-trend.tsv) · [Archived batches](../ym4d-flux-guide/sums-batches.zip)

| beta | Complete signed row at A | Complete signed column at A |
|---:|---:|---:|
| 2.300 | 0.03333 ± 0.00578 | 0.03449 ± 0.00686 |
| 2.509 | 0.00378 ± 0.01329 | 0.00038 ± 0.01614 |
| 2.600 | -0.00097 ± 0.01012 | 0.00045 ± 0.01732 |
| 2.700 | -0.00864 ± 0.03191† | 0.01126 ± 0.05610† |

**Replay record.** After production another lane briefly held the numeric lock. The replay acquired it at 21:48 UTC. It read every archived batch and recomputed all three sets of tables. A separate scalar calculation of every held-out local and 81-term start estimate and SE agreed within 2.84 × 10⁻¹⁵ and 5.22 × 10⁻¹⁴ respectively. The direct whole-cube moments agreed with sums of the individually recorded small-cube moments within 6.25 × 10⁻¹³. The original-grid launcher also completed a clean resume using its 96 saved streams. The verification used the same Monte Carlo data. It grants no proof or audit status. [Run and replay log](../ym4d-flux-guide/run.log)

## Verdict by requirement

- **Largest row sum, budget 1/16.** Numerically refuted on the three-site, b=1 slabs at beta 2.30, 3, 4 and 6 by A. At 2.30 both start-specific lower endpoints exceed the budget, with the smaller at 0.06575. The four-link search alone missed this result. On the matched b=2 and b=3 cubes the row requirement was not refuted by the tested pins.
- **Largest column sum, budget 1/16.** Numerically refuted on the same four slabs by A. At 2.30 the smaller start-specific lower endpoint is 0.06626. The Wilson-drawn R and single-defect D pins did not give a qualifying excess in the resolved full-sum tests. On the matched b=2 and b=3 cubes the column requirement was not refuted by the tested pins.
- **Largest entry, budget 1/(16 b³).** Not refuted by the tested pins. Among all eligible local and full-entry tests, the largest smaller-start five-SE lower endpoint relative to its budget was 0.184, at beta 6. The beta 2.700, b=4 comparison is unresolved.

RESULT: The row and column requirements are numerically refuted on the tested b=1 three-site cubes. The entry requirement is not refuted by the tested pins. All three local witnesses fell from beta 2.30 to 2.60 at roughly fixed physical length. The 2.700 point failed the mixing rule. The calibrated infinite-cutoff condition (F) and (PUR-io) remain open.
