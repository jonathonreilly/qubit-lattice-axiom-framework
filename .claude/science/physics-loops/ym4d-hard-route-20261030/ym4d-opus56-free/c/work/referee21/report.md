# Referee 21: entry (p), one paragraph of entry (o), Section 0 and F2

Text examined: `attack.md` as saved on 23 December 2026, 20:50 (297,267 bytes). All quotations in sections 1 to 3 are from this version. The file was changed on 24 December at 00:49 (300,418 bytes), when a first state of this report existed; section 6 is about the changed text. All programs and outputs named below without a folder are in `work/referee21/`.

## 0. Result

1. **Entry (p).** The lemma is correct and so is every step of its proof. Wrong are two sentences around it: the value of beta that belongs to u = 0.291, and the description of the record.
2. **Paragraph of (o).** Every number agrees with the output files. The main conclusion (no second state seen at six finite couplings) stands, and I can add a run that supports it. But the reason given at beta_L = 512 and the reason given at beta_L = 4096 are both wrong. The last sentence (ARGUED) is acceptable only with a condition that is missing.
3. **Section 0 and F2.** The theorem statements agree with 16-0, with one loose "The same". Three sentences on the simulations say more than (o) supports.

The first statement that does not hold, in the order of the text of (p): "The bound beta <= 0.816 of the record comes from a count of closed surfaces with five choices per plaquette, that is u < 1/5". The first false number: "As u(beta) = 0.291 at beta = 1.2".

---

## 1. Entry (p)

### 1.1 Lemma and proof: correct

- *Expansion.* prod(1 + u s_q) summed over the signs keeps exactly the closed sets, so Z_Lambda = sum u^|X|. Correct.
- *Share of the closed sets containing p.* Z_Lambda = Z' (1 + u <s_p>') with ' for Lambda without p, so the share is u<s_p>'/(1 + u<s_p>'). x/(1+x) is increasing and 0 <= <s_p>' <= M. The set Lambda without p does not contain p, as the definition of M(u) requires. Correct.
- *Factorisation.* X -> (C, X without C) is a bijection onto the pairs (C, Y), C closed, connected, containing p, and Y closed in Lambda without N(C). C is closed because two plaquettes with a common link lie in the same component. Correct.
- *Quotient.* When the plaquettes of N(C) are put back one at a time, the factor for q is 1 + u<s_q> with the expectation in a set that does not yet contain q. So the supremum is used for the right sets, and M does not depend on the plaquette because the symmetries of Z^4 act transitively on plaquettes. Correct.
- *|N(C)| <= 9|C|.* 4|C| incidences, at least two per link, so at most 2|C| links; each link has at most 4 further plaquettes; |C| + 8|C|. Correct. The bound is attained: |N| = 54 for the cube.
- *Exponent and limit.* v = u(1+uM)^(-9) gives sum over C in Lambda of v^|C| <= uM/(1+uM) for every finite Lambda; all terms are >= 0, so the limit is monotone. Correct.
- *Griffiths.* Only <s_q> <= M is needed for the quotient, and that is the definition of M. Griffiths' first inequality is used only for M >= 0, which already follows from Lambda = empty set.

### 1.2 Tests of the lemma

**Exact enumeration in finite sets Lambda** (`finite_sets.c`, `lemma_finite.py`; the latter in exact rational arithmetic, with a direct sum over the signs for the smallest box). Lambda = all plaquettes of a box, or a cube with all cubes that share a face with it. d = 3: 2x2x2, 2x2x3, 2x3x3, 3x3x3, 3x3x4, 3x4x4 (2^18 closed sets) and the star (|N(C)| = 5|C| is reached, the bound of the analogous statement). d = 4: 2x2x2x2, 2x2x2x3 (2^13 closed sets) and the star (72 plaquettes, 2^19 closed sets, |N(C)| = 9|C| is reached). For u = 0.1 to 0.95:
- the identity share = sum over C of u^|C| Z_(Lambda - N(C))/Z_Lambda holds to 10^(-12);
- the bound on the quotient holds for every C;
- G <= uM/(1+uM) holds everywhere. G/bound is up to 0.9999 at small u, 0.85 at u = 0.3 for the star in d = 4. The exponent really needed there is at most 0.8 instead of 9.

**Number of closed connected sets through p in Z^d** (`zcount.c`, each set met exactly once):

| plaquettes | 6 | 8 | 10 | 12 | 14 | 16 | 18 | 20 |
|---|---|---|---|---|---|---|---|---|
| Z^4 | 4 | 0 | 60 | 320 | 1092 | 10984 | 52428 | |
| Z^3 | 2 | 0 | 10 | 24 | 70 | 272 | 798 | 2840 |

By hand for Z^4: 4 cubes through p; 36 pairs of cubes with a common plaquette per site, 36*10/6 = 60; 120 pairs with exactly one common link and 40 further sets (32 triples and 8 quadruples inside a 4-cell) per site, 160*12/6 = 320. The same program restricted to small boxes gives the numbers of the enumeration above.

**The infinite lattice** (`series.py`): from these sets u M(u) = 4u^6 + 60u^10 + 20u^12 + 1092u^14 + 264u^16 + 22228u^18 + O(u^20).

| u | M (series) | M (my Monte Carlo, `z2own.c`) | v | G(v) through 18 plaquettes | bound |
|---|---|---|---|---|---|
| 0.20 | 0.001312 | 0.001322(17) | 0.1995 | 0.000260 | 0.000262 |
| 0.28 | 0.007617 | 0.007614(21) | 0.2747 | 0.00196 | 0.00213 |
| 0.30 | 0.011143 | 0.011162(11) on 10^4, 0.011109(23) on 6^4 | 0.2911 | 0.00289 | 0.00333 |
| 0.34 | 0.023109 | 0.023198(27) | 0.3169 | 0.00527 | 0.00780 |

The bound is never violated.

### 1.3 z2_mc.c and z2_out.txt

I read `z2_mc.c` line by line: neighbours, staples (six per link, both orientations), heat bath probability 1/(1+e^(-2bk)) with u = tanh b, the formula M = (E-u)/(1-uE), its error, the 20 bins. No error found. `z2_out.txt` agrees with the series and with my program. (Its line at u = 0.20 is 1.6 standard errors low; the "bound" printed there, 0.000244, is therefore below the contribution of the cubes alone, 0.000253. The text does not use this line.)

### 1.4 Numbers in the last paragraph

- Correct: M = 0.0112 at u = 0.30; v = 0.291; G(0.291) <= 0.0034 (0.00335); 4v^6 = 0.0024. "The factor up to 4" is right (2^chi with chi <= 2). "Well beyond 0.816" and "from 0.8 to about 1" are reasonable: the simplest Kotecky-Preiss condition with the factor 4, for surfaces of spin 1/2 without branch lines and with the measured M, closes up to u = 0.270, beta = 1.14 (`kp.py`).
- **Wrong:** "As u(beta) = 0.291 at beta = 1.2". I_2(1.2)/I_1(1.2) = **0.2835**; u = 0.291 belongs to **beta = 1.236**. (I_2/I_1 at 0.816 is 0.19857; u = 1/5 is at beta = 0.8222.) The error is harmless, it goes in the safe direction.

### 1.5 The record: not described fairly

The sentence: "The bound beta <= 0.816 of the record comes from a count of closed surfaces with five choices per plaquette, that is u < 1/5 with u = I_2(beta)/I_1(beta) (rows 2169 and 2176 have better counts for special classes)."

What the record says (`record/FINISH.md`, `record/library/`):
- 0.816009490 (line 73, rows 2186 and 2187) comes from a full rooted Kotecky-Preiss sum over closed non-backtracking **walks** on the plaquettes, through links of two of four colours. The five is the number of continuations at a link (row 2118: "the closed non-backtracking return rate on G is exactly 5"). This sum covers surfaces with branch lines and all spins. It is not a count of closed surfaces.
- "that is u < 1/5" is not the condition. u(0.816) = 0.19857; 1/5 would be beta = 0.8222. Rows 2178 to 2186 replaced the tail with the pole at 1/5; the certificate of row 2186 has the fugacity x = 0.20065 > 1/5. The end point is where the inequality with all its prices closes. What is true: the rate 5 is the reason why the method stops near u = 1/5.
- For closed surfaces proper the record has better counts already: row 2169 proves (in writing) G(1/5) < 529/10^6 for inclusion-minimal closed sets, with a rate 25/6 per plaquette (u < 6/25, beta < 1.0); row 2178 has sum (23/100)^(|C|-1) <= 1 for the same class.
- Row 2176 has no better count of a class. It quotes a rate of about 4.93 for walks with visit factors, marked there as argued and not certified, and it shows that the count of row 2169 fails at 17/20 because of its constant. The row to cite beside 2169 is 2178.

So the bottleneck of the record is not the count of closed surfaces but the surfaces with branch lines, the second of the three "missing things" of the entry. What the lemma adds: it covers all closed connected sets, not only the minimal ones, and with the measured M it reaches v = 0.291 (at u = 0.36 even 0.32) instead of 0.24.

Suggested text: "The bound beta <= 0.816 of the record (rows 2186, 2187) comes from a Kotecky-Preiss sum over closed non-backtracking walks on the plaquettes. They have five continuations at each link, and this stops the method near u = 1/5 (beta = 0.822). For inclusion-minimal closed surfaces the record has better counts (rows 2169 and 2178, rates 25/6 and 100/23)."

### 1.6 Taste

- That the measured value on a torus is the supremum M(u) needs one sentence: by Griffiths' second inequality M(u) is the value on the infinite lattice, and the torus 10^4 differs from it only by surfaces that wind around it (at least 40 plaquettes).
- `z2_out.txt` does not record the numbers of sweeps and the seed.

---

## 2. Entry (o), paragraph "With all six couplings finite no second state has been seen"

### 2.1 Numbers: all agree with the files

| text | file | content |
|---|---|---|
| 1.07: 0.420, 0.421 after 4,000 | finite_a | last blocks 0.42045, 0.42097 |
| 1.09: 0.465, 0.466 after 16,000 | finite_c | means of the last five blocks 0.4654, 0.4659 (last blocks 0.4676, 0.4664) |
| 1.095: 0.482, 0.483 after 16,000 | finite_d | last blocks 0.48214, 0.48309 (means of the last five 0.4819, 0.4873) |
| 1.075, 1.08, 1.085: 0.434, 0.451, 0.473 against 0.429, 0.438, 0.449 | finite_b, a, b | 0.4341/0.4290, 0.4507/0.4376, 0.4732/0.4491 |
| 4096, 1.075: 0.435 against 0.432 | finite_e | 0.43517/0.43249 |
| 4096, 1.085: 0.491 against 0.456 | finite_f | 0.49132/0.45600 |

Sweeps (5x800, 10x1600, 5x1600) and couplings agree with the scripts. 3/(2*512) = 0.0029, (2*4096/3)^(1/2) = 52.3. The sentence on the referee's runs agrees with the table in `referee20/report.md`.
Taste: the values at 1.09 are means of several blocks, those at 1.095 are last blocks. At 1.095 the cold start reaches the hot value only in the last one or two blocks. State one rule.

### 2.2 Own runs

Programs written for this report: `facev.c` (beta_L = infinity), `dfacev.c` (beta_L = beta_T = infinity), `fullv.c` (six finite couplings); heat bath, optionally with three overrelaxation sweeps after each heat bath sweep ("combined"). Checks (`facev_test16.out`, `validate.out`, `face_mc_copy_check.out`):
- face on 16^4, beta_T = 32, 1.07: 0.427 to 0.430 and 0.508 to 0.510 (in (o): 0.429 and 0.505); double face on 16^4 at 1.02: 0.387 and 0.521 (in (o): the same);
- six couplings: 0.570 for the isotropic theory at 2.2 on 6^4 (0.569); (512, 32) on 16^4: 0.4205(4) at 1.07 and 0.4658(7) at 1.09 (referee20: 0.4200(4) and 0.4641(5));
- a copy of the author's `face_mc.c` and `facev.c` on 32x32x16x16, 1.09, after 3,200 sweeps: 0.4638/0.5239 and 0.4625/0.5244.

**The missing control: the face itself (beta_L = infinity) in the same boxes.** Mean mixed plaquette, last block:

| box, beta_T | beta_M | from the hot start | from the cold start | sweeps from each start |
|---|---|---|---|---|
| 32x32x16x16, 32 | 1.09 | 0.476 | 0.520 | 16,000 heat bath; again 0.478 and 0.520 after 8,000 combined |
| 64x64x16x16, 32 | 1.075 | | 0.453, falling | 8,000 heat bath |
| 64x64x16x16, 32 | 1.085 | 0.458 | 0.508, falling | 8,000 heat bath |
| 64x64x16x16, 32 | 1.09 | 0.4755 | **0.478** | 8,000 (hot) and 16,000 (cold) heat bath, then 2,400 combined |
| 64x64x16x16, 32 | 1.095 | 0.501 | **0.503** | 8,400 combined |
| 64x64x16x16, 32 | 1.10 | 0.521, rising | 0.527 | 5,600 combined |
| 32x32x16x16, 64 | 1.07 | 0.467 | 0.524 | 8,000 combined, no drift in either |
| 64x64x16x16, 64 | 1.065 | 0.445 | **0.449** | 2,500 and 5,500 combined |
| 64x64x16x16, 64 | 1.07 | 0.464 (*) | 0.472, falling (from 0.522) | 3,500 and 10,000 combined |
| 64x64x16x16, 64 | 1.075 | 0.498, rising (from 0.464) (*) | | 4,500 combined |
| 64x64x16x16, infinity | 1.04 | 0.426 | 0.530 | 1,200 combined, no drift in either |

(*) started from the final state of the hot run at the next lower coupling. Files: `face_control_32*.out`, `face_control_64*.out`, `dface_64.out`.
So in the box 32x32x16x16 the face has two states at beta_T = 32 and at 64. In the box 64x64x16x16 it has only one at beta_T = 32: the mixed plaquette rises steeply but smoothly (0.458, 0.476, 0.502, 0.52 to 0.53). (At 1.085 the cold start had not come down yet when I stopped; at 1.09, where the ordered state is more stable, it did.) The same at beta_T = 64 at the couplings tested: at 1.07 the ordered state decays, at 1.075 the disordered one does. At beta_T = infinity both states hold for the length of the run.

**beta_L = 512, beta_T = 32, 32x32x16x16, beta_M = 1.10** (`full_512.out`): 0.505 to 0.506 from the hot start, 0.506 to 0.508 from the cold start. The author's scan of this box stops at 1.095, while the rise is steepest between 1.095 and 1.10 (0.482 to 0.506). My run closes this hole: no second state there either.

**Correlation length of the transverse links on the face at beta_T = 32** (second moment, `xi.c`), 32x32x16x16, 1.09: **10.9** in the ordered state (seven configurations, 10.4 to 11.1), 4.5 to 5.3 in the other.

### 2.3 Conclusions of the paragraph

- "With all six couplings finite no second state has been seen": supported.
- **Wrong reason, 512:** "But with beta_L = 512 the plane (0,1) is far from frozen: its string tension, 3/(2 beta_L) = 0.003, is larger than 1/length^2 = 0.002 in the ordered state." The length behind 0.002 is 22.9, measured at beta_T = infinity, beta_M = 1.06. The runs are at beta_T = 32. There the length of the ordered state on the face is 10.9 in the same box, so 1/length^2 = 0.008, and 0.003 is smaller, not larger. The conclusion is right for another reason: on the face the same box has two states at beta_T = 32 that hold (0.476 and 0.520 at 1.09), at beta_L = 512 it has one. So 512 is not close to infinity for this question.
- **Wrong reason, 4096:** "There the sides are hardly larger than (2 beta_L/3)^(1/2) = 52, so this test does not decide the question either." Sides that are too short freeze the plane (0,1) and bring the system closer to the face, where the two states were seen. They can make a positive result worthless, not a negative one. (`referee20/report.md` uses the argument in this correct sense.) The test decides nothing because in this box the face itself has only one state at beta_T = 32: at beta_L = 4096 no second state could be expected. The paragraph has no control run at beta_L = infinity in the same box.
- **Last sentence:** "If the jump stays finite in infinite volume, it should come back at much larger beta_L, because the correlation length is finite in both states (ARGUED)." As a heuristic argument for couplings (beta_M, beta_T) at which the face has a jump in infinite volume this is acceptable, and the label is right. Two things are missing. (i) The argument needs a jump on the face at the beta_T that is used. At beta_T = 32, the value in all runs at beta_L = 512 and 4096, this is doubtful after the table above. (ii) The lengths were measured at beta_T = infinity and for the transverse links only, that is for charged states; for stability the correlations of neutral quantities count too, and they were not measured.
- Suggested text for the end of the paragraph: "On the face the box 32 x 32 x 16 x 16 has two states at beta_T = 32 (0.476 and 0.520 at 1.09, referee21), so beta_L = 512 is not close to infinity here. The runs at beta_L = 4096 say nothing on beta_L: in the box 64 x 64 x 16 x 16 the face itself has only one state at beta_T = 32 (referee21). If at some beta_T the jump on the face stays finite in infinite volume, it should survive at beta_L much larger than length^2 (ARGUED). A test needs a beta_T at which the face has two states in the same box."

---

## 3. Section 0 and F2

### 3.1 What agrees

I compared every theorem bullet with 16-0, and Theorems 5 and 6 also with the statements in B.8, B.9 and C.0. Theorems A, 1, 2, 4, 5, 6, 7 and the Corollary say in Section 0 what the statements say (small exceptions in 3.3), including the restriction to longitudinal sides in multiples of 2s(beta_M), the constants 0.34/D^2 (log 2/2 = 0.347), 0.69/D, 0.03, the factor 3, and the energy sigma*length of the flux states. 0.07 per cent = e^(0.01/15) - 1. "The mass gap is not proved" is said first, and "not a mass gap" at Theorem 4.
F2: the two sentences on simulations agree with (o). "With all six couplings finite I have not seen two stable states" is exact.

### 3.2 Stronger than what (o) supports

1. Theorem 7: "At beta_T = infinity a one-loop calculation and simulations suggest a gap beyond the line of transitions just mentioned, with a correlation length of about 25 at the line that grows like e^(11 beta_M)". The simulations measured the correlation length of the transverse links. These are charged states, for which Theorem 4 proves a gap anyway. The same bullet says that only the gauge invariant states are in question, and for them no correlation length was measured. Correction: "a one-loop calculation suggests a gap beyond the line; the simulations measured only the correlation length of the transverse links there (charged states): 20 to 25 just beyond the line".
2. "What is still weak": "at beta_M close to 1 and large beta_T it seems to fail (numerical)". This reads like a region. (o) supports failure of the box test only where two states coexist, that is on a line. Correction: "it seems to fail on a line of couplings with beta_M close to 1 and beta_T large".
3. Theorem 4: "For them the statement seems to be false at some couplings: two independent simulations show two coexisting states at beta_M close to 1 and large beta_T". (o) says that first order in infinite volume is only "likely"; this reservation is missing here and in F2 ("simulations show two coexisting states"). Add "on tori with sides up to 48". In addition my runs show that at finite beta_T the finding depends on the box: the two states seen at beta_T = 32 on 16^4, 24^4 and 32x32x16x16 become one in 64x64x16x16, and the same happens at beta_T = 64 between 32x32x16x16 and 64x64x16x16. At beta_T = infinity two states were seen on every torus with sides 6 to 48 (author and referee20) and also in 64x64x16x16 (1,200 sweeps from each start).

### 3.3 Less exact than 16-0 (small)

- Theorem 3: "The same for finite beta_L >= ...". Theorem 2 promises "absolute constants, from a box of side 2r(beta_M)". Theorem 3 has another box, and its rate in the directions 0, 1 is 0.01 beta_L^(-1/2), which tends to 0 as beta_L grows. Say "a volume-uniform gap (rate 0.01 beta_L^(-1/2) in the directions 0, 1)". That the result is not uniform is said only further down.
- Theorem 6: "so it can be exchanged with the limit a -> 0". C.0 (1) proves this for bounded observables whose limits a -> 0 on the tori exist. Add this condition.

### 3.4 Side remark on (o), outside the assigned paragraph

"The data do not exclude that the jump disappears on much larger lattices. Then the transition would be continuous: the gap would still vanish there". There is a third possibility: no transition, only a steep rise with a large but finite correlation length. Then the gap would not vanish and the statement for the gauge invariant states could be true. At beta_T = 32 and 64 in the box 64x64x16x16 the data look like this: one state and a steep rise, with a length of the transverse links of 3 to 7 (`xi_64_bT64.out`; the values at beta_T = 32, 4.0 at 1.09 and 6.5 to 7.0 at 1.095, were only printed on the screen). This matters for "seems to be false" in Section 0.

---

## 4. Not checked

- The literature (no network): whether the lemma is known; Liu's paper and the other papers quoted.
- The proofs behind the rows of the record, and the proofs in section 16 (only the statements were compared).
- A rigorous bound on M(u) near 0.3. All conclusions at u = 0.3 rest on numerical values; three programs and the series agree.
- The order of the transition in infinite volume; larger transverse sides at beta_T = 32 and 64; finite beta_L at beta_T > 32. "One state" in 2.2 always means: hot and cold start approach the same value in this box. It is not a statement on infinite volume. Values are means of single runs; the runs marked "falling" or "rising" had not relaxed.
- What Section 0 says about the number of referees and their findings.

## 5. Remarks on the conditions

- Besides `referee20/report.md` I read the first part (about 150 lines) of its companion `referee20/part1.md`, and the raw outputs and one program in that folder. No other referee report was read.
- One simulation at a time, far below 2 GB. Most runs took 2 to 6 minutes, some up to 10 minutes. One state file (33 MB) was in /tmp for a moment and was moved here; all state files are deleted. Nothing outside `work/referee21/` was changed.

## 6. The changed text of 24 December, 00:49

I compared the new versions of (o) (up to the paragraph on the reports of the referees), (p), Section 0 and F2 with my results.

- The corrections of 1.4, 1.5, 2.3, 3.2, 3.3 and 3.4 are taken in, and correctly. The rows of the new table in (o) agree with the output files, also those with a star.
- Three sentences still need a change:
  1. (o): "The two states of the smaller boxes merge at beta_T = 32 and 64 when the longitudinal sides grow to 64." For beta_T = 64 the table has no smaller box, and when this was written there was none beyond short runs on 8^4 (`facemc/face_L8b.txt`). I have now made the run: 32x32x16x16, beta_T = 64, beta_M = 1.07: 0.467 and 0.524, both hold for 8,000 combined sweeps (`face_control_32_bT64.out`). So the sentence is true. Add this row to the table.
  2. (o): "If the transition at beta_T = infinity is real, "the gauge invariant states on the face have a gap for all beta_M and beta_T" is not a theorem that waits for a proof." This needs a second assumption: that the jump survives at some finite beta_T. The entry has this only as ARGUED. If the jump exists at beta_T = infinity alone, there may be a gap at every finite beta_T (then not uniformly in beta_T). Write "If the transition at beta_T = infinity is real and survives at large finite beta_T". The same assumption is needed for "Then no argument can settle ...".
  3. (o): "*Reports of the two referees on this entry* ... The proof below and the argued parts are correct." This is the finding of the first referee only. I did not check the proof of "Large beta_T alone is not the obstacle", nor the parts on the O(4) paper and on the smaller model. Section 0, "Two later referees read the entries (o) and (p) ... and found no error in the proofs there", should say in the same way that each of the two proofs was read by one of them: the one in (o) by the first, the lemma in (p) by the second.
