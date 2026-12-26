# Phase Q report (Claude Opus synthesizer)

## 0. Provenance

- **Author.** Claude Opus 5.5, Anthropic synthesizer of Phase Q, 2026-12-07. One author. No other model checked this report.
- **Read in full:**
  - FINISH rows 2330-2335 (row text and RESULT lines);
  - the notes of rows 2330 (`library/cmtep-crux-carbon.md`), 2331 (`cmtep-boundary-influence.md`), 2332 (`cmtep-pinned-clusters.md`), 2333 (`cmtep-check-pinned-clusters.md`), 2334 (`cmtep-check-crux-carbon.md`) and 2335 (`cmtep-periodic-return-tail.md`);
  - my Phase P report, index and two briefs;
  - the codex-P report, its index with the updates after rows 2330, 2332 and 2333, and its briefs crux, pinned-clusters, periodic-return-tail and neutral-seed;
  - `process-appendix.txt`, `committee.log` and `dispatch-queue.md`;
  - FINISH rules 12 and 13 and the yardstick.
- **Read for context** (RESULT lines or named sections):
  - rows 2189-2197 (weak lanes and effective-action KP; row 2195 sections 0, 1 and 6-9);
  - rows 1006-1012 (2D O(N) proofs);
  - rows 1421-1428 (RG-build gate);
  - the row 2194 region table.
- **Not read:** the codex-Q report and briefs (blind by instruction); the carbon2 committee exercise, which started after Phase P.
- **Labels.** CHECKED means checked by the named row, run by a model of another provider. PROVED (unchecked) means one author's written proof. ARGUED and GUESS are mine unless a row is named.

## 1. Result in short

1. Phase P ran six rows. No endpoint moved. The strong endpoint is still 0.816009490 (bare). The weak endpoint is still existential (y_F > 2^2800).
2. Phase P settled the shape of the problem more sharply than any earlier phase.
   - On the SA aligned family, a cross-provider check (row 2334) confirms that every part of the four-shape excited trace is paid except one: the **low block**.
   - The low block is the weight of the finitely many transfer levels with rescaled energy at most E_c.
   - Their number is bounded uniformly in the cutoff, but the bound is not explicit.
   - The seed needs this weight below 3/16384 on each shape.
   - The check says "even a single unseen slow state can exhaust it."
3. The other Phase P objects reduce to the same block:
   - (BI) and (BI-chi) (row 2331) are identities. They move no estimate.
   - H1 on G_ret is free (row 2332, CHECKED by 2333). It holds for any reversible positive transfer. So V_G reduces to H4.
   - H4 is a trace bound in disguise. In one direction, it implies theta(2k) <= 6.5e-5 (2333, CHECKED). In the other, a half-time trace bound theta(k) <= 1/16875521 implies it (row 2335, unchecked). In the two-state control, H4 needs u <= about 1/514, where the target needs u <= 1/64 (§2.4).
   - Carbon's (3.7) is the low block itself (2334, CHECKED).
4. Consensus (§3): the collective low-energy weight at physical size is the whole remaining difficulty. Reformulations at the bare, conditional, pinned or cylinder level cannot see it. I see no runnable probe on the current models that passes the worth-doing test.
5. Next probe (§7): one. It is the crux, rewritten around the low block, for a top model that has not yet run a crux. It is held until such a model is available. I write no brief for a current model.

## 2. What rows 2330-2335 settle

### 2.1 Row 2330 (Carbon crux) and its check, row 2334 (Codex xhigh)

Family: SA aligned (a = L^-k, beta_k = betaAt, D = r L^k, r = 2^s r_0). All momenta, the eight electric sectors and all multiplicities are kept.

HOLDS (CHECKED by 2334):
- **Dyadic series.** The bound sum_q Phi_q / r_q^4 <= S_0 holds for each k and is uniformly bounded in k.
- **Short time.** sum_(i>0) exp(-alpha E_i) <= exp(Sigma_j) - 1, with Sigma_j = 2^(j-3) S_0 r_0 r^3.
- **Full high-energy charge.** Above E_c = (Sigma_j + 14 log 2)/(1 - alpha), the whole trace is at most 2^-14 on each shape.
- **Finite low rank.** Fewer than 26 exp(4 Sigma_j / 3) levels lie in (0, E_c], uniformly in the cutoff. S_0 is finite but not explicit, so this bound is not explicit.
- **Bare graph.** The graph Hilbert-Schmidt charge is G_j = o(D^-m), and 0 <= L_low - R_j <= G_j. So the graph sees almost nothing of the low block.
- **Budget.** Both charges leave 649/102400 for the low block. On a further common tail, 1673/204800 remains, and L_j^low <= 3/16384 on each shape suffices.

HOLDS WITH NARROWER SCOPE:
- momentum and torsion (large-order gap, elongated-time decay);
- the Gaussian comparators;
- the continuum implication. It covers only the selected volume-first scalar hierarchy, not a Wilson-loop field space.

FAILS (CHECKED by 2334):
- the quantifier upgrade;
- the aligned order-two count (it is 7 on every shape, not 2^j - 1);
- the elongated-window equivalence;
- the twelve-photon residual placement. Additive Maxwell falsifies it directly: on (2D)^3, twelve one-quantum slots have E < pi < E_c, so they add 12 e^-E to the low trace;
- the T4 coexistence deduction.

First unproved step, in the checker's words: "a sufficiently small collective low-energy complement on one fixed side at the same infinitely many cutoffs." This is the crux, now with every other part of the trace paid.

### 2.2 Row 2331 (boundary influence, Fable, my Phase P brief; unchecked)

- (BI) is not proved.
- PROVED (unchecked):
  - exp(2 A_j) = 1 + Cov(rho_0, rho_1);
  - the form (BI-chi): chi^2 <= 1/1000 gives Phi_2 <= 15/2000;
  - the integrated score equals the log cross ratio;
  - a straight-edge formula;
  - a total-variation lower bound.
- ARGUED: the tilted law crosses a 3D O(4) frame-ordering transition near s = 0.47/beta.
- GUIDE: about 2e-5 to 4.4e-5 at r sqrt(sigma) = 10.
- K3 for the connected-cluster expansion of the collar log-kernel: it needs the crossover entry of rows 2194/2197 at this r.
- The lead applied my Phase P rule. The collar line and the complete-cut line are closed for the current models.

### 2.3 Row 2332 (pinned clusters, Opus) and its check, row 2333 (Codex xhigh)

- H1 on G_ret HOLDS (CHECKED). The proof is a feature-space Cauchy-Schwarz bound. It uses only a symmetric positive transfer, an even k and a positive ground state. It is not Wilson-specific.
- H3 => H2 HOLDS.
- H4 alone gives theta(2k) <= 281609/4345181175 < 1/4096 on G_ret. H4 also gives H3 and H2 (the checker's proof).
- F5 FAILS. The claim was that H1, H3 and a period-k tail bound force theta(k) <= 0.008. A 17-state positive-root example passes H1-H4 with theta(k) = 1/64.
- The maximality claim for G_ret FAILS as worded.
- The KP exclusion at beta >= 5/2 HOLDS.
- The absolute-majorant obstruction on high-mass sets is PROVED. Its identification with the signed log FAILS.
- Row 2332 also notes that r = 8 in October units has no calibration against the string tension.

### 2.4 Row 2335 (periodic return tail, Fable; unchecked)

- H4 is neither proved nor refuted. No Wilson bound was found in either direction, on any shape or cutoff.
- PROVED (unchecked):
  - the cylinder test: Q_m increases to 1 + R_k, including threshold pins;
  - the identity Q_m = (1+R_k)(1+R_((2m-1)k))/(1+R_mk)^2;
  - a two-term upper decomposition. Route U2 needs theta(2k) <= 7.39e-9.
- PROVED (unchecked), a necessary condition: under H4, each temporally twisted partition ratio obeys z_v > 1 - 1/1928.
- Sufficient: theta(k) <= 1/16875521. This is a half-time trace bound.
- First unpaid inequality: the full allowance 1/32768. Nothing is paid.

My two-state control (ARGUED, elementary):
- Take a symmetric two-state lag-k kernel with eigenvalues 1 and u, and equal pin weights.
- Then R_k = u on both pins, so H4 holds if and only if u <= 1/515.
- The target theta(2k) = u^2 <= 1/4096 holds if and only if u <= 1/64.
- So in this control H4 is strictly stronger than the target.
- Row 2333's sharp two-state endpoint u* = 1/(257 + 2 sqrt 16512), about 1/514, agrees.

### 2.5 What this settles

1. **On SA, the seed is the low block.**
   - E(r) follows if L_j^low <= 3/16384 on each of the four shapes, at one side r, on infinitely many common cutoffs (2334, CHECKED arithmetic and charges).
   - The block has a cutoff-uniform rank bound. So at each cutoff it is a finite-dimensional problem, with a dimension bound that does not depend on the cutoff.
   - The open question is the energies of those levels, not their number.
2. **Projections onto bare readings cannot pay the low block** (2334, CHECKED: the graph removes o(D^-m) of it). Rows 2309 and 2327 found the same; they are unchecked.
3. **V_G is H4, and H4 is not weaker than the target** (2333 CHECKED; §2.4). Rule 13(d) gives no progress for that reduction.
4. **(BI), (BI-chi), the cylinder identity and the twist condition are reformulations or diagnostics.** They are useful vocabulary. None is a Wilson estimate.
5. **Every bare-scale expansion tried fails on the running tail:**
   - KP above beta 5/2 (2333 CHECKED);
   - the absolute cube-chain majorant (2333 PROVED);
   - the collar cluster expansion (2331, K3).
   The expansions that converge need the crossover entry of rows 2194/2197.

## 3. Consensus

**Q-C1. One object.**
- Since Phase M, about nine runs by three providers (Codex, Claude, Carbon), on seven formulations, stop at the same place: the collective low-energy weight at physical separation.
- The formulations are the local stress (2322), the pinned push (2324), the collar (2327, 2331), the complete cuts (2328), V_G/H1-H4 (2332, 2335) and the SA low block (2330).
- The P-C4 pattern of my Phase P report now holds across providers. Its sharpest form is the checked SA low block of §2.5 (1).

**Q-C2. The obstruction is dynamical.**
- Any estimate that reads only bare-visible, conditional, normalized or local data cannot see a slow neutral state at zero momentum.
- The spectator controls show this: row 2214 §4, row 2309, row 2319 §3.1, and the 2334 control with fold log[(1+x)^2/(1+x^2)] -> log 2.
- A bound on the low block must use a property of the Wilson weight that a spectator lacks.

**Q-C3. No known source of upper bounds reaches order-one coupling in 4D at a fixed physical size.**
- This rests on the census of row 2325 (CHECKED). C1 fails because other sources exist, but none is shown to reach the band.
- It also rests on the Phase P failures of §2.5 (5).

**Q-C4. Both Phase P indexes agree on the closures.**
- No further runs on the collar, (C), V_G or H4 on the current models without a Wilson estimate at physical distance.
- Row 2335 ended with diagnostics only. So the codex-P rule (a follow-up only for "a Wilson bound with a quantified remainder") did not fire.

**Q-C5. Carbon has used its crux run** (row 2330). Do not re-run a crux text on Carbon.

**Q-C6. The effective-action route meets the same block at the crossover.**
- Row 2197 (which checked 2194) puts the single-cell term at about 1e-137 at 7/10.
- Row 2195 (unchecked) proves a narrow Wilson-dominated class at 4/5, with eps = 3e-4 and kappa = 11/2.
- Row 2195 also finds that no source on file hands over an action of the form "plaquette term at |beta| <= 0.82 plus small local K_X". Balaban's small-field action is a background-field Wilson action at weak coupling.
- So the strong landing pad and the weak handover are in different formats. Closing that gap is the crossover itself.

## 4. Disagreement that remains

**D1. The (3.7) brief.**
- The codex-P index names (3.7), "the low-energy complement in Carbon's budget", as the next physical target after row 2334.
- I agree that it is the target. I disagree that it is a new probe. Row 2334 checked that (3.7) equals L_low up to o(D^-m). That is the crux.
- My position: fold it into the crux text (done in `brief-crux.txt`). If codex-Q writes a (3.7) brief, treat it as a crux text: one crux text per model, on a model that has not run a crux.

**D2. The status of V_G and H4.**
- The codex-P line treats H4 as "the one Wilson estimate" left on V_G.
- I read H4 as sandwiched between two trace bounds, and strictly stronger than the target in the two-state control (§2.4).
- My proposal for the lead's label: the reduction V_G => H4 is no progress under 13(d), and the V_G line closes for the current models. Use K4 if the team uses that kind for a reduction to an equivalent or stronger input.
- H1 on G_ret stays as a checked lemma. It is not Wilson-specific.

**D3. The role of the current models.**
- In Phases M, N and O, one synthesizer recommended no proof probes on the current models. The bake-off dispatched the other synthesizer's briefs anyway. Phase P then ran six rows and moved no endpoint.
- I recommend that a named-inequality brief for a current model pass three tests before dispatch:
  - (G1) It names the property of the Wilson weight that pays the low block and that the spectators of Q-C2, Maxwell, weak U(1) and the coexistence twins lack.
  - (G2) Its inequality is not sandwiched between two trace bounds (as H4 is), and it is not the low block in new coordinates.
  - (G3) It does not fix r = 8 on October unless that size is calibrated (rows 2332, 2335). E(r) is needed at one fixed r, and any r will do.
- A brief that fails a test should run only as a crux text on a model that has not run a crux.
- I expect codex-Q may disagree. The owner's bake-off rule decides.

**D4. The neutral seed N(r).**
- In Phase P I had no objection to one run if the owner adopts N(r).
- After 2334 I see N(r) as the low block at a larger size (u = n/512) with a looser budget (1/2). So a run of the neutral-seed brief is a crux run.
- If it is adopted, run it on a model that has not run a crux, and count it as that model's crux run.
- The codex-P index leaves it to the owner. That is unchanged.

## 5. Line accounting (labels for the lead)

| Line | State after Phase P | Proposed label |
|---|---|---|
| Collar (BI) | (BI) open; identities PROVED (2327, 2331; unchecked); cluster expansion needs crossover entry | Closed for current models (P-opus rule applied). K3 for the cluster-expansion style. |
| Complete cuts (C), V_G | H1 on G_ret CHECKED (2333); H4 open; F5 fails | Closed for current models; V_G => H4 is no progress under 13(d) (D2). |
| H4 (periodic return tail) | No Wilson bound; diagnostics only (2335) | No follow-up (codex-P rule). Same closure as V_G. |
| SA low block (2330/2334) | High tail, finite rank and graph charge CHECKED; L_low open | Not a line: the best current form of the crux. |
| Carbon side claims | Quantifier upgrade, order-two count, window equivalence, twelve-photon placement, T4 deduction FAIL (2334) | K2 for each claim. None bears on E(r). Must-avoid items in the crux brief. |
| F5 (2332) | FAILS (2333, 17-state example) | K2 for the inference. Must-avoid item. |
| October anchor, local stress | Repair-eligible since Phase O | Recommend no repair (OD7). |

## 6. The shape of the problem (charter questions)

**True shape.**
- For SU(2), the record reduces the Clay target, through checked consumers, to one finite-volume estimate at one physical side r: E(r) (Phi_2 <= 1/100), or N(r) on October.
- On SA, after row 2334, E(r) is equivalent, up to checked charges, to a statement about a finite-dimensional block. The block is the transfer levels with rescaled energy at most E_c, on four boxes of physical side r and 2r.
- The block has a cutoff-uniform but non-explicit rank. Its total weight, the sum of exp(-E_i), must be below 3/16384 per shape.
- That is a finite-volume mass gap at one physical size, with the multiplicities counted and an explicit margin.

GUIDE (my arithmetic, not a proof):
- For free Maxwell, the twelve lowest transverse slots on (2D)^3 have E near pi. They give about 12 e^-pi = 0.52, about 2800 times the budget.
- If the Wilson theory has a similar number of low levels, each must sit at E >= log(12 x 16384/3), about 11.1. That is a lift by a factor of about 3.5 over the free value.
- With E = D sqrt(p^2 + m^2) and p = pi/D, this means m r >= about 10.6.
- With a 0++ mass near 4 sqrt(sigma), this gives r sqrt(sigma) >= about 2.7. This agrees with the older GUIDE of 2.9-3.2 (rows 2283, 2286, 2302).

**Essential difficulty.**
- The difficulty is a lower bound on the energies of the low block at order-one effective coupling.
- Expansions converge only at the two ends:
  - the strong end, at bare beta <= 0.816, or in the effective-action classes of 2194/2195;
  - the weak end, where Balaban's background-field analysis runs.
- No known method bounds an excited trace from above in between (Q-C3).
- Every reformulation tried moves the block without shrinking it (Q-C1).
- No non-dynamical reading can see the block (Q-C2).

**Routes I would keep open** (none is prescribed in the brief):
- **A new source of upper bounds** that uses a quantitative SU(2) fact at intermediate coupling (test T6). This is the "build the missing tool" case.
- **A matched crossover:** a weak-side handover in a format that a strong-side expansion accepts. Both ends are now quantified (2194, 2195, 2197; 2189-2193). The open part is the format gap of Q-C6 and the coupling range in between.
- **Twist free energies as the order parameter.** Three record objects meet here:
  - the annulus twist cost of the 2D O(N) proofs (row 1007);
  - the elementary twist cost (13) of row 1161, which links N(r) to E(r);
  - the temporal twist ratios z_v of row 2335.
  I do not know a 4D method that bounds them at intermediate coupling. The record's reading of Tomboulis (rows 797, 799) covers the main attempt.

**Early signs that a route is wrong:**
- it passes free Maxwell, weak U(1), weak 5D SU(2), a coexistence twin or a spectator (T2-T5, T7);
- its key inequality implies, and is implied by, a trace bound (as H4 is);
- it needs the crossover entry at the scale where it runs;
- its constants degrade like exp(c beta N^3), or its contraction ratio tends to one on the running tail;
- it reads only bare or conditional data;
- it works only at a fixed small beta.

**What not to spend effort on:**
- new coordinates for the low block (collar, cross ratios, H1-H4, BI-chi, cylinder tests, (3.7) as a separate target);
- bare-beta increments (owner-set);
- linear KP above beta 5/2, and absolute cube-chain majorants on high-mass sets;
- runs at r = 8 on October before calibration;
- computer-assisted RG sizing and the RG-build gates already rejected (rows 1326, 1418, 1421-1425);
- new literature inventories on topics the record covers (Tomboulis 797/799; 2D O(N) 1006-1012; source census 2325).

## 7. Next probes and decision rules

| Order | Brief | Provider | When |
|---|---|---|---|
| 1 | `brief-crux.txt` | Either: a top model that has not authored a crux run | Held until such a model is available |

No other brief. Reasons:
- Every runnable named inequality I considered fails G1 or G2 of D3.
- An effective-action brief (smaller kappa at small heads, or a check of row 2195) moves nothing on the critical path until a weak-side handover in that format exists (Q-C6). Row 2195 itself names that handover as its first unproved step for the real target.
- A check of row 2331 or 2335 is not needed: nothing builds on them (rule 12 (b)).

**Eligibility for brief 1** (my reading of the record; the lead decides):
- Not Carbon (row 2330).
- Codex gpt-6.2-astra and Claude Fable 5.2 have run the crux (rows 2243-2298).
- Claude Opus 5.5 has not authored a crux run. It is a current model and the main checker, so I do not recommend it for this text (OD3).
- Grok 4.7 has run only literature rows (742, 770, 1844). It is eligible if the lead judges it a top model and it can read the local record.
- Any newly released top model of any provider: run it at once (rule 13).

`brief-crux.txt` replaces `../P-opus/brief-crux.txt` and all older crux texts. It adds:
- the SA low block with its checked charges and budget (2330, 2334);
- H1 on G_ret and the H4 relations (2332, 2333, 2335);
- BI-chi (2331) and the twist necessary condition (2335), as unchecked reformulations;
- row 2195's classes and its format finding;
- new must-avoid items: linear KP above 5/2, the absolute cube-chain majorant, bare-visible-only estimates of the low block, the F5 inference, and Carbon's failed side claims;
- an explicit free-Maxwell low-trace test in T5;
- r left free (no fixed r = 8).

If codex-Q writes its own crux text, the lead picks one text per model. I accept the codex-Q text for a model if it carries the 2334 charges and the 2333 checked scopes. Never run two crux texts on one model.

**Decision rules for brief 1:**
- **A proof** of E(r), N(r) or another sufficient estimate with its consumer: a targeted check by another provider at once, naming the load-bearing steps. Nothing builds on it before the check passes.
- **A cutoff-uniform Wilson lemma on part of the low block** (zero momentum, flux sectors, or a band of energies), with an explicit remaining budget and a named Wilson property that passes G1: a check by another provider. Then the next synthesis briefs its iteration with the falsifiers kept.
- **A new source of upper bounds** at order-one coupling: first a check that it fails on free Maxwell, weak U(1) and a spectator, then a check of its Wilson step.
- **A counterexample to E(r) or N(r)** on a family (K1): rule 12 (g). A targeted check starts at once. It does not steer before the check passes.
- **The low block restated**, or a K3 for one style: record it. Keep the text for the next new top model. No follow-up on the current models.

## 8. Owner decisions

- **OD1/OD2, N(r) and the neutral-seed brief.** Unchanged in substance, changed in form (D4). If N(r) is adopted, a run of codex-P `brief-neutral-seed.txt` is a crux run. Run it on a model that has not run a crux, and rank it after brief 1 for that model's slot (one crux text per model).
- **OD3, crux rounds on the current models.** Recommend no. Phase P adds six rows of evidence.
- **OD5, effective-action entry.** New fact from row 2195 (unchecked): the strong-side classes exist at 7/10 and, narrowly, at 4/5, but no weak-side source hands over an action in their format. Recommend: record both classes on the yardstick with their check status. Brief a check of 2195 only when a weak-side handover targets that class.
- **OD7, eligible repairs.** In my reading, row 2331 served the (C) repair; the codex-P index leaves it to the owner. Recommend no further repairs on collar, (C), V_G, H4, the October anchor or local stress.
- **OD8 (new), October r = 8.** Rows 2332 and 2335 note that r = 8 has no calibration. If r = 8 is below the physical size where E(r) holds, every October run at r = 8 chases a false target. Recommend that briefs leave r free, as E(r) allows. A calibration study is a GUIDE only and needs no proof run.
- **Weak side.** Hold at the checked polynomial step (OD4 of Phase P). Rows 2189-2193 moved no endpoint.

## 9. Not checked, and limits

- This report is one synthesizer's reading. No other model checked it.
- My two-state control (§2.4) and the GUIDE arithmetic of §6 are mine and unchecked.
- For row 2330's charges, I relied on row 2334's checked statements. I did not re-derive them.
- Rows 2331, 2332 (beyond what 2333 checked), 2335 and 2195 are unchecked. I cite them with that label.
- My statement that Claude Opus 5.5 and Grok 4.7 have not authored crux runs comes from searches of the row text, not from a full audit of every row.
