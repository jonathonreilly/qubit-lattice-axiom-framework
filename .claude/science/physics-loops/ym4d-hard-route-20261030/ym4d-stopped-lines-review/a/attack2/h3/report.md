# H3: independent attack on the recommendation about row 2467

2026-12-23. All paths are below review-a/. Short names:
FB = record/ym4d-fresh-attack-b-astra63/build.md (row 2467), CP = its CHECKPOINT.md.
**TR = record/ym4d-method-transfer-astra63/transfer.md (row 2456, 54,255 lines).** B1 = record/ym4d-fresh-attack-astra63/build.md (row 2453).
LIB = record/library. "Checked" = I computed it or derived it by hand. "Read" = I only read it.

## 0. Verdict

- **(a) Copy the folders of rows 2467 and 2465: CORRECT WITH CHANGES.** The numbers are right and the text really is missing. But it is not the only place where the bound of (b) is proved, so this is a cheap safety copy and not a rescue of the bound.
- **(b) The bound: the statement stands, but it is WRONG that the record lacks it.** Sections GE-GI and GT are missing. Yet the same bound, uniform over all phases, has a full written proof on file: TR:43616-43834, equation (2446). According to the log it has been there since 2026-12-16. TR also draws the consequences the later lines needed (TR:42862-42960). Nobody checked it and no later row cites it.
- **Value.** Not a new theorem to recover, but one check to order: TR (2405), (2411), (2446) by another provider. If it holds, line P was never needed, line H closes on paper, line M gets a finite stopping level, and the pressure criterion loses its past test. There is still no gap: what remains is one small reading (line E, or one small pressure value), and that is equivalent to the gap.

## 1. Is the text really missing? Yes

Checked with scripts (labscan.py and others in this folder):
- FB has 15,123 lines and 2,010,997 bytes. The last heading is GD at FB:15104, and its last paragraph is complete. Sections: 186 on file, 373 up to NI. Both numbers of the recommendation are right. CP:93-169 lists GE to NI (mostly "PROVED conditional").
- I searched 17,445 files of record/ (all types, with run folders, committee folders, _astra-thread/, Lean, JSON, logs), the 36 .gz and 3 .zip files inside, _releases/ and work/outside/ for headings and labels GE to NI. The only hits are 7 cross-references inside CP itself. I did not open 781 .npz files (number arrays).
- Only the arithmetic of some later sections is on file, in the same folder: ImpactEuler.lean (GS), TraceLoss.lean (JA, JK, JL), RadialAdjoint.lean (JY), NullBracket.lean (KS, KU), FlatSign.lean (ME), MovingBox.lean (MH, ML), PlaneLog.lean (MP-MT), MatrixVirial.lean (NJ).
- Row 2465: solution.md stops at section 131.2 (line 13658 of 13,695); its CHECKPOINT.md:186 says that sections 207.3-210 are written. "131 of 210" is right.
- Of the eight stopped long runs only these two are cut. Rows 2453, 2456, 2459, 2463, 2470 and 2474 agree with their checkpoints.
- **Error in the log:** record/FINISH.md:2573 (row 2465) and :2575 (row 2467) say "Its outputs up to the stop are relayed in this folder". That is false for these two rows.

What the recommendation should add:
- Where the originals are: `~/ym4d-runs/fresh-attack-2467/_out/` (record/briefs/items/fresh-attack-b-astra63-persistent.txt:26) and `~/ym4d-runs/two-slab-2465/_out/` (two-slab-b-astra63-persistent.txt:41), both on the Mac mini. Lean files: `lean-replay/r2467` and `lean-replay/r2465` on the external disk.
- Both folders still existed on 2026-12-19 (listing in record/ym4d-plan-S-2506/run-1.jsonl:147). I found no later mention and no cleaning rule in FINISH.md. I did not look outside review-a, as the rules say.
- GUESS about the cause: the relay from the Mac mini skipped files above 2 MiB. The two complete Mac mini files have 1.75 and 1.71 MiB, the two cut ones stop at 1.92 and 1.65 MiB. Files from the laptop up to 7.2 MiB came through. If this is right, compare file sizes when copying, not only file names.

## 2. Was the bound proved, used or released elsewhere? Proved on file in row 2456, never used

### 2.1 The place

The statement in (b), rho_2((0,s]) <= C s for all s, is the same as sup_t U_t^2 < infinity in TR's notation: U_t^2 = t^-2 int (1+m/t)^(-5/2) d rho_2, so rho_2((0,t^2]) <= 2^(5/2) t^2 U_t^2 (checked by hand). TR:33827 (1944) writes the same condition directly for rho_2.

| TR | content |
|---|---|
| :235 (front part) | "rules out unbounded dimensionless spin-two weight under the hypotheses of (2405)" |
| :29510 (1698) | P(u) = u^2 int s d rho_2/(s+u^2)^3 <= eps_* at ONE u gives gap >= u/4. This short test "requires no light-ray positivity argument" (:29569) |
| :29547-29558 (1701) | five conditions, each alone equivalent to a gap. (d): the log average of the shear weight tends to 0 along a sequence |
| :42725 (2397), :42787 (2400) | slope bound and interval bound for U^2, constant common to all phases |
| :42870 (2405) | sup_{b>=1} D(bv) <= C(1+D(v)); D(v) <= c_0 gives gap >= c_1 v; D(v) = v^-4 int_{m<=v} m^2 d rho_2 |
| :42925 (2410) | T^3 p_F(T) < c at ONE T gives a common gap (SU(2), with the extra Sussman-Alpoege inputs). No condition on the past |
| :42934 (2411) | T^8 X(T) <= c_2 at ONE separation gives gap >= c_1/T; the same with T^10 D_C(T), the curl reading |
| :42944 (2412) | liminf k^8 r_k = 0 for plaquette ratios gives a gap in almost every phase |
| **:43616-43624 (2446)** | **sup over phases and over t > 0 of U^2 is finite. This is (b)**, proof to :43834 |
| :43834 | the constant is common to all phases |
| :43843 (2460) | trace moment A <= A_UV; gap if and only if A = A_UV. This is the statement of CP:96-97 |

Its status in its own words: "PROVED ... by hand under the same hypotheses as (2405), unreviewed" (TR:43618), and "None of these analytic steps has been independently reviewed" (just after (2460)). So it stands exactly as high as CP:93, 97 (also a hand proof without a check), with the difference that its text exists.

### 2.2 Does it cover the November family? Yes as far as the inputs go

TR uses the October release (inputs listed at TR:14421-14460 and in the guide TR:616-690). I compared the two releases (relstrip.py, comments and white space removed): of 9,457 October files under YM/, 9,089 have the same code in November. In the directories that state the inputs (OS, Phase, Heat, Hilbert, Mink, SNAG, Spec, Boundary, Labels) every file is the same; in YM/Euclid only Comparator.lean differs. The November existence proof builds the same records F, L, Q with SeparatedOPE and TraceExclusions (_releases/OpenAI-YM-20261104/lean/Comparators/Existence/Solution.lean:42-62; compare _releases/OpenAI-YM-20261028/Construction.lean:16-31). A checker still has to confirm the short-distance input (814) (TR:15107) on the November choices. The pressure part (2406), (2410) needs the SU(2) inputs on top.

### 2.3 Two independent runs agree

Row 2467 was started with the outputs of rows 2453, 2456, 2459 and 2463 removed (FINISH.md:2575). Both runs reach the same numbers: TR has the weights 6, 11, 31 over 36 (TR:43366-43410, (2431)); CP:96 has 1/3, 11/18, 31/18, which is twice the same. Both give at most 31/6 times c_uv for the infrared intensity. The last step differs: TR excludes power growth by strict concavity plus an exchange identity (TR:43683-43834), sketch 4A by the zeros of a Gamma quotient. This is real support, but both runs are the same model, so it does not replace a check.

### 2.4 Nobody used it

- Name search in LIB, record/committee-Y, record/briefs, record/gates and FINISH.md: TR is named only in FINISH.md:2564, :2571, briefs of the runs themselves, LIB/cmtey-crux-astra63-check.md:162 (a word search) and record/committee-Y/carbon/report.md:11, which read only the CHECKPOINT tail. TR's own 13-line CHECKPOINT.md does not mention the bound. That explains the oversight.
- Rows 2468 to 2590: no proof of the bound; it appears only as a hypothesis (section 4). B1 has it as an unproved target B_* (B1:53201-53209; :55159 "unproved"; :55165). In FB it is the named hypothesis (BM.1), FB:5847.
- November release: no. The bounds are for r to 0 only, and README.md:15 says that more "would require significantly more control over the infrared behaviour". 47,158 files searched, no spin-two spectral bound.
- Public text work/outside/nov15-text/cym.txt (760 pages): no. Page 13: at long distances the expansion "ceases to be controlled"; pages 549 and 560 make no large-distance claim; pages 751-753 treat the spectral measure of the trace at high energy only.

## 3. Check of sketch 4A (work/refute-g.md:204-265)

**No wrong step found, no counterexample found.** It is a sketch with gaps that it mostly names itself.

By hand: steps 2, 3, 4, 5, 8 and the moment identity of step 7 are right. d(4A)/dt = -2t e(t) follows as stated. At l = -1 the zeros 6, 8, ... would go to -7, -9, ..., which are not zeros, so step 8 is right given FQ.
By my own program (freetest.c, ratio.py; free fields, mass 1, light-front two-particle states):
- int_0^3000 Omega dz/z = 8.491e-4 against a tail of -8.488e-4, so the full integral is 0.
- E[b log b] = 0.333333, 0.611111, 1.722218 (expected 1/3, 11/18, 31/18).
- Scalar and Dirac field: P(t) = int m d rho_2 to 1.5e-10 or better at seven t from 0.01 to 4; e(t) >= 0 everywhere; 4A(t) falls from 1.3333 to 0.3126 (start expected 4/3) and from 14.664 to 2.500 (start expected 44/3).

Hypotheses that must be written into the statement:
1. The stress-space hypotheses BI.1 (FB:5448 ff.): polynomial energy bounds, boost Ward identity, unique vacuum.
2. Finite c_uv, and free short-distance limits of the two- AND three-stress functions, uniform over the phases if C is to be uniform.
3. Step 1 needs (FJ.1) for the actual theory. FB proves it only for the homogeneous limit; the "mixed difference" (CP:92) is missing.
4. Step 6 to 7 needs uniform integrability of the Omega term on the chosen windows. Any fixed multiple of c_uv is enough there.
5. h must commute with E(dy); the chain FH to FS that it uses has no check.
6. C is an existence constant. It is not 1.

Test theories:

| theory | result |
|---|---|
| free photons | equality, density constant. So (b) alone never gives a gap |
| free massive vector | bound true, but sup_s rho_2(0,s]/(c_uv s) = 1.0113 at s = 201 m^2, local density up to 1.137 c_uv (computed). **C = 1 is false**; "some C" stands |
| generalized free field | has no local stress tensor with finite c_uv, so hypothesis 1 or 2 fails. It is outside the claim, not against it |
| interacting infrared fixed point (Banks-Zaks type) | allowed. Intensity <= 3 a_IR <= 3 a_UV = (31/6) c_uv, so the bound holds and the theory is gapless |
| very light scalar, dilaton or pions | enter rho_0 and the null part, not rho_2 near 0. Bound true |

A counterexample would need an unbounded chain of ever larger c at low scales. The budget 31 c_uv/18 forbids it.

## 4. Missing sections against open steps of later lines

First column: what the checkpoint promises. Last column: whether TR already gives it.

| CP | open step in a later note | on file in TR? |
|---|---|---|
| 93, 97 bound | **P**: LIB/plan-2569-P-astra63.md:11, :393 ("if y is bounded on a late tail ... even the power version of P follows"), :605, :645; check plan-2569-P-carbon-check.md:18 (E and P, E and y bounded, and the gap are equivalent) | yes, (2446). By (2411) line E alone gives the gap, so P was not needed at all |
| 94, 97 bound plus lower bound | **H**: LIB/plan-2533-H-astra63.md:36 ("H iff d is bounded or m_W>0"), :436 (first unproved: "that its attenuation stays bounded") | yes, (2405) with (2446): in a gapless phase y lies between two positive constants, d(t) = 10 log 2 + 2 log(y(t/2)/y(t)) is bounded, so H holds (my deduction) |
| 97 one-reading test | **M**: LIB/plan-2533-M-astra63.md:46 ("conditional stopping level, with no supplied number") | level finite by (2411); still no number |
| 93, 97 | **Pressure, plan 2498**: LIB/next-plan-astra63.md section 1, targets A and B, made to feed the past test of B1 Theorem 1731 (B1:55119-55153) | yes, (2410). A and B can be replaced by liminf T^3 p_F(T) = 0 |
| 97 (GW) | **E and D**: LIB/plan-2569-E-astra63.md:432; LIB/plan-2524-D-astra63.md:580 (single dip needs a log exponent above 5+M) | yes, (2411): one small reading, no log. The dip itself stays open |
| 93, 97 | **L and W, plan 2579**: LIB/next-plan-2579-astra63.md:60, :72, built with log(1+S_j) because S_j might be unbounded | yes: S_j is bounded, and at least one S_j in each fixed number of octaves is bounded below in a gapless phase (my deduction) |
| 94, 114-122 conformal limit, finite trace budget | **U, plan 2579**: LIB/next-plan-2579-astra63.md:82 ("no supplied infrared conformal endpoint", "a finite inclusive budget of the right kind would have room"); its check :447-450 "none found" | mostly: TR:259-267 (conformal limit along subsequences) and (2460) (A <= A_UV). Related to U, not the same object |
| 119 | **T** (trace weight): LIB/plan-2514-T-astra63.md:27 (statement), :622 (open) | no, and the missing text cannot give it by the budget alone: the budget uses only the spin-two part and the null energy, which do not change when the stress is improved; T does change. A massless scalar with the canonical stress loses nothing of the budget and still fails T (T's own control, :19) (my argument) |
| 143-150 (series to second order) | **S, U** (identification): LIB/plan-S-astra63.md:413 (21); LIB/plan-2524-U-astra63.md:488 (remainders between the physical theory and the formal series) | (21) was settled later (LIB/plan-2514-S-plus-astra63-check.md:637). For U see TR:354-380, a claimed all-orders comparison, hand argument, unchecked (read only) |

No help for a later line, and no conflict, in: CP:98-113 (information costs, strips, phase selection, transport form of the loss; CP:105-106 give a positive area cost of fixed strips without noise, while line F needs vanishing cost at fixed noise, LIB/plan-F-reopened-astra63.md:588), CP:124-139 (other fields, point fields), CP:151-156 (measurements at opposite frames; line I, LIB/plan-2524-I-astra63.md:469, asks for a different object), CP:158-169 (short distance or small volume; line R, LIB/plan-2583-R-astra63.md, last lines, needs moving coupling at large size).

From TR alone, not from the missing sections: (1701)(d) would let R and T of plan 2514 give the gap without the extra premise Q ("Q is OPEN on the Wilson phase", LIB/next-plan-2514-astra63-check.md:103).

**One more result on file that nobody used:** FB:13869-13899 (FO.1) gives y(t)^2 = o(t^eps) for every eps > 0. Row 2574 proved only y = o(t) (LIB/plan-2569-E-astra63.md:13).

**Result: I found nothing in the missing sections that a later line needed and that TR does not already have**, except perhaps details of CP:114-122 for line U of plan 2579.

## 5. What the recommendation is worth

(a) Do it, it is only two folders of text. Reasons: a second derivation of the bound, sections 132-210 of row 2465, and the trace-budget sections (CP:114-122). Also correct FINISH.md:2573 and :2575.

(b) Replace "checking it is optional" by this order of work:
1. One check of TR by a provider other than OpenAI. Order: (1698) TR:29499-29660, then (2405)-(2412) TR:42862-42960 with (2397), (2400) before it, then (2446) TR:43616-43834. The guide TR:616-690 lists what each step rests on. Give the checker sketch 4A as the shorter second route.
2. If (2411) holds: record that y small at ONE late t gives the gap. Then P is superseded, and H and M are only of use as tools for E.
3. If (2410) holds: replace targets A and B of plan 2498 by one low pressure value.
4. Do not book any of this as progress on the gap. Photons and Banks-Zaks theories satisfy the bound. LIB/check-november-pressure-carbon.md:348-360 says so already for B_*.

This matters now because row 2588 (FINISH.md:2696) lifts the two-round limit and row 2590 (FINISH.md:2698) reviews the stopped lines. P and H should not be reopened before step 1.

## 6. What I did not do or could not follow

- Checked by hand in TR: the final contradictions (2453)-(2458), the uniformity step TR:43834, the slope formula in (2397), (2407)-(2411) and the exponents, all given their stated inputs. I found no error.
- Only read: the measure limits behind (2400), and the long null-plane chain (sign (1249), measured centre (1536), support (1566), (1590), exchange (1899), contacts (2171), (2366)). It is thousands of lines. I found nothing wrong and cannot vouch for it.
- Not decidable for me: whether the original folders still exist today.
- I did not open review.md, refute-*, sweep*, cross.md or other attack2 files, except section 4A as allowed.
- Files in this folder: scripts (*.py, freetest.c) with logs. I wrote nothing outside this folder.
