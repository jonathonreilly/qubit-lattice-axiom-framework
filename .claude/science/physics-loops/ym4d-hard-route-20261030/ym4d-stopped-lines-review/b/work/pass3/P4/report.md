# P4: attack on the spending advice of review.md (section 1.5) - working report

Checker: Claude Opus 5.6, subagent. Started 2026-12-24. Files read are named as I go. B53 = record/ym4d-fresh-attack-astra63/build.md, T56 = record/ym4d-method-transfer-astra63/transfer.md.

## Notes (in the order found)

- N1. The plan of row 2583 uses (1126) in ONE place: the recovery step (17), `next-plan-2583-astra63.md` L483 ("This is the only information recovery input"),
  through (28) of `plan-A-astra63.md` L540-604. The check says the same: `next-plan-2583-astra63-check.md` L136 (row of (17)).
- N2. Run R (first run of the plan, done, rows 2585/2586) is about the finite periodic SU(2) Wilson transfer. Its text says "No work on the base" (plan L169). It does not use (1126).
- N3. Run X (second run, row 2587, dispatched) says "No verification or replay of the base" (plan L181).
- N4. The plan's author decided against paying for the base: L73 "We are assuming the inputs for gap research, with no verification or replay of the construction";
  L111 "I would spend no initial slot on simulation, an improved bare endpoint, another method survey, or verifying the supplied base."
- N5. Record says nobody checked (1126) and its lemmas: `plan-A-astra63-check.md` L34, L169, L172, L176; `plan-B-astra63-check.md` L141, L654-658.
- N6. (2026-12-24, second session.) `review.md` changes while I work (now 946 lines, section 1.5 = L285-351, spending paragraph = L68-70). Line numbers of review.md are re-checked at the end.
- N7. QUESTION 1, main find. Row 2459 (`record/ym4d-two-slab-astra63/solution.md`) proves by another route the same kind of statement as (1126), for SU(2) with S:
  (95) L1984-1992 (near kernel "can be taken from the reference cube", error C exp(-c d_h^{1/3})) and (117) L2363-2371 (on every four-dimensional torus with sides >= P_0 divisible by four,
  same beta_N and step parameters as ONE reference cube, any common pins, source and missing data at distance s: mean TV <= C exp(-c d_h^{1/3} s), "uniformly in the volumes, the choice of pins and N >= h").
  Iterated over the levels h > m it is used for the whole finer history in (84) L1732-1734 and in the proof of (125) L2495-2500 (error C V_s exp(-c p d_m^{1/6})).
- N8. (117)-(124) and (95) were CHECKED by three other-provider models: Fable row 2460 (`check-2459-b1-fable.md` L127-154, L78, L219), Grok row 2461 (`check-2459-b1-grok.md` L124-141, L183),
  Carbon row 2462 (`check-2459-b1-settle-carbon.md` L112-146). All three conditional on (74), the one-step estimate (solution.md L1585-1716, pinned version L1755-1763), which none of them re-proved
  (Fable L17: "which I did not read in full"; Grok L5; Carbon L146 "CITED"). (93)-(104) read as intermediate by Fable (L13).
- N9. So the cheapest open item on this side is (74): about 135 lines + 9 lines of one file, not a chain of 10,000 lines and not a compile of 37,657 modules.
- N10. I read B53 L16030-16240 (Lemma 455, Theorem 456, Cor. 457, Lemma 458, Cor. 459, Lemma 460, Theorem 461, Lemma 463, Theorem 464). I re-derived Theorem 456 (two-copy signed projection): no error.
- N11. QUESTION 1, consequence. The plan's ONLY use of (1126) is (31) of `plan-A-astra63.md` L584-591: for one tree-gauged coordinate, given its own output band and earlier coordinates as pins,
  the conditional law with and without the opposite lists differs in mean TV by exp(-c H d^{delta/2} log t). That is word for word the content of the CHECKED (117) of row 2459 (pins = previous site groups of level h plus
  observed U_{h-1} links; target = any level-h groups or level-(h-1) observations at distance >= s; SU(2); sides multiples of four; reference step parameters). plan-A works at sides that are multiples of four (L544).
  With s = H d^{-1/6} log t, (117) gives t^{-cH d^{1/6}}: same bookkeeping. So the live plan does not need (1126) at all. (ARGUED, my comparison of statements.)
- N12. The one input of (117) that its checkers cited, (74), has a CHECKED twin: Theorem 191 (517), B53 L8602-8608 (any period, w >= b^90, any fixed list Q of extra common pins, extra observed bonds allowed), verdict HOLDS in
  `check-2453-s68-72-fable.md` L87-99, L201 (row 2458). So one-step locality (517) and all-boxes/all-distances locality (117) are both checked on file; what is missing is only the remark that one feeds the other. (ARGUED.)
  A third, unchecked derivation of the one-step estimate: (66) of row 2465, `ym4d-two-slab-b-astra63/solution.md` L1021-1034 (run told not to read others).
- N13. QUESTION 4. Reason on record why the compile was not resumed: committee Y (row 2479/2480 phase), Opus member, `record/committee-Y/opus/report.md` L228-233 "What not to spend effort on: ... The November premises (the H2 replay,
  the graph-evaluator identification) before a crux form is proved on that family (rule 12 (b))"; same in `record/committee-Y/opus/index.md` L81-82. Carbon member: resume only on the cached build and to close H2, i.e. the EDITED files
  (`record/committee-Y/carbon/report.md` L69, L105; `carbon/index.md` L19), "Reject / Defer" a cold replay (L73).
- N14. WRONG STATEMENT in 1.5, check B ("What has not been done: ... a compile of the cited release files"): row 1455 (FINISH L1546) compiled the Sussman-Alpoge release at this very commit 3932084a9b82 on 26 November: `lake build Formulation Challenge`
  exit 0, `lake build Reconstruction` exit 0, "Build completed successfully (21286 jobs)", axioms of the two headline theorems exactly propext, Classical.choice, Quot.sound. The release has 12,591 project files.
- N15. Calculation 2: `python3 -I work/pass3/P4/deps_b53.py <build.md> <starts> <targets> [sec]`, a trace of the citations inside B53 (4311 blocks, 3696 equation tags, 1760 numbered results).
  Starts: the plan's consumer (Theorem 1731, (3459), (3615)) and its other named inputs ((541)-(543), (1689), (1691), (1692), (1941), (1965), (2022), Theorem 953). (1126) is NOT reached, by equation and theorem numbers
  (657 and 347 blocks reached) nor when every section reference is followed too (1858 blocks, an over-estimate). (979) is reached only through "Thus as in (979)" (L30253), a comparison of method, and (982), (981), (974) only
  through a remark that (1889) is NOT used (L34533) and a reference to the choice of Q (L28919). So inside the plan (1126) enters in the recovery step (17) and nowhere else. Heuristic: it sees printed citations only.
- N16. The same trace: Theorem 1731 rests on B53 sections 859-908 (L46921-49039), for example (3498) <- (3476) <- (3084). Row 2480 (FINISH L2588): "Upstream sections 859-908 (ANEC and mass-wave package) have no second-provider check."
  That is a larger unread input of the plan than (1126), and it is needed also in the case in which (1126) drops out (plan L550). It too is needed only at the end. `review.md` does not mention it.
- N17. What is still unread by any checker on the route (74) -> (95), (117): the proof of (74) (`solution.md` L1585-1716, pinned one-site form L1755-1763) was read but not re-proved by Fable ("rests on (17)-(28), (43)-(52), which I did not
  read in full", `check-2459-b1-fable.md` L17). Of these inputs (18)-(27) were checked by Carbon (row 2464, `check-2459-a-carbon.md` L62-66), (43)-(52) (L1092-1218) by nobody. So about 270 lines. I read them once: no error seen. This is not a check.
- N18. Why the compile of row 2471 was not resumed, second part. The usage limit that stopped it ended early: on 18 December the account came back and the owner said "Start all three"; rows 2485, 2486 and 2488 were started, the compile was not
  (row 2494, FINISH L2602). The two members of committee Y had split the day before: Opus against it "before a crux form is proved on that family" (`record/committee-Y/opus/report.md` L232-233); Carbon for resuming it after Theorem 1731 holds, to close H2,
  the EDITED files (`record/committee-Y/carbon/report.md` L69, L105); Theorem 1731 did hold on 17 December (row 2480). No row records a decision between the two. Remaining cost by the run's own rate: 11,645 modules at about 3.54 s, about 11.5 hours of machine time,
  then the edits, which touch 2,349 modules again (`record/ym4d-lean-replay-astra63/checkpoint.md` L12, L14).
- N19. Outside row 2456's own file nothing uses (483) or (494). FINISH names row 2456 in L2564, L2571, L2575 only (launch rows). `review.md` never mentions row 2459's (117), row 1455, row 2494 or committee Y.
- N20. Limits of the comparison (31) = (117). (117) is stated for one reference history; that its constants are the same for all tuning periods of the reselected family follows from the common bands (`solution.md` L115), but nobody wrote it down.
  The density bound that plan A takes from (546) has its counterpart at `solution.md` L1761. Both routes take the same hypothesis S and the same reselected family (Lemma 198 of B53), so (117) does not remove that hypothesis.

## Conclusion

**THE ADVICE IS WRONG.** Neither check should be paid for first. I found no error in either result as far as I read.

1. Already checked, in the part that the live plan needs. The plan uses (1126) once, for (31) of `plan-A-astra63.md` (L584-591), through plan L483. (117) of row 2459 (`solution.md` L2363-2371) states the same bound for SU(2) on the same boxes with the same
   reference parameters. Three models by three other providers found that it holds, each given the one-step estimate (74): Fable (row 2460, `check-2459-b1-fable.md` L154), Grok (row 2461, `check-2459-b1-grok.md` L124), Carbon (row 2462, `check-2459-b1-settle-carbon.md` L112-122).
   (74) has a checked twin, (517) (row 2458, `check-2453-s68-72-fable.md` L201). That these pairs say the same is my own comparison (N11, N12, N20).
2. Not needed soon. Order of the plan: R, X, H only for a join (L124-126). R is done and open (rows 2585, 2586), its missing step is being worked on (row 2589), X is running (row 2587). The texts of R and X forbid work on the base (L169, L181), the author would spend
   "no initial slot on ... verifying the supplied base" (L111). In the plan's best case (17) and with it (1126) drops out (L550). If (1126) fell, (117) would replace it. The plan would not be abandoned.
3. The compile tests the release, not (1126), which is a chain of prose. The plan needs the edited files (B53 L8884, L8900; plan L73), not the unmodified release. The record chose other runs when the machine was free (N18).
4. Check B: nothing leans on it (N19), and the compile that it asks for was done on 26 November (row 1455, FINISH L1546).
5. No line of the part changes its verdict: by the review's own tables they end at the seed either way (L231, L867, L868).
6. If one small thing is paid: (74) with (43)-(52), about 270 lines, one reader, no compile (N17). Not before R or X returns something.

### Wrong or misleading statements of section 1.5 (line numbers of the version of 24 December 00:26, 949 lines)
- L288 "that other lines already lean on": wrong for (483) and (494).
- L288 "that no row has checked": true of (1126) as stated, but it leaves out that the part the plan uses was checked in rows 2460 to 2462 as (117), and its one-step core in row 2458 as (517).
- L298 (and L69) "rests on it": one late step, replaceable, absent in the best case.
- L299-300 "it would settle ... the short-distance loss that rows 2271 and 2287 left open", and L318 "paid once and for all": against the review's own L224, "not on one slice as (8.1) asks".
- L315 "The unmodified release is enough": wrong for the use named under "Why first".
- L316 "No later row resumed it": true, the reason is missing (N18).
- L317 (b): the author is an OpenAI model, so a Claude reader already is another provider; the record asks for one check "by a model other than its author" (FINISH L71, said of tests); for results L69 (a) asks for a cross-provider check, and (d) for "batched Claude Opus checks at chain end".
- L350-351 "What has not been done: ... a compile of the cited release files": wrong, row 1455.
- L351-352, the two-copy comparison "deserves the second reader's attention first": T56 L9250 lists it among the inputs that the shorter proof of (483) does not need. It can matter at most for (439), the October leg.

### Calculations
Two: `closure.py` (import graph of the 131 copied Lean files; it could not show the closure, since the copies are incomplete) and `deps_b53.py` (N15, N16). Output of the second was read on screen only. `.tags_859_908.txt` is a list of tags used as its input.
That every cited Lean file lies in the build of row 1455 is inferred from its job count: 21,286 jobs, less 12,591 project files, leaves 8,695, about the size of Mathlib (8,639 cached files in the November run). It was not traced.

### Not read
- T56: the two-copy comparison itself (L3208-3280, L7830-7850, L8003-8022), L7416-7458, and everything outside L8560-9300 except single lines.
- B53: L8128-8559, L9120-16029 and L16241-18269 except single lines, so Lemmas 172-182, 205, 206, 213, 214 and 537, 538 were not followed step by step; sections 859-908.
- Row 2459: (17)-(28), (75)-(92) of its file except the lines named.
- The Lean files: none of the November release (not in this folder, so L304-307 of the review is untested), of `work/pass3/sa-release/` only headers of three files. The large run files T63, B53b, cube-attack, link-cov and `_astra-thread/`: by search only.
- In `work/` I also saw the names (not the contents) of the files in `work/`, `work/pass3/`, two sister folders and `tools`.
