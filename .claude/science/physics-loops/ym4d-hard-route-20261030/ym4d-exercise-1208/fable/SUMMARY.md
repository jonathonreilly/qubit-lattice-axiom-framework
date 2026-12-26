# Summary: wall exercise on the whole YM4D situation (FINISH row 2354)

Written by Claude Fable 5.2 (`claude-fable-5-2`), max effort, laptop subagent, 2026-12-08, 20:24 to about 22:30 EST. One session, no subagents. **Nothing here is checked by another model.** The full record of the run is [EXERCISE.md](EXERCISE.md) (steps 0 to 9). The route registry is [APPROACH_REGISTRY.md](APPROACH_REGISTRY.md). Scripts and outputs are in [scripts/](scripts/). Record revision: branch `lead-wmix`, commit `6d7244d1ce0e`.

## The answer in one paragraph

**This run produced a map only.** I rebuilt the picture of the wall from the definitions with the attack files closed, and it came out the same as the record's picture. I generated twelve routes and made four real tries at a first lemma. The ten routes that bear on the wall are already in the record (nine with the same stopping point; one, the scope after the seed, is listed there and not started), and each try ends at a row of the record. I tried in earnest to show that the wall is an artefact of how the problem is set up, and could not. I found no discard test of the record that is false and no steering verdict that is wrong. The run earned none of the four results that the brief counts as success.

## 1. The wall, in plain words

We want to prove that the simplest theory of the strong nuclear force exists as an exact mathematical object, and that its lightest particle has a mass above zero. Other people's computer-checked work gives the existence part for one kind of measurement and one symmetry group. Our own computer-checked theorem adds: the mass is above zero if one inequality holds. The inequality says that a box of one fixed real-world size keeps behaving like a box filled with a heavy medium while the grid inside it is made finer and finer. We can prove such behaviour only when the force is very strong at the grid scale, and we control the theory only when the force is extremely weak. No proved tool works in the middle.

The exercise corrects this picture in three places.

1. The record has already cut the missing inequality into smaller pieces (November; checked by a second model; rows 1332 and 1335). One piece carries the difficulty: on a grid of any fixed fineness, a box of some size already behaves like the heavy medium, and this size grows no faster than a stated rate as the grid gets finer. The stated rate is one and a half times the rate that physics predicts. So there is some room.
2. That piece contains a famous open problem by itself: the grid version of the theory has a positive mass at every strength of the force (a reading; step 9 says what it rests on).
3. "One inequality away" describes our working target, not the whole prize. After it, the prize text still asks for all local measurements and for every allowed symmetry group (row 2208).

## 2. What the run did, and what came out

| What | Result | Mark |
|---|---|---|
| Fresh pass with the attack files closed (steps 2 to 4), then comparison (step 5) | the same map as the record; three small additions; four corrections to my own inventory | argued |
| Audit of the record's 15 main discard tests and 40 set-aside method families (step 6; two families were missed at first and added at the end, step 6e) | no test false in its strict form; no steering verdict wrong; three verdicts right only in their stated range, as the record's checks already say | argued; several verdicts taken as reported |
| Seven route passes, one from outside the lane's vocabulary (validated numerics for dynamical systems), one misframing pass (step 7) | 12 routes; the ten that bear on the wall are already on file; no misframing found; no route can start a proof row today | argued |
| Four real tries at a first lemma for the top route (step 8.1), each built before its search | each found again: the operator Jensen inequality for the gauge-fixed operator (B9 of row 1032, no consumer); a transport bound for the twist ratios (rows 1141, 1018); the carry as a logarithmic differential inequality (Theorem TR of row 708; rows 1617 to 1619); zeros in the complex coupling (Route Z, rows 676 and 988, with the same strip width 11/(6π)) | argued |
| Proposition P (step 8.4): the working target as a dichotomy | full written proof from the kernel doubling lemma; bookkeeping; content on file | argued; checked by no one |

## 3. Tests that were run

| Test | Reading fixed before the run | Result |
|---|---|---|
| Toy (a), step 3.3: free scalar box function. Script `scripts/toy_free_scalar_phi2.py` | "bites" if the toy quantity is above 1/100 at D = 4, 6, 8, 12, 16 and stable to 5 percent between D = 8 and 16 | does not bite: values -4.74, -12.53, -17.30, -23.64, -28.04; change 38 percent. The toy was badly posed. Guide |
| Toy (b), same script | none (a guide) | first m·D with the box function below 1/100: 12, 11, 10 at D = 8, 12, 16. Guide |
| Coverage test, step 8.2. Pre-registration `scripts/coverage_test_prereg.md` (21:40:47), script `scripts/coverage_test.py`, output beside it | COVERAGE SUPPORTED if at least 12 of 15 further outside ideas are already on file; NOT SUPPORTED at 11 or fewer | 15 of 15 on file (two thinly: homogenisation, resurgence). COVERAGE SUPPORTED. Not independent: models of my family wrote many of the rows. Guide |
| Recomputation of seven items of the record that steer decisions, step 8.3. Script `scripts/recompute_steering_numbers.py` | not pre-registered | all seven agree with the record (rate bound 4.04; temperatures and onset of the neutral statement; entrance near 2.9 string lengths; slab threshold 1.0109; the slab reduction; the rule of 15 log c). One more guide number of my own: the entrance size grows locally at 2.4 to 3.3 per unit β, below the 4.04 that Theorem T allows. Guide |
| Term counts for 48 other lenses. Script `scripts/lens_search_counts.py` | not pre-registered | 42 have FINISH rows, 4 have library files only, 2 have nothing (both are names, not ideas). Guide |
| Three web searches for new 2026 results | not pre-registered | every relevant hit is already in the record |

## 4. Filters corrected

None in the record. One of my own: a bound on the motion in the force strength that grows with the box size cannot carry a result along, whatever the power; the form that works is the logarithmic rate of row 708 (step 8.1, third try).

## 5. Routes worth doing (none is new; none can start today)

1. **R1, the entrance at a fixed coupling, with room.** For every bare coupling above the strong endpoint, Phi2(β, D) ≤ 1/100 at some D ≤ C e^(cβ), c < 9π²/22 = 4.04. You would have to believe that a mechanism with a sign, which reads the group and the dimension and has no small parameter, can be found by a new model or in a new paper. First artifact: the crux statement in this form (on file: Theorem T, row 1332; Lemma TAIL, row 1456; Theorem TR, row 708). No test exists short of a mechanism. With R5 it gives the working target.
2. **R2, stiffness of typical fields with a colour frame built from the field.** You would have to believe that typical fields are rough enough to pay for the frame. First artifact: a frame whose change of measure cancels the signed defect (row 1141, OPEN), then the shell covariance (9) of row 2139. Smallest bounded form: the two-dimensional O(4) layer in typical two-sided backgrounds (rows 1139 to 1141), as a guide inside a row; it is off the four-dimensional path. It is the only family on file with a physical reason to tell our model from the models that kill arguments.
3. **R5, the two-cutoff carry.** You would have to believe that the assumed input E3 of the Sussman-Alpoge account can be proved with a rate. First artifact: the restart row `gap-univk-rar-allsides` (row 1586). The record stopped this slot by decision until R1 has a method (rows 1586, 1596). Alone it gives nothing; it makes any fixed-coupling result usable.

## 6. What not to do next

- More exercises, direction rows or brainstorms on the whole wall with current models of this family. They return this map.
- Reading the coverage result as "no mechanism exists". It shows what this family of models generates.
- Further increments of the strong endpoint in the bare coupling (no consumer; the owner's decision of 12-05).
- (A1) proof rows before the fixed-coupling step has a method (the record's decision), unless the owner wants the build for its own sake.
- The neutral statement as a separate target; a new worst-case port of the two-dimensional proofs; anything built on the operator Jensen inequality; toy or three-dimensional results counted as progress.

## 7. The exact price

This run found none of its own. On file: Theorem T (row 1332, checked in row 1335, "HOLDS AFTER CORRECTION"), a sufficient set and not an equivalence. The wall is a missing proof. It is not a missing premise or a pending decision.

## 8. Work items

- **W1 (first): a check of this run's statements by a model that did not write them.** The full brief is in EXERCISE.md, step 9, section 7. Test first: Proposition P, the arithmetic of the third try, and the two coverage items that I scored "thin".
- **W2: a decision item for the owner.** The lane has no contract text for the gap. Step 7.0 drafts one. It is not adopted and it is not the wall.
- Not proposed: a crux brief (the committee sets the framework; the pause is in force); a guide run for R2; the restart of R5; a build of the computation route; a Lean file for Proposition P; a second exercise by this model. Reasons are in step 9.

## What this run did not cover

Most of the 2,350 rows were seen only through the index and through searches. No library note was read in full unless a step says so. No literature was read again from a primary source. No Lean ran. No blind check, no independent referee, no subagents. Step 8 used about 50 minutes of its 3 hours. After a context compaction I checked the citations again by script (`scripts/citation_check.py`, and quote-to-row matching for step 8, step 9 and the registry). The checks found eight citation errors, which I fixed. Short quotes, numbers and paraphrases in steps 2 to 7 were not checked again. The full list is in the header of EXERCISE.md.

RESULT: Map only; none of the four success results of the brief was earned. Proved here (argued; complete written proof; checked by no one): Proposition P, a dichotomy for `SeedSA` that follows from the kernel doubling lemma (bookkeeping; its content is on file, CRUX_STATEMENTS lines 58 to 60). Tests run: the toy of step 3 failed its pre-registered reading (a badly posed toy; guide); the pre-registered coverage test scored 15 of 15 further outside lenses already on file, reading COVERAGE SUPPORTED (guide; not independent of the record's authors). Failed: the ten routes that bear on the wall are already in the record and the four real tries ended at its rows (1032, 1141, 708, 988); the misframing pass found no misframing; no route can start a proof row today. Corrected: no discard test or verdict of the record; two of my own fresh conclusions (C13, C15) and one remark of my step 6. Open and unchanged: `SeedSA` for one r, whose sufficient set on file is Theorem T (row 1332, check 1335) with (A1) and (A2) open; the band endpoints (strong 0.816009490, checked; weak existential; no lemma inside the band); after the seed, the full local algebra and general G.
