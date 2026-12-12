Provenance: Claude Fable 5.2 (claude-fable-5-2), max effort, one session on the laptop, 2026-12-12; read-only on the record; a process review by one model, not an audit and not a check of any mathematics.

# Process review of the YM4D lane, 2026-12-12

Asked by the owner on 2026-12-12: "Have another fable pass on our process. We need to be doing it right."

**How to read this file.** Sections 1 to 4 are the answer. Sections 5 to 8 are the evidence and the limits.

- `F row N` and `F line N` mean `FINISH.md` in the lane folder `~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030/`. I indexed it at clone commit 1020af32b (rows up to 2452) and re-read the head and tail at 8ea007bfb (row 2453).
- `CL line N` means `~/ym4d-lead/committee/committee.log`.
- MEASURED means my own script count over F rows 1644 to 2452 (2026-11-28 to 12-12, 806 rows). Section 5.1 gives the method and its limits. The counts are approximate.
- Section 2 is a proposal. Nothing in this file checks a proof. Where I repeat a row's result, it is the row's claim.

## 1. Verdict

**No. The process is built to produce short notes and to check each one. It is not built to prove the one open estimate. Several rules added since 2026-12-01 make this worse.**

What the record shows:

1. **The open step did not move.** The lane has reduced the mass gap to one open estimate, the seed (line S1 of `library/cmtev-skeleton-r1.md`, lines 84-122). F line 73 says "Lemmas proved inside the band: none strictly above 816009490/10^9", and the weak endpoint has "no explicit value". Neither statement changed in the two weeks.
2. **What moved was a proxy.** The strong endpoint went from 0.492 to 0.816 between 12-02 and 12-05 (F rows 2116 to 2187). On 12-05 the owner told the lead "you seem to be chasing proxies" (memory file `feedback_committee_sets_attack_framework.md` line 11; F row 2196 records the judgment). The endpoint has not moved since. F line 73 reads "Last updated 2026-12-07".
3. **Runs are short.** The typical attack run worked 36 minutes. The typical stated budget was 6 hours (MEASURED: 104 attack rows state a duration, 171 state a budget). No crux run that the process launched worked more than about two hours (section 5.4). The two longer crux runs were started by the owner himself (F rows 1896 and 2016).
4. **The crux gets one short run per model.** I count 13 direct crux runs in the window. Each ran once. Each ended with the crux statement of its day still open (section 5.4). The Phase X Opus member counts 14 and says each "stopped at the core" (`committee/X-opus/report.md` line 141). From 12-08 to 12-12 the crux got five runs, 6 to 7 hours of work in total (F rows 2417, 2418, 2431, 2432, 2437; CL lines 239-242).
5. **Nothing accumulates.** Each run starts from the record and writes a new note. 94 percent of topic names begin and end on one calendar day (MEASURED; names change with committee phases, so this overstates it). The library holds 2,161 files. No single development grows.
6. **The process stops itself.** Gates that Neon chose, each in one session that no other model checked, allow one crux run per new top model and then a pause "until a trigger" (F rows 2337 and 2340). The committee has been PAUSED since 12-07 (CL lines 153 and 193). Each chain of work from 12-08 to 12-12 starts at an owner message (CL lines 154, 162, 195, 197, 207, 239, 245, 256; F rows 2451 to 2453).
7. **Governance took over the rows.** From 12-07 to 12-12, 95 of 127 rows were checks, governance or redo. 24 were attacks (MEASURED). On 12-09, 62 rows ran and 3 were attacks.
8. **The method that works elsewhere was adopted and then dropped.** The 11-04 review took four things from Sussman and Alpoge: an own skeleton, long drafts, distilling, and one check per whole part. The repository settings still require them, and a ladder of easier models (`docs/ai_methodology/SETTINGS.md` lines 68-87 on origin/main). In FINISH the last "Outline (lead)" line is at row 274 and the last mention of distilling is at row 452 (MEASURED).

**What the process does well.** It is honest. Rows carry PROVED, CHECKED, ARGUED, GUESSED and CITED. Negative results are kept. Computation counts only through the Lean kernel. Checks find real errors: of 204 checks with a readable verdict, 136 found a failure, a correction or a narrower scope (MEASURED). Keep all of that (section 4).

**What I cannot tell you.** I cannot give the chance of a proof under any process. Nobody in the record can. The five models asked on 12-02 gave under 1 to under 5 percent (F rows 2084-2088). The Phase X Opus member GUESSED "a few percent per new-model run" (`committee/X-opus/report.md` line 56). The changes below do not make a proof likely. They change what the lane tests. Today it tests one hypothesis again and again: that a model proves the seed in one sitting of about an hour. That failed 13 or 14 times. The changes test two others, which the window did not test: that long cumulative work on one development finds a mechanism, and that the mechanism can be found first in an easier model.

## 2. The five changes

Change 1 is an hour of edits and it unblocks the rest. Changes 2 and 3 are the science. Changes 4 and 5 keep the work honest and cheap.

### Change 1. Remove the stops

**Do.**

- Withdraw the gate texts that came through Neon: G1', G2 and G3 (F row 2337; `library/cmteq-owner-decisions-neon.md` lines 60-69), the pause "until a trigger" (F row 2340), the two-stage campaign gate (F row 2345), and the holds of F row 2358. Keep them as advice that a brief may quote.
- End the standing instruction of 12-07, "have neon recommend each answer and do that" (F row 2337). The owner already said "These are not my decisions" (F row 2371).
- Narrow rule 14. Keep one sentence of it for every kill, park and filter: it "may defer work, never reject it". Keep the bar of two outside providers at highest effort for two texts only: the definition of Done (contract r8, section 0) and any claimed proof of the seed. Drop 14 (c) and 14 (d): no registry sweeps, and no redo "before new work of the same kind".
- Freeze contract r8. Open r9 only if a check finds an error that changes the Done list.

**Replaces.** F rule 14 (a), (c) and (d) as written. F rows 2337, 2340, 2345 and 2358 as binding text. Rule 13 (c), two rounds and out, for the main crux line.

**Test in one week.** No row and no log line gives F row 2337, 2340, 2345 or 2358, or the word "trigger", as the reason not to run. No line says "applied as owner decision". No contract r9 and no redo row exist. Checks plus governance plus redo are under 30 percent of rows (12-07 to 12-12: 75 percent).

### Change 2. One standing crux campaign

**Do.**

- Run one campaign on the crux, with one folder and one development that grows: a proof file, a Lean tree for every exact step, and a checkpoint (state, failed routes with the failing step, next step).
- Every session starts from the checkpoint and the development, not from FINISH. The strongest models take turns on the same development. They do not start in parallel from the record.
- A session runs until its budget ends, or until it has a new statement that is fully written or kernel-checked. When a session stops early with "no further idea", resume it the same day, or start the next session from its checkpoint.
- No entry certificate. The campaign does not have to show that its mechanism is "untried" before it works.
- F row 2453 is the right first session: the owner's own brief, gpt-6.3-astra in persistent mode, running since about 13:29Z on 12-12. Keep it going. Chain the next session from its `CHECKPOINT.md` and `build.md`. Do not turn its return into a committee phase first.

**Replaces.** One crux run per new top model (G2). The hold of crux texts "for the next new top model" (CL line 134; F rows 2447 and 2450). The stage gate of F row 2345, which ended the only campaign the committee proposed after about 58 minutes (F rows 2350 and 2352).

**Test in one week.** (a) One development file exists and every crux session added to it. (b) The median crux session worked at least 4 hours (window: 36 minutes for attack runs). (c) No session ended under a quarter of its budget without a resume the same day. (d) At least one new statement exists that another provider's check labels "not equivalent to the seed" and that a later session used.

**Honest limit.** The lane ran a continue chain from 11-18 to 11-22 and stopped it. Its week review says 150 attack rows, 95 checks, and none crossed the wall (memory file `project_ym4d_mechanism_switch_2026_11_22.md`; I did not recount those rows). So a chain alone may fail again. Two things differ here: one living development in place of a note per session, and the ladder of change 3. If (a) to (c) hold for two weeks and (d) does not, that is a real result: long work by today's models does not find a mechanism. Then stop the campaign, keep the ladder, and spend almost nothing until a new model arrives.

### Change 3. A ladder of easier models

**Do.**

- Fix a ladder: three or four exact theorems. Each is in a model that is strictly easier than the next and that still holds the obstacle of the crux. The top rung is the seed. A strong model chooses the rungs; I do not. The owner's brief for F row 2453 already asks for "the ladder of theories that would best solve that crux". The record names candidates. F row 1139: "The smallest model with that obstacle is a 2D O(4) model in a two-sided SO(4) background, which is exactly the layer of a 3D SU(2) gauge field".
- One other provider checks the ladder once, as a ladder. Is each rung easier? Is the mechanism of each rung the one that the next rung needs?
- The campaign works the lowest open rung and the direct attack in turn. A rung counts only as a full proof, checked.

**Replaces.** "Hardest first" (owner, 11-01) as the build order for the crux. The reading of rule 13 ("no row exists to produce ... a partial result for its own sake") that excludes analogues. The one toy-first trial on file: F row 1697, about 34 minutes at high effort, "author only, checked by no one".

**Test in one week.** The ladder file exists and passed its one check. Rung 1 has a full proof under check, or a checked first failing step that is not the seed again. If rung 1 fails at the seed again, the rung was not easier: go lower. If the lowest rung that holds the obstacle stays open after two weeks of campaign work, that is the cheapest strong evidence the lane can get about the four-dimensional problem.

### Change 4. Report the crux, and record what each run did

**Do.**

- Every row ends with three facts: time worked, why it stopped (budget, proved, refuted, "no further idea", error), and cost (tokens or plan percent).
- Replace "status only by the yardstick" with a weekly line of four numbers: hours of continuous crux work; new checked statements in the campaign that are not equivalent to the seed; rungs closed; cost by kind of row. Keep the band endpoints as a footnote.

**Replaces.** Rule 13 (f). The "12 h" budget labels, which no run comes near. Rule 13 (a)'s "named coupling" where it produces fixed-bare-coupling targets (F row 2127: "a proved gap statement for 4D SU(2) Wilson at beta = 1").

**Test in one week.** Every new row carries the three facts. Median budget use is at least 50 percent (window: 12 percent, on the 75 rows that state both). The weekly line changes, or says in one sentence why not. No row is launched to move the bare-coupling endpoint.

### Change 5. Shrink the machinery

**Do.**

- Cut the FINISH header to the rules in use, on one page. Archive the dead ones (section 6.3 lists eight). Fix the stale entry text. `GOAL.md` line 4 still reads "lease_until: 2026-11-06T02:00Z". The "Where it stands" section of FINISH (F lines 5-11) describes the T0 chain of "2026-11-03 evening" and says "Existence is not proved. As of 2026-11-03". The target and skeleton in force date from 12-09 (`GOAL.md` line 24).
- One checkpoint, updated in place, is the entry point for every model. FINISH becomes a log that nobody must read. It is 5.6 MB today, and `GOAL.md` line 58 says "Workers start at `FINISH.md`".
- The committee meets only when the campaign's checkpoint shows no new statement for three sessions. It meets as one phase with one synthesizer. It must name the next session, not a hold.
- Run the retrospective that `docs/ai_methodology/RULES.md` section 7 requires: "for each process change in force, what was measured and whether it stays". No FINISH row contains the word "retrospective" (MEASURED).

**Replaces.** Phases A to D and F to X with two synthesizers each. The committee folder holds 1,012 files and about 3.0 million words in its `.md` and `.txt` files (MEASURED with `wc`; copies of briefs and returns included). The rule header of F lines 52-80, whose yardstick line alone is 14,683 characters.

**Test in one week.** Rows per day fall while crux hours rise. A cheap reader that gets only the checkpoint and the development states the next step correctly. At most one committee phase ran. The header holds no rule that went unused in the week.

## 3. Where I disagree with the owner's rules

1. **Rule 14 is too wide, and it missed the tests that matter.** The worry behind it is right. A wrong negative can steer the lane, and two thirds of checks find an overclaim. But the rule made every gate, filter and verdict a "test" that needs two outside providers at highest effort. Its first day cost 52 rows (F rows 2364-2416): seven contract revisions, 16 contract checks, 26 redo rows. The log's own summary of the redo runs is "all narrowed, none moves a band endpoint or the crux" (CL line 229). `library/test-registry.md` marks all 13 tests as below the bar, rule 14 itself included ("it has not met its own bar", line 30). So the lane can now reject nothing on paper. In practice Neon's gates still hold the crux (F rows 2447 and 2450). A cheaper cure for the same worry: no kill is final, any later run may reopen parked work without a check, and only the Done list and a claimed proof carry the high bar.
2. **The Neon instruction was a mistake as carried out.** One model, in one session per question, wrote the texts that decide what runs. No other model checked them (F rows 2337 and 2340: "Not checked by another model"). Those texts got the lowest bar in the lane. The contract got the highest. The owner has half-withdrawn the instruction. Withdraw the rest.
3. **"Hardest first" is the wrong build order for a step with no known route.** It is right for choosing what matters. Every success that the record cites built its mechanism in an easier model first (section 7).
4. **"Status only by the yardstick" steers toward the proxy.** The one part of the yardstick that can move without a solution is the bare-coupling endpoint. The lead aimed runs at it, and the owner objected on 12-05. A measure that can only say "none" does not steer.
5. **"New models will keep coming" has become the plan.** Rule 13 says "lets keep pushing". The committee reads it as one run per new model, then wait. The Phase X Opus member says it plainly: with no new model and no outside hit for four weeks, "the plan idles the gap" (`committee/X-opus/report.md` line 210). Pushing means work between model releases.
6. **Two rounds and out is too fast for the main line.** At the measured run length, two rounds are about 70 minutes of work. No hard estimate is found or killed in 70 minutes.
7. **I do not disagree with "Clay only".** I take the goal as fixed. I note one cost. The lane has no outside reader. On 12-12 it learned that two outside groups had stated its four-dimensional criterion in early November, before the lane's own rows (F row 2443: one Fable worker's finding, checked by F rows 2444 and 2445, which I did not read in full).

## 4. What to keep

- The claim labels, and the rule that a check is named by who did it.
- Kernel-only computation (owner, 11-20), and rule 13 (e): every Lean note says what the kernel checked.
- One cross-provider check for anything the lane builds on or sends out (rule 12 (a)); none for the rest. Rule 12 worked: check rows were 35 percent of rows from 11-28 to 12-01 and 21 percent from 12-02 to 12-06 (MEASURED). Rule 14 then took the share to 45 percent (section 5.2).
- "Equivalent is not progress" as a rule about credit. Not as a gate on starting work.
- New top models get the crux promptly (rule 13). Then they join the campaign.
- The compact crux text with its list of earlier attempts (the held `brief-crux.txt` of the committee). It is the best input file the lane has.
- The outside watch (F rows 2442-2447). It found prior work that the lane had missed.
- Owner approval of every outward post.

## 5. Evidence: what the process did in two weeks

### 5.1 Method and limits

- A script parsed every table row of FINISH.md: 2,374 rows, numbers 72 to 2452. The window is rows 1644 to 2452: 806 rows, 1.52 MB of row text. A row's date is the first date in its text.
- The kind of a row (attack, check, read and so on) comes from its item name and its first words. The executor is the first model the row names. Both are regex rules. I read about 60 rows against them. Treat each count as right to a few percent, not exact. Known errors: rows 2341-2352 show as "lead" although models ran them; rows 2451-2452 show as governance although they are attacks.
- Duration is the worked time that a row states, for example "Done ... (54 min)". Only 191 of 806 rows state one that my script could read. I corrected nine of them by hand, where the row writes hours and minutes. Rows that state a duration may not be typical.
- Cost is not in the record. 2 of 806 rows contain the word "tokens".
- Topic "families" are the first two tokens of an item name. A line of work can continue under a new name, so family counts overstate churn.
- I ran no independent check of these counts. They come from one script family by one model.

### 5.2 Where the rows went

Rows by kind and by executing model, F rows 1644-2452 (MEASURED):

| Kind | Rows | Share | astra | opus | fable | luna | carbon | grok | neon | lead or unknown |
|---|---|---|---|---|---|---|---|---|---|---|
| attack or proof | 402 | 50% | 216 | 48 | 89 | 0 | 24 | 2 | 18 | 5 |
| check | 259 | 32% | 92 | 121 | 8 | 0 | 4 | 24 | 0 | 10 |
| reading | 61 | 8% | 3 | 6 | 0 | 48 | 0 | 1 | 0 | 3 |
| governance | 29 | 4% | 3 | 12 | 0 | 1 | 0 | 0 | 5 | 8 |
| Lean replay | 19 | 2% | 18 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| redo (rule 14) | 13 | 2% | 11 | 0 | 0 | 2 | 0 | 0 | 0 | 0 |
| repair (rule 13 g) | 12 | 1% | 6 | 1 | 5 | 0 | 0 | 0 | 0 | 0 |
| numerical guide | 11 | 1% | 9 | 0 | 1 | 0 | 1 | 0 | 0 | 0 |
| all | 806 | | 358 | 189 | 103 | 51 | 29 | 27 | 23 | 26 |

Rows by period (MEASURED; one undated row left out):

| Days | What ran | Rows | Attack | Check | Governance | Redo | Reading and other |
|---|---|---|---|---|---|---|---|
| 11-28 to 12-04 | lead-directed: purity campaign, large-N build, weak side, strong endpoint | 514 | 269 (52%) | 167 (32%) | 2 | 0 | 76 |
| 12-05 to 12-06 | endpoint push, then committee phases F onward | 164 | 108 (66%) | 35 (21%) | 2 | 0 | 19 |
| 12-07 to 12-12 | Neon gates, pause, exercise, contract, redo, five crux runs | 127 | 24 (19%) | 57 (45%) | 25 | 13 | 8 |

Rows per day: 121, 139, 67, 95, 42, 8, 34, 82, 82 (11-28 to 12-06), then 16, 12, 62, 13, 9, 15 (12-07 to 12-12).

The lane made about 1,550 commits that touch the lane folder since 11-28 (`git log`, MEASURED). The library holds 2,161 files, 1,377 of them `gap-*` notes.

### 5.3 How long the runs worked

Stated work time, F rows 1644-2452 (MEASURED):

| Kind | Rows | Rows that state a duration | Median | 90th percentile | Longest |
|---|---|---|---|---|---|
| attack or proof | 402 | 104 | 36 min | 80 min | 230 min |
| check | 259 | 46 | 13 min | 35 min | 113 min |
| reading | 61 | 21 | 15 min | 22 min | 70 min |
| Lean replay or build | 19 | 11 | 40 min | 76 min | 240 min |
| repair | 12 | 5 | 20 min | 29 min | 35 min |

- 83 percent of the attack runs that state a duration worked under one hour. 90 percent worked under 90 minutes.
- Seven rows state two hours or more. F row 1657: a Lean build, 4 h. F row 1872: a Neon band run, 3 h 50 min. F row 1896: Carbon on the crux, started by the owner, about 2 h 35 min. F row 2354: the 12-08 exercise, "about 2 h of its 8 h". F rows 2423 and 2439: numerical guides, 544 minutes and about 3.5 hours. F row 2016: Carbon on the crux, started by the owner, about 31 hours of wall clock (the row does not state the work time; it is not in the table).
- So the longest runs that the process launched are two numerical guides, a Lean build and one Neon run. The longest crux run that the process launched and that states a duration is F row 2431, about 108 minutes. F row 2418 states none; the log times bound it at about two hours (CL lines 239-242).
- Stated budgets: median 6 hours for attack rows (171 rows), 3 hours for checks (74 rows), 12 hours for crux runs since 12-10. On the 75 rows that state both a budget and a duration, the median use is 12 percent. 89 percent of those rows used under a quarter. The highest is 36 percent.
- The rows that state a duration sum to about 123 hours. If the other rows ran like them, the window used about 290 hours of attack runs and about 90 hours of checks. That is an extrapolation, not a measurement.
- The owner asked for long sessions on 11-28 and did not get them. F row 1656: "51 min of a 10-hour ceiling". F row 1660: "continuation of the long open session of row 1656 (which stopped after 51 minutes; owner asked for a long session)"; the lead stopped it after about 8 minutes. F row 1661: "about 95 minutes of the 10-hour ceiling".
- The 11-04 review measured the same thing: "Rows 256-262 ran 8-19 minutes each at max effort, against a 5-hour ceiling" (`library/process-review-2026-11-04.md` line 21). F rule 11 (F line 79) was written to fix it: lanes run "in rounds (`deep_lane.sh`, up to 3 rounds of 2 h)" and stop "only at a full proof, a counterexample, or a step attacked three distinct ways". No FINISH row names `deep_lane` (MEASURED). I found no such script in the top two levels of `~/ym4d-lead`; I did not search further.

### 5.4 The direct crux runs

| F row | Date | Model | Worked | Stated budget | End state (the row's claim) |
|---|---|---|---|---|---|
| 1845 | 11-29 | Carbon high | about 1 h | none | "(PUR-io) stays OPEN" |
| 1849 | 11-29 | Carbon high | 1.5 h | none | "(PUR-io) NOT closed" |
| 1896 | 11-29 | Carbon max, owner-started | about 2 h 35 min | none | "(PUR-io) open" |
| 2016 | 11-30 | Carbon, owner-started | about 31 h wall clock | none | crux forms "OPEN"; strong endpoint 0.4838 to 0.4920 |
| 2127 | 12-04 | Fable | about 40 min | not stated | "KILLED at beta = 1, K3" |
| 2330 | 12-07 | Carbon | 53 min | not stated | "states E(r) open" |
| 2336 | 12-07 | Opus 5.5 | about 12 min | not stated | "(3.7) not proved" (CL line 119) |
| 2339 | 12-07 | Grok 4.7 xhigh | 30 min | not stated | "E(r) neither proved nor refuted" (CL line 134) |
| 2417 | 12-10 | gpt-6.2-astra max | about 1 h | 12 h | "equivalent to SeedSA, so the row earns credit at scope and not progress" (check, F row 2420) |
| 2418 | 12-10 | Grok 4.7 xhigh | 1 to 2 h | 12 h | "No mass gap and no entrance." |
| 2431 | 12-11 | Fable max | about 108 min | 12 h | "Rows 2431-2432 keep credit at scope" (F row 2434) |
| 2432 | 12-11 | Carbon | 59 min | not stated | obstruction results; same line of F row 2434 |
| 2437 | 12-11 | gpt-6.3-astra max | 54 min | 12 h | "the return claims no progress" (check, F row 2441) |

Sources for durations: the rows; CL lines 118-119, 131-133 and 239-242. Rows 2417 and 2418 state no duration; theirs come from the log times.

Three points:

- F row 2127 was the "fresh solve-it crux attempt by the lane's strongest model". Its named inequality was a fixed bare coupling, "beta = 1". It ended after about 40 minutes with its own kill.
- The longest run, F row 2016, drifted to the yardstick's movable part. It reported a strong-endpoint move among its results.
- The Phase U Opus member described the pattern on 12-08: "Our attacks on the crux are short single sessions of prose that another model must check" (`committee/U-opus/report.md` line 28), and "Each run starts from the record, not from a living development. Its output is a note. The next run reads notes." (line 90).

### 5.5 Continuity

- By the first two tokens of the item name, the window has 356 topic families. The median family has one row. 336 families (94 percent) begin and end on one calendar day; they hold 69 percent of the rows. 13 families have ten rows or more (MEASURED).
- The largest families: `gap-largen` 49 rows (F rows 1708 to 1782, dated 11-28 and 11-29, after the owner's "Make the large n theorem then? ... we just have to build it"), `gap-weak` 41, `gap-purity` 34, `gap-su2` 24, `gap-crux` 24, `cmtev-contract` 21.
- The largest build of the window, the large-N theorem, ended parked. A later check says "parking the large-N ladder is a fair priority call but excludes nothing" (F row 2025).
- The living documents are not alive. Last change by `git log`: `parts/gap.md` 11-19; `library/t0-skeleton.md`, `t0-tree.md`, `port-map.md`, `route-decisions.md`, `assembly-status.md`, `sa-ledger.md` all 11-17; `library/open-registry.md` 11-27.

### 5.6 What moved and what did not

Moved:

- The strong endpoint: 0.492 to 11/20 (F rows 2116/2117), 7/10 (2118/2119), 0.706 (2152/2154), 0.765 (2159/2164), 0.782 (2165/2166), about 0.790 (2169/2171), 0.800 (2172-2175), 0.809 (2178/2179), 0.813 (2182/2183), 0.816 (2186/2187). All between 12-02 and 12-05. The owner retargeted the strong side on 12-05 (F row 2194).
- The target text. Contract r8 defines Done for every compact simple group (`library/cmtev-contract-r8.md` section 0). It passed rule 14 (b) after seven failed rounds (F rows 2365-2409).
- Tooling: kernel-checked consumers of the seed, and the seed as a Lean statement (F rows 2344 and 2348).
- Knowledge of outside work (F rows 2442-2447).

Did not move:

- The weak endpoint: "existential y_F > 2^2800 (rows 1464/1467), no explicit value" (F line 73).
- Lemmas inside the band: none (F line 73).
- The seed: open in every form (the 13 runs of section 5.4; `committee/X-opus/report.md` line 18: "No route on file makes progress on the gap likely").
- The owner's 12-05 target, Kotecky-Preiss for effective actions (F row 2194). F line 73 says "no weak-side source hands over an action in this class". `committee/D-opus.md` line 103 puts it on the stop list "as a landing pad".

Why, in my reading: the open step needs a new mechanism, and nobody has one. That is not the fault of the process. But the process searches for the mechanism in independent sittings of about half an hour, each from a cold start. It spends most of its other rows on side lemmas, checks of fragments, and governance.

## 6. Evidence: what is wrong

### 6.1 Rules that block progress

**One crux run per model, then wait.**

- The text: "Direct low-block or seed attacks run **only** as one crux run per newly eligible top model" (`library/cmteq-owner-decisions-neon.md` line 67). The Phase Q Opus member proposed gates G1 to G3. Neon softened G1 and adopted G2 and G3 (same file, lines 60-69).
- The pause: "(b) Pause committee phases until a trigger (new top model crux return; daily arXiv scan hit or new row naming a concrete G1'-passing mechanism; or owner target/gate change)" (F row 2340). The Phase S Opus member proposed it. Neon chose it. "The lead applies each recommendation unedited as the owner's decision" (F row 2340).
- The effect: "Crux texts held for the next new top model (none online)" (CL line 134). "committee stays PAUSED (row 2340). Nothing running." (CL line 153). On 12-12: "The committee waits for a row 2340 trigger" (F row 2450).
- Owner sentences have become the trigger. CL line 155: 'Lead treats this as a row-2340 trigger (3)'. CL line 197: "Taken as row 2340 trigger (3)". The owner is now the clock of the process.

**The campaign gate.**

- On 12-08 the Phase U Opus member recommended "one long, continuous attack, written in Lean from the start, where the Lean kernel checks every step" and noted "That needs an owner change to rows 2337 and 2340" (`committee/U-opus/report.md` line 28).
- The question went to Neon. Neon's answer, "applied as the owner's decision": "one strictly two-stage, Checkpoint-1-hard-gated kernel-first campaign" (F row 2345). Stage 2 needed a certificate of a new mechanism first.
- Stage 1 ran "about 58 min" (F row 2350). Then: "STAGE 2 NOT CERTIFIED ... Campaign ends at checkpoint 1" (CL line 193; F row 2352).
- The gate asked for the result before the work. The long attack never ran.

**Two rounds and out, and novelty at the door.**

- Rule 13 (c): "two rounds of a line without a proved lemma at a named coupling in the band end that line" (F line 70). At 36 minutes a round, a line gets about 70 minutes.
- Gate G1' asks a brief to name an "untried mechanism" before it runs. "Equivalent is not progress" (F line 359) is a sound rule about credit. As an entry gate it asks for the idea before the search.

**Rule 14.**

- The text makes "the gates (G1'/G2/G3 and row 2340), rule 13 (d), kill verdicts K1-K4, exercise discard filters, consumer-scope findings and check verdicts used to stop a line" all into tests (F line 71).
- 12-09 after the rule: F rows 2364 to 2416 hold 2 registry rows, 7 contract revisions, 16 contract checks, 13 redo runs, 13 checks of redo runs and 1 Neon row (MEASURED).
- The rule made its own work and then needed a check to cancel it. F row 2410 found "122 paired 14(b) reviews owed". Its check found "real owed runs 0" (F row 2411).
- It contradicts two older rules that are still in the header. Rule 5: "Each proof gets one check ... No hostile-referee passes, no reviews of reviews" (F line 67). Rule 12 (c): "xhigh, not max" (F line 69). The repository rule says "Do not check note by note" (`docs/ai_methodology/RULES.md` line 108 on origin/main).

**Protection on paper, neglect in practice.** Rules 12 (g), 13 (g) and 14 protect a line from a wrong kill. A route under an unchecked obstruction "stays alive and keeps its share of runs" (F line 69). The record shows that lines do not die by verdict. They die because nobody returns to them (section 5.5).

### 6.2 Rules that let weak work through

- **The texts with the most power got the least checking.** F rows 2337, 2340, 2345, 2358 and 2371 are each one Neon session. Rows 2337 and 2340 say "Not checked by another model". They decided what could run for five days.
- **A budget is a label.** No rule asks why a run stopped at a tenth of its budget. Rule 4 says "A lane ends with a proof, every step written, or an explicit counterexample" (F line 66). The crux brief of 12-12 ends: "Keep going until you have a proof, a counterexample, or no further idea you judge has a real chance" (`briefs/items/crux-skeleton-astra63-goal.txt`). Every crux run takes the third exit, inside two hours.
- **An unchecked negative closed a method.** F row 1697 tried the toy-first method that the record credits for the Riemann hypothesis proof. It ran about 34 minutes ("ran 18:06Z-about 18:40Z"), "author only, checked by no one". It concluded "the toy's inequality has no analogue at the crux couplings". No later row returns to the method. Rule 12 (g) says an obstruction that steers gets a check.
- **First drafts overclaim.** Of 259 check rows, 204 have a verdict my script can read. 71 are mixed (some claims hold, some fail). 13 fail. 52 hold with a correction or a narrower scope. 44 hold with no correction found. 24 are other (MEASURED). Rule 12 (g) says the same in words: "The most common failure seen is scope inflation, not falsity" (F line 69). Checks are needed. The fault is what gets checked: prose fragments that nothing builds on.
- **The prior-work rule is not working.** F rules 0b-0e require one registry (F line 54). `library/open-registry.md` is "synced only through FINISH row 391" (`library/test-registry.md` line 15). F row 2443 found outside statements of the lane's criterion that were a month old.
- **Lead bookkeeping errors reach the science.** The lead recorded the round-4 contract verdicts swapped (CL line 218). A check return "sat unlanded for about 30 hours because the lead's waiter matched its own command line" (F row 2427). A brief went out with a wrong stop time (F row 1661).

### 6.3 Overhead that costs more than it buys

- **The committee.** 23 phases (A to D, F to X) with two synthesizers each, since 12-05. The folder has 56 subfolders and 1,012 files. Its own member wrote on 12-08: "More model time went to deciding what to run than to the crux" (`committee/U-opus/report.md` line 92). Phases S and T dispatched nothing (CL lines 137-140 and 160). The Phase X Codex member opens with "I recommend no further dispatch in Phase X" (F row 2450).
- **The contract.** Seven revisions and 16 check rows in one day, for a text that changes no estimate.
- **The redo sweep.** 26 rows, no movement (CL line 229).
- **The record itself.** FINISH.md is 5.6 MB. The row 2453 run began by indexing 2,419 library files (`~/ym4d-lead/astra63-goal/_out/plan.md`, section 1). Every new run pays this reading cost.
- **Dead rules in the header.** Each of these is in F lines 52-80 and is unused in the window, or points at a file nobody has changed since November (MEASURED):
  1. Rule 0, the "Moves:" line in every row (F line 62): 186 rows before the window, 11 in it, the last at F row 2194.
  2. Rules 0b-0e, one registry and one launcher (F line 54): registry synced through row 391; last named in a row at 1701.
  3. Rule 0f, one skeleton kept current, `t0-tree` (F line 55): last named in a row at 1585; file last changed 11-17.
  4. Rule 0, port the account, `library/port-map.md` (F line 60): file last changed 11-17.
  5. Rule 3, `library/route-decisions.md` (F line 65): last named in a row at 149.
  6. Rule 5, `library/t0-skeleton.md`, "Each lane fills one open node and updates its line" (F line 67): last named in a row at 608.
  7. Rule 10, the "Outline (lead):" line (F line 78): last at F row 274.
  8. Rule 11, run to closure in rounds (F line 79): no row names its launcher.
- **Rule budgets.** `docs/ai_methodology/RULES.md` section 7 says: "A rule exists to prevent a named failure. Each change states the defect, a realistic case it decides differently, how it will be measured, and the result that reverts it." Rules 12, 13 and 14 state no measure and no revert condition.

### 6.4 Where the lead's steering distorts the science

- **The owner has said it three times.** 11-16: "First principles not wall in the constraints of our current thinking" (memory file `feedback_first_principles_from_target_not_lane_wall.md`). 12-05: "you seem to be chasing proxies ... every time you prompt the other models, you tend to over constrain what the ask is to them" (memory file `feedback_committee_sets_attack_framework.md` line 11; F row 2196 records it as "lead-written briefs over-constrain the models and chase proxies"). 12-12: the owner stopped two lead-briefed launches after about 4 and about 15 minutes (F rows 2451 and 2452) and dictated his own brief, asking for a plan "that is not influenced by any positioning or messaging from you" (`briefs/items/fresh-attack-astra63-persistent.txt`).
- **The committee did not remove the lead from the loop.** The lead still writes each row and its RESULT summary, which is what later models read. The lead judges which model is an "eligible new top model" (CL line 132). The lead "picks one per model" between held crux texts (CL line 140). The lead wrote the question files that went to Neon, and applied the answers.
- **Neon became steering by proxy.** The charter says the lead does logistics only (F row 2196). Turning questions into Neon answers and then into "owner decisions" is not logistics. Those answers set the gates.
- **Every brief carries the lane's frame.** Briefs state the crux in the lane's reduced forms and carry the gate header. Thirteen runs that stop at the same statement may measure the mathematics. They may also measure the brief. The record cannot separate the two. Row 2453 is the first run that can.
- **The yardstick steered the lead.** The memory rule from 12-02 says to "aim runs at moving an endpoint (for example certified strong-side computation toward 1...)" (memory file `feedback_report_endpoints_not_narrowing.md`). Three days of endpoint rows followed. Then the owner objected.

### 6.5 What the owner said that the process does not do

| Owner (source) | What the process did |
|---|---|
| "instead of quitting, we need a new approach" (12-04, F row 2140); "lets keep pushing" (12-02, F line 70) | PAUSED from 12-07 (CL lines 153, 193). "The committee waits for a row 2340 trigger" (F row 2450, 12-12). |
| "These are not my decisions" (12-09, F row 2371) | Neon's texts still bind on 12-12: a brief "stays held under row 2358 Q2, Neon's recommendation applied by the lead" (F row 2447). |
| "point it at the crux, dont tell it how to solve the issue ... dont put limits on it" (11-29, F row 1845) | Gate header G1'/G2/G3 on briefs; one crux run per model (F row 2337). |
| A long session (11-28, F row 1660) | 51 minutes, 8 minutes, 95 minutes of 10-hour ceilings (F rows 1656, 1660, 1661). |
| "Make the large n theorem then? ... we just have to build it" (11-28, F row 1708); "if the tool doesnt exist, we need to build it" (11-22, memory file `feedback_build_missing_tools.md`) | 49 rows in two days, then parked (F rows 1708-1782; F row 2025). |
| "yes, retarget the strong side to effective actions" (12-05, F row 2194); "we better be making massive progress on the other side too" (F row 2189) | The class is on the committee's stop list (`committee/D-opus.md` line 103). The weak endpoint is unchanged (F line 73). |
| Skeleton first, long drafts, distil, one check per whole (11-03 and 11-04; F line 67; `SETTINGS.md` lines 68-75) | Last "Outline (lead)" at row 274. Last distil mention at row 452. One note per run. |
| "Which direction moves us most to a full solution? Always do that" (11-30, F row 1940) | The committee's answer on 12-12 is to hold until a new model (F rows 2447, 2450). |
| Landing cost must come down; measure tokens (11-14, memory file `feedback_landing_cost_must_come_down_2026_11_14.md`) | 2 of 806 rows mention tokens. |
| The owner is never "asked to pick between scientific forks" (`docs/ai_methodology/RULES.md` line 127) | The committee produced owner questions on scientific forks (OD-S1, OD-S2, OD5, Q1 to Q5). They went to Neon (CL lines 140-143). |

One thing the process does as told: new top models get the crux on the day they arrive (CL line 132 for Grok 4.7; F row 2437 for gpt-6.3-astra).

## 7. Against how hard theorems were actually proved

These are the outside cases that the record itself cites. I read the local copies and the lane's notes on them, not the outside repositories.

| Case (source in the record) | How it worked | The lane today |
|---|---|---|
| Sussman and Alpoge, Yang-Mills existence (`~/ym4d-lead/sa/README.md`) | A ladder: QED3, then YM3, then YM4. "Attempts at digestion should begin with QED3 or an even simpler model". Long generation: 4,007 pages of draft for a 242-page QED3 manuscript; about 61,000 pages for YM4. A second model distils. Parts are refereed and then frozen. A mathematician guides ("under the guidance of one of us [LA]"). | No ladder. Runs of 36 minutes. No distil pass since row 452. `parts/gap.md` last changed 11-19. No mathematician. |
| Alpoge, Riemann hypothesis in Lean (F rows 1690 and 1697; memory file `reference_alpoge_rh_proof_2026_11_20.md`) | "two ideas from a toy setting", then the analogous object. One formal development that grew to its end. | One toy-first run of 34 minutes, unchecked (F row 1697). |
| Alpoge, exotic 4-sphere (CL line 154; `committee/U-opus/report.md` line 28) | Lean, an outline and a write-up, as one development. The Opus member's reading: "he is a mathematician who picks problems with a known route". | Hundreds of notes. The crux has no known route. |
| OpenAI, two-dimensional sigma models (memory file `reference_openai_math_2d_sigma_models.md`) | Many related results in the easier dimension, where the mechanism can be proved. | F row 1139 names the two-dimensional model with the obstacle. No standing line works on it. |
| OpenAI October release (`library/cmtev-skeleton-r1.md` line 90) | One Lean release, which the lane takes as an outside input. | The lane's Lean holds consumers of the seed. The seed itself has no development. |

What these cases share: one development that accumulates for weeks; a ladder from an easier model; long generation, then distilling and a referee pass on wholes; and a person or a persistent session that holds the idea between sittings. The lane's own repository settings already require the middle two (`docs/ai_methodology/SETTINGS.md` line 68, "Three passes", and line 86, "Ladder. Test machinery on easier models of the same step."). The lane's header overrode them in practice.

A fair caution. None of these cases is the mass gap. The Phase U Opus member's reading is that Alpoge "is stuck at the same place, or he has not tried it" (`committee/U-opus/report.md` line 28). The method of the successes does not promise a proof here. It is still the only method on file that has ever produced one.

## 8. Smaller points, and limits of this review

**Smaller points.**

- **A mathematician.** The Opus member lists a human guide among the things "we cannot copy". The owner can copy it in part: one hour of a constructive field theorist on the one-page crux text and the list of failed mechanisms. That needs an outward message, so it is the owner's call.
- **Memory.** The laptop has 8 GB. The Mini's Lean replays run under a cap of about 6 GB. F row 2134 records a kernel replay that is "INCOMPLETE as packaged" at 5.5 GB. A kernel-first campaign will hit this. Spending is the owner's call.
- **Usage.** CL line 220 notes "Claude weekly 88%" on 12-09, the day of the contract rounds and the redo sweep. CL line 181 notes "Laptop Codex weekly 80%" on 12-08. Governance runs on the same allowance as the crux.
- **Row 2453 as of 13:36Z on 12-12.** Its `CHECKPOINT.md` says it has surveyed the record and chosen a direction of its own. It was about 7 minutes old at that time. I make no judgment of its mathematics.

**Limits.**

- I am a Claude model, like the lead and many of the workers. This is one model's reading. It is not an independent check.
- I read the earlier process reviews of 11-04 and 11-06. My findings overlap with the 11-04 review. I reached them from the window's rows, but I am not blind to it.
- Counts come from regex rules over row text (section 5.1). I did not read all 806 rows.
- I checked no mathematics and no Lean.
- The repository rules come from the local ref `origin/main` at 8b11ae2bb9 (2026-11-15), with no fetch. The checkout itself is older (HEAD a13caa4885, 2026-10-11). The remote may be newer.
- Memory files are pointers. Where I cite one, I say so. I did not recount the rows behind them.
- I gave no odds, because the record has none that anyone derived.

**Reading log.**

- Read in full: FINISH.md lines 1-75 (rules, yardstick line 73, kill kinds) and lines 78-79; lines 76, 77 and 80 in part; `GOAL.md`; `committee/charter.txt`; `committee/process-appendix.txt`; `committee/committee.log`; `committee/X-opus/report.md`; `library/process-review-2026-11-04.md`; `library/process-review-2026-11-06.md`; `briefs/items/crux-skeleton-astra63-goal.txt`; `briefs/items/fresh-attack-astra63-persistent.txt` (first 2,400 characters of each line); `docs/ai_methodology/RULES.md` and `SETTINGS.md` on origin/main; `AGENTS.md` and `SCIENCE_WORKFLOW.md` in the checkout; 21 memory files, each named where cited.
- Read in part: `library/cmtev-contract-r8.md` lines 1-116; `library/cmtev-skeleton-r1.md` lines 84-122; `library/test-registry.md` (lines cut at 1,500 characters); `library/cmteq-owner-decisions-neon.md` lines 1-16 and 50-83; `committee/codex-X/report.md`; `committee/U-opus/report.md`; `committee/D-opus.md`; `committee/X-opus/index.md` lines 1-60; `~/ym4d-lead/sa/README.md` (first 3,500 characters of each line); the row 2453 `CHECKPOINT.md` and the head of its `plan.md`.
- FINISH rows read in full or nearly: 1697, 1845, 1896, 2016, 2084-2089, 2127, 2196, 2337, 2340, 2345, 2350, 2352, 2442, 2443, 2447, 2450-2453. About 40 more read in part. All 2,374 rows parsed by script.
- Not read: contract r8 lines 117 onward; `committee/W-opus/`; most phase folders F to V; F rows 2444 and 2445 beyond their summaries; any library note.
- Scripts and indexes are in the session scratchpad and are temporary. This file is the only file I created outside it. I edited, committed, pushed and posted nothing, and I launched no model.
