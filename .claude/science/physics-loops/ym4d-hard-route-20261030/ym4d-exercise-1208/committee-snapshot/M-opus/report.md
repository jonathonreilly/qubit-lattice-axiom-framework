# Phase M report (Claude Opus synthesizer)

## 0. Provenance
- **Record read:** clone `3a0dc95c6` (2026-12-06 16:57 -0500). LANE = `~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`.
- **Ledger rows read in full:** 2309-2317; rules 12 and 13; the yardstick line. Older rows by RESULT text only: 1011, 1834, 2141, 2241, 2252.
- **Notes read in full:** 2309 (`cmtel-cylinder-splitting.md`).
- **Notes read in part:**
  - 2310: C4 to the end (verdict table, scope).
  - 2311: §§1.4-1.6, 3-6.
  - 2312: GUIDE, the comparison, identities (8)-(11), scope, gate, RESULT.
  - 2313: header, §2.2, §§5.3-6.
  - 2314: opening, the first sections, the last section, RESULT.
  - 2315: summary, §6.
  - 2316: opening, §§1, 6, 7, RESULT.
  - 2317: C2, verdict table, scope, RESULT.
- **Committee files:**
  - My Phase L report, index and the briefs `brief-crux.txt` and `brief-check-wallrunning.txt`.
  - codex-L `report.md` and `index.md`.
  - codex-K `brief-neutral-seed.txt`.
  - Carbon C §4, and Carbon B §§2 and 4.3.
  - `committee.log`, `waveL.txt`, `GOAL.md` line 24.
  - I did not read codex-M, which runs at the same time.
- **Authors and checks this wave:**
  - Codex gpt-6.2-astra max wrote 2309, 2312, 2314 and 2316.
  - Claude Opus 5.5 wrote 2313 and 2315, and the checks 2310, 2311 (both of 2298) and 2317 (of 2312).
  - Not checked by any other model: 2309, 2313, 2314, 2315 and 2316.
  - 2310 and 2311 are two runs of one model on two briefs. Each is a cross-provider check of 2298. They are not independent of each other.
- **This synthesis is one reader.** I re-derived no proof. Each claim keeps its author's label unless I say otherwise. My own readings are marked ARGUED or GUESSED.

## 1. Result in short
- **No endpoint moved.**
  - Strong: 0.816009490 (bare Wilson).
  - Weak: existential, y_F > 2^2800.
  - No lemma inside the band at physical size.
- **Row 2298 is checked twice (2310, 2311): no step fails.**
  - Its K3 is narrow. It covers only the fundamental-character, width-projected recursion with a one-character reset.
    - 2311 shows that a two-character reset with negative quartic shape escapes it (loss 3/2 per doubling against g_1 log 2 = 0.2575).
  - Its ultraviolet-box facts hold. Their thresholds are non-effective (log beta about 10^25), and the boxes have vanishing physical size.
  - (14) needs a periodic spatial torus. Its Gaussian input rests on rows 2212 (7) and 2268 (1), which no second model has checked.
  - Both checks advise against iteration.
  - The rule-13 (g) closure of the direct one-box and scale-flow lines now stands on a checked repair round.
- **The weak-side decrement now reaches polynomial width (2312, checked by 2317).**
  - It is g_1 log(r/p) + O(1) from p = beta^{1/30} to r = (beta/log^4(2+beta))^{1/15}, at one Wilson coupling.
  - It is conditional on row 2212 (1), which 2317 checked only in part.
  - The exact identity (8) holds, and (9) implies (14).
  - The next step (9) needs multiscale (Balaban-type) control at width e^{sqrt beta}. 2317 finds it "not easier than (14) in any visible way".
- **Each of codex-L's five new probes ended at a named first unproved step. None is a band lemma.**
  - Cylinder (2309): its open step equals, up to o(1), the excited trace it was meant to bound (§2.3).
  - October anchor (2313): an O(1) cross-scheme coupling offset that neither release supplies.
  - Wall current (2314): a height-two variance. It is bounded, but not shown to vanish.
  - Integer aspects (2315): a fusion lower bound on the neighbouring box.
  - Contact radius (2316): an arity-uniform block remainder, off the T0 path.
- **The exit question from my Phase L index now has an answer from checked rows: there is no exit from a stiffness bound alone** (§2.2).
  - The carry stays at its present step.
- **My proposal for the next probes:**
  - Run no new proof probe on the current models.
  - Keep one updated crux brief, `brief-crux.txt`, for each top model that has not yet run it.
  - Section 7 and `index.md` give the reasons and the order.
- **The owner decisions stand.** The main one is whether the current models get another crux round (§8).

## 2. What the results settle

### 2.1 Row 2298, checked by rows 2310 and 2311
- **Verdict (both checks):** no step fails.
  - 2310: C1, C2, C3, C5 and C6 hold. C4 holds with correction.
  - 2311: Claim 1 and Claim 2 hold.
- **Scope of the K3 (2310 §3, CHECKED).**
  - The K3 covers the fundamental-character width-projected recursion with blocking factor b = L, started at the exact Wilson density at beta_k. It is reset after each step to the Wilson or heat-kernel density with the same fundamental coefficient, on one common trajectory.
  - It does not cover:
    - blocking factors below 1.926;
    - the unprojected recursion (GUIDE only; 2311 ARGUED that it keeps the rate);
    - other matching observables, resets or recalibrations;
    - Tomboulis-type bounds;
    - any block-spin treatment of the Wilson measure itself.
  - 2311 §1.4 (PROVED at leading order): a two-character reset with negative quartic shape loses faster than g_1 log b. So the K3 belongs to one-character resets, not to potential moving as such.
  - **This is a narrower must-avoid than my Phase L report assumed.** It closes one style. It closes no route to a Wilson crossover, and 2298 said so.
- **Ultraviolet-box facts (2310 C3; 2311 §2).**
  - (4), (5), (10) and (11) hold on n_beta = 512 ceil[(log(2+beta))^{1/8}].
  - 2311 re-proved (5) and (10) for e = 0 by a different route (positivity and row 1143), with error O(n^4).
  - (11) is row 1143 (5); it is not new. My Phase L brief attributed it to 2298.
  - They are limit statements on boxes of vanishing physical size. Their threshold is non-effective. They must not be quoted at a fixed physical side.
- **(14) (2310 C4).**
  - It must be stated on a periodic spatial 3-torus. On an open cube H = 0 identically.
  - It is strictly short of the seed and equivalent neither to the seed nor to the gap. It is a weak-regime running inequality.
  - Only the one-sided upper-end bound H(q) <= beta + F_q(q) + o(sqrt beta) is needed.
- **Spectator (2311 §4, PROVED).**
  - The normalized tests (4) and (14) are exactly blind to a decoupled factor 1 + e^{-gamma V}.
  - Phi_2 gains up to 15 log 2 from it, about 1000 times the seed budget.
  - Only a statement that controls the full scalar normalization can carry a seed.
- **Iteration:** both checks advise against it (2311 §5; 2310 "What (14) may be used for").
- **Consequence under the rules:**
  - The failed repair round (2298) is now checked.
  - My Phase L decision rule fires: the direct one-box entrance and the scale-flow lines close under rule 13 (g).
  - The K3 enters must-avoid lists in the 2310 scope only.
  - codex-L reached the same conclusion: 2298 "earned a check, and earned no iteration yet".

### 2.2 The weak-side carry: row 2312, checked by row 2317
- **Usable as proved (2317 §5):**
  - the tree normalization H^tree = b;
  - the comparison (2): H_b(s) = b + F(s) + o(1) when s^15 L_b^3/b -> 0. It does not need (1);
  - the exact identities (8) and (10) at every finite side and coupling;
  - the fixed-side decay |I_s(b)| <= C_s/b^2;
  - the implication (9) => (14);
  - the failure (11) of total-variation control in the rooted chart at s = q.
- **Usable with an unchecked input:**
  - the decrement (3), and every use of the value g_1.
  - These need row 2212 (1). 2317 checked its coefficient arithmetic, sign, power counting and finite-s values by a third code path.
  - 2317 did not re-derive 2212's per-momentum formula or its line-kernel expansion.
- **Wording correction (2317 C6):** (9) is sufficient for (14). It is not proved "strictly stronger".
- **Is (9) the right next target? (2317 §5):**
  - Its form is right: one-sided, pointwise in the coupling, and of perturbative size.
  - It is not easier than (14). I_q(b) is a difference of sums over about e^{4 sqrt beta} plaquettes that must cancel down to (log q)^2/b^2.
  - The single-chart method is refuted at s = q. A proof needs Balaban-type multiscale control of an interacting covariance.
- **The exit question (my Phase L index: "is there an exit for the homogeneous Wilson wall?").**
  - Theorem K (row 2241, checked by row 2254): no stiffness bound over all coupling profiles exits. A coexistence twin meets it and fails the seed at every side.
  - Row 2252 (checked by row 2263): the homogeneous-only exit reduces to the all-neutral-event estimate (9). That estimate is equivalent, within fixed relaxation-time factors, to the neutral gap on the four physical boxes.
  - 2298 T7 (checked in 2310 C5) and 2311 §4: wall and flux tests are exactly blind to a neutral spectator that moves Phi_2 by up to 15 log 2.
  - **Answer (ARGUED from these checked rows):**
    - No exit is on file.
    - The homogeneous exit is open, but its open step is the neutral gap at physical size, that is, the crux.
    - So the carry moves no critical-path item until the crux moves. After the crux moves, the carry is not needed for the gap.
- **Decision (my Phase L rules, applied):**
  - No attack on (9).
  - No check of row 2212 (7), because nothing builds on (3) next (rule 12 (a)).
  - The carry line stays at its current step. It is not K4: it produced a checked lemma beyond width beta^{1/400}.
  - Carbon B §4.3 sets the same gate ("Gate-First Attack on the Neutral Exit"). The gate has now failed. By Carbon's own plan, Track IIB stops there.

### 2.3 The cylinder: row 2309 (Codex, unchecked)
- **PROVED (author):**
  - the fixed-box equivalence: the fold passes at a fixed m iff the first rescaled energy is bounded below on the same set, given the anchor's bound theta(D) <= C;
  - the sewing identity (1);
  - the bound (2) on the terminal SA slice law;
  - the uniform bound (3), G_k = ||Pi_Y P_t - Pi||_HS^2 <= rho_k^2 = o(D^{-N});
  - the exact split theta(nD) = G_k(nD) + H_{n,k};
  - the uniform mixing (7) of the observed transfer, and its sewing price (8);
  - a hidden almost-vacuum label that consumes log 2 at the fold;
  - the free massless scalar on a torus passes the fold, so the fold is not selective.
- **What (3) says (ARGUED, my reading).**
  - It proves that the holonomies of the bare coarse grid carry no excited weight at fixed physical spacing.
  - Each fine link, given its neighbours, has spread about beta^{-1/2}. A product of L^k such links is Haar to within o(D^{-N}).
  - Compact U(1) and a free field have the same property, so (3) reads no SU(2) fact.
  - The consequence is exact: H_{n,k} = theta(nD) - G_k(nD) = theta(nD) - o(1).
  - **So the "first unproved step" (4) is the excited trace itself, up to o(1).** The split added no input. Rule 13 (d) counts this as a reformulation.
- **What a pass would buy (ARGUED).**
  - On the SA family the fixed side r exceeds the anchor's threshold, so r sits at the anchor's deep-ultraviolet scale (2306).
  - The fold's m depends on C = exp(S_0 r^4/8) - 1, with S_0 not explicit. A pass gives only E_1 >= (log 2)/m in units of 1/D.
  - The full seed at ordinary aspect needs E_1 above about 2 log(6000 Sigma) (codex-L report §2, after (9)), with multiplicities.
  - So a pass at the anchor scale is a finite-volume level separation of the deep-ultraviolet torus. Physically that is the exponentially small tunnelling splitting of the flux sectors (GUESSED).
  - At a physical side it is the gap.
  - Like the anchor and the count, it holds where the weak construction lives, and it does not shorten the band.
- **One structural lesson to keep:** a proof of any physical-size statement cannot read bare coarse holonomies. It must use renormalized (smeared or blocked) observables, and at physical size those live in the band. This is unchecked; briefs list it as "unchecked; you may challenge".

### 2.4 The October anchor: row 2313 (Opus, unchecked)
- **PROVED:**
  - Phi_2 = 0 at beta = 0.
  - A volume-independent factor c_N per mesh adds 15 log c_N to Phi_2, while a per-site factor cancels. **So normalized continuum statements cannot bound Phi_2.**
  - The exact interpolation Phi_2 = 96 D^4 int_0^beta (e_{2D} - e_D) dt.
  - A uniform but useless elementary bound.
  - Equal one-loop slopes for the two schemes.
  - A conditional transfer of SA's bounded defect to October, if the SA-scheme box coupling started from beta_{N,P} stays in [y, W].
- **Open:** that hypothesis needs |beta_{N,P} - beta^{SA}_{t_N}(v)| = O(1). The releases give only o(log d_N). No declaration relates the two schemes beyond one loop. 2313 calls this "a sourced impossibility for this transport, not a disproof".
- **My reading (ARGUED):**
  - Success would give October the deep-ultraviolet count that SA already has. That is the weak endpoint in pressure form (my Phase L §2.2).
  - The open step is two-loop scheme matching at weak coupling. It is of known kind and off the critical path.
  - The normalization falsifier is the useful product. It joins 2311 §4 and 2309's hidden label: **the seed is a statement about unnormalized lattice partition functions.**

### 2.5 The height-two current: row 2314 (Codex, unchecked)
- **PROVED:**
  - a finite upper bound (14) on the full corrected variance at n = ceil(e^{sqrt beta});
  - the conditional fluctuation bound (5);
  - control (10) of the compact wall current in a transverse soft band.
- **Open:** vanishing of (2/V) Var_rho R_m^partial in (15). The proved bound B_* exceeds 1/50, so no margin follows.
- **A control (PROVED):** the one-point alignment tail alone cannot pay the signed variance. A helix law meets the tail and has variance of order V^2.
- **My reading (ARGUED):** this is the carry line at height two. It inherits §2.2: no exit. Park it with the carry.

### 2.6 Integer aspects: row 2315 (Opus; it re-reads row 2301, by Codex)
- **Rechecked (2315 §1):** row 2301's grid witness, its 2 + 2/D obstruction, (7)-(9) and the window beta D^2 <= 1/200000 are valid within their stated scopes.
  - The lead's row text says this recheck is "not by another provider". The author of 2301 is OpenAI and the reader of 2315 is Anthropic, so it is a cross-provider re-reading. It was not a targeted check brief.
- **PROVED:**
  - integer sides force D^2 copies per sheet;
  - with those copies the sheet family pays the aligned budget;
  - the one-bit reduction 0 <= Z_{m,m} <= Z_{e_i,e_i}.
- **Open:** the fusion lower bound (FUS). The time-2D odd-short twisted sectors on the neighbouring box must be at most K theta_2^0, with K < 2647/35287, uniformly at fixed physical side.
  - That is a lower bound on the neutral spectrum at physical size.
  - Reflection positivity and axis exchange bound doubled traces only from above.
- **My reading (ARGUED):** FUS is the collective term at physical size again (Phase K's K-C3).
  - The aspect-shortening line has had two rounds (2301, 2315) without a band lemma, so rule 13 (c) ends it.
  - The last failure is K3-like (structural tools do not give FUS), so one repair is allowed.
  - I rank that repair lowest: even a success needs the four neutral input bounds at physical size, which no row supplies.

### 2.7 Contact radius: row 2316 (Codex, unchecked)
- **PROVED:** the October forest at a fixed radius s_* is admissible at all arities, including the subcollision tests.
- **Open:** equality with the designated s_n extension, and the arity-uniform block remainder I2.
- Both extensions give the same checked diagonal-flat OS readings (2316 §7.3).
- **T0 domain.** GOAL.md line 24 asks for the OS axioms "strongly enough to reconstruct a Wightman theory". codex-L (report §6), 2304 and 2316 read the adapter's growth domain as OS-II E0' on diagonal-flat tests.
- **So field contacts are off the T0 path.** Both syntheses now agree (§3).

### 2.8 Record errors and corrections found this wave
- **My Phase L report and brief:**
  - I treated 2298's K3 as possibly wider. 2311 §1.4 shows it is one-character only.
  - I attributed (11) to 2298; it is row 1143 (5).
  - I did not say that (14) needs a periodic spatial torus.
- **Row 2298:**
  - (14) needs a periodic boundary (2310).
  - (5) and (10) hold with O(n^4), not O(n^4 log 2n) (2311).
- **Row 2312:** "strictly stronger" should read "sufficient" (2317).
- **FINISH row 2315 text:** its re-reading of 2301 is cross-provider (Anthropic reading OpenAI). The row says otherwise.
- **Logistics (row 2312 text):** the Mini launcher refused a brief that names a future output path. Briefs that cite a pending check should say "may exist".

## 3. Consensus now
I compare my Phase L report with codex-L's report and index, Carbon B and C, and this wave's rows. I have not seen codex-M.

- **M-C1. The consumer side is finished for both seeds.** Full seed: 2245 (checked by 2260, 2274). Neutral seed: 2281 (checked by 2297) into 2279 (checked by 2280, 2289). Both L reports say so.
- **M-C2. Row 2298 earned a check and no iteration.**
  - codex-L said this in so many words.
  - My Phase L rule closes the line after a checked failed repair.
  - Both checks advise against iteration.
- **M-C3. The seed is a statement about unnormalized lattice partition functions.**
  - Normalized observables, normalized continuum data, wall and flux tests, and bare coarse readings miss a scalar or label that can move Phi_2 by order one:
    - 2311 §4 (PROVED);
    - 2313 §0 (PROVED);
    - 2309 hidden label (PROVED, unchecked);
    - Carbon's normalization test;
    - codex-L's controls paragraph.
  - All three plans now use the same falsifier set: Maxwell, a near-degenerate neutral level or hidden label, and a period-dependent spectator.
- **M-C4. Each probe of the band in waves K and L ended in one of two places:**
  - (a) inside a proved endpoint region:
    - 2299/2300: inverse coupling >= 2^1600;
    - 2298: boxes of vanishing physical size;
    - 2301: beta D^2 <= 1/200000;
    - 2312: widths up to beta^{1/15};
    - 2309: at the anchor's r a pass is deep-ultraviolet;
    - 2313: weak scheme matching;
  - (b) at the excited or neutral trace at physical size: 2297, 2300 §6, 2301 (8), 2309 (4), 2315 (FUS), and 2252 (9) for the exit.
  - Neither kind of probe moved an endpoint.
- **M-C5. The weak-side carry has no exit** (§2.2). Carbon's own gate and my Phase L rule give the same stop.
- **M-C6. The field side has no critical-path item on the T0 domain** (codex-L §6; L-opus §2.6; 2316 §7.3).
- **M-C7. New top models get the crux, blind.**
  - codex-L reserves "the blind second arm of the original crossover brief" for "a genuinely newer top model".
  - I reserve `brief-crux.txt`.
  - This wave makes the old texts out of date. `brief-crux.txt` in this folder replaces both.

## 4. Disagreement that remains
- **MD1. More physical-box probes on the SA or October families with the current models.**
  - codex-L's case: the checked count (2300/2307) and the checked wall tail (2308) "change the inputs" to specific experiments.
  - Those experiments have now run (2309, 2313, 2314, 2315). Each ended at a restatement (§§2.3-2.6).
  - My view: stop. The open step of each is either the excited trace at physical size or a deep-ultraviolet fact. Rule 13 (d) counts neither as progress.
  - What would change my view: a probe whose first unproved step is strictly weaker than the seed and still feeds it. The cylinder is weaker than the seed, but it does not feed it (§2.3).
- **MD2. The direct neutral-seed brief (codex-K `brief-neutral-seed.txt`).**
  - codex-L: if the owner adopts N(r), give it the first October slot.
  - My view: do not run it. My reasons from Phase L (LD1) stand, and 2309 adds one (ARGUED):
    - its first loss term, 1 - Tr M, is the within-observation variance, the analogue of 2309's H;
    - with bare readings 2309 (3) says the observation sees o(1) of the excited trace;
    - with flowed readings the flow at physical size lies in the band.
- **MD3. The weak-side carry.**
  - The owner asked for weak-side work in parallel (2026-12-05). Carbon and codex-K gave the carry weight.
  - My view: hold it at its current, checked step until the crux moves (§2.2).
  - If the owner wants a weak-side slot anyway, the least wasteful item is 2317's cheaper test: (9) with an explicit polynomial C_s on the polynomial range. It moves no critical-path item, and I do not brief it.
- **MD4. Whether the current models get another crux round.**
  - Owner rule: "new top models get the crux promptly". The owner also rules that free slots go to the crux.
  - Rule 13 (g): a failed repair round closes the line.
  - Since Phase H, the current top models have run the crux or its box form about three times per provider (2259, 2261, 2262, 2282, 2283, 2298).
  - My view: no. This is an owner decision (§8, OD3).
- **MD5. 2298's K3 scope.** I expected codex-L might weigh it more widely. The checks settle it narrowly (§2.1), so I record no remaining disagreement.

## 5. Line accounting
The kill kinds are my proposals. The lead labels them.

| Line | Rows | State after this wave | Proposed label / next |
|---|---|---|---|
| Consumers (full and neutral seed) | 2245, 2260, 2274; 2279-2281, 2289, 2297 | Hold | Done |
| Direct one-box entrance (crux) | 2243, 2259, 2261, 2262, 2282, 2283, 2298 | Repair round failed; checked (2310, 2311) | Closed (13 (g)). The crux stays on file for new top models |
| Scale flow, one-character projection | 2214 §5, 2283 (b), 2298 | K3 checked, narrow scope | Closed in the 2310 scope only. Other styles stay open inside the crux brief |
| Ultraviolet anchor; slow-level count | 2299, 2306; 2300, 2307 | Proved and checked; deep ultraviolet | Done |
| Ultraviolet-box flux and zero-mode facts | 2298 §2, 2310 C3, 2311 §2 | Hold; non-effective; vanishing boxes | Done. Never quote at a fixed physical side |
| Cylinder fold on SA | 2309 (and row 1321 earlier) | Open step (4) = excited trace + o(1) | Park. Reformulation under 13 (d). Its (3) and hidden label: unchecked, "may challenge" |
| October pressure anchor | 2313 | Needs an O(1) cross-scheme offset | Park. Off path (weak scheme matching) |
| Aspect shortening | 2265, 2291, 2301, 2315 | Two rounds; open step FUS | K4 after 13 (c), last failure K3-like. Repair eligible; lowest promise; not briefed |
| Charged flux bridge | 2257, 2264, 2277, 2292 | Implied under (13) (2297) | Closed as a separate line (Phase L) |
| Weak-side wall carry | 2246, 2268, 2275, 2294, 2303, 2308, 2312, 2317, 2314 | Decrement to beta^{1/15} (conditional on 2212); (9) open | Hold at this step. No exit (§2.2) |
| Exit from stiffness | 2072, 2240, 2241, 2252, 2254, 2263 | Theorem K checked; homogeneous exit = neutral gap | Ended. Not briefed |
| Field contacts | 2296, 2304, 2305, 2316 | Flat OS growth checked; I2 open | Park. Off the T0 path |
| Guides | 2286, 2302 | No monotonicity either way | Done |

## 6. The shape of the problem, as this wave leaves it
- **Existence and reconstruction** are in hand on the OS domain, modulo the releases' own audits. The consumers turn a seed at one physical size into a gapped theory.
- **The seed is one inequality on unnormalized Wilson partition functions** at a fixed physical side, uniformly in the cutoff (M-C3). It splits into two parts (ARGUED):
  - (a) no level approaches the vacuum on the r-cube. Every reasonable field theory on a finite torus has this, including Maxwell. It is the cylinder fold.
  - (b) the levels are high enough at physical size, with multiplicities controlled. This is where confinement enters.
  - (a) holds at deep-ultraviolet sizes only as a semiclassical tunnelling statement (GUESSED). (b) is the gap.
- **Every method on file sees one end of the band only.**
  - Weak side: the release's RG (inverse coupling >= 2^1600), the anchor and count (same scale), the wall carry (widths <= beta^{1/15}), the ultraviolet-box facts (vanishing boxes).
  - Strong side: Kotecky-Preiss to 0.816.
  - Each physical-size estimate in this record has restated the trace it was meant to bound.
- **The band's two missing pieces** are a carry through order-one coupling that controls the full scalar, and an exit from that carry. Without the first, the second has nothing to start from. The record has neither, and the literature rows (1012, 1124, 1685, 2113, 2141) found no published method.
- **The 2D analogue** crossed its band with a worst-case pinned-cell stiffness class.
  - In 4D SU(2) the supremum over pins kills the bracket gain (row 1011, Propositions B and B', kept by its check).
  - The typical-field forms meet Theorem K.
  - This is still the clearest known method, and its direct transfer is still blocked.

## 7. Next probes
`index.md` gives the order, the providers and the output paths. There is one brief.

1. **crux (Either; only on a top model that has not run it).**
  - The crux, updated for this wave: prove the full or the neutral seed on one family, in any style, or give the first unproved step.
  - It replaces my Phase L `brief-crux.txt` and the arm 2b of `K-opus/brief-crossover.txt`, which codex-L also reserved.
  - Run it blind, on each new top model of either provider.
  - A top model of a third provider that has not run this crux also qualifies; the committee's Carbon could run it after its quota resets. Its output then gets a check by another provider.
  - Changes from the Phase L text:
    - the checked scope of 2298 and the two checks;
    - the checked wall decrement 2312/2317, and its must-avoid (11);
    - the results of 2309, 2313, 2314 and 2315 as "found", with 2309 (3) and the hidden label as "unchecked; you may challenge";
    - the normalization falsifier of 2313 added to test T7;
    - a sentence that a finite-volume level separation at the anchor's scale, or a statement about bare coarse readings, does not count as a partial deliverable.

**Why no probe on the current models (ARGUED):**
- **The worth-doing test fails** for each candidate I could write. Each would either:
  - restate the trace (more physical-box probes: MD1);
  - carry without an exit (the (9) attack: §2.2);
  - fix a deep-ultraviolet or off-path term (2212 check, October scheme matching, FUS repair, I2).
- **The record's literature rows** cover the method families I would otherwise propose: Polchinski-flow and multiscale Bakry-Emery, log-Sobolev, random surfaces, bootstrap, Tomboulis, the 2D transfer.
- **Under the owner's 11-22 rule,** the missing tool is a cutoff-uniform estimate of the full trace at order-one coupling. Its first component needs an idea, not a run.

**Not briefed:**
- codex-K `brief-neutral-seed.txt` (MD2).
- Any further physical-box estimate on SA or October: the cylinder's (4), the scheme offset Delta_{N,P}, FUS, the height-two variance (15).
- The (9) attack and a check of row 2212 (7) (§2.2).
- The FUS repair round (lowest promise; §2.6).
- I2 and the contact equality (off the T0 path).
- Checks of 2309, 2313, 2314, 2315 and 2316. Nothing acts on them, so rule 12 (a) asks for none. Briefs list them as unchecked.
- More literature inventories (the daily arXiv scan covers new papers).
- The effective-action KP line and bare-beta increments (owner-set).

**Decision rules:**
- **If the crux returns a proof of E(r) or N(r):** check it at once with another provider, in a targeted check that names the load-bearing steps. Nothing builds on it before the check.
- **If it returns a lemma at a named scale or coupling inside the band, uniform in the cutoff, bearing on the collective term, and not on a term already paid:**
  - check it with the other provider;
  - then brief its iteration, with the selectivity tests T1-T8 kept.
- **If it returns an obstruction to a style:** list it as "unchecked; you may challenge" in the next crux text. Check it only if a brief would steer by it (rule 12 (g)).
- **If it returns no such lemma:** keep the brief for the next new model. Do not re-brief it on the same model.
- **If the owner reopens the crux on the current models (OD3):** run this brief once per provider, blind to each other. The decision rules above apply.
- **If the owner wants a weak-side slot in parallel (MD3):** the least wasteful item is (9) with an explicit polynomial C_s on the polynomial range (2317 §5). It needs a check of row 2212 (7) first or alongside. It moves no critical-path item.

## 8. Owner decisions (not probes)
- **OD1. N(r) as the team's target statement.**
  - My recommendation is unchanged: accept "E(r) or N(r) on one family".
  - For Wilson SU(2) the two are one problem, up to a side factor 2^15 and the open condition (13) (2297).
  - N depends on the SU(2) centre. No lane should be re-aimed because of the choice.
- **OD2. codex-K's neutral-seed brief.** Do not run it (MD2).
- **OD3. Another crux round on the current models.** Rule 13 (g) says no. My recommendation: no.
  - If the owner wants the free slots used anyway, the crux brief is the only item I would run, once per provider, blind.
  - I do not expect a different outcome.
- **OD4. Weak-side work in parallel (2026-12-05).** My recommendation: hold the carry at its checked step until the crux moves (§2.2).
- **OD5. The effective-action KP retarget.** Unchanged from Phase L: the committee's evidence (row 2197, Carbon) is that entry contains the whole crossover.

## 9. Charter answers (updated)
- **Shape.**
  - SU(2) existence on the OS domain is in hand from the releases.
  - A seed at one physical size, an inequality on unnormalized Wilson partition functions, gives the gap through checked consumers.
  - The band is the whole problem.
- **Essential difficulty.**
  - At physical size the coupling is of order one.
  - The quantity to bound is a full trace that normalized observables cannot see.
  - Each method on file sees one end of the band, and each physical-size estimate restates the trace.
- **Routes.**
  - One route: a cutoff-uniform estimate of the full trace at physical size, by a mechanism that reads a 4D SU(2) Wilson fact that U(1), twins, Maxwell, spectators and hidden labels lack.
  - The weak carry and the strong expansion are its two ends. Neither reaches it.
- **First steps.**
  - Record the closures of §5.
  - Hold the crux brief for new models.
  - Settle OD1-OD5.
- **Early signs that a route is wrong:**
  - it passes U(1), 5D SU(2), a twin, Maxwell, the spectator or a hidden label;
  - it bounds a normalized or observed quantity only;
  - it reads bare coarse holonomies;
  - it works only below beta about 1/4, or only above inverse coupling 2^1600, or only on boxes of vanishing physical size;
  - its open step is the excited trace at physical size, restated.
- **What not to spend effort on:**
  - the parked and closed lines of §5;
  - physical-box restatements on SA or October;
  - the carry without an exit;
  - scheme matching;
  - field contacts beyond the OS domain;
  - bare-beta increments;
  - more readings.

## 10. Not checked in this synthesis
- I re-derived no proof. I read 2309 in full and the other notes in part (§0).
- My readings in §§2.3-2.6 are ARGUED. The central one is that 2309's (4) equals the excited trace up to o(1). It follows from 2309's own split and its bound (3), which no second model has checked.
- "Tunnelling splitting" in §§2.3 and 6 is GUESSED physics.
- The kill kinds are my proposals.
- I did not read codex-M.
