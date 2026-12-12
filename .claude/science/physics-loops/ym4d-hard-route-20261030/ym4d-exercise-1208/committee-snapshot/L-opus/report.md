# Phase L report (Claude Opus synthesizer)

## 0. Provenance
- **Record read:** clone `e3ee99450` (2026-12-06 15:26 -0500). LANE = `~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`.
- **Rows read in full (ledger text):** FINISH rows 2281 and 2296-2308; rules 12 and 13; the yardstick line.
- **Notes read in full:** 2298 (`cmtek-crossover-openai.md`), 2297 (`cmtej-checkneutralprop-astra62.md`), 2302 (`cmtek-scaleguide-luna.md`).
- **Notes read in part:**
  - 2299 (§§2.1-2.2, 4-8) and 2306 (C4, C6-C8, scope).
  - 2300 (§§0, 5-7) and 2307 (C4, scope).
  - 2301 (opening, the "Wilson implication" and "missing Wilson estimate" sections, verification).
  - 2303 (§§1, 5, RESULT) and 2305 (verdict, §§6-8).
  - `cmte-slabkernel-astra62.md` (7).
- **Read by row text only:** 2304, 2308.
- **Older rows, RESULT line only:** 1009-1012, 2072, 2076, 2189-2194, 2197, 2240, 2241, 2246, 2247, 2252, 2254, 2263, 2268, 2275, 2294, and the Tomboulis rows 778-799.
- **Committee files:**
  - My Phase K report, index and briefs.
  - codex-K `report.md`, `index.md` and `brief-neutral-seed.txt`.
  - Carbon B and C (searched, not reread in full), and `committee.log`.
  - I did not read codex-L, which runs at the same time.
- **Authors and checks this wave:**
  - Codex gpt-6.2-astra max wrote 2297 (check of 2281), 2298, 2301, 2303, 2306 (check of 2299) and 2307 (check of 2300).
  - Claude Opus 5.5 wrote 2300, 2304 (check of 2296), 2305 and 2308 (check of 2303).
  - Claude Fable 5.2 wrote 2299. Codex gpt-6-luna wrote 2302.
- **Not checked by any other model:** 2298, 2301, 2302, 2305. The checks 2297, 2304, 2306, 2307 and 2308 are not themselves checked.
- **This synthesis is one reader.** I re-derived no proof. Each claim keeps its author's label unless I say otherwise.

## 1. Result in short
- **No endpoint moved.**
  - Strong: 0.816009490 (bare Wilson).
  - Weak: existential, y_F > 2^2800.
  - No lemma inside the band at physical size.
- **The neutral seed holds as a consumer (2281, checked by 2297 with correction).**
  - For Wilson SU(2) it is no easier than the full seed.
  - N(r) with the open condition (13) gives the full entrance at the same side r.
  - The full entrance at r gives N(2^15 r) (2297).
- **The UV anchor and the slow-level count are proved and checked across providers (2299/2306, 2300/2307).**
  - They hold only at a unit mesh whose inverse coupling is at least 2^1600.
  - They restate the weak endpoint. They do not shorten the band.
  - The count carries no gap information (2300 §6; 2307).
- **The one repair round of the crux failed (2298).**
  - It found no lemma on the collective term.
  - It proved a K3 for width-projected potential moving: that projection stays weak through the physical scale.
  - It proved an exact fact on a growing ultraviolet box: all eight flux sectors have equal weight, and the centre-even weight is beta^{3/2}.
  - Under rule 13 (g) the direct one-box and scale-flow entrance lines end. 2298 is unchecked.
- **The only new checked lemma is on the weak-side carry.**
  - It is a sub-Gaussian wall tail on the height-two slab, for every beta >= 1 (2303, checked by 2308).
  - This line has no known exit to the gap (Theorem K, checked; row 2252).
- **Field side.**
  - Growth on the diagonal-flat (Osterwalder-Schrader) test domain holds for the mixed pair (2296, checked by 2304).
  - The contact inequality (7) is needed only beyond that domain.
- **My proposal.**
  - A check of 2298.
  - One weak-side carry step, framed as a carry only.
  - The crux kept on file for each new top model.
  - No more one-box or single-scale probes on the current models.
  - Section 7 and `index.md` give the order.

## 2. What the results settle

### 2.1 The neutral seed: row 2297 (Codex check of 2281)
- **HOLDS WITH CORRECTION.** No K2 remains.
  - Proposition 5.1 holds: the full criterion at r/2^15 gives N(r).
  - Theorem 7.1 holds: N(r) gives N1-N3 on every target torus P >= r, with gap >= 2 log 52 / r.
- **Repaired:** the secondary propagation proof of 2281 §6.2 lacked the entrance from one short thermal sum to a small Pfaffian pressure. 2297 supplies it: Phi_{w,2}(n) <= 240 S_w(n/2; n^3).
- **Failed as written:** the categorical reading "the neutral trace does not contract" (counterexample at beta = 0). The structural obstruction (coefficients 1/4 in crossed frames) stands.
- **T4 repaired:** strict separation holds at finite large Z_2 coupling, by a fixed-box continuity argument.
- **T3 for row 1953:** holds, given the class extension of S12.
- **Strength (PROVED in 2297):**
  - Given N(r), branch I of S12 is equivalent to a sublinear elementary twist cost (13).
  - With (13), N(r) gives Phi_2(r) < 240/2^19 < 1/100, which is the full entrance at side r.
  - Conversely, the full entrance at r gives N(2^15 r).
  - **So for Wilson SU(2), N and the full seed differ only by a fixed side factor and the open condition (13). N saves no difficulty.** This confirms 2281 §8 and my Phase K K-C2.
- **First unproved physical step (2297):** N(r) at one fixed physical side on the October family, with arbitrarily fine good meshes at cofinally many periods.

### 2.2 The ultraviolet anchor and the count: rows 2299, 2306, 2300, 2307
- **2299 (Fable), checked by 2306 (Codex): the anchor HOLDS.**
  - It holds on one common existential choice of SA continuum data, at every late cutoff: 0 <= Phi_2(n L^K; beta_K) <= S_0 n^4 for L | n, n >= n_*.
  - S_0 and n_* are finite and not explicit.
  - The proof assembles three compiled theorems of the Sussman-Alpoge release. It adds no new estimate.
  - Correction (2306): the U(1) failure is not at step 5 as 2299 says. The abelian test fails earlier, because it has no RunTable with linear descent.
  - Correction (2306): 2299's nine-coordinate one-loop ledger is wrong; there are twelve constant coordinates. The coefficient 45/2 still holds.
  - **Scope (2306, CHECKED):** the anchor's unit mesh has inverse coupling x_K >= 2^1600. The side is a cold, deep-ultraviolet box, and 2306 gives no estimate of r_0 in confinement units.
  - By the one-loop guide of 2299 (limit 1), the scale where the coupling is of order one is larger than r_0 by about exp((3 pi^2/11) x_K).
- **2300 (Opus), checked by 2307 (Codex): Theorem A HOLDS.**
  - sum_j 2^{3-j} log(1 + theta_{B_j}(D)) <= Phi_2(D). So a bounded raw defect bounds the slow-level count on the cube, over all flux sectors and all multiplicities.
  - 2307 proved the cube count again by a different method (local reflection).
  - Lemma 1 (truncation) holds.
  - Corrections (2307): the composition with the anchor holds for 2299's constructed data; as a claim for prescribed SA data it is weaker.
  - Corrections (2307): the raw path generators have Gram degeneracies, and the inference "u_1 -> 1 implies u_1^D -> 1" fails.
  - **So form (11) of row 2282 now stands on 2299's data, checked across providers.**
- **What the count does not give (2300 §6, PROVED; 2307 scope):**
  - One level may approach the vacuum (spectrum B).
  - The free Maxwell field and free massive fields also have bounded counts and bounded Phi_2 at fixed coupling.
  - The next step, first-level suppression on all four shapes, is the gap at physical size.
- **My reading (ARGUED):** this pair closes the step that my Phase K report called "the first new step short of the entrance". The step is true, but only where the weak construction already lives. It is the weak endpoint in a pressure form.

### 2.3 The crux repair round: row 2298 (Codex, unchecked)
- **No seed and no lemma on the collective term.**
- **PROVED, K3 for one scale-flow style:**
  - The style is one-character potential moving with a Wilson or heat-kernel width reset.
  - Each step of factor b loses inverse width at most d_{b^2} + O(1/B), with d_{b^2}/log b <= kappa = 1/(4 log 2) < g_1 = 11/(3 pi^2) ((1), (3)).
  - So the projected trajectory stays weak through the SA physical scale, and its terminal defect diverges ((13)).
  - Scope, in 2298's own words: only this projection; keeping all characters or several running couplings is outside it. "No general obstruction to a Wilson crossover follows."
- **PROVED, an exact Wilson fact on a growing ultraviolet box** n_beta = 512 ceil[(log(2 + beta))^{1/8}]:
  - The eight electric sectors at zero spatial momentum have equal weight within beta^{-3/2+o(1)} ((4)).
  - The centre-even zero-momentum excited weight is beta^{3/2+o(1)} in vacuum units ((10)).
  - Phi_2(n; beta) = 15 A_beta + O(n^4) ((11)).
  - The physical size of these boxes tends to zero.
  - This prices, on the exact measure, the ultraviolet zero-mode and flux weight that any scale-moving proof must remove.
- **First unproved step: (14).**
  - It is a one-wall stiffness decrement at the calibrated coupling: H_beta(p) - H_beta(q) >= ((g_1 + kappa)/2) log(q/p), with p = floor(beta^{1/30}) and q = ceil(e^{sqrt beta}).
  - It is a weak-side statement. 2298 says plainly that (14) alone gives neither seed.
- **Tests:**
  - T2 (compact U(1)) and T5 (Maxwell) fail, as required.
  - T7 (the spectator) leaves (4) and (14) unchanged. So matching a wall or a flux is not a sufficient crossing proof (K3 for that style).
- **Consequence under the rules:**
  - My Phase K decision rule fires: if the repair returns no lemma on the collective term, close the direct one-box and scale-flow entrance lines (K4 after the repair), keep the brief for new top models, and brief no more single-scale crux probes.
  - Rule 13 (g) allows the close, because the repair round failed.
  - Rule 12 (g) requires a cross-provider check before 2298's K3 steers any brief. Probe 1 is that check.

### 2.4 Aspect shortening: row 2301 (Codex, unchecked)
- **PROVED:** four ordinary-aspect neutral bounds and the exact crossed equations leave the aligned twisted sum underdetermined.
  - A common-transfer witness on the comparison grid shows this.
  - The witness is excluded off the grid, so it is not a Wilson countermodel.
- **PROVED:** for homogeneous Wilson, the missing sum is one expectation in one positive measure ((9)). It is paid only at beta D^2 <= 1/200000, and the October couplings leave that window.
- **First unproved step:** (8), a signed electric-magnetic imbalance bound at one fixed physical side. That is the flux ledger at the seed scale.
- **My reading (ARGUED):** this is one more instance of Phase K's K-C3. The comparison works only far inside the strong region, and its open step is the collective term at physical size.

### 2.5 The weak-side carry: rows 2303 and 2308
- **2303 (Codex), checked by 2308 (Opus): HOLDS, no correction.**
  - On the height-two Wilson slab, for every n >= 3, beta >= 1 and 0 <= eta <= pi: P{d(w_x, w_o) > eta} <= 8 exp[-beta eta^2/(64 pi^2)].
  - At n = ceil(e^{sqrt beta}) the global wall-chart complement has probability o(beta^-2/V).
  - This pays the term that row 2294 named.
- **Scope (2308):** height two only. The height-128 chart stays open.
- **First unproved step downstream:** the background-adapted soft-current covariance at height two. After it come the height-128 comparison and the growing-height flow (2294 §8).
- **Convergence.** Two providers, from different briefs, now name the same object: the response of one wall at the calibrated coupling, over widths up to e^{sqrt beta}.
  - Row 2294 (Opus) reduced the two-height subtraction to a soft-current variance.
  - Row 2303 (Codex) paid its tail at height two.
  - Row 2298 (Codex) wrote the long-range form (14).
  - Carbon's "moving-frame stiffness" track is the same line.
- **What it cannot do alone (CHECKED earlier):**
  - Theorem K (row 2241, Opus; checked by 2254, Codex): a coexistence twin that fails the seed at every side meets a stiffness bound over every coupling profile.
  - Row 2252 tried the homogeneous-only exit. It ended at an equivalent of the neutral gap on four physical boxes.
  - Rows 2072 and 2240 also ended without an exit.
  - So the carry has no proved exit.

### 2.6 Field side: rows 2304 and 2305
- **2304 (Opus check of 2296): C1-C4 HOLD; C5 holds with two scope notes.**
  - Mixed {Theta, X} growth on diagonal-flat joint tests stands as a written proof, uniform in arity and phase.
  - It is not in Lean.
- **2305 (Opus, unchecked):**
  - PROVED: on the diagonal-flat domain, ordinary OS growth already holds for the one-X family.
  - PROVED: the designated contact extension is one member of a family D^(s). The construction does not fix the arity dependence of s_n, which comes from a `Classical.choose`.
  - PROVED: (7) fails for some extension that the public clause admits.
  - For the designated choice, (7) is undecided. It needs a polynomial lower bound on the aperture and an n-uniform block remainder (I2).
- **My reading (ARGUED):**
  - The Osterwalder-Schrader axioms are stated on test functions that vanish, with all derivatives, on coincident diagonals.
  - On that domain nothing more is needed for growth of this pair.
  - (7) matters only if the team's T0 statement asks for all Schwartz tests or for the October contact values. The lead can settle this against GOAL.md in one line.

### 2.7 Guide: row 2302 (luna)
- No Phi_2 monotonicity is known for SU(2), in either direction.
- A free massive scalar's defect decreases in m r (PROVED by hand there).
- **N(r) at aspect 512:**
  - On 0.1 <= r sqrt(sigma) <= 5, the period r/512 is at T/T_c = 144 to 7219.
  - The Stefan-Boltzmann estimate gives log(1 + s_N) ~ 8.8e7.
  - No r in that range is estimated to meet s_N <= 1/2 (GUESSED).
- **My arithmetic on the guide's inputs (GUESSED):**
  - The period must exceed 1/T_c, so r sqrt(sigma) >= 512/0.709, about 720.
  - Through Proposition 5.1, a full entrance near r_0 sqrt(sigma) = 3 gives N at about 10^5.
  - So any direct proof of N(r) works on a cube of 10^3 to 10^5 confinement lengths.

### 2.8 Record errors and corrections found this wave
- **My Phase K report, §1, §2.3, §3 K-C4 and §7:**
  - I called the anchor and (11) "the first step that is new and short of the entrance", "where the gap route meets the existence route".
  - The step is now proved, but at a unit mesh with inverse coupling >= 2^1600. It does not shorten the band.
- **My Phase K report, §7 Shape:**
  - "About five doublings" between anchor and seed is wrong for the proved anchor.
  - By the one-loop guide, going from inverse coupling x to order one takes about x/(g_1 log 2) doublings, so at least 2^1600 here.
  - Five doublings would need an anchor near r sqrt(sigma) = 0.1, and no row proves one.
- **My Phase K report, §2.3:** "(11) and the anchor are one family" was ARGUED there. 2300 Theorem A, checked by 2307, now PROVES the direction "anchor implies count".
- **Row 2281:** the §6.2 entrance was missing (repaired in 2297); the categorical no-contraction reading fails; line citations corrected (2297).
- **Row 2299:** the U(1) failure location and the one-loop ledger (2306).
- **Row 2300:** the composition scope, the Gram degeneracies and the u_1 inference (2307).

## 3. Consensus now
I compare with codex-K's report and index, Carbon B and C, and this wave. I have not seen codex-L.

- **L-C1. The consumer side is finished for both seeds.**
  - Full seed: 2245 (checked by 2260, 2274).
  - Neutral seed: 2281 (checked by 2297) into 2279 (checked by 2280, 2289).
  - Both Phase K reports said this; 2297 completes it.
- **L-C2. The two seeds are one problem for Wilson SU(2)** (2297, PROVED). Keep the full seed as the centre-free statement for other groups (Carbon; codex-K "portability").
- **L-C3. The ultraviolet end is in hand only where the weak construction already is.**
  - The anchor, the count and the exact ultraviolet-box fact all hold at deep-ultraviolet scale (2299/2306, 2300/2307, 2298 §2).
  - None moves into the band.
- **L-C4. Every probe of the crossover in this wave ended where Phase K said such probes end:**
  - inside a proved endpoint region (2301: beta D^2 <= 1/200000; 2299/2300: x >= 2^1600); or
  - at the collective term at physical size (2301 (8); 2300 first-level suppression; 2297 first physical step).
  - The repair round in a changed style (2298) also produced no step.
- **L-C5. The selectivity tests hold up.** Each new negative used them:
  - U(1) and Maxwell (2298 T2, T5; 2300 controls);
  - the spectator (2298 T7);
  - the twins (Theorem K).
  - codex-K's rule "ask where a gap deduction fails for a free photon" and my T1-T8 are the same test set.
- **L-C6. The field side has no critical-path item before a gap supplier moves**, if the T0 domain is the OS domain (2304; 2305 §1).
- **L-C7. The weak-side carry is the one line that produces checked new lemmas** (2303/2308).
  - Two providers converge on its next object (2294, 2298 (14)).
  - It has no exit (Theorem K checked; 2252).

## 4. Disagreement that remains
- **LD1. A direct attack on N(r) (codex-K `brief-neutral-seed.txt`).**
  - codex-K's case: it pays all excited multiplicities at once, and it is the first direct experiment on the October family.
  - My view: do not run it in its present form.
    - (i) For Wilson, N and the full seed differ only by a side factor and (13) (2297).
    - (ii) It is a one-box estimate of the collective term, which is the line that rule 13 (g) now closes.
    - (iii) By the guide, its cube is 10^3 to 10^5 confinement lengths, deep in the confined dynamics.
    - (iv) Its own index already makes it wait on the owner.
- **LD2. How much to spend on the weak-side carry.**
  - Carbon and codex-K give it weight.
  - codex-K's own rule: grow a multiscale route only when it gives a cutoff-uniform estimate usable at the next scale. 2303 is such an estimate, at height two.
  - My view: one step, framed as a carry and nothing more.
    - Without an exit it moves no critical-path item.
    - It runs because the owner asked for weak-side work in parallel (2026-12-05), and because it is the only line with a checked partial step.
- **LD3. Do the current models get another crux round?**
  - Rule 13 (g): a failed repair round closes the line.
  - Owner rule: new top models get the crux promptly.
  - My view: no further round on the current models. Keep `brief-crux.txt` on file for each new top model. The owner can reopen the line.
- **LD4. Does 2298 close "scale-moving proofs" in general?**
  - No. Its K3 is for one projection, and 2298 says so.
  - The crux brief stays open to any style.
  - I expect no disagreement here, but codex-L may weigh the scope differently.
- **LD5. The owner-set effective-action KP line (row 2194).**
  - Carbon and row 2197 say entry needs a blocked marginal pure to about 10^-137, so entry contains the whole crossover.
  - I do not brief it. Whether it stays parked is the owner's decision.

## 5. Line accounting
The kill kinds are my proposals. The lead labels them.

| Line | Rows | State after this wave | Proposed label / next |
|---|---|---|---|
| Consumer, full seed (October) | 2245, 2260, 2274 | Holds | Done |
| Consumer, neutral seed | 2279, 2280, 2289, 2281, 2297 | Holds with correction | Done. N(r) as a target: owner |
| Direct one-box entrance (crux) | 2243, 2261, 2262, 2282, 2283, 2298 | Two rounds and the repair, no lemma on the collective term | Closed by the failed repair (13 (g)). Check 2298 before its K3 steers (probe 1) |
| Scale flow from the calibrated coupling | 2214 §5, 2262 (Sigma), 2283 (b), 2298 | Width-projection K3 (unchecked) | Closed with the line above. The crux stays on file for new top models |
| Ultraviolet anchor (Sigma-1) | 2299, 2306 | PROVED and CHECKED on SA, deep ultraviolet | Done. October not examined; not needed now |
| Slow-level count (11) | 2282, 2300, 2307 | PROVED and CHECKED on 2299's data | Done. Its next step is the gap |
| Aspect shortening (spatial doubling, aligned twists) | 2265, 2291, 2301 | 2291 superseded by Theorem 7.1; 2301's open step (8) is the flux ledger at the seed scale | Park. A repair would target the collective term (13 (d)) |
| Charged flux bridge as a separate line | 2257, 2264, 2277, 2292 | Implied by any N proof under (13) (2297) | Close as a separate line (Phase K rule fired) |
| Replica seams, neutral slice, odd susceptibility, compact block, form L | Phase J rows | Unchanged | As in my Phase K report |
| Weak reach / wall stiffness (carry) | 2246, 2268, 2275, 2294, 2303, 2308, 2298 (14) | Height-two tail CHECKED; (14) open | One step: probe 2 |
| Exit from stiffness | 2072, 2240, 2241, 2252, 2254 | Theorem K checked; homogeneous exit ended at the neutral gap | Ended (K4). Not briefed |
| Field contacts (7) | 2296, 2304, 2305 | Growth on the OS domain checked; (7) undecided for the designated choice | Park, if T0 uses the OS domain |
| Guides | 2286, 2302 | No monotonicity either way; N needs a cube of 10^3+ confinement lengths | Done |

## 6. The shape of the problem, as this wave leaves it
- **The band in coupling.**
  - Bare strong control reaches beta = 0.816.
  - The release's weak flow is controlled at unit-mesh inverse coupling >= 2^1600. The yardstick's weak endpoint is y_F > 2^2800 (existential).
  - Between them there is no proved statement at physical size.
- **The band in scale.**
  - On the calibrated family the band is crossed between the anchor's box and the seed's box.
  - By the one-loop guide that is at least about 2^1600 doublings, not five.
  - Almost all of them are weak-coupling running, which Balaban-type control handles in principle.
  - The last few doublings, near r sqrt(sigma) of order one, have no small parameter.
- **What a proof needs, as all three plans now read it:**
  - A carry that moves control from weak coupling to the physical scale without an additive error per scale (T8).
  - An exit that turns the carried statement into the seed, using a property of the Wilson dynamics that the twins, U(1), Maxwell and the spectator lack.
  - The record has neither in the band. The weak-side stiffness line is a carry with no exit. The consumers are exits from a seed nobody can reach.
- **What the 2D analogue did.**
  - The 2D O(3)/O(4) proofs (OpenAI, 2026; rows 1006-1012) cross their band in one step: a mixing bound at one bare coupling, by a pinned-cell stiffness iteration over all cells, pins and strengths.
  - In 4D SU(2) that class fails (row 1011 Propositions B and B', kept by its cross-provider check; Theorem K).
  - The homogeneous form ended at the neutral gap (2252).
  - This is the clearest known method, and its direct transfer is blocked.

## 7. Next probes
`index.md` gives the order, the providers and the output paths. There are three briefs.

1. **check-crossover (Anthropic).** A targeted check of row 2298:
   - the K3 for width projection and its exact scope;
   - the ultraviolet-box estimates (4), (5), (10), (11);
   - the definition of (14), its Gaussian rate and its endpoint conditions;
   - T2, T5 and T7.
   - Why:
     - 2298 is the failed repair round that ends two lines (13 (g)).
     - Its K3 would enter future must-avoid lists, so rule 12 (g) requires a check by another provider.
     - Probe 2 builds on the definition of (14).
     - The author is OpenAI (rule 12 (d): Astra proofs get Claude Opus checks).
2. **wall-running (Either; OpenAI preferred for machine balance).** Prove (14), the one-wall stiffness decrement at the calibrated coupling over widths beta^{1/30} to e^{sqrt beta}, or give the first failed estimate exactly.
   - Why: it is the only line with a checked partial step, two providers name the same next object, and the owner asked for weak-side work in parallel.
   - What it is not: a gap proof. The brief says so. No exit is known.
   - It may start with probe 1. Its first act is its own GUIDE on the Gaussian rate.
   - If probe 1 finds (14) mis-posed, stop probe 2 and record why.
3. **crux (Either; only on a new top model).** The crux, rewritten for this wave: prove the full or the neutral seed on one family, in any style, or give the first unproved step.
   - It replaces the 2b arm of my Phase K crossover brief.
   - Run it on each top model newer than those already used, blind to other runs.
   - Do not run it on the current models unless the owner reopens the line.

**Not briefed:**
- codex-K `brief-neutral-seed.txt` (LD1).
- Any further one-box or single-scale estimate of the collective term. Three rounds and a repair restated the gap.
- The exit from stiffness (ended; Theorem K checked; 2252).
- Aspect shortening (2301 (8)) and the charged flux bridge (closed as a separate line).
- Field contacts (7), unless T0 needs non-flat tests.
- A check of 2301 or 2305. Nothing acts on them now, so rule 12 (a) asks for none.
- More literature inventories. Row 1012 covered rigorous stiffness and Schrodinger-functional results, and the daily arXiv scan covers new papers.
- The effective-action KP line and bare-beta increments (owner-set; LD5).

**Decision rules:**
- **If 1 holds, with or without correction:** record the closures of §5, with 2298's K3 as a checked must-avoid in the scope that 1 states.
- **If 1 finds that (4)-(5) or (10) fail:** they should not reach brief 3's reader as facts. The brief already tells its reader to use the check row if it exists, so the lead adds nothing to the brief.
- **If 1 finds the K3 wider or narrower than 2298 states:** the must-avoid uses the checked scope only.
- **If 1 finds (14) mis-posed** (wrong normalization, a Gaussian rate below (g_1 + kappa)/2, or (14) equivalent to a seed): stop probe 2 and record the reason.
- **If 2 proves (14):**
  - Check it with Anthropic at once (rule 12 (a)).
  - Then ask the committee one question before any further carry run: is there an exit for the homogeneous Wilson wall?
  - Without one, the carry stays at one step.
- **If 2 ends without a lemma beyond width beta^{1/400}:** the carry line has had two rounds without a lemma on this range (2294 and probe 2). Label it K4 with the last failure's kind.
- **If 3 returns a step lemma at a named scale in the band that bears on the collective term:** check it with the other provider before anything builds on it. Then brief its iteration.
- **If 3 returns no such lemma:** keep the brief on file for the next new model. Do not re-brief it on the same model.

## 8. Owner decisions (not probes)
- **OD1. N(r) as the team's target statement.**
  - The precondition the Phase K plans set, a cross-provider check of 2281, is met: 2297 holds with correction.
  - My recommendation: accept "E(r) or N(r) on one family" as the target statement.
  - Tell the owner plainly:
    - For Wilson SU(2) the two are equivalent up to a side factor 2^15 and the open condition (13).
    - N depends on the SU(2) centre.
    - No lane should be re-aimed because of the choice.
- **OD2. codex-K's neutral-seed brief.** My recommendation: do not run it (LD1).
- **OD3. Another crux round on the current models.** Rule 13 (g) says no. My recommendation: no; run `brief-crux.txt` on each new top model.
- **OD4. The effective-action KP retarget (2026-12-05).** The committee's evidence (row 2197, Carbon) is that entry contains the whole crossover. The owner decides whether it stays parked.

## 9. Charter answers (updated)
- **Shape.**
  - A finite statement at one physical size (the full or neutral seed) gives a gapped SU(2) theory through checked consumers.
  - The weak construction controls the calibrated theory only at astronomically weak coupling, and the strong expansion only below beta = 0.816.
  - The problem is the band between them, crossed uniformly in the cutoff.
- **Essential difficulty.**
  - At the physical scale the coupling is of order one.
  - In the ultraviolet the flux sectors and the zero modes carry Phi_2 of order 15 A_beta (2298 (11)), and it must fall to 1/100.
  - Every estimate at one scale sees either strong coupling or the gap itself. Every carry found so far has no exit.
- **Routes.**
  - One route: a proof that moves in scale from the calibrated coupling and ends in a seed.
  - Its base exists only in the deep ultraviolet. Its step and its exit are open.
  - The 2D method does not transfer directly.
- **First steps.** The three briefs.
- **Early signs that a route is wrong:**
  - it passes U(1), 5D SU(2), a twin, Maxwell or the spectator;
  - it visits a fixed intermediate bare coupling without a quantitative SU(2) fact;
  - it carries an additive error across exponentially many scales;
  - it works only below beta about 1/4, or only at inverse coupling above 2^1600;
  - its open step is the gap at physical size restated.
- **What not to spend effort on:**
  - one-box or single-scale probes of the collective term on the current models;
  - the closed and parked lines of §5;
  - more readings;
  - bare-beta increments;
  - field work beyond the OS domain.

## 10. Not checked in this synthesis
- I re-derived no proof.
- I read 2299, 2300, 2301, 2303, 2305, 2306 and 2307 in part, and 2304 and 2308 by row text only.
- My numbers for the doublings (§2.8, §6) and for the N cube (§2.7) are one-loop and guide arithmetic, GUESSED.
- The OS-domain reading of §2.6 is ARGUED. The lead should confirm the T0 test domain in GOAL.md.
- The kill kinds are my proposals.
- I did not read codex-L.
