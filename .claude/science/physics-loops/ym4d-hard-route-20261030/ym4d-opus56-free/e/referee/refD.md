# Referee D: section 3 (v9). Corollaries 2 to 6, sections 3.5, 3.6, 3.7, and overclaims

Text: `work/referee/section3-v9-as-refereed.md`. "L300" means line 300 of that file. Theorem VT, Corollary 1 and Lemmas 1 to 7 are taken as given.

Sources, with short names:
- T = `record/ym4d-method-transfer-astra63/transfer.md` (run 2456)
- A = `record/ym4d-fresh-attack-astra63/build.md` (run 2453)
- B = `record/ym4d-fresh-attack-b-astra63/build.md` (run 2467)
- Lean files are below `_releases/OpenAI-YM-20261104/lean`. Other files named without a path are in `record/library/`.

"T:598" means line 598 of T. My scripts are `refD_checks.py`, `refD_schatten.py`, `refD_onebox.py` and `refD_quotes.py`, each with an `.out` file. The last one checks that every quotation in this report stands at the line given. I did not read refA, refB, refC, refE, `attack.md`, or the v6, v9 and section3 work files.

## Short answer

1. **The mathematics holds.** I found no false corollary, and Theorem TP and Lemma B follow from what they cite.
2. **The first step that does not follow as written is the definition of f (L298-300) together with result (C) (L308-311).** The source proves (C) only along the volumes of ONE limit. The text takes the lower limit over all volumes. The repair is one sentence.
3. **The statements about novelty and scope do not hold.** L294-295 (3.6), L350 (3.7) and L18-19 (3.0) are false or too strong. The map in 3.7 leaves out at least ten criteria. One of them loses less than Theorem TP and concludes more. Another has no loss, is checked, and is the source of a row that the map does contain.

## 1. Verdicts

| Item | Verdict | How I know |
|---|---|---|
| Corollary 2, first case | HOLDS. t_0 >= 1 is needed | re-derived; worst case computed |
| Corollary 2, second case | HOLDS. Constants also depend on alpha, chi | re-derived; computed |
| Corollary 3 | HOLDS | re-derived |
| Corollary 4 | HOLDS. Not new as a kind of statement (2.9) | re-derived; record read |
| Corollary 5 | HOLDS. One sentence is missing | re-derived |
| Corollary 6 | HOLDS | re-derived; computed |
| 3.5, table of hypotheses | HOLDS. Two line references to add | every file and line opened; Lean not compiled |
| 3.5, crux and remarks | HOLDS AFTER CORRECTION (L255-256, L268) | read; the numbers for free fields computed |
| 3.6, definition of f and result (C) | HOLDS AFTER CORRECTION. **First step that does not follow** | compared with the source; the source's proof followed step by step, no failing step seen |
| 3.6, Theorem TP | HOLDS, given the corrected (C) and (AW.1) | re-derived; computed |
| 3.6, Lemma B | The statement HOLDS. Its title ("one box is enough") FAILS. It is on record and not credited | re-derived; computed |
| 3.6, comparison with Phi(D) and U(1) test | HOLDS AFTER CORRECTION (couplings) | re-derived; computed |
| 3.6, "I found no such statement" (L294-295) | FAILS as a claim about what is new | source opened |
| 3.7, "All of them are about ... November" (L350) | FAILS for five of the ten rows | source opened |
| 3.7, "Each of them holds ..." (L350) | HOLDS AFTER CORRECTION. Not proved for the three pressure rows | sources searched |
| 3.7, row AQ and Theorem VT | HOLDS | source read; VT taken as given |
| 3.7, rows (1698)-(1704), (940)/(953), Theorem 1731, (2460)/(2462) | HOLD as descriptions of the source | statements opened; proofs read only |
| 3.7, row Corollary 2 | HOLDS | re-derived |
| 3.7, rows 2576, TP, (2411)/(2412), (2410) | HOLD AFTER CORRECTION | statements opened |
| 3.7, completeness of the map | FAILS | sources searched |
| 3.7, first remark (L366-367) | HOLDS AFTER CORRECTION | (2407)-(2409), (2405), (2411) re-derived; (2410) read only; the three numbers computed |
| 3.7, second remark (L369-372) | FAILS as worded ("needs") | counterexamples on record, three of them in the text's own table |
| 3.7, third remark (L374-375) | HOLDS AFTER CORRECTION | source opened |
| 3.0 | HOLDS AFTER CORRECTION: L14, L16-17, L18-19 | sources opened |

## 2. Details

### 2.1 The first step that does not follow: f and result (C)

L298: "Take the Wilson lattices of the construction: spacing a, spatial torus of physical side P, bare coupling beta(a,P)"

L300: "f(t) = liminf_{P -> infinity} liminf_{a -> 0} P^{-3} log Z_{a,P}(t)."

L308: "Let mu be the probability measure on the"

**Objection.** Here P runs through all volumes. But mu belongs to one infinite-volume limit, and that limit is taken along one sequence of volumes. The source says so:
- B:448: "Fix the group, one matched run, one increasing period sequence and its refinement."
- B:457: "Next take the volume limit along the *same* refined sequence."
- B:6020: "using the limits of F and holding the bare parameter of the cube fixed when changing the temporal length"

The lower bound in BR.3 comes from the vacuum law of that one limit (BR.1, BR.2). So it is a bound for the pressure along the volumes of that limit. The public theorem has the same form. For each increasing sequence of volumes there is a refinement with its own limit (`YangMills/Existence.lean`, lines 39 to 46), and README.md:15: "Neither comparator proves that a mass gap exists or that the infinite-volume limit and its vacuum sector are unique."

**What goes wrong.** Split the list of volumes into two infinite halves. Suppose the first half leads to a gapped limit with small pressure, and the second half to a limit mu_2 without a gap. Nothing in the construction excludes this. Then f, taken over all volumes, is at most the small pressure of the first half. (P) holds, and (C) and Theorem TP are false for mu_2.

**Corrected text.** "Fix one infinite-volume limit of the construction: one run, one increasing sequence of volumes, and the refinement P_1 < P_2 < ... along which the limit, and so mu, is taken. Put f(t) = liminf_n liminf_{a -> 0} P_n^{-3} log Z_{a,P_n}(t), with t/a rounded up." And in Theorem TP: "then more than half of the vacuum sectors **of this limit** have a gap."

**Alternative.** Keep the lower limit over all volumes and weaken the conclusion to: "then there is an infinite-volume limit of which more than half of the vacuum sectors have a gap." Proof: choose volumes along which the inner lower limit at this t tends to f(t), refine them, and use the corrected theorem. Here t_* must not depend on the volumes that were chosen. It does not: the bound (BN.6) on normalized words is uniform in the volume (line 6078 of B), and iterating the Schwarz inequality turns it into (N) with constants common to all limits of the run. For the purpose of the text this version is just as good.

**With the correction, (C) is a faithful statement of BR.3 with AW.8.** I compared these points, and they agree:
- the order of the limits: a first at fixed P, then P;
- the transfer operator T = M Pi/||M||, and the coupling, which stays fixed when the time length changes;
- the time sigma 2^j/8 and the factor (b 2^j)^3;
- the definition of a good index, which is (AW.2);
- the constants: b is absolute, C_1 does not depend on D, and c_D and j_D depend on D and on the common bounds only;
- the pressure of ONE limit appears, not of all limits. This is the point corrected above.

One addition: the list "sections AT to AW and BN to BR" (L295) is not complete. The proof also uses A.2, F, I, J.1, X.3, AM, AP.5, AR, AX.1, AY and a centred cell bound that BN.1 cites from Lean files.

**The source's own proof.** I followed it step by step and saw no failing step.
- Re-derived: AT.2, AV.1, AV.3, AV.5, AW.1, AW.3, AW.4, AW.6 to AW.8, the monotonicity of W(v)/v^3, AX.1, BO.1, BO.2, BQ.2, BR.2 and the last step of BR.3.
- Followed line by line, with the constants checked: AT.1 (with I.1 and I.3), BN.2, BO.3, BP.2, BP.3, BQ.1, BR.1. For example, BP.3 needs a radius of analyticity above 2/v_j, and with b = 10^7 it has 125/v_j.
- BN.1 is a citation, not a proof. I opened the Lean statements behind it, and they say what BN.1 uses. The bound C a_m^{-d-eps} for the centred cell at level m holds for all fine enough cutoffs N and then for **all** periods, with C independent of m (`YM/Extraction/Center.lean`, lines 38 to 40). It is stated for the run of the construction (`YM/FullVolume/Cross.lean`, line 66). Arrays with different labels are covered (`YM/Cells/Certificate.lean`, line 16).
- Taken as given: AM to AP, which are the counterparts of Lemmas 1 to 7. Read only: A.2, F, I.2, J.1, AR, AY.

### 2.2 The novelty claim in 3.6 (L294-295), and L19

L294: "What this section has to offer is a shorter way to a weaker statement: from a power saving at one temperature, by"

L295: "and without null energy inequalities. I found no such statement in the parts of the record that I read."

**Objection.** The record has such statements, and stronger ones. The text cites the neighbours of the first two, and it cites the third by name in L16.

1. *Run 2456, (1718), T:29851.* Without a common gap the pressure is at least T^{-19}, up to a factor smaller than any power, at every large T. T:30027: "failure of the lower bound with the specified large constant even once at sufficiently large". That failure proves a common gap of (1/4)(2t)^{-1-12/m}, with t = 2 + T/rho. That is a criterion from a power saving at one temperature.
2. *Run 2456, (1730) with (1736) and (1743), T:30051, T:30145, T:30232.* If T^3 (log T)^4 p_F(T) is below a fixed constant at **one** large T, then **every** sector has a gap of at least (1/4)(2t)^{-1-12/m}. The loss is four powers of a logarithm. p_F(T) is the f of the text, for the October construction. T:18543: "This is log thermal mass per unit spatial volume."
3. *Run 2453, Theorem 1022, A:33743.* One t and one second time h. The loss is (log t)^3. A:33748: "The lower bound on the resulting gap can be taken" c'/t. It is about the November construction. It has a side condition: h/t >= C(1 + log t + W(h)), where W(h) is a pressure with short periods.

No null energy inequality is used in 1 and 2. The parts CCXLV to CCXLVII name none. T:598 says of the route on which they rest: "No averaged null energy theorem, pressure comparison or assumption about the spacing of particles enters this route." The price of 1 and 2 is other inputs. T:29841: "This combines the unrefereed Sussman–Alpöge and October inputs". And they are for SU(2) only. Nobody has checked 1 to 3, as far as the record shows.

So Theorem TP loses more than (1730) and concludes less: it gives half of the sectors and no size of the gap. What is left for TP: every group of the November construction, one temperature and no side condition, and other inputs.

**Corrected text.** "The record has criteria for one temperature that lose only a power of a logarithm and use no null energy inequality: (1730) with (1743) of run 2456 (lines 30051 and 30232; SU(2), October construction, with estimates of Sussman and Alpöge) and Theorem 1022 of run 2453 (line 33743; with a condition at a second time). Neither has been checked. Theorem TP is weaker than (1730) in its loss and in its conclusion. It covers every group of the November construction, needs one temperature and no second condition, and rests on other sections."

The same correction is needed in L19, which lists "the variant with one temperature in 3.6" under "Mine".

### 2.3 Lemma B (L331-335)

**The statement holds.** I checked each direction. (Tr tau^n)^{1/n} does not increase with n. So log Z per site does not increase when a side grows, and F >= 0. The same fact gives log ||M|| >= phi (P'/a)^3. So log Tr T^{t/a} = log Z - (t/a) log ||M|| <= F(t;P'^3), and dividing by P'^3 gives the second claim. The normalisation T = M Pi/||M|| is the one that is needed. In a numerical test one floating-point violation of the first fact appeared. It is underflow. Exact rational arithmetic gives none.

**The title fails.** L331: "**Lemma B (PROVED: one box is enough to check (P)).**"

F contains phi, the free energy per site of the **infinite** lattice. One box does not give phi. So one box does not decide (P). (Phi(D) does not have this problem: phi cancels in it.) The coupling is also missing in the title: F must be small at beta(a,P') for arbitrarily large P' of the sequence.

**It is on record, and the text gives no credit.**
- The first claim is (541) of run 2453. A:9005: "In any coordinate with the others held fixed" the density decreases.
- It is used for the same purpose in the Carbon check. check-november-pressure-carbon.md:212: "is coordinatewise nonincreasing, so sending the three spatial arguments to" infinity bounds the pressure by one box.
- Line 251 of that file has Pi(t) <= F(t;t^3) <= Phi(t)/15 along the dyadic times. That is the argument of L337.
- Lines 202 to 204 have a form that really needs one spatial box and no phi: a "zero-remainder companion bound" from Lemma 451, (967) (A:15912).

I re-derived that bound. The ground energy e(L) of a box is convex in one side L. This gives, for t < B <= P' at the same spacing and coupling,

    P'^{-3} log Tr T_{P'}^{t/a}  <=  (B-t)^{-3} log Tr T_B^{t/a}.

I tested both bounds on the 2D Ising torus with exact formulas (`refD_onebox.out`): no violation in 46,800 and 35,030 cases. Lemma B is the sharper one when phi is known.

**Corrected text.** Title: "Lemma B (a bound on f from one box and the free energy per site; this is (541) of run 2453, used in the same way in check-november-pressure-carbon.md, section 2.1)." Add: "For one spatial box alone, without phi, use f(t) <= (B-t)^{-3} liminf_{P'} liminf_a log Tr T_B^{t/a}, for any B > t, with the coupling beta(a,P') (Lemma 451 of run 2453)." With B = 2t this reads t^3 f(t) <= log Tr T_{2t}^{t/a}, in the same limits.

### 2.4 Phi(D) and the U(1) test (L337-344)

The algebra holds: Phi(D) = 16 F(D;D^3) - F(2D;(2D)^3), and F(D;D^3) = sum_k 16^{-k-1} Phi(2^k D). From Phi(2D) <= 70 Phi(D)^2 and Phi(D) <= 1/100 one gets 70 Phi(2^k D) <= 0.7^{2^k}. So (P) follows with P = t. For free photons t^3 f = pi^2/45 = 0.2193 at every t.

Corrections:
- L337: "at one physical size for all small a (at the couplings of the construction)" and L340: "for all small a," should say: "for all small a, at the couplings beta(a,P') for arbitrarily large P' of the sequence".
- L342: "(Row 2480 of the record makes the same comparison for Theorem 1731.)" Add the two caveats of the record. FINISH.md:2588: "so it is not independent". And the comparison holds on a common family of couplings only. The 1/100 criterion of the record is an October statement. check-november-pressure-carbon.md:254: "Because no cross-release bridge transporting"; the line goes on to say that such a bridge is not proved in the record.

### 2.5 Theorem TP (L313-329)

I re-derived the proof line by line. It holds.
- j is good if and only if h_j <= h_k for all k < j. The running minimum falls only at good j, each time by at most D - 3, because a_j does not decrease.
- So at most (3J + C)/(D-3) of the indices in (I,J] are not good. No violation in 4000 random trials; the largest ratio to the bound is 0.97.
- (3J + C)/(J-I) is bounded in terms of theta and C. For C = 20, D = 131, 455 and 3695 is enough for theta = 1, 0.1 and 0.01. So D depends on theta and on the common C.
- "a_j <= 3j + C with a common C" is (AW.1) with delta = 1. It holds, since (AW.1) has common constants and W(1) has a common upper bound.
- The averaging, sigma, q = c_D/8, the lower bound on f and the final contradiction are right. The contradiction needs c < (eta b^{-3}/8)(sigma/16)^{3+theta}.

Small correction, L319: "By (AW.1), a_j does not decrease with j". The monotonicity is not (AW.1). It comes from the paragraph after it, through (AU.2).

Add one sentence: "The theorem gives no lower bound for the size of the gap." The other two pressure rows of the table, Theorem 1731 and (2410), do.

### 2.6 The opening of 3.7 (L350)

**First claim.** L350: "All of them are about the continuum theories constructed in November."

This is false for the five rows of run 2456. T:21: "Under the October inputs used here". T:351: "October means the separate unrefereed construction at the scope of CXII.4. Neither project was built." The word November occurs once in that file, as the date of a preprint (T:26513). October is the release OpenAI-YM-20261028, and the text works with OpenAI-YM-20261104. The pressure row of run 2456 also uses estimates of Sussman and Alpöge.

This matters. The strongest criteria, (2410) to (2412), and the advice in L374-375 concern a different construction from the one in 3.5. The same is true of L255-256: "(The record's sharpest forms, with the same threshold at every distance and without any loss, are in 3.7."

**Corrected text.** "The rows of runs 2453 and 2467 and row 2576 are about the November construction. The five rows of run 2456 are about the October construction (release OpenAI-YM-20261028). Its pressure row also uses estimates of Sussman and Alpöge for SU(2). Nobody has checked that its inputs (CXII.4 and CXIV.1) hold for the November construction."

**Second claim.** L350: "Each of them holds at large scales if the vacuum sectors have a common gap"

This is right for the rows on correlations. For the three pressure rows (Theorem 1731, TP, (2410)) it is expected and not proved. A gap of the infinite-volume theory does not control the partition functions of finite boxes without a further argument. B:6332: "the existence of the continuum vacuum law alone is no proof of even a finite" value of the pressure in (BN.1). T:42880: "The upper bound on pressure required to use the contrapositive is still missing." The text itself says only "expects" in L346. **Corrected text:** "The criteria on correlations hold at large scales if the vacuum sectors have a common gap. For the pressure rows this is expected, not proved."

**Third claim.** L350: "I found no file of the record that puts these criteria side by side". True across the three runs. But T:333: "### Which estimates are still worth attacking" is a table of this kind for run 2456. Write "across the three runs".

### 2.7 The rows of the table

- **(2410), L363:** "t^3 times the free-energy density at **one** inverse temperature t". Wrong quantity. The source has T^3 p_F(T), and p_F is the log of the partition function per spatial volume. The free-energy density is -f(t)/t. Write: "t^3 f(t), that is t^4 times the pressure, at **one** inverse temperature t". Add under inputs: "Sussman and Alpöge".
- **(2411), (2412), L362:** "gap c_1/t; almost surely for r_k". For r_k there is no lower bound on the gap. T:42950: "the almost-sure conclusion alone gives no uniform lower bound". Write: "gap c_1/t from X(t); for r_k only a positive gap in almost every sector. Finer: the probability of a gap below c_1/(sqrt(10)(k+1)) is at most C k^8 r_k (T:42946)."
- **Row 2576, L359:** the loss exp(-C (log t)^{1/2}) is right, by (8.2). Add: "SU(2), the selected sector; the constants depend on the run". The threshold is not common to all sectors.
- **Theorem TP, L361:** add under "Checked by": "rests on (C), which had no referee before this report". My check in 2.1 is the check of one reader.
- **Theorem 1731, L360:** right. The conditions of row 2480 are longer than "sections 859-908": they include H1 to H4, the short-distance inputs and Theorems 943, 961 and 1375.
- **AQ, L355:** the entry "referee C" refers to a report I was told not to read. I cannot confirm it.
- **(940)/(953):** right. The norm is taken on a smaller space, generated by stress words (T:339).
- **(1698)-(1704) and (2460)/(2462):** right as descriptions.

**Missing rows.** None of rows 1 to 9 needs a null energy inequality. (In run 2453 the term first appears at line 46,257, long after rows 7 to 9. For run 2456 see T:598 and the list of inputs after it.)

| Where | What has to be small | Conclusion | Loss | Checked by |
|---|---|---|---|---|
| 1. Row 2569, theorem (1): next-plan-2569-astra63.md, lines 61-64 | l(t) at **one** spacing t; l(t) is the growth per insertion of two parallel rows of curls (selected sector, November) | gap >= eta/t, universal constants | none | row 2571: HOLD |
| 2. Run 2456, (1713), T:29787 | T^8 Z(T) at **one** late T | gap in that sector, with a lower bound | less than any power | nobody |
| 3. Run 2456, (1803), (1804), T:31262-31274 | T^8 Z(T) at one late T, or plaquette ratios | gap in that sector; almost surely for the ratios | (1 + log(1 + log T))^{-2} | nobody |
| 4. Run 2456, (1718), T:29851 | the pressure at **one** T | common gap, with a lower bound | T^{-19} in place of T^{-3} | nobody; SU(2) |
| 5. Run 2456, (1730) with (1743), T:30051, T:30232 | the pressure at **one** T | common gap, with a lower bound | (log T)^4 | nobody; SU(2) |
| 6. Run 2456, (1744), T:30259 and (1822), T:31518 | the pressure, averaged over scales | common gap | none | nobody; SU(2) |
| 7. Run 2453, Theorem 1022, A:33743 | the pressure at one t, with a condition at a second time | a theory with gap >= c'/t | (log t)^3 | no check found |
| 8. Run 2453, Theorem 1045, A:34502 | the pressure on a set of scales of positive upper logarithmic density | gap in almost every sector | none | no check found |
| 9. Run 2453, Theorems 1048 and 1049, A:34604, A:34656 | the shear two-point function on such a set of scales | gap in almost every sector | none | no check found |
| 10. Run 2453, Theorem 1662 and Corollary 1663, A:53174, A:53195 | the pressure at one t, with a bound on the past | gap >= d/t in half of the sectors | the bound on the past | Carbon, row 2480 |

Two of these should have been seen. Row 2576, which the table contains, is derived from missing row 1. plan-2569-P-astra63.md:500: "In a gapless case the checked (1) gives". And the page of (2411), which the author re-derived, names missing row 3. T:42936: "Thus the log losses in the sufficient criterion (1803) at one separation are unnecessary with the additional null-plane results."

### 2.8 The three remarks after the table

**First remark (L366-367).** I re-derived (2407), (2408), (2405), (2409) and (2411) from their inputs. No failing step. (2410) I only read. Four corrections:
- L366: "*What I checked of the last three rows.*" The text covers the rows of (2411) and (2410). It does not cover the last row, (2460)/(2462), which rests on (2413) to (2459).
- The list of inputs is not complete. The source also uses (814), (837), (841), (842), (859), (1703) and (2366).
- L366: "nor the null-plane calculus from line 23,000 on that they". Wrong place. The complete null rays start at line 21,818 (the first operators on a null plane are at line 20,846), and the proof of the sign is at lines 21,965 to 22,900. A reader who starts at 23,000 misses the sign.
- L367: "the three probabilities 31/36, 11/36, 1/6 in (2424)". They are not probabilities. They are the logarithmic deficits of the three densities in (2424). T:43388: "the logarithmic deficit is" an integral of X p(X) log(X/(1-X)). Each density has total mass 1. The comparison with half of a/c is right; I recomputed all three.

**Second remark (L369-372).** L371: "So a criterion without loss needs an a-theorem at finite scales together with the positivity of null energy"

False as worded:
- The text's own table has three rows with loss "none" that use no null energy: AQ, (1698)-(1704) and (940)/(953). The last one is at **one** t.
- Theorem (1) of row 2569 is a checked criterion at one spacing, without loss and without null energy.
- Theorem 1045 has no loss and no null energy, on a set of scales.

L372: "stop short of it for this reason." This is also too strong. Without null energy the record comes within an iterated logarithm for the two-point function, (1803), and within (log T)^4 for the pressure, (1730). So the loss of a power in Corollary 2 and in Theorem TP comes from these two proofs. The large-N picture may explain why some loss remains. It does not explain a power.

**Corrected text.** "I know only one way to a criterion without loss for the two-point function at ONE distance, or for the pressure at ONE temperature: (2397) to (2412), which use the positivity of null energy. Without it the unreviewed (1803) loses an iterated logarithm and (1730) loses (log T)^4. The loss of a power in Corollary 2 and in Theorem TP is a loss of my proofs."

**Third remark (L374-375).** L374: "**one number at one physical scale, in the vacuum or in the thermal state, below a fixed constant.**" Add: "for the October construction. The thermal version is for SU(2) and also needs (1881) and the inputs of Sussman and Alpöge."

L375: "a referee for (2366) to (2400) would pay off more than another sharpening of the elementary proofs." I would send the referee first to (1685)-(1703) and (1796)-(1803). That chain is much shorter, uses no null energy, and loses only an iterated logarithm.

These statements hold: FINISH.md works with (8.2) of row 2576; no file outside run 2456 cites its (2405) to (2412); every row fails for a photon and for a Banks-Zaks theory. The last one is the contrapositive of the criteria and carries no information of its own.

### 2.9 Section 3.0

- **L14:** "is in the record twice". At least three times. Add run 2453, sections 585 to 595, with Theorems 1048 and 1049 (A:34604, A:34656). It has the same steps: a smooth inverse of a local time average, comparison with the vacuum, and a criterion for a vacuum two-point function. It is about the November construction.
- **L16-17:** "plans of 18 to 23 December (rows 2498 to 2585) use criteria of this kind as their targets." Too general. The open estimates of rows 2545, 2553 and 2558 are of another kind. Row 2583 uses Theorem 1731 only as its last step. Write "Several of the plans", for example rows 2498, 2528 and 2569.
- **L18-19:** "the stability statement (Corollary 4), which I did not" find in the record. Its lattice form is on record, and checked:
  - Theorem CRIT, gap-mid-max.md:193: "(a) Sigma(t') is open." Checked in row 709: gap-mid-check.md:139: "| Theorem CRIT (a) to (e) | HOLDS | |"
  - Proposition CB (gap-outside-box-max.md, line 122), for **any** family of models that depends continuously on a parameter. Checked in row 1008: gap-outside-box-check.md:435: "| (iv) Proposition CB | HOLDS |"
  - The reading "open is free, closed is the crux" (L275-277) is there too. gap-means-max.md:330: "Openness is free and closedness is the target".
  - The gluino example is idea I12 there. gap-outside-box-max.md:148: "I12. Soft-broken supersymmetry".

  I found no such statement in the three runs. **Corrected text:** "the continuum form of the stability statement (Corollary 4); its lattice form, for any family with a parameter, is Theorem CRIT (a) and Proposition CB of the record".
- **L19:** see 2.2.
- These statements hold: only run 2467 cites Xu (B:4623); the line numbers for Theorem J, AQ and part CXXVII; the remark that the free field of mass m gives 2m on the smaller space.

### 2.10 Corollaries 2 to 6

- **Corollary 2, first case.** With R = b t_0^a the quotient is at most 2 C^{1/2} b^{4-L} = eps_L/e for t <= t_0. This uses t_0 >= 1, L > d and d >= 0. For t >= t_0 it is at most b^4 c^{1/2} = eps_L/e. This uses that S does not increase, in the right direction. For the worst S allowed the maximum is 0.999995 of the threshold. For t_0 = 0.5, 0.1 and 0.01 the same choice of R gives 5.5, 7.7 x 10^3 and 2.4 x 10^8 times the threshold. So t_0 >= 1 is really used.
- **Corollary 2, second case.** Holds for every t_0 > 0. L76: "depending only on C_0 and L." Add "(and on alpha, chi)". Also say that the C of Corollary 2 is a function of the C and d in (N). It is not the same number.
- **Remark, L83:** "The record's (2411) claims the statement without any loss; see 3.7.)" Add: "for the October construction and with null energy; (1713) and (1803) come close without it".
- **Corollary 3.** Holds. S is the largest of three functions. They are equal by rotation invariance in every application here. Setting 3.1 does not state the invariance of Omega under rotations. One word would settle it.
- **Corollary 4.** Holds. There is no hidden normalisation. (Q1) is quadratic in p on the left and linear on the right, so it fixes the size of p_j. The common C and d fix the unit of length. alpha, chi and L can be chosen once for the family. Upper semicontinuity is needed at one t_0 only. It is not empty: take free scalar fields with mass near s_0 > 0.
- **Corollary 5.** Holds by Markov's inequality. Measurability is needed only for i -> S_i(t_0). In the application it follows from the continuity in the character (`YangMills/CorrelationHierarchy.lean`, line 131). One sentence is missing. Here S' is the mean of max_j, and in 3.5 S' is the two-point function of one T_{0j}. Say: "by rotation invariance in each sector the three are equal".
- **Corollary 6.** Holds, with c_1 = (eps_L/e)^2/(1 + 2^8/(1 - 2^{-(2L-8)})). The sum over k at arguments below 1 converges because L > d. The inequality before the integration had no violation in 300 random trials. Compare also (2229) of run 2453 (Theorem 1049).

### 2.11 Section 3.5

**Table.** I opened each file at each line. The statements support the hypotheses they are quoted for.
- *(N) for p_j on the whole space.* AllCopy (`YM/OS/Slabs.lean`, line 111) bounds every word of insertions, of any length, for labels up to any fixed grade. A word with one insertion gives (N). The bound passes to every sector with the same constants (`YM/EveryPhase/Pack.lean`, lines 95, 196 and 202). The map from the words onto the sector's space is onto (`YM/EveryPhase/Extension.lean`, line 44). So it is a bound on the whole space, not on a smaller one.
- *(G) for every field.* Yes, W1 and W3, with (N) for each field.
- *(Q1), (Q2) with these cutoffs.* Yes. "implements" (`YangMills/VacuumReconstruction.lean`, line 65) is stated for every label, every compact set X, every time profile of integral 1, and every spatial cutoff that is 1 wherever it is not spacelike to X. The cutoffs of (Q) are of this kind: with chi = 1 on |x| <= 3 one has |Delta x| >= 3S - |z| > S + |z_0| >= |Delta t| for z in the support of h. The orbital term vanishes, because h is invariant under rotations and the rotation field has no divergence.
- *The two-point function.* Yes: first the lattice spacing at fixed volume, then the volume, and the mean over the sectors.

Two references to add: `Comparators/Existence/Solution.lean`, line 62 (vacuumSectors) for **every** sector, since line 60 is the selected one; and `YangMills/Existence.lean`, lines 39 to 46, for the sequence of volumes (needed for 2.1).

**Other lines.**
- L268: "The proof of the gap in the 2D O(4) model has two halves". Name the source and its status. It is a preprint posted by OpenAI. cmtei-littools-luna.md:23: "Sharp mass bounds for the two-dimensional O(4) model". The record says that it did not check every line.
- L265: "But by Corollary 3 it is equivalent to the gap in the end." True for one sector. For the mean S' only this is proved: the crux gives a gap in half of the sectors, and a common gap of all sectors gives the crux.
- L267: "once one correlation function falls below a fixed fraction of its scale-invariant value, it decays exponentially." Theorem VT gives this with a weighted bound at all distances. For one distance alone it is (2411), not Theorem VT.
- The values 2/pi^4 and 6/pi^4 = 0.062 are right, and the one-loop coefficient 5 C_A/9 is quoted correctly.

## 3. The three most serious problems, in order

1. **What is called new is on record, and the map does not show it.** L294-295 fails against (1718), (1730) with (1743), and Theorem 1022. L18-19 fails against Theorem CRIT and Proposition CB, both checked. Lemma B is on record without credit, in a form that needs less. Ten criteria are missing in 3.7. The second remark then draws a wrong conclusion from the incomplete map ("needs ... null energy"). The text says that two earlier versions claimed too much. In these places this version still does.
2. **"All of them are about the continuum theories constructed in November" is false.** Five of the ten rows are about the October construction, among them the strongest criteria, (2410) to (2412). So the advice "Which one to use" and the parenthesis in 3.5 do not apply to the theory of 3.5 until someone checks the inputs for November.
3. **f and result (C) must run along the volumes of the one limit whose sectors are counted.** As written, (C) and Theorem TP do not follow from the source. This is the only mathematical error I found, and one sentence repairs it.

## 4. What I did not check

- In run 2467: the Lean proof of the centred bound behind BN.1 (I read the statement only), and the sections A.2, F, I.2, J.1, AR and AY, which I read without checking each estimate. AM to AP are taken as given.
- In run 2456: (2397), (2400), the null-plane calculus, (2413) to (2459), and the proofs of (1713), (1718), (1730), (1744), (1803), (1822) and (1881). I read the statements and the run's own lists of inputs.
- In run 2453: the proofs of Theorems 1022, 1045, 1048, 1049, 1662 and 1731. I read the statements and parts of the proofs. For 1662 and 1731 I rely on row 2480.
- The proof of theorem (1) of row 2569. I rely on row 2571.
- Whether the inputs of run 2456 hold for the November construction.
- The count exp(-2*10^27) in L258. I checked only that it fits "about 10^28/m".
- `plan-2569-P-carbon-check.md` I read in parts. I did not compile Lean, and I opened no literature outside the record.
- "No check found" means that a search of `FINISH.md` and `record/library/` gave nothing. It is not a proof that no check exists.
