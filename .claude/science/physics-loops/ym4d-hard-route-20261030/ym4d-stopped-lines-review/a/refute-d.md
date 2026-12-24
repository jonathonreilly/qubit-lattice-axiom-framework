# Refutation attempt D: rows 2441 to 2587

Status: FINISHED, 2026-12-23.

Claim under attack: "In rows 2441 to 2587 of the log, no stopped line has a specific, untried next step that would supply a missing infrared estimate. Nothing there deserves a long run."

I did not read `review.md` or any other file in `work/`.

**Marks.** VERIFIED: I saw it in the file named. MINE: my own inference, checked by nobody. GUIDE: a numerical check, which proves nothing. Paths are relative to `record/`. Notes without a folder are in `record/library/`. "Run 2467" is the run of row 2467.

**Three readings used below.**
- ρ₂ is the spectral measure of the spin-two part of the stress tensor, as a measure in s = mass².
- y(t) = t⁵ √c(2t) is the scaled two-point reading of the curl of the momentum density at time separation 2t (plan 2569).
- Π(t) = t⁴ p₁(t) is the infinite-volume thermal pressure at inverse temperature t, in units of T⁴.

---

## (a) Verdict

**The first sentence of the claim is wrong as worded. It is right about the estimate that would carry the gap.**

1. **The wording fails (about 85% sure).** Run 2467 stopped on a usage limit. Its checkpoint claims a conditional proof of a low-energy bound that three other lines name as missing. The proof text is not in the record. Nobody has resumed the run, checked the claim or used it. The next step is specific: fetch the file and check its sections GE to GI (B1). My doubt is about words. The bound is also true in theories without a gap, so a reader may refuse to call it "a missing infrared estimate".
2. **The substance stands (about 90% sure, for what I read; see (e)).** I found no untried step that would supply an estimate which holds for pure SU(2) and fails in gapless theories. Each candidate either restates the gap or comes with no way in.
3. **"Nothing there deserves a long run"** stands for a long search run on the gap. Two short jobs are worth doing: B1 (one file to fetch, then two or three check sessions) and B2 (one check session). If the lost file cannot be found, a resumed run 2467 with B1 as its only task is also defensible.
4. **Needed from someone else:** the two files named in step 1 of B1. They are on the Mac mini, which I cannot reach.

**A wording that I could not refute:**

> No stopped line in rows 2441 to 2587 has an untried step that would supply an estimate separating pure SU(2) from gapless theories. Run 2467 claims a missing regularity bound at low energy; its proof is missing from the record and should be fetched and checked. Run 2474 claims a weaker entrance to the gap that nobody has checked.

---

## (b) Surviving candidates

### B1. A uniform low-energy bound on the spin-two stress spectrum (run 2467)

**Statement.** In one vacuum phase of the constructed theory, ρ₂((0,s]) ≤ C s for every s > 0, with C a fixed multiple of the short-distance normalization c_uv. The same thing in other words: B_* < ∞ in (3504) of run 2453, or y(t) bounded at late t (equivalence stated in `ym4d-fresh-attack-b-astra63/build.md:5845-5849`).

**Where it is claimed.** VERIFIED, all in `ym4d-fresh-attack-b-astra63/CHECKPOINT.md`. Author only, unchecked.
- Line 92: sketch of the route.
- Line 93, sections GE to GI: "PROVED conditional … Thus ρ₂(0,s] ≤ C s globally." The only extra input named is convergence of the two- and three-stress functions to free Maxwell theory at short distance.
- Line 97, sections GT to GW: the constant is uniform.

**Who needs it.** VERIFIED.
- Run 2453: its target (3504), `ym4d-fresh-attack-astra63/build.md:53203-53211`, and its last named step, `ym4d-fresh-attack-astra63/CHECKPOINT.md:652`.
- Line P of plan 2569: its estimates "imply P if the pair amplitude is bounded on a late tail. Neither that boundedness nor inf l = 0 is established" (`plan-2569-P-astra63.md:11`; also 393).
- Line H of plan 2533: first unproved step "… or a direct proof that its attenuation stays bounded" (`plan-2533-H-astra63.md:436`).

**Why it is untried.** VERIFIED unless marked.
- Run 2467 stopped on 2026-12-16 on a usage limit. The same model was at work on the same machine again by row 2500 (2026-12-19). The run was not resumed.
- One later text names the run: `committee-Y/carbon/report.md:11` lists the end of its checkpoint as read. It says nothing about the content.
- The same report advises against continuing run 2453's version of this bound, because the bound also holds in Banks-Zaks theories (lines 52, 73, 81). That is a good reason not to expect a gap from it. It does not touch the three uses above.
- The check of line P refused "bounded y(t)" as a repair, as "stronger than or equivalent to `E`" (`plan-2569-P-carbon-check.md:266`). MINE: that is wrong for bounded y. In every conformal theory y is bounded and E (y dips to zero) fails.
- The proof is missing. `ym4d-fresh-attack-b-astra63/build.md` ends with section GD (line 15104, last text 15122). The checkpoint covers sections up to NJ. Row 2467 says "Its outputs up to the stop are relayed in this folder". Row 2465 has the same defect.
- The author asked for a check of the earlier sections too: "Need independent check of FH through FN" (`ym4d-fresh-attack-b-astra63/CHECKPOINT.md:83`).
- Older rows did not try it. Rows 2216 and 2322 aimed at stronger estimates for the local stress and left them open.

**What is already on file with a proof.** VERIFIED, author only. (FO.1), `ym4d-fresh-attack-b-astra63/build.md:13871-13889`: for every ε > 0 the squared reading t¹⁰Q_L(t) is o(t^ε). Line E of plan 2569, sent six days later, reached only o(t²) with one logarithm to spare, and its check counts "two powers of t" as unpaid (`plan-2569-E-astra63-check.md:16,19`). If (FO.1) holds, those two powers were already paid up to t^ε, and nobody noticed. MINE: Q_L and the reading of line E are the same quantity up to a constant (`ym4d-fresh-attack-b-astra63/build.md:4128`; `plan-2524-D-astra63.md:18`).

**First week.** Checks of this kind took 36 to 61 minutes of model time each in the record (rows 2578, 2580, 2582, 2584, 2586), so this fits easily.
1. Copy the final `build.md` of run 2467 and `solution.md` of run 2465 from their folders on the Mac mini. The copies in the record have 2,010,997 and 1,732,036 bytes. Only someone with access to that machine can do this.
2. One check by another provider of BI.1 and FH to FO (`ym4d-fresh-attack-b-astra63/build.md:5450` onward and 13428-13899). These sections lean on a long chain before them. The check should take the cited inputs as given and list them.
3. The same checker reads GE to GI and answers three questions:
   - Does the November construction supply the free Maxwell limits for two and three stresses?
   - `ym4d-fresh-attack-b-astra63/build.md:13866` says that the method for exponents below one has no rigidity at exponent one. What replaces it?
   - Does each step survive a free scalar, spinor and photon, a Banks-Zaks theory, and a narrow massive spin-two state?
4. Then one page on the consequences below.

Stop if FH to FO has a failing step, or if the short-distance input is not available. My guess that the bound survives with usable hypotheses is about 60%.

**What it would give.**
- Line P of plan 2569 (`plan-2569-P-astra63.md:393`).
- Line H of plan 2533. MINE: with (8.2) of line P, bounded y keeps d(t) = log[C(t)/C(2t)] bounded in a gapless phase, and "Bounded d makes H immediate" (`next-plan-2533-astra63.md:106`). With a gap H holds anyway (line 94).
- Theorem 1731 of run 2453 without its condition on the past. MINE: W_n (`ym4d-fresh-attack-astra63/build.md:53110`) is then bounded for every n, so (3614) (55109-55112) applies at every late time. One late value Π(t) ≤ ε would give the gap.
- A gap criterion with a fixed threshold in place of a limit (`ym4d-fresh-attack-b-astra63/CHECKPOINT.md:96-97`: "gap iff …", "Thresholds not practical values").

**In theories without a gap.** The bound is true for free photons, weakly coupled compact U(1), Banks-Zaks theories and conformal theories. It cannot carry the gap.

**Still missing up to the gap.** One reading that fails in all of those theories: Π(t) ≤ ε at one late t, or one late shear reading below the threshold. A proof would have to use that pure SU(2) has no massless matter. The record names that property and offers no way to use it. The run says so itself: "No dynamical Wilson estimate yet" (line 97), "No Yang-Mills bound" (line 171).

**Plausibility.** GUIDE, partly from memory. The constants 1/3, 11/18 and 31/18 in the run's sum rule (line 96) are named scalar, spinor and vector fractions in `ImpactEuler.lean`. They are the ratios a/c of the free fields. The sum rule then says a_UV ≥ a_IR, which is known physics. This makes the claims plausible. It checks no proof.

### B2. A gap from one low pressure value (run 2474)

**Statement.** There are c, c′, t_* > 0 such that Π(t)(1 + log t)³ < c at one t ≥ t_* gives the full gap, of size at least c′/t. "No bound on Π at other times or on any higher compact pressure is required."

**Where.** VERIFIED, `ym4d-link-cov-astra63/solution.md`: (258′) at 4121-4128, proof from 4152; all supported vacuum phases at once in (301′), 4781-4797. Author only, unchecked. It uses inputs of run 2453 and row 2466.

**Why it matters.** Theorem 1731 of run 2453 also needs a bound on the whole past, and its author says that the proof cannot drop it (`ym4d-fresh-attack-astra63/build.md:55159`). Plan 2498 set up line A to supply the past and line B for the low value (`next-plan-astra63.md:57-66`). If (258′) is right, line A is not needed. The price is that the low value must beat (log t)⁻³.

**Why it is untried.** The run hit the same usage limit. No later note cites the result; the committee report above only lists the checkpoint as read.

**First week.** One check by another provider of lines 4113-4250 and 4461-4800. If it holds, use it in place of (H-Π) as the weakest entrance. With B1 the logarithm should go too (MINE).

**In theories without a gap.** The implication is true everywhere. Its premise is false for photons, weak U(1), Banks-Zaks and conformal theories, where Π(t) tends to a positive constant.

**Still missing up to the gap.** The low value itself, for which the record has no way in. So B2 is a better door, not a counterexample on its own.

---

## (c) Candidates I destroyed or set aside

- **C1. Last named step of run 2453**: a "positive combination including mixed tests of orders two and three" (`ym4d-fresh-attack-astra63/CHECKPOINT.md:652`). The run carried these tests out in its sections 1077-1078. By exact linear algebra no combination of its eleven relations at one resolution is a nonnegative form (`refute-d/w6_linear.py`). Summing over resolutions is open: the first necessary block can be made positive (+0.187, GUIDE). My second stage was cut off by a safety filter and I did not resume it. B1 would make this moot.
- **C2. (MK-Phi) at b = 3**, a comparison of the pressure defect with one step of a decimation map (`opus56-attempt.md:39-47,131`). I ran its untested case D = 2 (line 116): no violation. It is still no candidate. No mechanism for the sign is on file (137), at large D it is "close to a renaming" (129), it fails for U(1) somewhere on the flow (121), and it needs the open carry between cutoffs. Run 2467 also claims that complementary plaquettes are negatively correlated in weakly coupled SU(2) (`ym4d-fresh-attack-b-astra63/CHECKPOINT.md:158,163`; text missing). That would remove the usual correlation inequality as a tool for any such sign.
- **C3. (SHEET)**, a comparison with two-dimensional sheets (`opus56-exercise-2537.md:81-116`). It passes every reachable test and fails for U(1). No mechanism. It would give a lattice gap with the wrong exponent.
- **C4. Two remarks that fit together** (MINE; I found no note that joins them). A sum S_j ≤ (½ − ε) log j on a positive share of radii makes the bounded signal decay faster than any power (`next-plan-2553-astra63-check.md:276-278`). A dip of any power size at late times gives the gap (`plan-2569-P-astra63.md:502-507`). A massless power law sits at or above ½ log j, so this separates. The general bound on file for the remote part of the sum is 48·log(16H/W_exit), with no lower bound for the exit weight W_exit (`plan-2553-A-astra63-check.md:513-525`). Passing from the bounded readings to y would also need a rate of approximation. So this is a sharper target with no way in.
- **C5. Lines R and X of plan 2583.** Both have a job running: X in row 2587, the missing step of R in row 2589. X concerns short distances and gives no gap alone. For R, neither the author nor the checker names a further calculation that would control the missing sum.
- **C6. (19) of plan 2558**, a ratio of unmarked traces (`next-plan-2558-astra63.md:446-451`). A regularity statement. As far as I can see it holds for photons too. Its author "would not spend the next run" on it.
- **C7. Separate random frames for successive readings**, last step of run 2456 (`ym4d-method-transfer-astra63/CHECKPOINT.md:11`, `ym4d-method-transfer-astra63/transfer.md:54244`). MINE: it would work the same way in a massless theory.
- **C8. No concentration of the plaquette difference H_D** (`opus56-angle-bound-check.md:362-374`). Its author shows that it is equivalent to a seed at every coupling of the range.
- **C9. Last steps of runs 2459, 2463, 2465 and 2470.** They improve sufficient conditions. Each names the Wilson input as missing, for example "No actual pressure bound" (`ym4d-cube-attack-astra63/CHECKPOINT.md:25`).
- **C10. (REM-P) at coupling 17/20** (`cmtex-slice-r2.md:248`) and the neutral half up to 19/20 (row 2495). Real, finite, untried computations. They move the strong-coupling side only.
- **C11. The carry between cutoffs, A1** (`opus56-free-a.md:57`, `cmtev-skeleton-r1.md:93`). That run was stopped by a model safeguard, not by mathematics. A1 is a short-distance estimate. It would make one seed at one coupling enough. It does not supply the seed.

---

## (d) Named steps, with file and line

"Equivalent" means the missing estimate itself or a form of it. "No way in" means that no mechanism is on file.

**Long runs**

| Place | Step | Outcome |
|---|---|---|
| ym4d-fresh-attack-astra63/CHECKPOINT.md:652 | positive combination of mixed tests | fails at one resolution (C1) |
| ym4d-fresh-attack-astra63/build.md:54946 | derive the finite-shear premise; tell infrared endpoints apart | first half B1, second half equivalent |
| ym4d-fresh-attack-astra63/build.md:56197 | exhibit one qualifying low pressure | equivalent |
| ym4d-fresh-attack-b-astra63/CHECKPOINT.md:83-84 | independent check of FH to FR | untried, part of B1 |
| ym4d-fresh-attack-b-astra63/CHECKPOINT.md:92-97 | sections GE to GW | untried, B1 |
| ym4d-fresh-attack-b-astra63/CHECKPOINT.md:153-156 | higher-spin bounds without a companion detector | regularity only |
| ym4d-fresh-attack-b-astra63/CHECKPOINT.md:157-165 | negative plaquette correlation at weak coupling | claimed done, text missing; an obstruction (C2) |
| ym4d-fresh-attack-b-astra63/CHECKPOINT.md:170 | electric and magnetic responses | small volume only |
| ym4d-fresh-attack-b-astra63/CHECKPOINT.md:171 | "microscopic dynamics"; re-examine the short-distance comparison | a programme; the second part belongs to B1 |
| ym4d-fresh-attack-b-astra63/build.md:15122 | rule out both infrared limits | first limit B1, second equivalent |
| ym4d-link-cov-astra63/CHECKPOINT.md:33 | single-time pressure test | untried check, B2 |
| ym4d-link-cov-astra63/CHECKPOINT.md:249-255 | residual term on widely spaced centers | sufficient condition, no Wilson input |
| ym4d-two-slab-b-astra63/CHECKPOINT.md:186-187 | sections 211 onward, two slabs at fixed accuracy | text missing; no infrared input |
| ym4d-two-slab-astra63/CHECKPOINT.md:481 | exclude many small energies by anisotropic traces | no way in |
| ym4d-cube-attack-astra63/CHECKPOINT.md:5,7 | lower bound on the response to the coupling at order-one defect | would separate, no way in |
| ym4d-cube-attack-astra63/CHECKPOINT.md:25 | decay with power above 5/26 | better condition only |
| ym4d-method-transfer-astra63/CHECKPOINT.md:11 | separate random frames | blind to the gap (C7) |
| ym4d-method-transfer-1214-astra63/CHECKPOINT.md:9 | better constants in T61 and T67 | better conditions only |
| row 2453 (2406); opus56-free-b.md sec. 12 | gap on a small twisted torus; enlarge it | no way in |

**Runs by Claude Opus 5.6**

| Place | Step | Outcome |
|---|---|---|
| opus56-attempt.md:116 | test b = 3, D = 2 | done by me, no violation (C2) |
| opus56-attempt.md:131 | the sign for b = 3 | no way in |
| opus56-exercise-2537.md:81-116 | (SHEET) | no way in (C3) |
| opus56-angle-bound-check.md:362-374 | uniform integrability of H_D | equivalent (C8) |
| opus56-angle-bound-check.md:264-284 | cutoff comparison with a one-sided transfer matrix | short distance |
| opus56-free-a.md:50-51 | robustness of the seed | done, rows 2572 and 2573 |
| opus56-free-a.md:52-53 | transverse-lattice theorem | does not reach the isotropic continuum |
| opus56-free-a.md:57 | carry between cutoffs | short distance (C11) |
| opus56-free-b.md:1315 | finish the Lean replay; expert reading | verification only |
| opus56-largen-attack.md:55-56 | lower bound for the planar operator | "I have no method for it" |

**Crux runs**

| Place | Step | Outcome |
|---|---|---|
| cmtew-crux-gpt-6.3-astra.md:680 | one-cube input and twist floor | equivalent |
| cmtex-slice-r2.md:248 | (REM-P) by way of (E-b) | strong coupling (C10) |
| cube-attack-2567-carbon.md:258-267 | purity of a cylinder at one physical scale | equivalent |
| link-cov-65-carbon.md:532-535 | covariance bound at one pair of scales | equivalent |
| cmtey-crux-neon.md:296-302 | plaquette difference across the crossover | equivalent |
| cmtey-crux-fable.md:713-715 | OneFoldSA | the seed up to one doubling |
| cmtey-crux-astra63.md:646-651 | (34) | the seed up to a vanishing loss |
| cmtey-crux-astra63-mini.md:818-823 | retained traces | the seed up to a vanishing loss |
| row 2495 | neutral half up to coupling 19/20 | strong coupling (C10) |

**Plan lines and their checks**

| Place | Step | Outcome |
|---|---|---|
| plan-A-astra63.md:1001 | finite ceiling for the pressure cost on most scales | not needed if B2 holds |
| plan-B-astra63.md:856 | (44), no fixed radiation floor | equivalent |
| plan-F-reopened-astra63.md:526,586; check 320-326 | count of separated samples in a fixed box | short distance, true in the free theory |
| plan-repair-F-fable.md:192-200,222 | carry a collective bound to the conditioned law | three failed attempts on file; no gap alone |
| plan-S-astra63.md:438 | (21), matching at finite order | short distance |
| plan-2514-R-astra63.md:552; check 302 | (24); association on a cone | equivalent to R; no mechanism |
| plan-2514-T-astra63.md:521 | signed late three-point bound (31) | no way in |
| plan-2514-repair-T-fable.md:224 | fourth moment of the plaquette energy at one coupling | untried; says nothing along the trajectory |
| plan-2514-repair-T-fable-check.md:295-301 | third inverse moment up to ε log R | T itself |
| plan-2514-S-plus-astra63-check.md:440,448 | a weight-two tensor vanishes | short distance; taken up in plan-2524-U |
| plan-2524-I-astra63.md:440,469 | (16), or cancellation in the sum | no way in |
| plan-2524-D-astra63.md:580 | (22), late size of the selected response | no way in |
| plan-2533-H-astra63.md:436 | bounded attenuation | B1 would supply it |
| plan-2533-M-astra63.md:368; check 286 | link gain above 1/4 within bounded waits | would separate, no way in |
| plan-2545-V-astra63.md:435, plan-2545-K-astra63.md:456, plan-2545-S-astra63.md:410 | (V23), (K18), (S17) | no way in |
| next-plan-2553-astra63.md:176-190 | line B, never sent | waits for A |
| plan-2553-A-astra63.md:414 | (47) | no way in |
| plan-2553-A-astra63-check.md:513-525 | logarithmic form of the remote sum | unchecked; no lower bound on the exit weight |
| next-plan-2553-astra63-check.md:276-278 | threshold ½ log j | sharper target (C4) |
| next-plan-2558-astra63.md:446-451 | (19) | regularity (C6) |
| plan-2558-I-astra63.md:603, plan-2558-J-astra63.md:654 | (62), (J30) | no way in |
| plan-2564-S-astra63.md:530 | work ratio below a fixed ceiling | no way in |
| plan-2564-section-I-astra63-check.md:334-345 | statement that would refute the mechanism | an adverse test, untried |
| plan-2569-E-astra63.md:432 | unbounded signed gain | equivalent; (FO.1) beats its bound |
| plan-2569-P-astra63.md:502-507 | (8.8), late deep dips | would separate, no way in |
| plan-2569-P-astra63.md:600-605 | excited part after unbounded readings | B1 would supply it |
| plan-2579-L-astra63.md:644; check 242-257 | L; texts U, N, R unsent | no way in; U forces nothing without L |
| plan-2583-R-astra63.md:1666; check 469,473-485 | low-frequency sum in (Z5) | running (row 2589) |
| next-plan-2583-astra63.md:552-557 | (21), comparison of adjacent meshes | short distance; X is running (row 2587) |
| next-plan-2583-astra63.md:623-646 | R and H on a sparse set of sizes only | untried; same inputs, no way in |
| next-plan-2583-astra63-check.md:445 | speed O(log D) still gives cold boxes | weaker input, no continuum conclusion |

---

## (e) What I read

**In full.** FINISH.md rows 2441-2590. BRIEF.txt, CONT.txt. gap-obstruction-inventory.md. test-registry.md entries 1-46. opus56-attempt, -exercise-2537, -free-a, -angle-bound, -approaches, -largen-attack. cmtex-codex-member-after4. Checkpoint of run 2463.

**In part.**
- FINISH.md: rows 708, 978, 1009-1011, 1016, 1025, 1332, 1335, 1542, 2048, 2216, 2322, 2337 (parts), and a word search for spin-two and stress bounds in all rows before 2441. Later rows of test-registry.md only in shortened form.
- All eight crux runs: targets, closing parts, first unproved steps.
- All plans, returns and checks of 2498, 2514, 2524, 2533, 2545, 2553, 2558, 2564, 2569, 2579 and 2583: targets, closing sections and the line ranges in (d).
- opus56-angle-bound-check: 214-440. opus56-free-b: sections 0 to 3.4, 5, 7, 8, 8.8 to 12.1, 12.7 to 14.
- Run 2453: checkpoint by keyword and closing part; build.md 48896-48960, 49018-49097, 53085-53330, 53641-53708, 54590-54625, 54925-55400, 55780-56197.
- Run 2456: checkpoint; transfer.md 53880-54255.
- Run 2467: checkpoint nearly whole (lines 22-81 only their first 470 characters); of build.md only the ranges cited here and their surroundings.
- Run 2470: checkpoint 1-12, 25, 27; solution.md 15803-15829.
- Run 2474: checkpoint 29-41, 249-255; solution.md 4090-4235, 4452-4462, 4774-4800.
- Runs 2459 and 2465: checkpoints by keyword and last lines.
- check-november-pressure-carbon: 290-376. committee-Y/carbon/report.md.

**Hardly or not at all.** The middle parts of the long runs' main files and of most returns. plan-S-astra63.md beyond its result line. The proofs behind B1 and B2 line by line: I read the statements and parts of the arguments and checked neither proof.

"No later note cites it" rests on text searches for run folders, row numbers and result names in all .md and .txt files of the record.

---

## (f) Checks I ran (files in `work/refute-d/`)

| Check | Result |
|---|---|
| `w6_linear.py`, exact fractions | The eleven relations of run 2453 allow no nonnegative form at one resolution. |
| `rblock.py`, floating point | Summed over resolutions, the first necessary block reaches +0.187 at x = 3.55. Second stage not done (safety filter), no conclusion about the full form. |
| `mc`, `b3D2.py`, criteria fixed first in `PREREG-b3D2.md` | (MK-Phi) at b = 3, D = 2: no violation. Map minus Wilson is 53.3(0.3), 68.3(3.5), 43.5(4.3), 34.1(4.6), 26.6(4.9) at β = 2, 2.25, 2.5, 2.75, 3. The first value only reflects the start of the integration. A pass proves nothing. |
| `ac_check.py`, central charges from memory | The sum rule of run 2467 agrees with free photons, QCD with two or three flavours, and a weak fixed point. For pure SU(2) the threshold is 0.54% of the total. |
| `tags.py`, `secs.py`, text only | Of the eight long runs only 2465 and 2467 have a main file older than their checkpoint. |

---

## (g) Working notes, corrected

- **N1.** Row 2480 does cite the identities (3627) and (3678) of run 2453, but only to show that they hold in Banks-Zaks theories (`check-november-pressure-carbon.md:320-351`). My first note said that no later file cites them.
- **N2, N4.** Superseded by C1 and table (f).
- **N3.** The link between bounded y, line P, line H and Theorem 1731 is in B1.
- **N5.** Superseded by C2 and table (f).
- **N6.** Two corrections to my first note. The gap criterion of run 2467 is on checkpoint line 97, not 98. The run was not "opened by nobody": the Carbon committee report lists the end of its checkpoint as read (`committee-Y/carbon/report.md:11`).
- **N7.** Run 2474's test (258′) is in B2. An older version, (2165) in run 2453 (`ym4d-fresh-attack-astra63/build.md:33756-33763`), needed a bounded Π.
- **Remark (MINE).** With (FO.1) and (8.2) of line P, a gapless phase has y(t) ≥ exp(−δ√(log t)) at all late t, for every δ > 0. So late dips below that size, for one fixed δ, would already give the gap.
- My notes from before this final version are in `refute-d/working-notes-before-final.md`.
