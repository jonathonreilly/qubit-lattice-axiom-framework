> Row 2627. Author: Claude Opus 5.6 at max effort, stopped by the safeguard at 2026-12-24T06:59:22Z (false alarm). UNFINISHED and NOT CHECKED by another model. No proof of the mass gap. The files it names under work/, notes/ or agents/ are not copied here.

# Rejected-for-loss approaches, re-examined under the weaker length target

Author: Claude Opus 5.6, started 2026-12-24. Working file, updated as I go. No mass gap is proved here.

Labels: PROVED (written here, complete), CHECKED (by a fresh subagent that did not see my reasoning), CITED (external or record, not re-proved),
ARGUED (heuristic), GUIDE (numbers, no proof value), GUESS, OPEN.

## 0. The target as I use it

SU(2), Wilson weight exp(-beta sum_p (1 - Re tr U_p / 2)), Haar probability on links.
p(r; beta) = 2 log Z(r,2r,2r,2r) - log Z(2r,2r,2r,2r).
Wanted (./drafts/weaker-target.md): a fixed sigma < 9 pi^2/22 = 4.0376 such that for arbitrarily large beta_0 every beta in
[beta_0, beta_0 + log beta_0] has an even r with 4 <= r <= exp(sigma beta) and p(r; beta) <= 2^(-12).

Status of that reduction: CITED. It is relative to the November text (taken as given there), to repairs written out in
./drafts/check-2619.md, to one prose input (kernel-Lipschitz dependence of one step), and to trajectories with a suitable schedule.
The displayed form is that checker's own sharpening and has had no second reader. I have read the check and the source; I have not re-proved either.

Reference exponents (length = exp(c beta)):
- true one-loop value 3 pi^2/11 = 2.6917
- allowed: any c < 4.0376 (ratio 3/2)
- with the printed contraction only: c < 3.3646 (ratio 5/4)

## 1. The list

Sources: work/list-C.md (rows 1924-2440), work/list-D.md (rows 2441-2596 and side threads), work/list-E.md (published and posted work), work/list-A.md
(rows 656-1290, unfinished draft, PROVISIONAL). Row numbers and line references are in those files. The exponents were recomputed by me with
work/exponents.py and agree. I opened the sources of S4 and S5 myself; the other entries are as reported by the readers.

Limits on c in length = exp(c beta): **wide** c < 4.0376 (ratio 3/2), **narrow** c < 3.3646 (ratio 5/4), truth 2.6917.
Drop of beta needed per doubling: > 0.1717 (narrow 0.2060), true 0.2575. Per factor 3: > 0.2721 (narrow 0.3265), true 0.4081.

**Main finding, for the rows and papers that were read.** No approach was missing only the constant. Every survivor also lacks at least one unproved inequality
(for most of them at couplings of order one), and none has a method for it.

### 1a. Survive the new test

| | approach | c | unproved step apart from the loss | weakly coupled U(1) | covers glueballs? |
|---|---|---|---|---|---|
| S1 | Speed limit on the energy levels / transport in beta: (VIR_K), Theorem TR, R-2583, G'' <= Gamma^2 G, dPhi/dbeta <= C Phi log(1/Phi). Rows 1924-1931, 1940, 2259, 2583-2586, 2593, 2595 | large-beta mean of K; 2.69 with the volume term, about 2.8 to 3.8 without it (depth-dependent, GUIDE) | the inequality itself, uniform in the box, where the box is only just cold | the climb holds verbatim, so the inequality must fail near the transition; no step on file uses SU(2) | yes, full trace |
| S2 | Vacuum transport (VT) + (CUB), a way into S1. Rows 2595, 2596 | 26 to 32 as printed; 2.9 to 3.7 with slice distance t/4 to t/3 (GUIDE, free-field model) | both bounds | cannot both hold | yes |
| S3 | Buffered transport (BVT). Row 2596 | 3.70 at depth 18, 3.24 at depth 35 (GUIDE) | one trace bound, stronger than S1 | fails | yes |
| S4 | Migdal-Kadanoff step for the full pressure, (MK-Phi)_b. Row 2532; Tomboulis form row 1025 | b = 2: 2.773; b = 3: 3.708 (wide only) | the sign 16 G_bD >= G_2bD | the sign must fail somewhere on the flow | yes (Tomboulis' own version: flux only) |
| S5 | 4D defect bounded by 2D O(4) sheets, (SHEET). Rows 2537, 2538 | pi = 3.142; sheets at coupling s beta: pi s, so s < 1.285 (narrow 1.071) | the inequality; the 2D input is posted but unrefereed | false only for 1.01 < beta < 1.12; at large beta the 2D input is what fails | yes |
| S6 | From the proved ultraviolet anchor to a cold box. Rows 2214, 2262, 2299, 2306 | 2.692 plus up to 1.94 beta extra doublings | any lower bound on the decrease of the defect, even const/beta per doubling | fails there | yes |
| S7 | Zero-free strip of half-width W, free walls. Rows 2142, 2152-2154 | pi/(2W): needs W > 0.389 (narrow 0.467), truth 0.584 | zero-freeness at order-one coupling, at least as strong as a gap | zeros reach the axis at the transition | yes |
| S8 | Statements, not methods: refinement bound (R_t) with t > 2/3; first crossings b_j >= log(j)/4.04 | 2.692/t | everything | must fail | yes |

Freedom in S4 that the record did not use (reader D, recomputed): the two box sides need not have ratio b. The allowed side ratio per step is up to
2.744 for b = 2 (true 1.960) and 3.308 for b = 3 (true 2.220). The Monte Carlo evidence in opus56-attempt.md section 5.2 against b = 2 is against ratio 2 only.

### 1b. Outside the limit

| approach | c |
|---|---|
| Decimation with b = 4, 5 | 4.436, 5.029 |
| Zero-free strip on periodic boxes (W <= 0.292) | >= 5.38 |
| Curvature / Langevin gap, flux split, half-rate and column-sweep designs | about 5.03 to 5.38 (rows 656-1290 part PROVISIONAL) |
| Half-period action correlation (ACT), as printed | 23.8 g, at least 37; repaired it is S1 |
| Heat-bath estimate (Z5) | about 4.6e4 N_2 |
| Face bridge | about 11 |
| Instantons at the lattice scale | 4.93 |
| Unequal couplings, Theorem A; OpenAI 2D O(n); Kanazawa | exp(C beta^2) |
| Ding-Huang-Yang | exp(exp(C beta)) |
| Watt | ratio 22.6 to the one-loop exponent |
| Commutator word, fusion, TILT-COV | about 12, 5.38, at least 8.5 (PROVISIONAL) |

### 1c. Fail for another reason

- Stiffness of slabs, all designs (rows 2044-2318), and the 2D O(4) engine as a template: flux only, and the exit to neutral states is refuted in the profile-wide form.
- Area law from the 2D chiral model, (DF2)/(CD_c), c = 3.48 to 4.04: Wilson loops only; narrow window empty; no step from area law to gap.
- Tomboulis, Mack-Petkova, Durhuus-Froehlich: flux only.
- Thin seams (row 2216, 2237): the needed covariance bound is the gap itself.
- Unequal couplings (run-c): no route to equal couplings.
- Goepfert-Mack, Chatterjee 3D: abelian. Large N: excludes N = 2.
- Liu, Goel, Pei (2D): charged fields only.
- Eriksson, Odusanya, Fontes: retracted or unverified, no stated length. For Fontes only the abstract was read.
- PROVISIONAL (list-A draft): pinned-cell port, tilings, twisted thin torus, one-cutoff carry.

### 1d. Recorded reasons that are now wrong or too strict

- "The exponent must be exact" and its variants (rows 1924, 1927, 1940, 1967, 2033, 2259, 2350, 2482): a factor below 3/2 is enough.
- Tomboulis, "its length is not physical": void for b = 2 and 3. The other objection (flux only) stands.
- Strip half-width 0.584 required: 0.389 is enough.
- (SHEET), price "(A1) with p > 0.669": now supplied from outside.
- Speed limit "to 0.08 percent": now 50 percent (narrow 25).
- The 3/2 threshold itself was already on file (rows 1332, 2043, 2048), but conditional on a comparison of two cutoffs, and older verdicts were not revisited.

### 1e. What was not read

**Coverage gap.** Log rows 1291 to 1923 were NOT re-read for this list. The subagent sent to read them was stopped by a safeguard of the model
("Opus 5.6's safeguards flagged this message", details `[cryptanalysis]`, request ID req_011CiL3FoRz6mCngeWoDuvsk). I did not retry it and did not
do its reading myself. For those rows the only source here is the record's own earlier review, library/stopped-lines-review-c.md (row 2590, part c),
which is marked there as not checked by another model, plus the text of Theorem T (library/gap-shrink-box-fable.md, section 4.4), which I had read before.
Somebody should read these rows again with the new limit in mind.

**Second coverage gap.** Log rows 656 to 1290 were read only in part. The subagent on them was also stopped by a safeguard (details `[cryptanalysis]`,
request ID req_011CiL74U4pKARXUt9DfYAH4) before it finished. I did not restart it and did not do its reading myself. What exists is its unfinished draft,
work/list-A.md: a list of provisional verdicts, of which only the few items marked [v] were opened in the notes themselves. Every line below that rests
on that draft alone is marked PROVISIONAL. These rows should be read again together with rows 1291 to 1923.

## 2. Working notes (ideas, before any attempt; all ARGUED or GUESS unless marked)

Saved early so that nothing is lost. Each item will either be worked out below or marked as failed.

a. **Lossy decimation.** Let R_b be the Migdal-Kadanoff type step and l_eps(f) the first box size at which Phi2[f] <= eps. The record wants the inequality
   Phi2[f](bD) <= Phi2[R_b f](D). For a seed at length exp(sigma beta) much less is enough: l_eps(f) <= lambda_b l_eps(R_b f) ("cold implies cold" at one
   fixed eps) with log lambda_b < 4.0376 Delta_b, Delta_b = (b^2-1)/(3b^2). Values: lambda_2 < 2.744, lambda_3 < 3.308, lambda_4 < 3.53, against the one-loop truth
   exp(2.6917 Delta_b) = 1.96, 2.22, 2.32. A constant factor per step in Phi itself costs only O(log(beta log C)) extra steps at strong coupling and nothing in the exponent.
   Strictly weaker input than the record's. Still unproved. Must fail for U(1).
b. **One coupling instead of all.** If the two-cutoff comparison holds for every beta >= beta_0, then one seed at one sufficiently large beta with
   r <= exp(4.03 beta) is enough. "Sufficiently large" is not explicit in the source.
c. **Better lattice actions widen the budget.** Artifacts of order a^D give the ratio 1 + D/4 (D = 2: 3/2). For a family of actions improved to high enough order
   any bound exp(C beta) would do. The class of actions is then no longer the Wilson action, so the method must work on a class.
d. **Pure phase.** The example that shows 3/2 to be sharp is a splitting of vacua by an operator of dimension 0. Finitely many vacua are allowed by the consumer, and
   the lightest glueball operator has dimension >= 1, so the ratio might rise to 5/3 (4.486). Small gain, heavy proof.
e. **Comparison with a 2D chiral model at a changed coupling.** Budget c pi < 4.0376, so c < 1.285. U(1) forces c >= 1.108. At the first-order bulk transition of
   SU(N >= 5) the full-trace comparison fails for every c, so a proof that does not see the group can give the flux half only.
f. **Log-majorisation (Araki-Lieb-Thirring) for moving bonds in time.** Raises Z, gives no sign for the purity. FAILED (wrong direction at the top of the spectrum).
g. **Instantons at the lattice scale.** Exponent pi^2/2 = 4.93, outside 4.0376, and an instanton gas has no long-range field to screen, so no gap from it. FAILED.
h. **N = 1 super Yang-Mills with a heavy gluino as the regulator.** Would need gap(m) >= C Lambda (Lambda/m)^(5/22 - eps) for large gluino mass m. Needs a proved gap in the
   supersymmetric theory, a construction, and a bound on the gluino-mass term in glueball states. No method. PARKED.

## 3. Attempts

**None was completed, and nothing new is proved in this file.** I had chosen S1, with S2 as a way in, and had read the notes behind it
(record/library/carbon-vacuum-transport.md l.140-350, carbon-free-speed-check.md l.150-360). My response at that point was stopped by a safety classifier.
I did not redo it and did not move on to another candidate. No referee was run, because there is no claim to referee.

## 4. What is weak or unchecked

- **Coverage.** Rows 1291-1923 were not read for this list; rows 656-1290 only in an unfinished draft (section 1e). A survivor could be missing from there.
- **The list is a reading job.** Exponents were recomputed (work/exponents.py). Of the survivors, only S4 and S5 were compared by me with their sources.
  The other entries, including every U(1) entry, are as the readers reported them. No second reader has checked the merged list.
- **GUIDE numbers.** The exponents of S2 and S3, and of S1 without the volume term, come from a free-field model. They are not bounds.
- **The target itself** is CITED (section 0). Its displayed form has had no second reader.
- **Section 2** is unrefereed.

## 5. Next step

1. Have rows 656-1923 read again with the limit 4.0376 in mind, in a new session or with another model.
2. Have one fresh reader check section 1a against the sources.
3. Then try S4 with b = 3, or S1. S4 has an exact identity and one open sign, 16 G_bD >= G_2bD; the side ratio may be as large as 3.308 per step.
   First test for any proof: the sign must fail for U(1) somewhere on the flow.

## Session record (interruptions)

- 2026-12-24: one response of mine was stopped by a safety classifier after I had read drafts/check-2619.md (Question 3) and
  record/ym4d-method-transfer-astra63/transfer.md l.8505-8620. The withheld part is not in this file and I did not redo it.
- Working notes after item h of section 2 were never saved. The stopped response was the point where I would have saved them, so I leave them out.
- 2026-12-24: a second response of mine was stopped by a safety classifier after I had read the vacuum-transport notes (section 3). Not redone.
- Outside the project folder: reader D left /tmp/_unused (3 KB, a list of note names), and reader E's web tool saved some PDFs in its own results folder. Not removed.
