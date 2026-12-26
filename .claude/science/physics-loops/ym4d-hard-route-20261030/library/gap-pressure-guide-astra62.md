## Repo search

Row 2058, GUIDE at source revision `0fae7ffd8`. The lead's November 8 digest searched main and PRs 10114, 10133, 10134 and 10141. It concerns earlier targets. The December 1 brief names row 2054 as the direct source. Row 2051 measured a marked action at stronger coupling. Row 2057 checks the implications. The target-specific prior file is absent. The open registry has no entry under the unmarked-pressure or interacting-remainder names.

All numbers in this note are research guides and carry zero proof weight. On main, I checked the finite-clock Villain note (79–94), massive Wilson-loop curvature note (120–145) and twist port (73–75, 103–109) identified in row 2054. Their objects are finite abelian links, a noncompact Dirichlet field and a twist transfer with wrapping inputs, respectively. None supplies this pressure contrast.

The closest hits are [row 2054, (P) and (12)](gap-actionA-astra62.md) and the [marked-action GUIDE](gap-actionA-guide-astra62.md). The first gives the filter and the interpolation identity. The second supplies the heat bath, start check and a warning at 2.2. Neither measures the signed magnetic remainder. The digest's covariance and nonwrapping results concern different objects. Its search predates this filter. I checked the PR hits identified by row 2054. In 10114 and 10133, PROBABILITY_SENSITIVE_RETURN_ASTRA 515–518 needs all-order traces and LOCOP 51–61 assumes a nonwrapping container. In 10134, upper-chain 343–348 admits a physical-volume error. In 10141, in1 205–216 imports a label sum. These supply no four-box measurement. FIRST-PASSAGE-OFFSETS in the registry concerns comparison of stopping depths. The pinned source has no row 2057 result.

Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, supply the Haar convention (CA-I 405–421, 452–480) and constant-source shift (outline 384–392). CA-I 56424–56448 makes first passage conditional. Outline 32184–32198 retains matching and torus floors. The outline index, its obligations and the CA 4.19 index point to these distinctions. The pressure filter and magnetic subtraction here come from row 2054.

## Target and frozen protocol

Use the Wilson weight exp(−βA) on a periodic four-cube. Each of its six plaquettes per site enters once with action one minus its normalized trace. Let D denote the signed four-box sum with sides (Ln,n,LM,M) and coefficients (1,−1,−w,w), w=(n/M)⁴. Write V for the ordinary full-action variance on one box and S=D V. The constant Bernstein tail k=0 is exactly 1 at any required degree. Its exact-curvature residual is R=S+H, with H=3d/u³, d=11 log(L)/(3π²), a=3d/(2u). Fix u=16 throughout (proxy x=1/4). Record S as well so other fixed u can be inspected without resampling.

For k=0, (P) implies |R| ≤ (a/32)G∞ + η + C₃ε. Row 2054 fixes η=a j*/256, j* ≤ G∞, C₃ε ≤ η/3ᴺ, N≥1. The positive kernel has G∞≤1/(4u²). Thus a conservative necessary ceiling is H times (1/8)(1/32+1/256+1/768) = 7H/1536. This ceiling includes forward-difference and slack errors. The absolute residual for one filter, less its allowed errors, gives a lower witness for the largest violation. An excess can reject the finite proxy. A value below the ceiling cannot certify even the original finite grid. Monte Carlo intervals themselves are statistical estimates.

Use L=2 with (n,M)=(2,3) and (3,4), hence sides (4,2,6,3) and (6,3,8,4). Use β=16,64,256 (g₀=1/√β in the cited convention). The choices increase the bare coefficient by factors of four and change the four volumes at each coefficient. The physical sequence has odd L≥13, t=s or qs, s=2Lᵐ, q=Lⁱ≥256, n=tLᴷ, M=2L^(6K+r), r least with Lʳ≥1+β_K. Fixed u_t comes from the first-passage calibration. Its β_K grows on the scale K log L. Even for K=0 and t=26, Ln≥338. Four double-quaternion links per site on that cube alone need over 1.6 TB. The machine has 16 GiB. The proxy preserves bulk cancellation and the sign of each slot. It misses both calibrated sides, the auxiliary hierarchy and the scale ordering β_K ≪ n. No finite box here is a known index of the tail.

**Signed measurement.** For λ=0 and 1/2, put p=1−λ, Dλ=A_e+λA_m and Fλ(B)=log Z(B,λB). Taylor expansion in the magnetic coefficient from λB to B gives the finite identity
$$
 I_λ''(B)=2\mathcal D\{J_λ''(B)-V(B)\},\quad
 J_λ=F_λ-pB\langle A_m\rangle_λ+(pB)^2\operatorname{Var}_λ(A_m)/2 .
$$
Iλ is row 2054's integral (12) restricted to λ≤v≤1, with its original weight. Keep λ fixed when differentiating. λ=0 measures the full signed interacting remainder. λ=1/2 isolates its upper half. Neither partial sign alone bounds (P). The endpoint −2S equals the full remainder minus twice the electric bracket contrast. Only on the required tail does row 2054 give I₀''=−2S+o(1). Measure the finite bracket itself.

For λ=1/2 let X=B Dλ and Y=B A_m, each centered by any constant, and κᵢⱼ be the joint cumulant with i copies of X and j of Y. Then B²Jλ''=κ₂₀+2pκ₁₁−pκ₂₁+p²(κ₀₂−2κ₁₂+κ₂₂/2). At zero magnetic coupling a central flip of one spatial edge and all its time translates preserves the action. Different spatial plaquette footprints have zero cross mean after these flips (including side 2, with directed positive links). Group traces over all times at each spatial plaquette and sum the squares to get Z. Then E Z=Var(A_m), E A_m=3b⁴ exactly. With X=B A_e one obtains J₀''=Var(X)/B²+E Z−2 Cov(Z,X)+κ(Z,X,X)/2. This keeps the finite-volume terms and avoids differencing two noisy free energies at nearby couplings.

**Sampling and decisions fixed before production.** Each (side, β, λ) has independent identity and Haar starts; each start has two independently seeded chains, discovery and held-out. Use λ=1, 1/2, 0. Each cycle uses one heat bath and one overrelaxation sweep. Burn 1024 cycles, then take 4096 cycles for sides ≤6 and 2048 for side 8. Record consecutive blocks of 16 measurements, enough to recompute centered joint moments. Keep the full statistics in each block. All chains run serially, nice +10, one BLAS thread, start at ≥50% free memory, stop below 40%, RSS cap 2 GB, timer 18 min. If a chain times out leave that cell incomplete. No substitution of small volumes or post hoc choice of u.

Use delete-block jackknife estimates for variance and joint-cumulant bias and SE, with 8, 16 and 32 contiguous equal blocks per chain. Use the 16-block bias-corrected estimate and the largest SE over the three sizes. Propagate independent boxes and chains in quadrature, preserving the same isotropic S in each remainder. Report the equal-weight pooled result and its five-SE interval. A five-SE discrepancy between disjoint starts or halves (using their difference SE), or a discrepancy of the same size in mean action or mean squared winding for a contributing cell, flags that observable on that geometry. Check means separately at each field/box. Require each start and each half separately to clear the same side of a threshold before calling a direction. Report an interval crossing the target or a failed gate as unresolved. These are marginal GUIDE intervals with no simultaneous coverage claim.

Null: generate independent Haar links at β=0 on each side. The total action has mean 6b⁴ and variance 6b⁴/4 (a distinct plaquette has an unpaired Haar edge). Its signed variance contrast is zero. Require single-box means and variances and both zero contrasts within five SE. Also run the purely algebraic zero with identical slots. For the signed integral report its sign when the same gates pass, and compare I₀'' with the positive center 2H. Agreement would still leave the other filters, calibration and both tail limits open.

### Pre-production addition while the lock was occupied

Row 2056 held the shared numeric lock on the first attempt. No sample had been drawn. Add β=1024 (g₀=1/32) at the same boxes, starts, lengths and gates. At fixed box the typical curvature falls as β⁻², while the specified pole H stays fixed. This fourth point gains absolute resolution at the cost of slower movement between flat connections. A winding discrepancy still vetoes a call. Run the weakest point first after the Haar null. Diagnostics use the mean of Dλ and the winding mean. Also show the ordinary magnetic mean as a supplementary mixing diagnostic.

**Secondary signed test, fixed with no production files present.** A point derivative of the electric bracket uses a noisy third moment. Also measure the average of Iλ'' against a nonnegative triangular weight. Use the adjacent triples (16,64,256) and (64,256,1024). For B₁<B₂<B₃ let Kf be twice the difference of the right and left secant slopes divided by B₃−B₁. This is a weighted average of f'' with mass one. The peak of the weight is 2/(B₃−B₁). Split Jλ=Fλ+Gλ where Gλ is the explicit mean and variance term above. At each knot measure Gλ, using Z for the electric variance. There is no integration mesh.

Convexity gives 0≤KFλ≤Uλ=2(⟨Dλ⟩₁−⟨Dλ⟩₃)/(B₃−B₁), with isotropic U₁ defined the same way. Thus on a single box K(Jλ−F₁) lies between KGλ−U₁ and KGλ+Uλ. Multiply both endpoints by twice each signed box weight and reverse their order for a negative weight. Add the four intervals. Estimate each endpoint with its covariances inside each chain and apply the same five-SE rules and start/half gates. A positive lower endpoint or negative upper endpoint locates the sign of this *average*. The gap between these endpoints comes from convexity. It persists with infinite samples. This test can localize a finite magnetic response even if the point derivative is noisy. It gives no bound on (P) at a specified first passage.

**Nonconstant filters, fixed before sampling.** Also use each adjacent pair of planned bare coefficients B and 4B. Take T from row 2049 (1), W=2Σb⁴ and C=49−4log(8/(3π³))+3log(π^(5/2)/2). For each geometry set τ=1/(1+T), j the nearest integer to 3B/τ, y=jτ, and δ=y−3B. This puts the observable on the actual surrogate source grid. The coefficients of xʲ in the degree-N Bernstein basis are (i choose j)/(N choose j), increasing from zero to one. Their successive differences express xʲ as a convex combination of the required tails. Here j≤N since row 2054 gives N≥[18W²/(2τη)]², η≤aG∞/256 and τ<1. Thus (P) bounds |R(y)| by (a/32) min(G∞,1/(2y²)) + (4/3)η; the second estimate on the transform follows from g(r)≤r/2. Use G∞≤1/(4u²) in both terms. Each positive excess is a lower witness for a filter violation. Passing these three projections on an accessible family still supplies no upper bound over the filters.

Use the independent isotropic chains at 4B. Within each chain tilt by exp(−δA) and form the normalized weighted variance. Center A by its first recorded value before the exponent and square. Both operations leave the population ratio unchanged. Store weight, weighted energy, weighted square and squared weight in each block for both geometries. Apply the same jackknife, split and null rules; report the minimum importance effective fraction (mean weight)²/mean squared weight over the cells. It tests the small extra source shift only. It does not measure Markov chain independence.

## Reproduction and checks

The sampler reuses the quaternion Wilson heat bath, reflected staple sweep and winding observable from the pinned lane. Direction 0 is time. In the electric run only plaquettes containing direction 0 enter the weight. The winding observable is the mean square normalized straight winding trace over all four directions and transverse base sites. It is center-even. A frozen center sign alone cannot change it. Each seed is 205800000 + 10000β + 1000(2λ) + 10b + 2(hot) + held. In a Haar null cycle every link is redrawn, so a null start needs no burn.

The archive keeps 32 consecutive batch means per chain, formed from the recorded 16-cycle blocks. They preserve all three jackknife partitions. For the partial-field formulas, a separate six-state finite law has paired magnetic energies about one at each electric energy. The verification script integrates its third magnetic cumulant over v, then differences that integral in B. It compares this path with the endpoint moment estimator for λ=0 and 1/2. This is a floating-point implementation check.

From the checkout root, set `job=.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-pressure-guide`. To replay the tables, use a fresh directory:

```sh
scratch=$(mktemp -d /tmp/sa-gap-pressure-replay.XXXXXX)
sh "$job/analysis.sh" "$scratch" "$job/block-means.npz" "$scratch/summary"
```

To regenerate chains, use another fresh scratch directory and run `sh "$job/run.sh" "$scratch" "$scratch/output"`. Both scripts take the shared numeric lock. The older lock helper comes from the repository at `fc5a83f78:scripts/automation_lock.py`.

## Production record

At 2026-12-01 19:46 UTC, row 2056 still held the numeric lock. The output prefix above this heading (excluding the additional blank line before the heading) had SHA-256 `8e3183121813da41cea3f92d9a70ebeea8b06950b6173c2522f9c14134a0e4be`. At that point the sampler had produced zero chains.

The machine granted row 2056 a second lease at 19:57 UTC. At 20:13 UTC no pressure sample existed. The worker remained queued with the same protocol and a sampling deadline of 22:05 UTC, inside the three-hour ceiling.

**Time contingency, set at 21:13 UTC while the second lease was still active.** If the lock first clears with less than 20 minutes left for sampling, use 512 burn cycles and 512 recorded cycles per Wilson chain, and 512 independent Haar fields per null chain. Keep all four independent seeds per cell and 8/16/32-block errors. Run the complete null, then the smaller geometry at 1024, 256, 64 and 16 before the side-8 additions. Mark incomplete geometries and windows as skipped. The reduced count trades resolution for a complete signed comparison within the ceiling. The trigger uses time at acquisition, before any pressure result.

The pressure job acquired the shared lease at 21:30:28 UTC. About 34 minutes remained before the sampling deadline, so the primary lengths applied. The 20 Haar chains completed before the Wilson runs.

**Independent longer run at the weakest coupling.** Frozen separately at 21:31–21:33 UTC, after primary sampling began and before opening any primary samples or estimates. Timing alone showed room for a second run. Repeat β=1024 on all five sides, all three fields and all four start/holdout combinations. Add 500,000,000 to each seed. Burn 8192 cycles, record 16,384, and use fresh Haar controls at the primary null lengths. Use the identical gates and fixed u. Keep the primary decision separate. Call a finding replicated only if both runs make the same call and their pooled estimates agree within five combined SE. The repeat can also test the shifted filter based at 256. It has no three-knot window. Skip it if a new lock cannot be obtained by 21:47 UTC; stop its sampling by 22:05 UTC.

All 260 primary chains wrote their block records. After the last chain, a shell parse error stopped the primary wrapper before compaction. I had edited the wrapper while it ran to add the separate repeat mode. All 260 gzip records and timing rows were present. The on-disk wrapper passed a fresh shell syntax check. Table recovery uses these saved primary records under the same lock. The repeat acquired its own lease at 21:37:16 UTC.

The repeat can be regenerated with `sh "$job/run.sh" "$scratch" "$scratch/output" repeat` in a fresh directory. Its archived tables replay with `sh "$job/analysis.sh" "$scratch" "$job/repeat/block-means.npz" "$scratch/summary" --partial`. Here `--partial` selects the cells in the repeat design.

**Targeted confirmation, selected after the first two results.** The primary data locate one negative signed window, and the longer run locates one positive constant-filter excess. At 21:49 UTC, before drawing the new data, freeze the following confirmation on (n,M)=(2,3). Use fresh Haar controls at all five sides. At β=16,64,256 repeat all three fields on sides 2,3,4,6, with 4096 burn and 8192 recorded cycles. At 1024 repeat only the isotropic field on those four sides, with 8192 burn and 16,384 records. Add 600,000,000 to every base seed. Confirm the negative full window (16,64,256) and the longer run's positive 1024 residual only if each fresh result independently clears its original five-SE rules and its pooled estimate agrees with the corresponding earlier estimate within five combined SE (compare both window endpoints). Also record the upper-half window. Do not pool old and new chains. This selection is follow-up to observed data. It cannot retroactively pass a failed primary gate. Start by 21:52 and stop sampling by 22:02 UTC.

## Measurements

**Pressure.** In the proxy, the required center for S is −0.00018860728. The conservative ceiling for |S+H| is 0.00000085954. The table gives signed variance contrasts, before adding H. Every uncertainty is five SE. A winding flag overrides the numerical interval.

| β | S on (n,M)=(2,3) | S on (3,4) |
|---:|---:|---:|
| 16 | −0.10205 ± 0.41163 | +0.20139 ± 2.5333 |
| 64 | −0.0036634 ± 0.023313 | +0.028995 ± 0.14785 |
| 256 | +0.00003513 ± 0.001568 | −0.0008446 ± 0.009642, winding flag |
| 1024 | −0.00001270 ± 0.00009959, winding flag | +0.00000269 ± 0.00058053, winding flag |
| 1024, longer run | −0.00001699 ± 0.00004803 | −0.00001043 ± 0.00024601 |

In the longer run, the smaller geometry gives **R=+0.00017162 ± 0.00004803**. Its five-SE lower endpoint is 0.00012359. The separate lower endpoints are 0.00010330 (cold), 0.00010429 (hot), 0.00009772 (first) and 0.00010979 (held-out). Each exceeds the ceiling. The largest required split discrepancy here is 2.04 SE. This is a finite GUIDE rejection at fixed u=16. The shorter primary chains at this point failed the winding gate (b=3 at 5.53 SE and b=6 at 5.33 SE), and their held-out interval reached the allowed band. Thus the original primary/longer pair fails the joint replication rule. The larger geometry gives no pressure decision even with the longer runs.

No nonconstant filter separated from its envelope. In the primary pairs the shifts are approximately 48, 192 and 768. On the smaller geometry the respective residuals are −0.003661 ± 0.023313, +0.00003521 ± 0.001568, and −0.00001270 ± 0.00009959; the last has the winding flag. The ceilings are 2.8651×10⁻⁷, 1.3302×10⁻⁷ and 1.2343×10⁻⁷. The minimum importance effective fraction exceeds 0.99999999999. The loss of resolution comes from the four variance estimates, not from a large source reweight. The archive gives each exact proxy grid index and shift. [Pressure, primary](../ym4d-pressure-guide/summary/results.csv) · [Shifted projections](../ym4d-pressure-guide/summary/shifted.csv) · [Longer-run splits](../ym4d-pressure-guide/repeat/summary/splits.csv)

**Signed interacting remainder.** The full integral and its upper magnetic half give different information. At fixed β all eight primary point estimates of the full I₀'' and of the upper I½'' leave the sign open. For example, on (2,3) at 16 they are +5098 ± 10990 and −307 ± 1335, respectively. At 1024 the longer run gives −533 ± 6539 and +0.0138 ± 0.1649. The required tail center for the full derivative is 2H=0.00037721 in the proxy normalization. Even the improved point estimates lack that resolution.

The triangular average across the three bare couplings resolves a sign. The following intervals include the convexity gap and five SE outward on each endpoint. They describe averages in B with a peak at the middle knot. The field interval selects v in row 2054 (12).

| B knots | (n,M) | Full v∈[0,1] | Upper v∈[1/2,1] | Decision |
|---|---|---:|---:|---|
| 16, 64, 256 | (2,3) | [−770.81, −708.21] | [−2.432, +2.441] | Negative full average. Upper-half sign unresolved. |
| 16, 64, 256 | (3,4) | [−3904, −3594] | [−12.38, +12.35] | Winding flag at 256. |
| 64, 256, 1024 | (2,3) | [−801.12, −703.86] | [−0.151, +0.151] | Winding flag at 1024. |
| 64, 256, 1024 | (3,4) | [−3978, −3480] | [−0.762, +0.762] | Winding flag at 256 and 1024. |

On the first line the two full-window endpoint estimates are −741.75 and −737.27, each with five SE of 29.05. Their gap of about 4.48 comes from the pressure secant bounds. The least negative five-SE upper endpoint over the two starts and the two halves is −688.51. The upper magnetic half is far too small to account for this full-window response. Subtracting the two outward intervals puts the lower magnetic half within approximately [−773.3, −705.7] on those same marginal intervals. This subtraction supplies no pointwise sign in v or B. In particular, it does not locate the response relative to the tail's shrinking electric strip. [Window endpoints](../ym4d-pressure-guide/summary/windows.csv) · [Window splits](../ym4d-pressure-guide/summary/window_splits.csv)

**Checks.** The primary sample has 958,464 recorded fields in 260 chains. The longer sample has 1,056,768 in 80 chains. Their largest Haar discrepancies are 1.13 and 2.13 SE, respectively (rounded up). Both signed Haar contrasts pass in each run. The largest primary winding discrepancy is 11.86 SE at isotropic β=1024, b=8. In the longer run the largest required split on the larger geometry is 4.91 SE. The six-state integral check agrees with the moment formula to 1.7×10⁻¹⁰ at λ=0 and 8.3×10⁻¹¹ at λ=1/2. The longest primary chain took 4.90 s and the longest repeat took 39.14 s. Minimum free memory was 63% and 62%, respectively.

The first recovery attempt found a scratch formatter named `inspect.py` on Python's import path. Renaming it restored the standard module. Recovery then built the primary archive and tables from all saved records. Reanalysis from the original 16-cycle blocks gives the same decisions as the compact archive. Across all numeric table cells the largest difference divided by max(1,|old|,|new|) was 2.60×10⁻⁸. [Haar controls](../ym4d-pressure-guide/summary/null.csv) · [Integral check](../ym4d-pressure-guide/summary/fixture.csv) · [Timing and memory](../ym4d-pressure-guide/timing.csv)

## Fresh confirmation

Both selected findings repeated on the smaller geometry. The pressure comparison uses the two runs with 8192 burn cycles at 1024. The window comparison uses two runs with independent seeds at 16, 64 and 256. These are sampling replications. They share the Wilson updater.

| Readout on sides (4,2,6,3) | Earlier eligible run | Fresh confirmation | Difference |
|---|---:|---:|---:|
| Constant-filter residual at β=1024 | +0.00017162 ± 0.00004803 | **+0.00017847 ± 0.00004785** | 0.51 combined SE |
| Lower endpoint of full magnetic window | −741.75 ± 29.05 | −747.63 ± 22.43 | 0.81 combined SE |
| Upper endpoint of full magnetic window | −737.27 ± 29.05 | −743.15 ± 22.43 | 0.81 combined SE |

The new residual has a pooled five-SE lower endpoint of 0.00013062. The least lower endpoint among the new starts and halves is 0.00009248 (cold); the held-out half gives 0.00011568. Both exceed the proxy ceiling of 0.00000085954. The largest required split discrepancy is 2.62 SE. On this geometry S is much closer to zero than the required −H.

For the full magnetic window, the new conservative interval with statistical errors is **[−770.07, −720.72]**. The least negative upper endpoint over the starts and halves is −706.73. The upper magnetic half lies within [−2.435, +2.432] on this test and its sign stays open. The largest required split discrepancy for these windows is 2.73 SE. The new point estimates at 16, 64 and 256 still span zero. Thus the resolved negative quantity is a coupling average over the interacting remainder. On these finite boxes the electric bracket in (12) must be kept when relating that remainder to the pressure.

The confirmation ran 180 chains, recorded 1,515,520 fields, took at most 12.54 s per chain and kept at least 62% memory free. Its largest Haar discrepancy was 2.35 SE (rounded up). Across the three campaigns there were 520 chains and 3,530,752 measurements. Each archive is below 1.2 MiB and contains batch means only. [Confirmation pressure splits](../ym4d-pressure-guide/confirm/summary/splits.csv) · [Confirmation signed window](../ym4d-pressure-guide/confirm/summary/windows.csv) · [Confirmation null](../ym4d-pressure-guide/confirm/summary/null.csv)

A second implementation reads the 32 batches directly. For the constant filter it adds the variance of the 16 group means divided by 16 to the plug-in variance of the scaled energy, then divides by β². For the electric-window endpoints it sums the flip-square and energy means with their secant coefficients before computing the batch errors. Against the production tables the largest mean difference was below 9×10⁻¹². This checks arithmetic on shared data. The final sampler reproduced a hot held-out side-2 chain byte for byte in each mode. The replay commands reproduced every generated analysis table byte for byte in all three campaigns. To regenerate the confirmation select `confirm` as the last sampler argument. Its table replay uses `--partial` as for the longer run. [Direct readout check](../ym4d-pressure-guide/check_readouts.py) · [Check values](../ym4d-pressure-guide/summary/readout-check.csv) · [Sampler and analysis](../ym4d-pressure-guide/)

## Verdict

**The finite proxy fails its constant-filter pressure test at β=1024, u=16 on (4,2,6,3).** Two long runs clear the necessary ceiling on cold, hot and held-out data. The larger four-box geometry and the tested positive shifts give no rejection. A small projected residual cannot confirm (P).

**The full signed magnetic remainder has a negative triangular average at knots 16, 64 and 256 on the smaller geometry.** Fresh chains reproduce it. The upper half in the magnetic coupling has too little magnitude to account for it. The pointwise sign remains unresolved. The tail in row 2054 sends both physical sides and the much larger auxiliary sides to infinity with a calibrated bare coupling. None of these boxes realizes that hierarchy. The first-passage pressure input, its signed pointwise remainder, (A), and the weak-side step stay open. Nothing here is a proof step or changes scientific status.

RESULT: GUIDE only. At β=1024 on (4,2,6,3), the confirmed residual is +0.00017847 ± 0.00004785 (five SE), above the necessary ceiling 0.00000085954. The full magnetic window average on the same geometry is negative, with confirmation interval [−770.07, −720.72]. The pointwise remainder and (P) on the required first-passage tail are unresolved.
