# Audit of `work/table.md`, entries 1 to 42

Written 2026-12-23. Complete: sections by entry in the order in which they were read, closing list at the end.
Notation: `note.md:N` is line N of a file in `record/library/` unless another folder is given; "row N (LM)" is row N of `record/FINISH.md`, line M.
"Weight" says how much the problem matters: high (changes the verdict or hides an open step), medium (the reason is wrong or its scope is too wide, the verdict survives), low (a detail).

## Sections by entry


### Entry 5. Local-gap criterion PA_g ("Knabe type")

- The refutation is real, but it hits one criterion only: the *pair angle* of two coloured block updates (||E_B E_C - E_{B∪C}|| < 1/160). The title "Local-gap criterion PA_g (Knabe type)" together with the label "rightly stopped" can be read as if finite-size gap criteria as such were excluded. The record says the opposite three times: `gap-crux-exercise-astra.md`:1317 ("a refutation of **my specific PA input for this cover**, not of Knabe criteria"), `gap-pag-allcover-astra.md`:485-491 (the gap of the sum of the updates in a group "is also a different operator statement. Neither is refuted by (12)"), and later `gap-k2-t2-representation-check-astra62.md`:65 ("The source explicitly leaves patch sums and other Knabe criteria open").
- Even for PA_g the range on the way to the continuum is not closed: `gap-pag-allcover-astra.md`:503-512 and `gap-pag-allcover-check-opus.md`:213 ("Nonsymmetric covers at arbitrarily large beta remain OPEN"). The entry gives the two ranges correctly but does not say that this one is left.
- The true patch-sum criterion was proved later as an implication (rows 1254/1261 and 1262/1271; `gap-solve30-check-opus.md`:419 says it is different from PA / PA_g). So the live form of this line is entry 27, and the entry should say so.
- Label: "stopped" is right for PA_g on product-box covers up to beta = 64; for the method the honest label is "parked". Weight: medium (scope). No untried step with a method.

### Entry 9. Curvature criterion (G2)

- Nothing excludes the target. `gap-gamma2-astra.md`:663-669: "No such bound or SU(2) counterexample is supplied", and two next steps are named there (estimate the mixed terms of (27), or build a collective slow mode). Check 815 confirms the equivalence and adds that the sentence "no probability estimate can replace (27)" is only a judgement (`gap-gamma2-check-opus.md`:123). "Equivalent" is the reason given, and the reviewer's own brief lists that as a weak reason. By the definitions used in the table this is "parked".
- "Proved up to beta 8/27 only (818)" is out of date and too short. In row 818 the range 8/27 holds only on periods divisible by 82; on all tori it is 1/4 (row 818 L905, check row 829 L916). Later rows extended the uniform Langevin gap, which is (G2): to 0.400 (rows 1845/1848), to about 0.418-0.426 (row 1856) and to 0.438 on every torus with periods at least 10 (check row 1871 L1957).
- "Superseded by 0.816" is right only for the seed range. Rows 2186/2187 prove a convergent cluster expansion on tori with even periods at least 26; they do not claim a Langevin gap.
- Weight: low. All of this is strong coupling, and no later row found a way to order-one coupling (row 2014 L2099 proves that a pointwise version fails at 51/50 and leaves the integrated version open).

### Entry 27. Solve chain on (N-phys)

- "Rightly stopped" does not follow from the text of the entry. "No upper bound of any kind" is a missing method, not an exclusion. The criterion of row 1262 is proved and checked (row 1271: every statement HOLDS), it is not a restatement, and its input was never refuted: `gap-solve30-astra62.md`:450 is labelled OPEN. By the table's definitions this is "parked".
- The size argument is about the wrong use. "At least 47 sites wide (636 small cubes with the constants as printed)" decides against a finite computation at one coupling. The criterion is meant for boxes of fixed physical size with small cubes of side about beta^2 (`gap-solve30-astra62.md`, eq. (16), :174 and :194), and there the ratio R/s is as large as one likes, so the width is no obstacle. The missing input is only the inverse-square size of the local constant for good surroundings (:194, :450).
- "The local input has no first lemma" is too strong. The same note proves the local inequality for *every* surrounding with constant 2^-8 exp(-440 beta t^3) (17), the equivalent integrated-correlation form (35), and that the two known slow modes lose their variance in the full law ((28), (31), (32)). What has no first lemma is the step from (17) to the inverse-square size.
- "No upper bound of any kind on the neutral sum" is not literally true: rows 1151 and 1153 prove the first upper bounds on the full endpoint at a physical size (L1243, L1245); they still diverge with the cutoff (check 1152, L1244). Low.
- Not mentioned: (SL)/(RR) of row 1258, a one-scale input with a checked consumer (check 1265, L1356), listed as open and "not attacked" in rows 1260, 1264, 1267. It is a sufficient and stronger form of the seed, so it is no step of kind 3.
- Weight: medium (label and reason). No later row continued the criterion; rows 2545-2564 cite it only as an ancestor (`next-plan-2564-astra63-check.md`:360-361).

### Entry 28. Outside preprints

- The deciding sentence, "Without them no step is left: the inputs are stronger than the seed", is wrong as a general statement.
  - Compared with the seed (column "Versus N-phys"), only the full thermal seed is called stronger in the source quoted; all others are called stronger only than Q, a test on the finished continuum theory. For the slab bound (A-M), the block relaxation bounds (BP, BP_0, B-local), (B-D) and Zeng's criteria the same table says "Different in kind", and "Different in kind" is defined as "no ordering of the stated finite estimates is supplied" (`prior/gap-onebound-read-sol.md`, "Pairwise comparison").
  - The main input is equivalent to the seed, not stronger: rows 1295/1311 (L1386, L1402) at one coupling, and later rows 2443-2445 (L2551-2553; checked twice): (B*) equals the seed up to side factors 2 and 32, the one-cube datum up to 2 and 16. Row 2444 even lists outside tests that are strictly weaker than the seed; the record already has them (N(r), rows 2281, 2297).
- The slab route was left open by its own check: "The four-dimensional SU(2) slab route remains OPEN ... They establish no obstruction to Theorem D, its patch criterion, or the periodic mass-gap problem" (`gap-slabm-check-astra.md`, RESULT line). Row 1277 (L1368, author only, never checked) then reduced it to one question, boundary frame order (FO)/(FO-W), "OPEN", and says that its direct numerical test "was designed in my notes but not run" (`gap-mini-solve-an-opus.md`:330). No later row takes this up. The entry mentions none of it. The note gives its reason for not running the test: "a run would not change a decision" (:332-333). The test could only close the route, because frame order is what is expected; so it is unfinished business and not a way forward.
- The line did not end at 1257: see 1277, 1295, 1311, 1693, 2442-2445.
- Label: "parked". Weight: medium.

### Entry 10. Strong-coupling thresholds and area law

- "Each method has a proved ceiling" is too wide. The ceilings 1/3 (single links, `gap-seed23-opus.md`) and 2/3 (worst-case single sites for the area law) are proved. But check 847 (L934) rejects the proposed ceiling of row 833 ("Proposition L's universal ban on a strict count improvement FAILS"), and check 857 (L944) leaves the star-block route for the area law open ("No area law past 2/3; (SE) OPEN").
- Weight: low. All of it is strong coupling, and the area law is not needed for the gap. Verdict right.

### Entry 22. Anisotropic face bridge

- I repeated the one-loop test independently (Ricci flow of the metric of the stacked sheets, transverse lattices 4^2 to 16^2, a few seconds, nothing written): one free sheet gives exponent pi, the face with full transverse coupling gives 11.1. The budget is (3/2)(3 pi^2/11) = 4.04 (rows 1542, 1550: "(FACE-RATE_c) with c < 4.04"). So the number 11 is right, and way B of row 1108 (face bridge at all large couplings) is closed at one-loop grade. That is an argument and not a proof; the entry should say so.
- "The only route to the continuum" is not what the record says. Row 1108 names two (`gap-br2-direction-fable.md`:181-193): way B, and way A = bridge in the window 2.3 to 2.6 plus a carry to finer cutoffs. The test closes only way B. Way A has no method either: the carry is "the open selective inequality" again, and (MON-L) there "is not weaker" than the fixed-coupling gap it should give (rows 1108, 1115).
- "On small boxes the comparison is false at large coupling" is numerical (two independent double-precision programs, rows 1085-1088, no proof), and in the window the sign was right on every box tested (rows 1089, 1090). Row 1101 ends "neither killed nor validated".
- Not mentioned: a second route in the same rows, a continuity argument along another anisotropic path (BR-3, first open statement (LIN-path), row 1072), stopped as "blocked-stronger"; and check 1079, which reduced the verdict of row 1076, that all eighteen of its vectors fail, to "no completed reduction" and says of the mixed fundamental-adjoint path: "The proposed path itself is OPEN" (`gap-bridge-vectors-check-astra.md`:559). A later audit reopened it and never ran it ("reopened, not run (low bearing)", `test-registry-check.md`:62). No method is named for its second step, so it is not a step of kind 3.
- Verdict: "rightly stopped" is acceptable for the continuum, on the strength of the one-loop test only. Weight: low.

### Entry 23. Infrared measure first (V4)

- "It holds once the couplings are matched" says more than the check. With matched couplings the renaming still needs "a difference contraction on full laws in the class, which is OPEN" (`gap-ir-first-check-opus.md`:515-517). It holds only under condition (6), which asks that the laws themselves approach the Wilson laws at every fixed depth; (6) is "a UV and identification statement, OPEN" (:526-528). The note says plainly that "no impossibility theorem for V4 has been proved" (`gap-ir-first-astra.md`:437-438).
- So the reason is an equivalence under an extra open condition, not an exclusion. By the table's definitions this is "parked". Weight: low to medium. No step with a method is named, and no later row takes it up.

### Entry 31. Moving sites

- The verdict holds for the forms that were named, but the entry should say on what it rests: one author's argument, "author only, checked by no one" (row 1274, L1365). The two lemmas are proved; the verdict itself is labelled ARGUED.
- The closing sentence gives a weak reason. A move that "costs energy" is exactly what the note asks for ("a move whose cost no lattice symmetry removes and that differs between SU(2) and U(1)"), so it cannot be a reason to stop. The note's own reason is another one: the cost of such a move is a colour twist on the block boundary, which is the object of row 1273, so the opening was handed to entry 30 and ended there.
- Weight: low.

### Entry 35. Mechanism search

- (SHELL) and (BUB): the entry is right. (SHELL) is open and nothing uses it (check 1389); the literal (BUB) is not selective (check 1385).
- "The premise of C7 fails at every coupling" has a scope the entry drops: it was shown for one block map, the product of two links, with constant multiples of the physical metrics (rows 1409, 1411). Check 1411 names what is left: "a different block map or metric with a different horizontal distribution, or a bound on the variance term in (3.9)" (`gap-c7-submersion-check-opus.md`:285). It also gives a second obstruction that does not depend on the map: the fine measure itself has no positive curvature floor above beta = 1/3. With that, the class is closed as a pointwise curvature argument, and the verdict stands.
- Weight: low.

### Entry 38. Renormalization step by computation

- The label does not follow. The first reason excludes one kind of certificate (a single radius for all errors). The second is a negative result of a search for a signal. The third, "the lead moved on", is a change of plan. None of them excludes the method. The record says so itself: check 1675 (L1765) finds that "'ruled out by cost' overstate rows 1418/1468-1469", and check 1469 (L1560) lists row 1418 among one-step estimates at order-one coupling that are on file, with "no next centre with a strict decrement" as what is missing.
- Not mentioned: row 1418 designed the replacement for the failed certificate, a verifier that keeps the errors in separate signed sectors, and named the test for it: one signed inclusion of a 2^4 block in all four directions on beta in [2, 2 + 1/256] with a written pass criterion (`gap-rg-step-sizing-astra62.md`, "Next two rows", item 2). Rows 1421-1431 only ran the gate in front of it, a search for a response that is absent in U(1) and in five dimensions, and because the gate failed the inclusion itself was never attempted (rows 1421, 1424, 1425 and 1430 each postpone it; no later row has it). The record later decided that such comparison tests are guides and not exclusions (rows 2020-2036). The same later audit takes back the cost argument: the figures of row 1418 "price implementations", there is a "GAP for closure by count", and the instruction is to "keep symbolic, inductive, compressed, and block-family certificates live" (`gap-obscheck-medium-astra62.md`:59 and the row W2 of its verdict table).
- What the step would give: one local inclusion at one coupling, with no use until a whole chain exists, and check 1469 says that no suitable next centre is known. So it is specific and untried, but its value is low.
- Honest label: "parked". Weight: medium.

### Entry 41. Block map of the public construction

- Verdict right at the scope stated. Two precisions. The numbers 2^2800 and 2^40 are the choices made in the public proofs; "the optimal floor and the least admissible side remain undetermined" (`lean-step-side-read-check-astra62.md`, RESULT line), and row 1464 calls the side a convention. The curvature refutation (row 1466) is by one author, unchecked, and covers the uniform form for 1 <= beta <= sqrt(L)/3; the form relative to a small positive coupling readout "remains open" (`gap-ld-adapted-astra62.md`:17).
- Weight: low.

### Entry 18. Log-Sobolev and hypercontractive chain
Verdict right. The row range stops too early, and one named test is missing. Weight: low to medium.
- The line did not end at row 988 or 1000. Row 1021 (L1112, check 1023 L1114) ranked this very line first after the checks (route "LC", level convexity as carrier to (LSI-br)), attacked it, and wrote down where it stops: a pointwise roughness bound (R-pt) and "a unit-level log-Sobolev inequality for a gauge-invariant variable of one slice. The second is the wall in log-Sobolev form" (`gap-registry-after-checks-max.md`, 7.2 point 5). This is the better last word for the entry.
- The reason given for discounting row 982's shortfall ("one power of log(1/a), which Theorem T allows") is the reviewer's. The record withdrew the shortfall itself: "T3 FAILS as a discard test" (same note, 6.4; check 1023: "CORRECT given (K3)", meaning no valid benchmark is on record). So this obstruction is gone for a stronger reason than the entry says.
- "Counterexample in the form that the seed needs" holds for the supremum over all tilts only. Check 972 leaves the quotient form, the integrated form and (ABS-flow) open; the note of row 1021 (4.2, B6) says the same. The entry says this for the averaged form only.
- Not mentioned: row 975 (`gap-ymcons-opus.md`, 8.2) named three next steps. The first (ESC) was run in row 976. The second was never run: the share of bad blocks at typical tilts, beta 2.3, sides 8 to 16, block side 2, with the criterion fixed in writing (above 0.05 the bookkeeping of Lemma DEF is dead; below 1e-3 and falling with the side it is "worth a proof"). The third, a reading on whether weak mixing gives a local block image in d = 4, was never made. I found no later row on either (search of rows 976 to 2600).
  Value: small. The test is numerical, and the note itself says where the route dies afterwards: "a local recovery estimate that nobody has" (2(f)).

### Entry 20. K7 separators, (CAS), (NP), compactness, far field
Verdict right. Weight: low.
- "The compactness half is proved, and the other half stops at one lemma" leaves out a second open input. Theorem CR is proved only "given (BDD-Delta)" (`gap-compact-rigidity-max.md`:18; check 1019, L1110: "(BDD-Delta) the only extra hypothesis"), and (BDD-Delta), a bound on the Casimir free energy along the trajectory, is itself open. The architecture stops at two statements, (LIOU) and (BDD-Delta), not at one.
- The rigidity half was continued after row 1017 and the entry does not list it: row 1028 (L1119) with checks 1030 and `gap-uv-rigidity-check-astra.md`. The second check rejects the author's claim that keeping the ultraviolet value c is equivalent to the target when c is finite: it is "necessary for (W) and can be strictly weaker". That statement (PLATEAU) is on record as open "with no mechanism", so nothing changes in the verdict.
- "Fail in an example": five of the ten kills at `gap-afield-a-max.md`:917-926 (A6 to A10) are marked ARGUED there, and the broad claim of that note (no soft proof of (BDD-Delta) exists) FAILS in both checks (rows 1031, 1033).

### Entry 24. (RESP-TR), CONV-swap, (L3)
Verdict right. Weight: low.
- "No other condition is proposed" is not what the record says. Four other conditions are on file and marked open: the original two-sample form (CONV-two) and the scale-normalized Rbar form of (H-ent) (row 1118, L1209), (H-two-N1), "one bounded neutral core observable at a time" (check 1120, L1211), and (H-two-col) (check 1123: "The fixed-group Rbar consumer, a consumer for H-two-N1/H-two-col, and law-stable coupled alternatives remain open"; again check 1607, L1698). What is true is that none of them has a proved consumer together with a method.
- The number K of (DS-W) was taken up later: rows 1511 and 1514 show that the raw-link form fails at sides 1 to 10 for beta >= 2.3 (entry 45). The entry should point there.

### Entry 26. Council route (A): commutator extraction in a slab
Verdict right. Weight: low.
- "Strictly stronger than a gap uniform in the volume" is proved in a comparison model (a local link-refresh evolution, `gap-slab-a-check-opus.md`:416, "among local transfer evolutions"), not for Wilson SU(2). For Wilson only one direction is known: (A) gives the gap.
- Not mentioned: a named refutation test that was never evaluated. The volume bound (1) of `gap-slab-a-astra.md`:70-87 says that (A) fails if 51 percent of the centre signs put on disjoint plaquettes of one slice can be read off the slice a fixed physical time later; "I have no estimate that makes M_N tend to zero there". No later row computes it. It can only close the route, so it is of small value.

### Entry 30. Blocks along three axes, tilings
Verdict right. Weight: low.
- The strongest reason is missing. The same check says that the step would not be enough even if it were proved: "Even if (15) were proved at every scale, it loses a factor 1/2 per doubling ... it cannot raise it to the size (N-phys) needs" (`gap-owner-tiling3-check-opus.md`, closing list, point 5). So this step would not reach the goal even if it were proved, which is more than "equivalent to the bound it should prove". The tiling idea as such stays unrefuted ("Nothing here proves that no tiling can work").

### Entry 39. Mechanism candidates
Verdict right. One sentence is wrong. Weight: low to medium (a reader would draw the wrong lesson from it).
- "None of the facts used tells SU(2) from U(1)" holds for the first candidate only (`gap-mech-candidate-check-opus.md`:151). The other two candidates were built on a commutator, which is the identity in U(1): "On compact U(1) it acts as the identity on every charge" (`gap-mech-candidate3-astra62.md`:30; also :183, `gap-mech-candidate2-astra62.md`:193, and check `gap-mech-candidate3-check-opus.md`:148, "U(1) commutator trivial; SU(2) adjoint 1/9").
- They failed for other reasons. Candidate 2 leaves the neutral spectrum of the transfer operator unchanged ("zero spectral improvement by (12)", same line 193). Candidate 3's factor is exponentially small in beta. What candidate 3 does not tell apart is four dimensions from five and SU(2) from SU(3) (:183, tests (t2), (t3)). So the lesson is the opposite one: telling the group apart is easy, a gain that survives in the neutral spectrum is what is missing.
- Two named tests were never run: the inverse-moment test on beta in [2, 513/256] (row 1438, called not feasible as posed by check 1440) and a test for a minimum cost above 10 for words with 5 beta (row 1439; check 1441, L1532: either result only moves the closed class from 4 beta to 5 beta). Neither has value for the goal.

### Entry 40. (GC) and the loop-soup port
Verdict right. Weight: low.
- Not mentioned: the record's own argument that (GC) cannot hold below the correlation length was thrown out. Check 1223 (L1314): "FAIL: row 1197's (GC) collective-coordinate obstruction as a no-go inference ... and its three attacks"; check 1452 (L1543): "(GC) on the band and row 1197's correlation-length claim stay open". So nothing excludes (GC); it has no candidate.
- "A free photon field satisfies the condition too" is the reviewer's remark, not a finding of the record, and should be marked so. It is sound. The nearest thing on record is weaker: for a finite list of readings the averaged and the chessboard form are proved for compact U(1), Villain U(1) and SU(2) in five dimensions too (`gap-gc-astra62.md`:200-207).
- (GC) also has a third reading, "the same in the chessboard sense" (`gap-mini-solve-g-fable.md`:203, :230-231), between "typical" and "all" surroundings. The entry names two only. The conclusion does not change, because the chessboard form is the one just mentioned that massless models pass.

### Entry 1. Zeros of the partition function
Verdict right; both halves of the reviewer's count agree with what I get (needed half-width pi/(2 x 4.04) = 0.39; limit on a periodic torus 11/(12 pi) = 0.29, `gap-skeleton-max-b.md`:456; limit with free walls 11/(6 pi) = 0.58, same file :467). Weight: low.
- One of the five conditions in the title was supplied later: row 1284 (L1375), Corollary AS, gives "C^(-1) beta^(-p) e^(-c beta) at most a(beta) at most C beta^p e^(-c beta) ... the weak two-sided form of row 680's (2L)", given the account's one-loop theorem (one author, no check found). It does not help with the condition that matters, no zeros at couplings of order one.
- Rows 988 and 991 (the same route without the scaling condition (SC)) and rows 1163 and 1164 ((W) written as a signed test on these zeros) belong to the line and are missing from its row list. The test that row 2152 was sent to do, the zeros of the 2^4 torus nearest to [0, 1], was not decided ("the falsifier is not decided"). It could only refute.
- Not mentioned: the record has numerical values for the nearest zeros, about 2.18 +- 0.18 i on 4^4 and stable on 6^4 (`gap-fz-lit-luna.md`:73-75, row 2153, from published work). That is narrower than the 0.39 of the count. It is no exclusion, because the 0.39 is needed at large coupling only, and a narrow place near 2.2 "costs only a constant" (`gap-skeleton-max-b.md`:579). The entry should say so, or a reader will take the two numbers for a contradiction.

### Entry 3. Twisted thin torus
Verdict right. The stated stop is an old one. Weight: low.
- "Stopped at three estimates on regions that wrap the small torus" is where row 684, a reading, stopped. The line went on and ended with a checked positive result that the entry leaves out: a gap of the twisted thin torus at weak coupling, in the flip-even sector, for even lengths M up to M_1(n, beta), which is exponentially large in beta (row 862, check 880, L967: "So the flip-even transfer gap on the twisted thin torus for even M up to M_1(n, beta) is checked"). What was open at the end is every M above M_1 (`gap-pe-max.md`:650-670), not the three estimates.
- "The weak-coupling input now exists" rests on row 2570b, which the record marks "NOT CHECKED" and "none may be used, for or against a line, before a check" (L2678). The entry should say so. The conclusion "no step enlarges the torus" is on file independently as Lemma TW (b) of row 1004.

### Entry 4. Loop equations with positivity (bootstrap)
Verdict acceptable. The row range stops much too early, and the reason given is not the one on which the record closed the line. Weight: medium.
- The line was taken up again in rows 2141 (rank 1 of its probes), 2156 (L2245), 2161 (L2250) and 2163 (L2252), and the record closed it there: "the bootstrap line (2141 -> 2156 -> 2161) CLOSES". None of these rows occurs anywhere in the table.
- The reason is stronger than the one in the entry. Row 2161, Lemma D: the sector with a spatial centre twist "is an exact second solution of every bounded local template, including reflection and transfer positivity", at every coupling; so a proof from windows of bounded size must contain a separate bound on the twist free energy, or a template that sees a full section of the torus. Row 2156 adds periodic copies that satisfy every fixed finite window without any decay. All of this is by one author each, unchecked.
- So for windows of bounded size the honest label is "rightly stopped"; "parked" fits only certificates that grow with the box.

### Entry 15. Free-wall engine (JOIN-TH), (VAR-SLAB)
Verdict right. Weight: low.
- "Two Wilson SU(2) theories at small couplings violate it for every constant" can be read as if the Wilson theory itself violated the inequality. It does not. The example is a direct sum of two such theories with volume and wall terms put in by hand (Theorem 2P', `gap-cutth-max.md`, RESULT line; check 911, L998: "The mixed-class counterexamples survive ... Wilson (JOIN-TH) at order one OPEN"). It shows that the inequality does not follow from positivity and symmetry alone.
- (VAR-SLAB) is in the title, but the entry says nothing about where it stopped, and the row range ends too early. It was followed in rows 922, 927, 930, 933, 936 and 937 (L1009-L1024). Row 922 found that its input (FR) "is the flux half in disguise"; row 930 replaced (FR) by an odd spectral gap (Theorem R, holds after correction by check 933); that gap, (CUT-TYP), was attacked in row 936 and is open (check 937). These rows are in no entry of the table. All of this serves the flux half, which the gap does not need.
- The purpose of the engine, a seed without the flux half, was reached later on the ordinary torus (rows 1161, 1183). That is one more reason to leave it parked, and the entry does not give it.

### Entry 19. Geometry and squeezing
Verdict right. Weight: low.
- Not mentioned: two named steps by hand that nobody has done. The registry of row 1021 lists them, "Hours each": the q = 8/5 line of Theorem SH' (check 960 found this choice strictly better than the one used, `gap-vargeom-check-astra.md`:135-143, :393) and a transfer construction on a finite diagonal torus (`gap-registry-after-checks-max.md`:460). A later audit says "Re-ranked, not attacked" (`test-registry-check.md`:32). I searched rows 1022-2620 and found neither done.
- They cannot reopen the line. The same place gives their value: "thresholds and box sizes only ... not the wall".

### Entry 25. Support expansions, plaquette erasure in two replicas
Verdict right. Weight: low.
- "The winding bound of row 1131 has no method either" is right, but the reason is stronger. Check 1407 (`gap-band-fresh-check-astra62.md`:107) says the open inequality "is algebraically the defect bound", that is, the seed itself in other words.
- Not mentioned: the note names a cheap test for (B) that was never run on the Wilson law: one deleted plaquette and its 16 translates ("Cheapest necessary Wilson test for (B)", `gap-council-comb-astra.md`:141-155). It can only refute (B), which is stronger than the seed, so it opens nothing.
- The signed question came back later in another form, signed site dilution (VD), rows 2144 and 2146-2151 (L2233-L2240), and stopped at "neither proved nor refuted ... needs a cancellation technique" (row 2150). These rows are in no entry of the table.
- Rows 1127, 1131 and 1133 were never checked. The entry does not say so.

### Entry 37. (A1) / (UNIV-K): comparison of two cutoffs
Verdict right in substance. The reason for the stop is described wrongly, and the entry does not say that the line went on. Weight: medium.
- "Stopped under a budget rule" is wrong. Rule D (`gap-univk-skeleton.md`:299-308) asks for a reader, a place on every path, and a size. The stop rests on its first part: no other statement whose hypotheses are proved or have a method could use a finished proof of (A1), because the infrared carry (A2) has no method. The check upholds exactly this: "A proof of (A1) alone supplies no starting seed ... That is sufficient to stop under D1" (`gap-univk-skeleton-check-astra62.md`:13, :15). It is not a matter of cost.
- "Three of its reasons fail" is right (the count of 27 necessary inputs, the claim that volumes exponential in the cutoff are always needed, and retiring (A1) because of a model example), but none of the three carries the stop.
- Not mentioned: the line was reopened on 2026-11-28 and continued as the CARRY ladder, rows 1711, 1718, 1737, 1738, 1756-1762 and 1772-1778 (entry 62 of the table; `ladders/CARRY.md`). A reader of entry 37 alone gets the wrong last state.
- Not mentioned: rows named for a restart that were never run: `gap-univk-rar-allsides` and `gap-univk-geo-refiled` (`gap-univk-skeleton.md`:318, :319), and before them `gap-univk-stop-slot-identification` and `gap-univk-conditioned-stop-window` (row 1412, L1503). I searched all later rows; the first attack on the rate half was deferred by the owner and "No row has attacked it" (`gap-univk-skeleton.md`, tree part 4, T12). These steps are specific and do not need the seed. They only serve the ultraviolet half, which has no use until somebody has a method for (A2).

### Entry 29. One-cutoff carry
Verdict right. The quoted reason is not the last state. Weight: low to medium.
- "Still needs the physical normalization and two-torus estimates" is the state of check 1288 (L1379). Rows inside the entry's own range worked on exactly that list afterwards. Row 1296 (L1387) claims the missing normalization and the two-torus bound, with an error that does not depend on the cutoff ("Check 1288 item 3 is reduced to" statements of the public construction and of row 987, `gap-mini-solve-av-opus.md`, Step 5). Row 1299 does the same for the cut half, rows 1309 and 1310 for part of the blind-site expansion, rows 1313 and 1314 for the constants. None of these rows was ever checked. The last open list is in `gap-mini-solve-ba-opus.md`, section 11, and `gap-mini-solve-bb-opus.md`, section 9: readings of the public construction, the blind-site expansion, the seed.
- Not mentioned: three named ways for the open case of the blind-site expansion, (Y-a), (Y-b), (Y-c) (`gap-mini-solve-az-opus.md`:162-170), never tried. They do not need the seed, but they help only the ultraviolet half.
- The same comparison of cutoffs goes on in entries 37 and 62. The entry does not say so.

### Entry 33. Positivity: FKG, Griffiths, total positivity
Verdict right. Weight: low.
- "Nobody names one" is not right for the whole record. Check 1308 lists the kinds that stay open (`gap-positivity-astra-check-opus.md`:274-277). Later, row 2140 (L2229) names and tests a list of inequalities on small systems, five of which survive in restricted form, and row 2210 (L2296) screens 15 tools against 8 false twins: "none gives the neutral-sector estimate at order-one coupling without an added hypothesis". So the sentence should be: some were named, tested later, and none supplies the missing step. The result for the goal is the same.
- "At every coupling" is right, but the counterexamples use test functions whose strength grows with the coupling and boxes of side 5 or 8 and more. "Inequalities on a fixed class of increasing functions of bounded strength at a fixed large coupling" are not excluded (same note, :274). Nobody has shown that such an inequality would give decay.

### Entry 14. Glue half
Verdict right. Weight: low.
- "No tool for the glue half is named" is taken from the note of row 895, which its check rejects as written: "gap-glue-max.md FAILS as written" (row 896, L983; `gap-glue-check-astra.md`:538). Three of its exclusions fail there: that no other method exists, that every averaged block condition is a worst case, and that a count can only climb with a factor 1728 (:199, :245, :296). The entry should not lean on that note without saying so. Later rows did name tools: the free-wall engine (entry 15), (THERM-DI) (entry 16) and the seam (rows 920-932).
- The stronger reason is the last word on the seam: it lies between the glue half and a thermal sum at a later time, so it "adds no handle beyond a thermal seed" (row 929, L1016; Proposition Q holds by check 932, L1019). One conjecture named there, (XM) (`gap-seam-max.md`:414, :467), was never tried later. It would only turn the seam into thermal sums, which are the seed again, so it is no step of kind 3.

## Closing list

All 42 entries were compared with the notes and checks that carry the stop, above all with their closing sections and open points. In the long entries (18, 21, 27, 29, 32, 37) I read of the other rows at most the RESULT lines.

**Checked and found right, no section above:** 2, 6, 7, 8, 11, 12, 13, 16, 17, 21, 32, 34, 36, 42.
Small remarks on these: 11 repeats the size argument of entry 27 ("boxes too large to use"), which concerns a finite computation only. 32: the last run of the line, row 1377, was never checked ("Row 1377's check is not run", row 1378). 42: its row list leaves out rows 1482, 1487 and 1692. 7 and 12 to 13 serve the flux half only, as the entries say.

**Verdict right, the text has a detail that is wrong, out of date or missing (sections above):** 1, 3, 10, 14, 15, 18, 19, 20, 22, 24, 25, 26, 29, 30, 31, 33, 35, 37, 39, 40, 41. Of these, 37 matters most (wrong reason for the stop, later history missing), then 29 and 39.

**Label or main reason wrong:**
- 27, 28, 38: labelled "rightly stopped", the record supports "parked" only.
- 5: "stopped" fits the pair-angle criterion only; the method is "parked".
- 9, 23: labelled "rightly stopped" on an equivalence (for 23 one that needs a further open condition); nothing excludes the target; "parked".
- 4: the other way round. The record closed this line for windows of bounded size in rows 2141 to 2163, with a stronger reason than the one given.

So of the twelve "rightly stopped" in this half, six hold as they stand (10, 22, 31, 35, 41, 42; 22 on the strength of the reviewer's one-loop test only), five do not (9, 23, 27, 28, 38), and one holds for part of its title only (5).

**General remark.** The row lists of the table end at row 1926. Entries 4, 25 and 33 went on after that row, and the table does not say so. Inside the range, 29 went on in 37 and 62, and 37 went on in 62, also without a pointer.

**Entries not reached:** none.

**Steps of kind 3** (named in the record as open or not tried, specific, never tried later, not needing the seed), best first. None of them leads to the gap by itself, and none has a method for the infrared half.
1. Entry 37, two restart rows for the comparison of cutoffs: `gap-univk-geo-refiled` (is the re-filed comparison geometric, inputs L26 and L27, "No row has attacked it") and `gap-univk-rar-allsides` (cost of the discarded set on tori of every side, input L23, one row so far). `gap-univk-skeleton.md`:318-319. Ultraviolet half only; useless until the infrared carry (A2) has a method. The three named ways (Y-a), (Y-b), (Y-c) for the blind-site expansion (entry 29, `gap-mini-solve-az-opus.md`:162-170) belong to the same half.
2. Entry 38: the signed inclusion of a 2^4 block in all four directions on beta in [2, 2 + 1/256], with a pass criterion fixed in row 1418. Its search gate failed, the inclusion itself was never run. One link of a chain that nobody has.
3. Entry 19: the q = 8/5 line of Theorem SH' and a transfer construction on a finite diagonal torus. By hand; they change thresholds and box sizes only.
4. Entry 18: the share of bad blocks at typical tilts (row 975). Numerical, and the note says where the route dies afterwards.
5. Tests that can only close a line or a statement: the frame-order test (FO-W) (entry 28, row 1277), reading centre signs a fixed time later (entry 26, row 1135), one deleted plaquette for (B) (entry 25, row 1133), the zeros of the 2^4 torus nearest to [0, 1] (entry 1, row 2152).
Open without a method, so not of kind 3: the mixed fundamental-adjoint path (entry 22), (XM) (entry 14), the local input of the criterion of row 1262 (entry 27), patch-sum criteria (entry 5).

**Is there a line in this half that I would reopen?** No. The nearest candidate is entry 37: its untried steps are the only ones in the list above that would supply an input of the chain (the comparison of cutoffs in Theorem T, row 1332). But a finished proof of it gives no gap without an infrared carry, and for that carry nobody has a method.
