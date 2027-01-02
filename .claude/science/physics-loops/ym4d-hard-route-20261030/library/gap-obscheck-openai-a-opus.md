# gap-obscheck-openai-a-opus (FINISH row 2024)

Checker: Claude Opus 5.5, laptop subagent, 2026-12-01. Lane head `82ad7c892`.
Items: W5 (row 1883 against row 1860) and W13, row-1835 part (stiff-kernel SDP widths). Both were written by gpt-6.2-astra. This is a cross-provider check.

Status: COMPLETE (2026-12-01). Sections were added as the work went, so (4) COMPUTATION for both items stands after the W13 sections.

## Plan

1. Read FINISH rule 12, inventory rows W5 and W13, inventory Section 8.
2. W5: read rows 1860, 1868, 1880, 1883 and check 1903. Redo the load-bearing logic. Find what the computation decides and how much margin it has.
3. W13: read rows 1835 and 1851. Redo the width arithmetic. Check that the width floors are exact feasibility certificates.
4. Rerun existing scripts from scratch copies with `python3 -I`, nice, one BLAS thread, under 15 minutes per run.
5. Write exact scripts and one Lean file under `ym4d-obscheck-openai-a/`.
6. Search citations. Give the steering verdict, the table and the RESULT line.

Labels: PROVED (re-derived here or exact script here), CITED (checked result on file, with row), ARGUED (inference, or computation short of a proof or a Lean check), GUESSED (floats or no derivation), UNVERIFIED (not checked here).

Sources read in full for the load-bearing parts: `library/gap-weak-charged2-astra62.md` (row 1883, 256 lines), `library/gap-weak-charged2-astra62-check-opus.md` (check 1903), row 1860 link table and floor arithmetic (`library/gap-weak-tool-astra62.md` L55-L75, L236-L258), `library/gap-bgsd-sdp-astra62.md` (row 1835: L1-L70, L200-L294), `library/gap-bgsd-reconcile-opus.md` (row 1851, 101 lines), the row-1835 checkers `exact.py`, `ten_check.py`, `superten_check.py`. Row 1868's derivation of formula (8) and the stencil columns were not re-derived (see W5, T4).

## W5. Row 1883: "row 1860's single-window split FAILS"

### W5 (1) TRUTH

T1. **What row 1860 requires.** Row 1860, link table, `gap-weak-tool-astra62.md` L68: "Show $|b_j^0-c|\le1/16$ at *each* reached depth ... First test the entire $j=0$ Gaussian increment. A result outside this budget rejects this choice even at arbitrarily large $y$." The (W) arithmetic at L246 totals the signed errors to 5/32. The wider variant at L256 uses 7/32. So row 1860 itself names the $j=0$ test as a kill test for its own design. CITED (read here).

T2. **The bare coefficient does not depend on $y$.** Row 1868 (PROVED by the author; check 1879 HOLDS). Hence a failure at $j=0$ cannot be repaired by a higher floor. CITED.

T3. **The decision, given the group sums.** PROVED here by exact rationals (`ym4d-obscheck-openai-a/w5_exact.py`, output `w5_exact.txt`). I re-added the 2592 group sums of `ym4d-weak-charged/row1883-midpoint48.tsv` (sha256 `f7cd4b9f...` matches the run record). Totals 17153852442666, 18514391278139, 7858582381347, 7863869217186 over $d_{48}=33177600000000$. With the hand tail 1/625: $[L,H]=[8319783554671/11059200000000,\ 1057253786213/1327104000000]\subset[0.752295,0.796663]$. Rational bounds give $0.4081465561<c<0.4081465574$ (12 terms of $\sum4^{-j}/(2j+1)$ with a geometric tail; Machin with 12 alternating terms per arctangent). Then
- $L-(c+1/16)>0.28164$. The window fails on the upper side.
- The wider budgets also fail at $j=0$: $L-(c+5/32)>0.1879$, $L-(c+7/32)>0.1253$, $L-(c+9/32)>0.0628$.
- Row 1883 L201-L203 conditional sentences hold: $3/10-1/625+239/1296>5/12+1/16$ and the charged lower total exceeds $3/10$ of $d_{48}$.
- Truncation arithmetic of row 1883 L168-L172 holds: $8S/(2^{96}-1)$ is 0.9903 of $1/625$ (margin 1 percent, as check 1903 found).

T4. **What the decision rests on, and its sensitivity.** The arithmetic above is exact. Three inputs are not proved by a kernel or by a second provider:
1. The per-node interval bounds behind each group sum (external integer check; code read line by line by check 1903, F7: HOLDS). Replay coverage: see (4).
2. The hand bound $\|X\|<M_X$ and the strip, with check 1903's correction ($|g|\ge137/68$). Check 1903 read all steps; it read but did not re-derive the determinant identity. I did not re-derive them.
3. The integrand itself: formula (8) of row 1868, the current cancellation, the plane-wave lift, and the stencil columns $D,E,C,N$. Check 1903 says so (F9, "What this route does not test"). I did not re-derive them either.

I measured how much item 3 matters (`w5_exact.txt`, PROVED arithmetic). A pass needs $b_{\rm ch}\in[0.1086,0.2338]$ with the grid neutral interval, or $[0.0987,0.2862]$ with the hand neutral interval (13) of row 1868. The computed charged interval is $[0.5154,0.5596]$. A wrong overall factor $\lambda$ on the charged trace flips the verdict only if $\lambda\in[0.194,0.454]$ (grid neutral) or $[0.176,0.555]$ (hand neutral). So a factor $1/2$ (for example a double count of the two charged colours) flips it only under the weaker neutral bound. A factor $1/4$ (a charge 2 versus charge 1 error) flips it in both readings. Check 1903 F9 found the Ward identity $A=-2i\,\partial S/\partial k_2$ at three nodes (float, GUESSED). That fixes the charge-2 normalisation of the vertex $A$ against $S$. It does not test $D$, $E$ or $C$. The neutral value from the same code (0.236944) lies inside row 1868's independently proved interval (13), which tests the neutral columns.

Verdict W5 TRUTH: **HOLDS (as ARGUED), GAP for PROVED status.** The logic from "$b^0>c+1/16$" to "row 1860's split fails as designed" is correct (T1, T2, exact arithmetic T3). The value $b^0>c+1/16$ is ARGUED: external integer run outside Lean, partly replayed, and the integrand's derivation (row 1868 (8), stencil $D,E,C,N$) has no second-provider check. No error found. The margin (0.28) survives every perturbation I could name except a charge-normalisation error of the whole charged trace by a factor near 1/4 to 1/2.

### W5 (2) SCOPE

What row 1883 excludes, with all quantifiers (ARGUED level, as in (1)):

> For the 4D SU(2) Wilson action, for row 1860's hard ternary block ($b=3$, root-fixed tree chart, normalised quaternion path mean), the bare Gaussian decrement $b^0$ of the first step $j=0$, defined by row 1868 (8) in the order of limits box $\to\infty$ then $p\to0$, satisfies $b^0-c>0.2816$. Since $b^0$ is the same for every $y>0$ and row 1860's other two terms obey $|r_0|\le32/\sqrt{y_0}\to0$ and $|l_0|\le z_1\to0$, the decomposition $y_0-y_1=b^0+r_0+l_0$ with $|b_j^0-c|\le1/16$ at every depth including $j=0$ fails for every $y_0$. The wider variants (total budgets $5/32$, $7/32$, even $9/32$ at $j=0$) also fail.

What it does **not** exclude:
1. The same ternary block with the first step paid as a finite offset (prefix) and windows only at $j\ge1$. Row 1860 L68 names this option ("A bounded cumulative law would require separate treatment of finite prefixes"). Row 1883 L209 names it too.
2. An entry bracket shifted by the proved Wilson tadpole $100/243$ (CURV-L, row 1895; Carbon row 1885, Prop. 4.2). The enclosure **overlaps** $c+100/243\pm1/16=[0.7572,0.8822]$: $L$ is below the lower edge, $H$ inside. Undecided (`w5_exact.txt`).
3. The single window for another parent action. For the geodesic parent ($b^0-100/243$ by row 1868 (6)) the interval is $[0.3408,0.3851]$. It overlaps the window $[0.3457,0.4707]$: undecided. For K7 the failure persists for every $\alpha\ge0$ (row 1883 L215, conditional).
4. Other blocks, kernels or charts (binary block, other averages, CURV-L's plaquette coordinates).
5. A combined signed marginal in which the regular return carries a signed order-one part (row 1883 L209).
6. Anything about the cumulative one-loop law or the physical running coupling. Row 1883 L209: "A first-step mismatch alone assigns no failure to the cumulative one-loop law."

### W5 (3) CITATIONS broader than the proved scope

| Where | Text | Problem | Corrected wording |
|---|---|---|---|
| FINISH row 1883 RESULT, F:L1961 | "row 1860's single-window split FAILS (pending Lean of the finite arithmetic)" | Understates what is open. The final arithmetic is easy (Lean file below). What is open is the per-node interval bounds (no Lean, partial replay) and a second-provider check of the integrand (row 1868 (8), stencil $D,E,C,N$). | "row 1860's single window fails at $j=0$ (ARGUED: external integer run, about 15 percent replayed by two checks; final arithmetic in Lean file `ym4d-obscheck-openai-a/W5ObsCheck.lean`; per-node bounds and the integrand derivation not kernel- or cross-provider-checked)" |
| FINISH row 1880 RESULT, F:L1958; `ladders/SU2.md` L67 | "the regular return must carry an order-one part (share) of the one-loop drop" | True only if the first decrement must lie near $c$. A finite first-step offset (prefix, or the tadpole-shifted entry of CURV-L) removes that need. | "...cannot hold at $j=0$: either the regular return carries a signed order-one part, or the first step is paid as a finite offset (prefix or tadpole-shifted entry bracket)" |
| FINISH row 1927 brief, F:L2004 | "every weak design on file dead (CURV-L by kappa > 44, rows 1922 and 1926)" | For the W5 part: only the single-window form of row 1860 fails, and only at ARGUED level. The ternary block, prefix-offset variants and the CURV-L entry are not excluded. (CURV-L's kappa reading is W6, row 2023.) | "row 1860's single window fails at $j=0$ (ARGUED, row 1883); CURV-L's entry bracket is undecided by row 1883; no weak design on file has a proved floor below $2^{2800}$" |

Not broader (checked): row 1903 VERDICT F:L1981 (labelled ARGUED); row 1978 RESULT ("if row 1883's lower bound $b^0>3/4$ is verified, the original window fails at every floor", correct as a conditional); row 1985 (says it rests on an interval run outside Lean); brief `gap-weak-ladder-su2-astra62.item` (quotes the enclosure as a value). The crux card and the band ledger do not cite W5.

### W5 (5) STEERING

Decision steered: row 1895 replaced row 1860's single window by CURV-L (keep the ternary block and its proved bare pieces; centre the entry bracket at $c+100/243$). Inventory W5 records this.

Verdict: **justified at the ARGUED level, and it closes nothing else.**
- Row 1868 (6) (PROVED by the author, check 1879 HOLDS) gives $b^0_{\rm Wilson}-b^0_{\rm geodesic}=100/243>1/8$. So the window $c\pm1/16$ and the CURV-L bracket $c+100/243\pm1/16$ are disjoint for the Wilson $b^0$. At most one can hold. Row 1883 excludes the first (ARGUED) and overlaps the second. Moving to the second is the consistent choice.
- Independent support, exact and hand-proved: the U(1) entry value $[239/1296,20/81]=20/81+[-1/16,0]$ (row 1868 (13), check 1879) lies outside $0\pm1/16$ and inside the tadpole-shifted bracket (row 1895 note 1; Carbon row 1885 Prop. 4.2). This is a guide-level twin reading, not a proof about SU(2). It agrees with the tadpole reading of row 1883's excess.
- CURV-L keeps every proved piece of row 1860. Nothing proved is dropped.

Residual risk: the switch would be wrong only if the charged trace were off by a factor of about 1/4 to 1/2 (T4). The cheapest closure is a Claude (different-provider) line-by-line check of row 1868 formula (8), the current cancellation, the plane-wave lift and the stencil columns $D,E,C$ (check 1879 read the current argument but did not check it line by line). Until then, per rule 12 (g), briefs should list W5 as "checked for logic and arithmetic; integrand derivation unchecked". No route needs reopening. The prefix-offset variant of row 1860 is the same idea as CURV-L's entry bracket and needs no separate lane. Row 1927's "every weak design on file dead" must not steer (W5 part; W6 is row 2023's).

## W13 (row-1835 part). Stiff-kernel SDP widths

### W13 (1) TRUTH

T1. **Width formula.** Row 1834's subtracted coupling at $R=1$ is $4y'=b/(1-4b/s)$ with $b=D(\pi)/4$, so $y'=sr/[16(1-r)]$, $r=D(\pi)/s$. It increases in $r$ on $[0,1)$. Two feasible points at $r_{\rm lo}<r_{\rm hi}$ give width at least $y'(r_{\rm hi})-y'(r_{\rm lo})$. PROVED (one line; agrees with check 1851 item 3). Exact values (`w13` part of `check_lean_claims.txt`, Lean file `W13ObsCheck.lean`): $\beta=2$: $r\in\{1/100,21/40\}$ gives $515/3762=0.13690$; $\beta=4$: $\{1/10,111/200\}$ gives $455/1602=0.28402$; $\beta=8$: $\{1/100,107/200\}$ gives $1750/3069=0.57022$. Each exceeds $8/125=0.064$. Row 1835's RESULT prints 0.1368 for the first; the exact value is 0.13690 (a rounding-down, harmless).

T2. **The width floors are exact certificates, not numerical.** I read the three checkers (`exact.py` L1-L60, `ten_check.py`, `superten_check.py`). Each witness is a vector of rationals. The checker tests every equality exactly with `fractions.Fraction`, tests the box $|x_j|\le1$, and tests every PSD block either by exact $LDL^T$ (rejects a negative pivot; accepts a zero pivot only with a zero remaining column; I checked the elimination updates the lower triangle by the correct Schur complement) or by an integer Gram factor plus an exactly diagonally dominant remainder (outward integer rounding of $x\cdot\mathrm{den}^2$; Gershgorin with the defect charged to both rows; correct). The objective rows fix $D(\pi)/s=D(\pi/2)/s=r$ exactly. Floats, LPs and eigenvectors only proposed candidates. So the inventory's "numerical SDP widths, no exact certificate for the failure" is inaccurate. The floors are exact rational feasibility certificates of the generated systems.

T3. **What is trusted and unchecked.** The constraint generators (`model.py`, `words.py`, `compact.py`, `markedjoint.py`, `full8.py`) define which equations and blocks the system contains. No second provider has checked that each SD row is a valid identity of the pinned Wilson measure, or that the systems contain every family the note lists. Row 1835 L200 reports an internal cross-check (102 exact cases of the mark derivatives). Check 1851 did not check the generators. I did not either. If a generated row were invalid, the system would not be a relaxation and its width would say nothing about the true relaxation of that size. UNVERIFIED.

T4. **Replay.** Both strongest-system pairs at $\beta=4$ and $\beta=8$ pass when the system is rebuilt from source words (see (4)). No witness failed.

Verdict W13 (row 1835) TRUTH: **HOLDS** for the stated finite systems. The width floors are exact rational feasibility certificates, replayed on a rebuilt system at all three couplings (two by this row, one by check 1851). The constraint generator has no cross-provider check (GAP for the statement that these systems are valid relaxations of the pinned Wilson measure). No error found.

### W13 (2) SCOPE

What row 1835's stiff widths exclude, with all quantifiers:

> For 4D SU(2) Wilson at $\beta\in\{2,4,8\}$, the straight two-link pin observable on the triangle-wave background at $R=1$, pin strength $s=\beta$, on row 1835's finite box ($R=1$, four coarse sites per axis), **each tested finite SD + Gram + RP truncation** (ordinary path matrices to perimeter eight with loop cutoffs 8, 12, 16; the marked equations; the trace identities; and the strongest system with the full perimeter-ten bank, ordinary SD rows at every edge of every perimeter-ten loop and both tilted profiles) admits two exactly feasible moment vectors whose subtracted couplings differ by at least $515/3762$, $455/1602$, $1750/3069$. So no such truncation can certify $\Delta y$ to within 0.064. At $s=1$, cutoff 12, the floor is $4325/63936>0.064$.

What it does **not** exclude:
1. Larger truncations. No monotone-convergence or exhaustion statement is on file; row 1851 (d) item 3 says the same.
2. Constraints that bind the disconnected two-pin moments. Row 1835 L36-L38 locates all the slack there: with all 7,972 connected coordinates frozen, the 484 free coordinates are disconnected path moments, and the width persists. A constraint family that controls $\widehat C(\pi)$ (for example transfer-matrix or reflection bounds across more planes, a larger coarse box, or a proved decay input) is untouched.
3. Pin strengths other than $\beta$, $\beta/32$ and $1$. Only three values were tested.
4. Other observables: averaged or calibrated blocks (row 1851's UNDECIDED item), other pins, $R\ge2$ with a different subtraction.
5. The Wilson value itself. Row 1835 L30: "The finite Wilson law has one fixed value within its enclosure." The result measures the resolving power of the truncations, not the flow.
6. Group-specific content. The controls (4D U(1), 5D SU(2), K7) have the same witness widths (row 1835 L246-L258). The failure is group-blind.

The threshold 0.064 is itself GUESSED (row 1834 L327, one-loop estimate). The widths exceed it by factors 2.1 to 8.9, so this does not matter.

### W13 (3) CITATIONS broader than the proved scope

| Where | Text | Problem | Corrected wording |
|---|---|---|---|
| FINISH row 1835 RESULT, F:L1915 | "the stiff engine FAILS the kill test" | The proved content is that the tested finite truncations at $s=\beta$ cannot resolve $\Delta y$ to 0.064. "Engine fails" reads as a statement about BG-SD-FLOW at $s=\beta$. | "at $s=\beta$ every tested finite SD + RP truncation (cutoffs to 16 plus the perimeter-ten bank) has $\Delta y$-range width at least 515/3762, 455/1602, 1750/3069 (exact feasibility witnesses; generator not cross-checked; no Lean); the free directions are disconnected two-pin moments" |
| Inventory W13 row, `gap-obstruction-inventory.md` L72 | "1835: numerical SDP widths, no exact certificate for the failure" | Inaccurate in the other direction: the floors are exact rational certificates (T2). | "1835: exact rational feasibility witnesses (checker read and replayed by rows 1851 and 2024); constraint generator not cross-checked; no Lean" |
| FINISH row 1845 RESULT, F:L1925 | "BG-SD-FLOW decided negatively ... (overlaps row 1835)" | Row 1845's theorem covers finite-range RP + sum-rule classes without loop equations (check 1851 (a)); row 1835 covers tested loop-equation truncations. Neither decides BG-SD-FLOW. | "the RP + sum-rule class (no loop equations) cannot pin the zero-angle curvature (PROVED, check 1848); the tested loop-equation truncations of row 1835 are also wide at $s=\beta$; BG-SD-FLOW stays undecided for a calibrated block" |
| Row 1851 RESULT, F:L1929, and `ladders/SU2.md` L39 | "DEAD for the straight pin at every s" | Not supported by row 1835's widths (three values of $s$). The claim rests on row 1851's U(1) twin argument, which is the other half of W13 (row 2023 checks it). | From row 1835 alone: "the straight-pin truncations tested at $s=\beta$ and $s=1$ are too wide; the soft pass at $s=\beta/32$ is action-blind" |

Not broader (checked): `ladders/SU2.md` L77 ("BG-SD-FLOW is UNDECIDED"); row 1851's statement of the stiff widths (item 7, exact). The crux card and the band ledger do not cite row 1835.

### W13 (5) STEERING

Decision steered: the BAND rung engine BG-SD-FLOW was dropped (inventory W13; SU2.md L39 "dead").

Verdict: **the drop is not justified by row 1835.** Row 1835 justifies dropping the tested straight-pin stiff truncations as a certificate for the step. It does not close the route. It locates the slack in disconnected two-pin moments, which a different constraint family could bind. The "dead" reading rests on row 1851's U(1)-twin argument and on calibration (tree ratio 15/28), not on these widths. Under rule 12 (g) the route stays alive until row 2023 checks the twin half. Reopen with this target (row 1851 (d), sharpened by row 1835 L36-L38): a calibrated averaged block, plus a constraint family that bounds $\widehat C(\pi)$, tested first as a numerical GUIDE at $\beta=2$. Briefs should list row 1835 as "checked: the tested truncations at $s=\beta$ are too wide (exact witnesses); you may challenge any claim that larger or differently constrained systems are too wide".

### W5 (4) COMPUTATION

- **Exact or not.** The per-node computation is an outward-rounded integer interval method (Machin $\pi$, Taylor cos/sin with remainder, exact integer residuals for proposed dyadic inverses, Frobenius error propagation, floor/ceiling to $10^{-8}$). Check 1903 F7 read it line by line: HOLDS. It is exact in the sense of the owner rule except that it runs outside Lean, on CPython integers, NumPy/SciPy int64 sparse products under range asserts, and Clang int128.
- **New replay (this row).** From a scratch copy (sources and TSV sha256 match the run record), with the driver's own `--verify-chunk` mode under `guard.py`, `python3 -I -B`, nice 10, one BLAS thread: **240 further 128-node chunks** (30,720 folded nodes), none overlapping the 151 chunks of check 1903, chosen at random above node 134016 with seed 20261201, plus the middle chunk (165888) and the last chunk (331648). All 240 reproduced the recorded four endpoint sums exactly. Guard: peak RSS 89.9 MB, child exit 0, 11 minutes. Record: `ym4d-obscheck-openai-a/w5_verify48_2024.txt`; chunk list `w5_verify48_chunks.txt`. Combined coverage with check 1903: 391 of 2592 chunks, **15.1 percent** of the 48-point grid. This is a replay on the same data path. It is not an independent check. It removes the "middle and last chunk not replayed" gap of check 1903.
- **Exact arithmetic.** `w5_exact.py` (rational, no floats in comparisons) re-adds all 2592 group sums and does every comparison of (1) T3, T4 and (2). Output `w5_exact.txt`.
- **Lean.** `ym4d-obscheck-openai-a/W5ObsCheck.lean` (Init only, `decide`, no `native_decide`). It states and proves by kernel evaluation: the 36 partial sums of 72 groups each, the four column totals, $d_{48}=24^4\cdot10^8$, the exact values of $L$ and $H$, $e^{11/10}>3$ via the degree-5 partial sum, the Machin partial inequality giving $\pi>25/8$, $c<7744/18750<5/12$ from those two, the decision $L>7744/18750+1/16$, the $9/32$ variant, row 1883's sufficient target, and the truncation arithmetic. The two analytic links (exp series lower bound, $\arctan x\ge x-x^3/3$) are textbook and stated in comments. Every claim was evaluated first in exact Python (`check_lean_claims.py`, output `check_lean_claims.txt`). **Lean is not installed on this laptop; the file has not been compiled.** The lead must replay it on the Mac mini (Lean 4.36.0) with the `#print axioms` lines at the end. If `decide` is slow on the 72-row chunks, `decide +kernel` is the drop-in replacement.
- **What the Lean file does not cover.** The per-node bounds (331,776 nodes, each a $248\times248$ complex inverse jet with residual bounds). A kernel check of those is not feasible with `decide` at this size. Two routes would close it: (a) row 1883 L217-L233's cyclotomic field-trace route (exact traces in $\mathbb Q(e^{i\pi/48})$ on 20,992 orbit representatives; not run by anyone), as a second exact data path; (b) a sharper proved bound on $\|X\|$ on the strip (check 1903 F8 samples about 1343 against the proved $7.8\cdot10^6$), together with the exact Schur vertex norms of check 1903 F4 (11.33 against the hand 1650, and so on). That would allow a smaller grid and make a kernel or second exact replay cheaper. I did not estimate the grid size. Neither is needed for steering (see (5)); both are needed before W5 is used as a PROVED step.

### W13 (4) COMPUTATION

- **Exact or not.** Exact rational feasibility witnesses (T2). Reproducible from the author's directory `/tmp/bgsd-1835.EpDolIG3` (still present on the laptop on 2026-12-01; it is under `/tmp` and not in the lane, so it can be lost at a reboot). I copied it to a scratch directory and ran from the copy. Source hashes: `ym4d-obscheck-openai-a/w13_source_sha256.txt`.
- **New replay (this row), different data path from check 1851.** Check 1851 replayed $\beta=8$ and $\beta=4$ from the cached pickled model and rebuilt only $\beta=2$ from source words. I rebuilt the system from source words (`BG1835_REBUILD=1`) at $\beta=8$: `superten_check.py superten8_0.01.json.gz superten8_0.535.json.gz` under `python3 -I -B`, nice 10, one BLAS thread. Both witnesses ($r=1/100$, $107/200$) passed 50,740 equalities and 394 PSD blocks in 328,493 coordinates, including the embedded perimeter-ten check (132 blocks by integer Gram + diagonal dominance, 206 base blocks by exact $LDL^T$). The witness digest of the $107/200$ point is `31b39d9c...`, the same as row 1835 L285. Time 7.1 minutes, peak memory 890 MB. Record: `ym4d-obscheck-openai-a/w13_superten8_rebuild.txt`. I did the same at $\beta=4$ (`superten4_0.1.json.gz`, `superten4_0.555.json.gz`, so $r=1/10$, $111/200$): both passed all 50,740 equalities and 394 PSD blocks; 7.1 minutes, peak 872 MB; record `w13_superten4_rebuild.txt`. With check 1851's $\beta=2$ rebuild, all three strongest-system pairs have now been replayed from source words, not from the cache.
- **Lean.** `ym4d-obscheck-openai-a/W13ObsCheck.lean` (Init only, `decide`) proves the width arithmetic: $y'(r_{\rm hi})-y'(r_{\rm lo})$ equals $515/3762$, $455/1602$, $1750/3069$ and each exceeds $8/125$; also the first-table floor at cutoff 16, $\beta=2$. Not compiled here (no Lean on the laptop); the lead replays it on the Mac mini with `#print axioms`.
- **What the Lean file does not cover.** The feasibility of the witnesses (each about 330,000 rational coordinates against 50,740 equalities and 394 PSD blocks). A kernel check at this size is not practical with `decide`. The smallest system that already shows the failure is the cutoff-16 first-table system at $\beta=2$ (1,295 equalities, 200 blocks, 2,186 pivots; width floor $0.2013$). That is the natural first target for a kernel replay, if the lead wants one. The generator correctness (T3) is a reading task, not a computation.

## Files written by this row

All under the lane folder. Nothing else in the lane was changed. No git command was run.
- `library/gap-obscheck-openai-a-opus.md` (this file).
- `ym4d-obscheck-openai-a/w5_exact.py`, `w5_exact.txt`: exact rational re-add and comparisons for W5.
- `ym4d-obscheck-openai-a/make_lean.py`: writes the two Lean files from the TSV.
- `ym4d-obscheck-openai-a/W5ObsCheck.lean`, `W13ObsCheck.lean`: Lean 4.36.0, Init only, `decide`, no `native_decide`. **Not compiled here** (no Lean on the laptop). The lead replays them on the Mac mini and reads the `#print axioms` lines.
- `ym4d-obscheck-openai-a/check_lean_claims.py`, `check_lean_claims.txt`: every Lean claim evaluated in exact Python first.
- `ym4d-obscheck-openai-a/w5_verify48_2024.txt`, `w5_verify48_chunks.txt`: the 240-chunk replay.
- `ym4d-obscheck-openai-a/w13_superten8_rebuild.txt`, `w13_superten4_rebuild.txt`, `w13_source_sha256.txt`: the row-1835 rebuild replays.

Scratch copies (not in the lane): the row-1883 code and the row-1835 directory were copied to this session's scratchpad and run from there.

## Summary

| ID | Truth | Exact scope | Broader citations | Exact / Lean status | Steering verdict |
|---|---|---|---|---|---|
| W5 (row 1883) | HOLDS as ARGUED; GAP for PROVED. Logic and final arithmetic correct. Open: per-node bounds outside Lean; row 1868 (8) and stencil $D,E,C$ not cross-provider checked. Only a factor about 0.19-0.45 (or 0.18-0.56 with the hand neutral bound) on the charged trace would flip it. | 4D SU(2) Wilson, row 1860's ternary block, $j=0$: $b^0-c>0.2816$, so the single window $c\pm1/16$ (and budgets 5/32, 7/32, 9/32) fails at every $y$. Not excluded: first-step offset (prefix), tadpole-shifted entry bracket (CURV-L; overlaps, undecided), geodesic parent (overlaps, undecided), other blocks or charts, signed order-one regular part, the cumulative law. | F:L1961 (understates what is pending); F:L1958 and SU2.md L67 ("must carry an order-one share"); F:L2004 brief ("every weak design on file dead"). | Outward-rounded integer intervals, external. Replayed 15.1 percent (151 chunks by check 1903, 240 new chunks here incl. middle and last; all exact matches). Final arithmetic in `W5ObsCheck.lean` (not compiled). | Switch from row 1860's window to CURV-L justified (ARGUED); nothing proved was dropped; no route to reopen. Next: Claude check of row 1868 (8) and stencil $D,E,C$. |
| W13, row 1835 part | HOLDS for the tested finite systems. Width floors are exact rational witnesses, not numerical; replayed from rebuilt systems at $\beta=2,4,8$. Generator not cross-checked (GAP for "valid relaxation"). | Straight two-link pin, $R=1$, $s=\beta$, $\beta\in\{2,4,8\}$, row 1835's box, the listed truncations: $\Delta y$-range width $\ge515/3762,455/1602,1750/3069>0.064$ (and $4325/63936$ at $s=1$). Not excluded: larger truncations, constraints on disconnected moments $\widehat C(\pi)$, other $s$, calibrated or averaged blocks, the Wilson value; the failure is group-blind. | F:L1915 ("the stiff engine FAILS"); inventory L72 ("numerical, no exact certificate": wrong the other way); F:L1925 ("BG-SD-FLOW decided negatively"); F:L1929 and SU2.md L39 ("dead at every s": not supported by row 1835). | Exact rational (Fraction equalities, exact $LDL^T$ or integer Gram + diagonal dominance); no Lean of feasibility; width arithmetic in `W13ObsCheck.lean` (not compiled). | Engine drop NOT justified by row 1835. Keep BG-SD-FLOW alive (rule 12 (g)) for a calibrated block plus constraints on $\widehat C(\pi)$; the "dead" reading rests on row 1851's twin half (row 2023). |

RESULT: No FAILS. W5 HOLDS as ARGUED with a GAP for PROVED status (per-node interval bounds outside Lean, now 15.1 percent replayed with exact matches, and the row-1868 integrand not cross-provider checked; only a charged-trace factor near 1/4 to 1/2 would flip it), its scope is the $j=0$ single window for the Wilson parent only, and the switch to CURV-L is justified; W13's row-1835 widths HOLD as exact rational witnesses (not numerical; rebuilt and replayed at beta 4 and 8 here) for the tested straight-pin truncations only, they do not justify dropping BG-SD-FLOW, and six citations (F:L1915, F:L1925, F:L1929/SU2 L39, F:L1958/SU2 L67, F:L1961, F:L2004) plus inventory L72 need the corrected wording above; Lean files `ym4d-obscheck-openai-a/W5ObsCheck.lean` and `W13ObsCheck.lean` await replay on the Mac mini.
