# Repo search

Row 2010, numerical guide at `339f61948`. Three Markdown/TeX searches of `origin/main`, `pr/10114`, `pr/10133`, `pr/10134` and `pr/10141` gave no hits. The terms covered G-BN, abar_G, gbn-guide, gbn-scan, two-neighbour recursion (both spellings), orbit-response estimator, conditional-mean and conditional spin scores, invariant loop response, held-out Wilson loops, and adversarial or held-out end pairs. The row-specific prior scan is absent. The November 8 digest covers earlier construction questions. The open registry has no matching owner.

- `library/gap-crux-after-bn-fable.md` §§4–5 defines the one-step response by the conditional spin score. Its decay conclusion also requires a separate base condition. `library/gap-crux-after-bn-check-astra62.md` §3 and its verdict retain the cylinder implication with a limsup correction. Neither gives a measured coupling threshold.
- `library/gap-gbn-guide-astra62.md` and `ym4d-gbn-guide/precision.tsv` give the method and fixed-end measurements. At 1.60 the best precision-run squares were 0.01690 (side 4, twist) and 0.004030 (side 6, equal noncommuting ends). Reuse the row 2008 experiments at those two cells.
- Sussman and Alpoge, with Claude and Codex, give common-frame coordinates and both neighbouring hopping factors in `YM4_sketch_500.tex`, GL13–14, lines 2456–2498, source snapshot identified by the lane as `31a47c543775`. See `library/sa-index/chunk-02.md`, rows 112–113. The outline and account index queries found no G-BN response estimate.

## Finding

The fixed rule first gives NO ROOM at beta 3.00. On the 4³ torus one rough pair gave 1.340, with five-SE interval [1.047, 1.669]. The largest upper endpoint at 2.60 was 0.718. At 2.30 the search over end pairs raised the held-out maximum on every size. The largest measured square fell as the side grew at every coupling.

## Plan

Extend the fixed-end scan to beta 2.0, 2.3, 2.6 and 3.0. At 1.60 and 2.3, select ends on training chains and measure them on fresh chains. Compare sides 4, 6 and, if feasible, 8. Freeze the protocol before production. ROOM requires every tested upper endpoint below 0.8. NO ROOM requires a lower endpoint above 1. All other cases are UNRESOLVED. These decisions describe finite numerical tests. They carry no proof weight.

## Protocol fixed before production

Use row 2008's Wilson link and two-spin heat baths, product round metric, 16 invariant loop sums and orthonormal end tangents. Each observation follows two joint sweeps. Estimate the first-end score with four more spin sweeps at fixed links. Use the same whitening cutoff and leading singular-vector fit. Write the signed test as r = 2 Cov(F,s)/sqrt(E|grad F|²), with the fitted loop F and unit score direction fixed from training. Its population square is a lower bound for (2 abar_G)².

Take 1,024 burn-in sweeps from each cold and hot start. Record 2,048 observations per training chain and 8,192 per fresh test chain. Use distinct reproducible seeds for each cell, end, split and start. At each new scan cell test the four row 2008 end types. Use sides 4, 6 and 8. Keep a side-8 case only if it fits the per-run wall limit. At 1.60 reuse the existing side-4 and side-6 fixed-end results, including controls. Run all four fixed ends on side 8.

At 1.60 and 2.30, for each side, fit 12 additional end pairs (IDs 4–15). They vary the winding angle, sheet angle, relative twist, placement of a centre defect, or noncommuting constant-link angle. They include nearby ends with distinct loop traces. Rank by the positive training singular value. Break ties by smaller ID. Freeze the two highest-ranked new pairs, their ends and both vectors before running either test. Save every candidate's training statistics. No test outcome can change the list.

For each held-out signed ratio take the larger delete-block jackknife SE from contiguous blocks of 32 and 64 within chains. Square the signed five-SE interval and include zero if it crosses zero. Compare the chains using five combined SE. Flag a flat control if its interval excludes zero. A consistent lower endpoint above 1 gives NO ROOM. A missing case, failed flat control or failed chain comparison precludes ROOM. Otherwise ROOM needs all upper endpoints below 0.8. Report the highest point estimate and the largest lower endpoint if they differ. These are pointwise intervals. Selection among the reported test results does not give simultaneous coverage.

Use one nice worker under the row 2008 machine lock, one BLAS thread, a 25 percent memory floor, a 2 GB RSS limit and a 1,100-second sampler limit. Store split block summaries and seeds under `ym4d-gbn-scan/`. Compare the tested maxima across sides without extrapolation.

## End pairs and run record

IDs 0–3 are flat, checkerboard twist against flat, two independent Wilson ends, and equal noncommuting ends. For IDs 4–11 and 14–15, set all links to one except the third-direction links on z=0. The table gives the two angles there, in radians about the third colour axis. Write p = (−1)^(x₁+x₂). For a band, the first entry applies at x₁ < L/2 and the second outside. The almost-central band changes the sign of the plaquette trace on its two boundaries. An exactly central first end would restore the conjugation symmetry that makes the score vanish.

| ID | First end | Second end |
|---:|---|---|
| 4 | π/2 | π/2 + 0.04 |
| 5 | π/2 | π |
| 6 | 0.90π | 0 |
| 7 | 1.30p | 1.30p + 0.04 |
| 8 | 0.80p | π |
| 9 | π/2 + 0.65p | π/2 − 0.65p |
| 10 | band (π − 0.22, 0.22) | band (π, 0) |
| 11 | band (π − 0.22, 0.22) | band (0, π) |
| 12 | all links, angle 1.28 about the axis of the link direction | all links, same axes, angle 1.30 |
| 13 | as in 12 | flat |
| 14 | 0.28 | π − 0.28 |
| 15 | π − 0.35 + 0.18p | 0.20p |

For ID 4 the two winding traces differ, although the seam angles differ by only 0.04. For ID 12 a plaquette has normalized trace 1 − 2 sin⁴(angle), so both ends have large holonomy and have distinct gauge orbits. The distance claim here concerns link angles.

Production acquired the shared numeric lock. The sampler checked its effective nice value (+15) after the system declined an additional priority change. `ym4d-gbn-scan/run.log` records both chain seeds, end seed, free-memory minimum, peak sampler RSS and wall time for each split.

The side-4 scan finished at all five couplings. On training data, ID 4 led both end searches. ID 5 ranked second at 1.60 and ID 9 at 2.30. Each received fresh test chains. These ranks use the signed training fit and do not enter the verdict.

The side-6 scan finished. At 2.30 the opposite-band pair (ID 11) led training, followed by ID 4. At 1.60 IDs 5 and 4 led. The first four side-8 training runs took 8.05–8.44 seconds each. Side 8 passed the initial time check and entered held-out sampling.

On side 8, training at 2.30 again selected IDs 11 and 4. The tests for both pairs finished. All side-8 runs through that coupling fit the wall limit.

## Reproduction

From `ym4d-gbn-scan/`, run `sh run.sh` to produce missing split archives on Darwin. Then run `sh reduce.sh` for the tables and the replay check. The launchers use the row 2008 lock implementation. The sampler includes the pinned row 2008 C++ source. The reducer calls its Python fit and jackknife functions. The training files retain one mean vector of sufficient statistics per start, the fitted vectors and the training response. The test files retain contiguous 32-observation block means of F, s, Fs and |grad F|² from each start. End generators and seed formulas are in `scan.cpp`.

## Strongest response by coupling and torus

Each row shows the largest held-out square and its pointwise five-SE interval. The last column takes the largest lower endpoint over all fits in the cell. It can select a more precise fit. Data from both row 2008 runs count at 1.60 on sides 4 and 6.

| Beta | Side | Winning end ID | Held-out square | Five-SE interval | Largest lower endpoint |
|---:|---:|---:|---:|---|---:|
| 1.60 | 4 | 4 | 0.04371 | [0.03594, 0.05224] | 0.03594 |
| 1.60 | 6 | 5 | 0.00473 | [0.00289, 0.00701] | 0.00299 |
| 1.60 | 8 | 3 | 0.00307 | [0.00191, 0.00451] | 0.00191 |
| 2.00 | 4 | 1 | 0.10673 | [0.08271, 0.13382] | 0.08271 |
| 2.00 | 6 | 1 | 0.03996 | [0.02899, 0.05268] | 0.02899 |
| 2.00 | 8 | 3 | 0.03370 | [0.02790, 0.04005] | 0.02790 |
| 2.30 | 4 | 4 | 0.36660 | [0.31511, 0.42198] | 0.31511 |
| 2.30 | 6 | 11 | 0.25122 | [0.17216, 0.34517] | 0.17216 |
| 2.30 | 8 | 11 | 0.15648 | [0.10013, 0.22536] | 0.10013 |
| 2.60 | 4 | 2 | 0.58376 | [0.46374, 0.71758] | 0.46374 |
| 2.60 | 6 | 1 | 0.06061 | [0.04294, 0.08132] | 0.04294 |
| 2.60 | 8 | 3 | 0.05005 | [0.04255, 0.05817] | 0.04255 |
| 3.00 | 4 | 2 | 1.33998 | [1.04679, 1.66932] | 1.04679 |
| 3.00 | 6 | 2 | 0.08190 | [0.06357, 0.10256] | 0.06357 |
| 3.00 | 8 | 3 | 0.06223 | [0.05249, 0.07280] | 0.05249 |

The only change of winner under the lower-endpoint ranking occurs at 1.60 on side 6. ID 5 gives the larger square. The row 2008 precision fit for ID 3 gives the higher lower endpoint, 0.002992.

## What the end search changed

| Beta | Side | Strongest original-family square | Strongest new-family square | Winning new end |
|---:|---:|---:|---:|---|
| 1.60 | 4 | 0.01690 | 0.04371 | Nearly equal winding angles (4) |
| 1.60 | 6 | 0.004178 | 0.004728 | Winding angle π/2 against π (5) |
| 1.60 | 8 | 0.003071 | 0.001610 | Alternating twist against π (8) |
| 2.30 | 4 | 0.14980 | 0.36660 | Nearly equal winding angles (4) |
| 2.30 | 6 | 0.05021 | 0.25122 | Opposite bands (11) |
| 2.30 | 8 | 0.04067 | 0.15648 | Opposite bands (11) |

At 1.60 the gain is clearest on side 4. On side 6 the intervals overlap. On side 8 the original equal noncommuting ends win. At 2.30 the search raises the held-out square by factors of 2.45, 5.00 and 3.85 as the side grows. The upper endpoint for every original-family fit at each size lies below the winning new pair's lower endpoint at that size. This comparison uses pointwise intervals. All three new winners mainly follow the spatially constant sum of third-direction winding lines. Its absolute cosine with the fitted loop in the training gradient metric is 0.998, 0.989 and 0.977, respectively.

## Volume and the crossing

At fixed beta the maxima decrease from side 4 to 6 to 8 in all five rows of the scan. At 2.30 the decrease is 0.367 to 0.251 to 0.156. The same opposite-band family wins on the two larger sizes. At 3.00 the drop is sharper, from 1.340 to 0.0819 to 0.0622. Only the 4³ rough pair crosses 1. Each rough pair is a separate frozen draw, and winding loops have length L. This scan gives no volume exponent or uniform upper bound. A single torus matters to a hypothesis that must hold on every tested torus.

For the crossing, the cold signed ratio was 1.11354 (SE 0.03763) and the hot ratio was 1.20085 (SE 0.03812). The difference was 1.63 combined SE. The pooled ratio was 1.15757 (SE 0.02689). Centering the covariance separately in each chain gives 1.15719. Using blocks of 256 as a sensitivity check gives SE 0.02772 and a squared lower endpoint of 1.038. The constant winding sum again has the largest absolute gradient cosine, 0.989. The rough end seed is 200004020, with the second end drawn at seed plus 131.

## Controls and coverage

All 124 training fits and 64 new held-out tests finished. The six searches ranked 72 new end-pair candidates and tested 12 of them. The largest hot–cold difference among all 80 tests, including 16 reused tests, was 2.714 combined SE. Every flat-control interval contained zero. The largest absolute signed flat response was 1.522 SE. Peak sampled sampler RSS was 4,243,456 bytes. The minimum sampled free memory was 29 percent. The longest sampling split took 28.44 seconds. The sampling and reduction locks were released.

The reducer reconstructed all 124 training fits and recomputed all 64 new test SEs from the scalar moments. At beta 2.30 on side 4, ID 4, a replay of the first cold test block used the full gradient and score matrices. The largest difference from the four stored moments was 2.23 × 10⁻¹⁶. A separate finite difference of all fitted-loop link coordinates checked the gradient energy to 3.40 × 10⁻¹¹. A finite difference of the first-end hopping action checked the projected score to 8.90 × 10⁻¹¹. These checks use floating point. See `ym4d-gbn-scan/checks.log`.

## Verdict per coupling

| Beta | Tests | Largest lower endpoint | Largest upper endpoint | Verdict |
|---:|---:|---:|---:|---|
| 1.60 | 26 | 0.03594 | 0.05224 | ROOM |
| 2.00 | 12 | 0.08271 | 0.13382 | ROOM |
| 2.30 | 18 | 0.31511 | 0.42198 | ROOM |
| 2.60 | 12 | 0.46374 | 0.71758 | ROOM |
| 3.00 | 12 | 1.04679 | 1.66932 | NO ROOM |

The scan locates a change of verdict between two tested couplings. The end families differ across couplings, and the experiment does not locate a critical beta. The interval endpoints apply to the fitted directions. The supremum over ends and invariant functions and the separate base condition remain open.

RESULT: ROOM at 1.60, 2.00, 2.30 and 2.60. NO ROOM at 3.00 from one rough pair on the 4³ torus. The adversarial search raised the 2.30 response on every size. Numerical guide only. No proof step or status change.
