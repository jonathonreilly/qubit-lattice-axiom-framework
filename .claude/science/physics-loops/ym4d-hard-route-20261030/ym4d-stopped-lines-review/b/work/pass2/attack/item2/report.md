# Item 2 attack report: the second induced law at an explicit weak coupling

Attacker: Claude (Opus 5.6). Started 2026-12-23 16:32. Work log first, conclusions at the end (section Z).
All line numbers are in files under `(SSD)/Mac Storage/Work/Codex/ym4d/review-b/record/` unless another path is given.

## Log

- 16:32 read COMMON.md and item2.md. Sheet slip 1: the check of row 2389 is named `check-redo-2022-1.md` in the sheet; the file on disk is `library/redo-2022-1-check.md`.
- Read whole: `library/redo-2022-1.md` (row 2389), `library/redo-2022-1-check.md` (row 2404), `library/cmtew-block-guide.md` (row 2423).
  - row 2389 L341: "Even a proved sign on this bare block would still require an interacting return before giving an explicit weak endpoint."
  - guide L759-762: no bound on the depth-two remainder beyond one loop; L758-760 one loop only.
  - guide L724-728: the universal one-loop running is -(11/(3 pi^2)) log 3 = -0.408 for one block of side 3; the second increment -0.504 is 1.24 times that.
- 16:5x read `library/cmtew-block-sign.md` (row 2425) statement part L1-L160, L401-L405, L957-L966, L1010-L1012, RESULT L7131 ("The first unproved continuation is a stiffness estimate for the second induced law"); NOT read: L216-L957 in detail, the embedded archive L1030-L7130.
- read `library/cmtew-block-sign-check-fable.md` (row 2428) L1-L144, L324-L390; key line L372: "So the certified $0.3447$ cannot be iterated as a per-step decrement; the second-step decrement is a different number, still to be computed and bounded." L370: "Its stiffness readout needs a new expansion with induced vertices. Nothing in rows 2389 or 2425 bounds it." L371 decrement of one coefficient is no bound on the rest of the induced action, "it is not a two-sided return".
- read `library/cmtew-block-sign-check-xai.md` (row 2427) whole.
- read `library/gap-wpar-astra62.md` (row 2189) L1-L60, L385-L605. L17: every one-plaquette head leaves remainder >= 2^-207 y (non-Wilson part grows like y). L603: "The weak endpoint remains existential, $y_F>2^{2800}$".
- Found earlier verdicts on exactly this step:
  - `ym4d-cmtex-slab-check/codex-X-report.md` L193: "Even a negative second drift would give neither the interacting tower nor its time of arrival." and "The next weak-side result I would value is a bound on the return of the other interactions and the normalization on **both** shapes, with the interacting remainder at a named lower stiffness."
  - same file, last paragraph of the section on allocation: "I would not spend the two machines on ... a long sequence of perturbative sign checks without an exit estimate".
  - `ym4d-cmtew-crux-fable/prompt.txt` L133-138: "nothing follows about iteration or a gap".
  - FINISH.md L2536 (row 2428): "Nothing follows about iteration, an endpoint or a gap, and the certified 0.3447 ... is not a per-step decrement."
- Read FINISH.md rules 13-14, the yardstick line, rows 1751 (scale chain design; L1841), 1770, 1953, 1958, 1959, 2124, 2189 (L2278), 2190, 2191, 2299, 2306, 2388, 2389, 2404, 2423 (L2515), 2425 (L2517), 2427 (L2519), 2428 (L2536).
  - row 1751: "the number of certified order-one steps is linear in its threshold y_a; infeasible with the release constants" (y_a > 2^2800 there; here y_a = 2^(2^41)).
  - row 2299: on file already, existentially, all the weak steps at once: 0 <= Phi_2(n L^K) <= S_0 n^4 at every late cutoff; "First unproved step after this one: the passage from this side to a side where Phi_2 is small"; "nothing here moves in scale".
- Read `library/ladders/FLOOR.md` whole and FINISH rows 1766, 1769, 1793, 1795, 1796, 1798, 1799, 1803. IMPORTANT precedent:
  - row 1770 (checked 1791) already certified the sign of the FIRST step for the predecessor block (straight dyadic path): J in [-0.35460,-0.35446] at the SAME coupling scale 2^(2^41).
  - rows 1793/1795 (`library/gap-floor-fl3-astra62.md` L21, L128-L137; `...-check-opus.md`): with the SAME Hessian readout that block has NO finite repeat threshold: after k_* = 1+ceil(log2(6(1+4a_1))) steps |Y_k| < 1/256 however large y_0 is. L128: "In particular an estimate $y'=y+J+O(1/y)$ with a common constant implies this inequality above any fixed positive floor. The sign and the numerical enclosure of $J$ are unnecessary for the contradiction."
  - rows 1796/1798: the same for whole-face kernels and nonlinear endpoint means. The seven-path mean of row 2189 was chosen to escape this at the quadratic level ((2189.7)); at finite coupling the return is open.
- Read `library/gap-floor-fl3-astra62.md` L1-L230 (whole argument) and `library/gap-weakend-inventory-luna.md` L1-L98.
  - KEY: the release (Sussman-Alpoge Lean, pinned 3932084a9b82) already has the repeated decrement for ALL weak steps, in cumulative form: `gap-weakend-inventory-luna.md` L58-L60 "`abs_flow_step_le : |x (t + 1) - x t| ≤ 2 * T.B`; `descent : lam * ((j : ℝ) - i) - cr ≤ x i - x j`; `lam_pos : 0 < lam`", L63 speed (11/(3 pi^2)) log(side), L72 `HasLinearDescent`. Constants existential, floor y_F > 2^2800.
- Read `library/gap-band-ledger-opus.md` L100-L202 (sections 3.2-6).
  - L110 (W2): "Trajectory: beta_K/(K log L) -> 11/(3 pi^2) ... late cutoffs ... KERNEL: `PurIo.lean` L172-L176, L353-L356". The averaged decrement along all weak steps is a compiled theorem of the release.
  - L138: "The only explicit-constant weak step for the Wilson weight is one bare step at y >= 2^(2^41) (row 1770 ...). It does not iterate (FL3, FL3b, FL3c: rows 1793, 1796, 1799, all checked)."
  - L189 (what moves the weak endpoint): "a class B(y) of actions ... closed under one exact-marginal block step T, with T(B(y)) in B(y') and y - delta_2 <= y' <= y - delta_1 for every y >= y_a, constants explicit". Two steps at one Y are not that.
  - L190: "for the step count to change in practice, y_a must be of order 100 or below".
- `library/cmtei-scalereach-astra62.md` L229: row 2189's step "still needs a signed small-momentum variance difference under a *fixed-output* law. There is also no identification of that derivative with $H$ in (8)."
- Read `library/cmtev-skeleton-r1.md` L80-L108 (the lane's own list of what feeds the seed).
  - L95-ish S1e: `AFLimit ∧ Anchor ∧ Cross W ∧ Cross B -> SeedSA`; S13 ("F"): betaAt L M k g0/(k log L) -> 11/(3 pi^2) is KERNEL (2350, rebuilt 2352); S14 ("A"): anchor CHECKED (2299, 2306). Open: the two crossovers W and B. The proposed step feeds only F, which is already a theorem on the family the seed uses. No node of the skeleton takes an explicit weak endpoint as input (S1 row: "effective-action class (2194, checked 2197; no weak handover)").
- theta = pi twin and matter twins already on file: `library/gap-wall-assumptions-opus.md` L168 (N11), L212 (C7); `library/gap-assume-opus.md` L284; `library/gap-crux-direction-fable.md` L85 (Banks-Zaks window).
- KEY FIND in the un-indexed large file `ym4d-fresh-attack-astra63/build.md` (row 2453), sections 42-60: a REPEATED decrement of an interacting stiffness of the actual SU(2) Wilson law is already proved there, through many scales, for the flat-wall slab readout:
  - L6503-L6509 Theorem 128, (403): sup_{1<=h<=beta^theta, n>=3} |H_h(n;beta) - beta - F_h(n)| <= C beta^{-c};
  - L6534-L6544 (404) and text: F_h = -g log h + O(1), g = 11/(3 pi^2), so H_h = beta - g log h + O(1) for h <= beta^theta, n >= h;
  - L8027-L8031 Theorem 171 (490): signed step for every d >= 1;
  - author's own scope, L8040: "At h=beta^theta the total logarithmic gain is still of order log beta, much smaller than the initial stiffness. A restart with control of the non-Gaussian effective law would be a separate result."
  So the "decrement that repeats from step to step" exists on file for ~ theta log_3(beta) factor-3 steps and moved nothing toward the seed. (Line numbers to be verified below.)
- (after context break) Verified every line number used below by printing the line. Corrections to the notes above: S1e is `cmtev-skeleton-r1.md` L94 (not "95-ish"); in `build.md` the statement of Theorem 128 is L6504-L6509, (404) L6532-L6540, the scale limitation L6526, Theorem 171 L8021-L8026, the scope remark L8040. Sections 42-60 of `build.md` are NOT covered by the checks on file (row 2457: sections 23-31; row 2458: 13, 19-21, 68-72), so Theorem 128 is author-only.
- MORE FINDS of the aim ("a decrement that repeats from step to step") already on file:
  - rows 2312/2317, `library/cmtel-wallrunning.md` (3) and RESULT L258: actual Wilson law, same coupling beta, H_beta(p) - H_beta(r) = g_1 log(r/p) + O(1), p = floor(beta^{1/30}), r = floor((beta/log^4(2+beta))^{1/15}); check `library/cmtel-checkwallrunning-opus.md` L311 "No step fails", conditional on row 2212's Gaussian coefficient. RESULT ends "The neutral-gap exit remains open."
  - rows 1799/1803, `library/gap-floor-fl3c-astra62.md` L120, L158, L172: an exact block of 4D SU(2) with a local star readout has y' = y - 5/12 "at every depth", y_a = 1/2. Check 1803 (FINISH L1892): HOLDS; "the same in U(1) and 5D". L172: "no control of the action needed at entry to S1".
- Earlier attempts at the aim, all stopped at the return and none at the sign: `library/gap-wpar-fable.md` (row 1949, check 1954) L56-L62 (table and "Every weak road on file stops at the same place: the return of the class under the interacting (non-Gaussian) parent law"), Lemma ORBIT L71-L95 (check 1954: for labelled classes only), L529-L531; `library/gap-weak-step2-fable.md` (row 1859) L146-L152 (E1)-(E3); `library/gap-floor-fl3-astra62.md` L21, L128.
- Published status of the running coupling, on file: `library/t0-approach.md` L156, `library/lit-balaban.md` L147, `library/cmtei-littools-luna.md` L37: Balaban's CMP 109 Theorem 2 (coupling stays in ]0, gamma]) was announced, and in CMP 122 (1989) p. 355 its proof "has not been published yet, so we have Theorem 1 with the assumption".
- One more find, on what a stiffness decrement can ever deliver: `library/cmteg-exit-opus.md` L85-L106 (row 2241), Theorem K: a fixed positive-type, reflection-positive one-plaquette SU(2) weight w_R meets the same wall-stiffness bound as Wilson at the same block and has "Phi_2(D;w_R) > 1/100 for every integer D >= 3" (L95). Check row 2254, `library/cmteh-checkmixture-astra62.md` L172: holds in its profile-wide scope; "The homogeneous-only Wilson exit remains open." (Wall stiffness, not the polar-block Hessian.)
- `library/cmtel-wallrunning.md` L235: the running curvature "is one Taylor coefficient of the boundary effective action"; "Iteration would need a source-response estimate for the induced action, including its generated interactions and boundary terms".
- Web search (standard mode, generic queries, nothing personal); pages read through a summarising fetch tool, so second-hand:
  - Balaban, CMP 109 (1987) 249-301, https://link.springer.com/doi/10.1007/BF01215223 and Project Euclid cmp/1104116842: small-field effective actions and a coupling-constant renormalisation in d = 4. No explicit constants and no per-step sign found in anything the search returned.
  - Balaban, CMP 122 (1989) 175-202, 355-392, https://link.springer.com/doi/10.1007/BF01257412: large fields, ultraviolet stability.
  - Dimock, arXiv 1108.1335, 1212.5562, 1304.0705: the method for phi^4 in d = 3.
  - Meurice, "Roadmap for proving the Yang-Mills gap with the Tensor Renormalization Group", arXiv 2612.06189 (3 Dec 2026): a plan to bridge weak and strong coupling numerically with error control; no explicit weak threshold, no theorem.
  - Hara, Hattori, Watanabe, CMP 220 (2001) 13-40, https://link.springer.com/doi/10.1007/s002200100440, abstract https://web.ma.utexas.edu/mp_arc-bin/mpa?yn=00-397: the one published case I found where an explicit weak end was joined to a strong start by computer (hierarchical Ising model, d = 4), "After 70 iterations". It controls the whole single-site measure at each step, not one coefficient, and needs 70 steps, not 2^(2^41).
  - Nothing found that proves, refutes or makes superfluous the two-step sign in d = 4 for a named block.
- Script `constants.py`, output `constants.out` (floats, bookkeeping only, no proof step).

## 1. The step in my own words

Take the Wilson law at Y = 2^(2^41). Block once with the seven-path polar mean and a soft pin of strength Y: law 1. Block law 1 in the same way: law 2. D_k is the second derivative of minus log density of law k at the identity field, long-wave transverse part, bulk limit first and momentum to zero second. At tree level D_k = Y at every depth (`gap-wpar-astra62.md` L493). Row 2389 gives D_1 = Y + J1 + R with |R| < 2^(-2^40) (`redo-2022-1.md` eq. (4)); row 2425 gives -24.961272 <= J1 <= -0.344717, conditional on row 2389 (`cmtew-block-sign.md` L17, L7131).
Proposed: (a) the same expansion for the joint law of both layers, D_2 = Y + J2 + R2 with R2 tiny; (b) a certificate that J2 - J1 < 0, guide value -0.503 +- 0.012 (`cmtew-block-guide.md` L740-L741).
What would be proved: two numbers, at one coupling, about one coefficient of the first two induced actions.

## 2. Tests of the statement

The statement passes every test I could make. I found no reason to think it false.
- Size. Textbook lattice perturbation theory gives the lattice-to-MSbar constant -4 t1 = -1.110 in the unit y = 4/g^2 (recalled; the script reproduces the known scale ratios 19.82 and 28.81). J1 = -1.110 - 0.408 - 0.045 and J2 = -1.110 - 0.816 - 0.140. The leftovers are small, so the guide values have the right size. This also shows that J1 is mostly the change of scheme from the Wilson plaquette, as the checker says.
- Universal rate. -(11/(3 pi^2)) log 3 = -0.408 per block; second increment -0.503.
- U(1). First step: the neutral part, -0.2468, is negative too, so the sign already certified does not read the group. Second step: +0.005 +- 0.004 (guide L769-L770). So the second sign would be the first sign in this block series that separates SU(2) from U(1). This is the best thing to be said for the proposal. What it reads is asymptotic freedom.
- Z_2: no continuous directions, D_k undefined. SO(3): same Lie algebra, so the same charged loop up to the quartic term (argued). D_k does not see the centre.
- d = 5: tree factor 3 per block, the sign fails, as it should.
- Part (a) at depth two. With the scheme of constants of row 2389 (Gaussian normalisation over a support of 5^4 cells) and 20,008 instead of 244 free links per cell, the needed Y is 2^(2^34) to 2^(2^39.6), so Y = 2^(2^41) is enough. At depth three it is borderline (2^(2^40) to 2^(2^46)), at depth four it is not (script, part D). My estimate, not a proof and not a no-go. The "same method" gives two steps, perhaps three, never a sequence.
- Part (b) cannot be read off the enclosure on file. J1 is only known to be >= -24.96, so an upper bound on J2 near -2.07 proves nothing about J2 - J1. One needs either a lower bound J1 > -2.06, or a direct treatment of the difference. The guide splits it as the charged loop of the middle layer plus aliases, and that the principal alias tends to J1 is asserted at L313 and seen numerically at L696, not proved. The first certificate took 168,007 receipts in 4,792 files (`cmtew-block-sign.md` L1012) on a cell 82 times smaller.

Twins in which the aim ("a decrement that repeats") holds and there is no gap or no small Phi:
- neutral spectator: same D_k, product gap as small as one likes (`cmtew-block-sign.md` L405);
- SU(2) with 10 Dirac doublets (physics level, two-loop coefficients recalled): the inverse coupling drops at every weak step for all y above a fixed point near 1.4, and there is no gap (script, part H; the matter window is on file in `library/gap-crux-direction-fable.md` L85);
- theta = pi (physics level, `library/gap-wall-assumptions-opus.md` L168, L212);
- the same SU(2) law in a box with one short side: D_k is fixed within a few blocks (transverse size error 0.2 at 4 blocks, 0.02 at 6, guide L244), so it is the same number in a deconfined box;
- the star block of row 1799: exact drop 5/12 at every depth from y_a = 1/2, and 1/4 for U(1) (`gap-floor-fl3c-astra62.md` L120, L158);
- the mixture weight of row 2241 for the last stage: small wall stiffness and Phi_2 > 1/100 at every side (`cmteg-exit-opus.md` L95), in the scope left by row 2254.

## 3. What a proof would need, and what the aim is equivalent to

For the two-step statement: the expansion of row 2389 on the joint law (looks routine but long), a proof of the alias identity, a strip bound for the charged loop of the middle layer in the action induced by the first block, and a certificate in a cell with 20,008 free links per colour.
For the aim: a class of actions closed under the block, with bounds that do not depend on the depth. Row 1949 calls this "ultraviolet stability in class form" and reads the drop of a long-wave stiffness as something that "can be stated only for actions that already have the bounds (ii)" (`gap-wpar-fable.md` L79-L93, L561-L563, its own label: argued). Its check, row 1954 (`gap-wpar-fable-check-astra62.md` L65-L71), keeps the lemma behind this only for classes with labels: for an intrinsic coefficient such as the stiffness, the drop is a separate statement and does not come free. So the aim needs both: the bounds along the whole orbit, and the drop. The proposal supplies one instance of the drop, at depth two. The part that stopped every attempt is the other one: "Every weak road on file stops at the same place: the return of the class under the interacting (non-Gaussian) parent law." (`gap-wpar-fable.md` L61-L62) With explicit constants that is Balaban's small-field and large-field induction (L529-L531), the same as (E1)-(E3) of row 1859 (`gap-weak-step2-fable.md` L146-L148). I know no shorter named tool for it, and none is on file.

## 4. Earlier attempts and results

- The exact step (second induced law of the seven-path block, bounded or signed): not tried. Last word on file is row 2428 and the guide.
- The same plan one block earlier: row 1770 certified the first-step sign of the straight dyadic block at the same Y, with a much tighter enclosure ([-0.35460, -0.35447] in its unit). Row 1793 (check 1795 HOLDS) then proved that this block has no finite repeat threshold in the same Hessian readout: `gap-floor-fl3-astra62.md` L21, and L128: "The sign and the numerical enclosure of $J$ are unnecessary for the contradiction." The seven-path block was chosen to avoid this, and does so at the quadratic level only (`gap-wpar-astra62.md` L475-L493). The no-go does not apply to it.
- The aim, in stronger forms:
  1. all weak steps at once, on the family the seed uses: `cmtev-skeleton-r1.md` L107 (S13): betaAt(k)/(k log L) -> 11/(3 pi^2), KERNEL; `gap-weakend-inventory-luna.md` L58-L60, L72 (cumulative linear descent). Constants existential.
  2. the interacting Wilson wall stiffness from height beta^(1/30) to about beta^(1/15) with the universal rate: `cmtel-wallrunning.md` L51-L55, check 2317 "No step fails", conditional on row 2212.
  3. all heights up to beta^theta: `ym4d-fresh-attack-astra63/build.md` L6504-L6509, L6540. Author only.
  4. explicit and exact, from y_a = 1/2: rows 1799/1803, star readout, also true for U(1).
  None of the four moved the seed, and each note says so: `cmtel-wallrunning.md` L258, `build.md` L8040, `gap-floor-fl3c-astra62.md` L172, FINISH.md L2385 ("nothing here moves in scale").
- Written judgements on exactly this continuation: the sheet's own first source, `redo-2022-1.md` L341 ("Even a proved sign on this bare block would still require an interacting return before giving an explicit weak endpoint."); `ym4d-cmtex-slab-check/codex-X-report.md` L193 ("Even a negative second drift would give neither the interacting tower nor its time of arrival."), L215 (would not spend machines on "a long sequence of perturbative sign checks without an exit estimate"); `cmtew-block-sign-check-fable.md` L370-L373; FINISH.md L2536.

## 5. Published results

See the log. Nothing published settles the two-step sign. The repeated statement is the coupling hypothesis of Balaban's 1989 theorem, whose proof he announced and had "not been published yet" (`library/t0-approach.md` L156, primary quotation on file). The Lean release has since supplied it with existential constants (item 1 above).

## 6. What a success would give, up to the gap

Success = D_1 <= Y - 0.3447 and D_2 < D_1 at Y = 2^(2^41). Two blocks out of about 2.45 * 2^(2^41) that separate Y from coupling of order one (script, part A). Then still missing, in order:
1. a class closed under the block, with a two-sided drop for every y >= y_a (`gap-band-ledger-opus.md` L189). Without it there is no third step and no arrival time. With it the band would get a first explicit upper end, which the ledger counts as a move (L190), "even huge".
2. from y_a to order one. The ledger wants y_a of order 100 or less for the step count to matter (L190).
3. the crossover. The two open nodes of the seed are W and B, and neither mentions blocking, a stiffness or an explicit coupling (`cmtev-skeleton-r1.md` L94). "No rigorous tool in the inventory covers the band between them." (`gap-wall-assumptions-opus.md` L208)
4. entry to strong coupling. That needs the whole induced action small, not its long-wave coefficient: `codex-X-report.md` L201 "I know no proof of entry"; `transfer.md` L24708. A stiffness-only exit is excluded in the scope of Theorem K.
For the seed itself items 1 and 2 are not needed: exact blocking leaves Phi unchanged (`gap-wpar-astra62.md` L469), and the bound 0 <= Phi <= const at a fixed physical side is on file for all late cutoffs (rows 2299, 2306, FINISH.md L2385, L2392). At Y itself Phi >= 1 for every side up to about 1.2 * 10^6 / sqrt(C_*) (rows 2421, 2424, C_* absolute, not explicit; one-provider proof with one check): the proposed laws live where Phi is not small.
Explicit constants would matter only for a computer-assisted crossing, and no computation starts at 2^(2^41).

What would be worth more on this side: one uniform return estimate, (E1) or (E2) of row 1859, for the seven-path block at every depth. That is what stopped every weak-side attempt (`gap-wpar-fable.md` L61-L62). It would serve the explicit weak end, not the seed.

## 7. Errors in the sheet

1. The check of row 2389 is `library/redo-2022-1-check.md`; there is no `check-redo-2022-1.md` (that is the row's label in FINISH.md L2496).
2. "Proved on file" leaves out "conditional on row 2389" (`cmtew-block-sign.md` L17, L7131).
3. The sheet treats the first decrement as the start of a repeating one. The checker says the opposite: "So the certified $0.3447$ cannot be iterated as a per-step decrement" (`cmtew-block-sign-check-fable.md` L372), because most of it is the scheme constant of the first step.
4. (b) needs more than a sign certificate for the second one-loop coefficient: see section 2, last point before the twins.

## 8. Not read

`cmtew-block-sign.md` L161-L400, L406-L956, L1031-L7130 (method details and the embedded archive); the Lean sources; Balaban's papers; `build.md` and `transfer.md` outside the cited sections (searched by phrase only); the other large run files (searched by phrase only). By instruction not read: `review.md` and the rest of `work/`. No file changed outside this folder. I checked no proof of rows 2425, 2312, 2453 or 1799 line by line; I rely on the checks named above.

## Z. Verdict

NOT A ROUTE TO THE GAP. The two-step statement is probably true and probably provable. It would be the first certified sign for this block that separates SU(2) from U(1). It does not help: it is a readout of asymptotic freedom two blocks from the cutoff; the repeated form is already on file with existential constants, and with the anchor on the same family the record still has only 0 <= Phi <= const; and the estimate that is missing on the weak side is the uniform return of the induced action, which neither (a) nor (b) addresses.
