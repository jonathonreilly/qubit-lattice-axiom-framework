# Wall exercise, FINISH row 2128: bare 4D SU(2) Wilson theory above beta = 7/10

Written by: Anthropic, Claude Fable 5.2 (claude-fable-5-2), one subagent session, effort as set by the caller, 2026-12-03/04.
Skill text: `docs/ai_methodology/skills/exercise/SKILL.md`, `SKILL_FRESHNESS_CHECK.md` and `physics-loop/references/proof-search-governance.md`, read by `git show` from origin/main at 8b11ae2bb95. The lane folder was read in place (no pinned commit).
**Nothing in this file is checked by another model.** The run obeyed the brief: no repository edit, no git write, no subagent, no web search.
Scripts: `ym4d-exercise-fable/<name>` (in the folder `chk6` next to this file). All run with `python3 -I`. All use integers and `fractions`, except one labelled Monte Carlo guide.

Labels: PROVED (written proof or exact computation in this run, one author, not checked), CITED (on file, with row), ARGUED, GUESSED, GUIDE (floats or Monte Carlo; decides nothing). In the skill's words every PROVED here is "argued; proved by Claude Fable, not yet checked".

Replacement made (skill, Framework Refresher Read): this is a standalone proof target. I read `GOAL.md` (contract: computation only as exact, Lean-checkable proof; Monte Carlo never a proof step) and FINISH rules 12 and 13 in place of the framework axiom list.

## What this run did not cover

- No blind check of the plain statement (no fresh agent allowed).
- No live literature search. Literature is from the lane record or recalled, and marked so.
- Read in full: rows 2118, 2120, 2122, 2127 notes; skeleton sections 0a and 0b; FINISH lines 60 to 76 (rules, yardstick, kill kinds); FINISH rows 2108, 2110, 2112, 2114, 2120, 2121, 2122, 2126, 2127 (row text, cut at about 3000 characters). Read in part: row 2116 note (lines 68 to 90 and the lines that define the graph), row 2113 note (first 40 lines and RESULT), row 2121 note (headings, Theorem 2.1 statement, criterion F2a), row 2126 note (RESULT only), `CubicSeed.lean` lines 100 to 175, `GOAL.md` (each line cut at 3000 characters). Not read: check notes 2117 and 2119, rows 2105, 1858, 1985 (their content is used only as cited by rows 2118 and 2120).
- The steps "fresh first" (2 to 4) were not blind: the brief itself lists the failures. I wrote my own reading before I opened rows 2120 to 2127, but I knew their headline numbers.
- Lemma T (step 8) is computed on Z^4. It covers tori with all periods even and >= 22. Smaller tori are not covered.
- The Ihara-Bass relation with an orthogonal connection is CITED from row 1985 (13) through row 2120. I did not re-derive it.
- `library/open-registry.md` was not opened. "Not found" below means not found by the greps named in step 5.
- No Lean. Every exact statement here is a Python integer or rational computation, so under `GOAL.md` each is a "gap (computation specified, not yet formally checked)".

## Status block

- Step 0 (record): done. Record located; open and closed lists written.
- Step 1 (wall, twice): done. No blind check.
- Step 2 (inventory): done, 16 items.
- Step 3 (reason up): done, C1 to C7. Main: the two-colour form is an annealed O(4) spin model with a Haar SO(4) connection; 0.8222 is the tree (Bethe) point of its flat case.
- Step 4 (assumptions): done, 15 rows, ranked.
- Step 5 (compare): done. New in this run: Lemma L (volume-uniform rate 5, with the lamplighter reading), Lemma T (Haar-mean contraction at beta = 1). Found again: the Frohlich-Imbrie architecture and the "spectral edge 2 sqrt 5" idea (both on file as unbuilt ideas).
- Step 6 (filters): done. Filter (i): the lead's suspicion is REFUTED for the rate (Lemma L), but the verdict's scope is corrected. Filter (ii): lesson of 2121 too strong as worded; valid form given. Filter (iii): "restates S2" is a reading; the provable form is Remark N2 of row 2127. Filter (iv): no correction. Row 2113: verdict incomplete against the lane's own record.
- Step 7 (routes): done, 4 routes ranked.
- Step 8 (attempts): done. Four runs. Lemma L proved by hand. Lemma T: PASS at k = 9, 10, 11 (0.9865, 0.6944, 0.4883). Exact zero-mark counts to length 18. Monte Carlo guide: flat exterior looks ordered at beta = 1.
- Step 9 (report): done, below.

---

# REPORT (step 9)

## 1. The wall, in plain words

We study a model of random "link" variables on a four-dimensional grid. A number beta sets how strongly neighbouring links try to agree. For small beta, far-apart regions are nearly independent, and one can prove it by adding up all the ways a disturbance can travel, weighted by how unlikely each way is. That sum is proved to be finite up to beta = 0.70. We want it at beta = 1, because a proof there is the first step inside the range that the mass-gap problem needs. What keeps happening: every proof that was tried bounds the sum by the worst possible surroundings (all neighbours perfectly aligned), and with those surroundings the sum really does blow up between 0.77 and 0.86. Typical surroundings are far from aligned. Getting past the wall means: a proof at beta = 1 that pays for aligned surroundings by their small probability. Evidence so far covers small paths (exact counts) and averages over independent surroundings, not the full model.

(Analogy, marked as such: a rumour spreads through a crowd. It spreads without limit if everyone is credulous. A real crowd is mostly sceptics with rare pockets of credulous people. The old proofs assumed a fully credulous crowd.)

## 2. What the exercise found

1. (PROVED, Lemma L.) Row 2120's growth rate 5 is not a finite-volume effect. Per site, on arbitrarily large tori and on Z^4, the Haar-integrated signed walk traces still grow at rate exactly 5. So do the zero-centre-parity walk counts of row 2118. The cause is rare flat regions (a Lifshitz tail; in other words the parity cover of row 2118 is a lamplighter-type amenable cover). The lead's suspicion in filter (i) is wrong about the rate. The cap 4/5 of the walk method and the value 0.8222 are structural for any series that uses the relaxed node price.
2. (PROVED, exact counts.) The rate 5 sets in only at very large length. The exact number of zero-parity closed words at a node is 0, 24, 4, 360, 2808, 22008, 184724, 1622976 at lengths 4 to 18, against 4, 168, 1428, 29440, ..., 4074316800 for all words. The terms 4 C_m r(1)^m fall by a factor near 1/2 per two steps at lengths 12 to 18 (0.450, 0.452, 0.484, 0.507). The factor rises slowly, as Lemma L says it must. Do not extrapolate it.
3. (ARGUED from definitions and row 2116; identity (4) below is exact.) With the two selected colours integrated, the theory is an O(4) spin model on the 6-regular graph G whose couplings are rotated by independent Haar variables (the complementary links), with the Haar variables averaged inside the partition function (annealed). The flat exterior is the plain ferromagnet. The number 0.8222 is exactly the critical point of that ferromagnet on the tree of degree 6: 5 I_2/I_1 = 1.
4. (GUIDE, Monte Carlo.) On G itself the flat-exterior ferromagnet looks ordered at beta = 0.9 and beta = 1 (squared magnetisation 0.24 at beta = 1 for sides 4, 6, 8, from cold and hot starts) and disordered at 0.7. If so, no bound that is uniform in the complementary links can exist at beta = 1 for the selected pair, in any expansion. This is a belief with a guide, not a theorem.
5. (PROVED, exact computation, Lemma T.) The typical exterior passes where the worst one fails. For independent Haar complementary links, the mean row sum of the 9-step transported walk kernel, times r(1)^9, is at most 0.98647; at 10 steps 0.69439; at 11 steps 0.48826. The flat exterior gives 2 (5 r(1))^k = 10.4, 12.5, 15.0. This is the first proved statement at beta = 1 in which the Haar average over the exterior, not its worst case, gives a contraction. It is a statement about the Haar law of the exterior, not yet about the Gibbs law, and it moves no endpoint.

## 3. Filters corrected

- **Filter (i), row 2120.** Suspected: the rate 5 is a fixed-volume limit and overstates the obstruction. Result: the rate is volume-uniform (Lemma L). The verdict "K3 for the separate signed walk series at beta = 1" is VALID and is now proved in the volume-uniform form. What was too strong is the reading that the complementary Haar integral "has been used and does not help": it does not lower the asymptotic rate, but it lowers every accessible term by many orders of magnitude (finding 2), and its mean-square form contracts at beta = 1 (Lemma T). Valid form of the obstruction: "any series whose terms are single walks with node factor 1 has radius exactly 1/5 after the Haar average, in every volume". What comes back: methods that use the Haar average of the exterior in mean square and treat flat regions separately. Range: beta in (0.8222, 1], shown by Lemma T at 1.
- **Filter (ii), lesson of rows 2120/2121** ("no scheme whose stage 1 needs the selected-pair expansion to converge uniformly in the complementary links can pass 0.8222"). Too strong as worded, in two ways. (a) 0.8222 is the tree value. It is proved for the relaxed-node walk series only. A uniform expansion of another kind is not excluded between 0.8222 and the true critical point of the flat-exterior O(4) model on G (GUIDE: between 0.82 and 0.90). (b) At beta = 1 the lesson holds for a stronger reason (GUIDE): the flat exterior is ordered, so "uniform in the complementary links" is false for the measure itself, not only for an expansion. Valid form: "at beta = 1, with this colour pair, stage 1 must not be uniform in the complementary links; uniform schemes can come back only below about 0.9, where they do not serve the target". The same reading applies to the one-update tests 2108, 2110, 2112 and 2105 SCHUR-LOOP: their kills are K3 as recorded; the class "worst-case exterior" is the common cause, as the lead already noted in row 2112.
- **Row 2113** ("every rigorous criterion found is worst-case"). Incomplete against the lane's own record. `library/gap-direction-fable.md` (Remark G, near line 571) already names rigorous methods for independent disorder with rare bad regions (Frohlich and Imbrie 1984; von Dreifus, Klein and Perez 1995; Bassalygo and Dobrushin 1986; recalled there, not read). Row 2113 does not cite them (search of its text for Griffiths, Imbrie, Bassalygo, Dreifus, disorder, quenched, annealed: zero hits). In the two-colour form the "disorder" is exactly independent before the average (C1 below), which was the stated obstacle in Remark G ("there the disorder is independent; here it is the field itself").
- **Filter (iii), rule 13 (d) on row 2127** ("the density input restates wall S2"). This was my sentence and it is a reading, not a proved equivalence. The provable form is Remark N2 of that note: the density input at beta' implies the discounted rooted sum at beta', so it is not weaker than a rooted-sum bound at the larger coupling beta' > beta. The disposition (no progress under 13 (d)) stands on that form. The words "restates S2" should not be used to steer. Row 2126's "not a strictly weaker input": valid as reported, not re-derived.
- **Filter (iv), smallest torus.** No correction. Row 2120's value holds on every torus and per site in the limit (Lemma L). Row 2122's test is local and the same on every even torus with periods >= 4. Rows 2108 to 2112 state volume independence.
- Row 2114 (curvature): valid as reported (K1 for its input), not re-derived.

## 4. Routes worth doing (at most three)

**R1. Annealed two-colour expansion with a flat-region split.** Believe: (a) outside rare regions where the complementary holonomies are near trivial, the transported walk kernel contracts at beta = 1 (Lemma T shows it in Haar mean at k = 9 to 11); (b) a region with near-trivial holonomies costs more Haar entropy than the O(4) energy it gains, per site, at beta = 1. Cost: one row for the first inequality of (b), then a multi-row build (this is the lane's unbuilt tool "(T-b)"). First test of (a): run, PASS. First test of (b): not run; named in section 7. If it works: full Kotecky-Preiss, or directly the cubic seed, at beta = 1. If (b) fails by exact arithmetic at beta = 1, the two-colour split is priced out and the route needs a different selected set.

**R2. Exact node weights with centre parity (no flat-region split).** Believe: the growth 5 is carried by walks that revisit nodes, and the exact compact node weight 2^n/(n+1)! of row 2127's Lemma W, kept instead of the relaxed price 1, lowers the rate below 1/r(1) = 4.163. Evidence: exact weighted sums to length 18 (rates about 2.5 to 2.7 per step, GUIDE for the asymptote). A heuristic count gives about 2.9 (GUESSED). Cost: a proof needs a bound on a weighted lamplighter return sum; no method is known to me. First test: run (exact weighted sums), no kill. Rank below R1 because no proof route is in sight.

**R3. Push the checked walk method inside its cap.** Not toward beta = 1. The exact marked 9-, 10- and 11-step squared norms (5323077, 37508217, 279669437, upper bounds) are about 80 to 900 times below the constants that row 2118's tail uses (27000 at six steps). They would move the strong endpoint from 7/10 toward, not past, 4/5. Under rule 13 this is the lead's call; I do not propose it as a crux row.

## 5. What not to do next

- No further row that bounds a first-stage expansion uniformly in the complementary links at beta = 1 (filter (ii)).
- No further row on a relaxed-node single-walk series, signed or not, at beta >= 0.8222 (Lemma L).
- Do not read the falling terms of finding 2 as convergence. Lemma L proves they turn around.
- Do not treat Lemma T as a gap lemma. It is about the Haar law.

## 6. The exact price

None found. The wall is not shown equivalent to one statement. What is priced: the relaxed-node walk series (radius exactly 1/5 in every volume, PROVED).

## 7. Work items

**W1. Check request (first, by a model that did not write this; Codex per rule 12 (d)).** Statements to check: Lemma L (section 8.1: the box test vectors, the count of real eigenvalues, the bound of the non-real ones, the constants' independence of the volume); Lemma T (section 8.3: the identity Tr(R_p^T R_q) = tr(.)tr(.), the vanishing for unequal marks, the safe direction of the hash, the period condition >= 22, the symmetry claim for the six arcs, and a replay of `block_rowsum_big.py 9` and `10`); the counts of section 8.2 against row 2118's 0, 24, 4, 360. Files: this report; `ym4d-exercise-fable/graph.py`, `block_rowsum.py`, `block_rowsum_big.py`, `block_rowsum_k11.py`, `zero_mark_words.py`, `symmetry_check.py`. Stop rule: first failing step. Output: a check note in `gates/`.

**W2. Next crux row (the single most promising): the flat-region price at beta = 1.**
Statement (EE). In the two-colour form of rows 2116/2118 at beta = 1 there are delta in (0, pi) and theta < 1 with:
(EE-a) for every finite set X of sites, the Gibbs probability that every 4-cycle of G that meets X has both of its SU(2) holonomies (the X-side and Y-side words of row 2116) within angle delta of the centre with equal signs is at most c^|X|, with c small enough for a Peierls sum in 4D (c <= 1/50 is ample);
(EE-b) for every complementary configuration U in which no 4-cycle of G in a box of side 22 is delta-flat in that sense, r(1)^k times the row sum of the k-step kernel inside the box is at most theta, for some k <= 11.
First falsifier of (EE-a), exact: the chessboard quantity for the event "all complementary links in the delta-ball" is at most p(delta)^n times the flat O(4) partition function per site, with p(delta) = (2 delta - sin 2 delta)/(2 pi) the Haar mass of the ball of angle delta around the identity (density (2/pi) sin^2; p(pi) = 1). Crude count in this run (GUESSED, not a result, nothing exact): one free SU(2) holonomy per site after the gauge freedom, energy gain per site at most (2 I_1(1))^6 = 2.09 times loop corrections, say 2.5; this gives c about 2.5 p(delta), which allows delta up to about 1.0 rad for c < 1/2 and delta near 0.33 rad for c <= 1/50 (twice p if both centre signs count). The row must replace this count by an exact one. First falsifier of (EE-b), exact or guide: abelian constant-flux exteriors with flux angle delta on every 4-cycle (a finite Bloch matrix for rational flux). Kill rule: if for every delta that passes the falsifier of (EE-a) there is a constant-flux exterior with r(1) rho(B_U) >= 1, the split fails with relaxed nodes at beta = 1 (K3), and the repair is R2's exact node weights inside the small-field region.
Files to read: this report, sections 8.1 to 8.3; row 2116 lines 68 to 100; row 2127 Lemma W; `gap-direction-fable.md` Remark G; `gap-brainstorm2-max.md` line 145. Output: `library/gap-flatprice-<model>.md`.

**W3. Reading row (Luna, per the owner rule on new paths).** Primary texts of Frohlich-Imbrie (CMP 96, 1984), Bassalygo-Dobrushin (1986), von Dreifus-Klein-Perez (CMP 170, 1995), Gielis-Maes (1995): exact hypotheses on the disorder (independence, range), what "bad region" must satisfy, and whether an annealed (averaged inside Z) version is stated. Also Pittet and Saloff-Coste on return probabilities on lamplighter groups (the exponent d/(d+2)), for Lemma L's sharp form. All four are recalled here, not read.

Not proposed: a Lean replay of this run's scripts (do it only if W1 passes and W2 uses the numbers); a longer enumeration (length 20 needs about 5 GB in this code and adds one data point to a sequence that Lemma L says cannot be extrapolated); a repair of rows 2108 to 2112 (same class).

---

# THE RUN, IN STEP ORDER

## Step 0. The record

Open now: `GOAL.md`; FINISH rules 12, 13, yardstick; `CubicSeed.lean` line 142 (definition of cubicDefect) and line 154 (the consumer theorem); skeleton 0a and 0b; the statement of rows 2118/2119 (full KP at 7/10).
Closed until step 5 (but known in headline from the brief): rows 2105, 2108, 2110, 2112, 2113, 2114, 2120, 2121, 2122, 2126, 2127 notes; earlier exercises (`library/gap-crux-exercise-r858-max.md`, `gap-exercise-dirzeropoint-opus.md`, not opened in this run).
Literature record: row 2113 and the lane's `library/lit-*.md`. No new search (not allowed here).

## Step 1. The wall, precise version

Target (any one): (T-seed) cubicDefect 1 q n <= (q - 1)/81 for some q >= 256 and even n >= 4, where cubicDefect beta q N = q^4 log Z(N^4) - log Z((qN)^4) (`CubicSeed.lean` 142, 154); (T-KP) the edge-rooted Kotecky-Preiss sum of row 2118 at beta = 1 on a stated torus family; (T-clus) volume-uniform exponential clustering of local gauge-invariant observables at beta = 1. Domain: bare Wilson SU(2), weight exp(beta tr(U_p)/2) per plaquette, periodic tori. Allowed: written proofs and exact computations. Forbidden weakenings: a statement at beta <= 7/10; a statement for a modified measure; a conditional reduction with an unproved input (rule 13 (d)). Not closure: a necessary test that passes; a Monte Carlo result. Currently proved: (T-KP) for 0 < beta <= 7/10 on even tori with periods >= 6 (rows 2118/2119, Codex gpt-6.2-astra, checked by Claude Opus). Deeper wall, quoted from skeleton 0b S2: "A slab stiffness bounds only the nonsinglet wall fraction (by 2H); excited wall singlets exist at every beta > 0 ... no monotone determined only by normalized wall-response data gives a universal cubic exit."

## Step 2. Inventory

| # | Item | Mark | Source | Standing |
|---|---|---|---|---|
| I1 | Wilson weight exp(beta x), x = tr(U_p)/2; character coefficients b_k = (k+1) r_k, r_k = I_(k+1)/I_1 | DEF | row 2118 setup; Sussman and Alpoge with Claude and Codex, GL3/GL4 | cited there |
| I2 | S^3 moments: M_2 = 1/4, M_10 = 21/512 | THM | recomputed exactly, `norm_and_series.py` | PROVED here (recurrence) |
| I3 | Four-colouring of links, one colour per side of each plaquette (Carbon via agy, row 2016; Neon via agy, row 2105); colour formula i xor sum_j (z_j mod 2) J(i xor j) | DEF | row 2116 lines 70 to 76 | implemented in `graph.py` |
| I4 | Selected-link graph G: nodes = links of two colours, one edge per plaquette; simple, bipartite, 6-regular; four adjacent and two parallel neighbours | THM | row 2116 (Codex), checked by row 2117 (Opus) | checked; re-built here, counts agree |
| I5 | With complementary links fixed, each plaquette character is chi_k(g_v A_p g_w^(-1) B_p) | THM | row 2116 line 84 | checked (2117) |
| I6 | Full KP for 0 < beta <= 7/10, even periods >= 6 | THM | rows 2118/2119 | checked by Opus |
| I7 | The positive walk test of rows 2116/2118 cannot pass 4/5 | THM | row 2118 "Falsifier on finite tori" | checked (2119, not read by me) |
| I8 | On each fixed torus, lim |int Tr(B_U^(2j)) dU|^(1/2j) = 5; test value 5 r(beta); beta_* in (0.822, 0.8226) | THM | row 2120 (Codex) | argued; FINISH row 2120 records a lead float recomputation and a Lean replay of the arithmetic, no cross-provider check of the proof |
| I9 | Pencil: eigenvalues s != +-1 of B_U solve s^2 - s lambda + 5 = 0 with lambda an eigenvalue of the symmetric A_U, and conversely | THM | row 1985 (13), check 1987, as quoted in row 2120 | cited; not re-read |
| I10 | Lemma W: for labels in {0, 1} the selected integral is a sum over pairings with node weights 1/(n_v+1)! and loop factors tr_4(holonomy); the flat exterior is maximal | THM | row 2127 (Claude Fable) | argued; unchecked |
| I11 | Scalar per-face queue fails at beta = 1 by 0.4 percent (necessary test) | THM | row 2122 (Codex) | argued; unchecked |
| I12 | Zero-parity closed words at a node: 0, 24, 4, <= 744 (360 on 6^4) at lengths 4 to 10 | THM | row 2118 | checked (2119); reproduced here on Z^4 |
| I13 | Cube: every elementary 3-cube's selected integral is constant in the complementary links; cube term 4 r_1^6 | THM | rows 2109/2117; Carbon row 2121 (2.3) | cited |
| I14 | Nearest models: 4D Z_2 gauge theory has a transition at tanh(beta) = sqrt 2 - 1; 4D U(1) fails the one-update tests at 1/2 (row 2110) | BELIEF / CITED | recalled; row 2110 | Z_2 value recalled, used in no proof |
| I15 | 4D SU(2) Wilson has no bulk transition; beta = 1 here is deep in strong coupling (crossover near 2.2 in this convention) | BELIEF | numerics, recalled | used in no proof |
| I16 | Consumer: (T-seed) at one coupling gives NeutralPhysicalSeed on the cube of side 2qn | THM | `CubicSeed.lean` 152 to 166 | Lean file read; kernel replay not done by me |

The wall sits in SUPPLIED parts: the choice of expansion (walks on G), the relaxed node price, and the worst-case treatment of the complementary links. None of these is in the target.

## Step 3. Reasoning up from the inventory

- **C1 (ARGUED from I3 to I5; exact).** For k = 1, chi_1(g_v A g_w^(-1) B) = 2 <x_v, R_p x_w> with x in S^3 and R_p in SO(4) the map y -> B^(-1) y A^(-1) (row 2120 writes it this way). So for fixed complementary links U the selected links are an O(4)-type spin system on G with rotated couplings, and
 (4) Z = E_U [ Z_sel(U) ], with E_U the product Haar measure on the complementary links.
 The complementary links are independent before the average. The theory is an annealed disordered spin model. Nothing is approximated.
- **C2 (ARGUED; three lines).** At U = identity the model is the ferromagnetic O(4) model on G, weight exp(beta x_v . x_w) per edge. On the tree of degree 6 the message recursion nu(x) proportional to (int exp(beta x.y) nu(y) dy)^5, linearised at the uniform message in the first harmonic, has multiplier 5 times (int y_1 exp(beta y_1) dy / int exp(beta y_1) dy) = 5 I_2(beta)/I_1(beta) = 5 r(beta). So row 2120's beta_* (5 r = 1) is the tree critical point of the flat exterior. `norm_and_series.py` re-certifies 5 r(0.822) < 1 < 5 r(0.8226) (exact rationals).
- **C3 (ARGUED from I7, I8).** A proof at beta = 1 must contain a step that fails for the flat exterior with relaxed nodes. So it must use at least one of: the Haar average over complementary links beyond centre parity; the compactness of the spins (exact node weights); a different expansion.
- **C4 (smallest object).** The k-step kernel T_fg(U) = sum over non-backtracking k-step arc paths f -> g of the transports, and its Haar second moment. E ||T_fg||_HS^2 = sum over ordered path pairs of E Tr(R_p^T R_q). A pair with different centre-parity marks has mean zero. So the second moment is at most 4 times the number of equal-mark pairs, an integer that can be enumerated. This is the toy in which the wall can be tested in minutes. Built in step 8.3.
- **C5 (mechanisms).** Three could make the target true at 1: (a) cancellation between transports on typical exteriors; (b) rarity of coherent regions under the Gibbs law; (c) compactness in coherent regions. The failed rows used none of (a) to (c) beyond parity. The target can fail in this representation only through (b): if coherent regions were not rare. I15 says they are.
- **C6 (requirement).** (T-seed) needs only that the finite-size correction of log Z is small at one pair of sides. Full KP is sufficient, not necessary. Volume-uniform absolute convergence of a walk series is a requirement of the method.
- **C7 (price).** Not derivable here. The missing input is a bound of type (b): an energy-entropy inequality for coherent regions at beta = 1.

## Step 4. Assumptions

| ID | Assumption | Where | Needed or habit | If wrong or dropped | Easier? | Check |
|---|---|---|---|---|---|---|
| a1 | Target at exactly beta = 1 | brief, rows 2108 on | habit (any beta > 7/10 moves the endpoint; the band needs more) | a row at 0.85 could close by a uniform method | yes, off the path | none |
| a2 | (T-KP) is the form to prove | rows 2116 on | method | (T-seed) needs less (C6) | maybe | none known |
| b1 | Two selected colours (pairs {0,1} or {2,3}) | row 2116 | method | one colour: selected links conditionally independent, no expansion needed, but the exterior then carries everything (rows 2108 to 2112 fail) | no | on file |
| b2 | Polymers are edge-connected plaquette supports | row 2118 | method | cells or blocks as polymers keep cancellations between supports | yes | none |
| c1 | Relaxed node price: prod 1/(s_v+1)! <= 2^(-K) | row 2116 line 92 | habit of the method | exact weights damp revisits (R2) | yes | step 8.2, weighted sums |
| c2 | Complementary Haar integral used only through centre parity | row 2118 | method | full Haar second moment contracts in mean (Lemma T) | yes | step 8.3, PASS |
| c3 | Absolute values taken at fixed complementary links (worst case), then integrated | rows 2116/2118, 2121 Theorem 2.1 | method | annealed bounds (average first) | yes | step 8.3 |
| c4 | "Rate at fixed volume as length -> infinity" is the right test quantity | row 2120 | method | if volume-dependent, the kill would be an artefact | no: Lemma L shows it is volume-uniform | step 8.1 |
| d1 | "Fails for the flat exterior" discards a method | rows 2108 to 2121 | discard test | valid only for tools that are uniform in the exterior | yes | step 6 |
| d2 | "Rule 13 (d): restates the wall" | rows 2126, 2127 | discard test | a reduction to a strictly different open statement would be kept | yes | step 6 |
| d3 | Necessary tests on the smallest torus | rows 2108 to 2122 | discard test | volume-dependent tests could mislead | no | step 6 (iv) |
| e1 | Typical exteriors are far from flat at beta = 1 | I15 | belief | if false the target is false in this form | n/a | Lemma T is the Haar version |
| e2 | The flat-exterior O(4) model on G is ordered at beta = 1 | step 8.4 | belief with guide | if disordered, uniform methods come back at 1 | yes | GUIDE only |
| f1 | No reformulation rows (13 (d)); two rounds per line (13 (c)) | FINISH | owner rule | not questioned here | - | - |
| f2 | Monte Carlo never a proof step | GOAL.md | owner rule | obeyed | - | - |

Ranking (largest change first): c3, c2, c1, b2, d1. One line each: c3/c2: average the exterior before taking absolute values, in mean square; c1: keep 1/(n+1)! at revisited nodes; b2: use spatial cells as polymers so that different paths in one cell can cancel; d1: apply the flat-exterior test only to tools that are uniform in the exterior. None changes an owner decision; all stay inside rule 13 if each row names one inequality.

## Step 5. Comparison with the earlier work

| Item | In the earlier work? | Where | Search scope for "new" |
|---|---|---|---|
| C1 annealed disordered O(4) form | partly: row 2120 writes x^t R x; row 2127 Lemma W; row 2121 "effective model". The words "annealed, independent Haar disorder" for the two-colour form: not found | 2120, 2127 | grep of `library/` and FINISH for "annealed" near two-colour terms, "gauge glass", "disorder" in the 2116 to 2127 notes |
| C2 0.8222 = tree point of the flat O(4) model | not found | - | grep "Bethe" in `library/` (8 files, all on other objects) and FINISH (2 hits, other rows) |
| C3 | yes | row 2112 lead note; row 2113's question | - |
| C4 second moment = equal-mark pair count | partly: row 2118's D*_r is the same integer for r <= 6, used as a worst-case Cauchy-Schwarz constant, not as a Haar mean | 2118 | grep "second moment", "equal mark" in `library/` |
| Spectral edge about 2 sqrt 5 for Haar exteriors | yes, as an unchecked idea and as measured values 4.32 to 4.47 for another layer model | `gap-brainstorm-max.md` L278 (idea 2); `gap-direction-fable.md` L566 | - |
| Rare flat regions paid by probability (Frohlich-Imbrie) | yes, as the unbuilt tool (T-b) | `gap-direction-fable.md` Remark G; `gap-brainstorm2-max.md` L145 (chessboard for relative flatness) | - |
| Lifshitz tail | yes for the adjoint loop (rows 1532/1543) | `gap-mech-selective-fact-astra62-check-opus.md` | - |
| Lemma L (volume-uniform rate 5; lamplighter reading) | not found | - | grep "lamplighter" (0 hits in `library/` and FINISH); row 2120 proves the fixed-volume form only |
| Lemma T at k = 9, 10, 11 | not found | - | as for C4 |

Fresh pass added: C2, Lemma L, Lemma T, the exact counts to length 18. Found again: the Frohlich-Imbrie architecture, the chessboard idea, the spectral-edge idea. Credit: Claude Fable (row 1858 line, `gap-direction-fable.md`), the brainstorm notes' authors as filed, Codex rows 1985, 2116, 2118, 2120.

## Step 6. The blockage

### 6a. Set-aside methods

| # | Method (author) | Reason given | Where | Kind |
|---|---|---|---|---|
| 1 | One-link marked-plaquette update (Codex, 2108) | Walsh norm K(1) = 1.26; passes below 0.7734 | FINISH 2190, read first-hand | fails a test (worst exterior) |
| 2 | Four-link update (Carbon via agy, 2110) | K(1) = 1.62; below 0.8610 | FINISH 2192 | fails a test |
| 3 | Ordered two-draw update (Codex, 2112) | K(1) = 1.21; below 0.8446 | FINISH 2194 | fails a test |
| 4 | SCHUR-LOOP (Neon via agy, 2105) | l1 loop norm charges an unphysical lobe; fails by 5.5 percent at 1/2 | kill-kinds paragraph (digest) | fails a test |
| 5 | Two-colour positive walks (Codex, 2116/2118) | 5^m growth; cap 4/5 | 2118 | needs a small number |
| 6 | Signed first-harmonic walk series (Codex, 2120) | rate 5 after Haar; 5 r(1) > 1 | 2120 | fails a test |
| 7 | Two-colour decimation (Carbon via agy, 2121) | own criterion F2a decided by 2120 | FINISH 2203; note read in part | fails a test |
| 8 | Scalar face queue on site tensors (Codex, 2122) | necessary test 1.004 at 1 | 2122 | fails a test |
| 9 | Branch repair (Claude Opus, 2126) | recursion cannot close above 13/25; reduction not weaker | FINISH 2213 | open premise |
| 10 | Normalisation bound, Lemma N (Claude Fable, 2127) | no density supplier; "restates S2" | 2127 | open premise |
| 11 | Bakry-Emery curvature (2114; rows 812/815) | curvature 1 - 8 beta_W < 0 above 1/8 | FINISH 2196 | fails a test (K1 for its input) |
| 12 | Typical-boundary literature (Luna, 2113) | every criterion found is worst-case | 2113 RESULT | other setting / unverified |

### 6b. First principles on the blockage

A tool here must bound a sum over connected objects through a link by a number below the KP budget, at r(1) = 0.2402. The objects have entropy 5 per step if nothing but connectivity is used. So a tool must remove a factor 5 r(1) = 1.201 per step, about 17 percent, from the entropy. The properties that can do it: Haar orthogonality at the complementary links beyond parity; compactness; or geometry (closed surfaces are fewer than walks). **Blockage in one sentence: every tool that was tried either bounds the complementary links by their worst case or uses them only through a Z_2 parity, and both leave the entropy at exactly 5.**

### 6c. The discard tests in logical form

| Test (model M') | Class K | Exact T that fails in M' | How known | What a tool must use | Binds from |
|---|---|---|---|---|---|
| Flat exterior, relaxed nodes (free matrix series) | series with node factor 1, uniform in U | sum_m r^m (B_U^m)_ff finite | THM: row 2120; Lemma L (volume-uniform) | not be uniform in U, or not relax nodes | beta >= beta_* in (0.822, 0.8226) |
| Flat exterior, true spins (O(4) ferromagnet on G) | any bound uniform in U for the selected pair | uniform exponential clustering of selected links | BELIEF with GUIDE (step 8.4); the tree value is a theorem only for the tree | not be uniform in U | from beta_c(G), GUIDE: in (0.82, 0.90) |
| Parity cover (lamplighter) | single-walk counts with zero mark | count of zero-mark words <= C mu^m with mu < 5 | THM: Lemma L, corollary | exact node weights, or a spatial (cell) form | all beta > 4/5 for the 2118 scheme |
| One-update worst exterior (2108, 2110, 2112) | strict absolute contraction of one update, sup over exterior | K < 1 | THM (rows; exact values) | average over the exterior | 0.7734, 0.8610, 0.8446 |
| 4D U(1) (row 2110: fails at 1/2) | group-blind one-update tests | same | CITED | the group | - |

A pass is no support: Lemma T passing says only that a proof of typical contraction may use the Haar second moment.

### 6d. Verdicts re-judged

| # | The verdict assumes | Valid in the corrected form? | What comes back, where |
|---|---|---|---|
| 1 to 4 | a tool needs sup over the exterior of one update | valid only in range: K3 for that style. As a class statement ("pointwise worst-case style") valid; for the two-colour pair it is K1-like at beta = 1 if e2 holds (GUIDE) | nothing at 1; uniform tools below about 0.9, off the path |
| 5 | walks with node factor 1 and parity only | valid, and sharpened: the cap is the amenability of the parity cover (Lemma L) | improved constants inside the cap (R3), off the path to 1 |
| 6 | the separate series must converge, any volume | valid (now volume-uniform). The inference "the Haar integral does not help" is too strong | mean-square Haar methods, at beta in (0.8222, 1] (Lemma T) |
| 7 | stage 1 uniform in U | valid for that form; the lesson drawn is too strong as worded (section 3) | decimation with a non-uniform stage 1 (R1) |
| 8 | one scalar factor per arrived face | valid as reported; not re-derived. Note (ARGUED): the test keeps only simple-cycle completions and drops positive terms, so it is optimistic; the style's true threshold is lower than 0.9986 (the lead says the same in FINISH row 2122) | nothing |
| 9 | - | valid as reported; not re-derived | - |
| 10 | the density input has no supplier | valid in the form of Remark N2; "restates S2" is a reading | nothing new; (DM) stays the reopen condition |
| 11 | - | valid as reported (K1 for the input) | - |
| 12 | the survey is complete | too strong: omits the rare-bad-region literature that the lane itself names | reading row W3 |

The corrected verdicts 6, 7 and 12 are on the path of the target. 5 is off it.

## Step 7. Routes

Target contract (proof-search governance): as in step 1. Completion witness: a written proof of (T-seed), (T-KP) or (T-clus) at a named beta > 7/10 with exact finite inputs.

| Rank | Route | Family (object, mechanism, terminal obligation) | Assumption changed | Must believe | Terminal obligation vs target | Kill verdict | Cost | First artifact | Stop/reopen |
|---|---|---|---|---|---|---|---|---|---|
| 1 | R1 annealed split | (two-colour O(4) form with Haar connection; mean-square cancellation plus Peierls bound for flat regions; inequality (EE)) | c2, c3, d1 | (EE-a) and (EE-b) at one delta | unknown/comparable: (EE) is not shown to give (T-KP); the combination step (cells, dependence) is unwritten | wounded: gap = the combination step and (EE-a) under the Gibbs law | W2: one row; full build: many | Lemma T (done) | stop if W2's falsifiers leave no delta |
| 2 | R2 exact node weights | (weighted zero-mark walks; compactness; bound on a weighted lamplighter return sum) | c1 | weighted rate < 4.07 | unknown; no proof mechanism | wounded: no method for the terminal bound | unknown | weighted sums to 18 (done) | reopen if a method for the return sum appears |
| 3 | R3 push inside the cap | (2118's scheme; better constants; same) | none | - | weaker than target (beta < 4/5) | survives, off the path | one Codex row | exact D* values (done) | lead's call under rule 13 |
| 4 | Uniform stage 1 with a better expansion | (flat O(4) model on G; loop-corrected expansion; uniform convergence) | - | beta_c(G) > 1 | - | dead at 1 if e2 holds (GUIDE only; so formally "wounded") | - | Monte Carlo guide (done) | reopen only below 0.9 |

Misframing pass (required by the skill): the claim "the wall is the entropy 5 of walks" is a misframing in this sense: 5 is the entropy of a tree, and the object is an annealed spin model whose worst case is ordered. The question that replaces "can a walk series converge at 1?" is "is a flat region paid by its Haar entropy at beta = 1?" Evidence: Lemma L (the series cannot converge), Lemma T (the mean-square version contracts), the guide of 8.4. This is checked evidence for the first half only; the replacing question (EE) is open. So I claim a corrected filter, not a proved misframing.

Outside lens (statistical mechanics of disordered systems): Griffiths regions. In a diluted or randomly frustrated magnet between the critical point of the pure system and that of the disordered system, expansions uniform in the disorder diverge, and rigorous proofs treat rare ordered regions by their probability (recalled: Frohlich-Imbrie; Bassalygo-Dobrushin; von Dreifus-Klein-Perez). Maps to the repo: yes through (4). Does not map: here the average is inside Z (annealed), which should be easier, and the "disorder" law after the average is the Gibbs law, not Haar. Import risk: none taken; nothing is used as a proof step.

Lenses used: probability and large deviations (Lifshitz tail; lamplighter return probability exp(-c m^(d/(d+2))), recalled from Varopoulos and Pittet-Saloff-Coste; here d = 4 gives m^(2/3), consistent with the box count in Lemma L's proof, GUESSED as the sharp form); spectral graph theory (Ihara-Bass pencil, CITED); combinatorics (exact enumeration). Considered and empty in this run: representation theory beyond I10 (row 2122 uses it); topology and cohomology (the mark is a Z_2 cochain; nothing more found); convexity (row 2114 closed it); categories, operator algebras, number theory, logic: nothing.

## Step 8. Real attempts

Registry search before each: `library/open-registry.md` was not opened in this run (not covered). The searches of step 5 found no row that holds Lemma L or Lemma T.

### 8.1 Lemma L (PROVED by hand; inputs I8, I9 cited). Volume-uniform rate 5

Notation of row 2120: V selected nodes, B_U the transported non-backtracking operator (real dimension 24V), A_U the symmetric transported adjacency.

**Lemma L.** For every s < 5 there are kappa > 0 and L_0 such that for every even torus with all periods >= L_0 and every even m,
 (1/V) int Tr(B_U^m) dU >= kappa s^m - 24 (sqrt 5)^m.
Hence the per-node coefficients c_m = lim over large tori of (1/V) int Tr(B_U^m) dU (constant once the periods exceed m) satisfy lim sup c_m^(1/m) = 5, and so does the number C_m of zero-mark closed words at a node, because |int Tr(R_w) dU| <= 4 and the integral vanishes unless the mark is zero (C_m >= c_m/4).

Proof. Fix s in (sqrt 5, 5), put lambda = s + 5/s < 6. (i) Box test vectors. For a lattice box Q of side l let psi_Q be the indicator of the selected links with both ends in Q, tensored with a fixed unit vector e of R^4. Each node of Q has 6 neighbours, and the number of node pairs (v in Q, w not in Q, v ~ w) is at most c l^3, while Q has at least l^4 nodes (c absolute; a neighbour shares a plaquette, so only nodes within one lattice step of the boundary count). If every transport on an edge inside Q satisfies ||R_a - 1|| <= eps, then <psi_Q, A_U psi_Q>/<psi_Q, psi_Q> >= (1 - eps)(6 - c/l). Choose l and eps with (1 - eps)(6 - c/l) > lambda. (ii) Probability. The event G_Q "all complementary links of plaquettes inside Q lie within a fixed small ball around the identity" forces ||R_a - 1|| <= eps and has Haar probability p = p(l, eps) > 0, the same for every Q and every volume. (iii) Many boxes. Place disjoint boxes with gaps of two lattice steps: at least K >= floor(L/(l+2))^4 boxes on a torus of periods >= L >= l + 2, so K >= V/(2 (2l+4)^4). No edge of G joins two boxes, so the vectors psi_Q have disjoint supports and <psi_Q, A_U psi_Q'> = 0 for Q != Q'. By the min-max principle A_U has at least N(U) eigenvalues >= lambda, with N(U) the number of boxes where G_Q holds. (iv) Real eigenvalues of B_U. By I9, each eigenvalue lambda' >= lambda of A_U, with eigenvector x, gives the real eigenvalue s' = (lambda' + sqrt(lambda'^2 - 20))/2 >= s of B_U, and independent x give independent eigenvectors of B_U (the standard arc vector f_(vw) = s' R_(vw) x_w - x_v; ARGUED, this multiplicity step is not quoted from row 1985). (v) Trace. For even m every real eigenvalue contributes >= 0 and every non-real one has modulus sqrt 5 (I9), so Tr(B_U^m) >= N(U) s^m - 24 V (sqrt 5)^m. (vi) Mean. E N(U) = K p. Divide by V: kappa = p/(2 (2l+4)^4). The upper bound c_m <= 24 * 5^m is row 2120's. QED

Reading. Row 2120's lower bound used one neighbourhood of the globally flat field, with probability p_s that shrinks with the volume. That was the lead's worry. The proof above uses local flat boxes, whose number grows with the volume. So the obstruction is volume-uniform. On the path of the target: it closes the question "is 2120 a finite-volume artefact?" with "no".

### 8.2 Exact zero-mark counts (PROVED, exact enumeration). `zero_mark_words.py`, output `zero_mark_words.out`

No pass or fail reading was fixed before this run; it is an enumeration, with one normalisation fixed in advance: the counts at lengths 4 to 10 must equal row 2118's 0, 24, 4, 360. They do. The all-word counts 4, 168, 1428 agree with row 2118's 4, 170, 1428 on 6^4 up to the two words that wind around the 6-torus. Method: G built on Z^4 from the colour formula; half-paths met in the middle on (endpoint, 128-bit linear hash of the mark); every candidate re-checked with the exact mark (the run asserts it).

| m | all closed NB words at a node | zero mark C_m | zero mark, node-simple | zero mark, root visited once | W_m (exact node weights) | 4 C_m r(1)^m | ratio |
|---|---:|---:|---:|---:|---:|---:|---:|
| 4 | 4 | 0 | 0 | 0 | 0 | 0 | |
| 6 | 168 | 24 | 24 | 24 | 24 | 1.84e-2 | |
| 8 | 1428 | 4 | 0 | 0 | 64/81 | 1.77e-4 | |
| 10 | 29440 | 360 | 360 | 360 | 360 | 9.20e-4 | |
| 12 | 536620 | 2808 | 192 | 1936 | 369344/243 = 1519.9 | 4.14e-4 | 0.450 |
| 14 | 10214792 | 22008 | 6328 | 16568 | 3031336/243 = 12474.6 | 1.87e-4 | 0.452 |
| 16 | 201791412 | 184724 | 6624 | 125088 | 430532896/5625 = 76539.2 | 9.07e-5 | 0.484 |
| 18 | 4074316800 | 1622976 | 125496 | 1055992 | 401743856/729 = 551089.0 | 4.60e-5 | 0.507 |

W_m is the sum over zero-mark words of prod_v 2^(n_v)/(n_v+1)!, n_v the number of visits to node v (the relative node weight of row 2127's Lemma W; for a word that also repeats a plaquette the Bessel coefficient changes too, so W_m is a GUIDE to the weighted sector, not an exact physical coefficient). The 24 words at length 6 are the hexagons of the 12 cubes through a link, in both directions (I13: each has Tr = 4 identically).
Answer to the brief's question "what is the correct volume-uniform growth rate, and can it be computed exactly on small cases": the asymptotic rate is 5 (Lemma L). The small cases are computed exactly above and are far below it: C_m^(1/m) = 1.70, 1.19, 1.80, 1.94, 2.04, 2.13, 2.21 at m = 6 to 18, against 2.35 to 3.42 for all words. Moved the wall: no. It shows where the growth 5 lives (long words that revisit a region), and it gives exact inputs for R3.

### 8.3 Lemma T (PROVED by exact computation; unchecked). `block_rowsum.py`, `block_rowsum_big.py`, `block_rowsum_k11.py`, `symmetry_check.py`

Pass and fail reading, fixed in the script source before the first run: PASS at k if 2 S_k r(1)^k < 1 by exact rational comparison, with r(1) replaced by a rational upper bound. A pass proves the stated Haar-mean bound and nothing about the Gibbs law. A fail at all computed k would have meant "typical contraction not shown at accessible k".

Definitions. For arcs f, g of G and complementary links U, T_fg(U) = sum over k-step non-backtracking arc paths p from f to g of R_p(U), a real 4 by 4 matrix (the fg block of B_U^k). R_p is the map y -> a_p y b_p on quaternions, with a_p, b_p words in the complementary links.

**Lemma T.** On Z^4, and on every torus with all periods even and >= 22, for product Haar measure on the complementary links and every arc f:
 E sum_g ||T_fg(U)||_HS <= 2 S_k(f), S_k(f) = sum_g sqrt(Z_fg), Z_fg = number of ordered pairs of k-step paths f -> g with equal mark,
and 2 S_k(f) r(1)^k <= 0.98647, 0.69439, 0.48826 for k = 9, 10, 11 (adjacent first arc; 0.97256, 0.68533, 0.48233 for a parallel first arc).

Proof. Tr(R_p^T R_q) is the trace of y -> (a_p^(-1) a_q) y (b_q b_p^(-1)), which is tr(a_p^(-1) a_q) tr(b_q b_p^(-1)) (fundamental traces; value 4 at p = q). Replace one complementary link variable h by -h (Haar-invariant): the product changes by (-1)^(number of occurrences of h in the four words), which is the sum of the marks of p and q at h. So the mean vanishes unless the marks agree, and its modulus is at most 4. Hence E ||T_fg||_HS^2 <= 4 Z_fg, and E ||T_fg||_HS <= 2 sqrt(Z_fg) by Cauchy-Schwarz. The integers Z_fg are enumerated by a layer-by-layer count over (arc, mark). Marks are compared through an XOR-linear 128-bit hash; equal marks have equal hashes, so the hashed Z is >= the true Z and the printed S is an upper bound (safe direction). For k <= 6 the script also carries exact marks and asserts equality. sqrt is rounded up at 10^-6. r(1) is bracketed by the continued fraction R_i = beta/(2i + 2 + beta R_(i+1)) started at 0 < R_14 < beta/30 (width below 10^-31). Periods >= 22 make the ball of radius 10 around f embed in the torus, so the counts are those of Z^4. Root independence: `symmetry_check.py` at k = 6 over all 64 link classes and both colour pairs gives exactly two classes of first arcs (256 adjacent, 128 parallel), as row 2116 proves for 6^4; at k = 7 the six arcs of one root again fall in these two classes. For k >= 8 one arc of each class was run (symmetry: CITED from row 2116, checked here to k = 7). QED

| k | endpoints (adj.) | sum_g Z_fg (adj.; par.) | 2 S_k (adj.) | (2 S_k)^(1/k) | 2 S_k r(1)^k (adj.; par.) | flat exterior 2 (5 r)^k |
|---|---:|---:|---:|---:|---:|---:|
| 4 | 419 | 689; 689 | 1030.6 | 5.666 | 3.430; 3.396 | 4.16 |
| 6 | 2672 | 21481; 21513 | 13085.2 | 4.854 | 2.513; 2.468 | 6.00 |
| 7 | 5471 | 127893; 128253 | 41331.1 | 4.565 | 1.906; 1.874 | 7.21 |
| 8 | 10189 | 800449; 803681 | 125270.0 | 4.337 | 1.388; 1.367 | 8.65 |
| 9 | 17456 | 5299765; 5323077 | 370705.4 | 4.157 | **0.98647; 0.97256** | 10.39 |
| 10 | 28094 | 37293593; 37508217 | 1086395.9 | 4.014 | **0.69439; 0.68533** | 12.48 |
| 11 | 42905 | 277767469; 279669437 | 3180346.0 | 3.901 | **0.48826; 0.48233** | 14.99 |

Cross-check of normalisation: the parallel value 21513 at k = 6 is the number row 2118's own diagnostic reports ("21513 for the largest marked six-step squared norm"), from different code.
Result against the pre-registered reading: PASS at k = 9, 10, 11. Direction (rule 12 (h)): 2 S_k is an upper bound for the Haar mean, so the pass is a proof of the mean bound. It is not a bound on the supremum over U (that is 2 * 5^k) and not a bound under the Gibbs law. By Lemma L's mechanism 2 S_k r^k cannot tend to zero for the relaxed kernel as k -> infinity; the table shows the range where it falls.
On the path of the target: yes, as the first test of R1. It moved the wall in this sense: "the complementary Haar average does not help at beta = 1" is now refuted in mean square.

### 8.4 Monte Carlo guide for the flat exterior (GUIDE; decides nothing). `mc_o4_flat_guide.py`, output `mc_o4_flat_guide.out`

Reading fixed in the script before the run: ORDERED-LOOKING at beta if the squared magnetisation stays above 0.05 for sides 4, 6, 8 from both starts; DISORDERED-LOOKING if N <m^2> changes by less than a factor 2 from side 6 to side 8. Heat bath, pure Python, 160 to 400 sweeps, second half measured, one seed.

| beta | side 4 (cold; hot) | side 6 | side 8 | reading |
|---|---|---|---|---|
| 0.7 | 0.0175; 0.0139 | 0.0036; 0.0034 | 0.0009; 0.0009 | disordered-looking (N <m^2> = 9.4, 8.9 -> 7.7, 7.4) |
| 0.8222 | 0.047; 0.058 | 0.019; 0.014 | 0.0023; 0.0065 | neither (starts disagree; near critical or not equilibrated) |
| 0.9 | 0.132; 0.129 | 0.114; 0.115 | 0.102; 0.099 | ordered-looking |
| 1.0 | 0.261; 0.256 | 0.245; 0.249 | 0.237; 0.241 | ordered-looking |

Limits: short runs, one seed, no error bars, sides <= 8. It supports belief e2 and nothing else. An adversarial check by another model was not run (no subagents); under the skill this failure reading of uniform methods at beta = 1 stays a belief until checked.

### 8.5 By-product for row 2118's line (not a crux result)

The exact (upper-bound) values of row 2118's D*_r for r = 9, 10, 11 are 5323077, 37508217, 279669437 (parallel first arc, the larger class). Row 2118 used D*_6 <= 27000 and the tail 27000 * 5^(m-12). The same Cauchy-Schwarz split at r = 11 gives the tail 279669437 * 5^(m-22), smaller by the factor 27000 * 5^10/279669437, about 943. With the exact C_m to m = 18 this would raise the endpoint of that method inside (7/10, 4/5). Not done here.

## Appendix: approach registry

| Family | Object | Mechanism | Terminal obligation | Strength vs target | Status | Evidence | Reopen |
|---|---|---|---|---|---|---|---|
| F1 walks, relaxed nodes, parity | closed NB walks on G | counting | rooted sum with rate 5 | weaker (beta < 4/5) | blocked-local (cap proved; Lemma L) | 2118, 2120, 8.1 | none above 4/5 |
| F2 one-update worst exterior | conditional update | sup-norm contraction | K < 1 uniformly | unknown | blocked-local (0.77 to 0.86) | 2108 to 2112 | below 0.9 only |
| F3 annealed split (R1) | O(4) form with Haar connection | mean-square cancellation + Peierls for flat regions | (EE) and a combination step | unknown/comparable | active | Lemma T | - |
| F4 exact node weights (R2) | weighted zero-mark walks | compactness | weighted return-sum bound | unknown | provisional | 8.2 | a method for the bound |
| F5 site tensors (2122) | spin-foam vertex tensors | Cauchy-Schwarz across sites | queue inequality | unknown | blocked-local | 2122 | a non-scalar queue weight |
| F6 normalisation bound (2127) | positive majorant gas | probability for count | density (DM) | not weaker (Remark N2) | blocked-equivalent in that sense | 2127 | (DM) |

Assumptions most likely wrong: c3, c2 (shown removable in mean square). Most expensive if wrong: e1 (then the target is false in this form), e2 (then uniform methods were dropped too early). Literature proofs worth translating: Frohlich-Imbrie and Bassalygo-Dobrushin (W3).

Strong-word check: "exactly 5" rests on Lemma L plus row 2120's upper bound; "first proved statement" in finding 5 is limited by my searches of step 5 (grep scope stated there), so read it as "none found on file"; "PROVED" everywhere means one author, exact arithmetic or written proof, not checked.

RESULT: success conditions met: (1) a corrected filter, with checked-by-author evidence only: filter (i) is answered by proof (Lemma L, PROVED unchecked: row 2120's rate 5 is volume-uniform, so the kill stands and the walk cap is structural), and the lesson drawn from 2120/2121 and row 2113's verdict are narrowed to their valid forms; (2) a route with its first test actually run: Lemma T (PROVED by exact computation, unchecked): under Haar complementary links the mean k-step kernel row sum times r(1)^k is <= 0.98647, 0.69439, 0.48826 at k = 9, 10, 11, where the flat exterior gives 10.4, 12.5, 15.0. No exact price, no proved misframing, no gap statement above 7/10; the yardstick does not move. Stays open: the Gibbs-law price of flat regions and the step that combines it with Lemma T. Single most promising next row: the flat-region price (EE) at beta = 1 (work item W2): named inequality (EE-a) "Gibbs probability that every 4-cycle of G meeting X is delta-flat <= c^|X|" with (EE-b) "delta-rough exteriors contract: r(1)^k row sum <= theta < 1 for some k <= 11"; first falsifier: constant-flux exteriors at the largest delta allowed by the exact entropy-energy count p(delta) times the flat O(4) gain, kill if some such exterior has r(1) rho(B_U) >= 1.
