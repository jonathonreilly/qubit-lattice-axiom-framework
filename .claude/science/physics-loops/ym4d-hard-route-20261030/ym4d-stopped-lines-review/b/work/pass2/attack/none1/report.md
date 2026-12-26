# Report: none1 (rows 1924-2180 = record/FINISH.md lines 2009-2269)

## Progress log
- Step 1: all 261 log rows (lines 2009-2269) read in full.
- Step 1 (cont.): read `record/library/gap-obstruction-inventory.md` (170 lines, all) and `record/library/test-registry.md` (85 lines; the pointer list on line 83 only skimmed), rows 2299 and 2306.

## Working list of stopped lines (first impression, before opening the notes)
a. K2 transport, (VIR-band): rows 1927-1931. b. TERM-R / Theorem CUB / (WRAP-H): 1930-1939. c. staple identity: 1941-1946.
d. Gaussian domination GD and the interacting return (GD-T-1): 1949-1966. e. annealed (DIA): 1967, 1984, 1991.
f. triple-trace mark: 1968-1977. g. (BN')/(TN-free) and G-BN at a fixed coupling: 1992-2028 (fixed bare coupling only).
h. kernel-general slab criterion, drift chain, input (F): 2033, 2039, 2050, 2053, 2055, 2056 (dropped when (PUR-io) was "retired").
i. weak cubic step chain: 2029, 2032, 2035, 2049, 2054, 2057, 2061 (paused). j. IR-LOSSY with UV-RATE (M2b): 2043, 2044, 2048, 2065, 2070, 2075, 2079, 2081.
k. slab stiffness engine P4 / one-wall stiffness H_1w: 2060, 2064, 2067-2078, 2082, 2083, 2090, 2091. l. form L (one-cell Schatten): 2045, 2066, 2069, 2073.
m. cubic-defect engine and the 2+2 anisotropic interpolation: 2072, 2076, 2080. n. candidate correlation inequalities: 2140.
o. Fisher zeros: 2142, 2152, 2154. p. signed site dilution (VD): 2144-2151. q. bootstrap / twist: 2156, 2161, 2163.
r. annealed walk / consumer: 2135-2139. s. spectral coherence: 2143, 2145, 2155. t. walk / KP pushes: 2092-2134, 2157-2180 (fixed coupling).
u. explicit weak endpoint: 2029, 2094, 2124.

## Step 3 background: later log rows (2181-2590, lines 2270-2698), read in condensed form (RESULT part only)
Kill facts used below (row = line in FINISH.md):
- 2206 (2292), 2214 (2300): Phi_2 <= 1/100 on one cube gives everything; 2431 (2539): enough that one cube (2D)^3 has full excited trace <= 1/200 at time D.
- 2241 (stiffness): no stiffness hypothesis is a stand-alone exit. 2246: heights <= beta^(1/400) only. 2298/2310/2312: first open = pinned one-wall decrement to exp(sqrt beta).
- 2299/2306: 0 <= Phi_2 <= S_0 n^4 on SA at every late cutoff. 2300/2307: bounded slow-level count at every fixed side.
- 2319: all nonzero-momentum levels have a uniform box-energy floor; 2437/2441: the residue class theorem. So the open set is zero spatial momentum.
- 2322: ANISO type; 2325-2333: collar/complete cuts, K3 for unrestricted (C). 2421/2424: Phi >= 1 for beta >= exp(C n^2).
- 2443-2445: outside criteria equivalent to the seed up to side factors. 2466/2475: cube test (2567) = link covariance form (65), equivalent to the gap on the matched family.
- 2495 (13),(27): bare seed proved to beta = 19/20 claims; 2496: |Phi_2| < 1/1000 through 0.8165. Fixed bare coupling, no use for the continuum.

## Step 2 findings (notes opened; exact stop reasons). Letters as in the working list

### h. Drift chain, input (F) (rows 2033, 2039, 2050, 2053, 2055, 2056)
- Read in full: `record/library/gap-driftcal-astra62.md` (282 lines), `record/library/gap-flux-guide-astra62.md` (135 lines); `gap-crux-skeleton-combined.md` about 1-340, 385-560, 700-1050.
- (F): one fixed b_0, infinitely many calibrated cutoffs, side 2^16 b_0 L^k, a pin-independent array h_ji with row and column sums <= 1/16, entries <= 1/(16 b^3), a flux with -sum div F = G and |F| <= h Q for ALL pins. (F) => s(64b) <= 9/65527 => (PUR-io).
- Stop reason on file: a change of plan. The combined skeleton dropped (F) "at one b_0, by N's own note" (lines 439, 548, 819); the "retirement" of (PUR-io) behind that was withdrawn (line 114; check 2059, FINISH line 2144). Named follow-ups never run: cross check of row 2055 (line 889), M3-F0 channel anatomy (line 827, 1016-1019), M3-F2 (never stated exactly).
- Not a rejection: `test-registry-b.md` line 211 says "READ -- not a rejection".

### j. IR-LOSSY + UV-RATE (rows 2043, 2044, 2048, 2059, 2065, 2070, 2075, 2079, 2081)
- Read in full: `gap-uvfix-astra62.md` (2079), `gap-phi-engine-astra62.md` (2080).
- Stop reason: rule 13 (d), FINISH line 2166 ("this line gets no further reformulation rows"). A process rule, not a kill.
- Two later rows touch it: 2220 (line 2306) "(12) restates the adjacent-rate problem (U2) rather than reducing it"; 2233 (line 2319) signed bound (23) open.

### m. Cubic-defect engine, 2+2 anisotropic interpolation (rows 2072, 2076, 2080)
- Proved (3): with paired couplings b_j and mixed coupling v <= 2^(-30) the full defect tends to 0 at fixed physical side. Open (9): D^4 int_{v_*}^{v_end} sum_i T_i dv <= 1/3200. FINISH line 2165: "(9) is the order-one band estimate."

### n, o, q (short)
- n (2140): the surviving inequalities are group-blind or speak of fixed coupling only.
- o (2142, 2152-2154): the zero-free strip needed at fixed physical size is of half width -> 11/(6 pi) (borderline), so a natural boundary; the statement is stronger than the gap.
- q (2156, 2161, 2163): K1/K3 with sound reasons (periodic copies; the twisted sector solves every bounded template).

### c. Staple identity (rows 1941, 1943-1946)
- Read in full: `gap-staple-interval-fable.md`. The interval bound is the seed up to o(1) (section 5.1, proved); Theorem SPIN: the 3D O(4) model has the same identity, slope bound and fold, and its defect is >= (1/8) log(466/441) at beta >= 13. Named next step in section 7: a staple-law property that the spin twin lacks. None is named. Section 6 item 3 already tried the 2+2 path "start with only the (0,1)-planes" (rows of line m do it with two paired planes).

## Step 2 findings, continued

### Correction to j (more later attempts than I wrote above)
- Row 2193 (FINISH line 2525, `gap-weak-j-astra62.md`, read in full) is a third and direct later attempt at (J): it extends (J) to
  h^5 d_K <= m < h^5 a_K with d(b) = b^(-3/14) (log b)^(17/14); first unproved step "the signed two-cutoff estimate for 1 <= m < h^5 d_K". Unchecked on file.
- Earlier UV-carry rows outside my half: 1391, 1395, 1398, 1414, 1557-1593, 1711, 1718 (lines 1482, 1486, 1489, 1505, 1648-1684, 1801, 1808).
- So j was taken up again at least three times after the rule-13 stop. The open part (fixed physical side) has never moved.

### a. K2 transport / (VIR-band) (rows 1927-1931, lines 2012-2016)
- Only a step of 2^-73 at a fixed coupling is proved. Check 1931 (`gap-middle-tr-input-astra62-check-opus.md`, read in full): no band endpoint moves for the consumer.
  Check 1929 (line 2014): "TERM alone does not put K2 on the consumer's path". No mechanism named for the signed numerator.

### b. TERM-R, Theorem CUB, (WRAP-H) (rows 1930-1939)
- UV port that matters only after the crux closes; check 1939 (line 2024): fails as a reduction to CA-II Prop. 8.6. Not a gap line.

### d, e, g, p, r, s, t, u (rows 1949-1973, 1967, 1982-1991, 1992-2028, 2029, 2092-2180)
- All at one fixed bare coupling, or an explicit endpoint of the strong or weak side. No use for beta_K -> infinity.
- d: row 1973 stopped after 13 minutes because check 1972 correction 3 shows that the conjunction fails either way (sound).
- g: slab version (H_N) (`gap-crux-after-bn-fable.md` lines 113-123): "equivalent in content to the neutral gap at that coupling, plus worst-case ends"; continued as line h.

### f. Triple-trace mark (rows 1968-1977, lines 2053-2062)
- Its target (14) is strictly stronger than (PUR-io) (check 1971, line 2056). Spectator tensoring keeps all record laws and sends the purity to <= 1/q,
  so nothing that uses record laws alone can work. Row 1974 was stopped after about 9 minutes for this reason (sound).

### i. Weak cubic chain (rows 2029-2061)
- Chain holds (check 2057, line 2142) but "each hypothesis is strictly stronger than its successor's; the unknown (signed contrast R) is unchanged". Weak coupling only; cannot reach Phi <= 1/100.

### k. Stiffness P4 / H_1w (rows 2060-2091)
- Continued in about ten later rows (2198-2318). Row 2241: singlet wall states carry no Casimir, so no stiffness statement is a stand-alone exit.

### l. Form L (rows 2045, 2066, 2069, 2073)
- Continued later: rows 2244, 2256, 2266, 2270, 2273, 2276, 2290, 2293. Row 2276: the order g^2 coefficient is again extensive on every fine shell.

### Sketch leaves of rows 2043-2048
- Form C (SIGN)+(RIGID): (SIGN) is (MONO-Delta) of row 720 (`gap-phys-seed.md` line 355); false for the ordered Ising model (lines 375-377); it gives only boundedness and U(1) satisfies it too. (RIGID) has no method.
- Route P was run as line k. Carbon LEAF-4 (holonomy stiffness) and Neon CORE-L1/L2 (Schrodinger functional) are stiffness exits: hit by row 2241.

## Step 2 and 3 findings, second continuation

### h, more. (F) and Theorem MET (rows 2033, 2055, 2056)
- Row 2033 (`gap-direction-1201-fable.md`, read in full): Corollary PUR = response part + a trace bound at an earlier time. The trace bound has since been supplied (rows 2299/2306,
  FINISH lines 2385/2392). It does not help: the response part is the neutral gap itself (section 3.2: "(H-typ) is not weaker than the crux in its content").
- Withdrawn retirement of (PUR-io): `gap-crux-skeleton-combined.md` lines 113-116 (C7). Second reason on file, still good: lines 438-439 "(F) at one b_0 is nearly as strong as the gap (N's own note)".
- M3-F0 (skeleton lines 826-829) was never run. I ran its abelian half: `work/pass2/attack/none1/u1_flux.py`. Free massless transverse field between two pinned slices: the middle slice answers the
  smallest momentum of the box 2^16 b with factor 1/(2 cosh(b w)) = 0.49999999 for b = 1, 4, 64, 1024, and the same at thickness 2b. By Schur's test the larger of the row and column sums is at least this
  norm, so (F) (sums <= 1/16) fails for U(1) at every b by a factor 8, and slab doubling (M3-F2, skeleton lines 822-824, "not yet stated exactly") does not contract. For a massive field the same factor
  is <= 1/16 only when mass times b >= arccosh 8 = 2.77. So the cut-off of this channel is the mass, asked for the worst pins. Diagnostic only; it names no mechanism.

### j, more. What later work supplied, and why it does not help
- `gap-uvrate-astra62.md` section "A one-side pressure input and its exact reach" (lines 629-671) needs one anchor, "I have no such bridge for these particular witnesses" (lines 669-670). Rows 2299/2306 supply that anchor
  (0 <= Phi_2 <= S_0 n^4 on one common choice of witnesses). Result: the rate then holds for m >= s_0 h^2 instead of m >= h^5 w_K (lines 659-660). Useless for the seed: an error C m^4 h^(-2) is small only for m << h^(1/2).
- The one complete comparison of two cutoffs on file is inside the October construction: the mesh limit there runs over the full sequence at each fixed period (`cmte-commonlimit-opus.md` line 43). It gives no rate
  (line 85), and its bare coupling may depend on the period (line 101; first unproved step of row 2202, FINISH line 2288: sup_N |beta_{N,q} - beta_{N,p}| < infinity). Phi compares two periods at one bare coupling, so nothing can
  be read off for (J). Row 2093 (FINISH line 2178) looked for (J) there and found nothing. A limit without a rate only turns "infinitely many cutoffs" into "one continuum box", which is a restatement.

### k, more. Pin cost (rows 2083, 2091; FINISH lines 2168, 2176)
- The identity and the pin-cost criterion hold (check 2091). PIN-1W-WILSON was not taken up later. Not a candidate: check 2091 item 1 shows that a small mean pin cost already forces the thermal seed and that the converse
  fails for general kernels (so it is stronger than the seed), and Theorem 3.2(1) FAILS.

### x. Strategy round (rows 2084-2088, FINISH lines 2169-2173)
- All five notes read. They propose to scale down and publish, or a certificate at a fixed strong coupling. None proposes a stopped line for beta_K -> infinity.

### y. Repair sweep (rows 2123A-C, 2125D-E; FINISH lines 2208-2215); all five scans in `record/library/prior/` read
- Survivors named there: TWO-PER and ABS-band (scan B lines 23-38), row 1847 (scan C: explicit weak endpoint), rows 845/852 "surviving paths" (scan D line 31) and row 1892 (scan E: odd periods at 13/20). The last three concern a fixed bare coupling or an endpoint.
- Lost hand-over: lines 2211 and 2214 send TWO-PER and ABS-band "to the Fable crux attempt as targets", the brief of row 2127 (line 2217) names them, but `gap-crux-fable-2127.md` and `gap-exercise-fable-2128.md` never mention them (grep count 0).
- Content (read `gap-twoperiod-solve-fable.md` lines 1-350 and its check 1521 in full): (*) gives the purity bound at EVERY bare coupling on the way (check 1521 (i)), so it is strictly stronger than the target; "The endpoint alone cannot recover it".
  Its error term must carry the whole target (Proposition H, holds). Nobody has a method. The only repair text (scan B, item 1: derive the signed response from the transfer trace) is the attempt of row 1520.
  Rows 2572/2573 (line 2681) took the slope family up again: equivalent to its own conclusion on bounded ranges.

### v. Audit reopenings (rows 2020-2030, FINISH lines 2105-2115)
- W11 STEP-1 went into line i. W13 BG-SD-FLOW was run again as row 2375 (line 2467) and stopped at beta = 2, 4, 8; it is a stiffness engine (row 2241). W6, L4, W10, L9 (rows 2373/2374, lines 2465/2466: "owed 32") concern an explicit weak floor or
  certificates at a fixed coupling. N1 (large N, row 2025): "excludes nothing", but no step is named.

### Others checked
- agy rows 1978-1981 (lines 2063-2066): fixed scale; check 1981 rejects the claim that only the cap-exit marginal remains. Row 1942 (line 2027): certificate at a fixed coupling, not buildable.
- o + j combined (my remark; grep finds no such remark in `gap-fz-astra62.md` or its check): with the lossy exit (kappa < (3/2) kappa_1) a zero-free strip of half width > 11/(9 pi) = 0.39 would do in place of 11/(6 pi) = 0.58, so the
  borderline problem would go away. No use now: it needs (J) AND zero-freeness in boxes far above the physical size, which contains the gap, and the only method for zero-freeness is the cluster expansion (row 2152).

### Search for earlier or later attempts (step 3)
- In the eight unindexed run files no hit for: flux array, slab response, transport array, Lyapunov, channel anatomy, two-cutoff, adjacent cutoff, cutoff rate, mixed coupling, v_end, kernel fidelity, slice-pinning, lukewarm.
- FINISH after line 2166: no row cites row 2055 or (F) or slab doubling; (9) of row 2080 is cited by no later row; row 2079 is cited at 2167, 2168, 2306, 2525, 2569, 2570.

## Not read
`gap-exit-check-astra62.md`, `gap-h1w-var-astra62.md`, `gap-p4-slab-*`, `gap-p4-iter-*`, `gap-p4-band-*`, `gap-scalelock-astra62.md`, `gap-twist-astra62.md`, `gap-fz-lit-luna.md`, `gap-drift*-astra62.md` and its check, `gap-suscept-astra62.md`,
`gap-actionA-astra62.md`, `gap-crux-ladder-agy.md`, `gap-crux-exercise-agy.md`, `gap-newmech-neon.md`, and most notes of rows 2092-2180 (all of these rows were read in the log only). Read in part: notes of rows 1975, 2005, 2019, 2045-2047, 2070, 2072, 2073, 2075, 2081, 2128.

## Step 4: ranking (written before opening review.md)

**Verdict: NONE.** No stopped line in rows 1924-2180 has a next step that meets all four conditions. Every line ends at one of three places: (i) the neutral, vacuum-subtracted estimate in a box of physical size
at order-one running coupling, asked in an equal or stronger form; (ii) a statement at one fixed bare coupling; (iii) a weak-coupling statement that U(1) also satisfies.

Runners-up, best first. None is recommended for weeks of work.
1. **j, UV-RATE / (J)** (rows 2065, 2070, 2075, 2079, 2081; stop line 2166). The stop was a process rule, so formally a bad reason. A proof would cut "infinitely many cutoffs" down to one late cutoff, with box up to exp(kappa beta), kappa < (3/2) kappa_1.
   Against: taken up again at least three times (rows 2193, 2220, 2233; lines 2525, 2306, 2319), always the same open signed term at fixed physical side; I can name no new step; true for U(1) as well; the one late exit would still be missing and nothing in the
   record supplies it. The constants would also have to be explicit, otherwise "one late cutoff" is again "infinitely many".
2. **h, flux array (F) / typical-end slab criterion** (rows 2033-2056). Dropped by a change of plan (skeleton lines 438-440, 548); fails for U(1), as it should; two follow-ups never run. Against: strictly stronger than the gap (all pins); M3-F0 is a diagnosis (abelian half done above);
   M3-F2 was never stated and has no contraction source except the mass.
3. **m, inequality (9) on the 2+2 path** (row 2080, line 2165). Never continued; fails for U(1). Against: strictly stronger than the endpoint bound it serves, no method, and the proved end (v <= 2^-30) is a Lorentz-breaking theory that does not approach isotropic Yang-Mills.
4. **y, TWO-PER / ABS-band** (lines 2211, 2214). Handed over and then lost, a bad reason. Against: strictly stronger than the target (purity at every coupling on the way); no method; the slope family was tried again in rows 2572/2573.
5. **c, staple identity** (rows 1941-1946). Exact and useful as a test. Against: the interval bound is the seed up to o(1); the 3D O(4) model satisfies the same identity; the property that would separate them is not named.


## Step 5: comparison with review.md (written after step 4; step 4 above was not changed)

T56 = `record/ym4d-method-transfer-astra63/transfer.md` (row 2456). "Review" = `review.md`. FINISH = `record/FINISH.md`.

**Result: NONE MISSED.** The review has a sound reason against each of my picks. It is right for my half; the corrections below change no verdict.

### What I checked
- Review read completely. All 277 file citations in its lines 724-789 (section-3 rows for 1924-2180), and those of its sections 1, 2 and N1-N4 that point to notes of my rows, printed next to the cited text (`cites.py`, `cites2.py`, outputs `c1.txt` to `c6.txt`):
  no missing file, no line out of range, and I found no citation whose text contradicts the claim. The citation without a file name in line 747 ("check 1983, L50-64") is `gap-direction-fable-check-astra62.md` L50-64 and is right.
- Its log quotes compared with FINISH lines 2034, 2086, 2087, 2118, 2143, 2162, 2166, 2175, 2185, 2187, 2240, 2327, 2544. One is not verbatim: "ENDS (two rounds, no lemma)" (review lines 243, 771); FINISH line 2196 has "ENDS (rows 2105, 2109, 2111: two rounds, no lemma)". Harmless.
- I looked for verdicts in section 3 that are too harsh or rest on a wrong stop reason: none in rows 1924-2180.

### My picks against the review
| Pick | Review | Reason sound? |
|---|---|---|
| j, UV-RATE / (J) | lines 206, 672, 764: "Rightly parked. The rate only carries a seed from one cutoff to the later ones" | Yes. It also says that rows 2299/2306 supplied the pressure input of row 2065, as I found |
| h, flux array (F) | lines 151-171, tests T5 (458) and T7 (499), N4 (693), line 755 | Yes, and stronger than mine: one bad end slice should make (F) false at late cutoffs (ARGUED). T5 is the same U(1) calculation as my `u1_flux.py` |
| m, (9) on the 2+2 path | lines 178, 647: the costs bound the seed's integrand from above | Yes |
| y, TWO-PER / ABS-band | line 753, by content only ("the signed two-period term, the order-one slope bound": "at fixed coupling, ultraviolet, the seed, or something stronger") | Yes. The lost hand-over is not mentioned (correction 1) |
| c, staple identity | line 733 | Yes |

### Corrections to the review
1. **Lines 42-43, also 835.** "The record reaches the same conclusion twice on its own. A sweep for repairs on 3 December (rows 2123A to 2125R) found nothing in rows 1924 to 2091". True, but no independent support. The sweep looked for repairs that move an endpoint,
   and it hardly read these rows: scan E read 22 of them in detail, the last one row 2028 (`record/library/prior/repair-scan-E-sol.md` lines 113-134; short follow-ups at line 136); scan C read 11 of rows 1600-2091 (`record/library/prior/repair-scan-C-luna.md` lines 17, 43). So the
   calibrated lines of rows 2029-2091 were only screened by keywords, apart from a few follow-ups. The lead says so: "the scans read few rows in detail; they are a first pass, not proof that nothing else is repairable" (FINISH line 2208).
   The passage also leaves out the third outcome: TWO-PER, ABS-band and the estimate of row 1858 were sent on to the crux attempt (FINISH lines 2211, 2214; brief at line 2217), and `gap-crux-fable-2127.md` and `gap-exercise-fable-2128.md` never mention the first two (grep count 0).
2. **Lines 620-623 (N1), same in 189 and 781.** "So the route needs exactly the largest strip that can exist, with no room to spare." This forgets the slack of the review's own lines 27-30. With an exit up to the power 3/2 of the true scale (`gap-uvfix-astra62.md` lines 54-58,
   `gap-crux-skeleton-combined.md` lines 760-766) a zero-free half-width above 11/(9 pi) = 0.389 is enough, against a largest possible 11/(6 pi) = 0.584 with free walls (a comparison with the periodic box is then also needed). On the periodic torus the largest possible is
   11/(12 pi) = 0.292 (`gap-skeleton-max-b.md` lines 448-456), below 0.389, so the torus form of row 2142 stays dead even with the slack. No change of verdict: the slack costs the two-cutoff input as well, and there is no method for zeros beyond the cluster expansion.
3. **Line 206.** "No line can use (10) today: it needs an exit at a growing side." (3) of row 2079 admits every side with qm <= h^gamma, a fixed one too (`gap-uvfix-astra62.md` lines 54-58, 205). What (10) buys at a fixed side is one late cutoff in place of infinitely many,
   as the review says itself in line 28. The onset is not explicit, so nothing follows today.
4. **Lines 206, 672, 311 say that (483) has no rate, but not where it is lost or whether it can be had.** See next section.

### A step that neither step 4 nor the review names: a power rate for (483) of row 2456. NOT a candidate
- *Statement.* |Phi_2(r d_A(beta); beta) - Psi(r)| <= C r^p d_A(beta)^(-delta) for r >= 1 and all large beta.
- *Where the rate is lost.* (a) The envelope V_j = (1+j/16)^(-2) + C_* B^(-3/2) (T56 lines 8636, 8641-8644) is only polynomial, because an old label is paid with powers of its score: "The age j-i ... is at most s", hence V_i <= (1+s)^2 V_j (lines 8745-8747).
  (b) (474) (lines 8874-8881) compares each run with the cold law of the same depth, with error C B^(-1/2); different depths give different classical actions, "a serious restriction in (474)" (line 8942). (c) (479) (lines 8955-8960) has a rate, 16^(-min(d,e)), but only for values, and L.2/L.3 use
  it after a limit (lines 9055-9107). "No convergence rate in (483) was required" (line 15341).
- *First step.* Redo (463) for a form-zero insertion with the envelope exp(-delta j) and the weight (1+s) exp(delta s). The gas estimate pays exp(S) for a score S and uses only a cube of it (line 8674), so a small delta should fit; the cold part contracts by 1/16 per step (lines 8698-8703).
  Split off the marginal part, that is, compare at equal terminal coupling. Then compare the law of one run at depth d with the law of the next run at depth d+1 directly, not through the cold law; B(A_d - A_(d+1)) is one more form-zero insertion of size B 16^(-d). It needs (479) with derivatives.
- *What it would give.* With (494) (lines 9203-9213), one exit Phi_2 <= 1/200 at one cutoff beyond an onset, in a box up to d_A^(1+small power), gives the gap (on the inputs of row 2456). The calibration no longer matters.
- *Nobody tried it.* Greps for rate, two cutoffs, adjacent cutoffs, limiting curve, (483) in FINISH, `library/`, the committee and plan folders and the eight run files: no attempt. Rows 2193, 2220, 2233 aim at the same rate through the Wilson action response, they are older than row 2456, and they stop at a signed bound with no
  method, (23) of row 2233 (`cmteg-calcarry-astra62.md` lines 324-337).
- *Why it is no candidate.* It is purely ultraviolet and has a true analogue for weakly coupled U(1) (the finite-size defect settles with a power of the lattice size), so it cannot see a gap. Everything else stays missing: the exit itself. With the rate, an exit in a box up to d_A^(1+small) at arbitrarily late cutoffs is equivalent
  to the seed, and nobody has a method for either. Constants and onset are not explicit, so "one late cutoff" cannot be turned into a computation. It rests on one-step statements of an unrefereed source. All of this is ARGUED; I did not carry out the estimate.

### Corrections to my own report
- Under "j, more" I wrote that "The one complete comparison of two cutoffs on file is inside the October construction". Wrong: (483) and (494) of row 2456 (T56 lines 8619-9296, author only) give the limit at every fixed physical size along all large couplings. I had missed them. For j, "I can name no new step" (step 4) is superseded by the
  section above. The place of j in the ranking and the verdict NONE stay.
- "o + j combined" is wrong for the periodic torus of row 2142 (0.292 < 0.389). It holds only for boxes with free walls.
- Item v is incomplete: W6 was tested again in rows 2391/2406 and W13 also in rows 2390/2405 (review line 756).

### Not read (in addition to the list above)
- T56 only lines 8600-9300 and 15180-15360, the other seven run files by grep only. The review's own test scripts and helper notes under `work/` (R03, R17, R30, R40, t1 to t12, agentB, agentH) not opened; I judged T5 to T7 and T10 from the text of the review.
- Most notes of rows 2092-2180 only at the lines that the review cites. These rows concern fixed bare couplings.
