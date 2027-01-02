# Wall exercise of 2026-12-08: the lead's report (rows 2353-2357)

Written by the team lead, Claude Opus 5.5, on 2026-12-09. This is a synthesis of the four outputs below. Every claim says which run or check it comes from. No new mathematics is added here. The lead checked nothing line by line, and this report grants no status.

| Row | What | Who | Output |
|---|---|---|---|
| 2353 | History digest of rows 1-2352 | gpt-6-luna high | `library/prior/ym4d-exercise-1208-history.md` (mostly index-level) |
| 2354 | Exercise run, Anthropic | Claude Fable 5.2 max | `fable/` (SUMMARY, EXERCISE, registry, scripts) |
| 2355 | Exercise run, OpenAI | gpt-6.2-astra max | `astra/` (SUMMARY, EXERCISE, registry, scripts, two Lean files) |
| 2356 | Check and kill pass of 2355 | Claude Opus 5.5 xhigh | `kill-astra/REPORT.md` and `Exterior2356.lean` |
| 2357 | Check and kill pass of 2354 | gpt-6.2-astra xhigh | `fable/CHECK.md` |

The two exercise runs were independent: neither read the other. Each was checked by the other provider.

## 1. The wall, in plain words

We want to prove that the simplest theory of the strong force exists exactly and that its lightest particle has positive mass.

- **What is proved.** We have a computer-checked theorem that gives the mass for one family of measurements of SU(2) if one inequality holds. The inequality says that a box of one fixed real-world size behaves like a box of heavy medium, uniformly as the grid inside it is refined.
- **What is controlled.** We can prove that behaviour only when the force is very strong at the grid scale. We control the theory only when the force is extremely weak. Nothing proved works in between.
- **What the prize needs on top.** The prize asks for more than that inequality: all local measurements, and every gauge group.

## 2. What the exercise found

- **The Anthropic run (2354) produced a map only.** Its own summary says so. Its checker (2357) confirmed its one proof, Proposition P: a dichotomy for `SeedSA` that follows from the kernel doubling lemma; it is bookkeeping. Its checker also confirmed the carry arithmetic (with a narrower scope), all 15 coverage scores and the numerical replay.
- **The checker rejected the Anthropic run's main conclusion.** In the checker's words: "The main finding fails as a universal claim." The run said that no filter of the record is wrong and that every route on the wall is on file with the same stopping point. The checker found that the run had stated several of the record's filters more broadly than the record's own checks do:
  - the massive free field as a test of sufficient criteria (row 2329 already has the narrow form);
  - the one-sided base margin in the carry (row 1596);
  - the "dead" verdict on the neutral route (rows 2297, 2337 keep it live);
  - "equivalent given A1" (row 1332 is a sufficient set, not an equivalence).

  S4 fails: the check found a mismatch in each of the five "found again" matches, mostly a changed hypothesis or setting. S7 fails: of twenty sampled registry citations, four do not support the entry, two are range pointers only, and five support only part of it.
- **The OpenAI run (2355) delivered a route with a first test run.** It built a four-point shape test that tells two free field theories apart. The values are 0 and 2/3 on a regular tetrahedron, and the test survives smearing. It also gave a written corollary that the Wilson reading on one selected SA family tends to the free value at short distance. Its checker (2356) found all eight claims hold, two with narrower scope:
  - the Wilson corollary holds on a re-run selection of the SA parameters, not on the seed consumer's;
  - the Lean receipt checked closed-form arithmetic only. The checker added a kernel proof from the definition, at the tested points.

  The checker's verdict on the routes: "No route attacks the infrared wall; the first unproved step on the wall is SeedSA (E(r)), unchanged."
- **No run and no check corrected a filter of the record.** The corrections in 2357 restore the record's own checked scopes against the Anthropic run's restatement of them.
- **No exact price, no misframing.** The 2357 check does say how the Clay question differs from the working target (section 6 below).

## 3. Filters corrected

None of the record. Three wordings were corrected inside the runs:
- the Anthropic run's filter statements (2357, S4, S5 and S7);
- the OpenAI run's wording of what the kernel checked (2356, defect 2);
- the scope of the OpenAI run's Wilson corollary (2356, defect 1).

## 4. Routes the checks leave alive

All are on file. None is a certified new mechanism, so no row 2340 trigger fires.

1. **The October calibrated full-field route.** The 2357 check names it as the alternative the Anthropic run dropped.
   - Its consumer is on file: row 2245, checked by rows 2260 and 2274. It gives a simple selected vacuum and a gap for the registered-field time generator, under its other October inputs.
   - Its first unproved step, quoting row 2274, is "the entrance itself, Phi_2(D) <= 1/100 at beta_{N,P} on cofinal refined October periods".
   - Its neutral variant is N(r) (rows 2281 and 2297), which gives one gapped phase.
   - Row 2337 (owner decision via Neon) keeps E primary and accepts N.
2. **R1, the fixed-coupling entrance (Theorem T, row 1332, check 1335).** It is a sufficient set with (A1) and (A2) open. 2357 rates it wounded and says it is not equivalent to the seed.
3. **R5, the two-cutoff comparison.** 2357 says it survives as a sufficient ingredient: the consumer reads an upper tail at one base (row 1596). Its dedicated slot is stopped by decision D1, and 2357 says the outline's E3 alone cannot pay it.

Off the infrared path but alive:
- the OpenAI run's tetrahedral shape test (2356: survives);
- R10, the full observable algebra and other groups (2357: survives as a Clay obligation, with work on file).

## 5. What not to do next

These are the runs' and checks' own words where quoted.
- More bare-coupling strong-endpoint increments: no consumer (owner, 2026-12-05; both runs agree).
- Treating a free-field or other comparator failure as a refutation of a Wilson-specific sufficient condition. 2357: "A massive free field passing the entrance cannot disqualify a Wilson-specific sufficient condition which fails on that field."
- Counting the 15/15 coverage result as proof that no mechanism exists. 2357: "A finite search measures coverage, never exhaustion."
- More whole-wall exercises with current models. The Anthropic run says they "return this map". The 2357 check calls the pause on current-model committee rounds "defensible".

## 6. The exact price, and the Clay question

No exact price was found. The record's sufficient set for the SA seed is Theorem T (row 1332), with (A1) and (A2) open.

On the Clay question, the 2357 check (section S8) says that the record asks a different question from `SeedSA` alone. For each compact simple group, the theory needs an identified local Yang–Mills theory with an excited spectrum above a positive threshold. A proof of `SeedSA` alone would not complete that: the October route and a direct bound on a full local algebra remain alternatives. A failure of E(r) on one SA family would close only that input.

## 7. Work items (not dispatched)

The committee sets the attack framework and is paused under row 2340. None of these is a crux row.

- **W1, the Anthropic run's draft gap contract (fable/EXERCISE.md, step 7.0).** 2357 says it "survives as a draft". Its completion witness needs the family alternatives (October) and the full-theory scope before it can describe Clay completion. Adopting a contract would change the lane's target text, so it is the owner's (row 2340, trigger 3).
- **W2, carrying the OpenAI run's corollary onto the seed consumer's parameters.** This is 2356's suggested repair: carry AdditiveAt ∧ NoEscapingAtTables through `Offset.su2_fixed_observable_gap_of_infinite_passing`. It is off the infrared path.

RESULT: Exercise rows 2353-2357 complete. Proved and checked: Proposition P (written, checked by 2357). The tetrahedral free-field distinction 0 vs 2/3 and its smeared form hold (checked by 2356, with a kernel proof from the definition at the tested points). The Wilson short-distance corollary holds only on a re-run SA selection. No filter of the record was corrected, no exact price or misframing was found, and the Anthropic run's universal "nothing missed" claim fails under check. The first unproved infrared step is SeedSA on the SA scalar route, or the entrance on the October family's jointly good meshes and periods on the October route. The endpoints are unchanged: strong 0.816009490, weak existential, no lemma inside the band.
