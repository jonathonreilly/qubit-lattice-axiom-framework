## Repo search

FINISH row 2012. Numerical guide at `d929997be`. Search of Markdown and TeX on `origin/main`, `pr/10114`, `pr/10133`, `pr/10134` and `pr/10141` used G-BN, abar_G, gbn-adv, opposite bands, adversarial end and cross-entropy search. The sole file hit on each ref was `docs/ADMISSIBILITY_RULE_A_FREE_WALKER_NEVER_EMITS_OR_ABSORBS_ONE_OF_THE_MEMBERS_TRAVELLING_DISTURBANCES_ITS_ENERGIES_STAY_INSIDE_THE_MEMBERS_CONE_BOUNDED_THEOREM_NOTE_2026-09-25.md:57`. It gives a free-walker energy sum for opposite bands. The bands here are regions of end links on a spatial torus. A search outside this lane in the pinned checkout found no target hit. The row-specific prior note is absent. The November 8 search digest covers earlier construction targets. No matching owner appeared in `library/open-registry.md`.

- Sussman and Alpoge, with Claude and Codex, give the common vertex action in GL13 and the two hopping factors times the spatial weight in GL14. See `library/sa-index/chunk-02.md`, rows 112–113, and `YM4_sketch_500.tex`, lines 2456–2498, supplied snapshot 31a47c543775. Searches for the response and end search in the outline and account indices gave no matching estimate.
- `library/gap-crux-after-bn-fable.md`, §§4–5, defines the one-step end gradient as the covariance with the conditional spin score. Theorem G-BN requires both an end supremum below 1/2 and a separate base bound.
- `library/gap-gbn-guide-astra62.md` gives the Wilson and site-spin updates, tangent metric, loop fit, fresh-chain null check and two block lengths. At 51/50 the strongest side-4 precision estimate was 0.00007309.
- `library/gap-gbn-scan-astra62.md` tests a fixed menu. At 2.00 its maxima on sides 4, 6 and 8 were 0.10673, 0.03996 and 0.03370. At 2.30 they were 0.36660, 0.25122 and 0.15648. Nearly equal winding angles won at side 4. Opposite bands won at 6 and 8. We reuse those measurements for comparison.

## Finding

The largest measured square is 0.55272 at beta 2.30 on side 4. Its five-SE upper endpoint is 0.66488. All three couplings have ROOM under the fixed rule. Only beta 2.00 gives a resolved decrease at each step from side 4 to 10.

## Protocol fixed before production

At each beta (51/50, 2.00, 2.30) and side (4, 6, 8, then 10 if feasible), search the two ends jointly. Each end has five real parameters. On the third-direction seam, set the angle to a constant plus a half-torus band, a transverse checkerboard and a cosine. A fifth coefficient sets a smooth periodic bulk field about noncommuting colour axes. A jump of pi across the band inserts centre flux at its two boundaries. Include the exact nearly equal winding, opposite-band and alternating-twist pairs of row 2010. Include a bulk-field seed. Freeze all seeds and all budgets in the runner.

Use three generations of 12 pairs in each cell. Start near the seed families. Fit a diagonal Gaussian to the best four per generation (cross-entropy method). Keep a variance floor and a component around old elites so that distinct families can survive. Rank by cross-prediction on cold and hot training chains: learn the invariant loop and unit tangent on one start, measure the signed ratio on the other, then swap and average. Refit the best four distinct search candidates and the three mandatory seam seeds (take the union) on fresh longer training chains. Select the best two by this same cross-prediction rule with candidate ID as tiebreaker. Fit final vectors on the pooled refit chains. Freeze both ends and vectors before opening any test for that cell. Fit a separate unit-flat null control.

Use the 16 previous loop sums. Add the winding trace weighted by the band sign, the sum of squared winding traces, the plaquette trace summed on a band boundary, and the winding trace at one transverse site. Use the gradient metric for the full linear combination. Fit its cross-covariance with the first-end spin score over orthonormal directions. Include variations of the end angles. Training, refitting, held-out sampling and proposal draws use disjoint streams. The screen uses 256 burn-in sweeps and 512 observations per start. The refit uses 1,024 and 2,048. The test uses 1,024 and 8,192 (16,384 observations at 51/50). Each observation follows two full sweeps and averages four extra first-end spin sweeps.

For frozen loop F and unit tangent v, measure r = 2 Cov(F,s_v)/sqrt(E|grad F|²). Its population square is a lower bound for (2 abar_G)² on this torus. Use the larger delete-block jackknife SE from 32 and 64 consecutive observations within each chain. Square the interval r ± 5 SE, including zero when the interval crosses it. A difference above five combined SE flags the two starts. A flat interval that excludes zero also flags the cell. Report pointwise intervals. A consistent lower endpoint above 1 gives NO ROOM. ROOM requires complete eligible cells, all controls and chain checks to pass, and every upper endpoint below 0.8. Otherwise give UNRESOLVED. Apply this rule to the new fits. Report the earlier maxima separately.

For volume, report the point order of the larger of the two held-out optimizer squares at each side. Also form the range [largest lower endpoint, largest upper endpoint] over those two fits. Call an adjacent decrease or increase resolved only if the ranges are disjoint in that order. Overlap leaves the direction unresolved. Equal point values count as flat. No inference to a supremum or infinite volume follows.

Acquire the row 2008 machine lock. Use a single nice numerical worker and one BLAS thread. Sample system free memory at least every two seconds during sampling. Stop below 25 percent or at 2 GB sampler RSS. Cap each numerical split at 1,100 seconds. Project side-10 test cost from the corresponding side-8 time times (10/8)^3 with a 25 percent margin. Include a side-10 cell if the projection is below 1,100 seconds and enforce the same cap on each actual split. Keep the end parameters, seeds, fits, chain summaries and test blocks under `ym4d-gbn-adv/`.

## Production record

The second search on the five refs used two-neighbour recursion (both spellings), orbit-response estimator, conditional spin score, invariant loop response, centre-vortex optimisation or response, and held-out end pairs. It returned no hits. The runner acquired the same machine lock as row 2008. Its first sampler reported effective nice +15. The launcher's request for a further change in niceness was denied. The original gradient and gauge check and the additional loop and end-angle checks passed on side 4. The side-10 build widens both fixed winding-path buffers from row 2008 before compilation.

All three side-4 cells finished. The frozen pairs at 2.30 were adaptive candidates 18 and 30. At 2.00 they were the original alternating twist and candidate 22. At 51/50 they were the original near-winding and alternating-twist pairs. Training ranks play no part in the threshold test.

## How to recover a selected pair

Use the ten columns at the right of `ym4d-gbn-adv/training.tsv`. For each end let (m,b,t,c,u) be its five entries. With transverse coordinates i,j and axial coordinate k, the seam angle on k=0 is m + b B(i) + t (−1)^(i+j) + c cos(2πi/L). B is +1 on the first half of the torus and −1 on the second. In direction a, the bulk link rotates about colour axis a by u[1 + 0.3 sin(2π x_(a+1)/L)], with cyclic axis order. On the seam, left-multiply the third-direction link by the seam rotation about colour axis three. The paired band boundaries carry centre flux when the angle jumps by π.

Candidates 0, 1 and 2 reproduce row 2010 IDs 4, 11 and 9. Candidates 3–5 seed a smooth bulk field, a cosine seam with bulk field, and an exact centre band. Candidates 6–11 perturb these six seeds. For each of the next two generations six proposals use the four elites' coordinate means and standard deviations. Six perturb individual elites with 0.55 times those widths. The width floor in each coordinate is 0.22 times its starting width. The refit keeps independent training data for each candidate. Test 99 is the flat control.

From `ym4d-gbn-adv/`, run `sh run.sh` on Darwin to fill missing archives and rebuild the tables under the shared lock. The sampler includes row 2008's link update, spin update, score and original loop derivatives. The new code checks the extra loop derivatives by finite differences, all loop values by a site gauge change, and all five end derivatives against finite differences. Each archive records the first chain seed. The hot chain uses that seed plus one. The freeze file for each cell names both finalists.

The three side-6 cells finished. At 2.30 the refit kept the exact opposite-band seed and candidate 22. At 2.00 it kept the near-winding and alternating-twist seeds. At 51/50 it kept candidates 9 and 30. On side 8 at 2.30 all three fresh test splits finished below the time cap.

All nine cells through side 8 finished. The longest side-8 test took 49.62 seconds at 51/50, 27.88 seconds at 2.00 and 28.48 seconds at 2.30. All three projections admit side 10. The first side-10 original and added checks gave maximum residuals of 1.25 × 10⁻⁹ and 1.44 × 10⁻¹⁰.

The side-10 searches froze IDs 1 and 22 at 2.30, 16 and 14 at 2.00, and 0 and 4 at 51/50. All 432 short candidate fits are on disk. The last cell uses twice as many held-out observations per start as the two stronger couplings.

## Strongest held-out responses

Each row gives the larger square from the two frozen finalists. The interval belongs to that fit. The previous column gives the largest earlier held-out point estimate at the same coupling and size, including the shorter row 2008 run. A dash means no earlier cell. IDs are local to a cell.

| Beta | Side | ID | Response squared | Pointwise five-SE interval | Previous |
|---:|---:|---:|---:|---|---:|
| 51/50 | 4 | 0 | 0.00007083 | [0.00001528, 0.00016700] | 0.00007309 |
| 51/50 | 6 | 30 | 0.00002025 | [0.000000195, 0.00007322] | 0.00008217 |
| 51/50 | 8 | 3 | 0.00000764 | [0, 0.00004884] | — |
| 51/50 | 10 | 0 | 0.00000134 | [0, 0.00002496] | — |
| 2.00 | 4 | 2 | 0.23486 | [0.20099, 0.27136] | 0.10673 |
| 2.00 | 6 | 0 | 0.08361 | [0.06911, 0.09948] | 0.03996 |
| 2.00 | 8 | 23 | 0.05073 | [0.03864, 0.06446] | 0.03370 |
| 2.00 | 10 | 16 | 0.02505 | [0.01902, 0.03190] | — |
| 2.30 | 4 | 18 | **0.55272** | **[0.45091, 0.66488]** | 0.36660 |
| 2.30 | 6 | 22 | 0.25191 | [0.16252, 0.36080] | 0.25122 |
| 2.30 | 8 | 35 | 0.13654 | [0.10567, 0.17136] | 0.15648 |
| 2.30 | 10 | 22 | 0.19545 | [0.11445, 0.29799] | — |

At 2.30 on side 4 the adaptive search raised the previous maximum by a factor of 1.51. The new lower endpoint, 0.45091, also exceeds the earlier largest upper endpoint, 0.42198. Candidate 18 has opposite band coefficients +1.078 and −1.912 radians. Its second end also has a checkerboard angle of −0.604 and a cosine angle of +0.376. Its bulk amplitudes have magnitude below 0.045. The signed response was 0.74345 ± 0.01439 (one SE). The cold and hot estimates were 0.73646 and 0.75055. Centering the covariance within each chain gives 0.74351. Blocks of 256 give SE 0.01459. The other finalist reached 0.51406 [0.41558, 0.62300].

At 2.30 the winning loops on all four sides follow the uniform sum of winding traces. Their absolute cosines in the training gradient metric range from 0.954 to 0.997. At side 6 the original opposite band gives the larger lower endpoint, 0.16878. At side 8 the earlier 0.15648 remains the largest point estimate across both experiments. At side 10 the adaptive pair reaches 0.19545 against 0.09350 for the exact opposite band. Those two intervals overlap. The optimization gains depend on the size.

At 2.00, the alternating-twist seed wins on side 4 and the near-winding seed wins on side 6. The new point estimates exceed the old ones on all three shared sizes. The winning loop changes with size. Its closest feature is the uniform winding sum at 4 and 6, then the uniform rectangle sum at 8 and 10 (cosines 0.885 and 0.844). At 51/50 the earlier side-6 short-run estimate of 0.00008217 had an interval containing zero. The earlier precision maximum there was 0.00006879. The new search gives no larger point estimate on either shared size.

## Checks and coverage

All 12 cells finished. The reducer reproduced all 432 search fits, 88 refits including controls, and 36 held-out estimates. The 1,112 start seeds were distinct. It regenerated each proposal and finalist list, then checked the five-SE intervals against a second implementation of the scalar jackknife. All 12 flat-control intervals contained zero. The largest hot–cold difference was 2.384 combined SE. The intervals describe the frozen directions pointwise. Taking the largest held-out estimate in a cell can raise that point estimate through sampling noise.

The minimum sampled free memory was 29 percent. Peak sampler RSS was 13,549,568 bytes. The longest split took 100.18 seconds. On side 10 even the largest sum of sampler times for a whole cell was only 541.05 seconds. The sampling and reduction lock was released. See `ym4d-gbn-adv/run.log`. The original build emitted a warning in the unused entry point from row 2008. The final build omits that unused function. A replay with the final build reproduced all 2,048 held-out block moments of the peak fit exactly. Run `sh replay.sh` in the experiment directory to repeat it. See `ym4d-gbn-adv/checks.log`.

## Verdict per coupling and volume trend

| Beta | Largest lower endpoint | Largest upper endpoint | Verdict | Trend of the searched maximum |
|---:|---:|---:|---|---|
| 51/50 | 0.00001528 | 0.00016700 | ROOM | Point estimates decrease at every step. Each adjacent pair of ranges overlaps. The data leave the trend unresolved. |
| 2.00 | 0.20099 | 0.27136 | ROOM | Decreases from 0.23486 to 0.02505. Each adjacent decrease clears the fixed interval rule. |
| 2.30 | 0.45091 | 0.66488 | ROOM | Decreases through side 8, then rises on side 10. Only the decrease from 4 to 6 clears the adjacent-size rule. |

At 2.30 the side-6 range for the maximum starts at 0.16878 and the side-8 range ends at 0.17136. The overlap is small. The 8-to-10 rise also has overlapping ranges. Side 4 is resolved above every larger tested side. These finite trial families leave the end supremum, the infinite-volume trend and the separate G-BN base condition open.

RESULT: ROOM at 51/50, 2.00 and 2.30 on all four tested sizes. The largest held-out square is 0.55272 at 2.30 on the 4³ torus. Only 2.00 shows a resolved decrease at every volume step. Numerical guide only. No proof step or status change.
