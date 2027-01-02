# Wall exercise on the whole YM4D situation (FINISH row 2354)

## Header

- **Who wrote this.** Claude Fable (Anthropic), exact model id `claude-fable-5-2`, at max reasoning effort, running as a laptop subagent for FINISH row 2354. One session. No subagents (`--subagents 0`): every "pass" in step 7 is a context-isolated pass by this same model, so no pass is an independent referee.
- **Record revision.** `~/ym4d-lead/clone`, branch `lead-wmix`, commit `6d7244d1ce0ec801626ecf19608f6553f8ee50a6` (2026-12-08 20:22 -0500). The record is read only for this run.
- **Date.** Started 2026-12-08 20:24 EST. Time limit 8 hours. Ended 2026-12-08 about 22:30 EST (the last edits are dated in the text).
- **Skill revision.** `ym4d-exercise-1208/EXERCISE_SKILL.md` (703 lines; the brief says it is a byte copy of `docs/ai_methodology/skills/exercise/SKILL.md` at `origin/main` `8b11ae2bb95e`; I did not re-derive that hash) and `ym4d-exercise-1208/PROOF_SEARCH_GOVERNANCE.md` (126 lines). Both read in full before step 0.
- **Framework refresher replacement.** This is a standalone proof target. Its contract `GOAL.md` reads no framework axiom or primitive. Per the skill ("Framework Refresher Read", last paragraph) I read `GOAL.md` and the rules of `FINISH.md` lines 1 to 80 in place of the framework list. This replacement was made.
- **Nothing in this file is checked by another model.** Every statement of this run is `argued`, `argued counterexample`, `guide`, `reading` or `open` (skill marks), and the process appendix labels PROVED / CHECKED / ARGUED / GUESSED / CITED are added where they say more. "PROVED" in this file means "complete written proof by this model, not yet checked by anyone".
- **Blind check.** No fresh agent is allowed (`--subagents 0`), so no blind check of the plain version ran. The plain version is corrected in step 9.

### What this run did not cover

(Final list, written at the end of the run.)

- **Read in part only.** `FINISH.md`: lines 1 to 80 in full; about 60 rows at the depth of the row head and the RESULT text; all other rows only through `ROW_INDEX.md` and pattern searches with short context windows. Rows 1 to 700 only at digest depth. Library notes: only through searches and short context windows, except where a step says that a note or section was read. `library/open-registry.md`: searched, not read.
- **Not opened.** `library/lit-balaban.md`; `library/lit-large-field.md`; the per-phase committee reports; the bodies of `library/cmteu-campaign.md` and `library/cmteu-campaign-check-1.md`; `Offset.lean`, `PurIo.lean`, `Purity.lean`, `SeedContraction.lean`; the Sussman-Alpoge release (including `ReferenceCoupling.lean`); the OpenAI preprints; the notes behind rows 708, 1141, 1332 and 1619 (I read the row texts); `ym4d-exercise-1208/astra/` (by instruction) and `ym4d-exercise-1208/kill-astra`.
- **Literature.** Nothing was read again from a primary source. Every literature item is "recalled" or comes from the record's reading rows. Three web searches ran (step 7.3).
- **Lean.** No Lean was run. Proposition P (step 8.4) has a written proof only.
- **Checks.** No blind check of the plain version. No independent referee. No subagents. Every pass is by this one model, so no pass is independent of another.
- **Budget.** Step 8 used about 50 minutes of its 3 hours, and the run about 2 of its 8 hours. I stopped because the tries kept ending at rows of the record, not because time ran out.
- **Step 6.** Verdicts marked "valid as reported; not re-derived" were not derived again. The family table of 6a followed the record's obstruction inventory and the rows read in step 5. It missed two families of the first gap skeleton (Route Z and Route T); I found this through the fourth try of step 8 and added them in 6e. Other early families (rows 655 to 730) may be folded into broader lines in the same way.
- **Citations.** Steps 0 to 7 were written with the sources open. After a context compaction I ran two checks by script. (1) `scripts/citation_check.py` over the three output files (output beside it): the 207 row numbers cited in this file all exist in `FINISH.md`; of its 118 double-quoted strings of 30 or more characters, 91 occur word for word in the record, and I read the other 27: they are my own words in quotation marks (plain phrases, the briefs of passes, labels), not quotes of the record. A string that occurs in the record is not thereby given to the right row. (2) For step 8, step 9 and the registry I matched quotes to their rows. The two checks found eight citation errors, and I fixed them: a phrase given to row 1386; a quote given to row 2194 that is in check 2197; a figure given to row 1832 that is in its note; a reference to an "exercise 2" that I could not find; a quote given to row 1302 that I could not find (replaced by Lemma FLOOR of row 988); and three short forms of the texts of rows 1003, 2326 and 2337 that stood in quotation marks. Short quotes, numbers and paraphrases in steps 2 to 7 were not checked again, so errors of that kind may remain.

## Status block

| Step | State | Main result |
|---|---|---|
| Skill + governance read | done | read in full |
| Refresher (GOAL.md, FINISH 1-80) | done | GOAL.md names T0; the brief and rule 13 name the gap: mismatch recorded as A0 |
| 0 Locate the record | done | brief's two lists adopted; closed list untouched until step 5 |
| 1 State the wall twice | done | wall has four parts: W-seed, W-scope, W-group, W-base; no blind check |
| 2 Inventory | done | 13 DEF/SUPPLIED, 17 THM on file, 16 literature items (all recalled), 5 beliefs |
| 3 Reason up | done | C1-C16; toy (a) failed its pre-registered reading (badly chosen toy), toy (b) guide: entrance needs m D about 10 |
| 4 Assumptions table | done | 44 rows in six groups plus hidden; top five: no transfer from small lattices; weak threshold 2^1600; one-mechanism-in-a-session; electric part; SU(2)+one scalar = Clay |
| 5 Compare with earlier work | done | the record's map of the wall is the map of my fresh pass; C1-C12, C14, C16 and ranks 1, 2, 4, 5 are found again (credited); three small additions; four corrections to my inventory (computer-assisted, bootstrap, Tomboulis routes were tried) |
| 6 Discard tests and set-aside methods | done | 40 method families listed (38 at first; two that 6a missed, Route Z and Route T, were added in 6e at the end of the run); 15 tests put in valid form; no test false in its valid form, no steering verdict wrong; two verdicts too strong without their checks (the record's checks already say so); my own C13 and C15 (P-c) corrected by the record (Theorem T: slack 3/2) |
| 7 Routes | done | seven passes (one outside lens: dynamical systems; one misframing pass: no misframing found); 12 routes; every route that bears on the wall (R1 to R10) is already in the record; kill pass: no route can start a proof row today; rank 1-3 = fixed-coupling entrance with slack (R1), typical-field stiffness (R2), two-cutoff carry (R5) |
| 8 Real attempts | done | four tries on the top route, each found again (operator Jensen for the Faddeev-Popov operator: B9 of row 1032, no consumer; a twist-ratio bound by transport: rows 1141, 1018; the carry as a logarithmic differential inequality: Theorem TR of row 708, rows 1617 to 1619; zeros in the complex coupling: Route Z, row 988, same width 11/(6π)); one pre-registered coverage test (15 of 15 outside lenses already on file: COVERAGE SUPPORTED, not independent); seven recomputations agree with the record; Proposition P proved (content on file); the wall did not move |
| 9 Report | done | map only: none of the four success results earned; no filter of the record corrected; top three routes R1, R2, R5 (none new, none can start today); first work item is the check request W1 |


---

## Refresher read (done 20:38)

Read in full: `GOAL.md` (94 lines); `FINISH.md` lines 1 to 80 (status, "What finishing means", "How we work" rules 0 to 13, the Yardstick line 72, the kill-kind line 73). Points that bind this run:

- `GOAL.md` "Computation only as a formal proof": a computation is a proof step only if exact and checked by the Lean kernel. Runs here are guides.
- FINISH rule 12 (lean checks; a GUIDE states which way its estimator bounds; obstructions acted on need a cross-provider check) and rule 13 (Clay only; sharp rows; kill kinds K1 to K4; no bridge or reformulation counted as progress unless its new input is proved or checked strictly weaker).
- Note for the reader: `GOAL.md` still names T0 (existence without the gap) as the target contract and lists the mass gap under "later targets". The brief, FINISH rule 13 and the Yardstick line say the work is now the gap ("Clay only"). I follow the brief. I record the mismatch as assumption A0 in step 4.

## Step 0: Locate the record; keep the attack files closed (written 20:42)

The brief gives the two lists. I adopt them unchanged.

**Open now (read before step 5).**

| Item | What I read | State |
|---|---|---|
| The brief (`ym4d-exercise-1208/BRIEF.md`, copied in my prompt file) | all | read in full |
| `ym4d-exercise-1208/CRUX_STATEMENTS.txt` | all 137 lines (statements only; it is the cut copy) | read in full |
| `library/cmteu-kernel-seed.md` | sections 1, 2, 3 (build and axioms), 4, 5, 6, 7, 8 | read in full |
| `library/cmteu-kernel-seed-check.md` | verdict lines only (rows of the two tables, the three CHECKED paragraphs, the RESULT line) | read in part |
| `ym4d-cmteu-kernel-seed/GapChain/SeedStatement.lean` | all 39 lines | read in full |
| `ym4d-cmteu-kernel-seed/GapChain/SeedConsumer.lean` | all 175 lines | read in full |
| `lean/gapchain/GapChain/Wilson.lean` | lines 1 to 180 (definitions), declaration list of the rest | read in part |
| `lean/gapchain/GapChain/Stage0.lean` | lines 100 to 376 (`betaAt`, `HasMassGap`, `HasUniqueVacuum`, `ExpClusters`, `gapRate`, `FixedObservableWitnesses`) | read in part |
| `GOAL.md` | all | read in full |
| `FINISH.md` lines 1 to 80 | all | read in full |
| Literature, statements of results | from memory only at this stage, each marked `recalled` in step 2 | recalled |

**Closed until step 5.** Everything the brief lists: `ROW_INDEX.md`; `library/prior/ym4d-exercise-1208-history.md` (absent at 20:35, present at 20:41; not opened); the seven ledgers; every `library/*exercise*.md` (26 files, 1.8 MB) and the six `gap-*` idea notes with their checks; `agy-exercise/`; `committee-snapshot/` (57 entries); `library/cmteu-*.md` other than the two seed notes; everything else in `library/` (2,081 files), FINISH rows, `parts/`, `gates/`, `checks/`. I listed names and sizes only. Nothing in steps 1 to 4 was written with any of these open.

**Literature record of the lane.** `library/lit-balaban.md` and `library/lit-large-field.md` exist (two files). They are method digests, so they stay closed until step 5. Steps 2 to 4 use recalled literature statements only, each marked.

**What is new in this exercise (so that it does not re-derive a mapped wall).** The earlier exercises in the record each took one residual. This one takes the whole distance from the checked statements to the Clay problem, and it audits the lane's yardstick, filters and rules as well as the mathematics.

## Step 1: The wall, stated twice (written 20:42)

### Plain version (about 150 words; no blind check ran, see header)

We want to prove that the simplest theory of the strong nuclear force exists as an exact mathematical object, and that its lightest particle has a mass above zero. This is a Clay prize problem. Other people's computer-checked work already gives the existence part for one kind of measurement. Our own computer-checked theorem adds: the mass is above zero if one inequality holds. The inequality is about a box of one fixed real-world size. It says that, as the grid inside the box is made finer and finer, the box keeps behaving like a box filled with a heavy medium. What keeps happening: we can prove such behaviour only when the force is very strong at the grid scale, and we control the theory only when it is extremely weak. The fixed box needs both ends joined across the middle, and no proved tool works there. Computer simulations say the inequality is true; they are not proofs. Getting past the wall means proving the inequality for one box size, or proving another sufficient estimate together with the theorem that uses it.

Analogy (marked as an analogy): we have a bridge deck built out from each bank, and a checked theorem that says "if the two decks meet, the bridge stands". The river is still open in the middle.

### Precise version

**Target (the lane's working target; quoted, not rewritten).** `library/cmteu-kernel-seed.md` section 8: prove `GapChain.KernelSeed.SeedSA L M g₀ r` for one integer r >= 1, at the (L, M, g₀) of the fixed-observable limit, that is, the set of cutoffs k with

    16 * log Z_{betaAt L M k g₀}((r L^k)^4) - log Z_{betaAt L M k g₀}((2 r L^k)^4) <= 1/100

is infinite. Lean form (`SeedStatement.lean` lines 26 to 37): `Phi2 β D := 16 * Real.log (Wilson.partition β (fun _ => D)) - Real.log (Wilson.partition β (fun _ => 2 * D))`, `entranceSet L M g₀ r := {k | Phi2 (betaAt L M k g₀) (r * L ^ k) ≤ 1 / 100}`, `SeedSA L M g₀ r := (entranceSet L M g₀ r).Infinite`.

**Consumer (kernel-checked; `SeedConsumer.lean` lines 133 to 164).** `su2_fixed_observable_gap_of_seed`: for the (L, M, g₀) of Sussman and Alpöge's fixed-observable limit and every r >= 1, `SeedSA L M g₀ r` gives witnesses K, v, ν, S, X₂, X₄ with every K j in the entrance set, `FixedObservableWitnesses`, `HasMassGap (centredOf S) (gapRate (2^15 r))` and `HasUniqueVacuum (centredOf S)`. Axioms `[propext, Classical.choice, Quot.sound]`. Faithfulness: checked by Codex in row 2348, verdict FAITHFUL, with "narrower scope" only for the literal inclusion A_r ⊆ passingCutoffs at finitely many early cutoffs.

**Quantifiers and domain.** L odd and at least a threshold L₀; M and δ chosen by the construction before r; 0 < g₀ < δ; r a fixed natural number, chosen before the cutoffs and allowed to depend on all fixed construction data; infinitely many k (not all k). The same β is used on both tori. Z is the untwisted, unnormalised Wilson partition function with Haar probability on links.

**The wall in the wide sense of the brief.** The distance between (i) the checked statements above and (ii) the Jaffe–Witten problem. It has four parts, of very different size:

- W-seed: `SeedSA` (or any other sufficient estimate with its consumer). This is the part where every attack has failed.
- W-scope: the consumer gives a gap for "the selected centred plaquette-energy scalar hierarchy" of the SA witnesses, volume-first (CRUX_STATEMENTS lines 49 to 51). The Clay text asks for a quantum Yang–Mills theory with its local gauge-invariant fields.
- W-group: SU(2) only. The Clay text says "any compact simple gauge group".
- W-base: the existence half is the SA release (other people's Lean development), used here as a supplied input.

**Allowed premises.** The definitions; the SA release as a cited, Lean-built input; theorems proved in the lane; rebuilt literature. **Forbidden weakenings.** A gap at finite cutoff only; a gap with constants that depend on the cutoff in physical units; a statement at a fixed bare coupling with no consumer on the family; a statement on a different family without its consumer; Monte Carlo or unchecked floating point as a proof step (`GOAL.md`).

**Required boundary cases.** The early cutoffs where `betaAt` may be 0 or the side below 3 (handled in Lean by removing a finite prefix). Even and odd sides (no parity condition in the Lean statement).

**Outcomes that do not count as closure.** A reformulation equivalent to the seed (FINISH rule 13 (d)); a new strong-coupling value of the bare β with no consumer; a guide; a conditional theorem whose new premise is not proved or checked strictly weaker.

**What currently fails.** No estimate is proved on any SA cutoff at any physical side. The brief: strong endpoint 0.816009490 (bare Wilson, Kotecky–Preiss, checked); weak endpoint existential (unit-scale inverse coupling y_F > 2^2800); "No lemma has been proved inside the band."

**What would count as.** Progress: a proved lemma at a named effective coupling or physical scale inside the band that a consumer on the family can read. Closure of W-seed: a proof of `SeedSA` for one r, or of another estimate with a proved consumer. Demotion: a proof that the seed is strictly stronger than the gap needs, together with a weaker sufficient estimate and its consumer. No-go: a checked proof that the seed fails for every r on the family (CRUX_STATEMENTS lines 58 to 60 give the exact form a counterexample must take).


## Step 2: The inventory: what is known to be true (written 20:46; closed list still closed)

Marks as in the skill. "CRUX n" means line n of `ym4d-exercise-1208/CRUX_STATEMENTS.txt`. For every THM taken from the crux text I read the statement there and nowhere else, so its reading state is "statement only, from the crux text".

### Definitions and supplied choices

| # | Item | Mark | Source | Standing and reading state |
|---|---|---|---|---|
| I1 | Wilson partition function Z_β(n) on the periodic 4-torus with sides n: Haar probability on each positive link, weight exp(-β Σ_p (1 - Re tr U_p / 2)), one factor per geometric plaquette, no twist | DEF | `Wilson.lean` 97-161 (`action_eq_geometric` 145) | read in full |
| I2 | Phi2 β D = 16 log Z_β(D^4) - log Z_β((2D)^4) | DEF | `SeedStatement.lean` 26-28 | read in full |
| I3 | betaAt L M k g₀ = (renormalizedBareCoupling)^-2. On a tail of k the bare coupling is the least positive u with referenceResponse L M k (u^2)^-1 = fixedPhysicalLevel g₀ | DEF | `Stage0.lean` 151 and 303-305; row 2348 table line 14 | Lean lines read; the release's `ReferenceCoupling.lean` not read |
| I4 | SeedSA L M g₀ r: {k : Phi2 (betaAt L M k g₀) (r L^k) ≤ 1/100} is infinite | DEF | `SeedStatement.lean` 30-37 | read in full |
| I5 | HasMassGap σ m: on the OS space of σ, every ψ orthogonal to the vacuum has ‖T(t)ψ‖ ≤ e^{-mt}‖ψ‖ for all t ≥ 0. HasUniqueVacuum: time-invariant vectors are multiples of the vacuum | DEF | `Stage0.lean` 170-180 | read in full |
| I6 | gapRate ℓ = (2/ℓ) log(2^18/5041) | DEF | `Stage0.lean` 235 | read in full |
| I7 | FixedObservableWitnesses: strictly increasing cutoffs K; least roots; g_j^2 K_j log L → 3π²/11 and β_j/(K_j log L) → 11/(3π²); infinite-volume states ν_j; torus sides → ∞; convergence of the smeared-energy cumulants and centred moments; S_2(X₂) > 0 and S_4(X₄) > 0; a Schwinger sequence with growth, Euclid invariance, OS positivity, symmetry, reality; a canonical decomposition whose components satisfy the OS axioms and are non-Gaussian almost surely | DEF | `Stage0.lean` 296-333 | read in full; the release definitions it names were not read |
| I8 | ExpClusters (skeleton): for every positive-time test combination Z, for infinitely many j there is C (it may depend on j and Z) with the reflected truncated autocorrelation ≤ C e^{-mt} at all odd lattice times t | DEF | `Stage0.lean` 222-226 | read in full. `Stage0.lean` is the skeleton file with four `sorry`; the kernel chain goes through `Offset.lean`, which I did not read |
| S1 | We work on the SA family (mesh L^-k, coupling β_k, aligned sides r L^k). The October family is the alternative. "Work on ONE" | SUPPLIED | CRUX 24-33 | lane's choice |
| S2 | The seed uses the threshold 1/100, the full untwisted Z, cubes of side D and 2D | SUPPLIED | CRUX 34-37; `SeedStatement.lean` | lane's choice of sufficient criterion |
| S3 | The gap is for the selected centred smeared plaquette-energy scalar of the SA witnesses | SUPPLIED | CRUX 46-51; `SeedConsumer.lean` 133-141 | SA's choice of observable; the lane's choice to stay inside it |
| S4 | The yardstick: two "endpoints" of one "band" (strong 0.816009490 in bare β; weak y_F > 2^2800 in unit-scale inverse coupling) | SUPPLIED | brief "Endpoints today"; `FINISH.md` line 72 | lane's choice of progress measure |
| S5 | Trusted base: Lean kernel, Mathlib, no `native_decide` | SUPPLIED | `GOAL.md` 10-20 | owner rule |

### Theorems on file (statements as the open list gives them)

| # | Item | Mark | Source | Standing and reading state |
|---|---|---|---|---|
| T1 | Consumer: SeedSA L M g₀ r gives witnesses with HasMassGap at gapRate(2^15 r) and HasUniqueVacuum for centredOf S | THM | `SeedConsumer.lean` 133-164; `library/cmteu-kernel-seed.md` | Lean 4.33.1 kernel, axioms [propext, Classical.choice, Quot.sound]; faithfulness checked by Codex (row 2348). Statement and this file read in full; imported modules not read |
| T2 | Propagation: β > 0, D ≥ 3, Phi2(D) ≤ 1/100 give Phi2(2D) ≤ 70 Phi2(D)^2; and Phi2 ≥ 0. Holds for every abstract `TorusData` (positive transfer spectra per box, exchange of time with a spatial axis) | THM | `cmteu-kernel-seed.md` section 4 (`FourAxis.contract`, `TorusData.phi_double`, `phi_nonneg`, `phi_iter`); rows 2080, 2206 | kernel; statement read; `SeedContraction.lean` not read |
| T3 | Fold form: Phi_2 = Σ_j w_j l_j over spatial boxes B_j = (2D)^j D^(3-j), w_j = 2^(3-j), with log(1+θ_j(D)) ≤ l_j ≤ 2 log(1+θ_j(D)), θ_j(t) = Tr(T_j/λ_0)^t - 1; all momenta, all eight electric sectors, all multiplicities | THM | CRUX 64-69 (row 2325 (A)) | checked (per the crux text); statement only |
| T4 | Electric and neutral parts: 1 + θ_j(t) = (8 / Σ_v z_v)(1 + θ_j^neu(t)), z_v = Z^v/Z in (0,1] the ratio with 't Hooft twist v | THM | CRUX 70-78 (rows 2214 s3, 2336 s3) | argued; "neither checked by a second model"; statement only |
| T5 | High energies are paid at any fixed r uniformly in the cutoff; nothing touches a state of box energy O(r) | THM | CRUX 82-86 (row 2330, checked by 2334) | checked; statement only |
| T6 | On SA: Phi_2(n L^t) = A(t,n) + 16 log I(t,n) - log I(t,2n) exactly, I the normalised integral of SA's positive blocked density, and \|A(k,n)\| ≤ C_* n^4 e^{-a_* n} at late k. "The release bounds log I only extensively" | THM | CRUX 87-93 (row 2338) | "a check by one provider of a derivation by another"; statement only |
| T7 | SA: at every late cutoff the unit-scale inverse coupling lies in [y, W'], y ≥ 2^1600, W' finite and not explicit | THM | CRUX 97-98 (rows 2299, 2306) | checked; statement only |
| T8 | Every SA side with s log 2 + log r_0 much below 2.69 y is a weak-coupling small box where E(r) fails; the seed can hold only for s ≥ about 3.88 W' | THM | CRUX 99-103 (rows 2336, 2338) | argued, not checked, both by one model |
| T9 | Full rooted Kotecky–Preiss for bare Wilson SU(2), \|β\| ≤ 0.816009490, even tori with periods ≥ 26, every plaquette sign. "It has no consumer on either trajectory by itself" | THM | CRUX 111-113; `FINISH.md` 72 | checked (rows 2186/2187); statement only |
| T10 | Kotecky–Preiss for Wilson densities with perturbations ‖K_X‖ ≤ ε e^{-κ n_X}, e.g. (β_0, ε, κ) = (7/10, 1/2, 368). "no weak-side source hands over an action in this class" | THM | CRUX 114-118; `FINISH.md` 72 | checked (row 2194 by 2197); statement only |
| T11 | Weak control is existential, y_F > 2^2800. "No tool on file carries control from there to order-one coupling" | THM | CRUX 119-120 (rows 1464, 1467) | standing not stated in the crux text; statement only |
| T12 | Coexistence twins: 4D SU(2), reflection positive, close to Wilson at large β, small wall stiffness, with Phi_2 > 1/100 at every side. Bare one-parameter log-affinity separates them | THM | CRUX 126-129 (rows 1948, 1953, 2241/2254, 2252/2263) | Theorem K and the separation checked; statement only |
| T13 | A decoupled nearly static neutral two-state factor adds log[(1+x)^2/(1+x^2)] to a fold and changes no normalised reading; a factor c per connected torus adds 15 log c | THM | CRUX 130-132 | argued; statement only |
| T14 | A massive free field at fixed m r passes the seed | THM | CRUX 133-134 (rows 2326, 2328, 2329) | argued; statement only. Guide numbers in step 3 |
| T15 | Weak 4D compact U(1) and Maxwell: positive transfer, reflection positivity, a strong-coupling gap, twelve one-photon slots on (2D)^3 below box energy π; no gap | THM | CRUX 123-124 (row 2334) | checked for row 2334's part; statement only |
| T16 | Existence base: SA's release (Sussman and Alpöge, with Claude and Codex), `FixedObservableLimit`, Lean 4.33.1 with Mathlib, at 3932084a9b82 | THM | `cmteu-kernel-seed.md` section 3 | built on the Mini in row 2344; I did not read the release. For this lane it is a SUPPLIED foundation |
| T17 | October family: E(r) gives a gap ≥ log(10/7)/(2r) for the October selected theory; the neutral alternative N(r) (n ≥ 2^70) gives one gapped phase of weight ≥ 1/8; E(r) gives N(2^15 r) | THM | CRUX 43-56 (rows 2245/2260/2274, 2281, 2297) | checked where the crux text says so; statement only |

### Literature (all `recalled`; none was read again from a primary source in this run; step 7.3 names the record's reading rows where an item is used)

| # | Item | Mark | Citation | Reading state |
|---|---|---|---|---|
| L1 | Strong-coupling cluster expansion: area law and mass gap for small β | THM | Osterwalder and Seiler, Ann. Phys. 110 (1978) | recalled |
| L2 | 4D compact U(1) has a massless (Coulomb) phase at weak coupling | THM | Guth, Phys. Rev. D 21 (1980); Fröhlich and Spencer, CMP 83 (1982) | recalled |
| L3 | Ultraviolet stability of 4D lattice Yang–Mills by block renormalisation at weak coupling. It says nothing on the gap | THM | Balaban, CMP 95-122 (1984-89) | recalled |
| L4 | Wilson loops are bounded by the vortex (twist) free energy on a torus | THM | Tomboulis and Yaffe, CMP 100 (1985) | recalled; exponent form not re-read |
| L5 | SU(2) is at least as disordered as a Z_2 gauge theory at the same coupling (centre decomposition plus Z_2 correlation inequalities); thick-vortex sufficient conditions for confinement | THM | Fröhlich, Phys. Lett. 83B (1979); Mack and Petkova, Ann. Phys. 123 and 125 (1979-80) | recalled |
| L6 | A claimed proof of SU(2) confinement at all β by interpolating Migdal–Kadanoff decimations; a gap was pointed out and the claim is not accepted | THM (disputed) | Tomboulis, arXiv:0707.2179; Ito and Seiler, arXiv:0711.4930 | recalled |
| L7 | In the Migdal–Kadanoff hierarchical 4D gauge model the flow reaches strong coupling from every β. The same recursion does this for U(1), where the true model has a Coulomb phase | THM | Ito, PRL 55 (1985) 558; Müller and Schiemann, LMP 15 (1988) | recalled |
| L8 | 3D compact U(1): mass gap and confinement at every coupling (the gap is exponentially small in 1/g²) | THM | Göpfert and Mack, CMP 82 (1982) | recalled |
| L9 | Exponential decay under arbitrary boundary conditions ("strong mass gap") gives the area law when the centre is non-trivial | THM | Chatterjee, CMP 385 (2021) | recalled |
| L10 | Finite-volume ("constructive") criteria give uniqueness and exponential decay, and have been verified by rigorous computer work in 2D discrete spin models | THM | Dobrushin and Shlosman 1985-87; Dobrushin, Kolafa and Shlosman, CMP 102 (1985) | recalled |
| L11 | Rigorous two-sided bounds on lattice Wilson loops at any coupling from loop equations plus positivity (semidefinite programs) | THM in principle; published numbers are numerical | Anderson and Kruczenski 2017; Kazakov and Zheng 2022, 2024 | recalled |
| L12 | Rigorous tensor renormalisation near the high- and low-temperature fixed points (2D spin models) | THM | Kennedy and Rychkov 2022-23 | recalled |
| L13 | Log-Sobolev inequalities by a multiscale Bakry–Émery criterion along the Polchinski flow; near-critical Ising uses a correlation inequality | THM | Bauerschmidt and Bodineau 2019-21; Bauerschmidt and Dagallier 2022-24 | recalled |
| L14 | The 2D O(N) model, N ≥ 3, at large β (the same kind of crossover in the simplest setting) has no proof of a mass gap | THM (state of the art) | Seiler's surveys; Patrascioiu and Seiler | recalled |
| L15 | The Clay statement asks for every compact simple gauge group; "existence" asks for axioms at least as strong as Osterwalder–Schrader or Wightman; the official description also asks for local fields for the gauge-invariant polynomials of the curvature, short-distance agreement with asymptotic freedom, a stress tensor and an operator product expansion | THM (a problem text) | Jaffe and Witten, "Quantum Yang–Mills theory", Clay Mathematics Institute (2000) | recalled; not verified against the source in this run (row 2208 of the record read it) |
| L16 | Finite-group gauge theories at weak coupling are gapped and not confining; the 120-element binary icosahedral subgroup of SU(2) tracks SU(2) up to a freezing transition near β about 6 | THM for finite groups; BELIEF for the icosahedral number | Adhikari and Cao (2022) for finite groups; Petcher and Weingarten (1980, Monte Carlo) for the icosahedral number | recalled |

### Beliefs (used in no proof step)

| # | Item | Mark | Source |
|---|---|---|---|
| B1 | Continuum SU(2) Yang–Mills confines and has a mass gap; the Wilson axis has no bulk transition; crossover near bare β = 2.2 | BELIEF | Monte Carlo since Creutz 1980 (recalled) |
| B2 | The seed is expected near r √σ = 3, with the electric part dominant on the cube | BELIEF | CRUX 104-105 (GUIDES, rows 2283, 2286, 2302, 2336) |
| B3 | Weak 5D SU(2) is deconfined; SU(N ≥ 5) Wilson has a bulk first-order transition | BELIEF | CRUX 125, 135-136 |
| B4 | The SA limit is "the" Yang–Mills theory and does not depend on the subsequence | BELIEF | universality; no theorem on file in the open list |
| B5 | The SU(2) fundamental-adjoint plaquette action has a first-order line with a critical end point at finite couplings | BELIEF | Bhanot and Creutz 1981 (Monte Carlo, recalled) |

### Nearest models where the target is false or true for a known reason (these are the tests of step 6)

False (seed fails at every side): weak 4D compact U(1) and Maxwell (T15, L2); the coexistence twins (T12); spectator factors (T13); finite-subgroup gauge theories above freezing (L16); weak 5D SU(2) (B3, belief); SU(N ≥ 5) at the bulk transition (B3, belief); the mixed-action end point (B5, belief). True for a known reason: strong coupling (T9, L1); the Migdal–Kadanoff hierarchical model (L7); 3D compact U(1) (L8); a massive free field at fixed m r (T14).

The wall presses on SUPPLIED parts (S1 to S4) and on the dynamics of I1. No framework axiom is involved (standalone target).


## Step 3: Reason up from the inventory (written 20:48; closed list still closed)

Only items of step 2 are used. Every statement here is "argued" (proved here from the named inputs, not checked by anyone) unless marked otherwise.

### 3.1 What follows at once

**C1. The seed is the saturation of one positivity inequality.** By T2, Phi2 ≥ 0 for β > 0 and D ≥ 3, that is Z((2D)^4) ≤ Z(D^4)^16. The seed says Z((2D)^4) ≥ e^{-1/100} Z(D^4)^16. So the seed asks that this doubling inequality be an equality to within one percent. Inputs: I2 (DEF), T2 (kernel).

**C2. At a fixed coupling the seed is "the cubic torus is purely extensive".** Fix β > 0 and D_0 ≥ 3 and put Z_i = Z((2^i D_0)^4), s_i = Phi2(2^i D_0) = 16 log Z_i - log Z_{i+1}. Claim: (some s_i ≤ 1/100) if and only if (there is a real f with log Z_i + f (2^i D_0)^4 → 0).
Proof. (⇒) By T2, s_{i+m} ≤ (7/10)^{2^m}/70 for m ≥ 0 after the first passing index i. From log Z_{l+1} = 16 log Z_l - s_l, the sequence log Z_l / 16^l decreases by s_l/16^{l+1} at each step, so it converges; call the limit -f D_0^4. Then log Z_l + f (2^l D_0)^4 = Σ_{m≥0} s_{l+m}/16^{m+1}, which tends to 0 (doubly exponentially). (⇐) If c_i := log Z_i + f 16^i D_0^4 → 0, then s_i = 16 c_i - c_{i+1} → 0, so some s_i ≤ 1/100. ∎
The same computation shows: if log Z(D^4) = -f D^4 + c + o(1) along the doublings then Phi2 → 15 c. A coexistence of q phases gives c = log q; a massless phase gives a constant or a growing term. Inputs: I2, T2. So the seed at one coupling says exactly: no constant term in log Z on cubes.

**C3. The seed is a statement about the bare one-parameter Wilson family along one curve.** Phi2(β, D) uses nothing of the construction. The construction enters only through k ↦ β_k (I3). So `SeedSA` is: the function (β, D) ↦ Phi2 of the bare Wilson measure is ≤ 1/100 at the points (β_k, r L^k) for infinitely many k. Inputs: I2, I3, I4 (all DEF).

**C4. What the entrance forces on the spectrum (a necessary condition, with numbers).** From T3, every l_j ≥ 0, so Phi2 ≤ 1/100 gives w_j log(1+θ_j(D)) ≤ 1/100, so θ_j(D) < 1.01/(100 w_j). Since θ_j(D) ≥ g_1 e^{-E_1 D} for the first excited level E_1 (lattice units) with multiplicity g_1, on the cube D^3 every excited level has E_1 D ≥ log(800 g_1) - 0.01 ≥ 6.67, and on the box (2D)^3 at time D it has E_1 D ≥ log(100 g_1) - 0.01 ≥ 4.59. A sufficient condition in the same form: θ_j(D) ≤ 1/3000 for j = 0..3. Inputs: T3 (checked per the crux text). Consequence: a massless photon on the cube has E_1 D = 2π = 6.28 < 6.67, so a massless box fails for every D, in agreement with T15.

### 3.2 The least a solution must contain

**C5. Unbounded number of scales.** By I7, β_k/(k log L) → 11/(3π²), so β_k → ∞ and the torus has (r L^k)^4 sites. A proof must hold at arbitrarily weak bare coupling on arbitrarily large lattices. So it is either a multiscale argument (k steps), or an exact identity or monotonicity in the scale. A statement at one fixed bare β and one fixed D has no consumer until a transport statement links it to the curve of C3. Inputs: I3, I7.

**C6. Accuracy of order one on a quantity of order volume.** Each of the two logarithms in Phi2 is of order β D^4. The seed is about their difference to within 1/100. So bounds on log Z with slack proportional to the volume decide nothing (T6 says this of SA's own bound: "only extensively"). The method must be exact on the extensive part: a ratio or defect (twist, purity), a convergent expansion, or a spectral statement. Inputs: I2, T6.

**C7. The entrance lives at a box of at least about ten correlation lengths.** By C4 the box must have every excitation above 6.67/D. Guide (script `scripts/toy_free_scalar_phi2.py`, part (b), floating point): one free massive scalar passes Phi2 ≤ 1/100 only from m D = 12 (D = 8), 11 (D = 12), 10 (D = 16). So for a theory whose lightest particle has mass m the seed can hold only for r of about 10/m or more. No entrance of this kind can be proved at a scale where the theory still looks massless. Mark: guide for the number 10; argued for the bound 6.67.

**C8. Properties any proof must use** (from the false-models list of step 2; each is a constraint in the sense of the skill's step 6, not a refutation): (i) the group is not commutative (U(1) twin, T15, L2); (ii) the group is a continuous group, not a large finite subgroup (L16); (iii) the dimension is exactly four (5D twin, a belief); (iv) quantitative facts about the Wilson weight along the whole range of scales between the cutoff and the box, not only at the two ends (twins T12 are "close to Wilson at large beta" and still fail; spectators T13); (v) something that fails for SU(N ≥ 5) at its bulk transition if the proof works at a fixed intermediate bare coupling (belief B3).

### 3.3 The smallest object, and a toy

**C9. The smallest carrier is one function of two variables.** Φ(k, r) := Phi2(β_k, r L^k). The target is liminf_k Φ(k, r) ≤ 1/100 for one r. T2 gives the map r → 2r for free once Φ ≤ 1/100. Nothing on file gives any map r → 2r above 1/100.

**Toy (run at 20:44; script and output in `scripts/`).** Free lattice scalar, exact Gaussian formula, floating point. Readings were fixed in the script before the run.
- Part (a), massless with the zero mode removed. Pre-registered reading: "bites" if Phi2' > 1/100 at D = 4, 6, 8, 12, 16 and stable to 5 percent between D = 8 and 16. **Result: -4.74, -12.53, -17.30, -23.64, -28.04. By the pre-registered reading the toy does NOT bite.** Interpretation (after the run, same session, not independent): the toy was badly chosen. Removing the zero mode destroys the transfer-matrix structure: the values are negative, and T2 gives Phi2 ≥ 0 for every genuine system. So part (a) tests nothing about the wall. I do not replace its reading. Follow-up statement, dated 20:48, argued and not run as a test because its numbers are already fixed by run (a): for a compact massless scalar in the spin-wave approximation the zero mode contributes log(R D^2) to log Z(D^4), so Phi2 = 15 log R + 30 log D - 2 log 2 + Phi2'(D), which with the numbers above is 35.5, 43.7, 53.8 + 15 log R at D = 4, 8, 16. It grows like 15 log D. This is the continuum-of-vacua case of C2.
- Part (b), massive scalar at fixed m D (a genuine transfer-matrix system). No pass or fail was registered; it is a guide number. Result: at m D = 1 the values are 14.68, 14.43, 14.36 for D = 8, 12, 16 (nearly independent of D, as scale covariance says); the first m D with Phi2 ≤ 1/100 is 12, 11, 10.

**C10. The abstract structure cannot give the entrance.** The family of free massive scalars with m = c/D has Phi2 ≈ F(c) > 1/100 at every D for c ≤ 9, and each member satisfies every hypothesis of T2's abstract `TorusData` (positive transfer matrix, hypercubic symmetry). So no argument that uses only that structure proves the entrance at a prescribed scale. Mark: argued, with a guide for the numbers. This is where the wall bites: the entrance needs dynamics.

### 3.4 Where the result can come from

One mechanism is known that would make the seed true: asymptotic freedom makes the effective coupling grow with the box, and it keeps growing until the box is in the disordered regime. Ways it can fail, each a different statement: (f1) the growth stops (a massless phase at intermediate coupling); (f2) a coexistence at some scale (as in T12, B5); (f3) the large box is gapped for local fields but the flux sectors stay degenerate (then the seed is false and the gap may still be true, see C12); (f4) the seed is true but the selected scalar theory is not what the Clay text asks for (W-scope).

**C11. It is three problems by scale, and one of them is already solved.**
- Zone S (boxes past the entrance). Solved for every reflection-positive system by T2: once Φ ≤ 1/100 the doubling map contracts. No strong-coupling expansion of any effective action is needed there. So on the family the strong side needs one single-scale estimate and nothing more.
- Zone W (boxes where the coupling is below the threshold of the weak-coupling method). By T7 and T11 the method's range is unit-scale inverse coupling above 2^1600 (SA) or 2^2800 (the lane's weak end), not explicit.
- Zone M (everything between). In the one-loop reading of T8 the inverse coupling falls by about 1/3.88 per doubling of the box. So from inverse coupling 2^1600 down to order one there are about 3.88 × 2^1600 doublings. Mark: argued, given T8 (itself argued, unchecked) and one-loop running (a belief outside the proved range).

**C11'. Almost all of zone M is "weak coupling" in the physicist's sense.** Inverse couplings between 2^1600 and, say, 100 are perturbative by any physical standard, and they make up all but a few dozen of the 3.88 × 2^1600 doublings. They are outside the proved range only because the weak-coupling method's threshold is astronomically small. So the "middle" is two different things: (M1) a very long stretch where the obstacle is the size of the constants in the weak-coupling renormalisation proof; (M2) a short stretch (order ten doublings in the belief B1) where there is no small parameter at all. Mark: reading, resting on T7, T8, T11 and B1.

### 3.5 Make the requirement less wrong

**C12. The kernel chain consumes less than the seed.** `SeedConsumer.lean` lines 115 to 127 and 162 show what the base theorem `Offset.su2_fixed_observable_gap_of_infinite_passing` reads: an infinite set of cutoffs inside `PurIo.passingCutoffs L M g₀ ℓ` for one ℓ divisible by 1024, where "passing" is: on every cube of side ℓ L^k, `purity Γ β (side/512) ≥ 457/625`. By lines 97 to 110 this purity is a ratio of zero-flux sector moments, and it holds as soon as the zero-flux moment at time side/512 is at most (625/457)^(1/2) = 1.169. So the hypothesis actually consumed is: **PASS(ℓ): the neutral (zero-flux) excited moment at time ℓ L^k/512 on the cube (ℓ L^k)^3 is at most 0.169, for infinitely many k.** The seed E(r) is used only as a way to reach PASS(2^15 r). Compared with PASS, the seed adds all eight electric sectors (T4) and a threshold of 1/100 on a weighted sum, and in exchange it sits at a box 32768 times smaller and it has the self-improving step T2. Mark: reading of the Lean file; I did not read `Offset.lean`, `PurIo.lean` or `Purity.lean`, so the exact definition of "purity" is taken from how `purity_of_cubicDefect` proves it.
Consequences. (i) A proof of the gap does not have to prove anything about electric flux sectors, so it does not have to prove confinement. (ii) A model that is gapped but keeps its flux sectors degenerate at large volume (f3) fails the seed and can pass PASS. (iii) Both entrances need a box many correlation lengths wide (C7), so the choice between them does not move the wall.

**C13. The wall does not depend on how the family sets its scale.** Write D_*(β) for the least D ≥ 3 with Phi2(β, D) ≤ 1/100 (infinite if there is none). In the crux form of the seed ("at a side D with 3 ≤ D ≤ r/a", CRUX 35) E(r) holds if and only if D_*(β_k) ≤ r L^k for infinitely many k, that is liminf_k D_*(β_k)/L^k ≤ r. Both D_*(β) and the scale L^k (the lattice size at which the reference response takes its fixed level, I3) are lengths of the bare Wilson theory at coupling β_k. So the seed says: two intrinsic lengths of the lattice theory stay comparable along β_k → ∞. For the Lean form (D = r L^k exactly) the same holds with "r L^k belongs to the passing set" in place of the infimum. Mark: argued; it is a rewording.
Reading (not proved): if one set the scale by the correlation length instead (choose β_k with D_*(β_k) = L^k), the gap would be free, and the same comparability would come back as the ultraviolet hypothesis of the existence proof (the coupling at scales far below the correlation length is small enough for the weak-coupling method). So a different trajectory moves the wall and does not remove it.

**C14. Only finiteness is needed, not a rate.** r may depend on all fixed data (CRUX 35). So the seed does not ask for the asymptotic-scaling law. With T6 it asks: for one n, 16 log I(k,n) - log I(k,2n) ≤ 9/1000 at infinitely many k. In words: the unit-scale effective theory of the family (a lattice theory at inverse coupling between 2^1600 and W') has a finite correlation length in the sense of C2. Mark: argued, given T6.

### 3.6 Price it

**C15. The missing input, as capabilities.** To prove the seed (or PASS) on the family one needs, and it suffices to have:
- (P-a) a renormalisation step that is proved for every coupling below an explicit moderate threshold, applied about 3.88 × 2^1600 times with no loss that accumulates (zone M1);
- (P-b) a proved crossing of the short window M2 from that threshold to a box where a single-scale entrance estimate holds;
- (P-c) nothing more: T2 and T1 do the rest.
The lane's strong endpoint (T9) bears on neither (P-a) nor (P-b) by itself (T9's own remark). T10 could serve (P-b) only if some source hands over an action in its class. Mark: reading; it is a map of obligations, not a proof of equivalence.

**C16. The distance to the Clay text beyond the seed (W-scope, W-group).** With the seed proved, the theorem on file would be: a reflection-positive, Euclid-invariant, non-Gaussian theory of one scalar field with a mass gap and a unique vacuum, obtained from SU(2) lattice gauge theory along selected witnesses. The Clay text (L15, recalled) asks for every compact simple group, and its description asks for the local fields of all gauge-invariant polynomials in the curvature, with the short-distance behaviour of asymptotic freedom, a stress tensor and an operator product expansion. `GOAL.md` lists "more observables, and SU(N)" under "Then". So W-scope and W-group are open obligations of the Clay target that no row of the gap work addresses. Mark: reading, given L15 (recalled).

### Conclusions of step 3

| # | Conclusion | Rests on | Mark |
|---|---|---|---|
| C1 | Seed = the doubling inequality Z((2D)^4) ≤ Z(D^4)^16 is an equality to 1 percent | I2, T2 | argued |
| C2 | At fixed β: seed at some doubling ⇔ log Z on cubes has no constant term; a constant c gives Phi2 → 15 c | I2, T2 | argued |
| C3 | Seed = a statement about the bare Wilson function Phi2(β, D) along the curve (β_k, r L^k) | I2, I3, I4 | argued |
| C4 | Entrance forces every box excitation above 6.67/D on D^3 (4.59/D on (2D)^3 at time D) | T3 | argued, given T3 |
| C5 | Any proof handles unboundedly many scales; a fixed-β, fixed-D estimate has no consumer without a transport statement | I3, I7 | argued |
| C6 | Order-one accuracy on an order-volume quantity: only ratio, expansion or spectral methods can decide | I2, T6 | argued |
| C7 | Entrance lives at about ten correlation lengths or more | C4 and a guide | guide for "ten" |
| C8 | Five properties a proof must use (non-commutative, continuous group, d = 4, whole-range quantitative control, SU(2)-specific at fixed intermediate coupling) | T12, T13, T15, L2, L16, B3 | argued constraints; (iii) and (v) are beliefs |
| C9 | Smallest carrier: Φ(k, r); no map r → 2r is known above 1/100 | T2 | argued |
| C10 | The abstract transfer-matrix structure cannot give the entrance | T2, toy (b) | argued, with a guide |
| C11 | Three zones; zone S is solved by T2; zone M is about 3.88 × 2^1600 doublings | T2, T7, T8, T11 | argued, given T8 and one-loop running |
| C11' | Almost all of zone M is physically weak coupling; the middle is M1 (constants) plus M2 (no small parameter) | T7, T8, T11, B1 | reading |
| C12 | The kernel chain consumes PASS(ℓ) (neutral, threshold 0.169, aspect 512), which is weaker than the seed; no proof of confinement is needed for the gap | `SeedConsumer.lean` 97-127, 162 | reading |
| C13 | The wall is the comparability of two intrinsic lattice lengths; it does not depend on the scale-setting | I3, I4, CRUX 35 | argued (rewording); second half a reading |
| C14 | Only finiteness of the correlation length of one unit-scale effective theory is needed, not a scaling law | T6, CRUX 35 | argued, given T6 |
| C15 | Price as capabilities: (P-a) weak-coupling step with a moderate explicit threshold, (P-b) a crossing of the short window, nothing on the strong side | C11, C11', T2, T9, T10 | reading |
| C16 | Beyond the seed the Clay text still asks for more observables and every compact simple group | L15, `GOAL.md` | reading, given L15 recalled |


## Step 4: The assumptions table (written 20:50; closed list still closed)

Columns: ID | assumption in plain words | where used | needed by the target (T), by the method (M), or habit (H) | if wrong or dropped | easier? | check. "Step 5" in the last column means: the record may hold a check; I look there before saying more.

### (a) Target

| ID | Assumption | Where | T/M/H | If wrong or dropped | Easier? | Check |
|---|---|---|---|---|---|---|
| A0 | The written contract of the target is `GOAL.md` | `GOAL.md` 22-39 | H | `GOAL.md` names T0 (existence, no gap) and puts the gap under "later targets". The gap work has no contract text: no list of forbidden weakenings, no pinned scope. "Done" is then defined only by rule 13 ("Clay only") | no; it changes what counts as done | read `GOAL.md` (done: mismatch confirmed) |
| A1 | The only goal is the Clay problem; partial results have no value | `FINISH.md` rule 13 | owner rule, see (f) | on paper: kernel consumer, the 0.816 endpoint and the twins would be results in their own right | not used | none |
| A2 | Solving SU(2) is solving the Clay problem | brief "The team works first on SU(2)" | H | the Clay text says "any compact simple gauge group" (L15, recalled). After the seed, every other group remains, including its existence half | no; it adds obligations. It also says: prefer methods that do not use SU(2)-only facts where there is a choice | read the Clay text (step 7) |
| A3 | A gap for the selected plaquette-energy scalar is the gap the Clay text means | `SeedConsumer.lean` 133-141; CRUX 49-51 | M (SA's export is for this scalar) | W-scope: the Clay description asks for local fields for all gauge-invariant polynomials. PASS and the seed are statements about the full transfer matrix, so they would serve any further observable once its existence is proved; the missing part is then existence for more observables, not more gap work | no | compare the SA export with the Clay text (step 7) |
| A4 | The gap may be proved along infinitely many cutoffs only, with witnesses chosen inside the passing set | `SeedStatement.lean` 35-37; `SeedConsumer.lean` 151-164 | M | if "all late cutoffs" were needed the statement would be stronger; the consumer shows it is not needed | already the weak form | kernel (T1) |
| A5 | The constants 1/100, 70, 2^15 are the right ones | `SeedStatement.lean`; T2 | M | better constants move the entrance by a bounded factor in r. By C7 the entrance stays at several correlation lengths | no | none needed |

### (b) Formulation

| ID | Assumption | Where | T/M/H | If wrong or dropped | Easier? | Check |
|---|---|---|---|---|---|---|
| B1 | The base (SA's release) is correct and its export is what a referee would accept as "existence" | `cmteu-kernel-seed.md` section 3; T16 | M | every theorem of the gap chain is conditional on it. If its export is narrower than believed (one scalar, selected witnesses), W-scope grows | no | Step 5: is there a faithfulness check of the SA export itself, like row 2348 for the seed? |
| B2 | Wilson's fundamental plaquette action is the action | I1 | M (SA's choice) | twins (T12) show that actions close to Wilson can fail the seed; so the action matters. An action with an exact convolution structure (heat kernel) might give identities that Wilson lacks; unknown | unknown | none known |
| B3 | Isotropic hypercubic periodic tori | I1; T2 | M (T2 needs the exchange of time with space) | without it T2 and T3 are lost | no | kernel (T2) |
| B4 | The scale is set by SA's reference response at a level g₀ below a non-explicit, astronomically small δ | I3; T7 | M | the size of δ fixes the length of zone M1 (C11'). With an explicit moderate δ the middle would be about ten doublings, not 3.88 × 2^1600 | yes, decisively, if δ were moderate | Step 5: has any row tried to make the weak threshold explicit? |
| B5 | The carrier of the criterion is the full untwisted partition function on cubes | S2; I2 | M (T2 is proved for it) | PASS (C12) is neutral only. Twisted tori behave differently at small volume. A different carrier could enter at a smaller box, but never below a few correlation lengths (C7) | at most by a bounded factor | none known |
| B6 | The regularisation is the Euclidean lattice at zero temperature | I1 | M | Hamiltonian or other regularisations would lose the SA base | no | none |
| B7 | β > 0 and transfer-matrix positivity | T2, T3 | M | fine on the family (β_k > 0 on a tail) | no | kernel |

### (c) Reduction

| ID | Assumption | Where | T/M/H | If wrong or dropped | Easier? | Check |
|---|---|---|---|---|---|---|
| R1 | Gap ⇐ PASS(ℓ) ⇐ seed E(r) | T1; C12 | M | proved (kernel). The second arrow loses something: PASS does not imply the seed | the first arrow is the weaker target | kernel |
| R2 | The entrance has to be reached by controlling the family's own flow from the cutoff up to the box ("two ends and a band") | brief "Endpoints today"; CRUX 108-120 | H/M | alternative: prove the entrance on a small coarse lattice at a moderate bare coupling by a finite certified computation, and transfer it to the family by a universality statement with error bounds. Such a transfer statement is not on file in the open list. If it existed, T9-type results would get a consumer | possibly much easier on the crossing (P-b); the transfer is a new obligation | Step 5: grep for any transfer or universality statement |
| R3 | The weak side is SA/Balaban with existential constants, and that is acceptable | T7, T11 | H | see B4: the constants are the whole of zone M1 | yes if dropped | Step 5 |
| R4 | The strong side is Kotecky–Preiss for effective actions | owner 2026-12-05; T10 | owner rule + M | by C11, zone S needs no expansion. What is needed is one single-scale entrance estimate; Kotecky–Preiss in the class of T10 is one way to state it, and it needs an action "handed over" in a class with decay 368 per cell | a different form of the entrance estimate might be reachable | none known |
| R5 | One mechanism crosses the middle (the committee screens "a mechanism", G1') | brief "Where the team stands" | H | by C11' the middle is two obstacles of different kinds (constants; no small parameter). A screen that asks one mechanism to do both rejects tools that do one | yes: the tools can be sought separately | Step 5: read the G1' screen |
| R6 | Rows work at one named coupling or scale at a time | rule 13 (a) | owner rule | by C5 a single bare coupling has no consumer; the missing object is a map from scale ℓ to 2ℓ on a range of couplings | see (f) | none |
| R7 | Distance is measured by two endpoints of one band | S4; `FINISH.md` 72 | H | the endpoints are in different variables (bare β of the Wilson action; unit-scale inverse coupling of an effective action). The strong endpoint moved from 0.706 to 0.816 with no consumer on the family (T9). The measure can go up while the distance to the seed does not change | n/a | Step 5: did any endpoint move change a statement on the family? |
| R8 | The seed keeps all eight electric sectors | T3, T4 | M (for T2) | C12: the gap needs none of them | by an unknown amount | Step 5: status of the neutral route on SA |

### (d) Discard tests (audited in step 6)

| ID | Test | Where | Form it is given in (open list) |
|---|---|---|---|
| D1 | U(1) / Maxwell | CRUX 123-124 | "a valid proof must tell apart" (constraint form) |
| D2 | weak 5D SU(2) | CRUX 125 | heuristic |
| D3 | coexistence twins | CRUX 126-129 | constraint; separation by log-affinity checked |
| D4 | spectators, normalisation | CRUX 130-132 | constraint |
| D5 | "a requirement that a gapped field violates is stronger than the target" | CRUX 133-134 | over-strength test |
| D6 | SU(N ≥ 5) bulk transitions | CRUX 135-136 | argued |
| D7 | "equivalent is not progress"; "no bridge, wrapper or reformulation" | rule 13 (d) | rule |
| D8 | "no consumer on the trajectory" | CRUX 112-113 | constraint |
| D9 | kill kinds K1 to K4; two rounds without a proved lemma end a line | rule 13 (c), (g) | rule |
| D10 | the committee's G1' screen | brief | not in the open list; step 5 |

For each: if the test is wrong or too strong, the methods it set aside come back. Step 6 does this one by one.

### (e) Beliefs

| ID | Belief | Where used | If wrong | Check |
|---|---|---|---|---|
| E1 | The seed is true on the family | everything | if (f3) holds the seed is false and PASS may be true; if the theory is massless the Clay statement is false | Monte Carlo guides only |
| E2 | One-loop running continues from the proved range down to order-one coupling | T8; C11 | zone M could be shorter or longer; "past the crossover" could be elsewhere | none rigorous |
| E3 | The weak method's constants are harmless artefacts | T7, T11 | they are the length of M1 | see B4 |
| E4 | A smarter model will find the mechanism within a session | rule 13 ("new models will keep coming online") | if the crossing needs a long build (months of constants or a large certified computation), session-sized attacks cannot find it whatever the model | the record of phases A to U (step 5) |
| E5 | No theorem at intermediate coupling exists for a 4D non-abelian gauge theory | CRUX 119-120 | if one exists it is a tool | literature (step 7) |
| E6 | The coarse-lattice theory at moderate bare coupling and the family at the same physical box are the same physics | guides "r √σ = 3" (B2) | then Monte Carlo guides at bare couplings say nothing about the family | none rigorous |

### (f) Working rules (questioned on paper only; every rule is obeyed in this run)

| ID | Rule | On paper: what a different rule would give (not used) |
|---|---|---|
| F1 | Computation only as a Lean-kernel proof, no `native_decide` | a crossing by certified computation (P-b) would be orders of magnitude cheaper with compiled or external certified arithmetic. The rule does not forbid the route; it sets its cost |
| F2 | Clay only; no row for a partial result | a pilot of the crossing on a smaller model (hierarchical model, 2D) is a partial result. Under rule 13 (b) it can still enter as the "cheap falsifier" of a row |
| F3 | Sharp rows; two rounds without a proved lemma at a named coupling end a line | this filter passes single inequalities and rejects long builds. The capabilities of C15 (an explicit weak-coupling step; a certified crossing) are long builds. Marked: a change here is an owner decision |
| F4 | No bridge, wrapper or reformulation counted as progress | correct against busywork. It also means the transfer statement of R2 would count only when proved |
| F5 | Obstructions acted on need a cross-provider check | no change proposed |
| F6 | A committee sets the attack framework; the lead does logistics; paused until a new top model, a G1' mechanism, or an owner change | the three triggers do not include "a capability was built". Marked: owner decision |
| F7 | Port SA; do not redo | the SA constants (B4) are then inherited. Making them explicit is "redoing" under this rule. Marked: owner decision |
| F8 | Strong side = effective-action Kotecky–Preiss; no bare-β increments | see R4 |

### Hidden assumptions

| ID | Assumption | If wrong |
|---|---|---|
| H1 | The entrance must be proved on the family's own huge lattices | C14: only one unit-scale effective theory matters; R2: a transfer statement would move the work to small lattices |
| H2 | The intermediate-scale theory must be represented as a local Boltzmann weight in a polymer class | other exact representations (transfer-operator spectral data on boxes, tensor networks, loop-equation moments) might carry the entrance estimate |
| H3 | Session-sized work is the unit of progress | see E4, F3 |
| H4 | Coarse bare lattices and the family share the crossover physics (universality) | see E6, R2 |
| H5 | The proof is constructive along the flow | a proof by contradiction at a first bad scale is not excluded by anything in the inventory; nothing in the inventory supports one either (C10: the abstract structure cannot do it) |

### Ranking (by how much the problem changes if the assumption is dropped)

1. **R2 / H1 / H4 (no transfer from small coarse lattices).** With a transfer statement, the crossing (P-b) becomes a statement at a moderate bare coupling on a small lattice, where expansions and certified computation live. The lane would: state the weakest transfer inequality that the seed can consume, and test whether it is even plausible. *Changes an owner decision (where strong-side work is spent).*
2. **B4 / R3 / E3 (the weak threshold is astronomically small and not explicit).** Dropped, zone M shrinks from about 3.88 × 2^1600 doublings to about ten. The lane would: price what an explicit weak-coupling step costs, or look for a weak-coupling method with usable constants. *Changes an owner decision (F7, "port, do not redo").*
3. **R5 / F3 / E4 (one mechanism, found in a session).** Dropped, the search splits into M1 and M2 and allows long builds. The lane would: run builds with milestones, not two-round lines. *Owner decision.*
4. **R8 / B5 (the seed with its electric part).** Dropped, the target is PASS: no confinement needed. The lane would: look for a neutral single-scale estimate with its own self-improving step.
5. **A2 / A3 (SU(2) and one scalar are the Clay problem).** Dropped, there is a second and third wall after the seed. The lane would: write the gap contract (A0) with W-scope and W-group in it, and prefer group-uniform tools. *Owner decision.*

Also high: R7 (the yardstick) and R4 (the strong side as Kotecky–Preiss).


---

## Step 5: Compare with the earlier work (written 21:00; the closed list is now open)

**What I opened, and how far.** "Read in full" means every line. "Read in part" means the lines named. "Grep" means a keyword search with the hit lines read. I did not read most of the 2350 rows in full; the row index is 1.66 MB and the library holds several hundred notes.

| Source | Depth |
|---|---|
| `library/prior/ym4d-exercise-1208-history.md` (digest, row 2353) | read in full |
| `FINISH.md` rows 2340, 2337, 2350, 2352, 1418, 1326, 1331, 1675, 837, 898, 924, 1386, 1470, 2015, 2020, 2189, 2194, 2197, 2141, 2202, 2208, 2231 | head and RESULT text read in full; brief text read in part |
| `library/cmtej-cruxledger-anthropic.md` (row 2283) | read in full |
| `library/gap-band-ledger-opus.md` (row 1839) | sections 3 to 6 read in full; rest outline |
| `library/gap-obstruction-inventory.md` | sections 1 to 6 read in full (64 obstructions) |
| `library/cmtej-cruxledger-openai.md`, `gap-weakend-inventory-luna.md`, `gap-registry-after-checks-max.md` | outline and RESULT line |
| `library/cmteq-owner-decisions-neon.md` (gates G1', G2, G3), `cmtes-owner-decisions-neon.md` | read in part (the gate text; two decision paragraphs) |
| 14 exercise notes (`gap-crux-exercise{-max,-r858-max,2-max,3-max,4-max,-astra,-agy}`, `gap-bridge-exercise-opus`, `gap-face-exercise-fable`, `gap-flux-exercise`, `gap-form-exercise`, `gap-shape-exercise-astra`, `gap-exercise-dirzeropoint-opus`, `gap-exercise-fable-2128`) | RESULT line only |
| 6 idea notes (`gap-outside-box-max`, `gap-afield-a-max`, `gap-afield-b-max`, `gap-invent-selective-max`, `gap-assume-opus`, `gap-wall-assume-max`) | RESULT line only |
| `agy-exercise/APPROACH_REGISTRY.md` | read in full |
| `committee-snapshot/charter.txt` | read in full |
| `committee-snapshot/committee.log`, `dispatch-queue.md` | first 120 and 40 lines; grep for held items |
| `library/cmteu-sparse-haar.md`, `cmteu-cut-hulls.md` | RESULT line only |
| `ROW_INDEX.md` | grep for 33 method names and authors (counts below), hit lines read for 12 of them |
| `library/open-registry.md`, `library/lit-balaban.md`, `library/lit-large-field.md`, the per-phase committee reports, `cmteu-campaign.md` body | NOT opened (time). Stated in the header list. |

Row-index hit counts (rows whose index line names the term): Tomboulis 20, Kazakov 4, bootstrap 17, tensor network or tensor renormalization 0 (but row 1418 sizes a tensor space), Chatterjee 12, Dobrushin 30, computer-assisted 19, Polchinski 1, log-Sobolev 10, hierarchical 2, Migdal 4, finite subgroup or icosahedral 21, step scaling 4, universality 4, Lüscher 8, van Baal 4, "compact simple" 0, stress tensor 2, SU(3) 6, Knabe 2, Mack 14, Fröhlich 12, Seiler 19, Göpfert 3, large N 24, Eguchi 2, adiabatic or Ünsal 0, gradient flow 2, heat kernel 11, Villain 18, perfect action 0, interval arithmetic 0, operator product 0.

### 5.1 The conclusions of step 3 against the record

| Item | Already in the earlier work? | Where | Search scope for a "new" mark |
|---|---|---|---|
| C1 seed = saturation of Z((2D)^4) <= Z(D^4)^16 | yes | rows 2080, 2206 (`TorusData.phi_double`), CRUX_STATEMENTS | n/a |
| C2 at fixed coupling, entrance iff no constant term; constant c gives 15 c | yes (found again) | row 1032 (Proposition CAS-0, Corollary GS, "(NO-CONST)"; "the constants log m" as fixed points), row 1031 (Lemma FLOW), row 2283 ("15 log 2"), CRUX ("15 log c"), row 2350 ("a defect floor above 1/100 (twins, per-torus factor) falsifies the crossover node") | n/a |
| C3 the seed is a statement on the bare Wilson function along (beta_k, r L^k) | yes | row 837 ("(SEED-FP) ... a statement on the actual measure"), row 2344 | n/a |
| C4 entrance forces E_1 D >= 6.67; theta_j <= 1/3000 suffices | partly | row 2325 (fold form), row 2262 (Lemma E, threshold 1/1568), row 988 (Lemma FLOOR: "no seed below the massless floor (side times gap above 17.04)"; corrected at the end of the run: I had cited row 1302 with a figure that I could not find again). My two numbers were not compared line by line with these. | n/a (not claimed new) |
| C5 a fixed-coupling estimate has no consumer without transport | yes | row 1326 step 1 ("Every finite form ... gives a gap at one coupling only"), check 1331 ("still needs uniform transport and base coverage"), rows 916, 917, 924 ((UNIV-K), OPEN) | n/a |
| C6 order-one accuracy on an order-volume quantity | yes | row 1326 ("one part in 10^10 of the free energy") | n/a |
| C7 entrance near ten correlation lengths | yes | row 2283 section 4 (r sqrt(sigma) about 2.9), row 837 (GUIDE beta_W 2.3 to 2.6) | n/a |
| C8 five properties a proof must use | yes | row 1386 ((a) to (i), (t1) to (t5)), row 1674 ((N1) to (N7)), the test table of `parts/gap.md` | n/a |
| C9 smallest carrier Phi(k, r) | yes | row 2344 (`SeedSA`), row 2337 Q4 (r free) | n/a |
| C10 the abstract torus structure cannot give the entrance | yes | row 1003 (Proposition NP), row 998 (Lemma PT), row 2350 (abstract comparators) | n/a |
| C11, C11' three zones; the middle is a long weak part plus a short core | yes | row 1839 section 4.1 ("Two parts of the band are different problems"), rows 1766 to 1803 (FLOOR ladder), row 1470 ("about 1e1040 side-2 steps") | n/a |
| C12 the consumer reads neutral purity, weaker than the seed | yes | rows 1670, 1675 (last sentence), 1679, 1681; N(r) of rows 2281, 2297; row 2337 Q1 | n/a |
| C13 the wall is the comparability of two lattice lengths | partly | "scale lock" of rows 2019, 2057, 2061; row 837 ("no fixed beta_W finishes the proof without a renormalization step to that scale"); row 2350 nodes F and B. I did not find the one-inequality form "entrance length <= C times the asymptotic-freedom length". | grep `two lengths`, `scale lock`, `first passage` in ROW_INDEX only; not a full search, so I do not mark it new |
| C14 only finiteness is needed; the T6 form | yes | row 2338 (the 9/1000 form), row 2337 Q4 | n/a |
| C15 the price as three capabilities | partly | row 1386 (K-I, K-II), rows 1418, 1468 to 1470, 2189, 1839 section 6; row 2197 ("entry contains the whole weak-to-strong crossover") | n/a |
| C16 the Clay text asks for more than the scalar hierarchy and for every group | yes | row 2208 (Jaffe-Witten pp. 5-6, 12; tensor-product example PROVED), rows 2202, 2231, 2048 | n/a |
| Toy (b): a massive free scalar enters at m D about 10 to 12 | yes in kind | row 2326 ("PROVED for the massive nearest-neighbour Gaussian"; its guide gives a signed threshold near m r = 9.6, close to the 10 to 12 of toy (b)), CRUX ("massive free field passes") | n/a |

### 5.2 The ranked assumptions of step 4 against the record

| Rank | Assumption | Already questioned? | Where |
|---|---|---|---|
| 1 | R2/H1/H4: no transfer statement from a small coarse lattice to the family | yes | (UNIV-K), (ONE-K): rows 916, 917, 924, 925; row 1326 ("its datum has no numbers"); row 1386 (recommends "(A1) = (UNIV-K) in rate form") |
| 2 | B4/R3/E3: the weak threshold is astronomically small and not explicit | yes | rows 1464, 1470 ("closed on the record by count"), 1766 to 1803, 1847 (release step form), 2189 ("no explicit weak endpoint") |
| 3 | R5/F3/E4: a row must find its mechanism inside one session | partly | owner 2026-11-22 "build the missing tool"; rows 1418 to 1437 (a tool build that ran five days and then stopped); row 2345 (two-stage campaign format, 12 h); gate G1'. I found no row that questions the session length itself. Search: grep `session`, `campaign`, `build` in the digest and the committee log. |
| 4 | R8/B5: seed with the electric part, or the neutral statement only | yes | row 2337 Q1 (in short: the target is "E(r) or N(r) on one family" with E(r) primary, and the held neutral-seed brief is not run); the brief `neutral-seed` was written by a committee member and HELD seven times (committee.log lines 55 to 125) |
| 5 | A2/A3: SU(2) with one scalar hierarchy is the Clay statement | yes | row 2208 |
| - | R7 the yardstick | yes | `cmtes-owner-decisions-neon.md` line 38 ("The yardstick is stale"); row 2194 ("the bare-beta endpoint is a proxy") |
| - | R4 the strong side as a cluster expansion | yes | rows 2194, 2197 |
| - | A0: GOAL.md names T0 as the contract and lists the gap under later targets | not found | grep `GOAL.md` in ROW_INDEX: 5 rows, none on this point. Row 1597 notes "no gap entry in open-core.md". Small; bookkeeping only. |

### 5.3 Corrections to my inventory, with credit

- **The computer-assisted route was tried, not only sized.** My step 2 listed "certified computation" as an untried class. The record has four passes: row 1326 (Claude Fable 5.2; decision NO; narrowed by check 1331, gpt-6.2-astra), rows 1418 to 1437 (gpt-6.2-astra with Claude Opus checks; a block-step sizing, a Lean build of the 2D Haar gluing, then a search for a locally selective coefficient that ended null), rows 1468 to 1470 (Claude Opus; "closed on the record by count"), and row 2015. Check 1675 (gpt-6.2-astra) says "'only carry' and 'ruled out by cost' overstate rows 1418/1468-1469".
- **The bootstrap route was tried and closed.** Rows 714, 755, 761 (reading), 1496 to 1502 (trigger R8: "an admissible certificate method ... with no consumer"), 2141, 2156, 2161 (Lemma D: "the centre-twisted sector solves every bounded local template"). My step-3 note treated loop-equation certificates as open.
- **The Tomboulis route was tried.** Rows 797 to 801, 1025, 1029; row 2141 names the Ito-Seiler gap.
- **The finite-subgroup twin was already narrowed.** `gap-assume-opus.md`: the binary icosahedral group "does not bind at order one (freezing near beta 5.7, GUIDE)". This is my step-2 remark, found again.
- **The obstruction inventory (2026-12-01, Claude Opus 5.5) already reports scope inflation**, with 8 items at HIGH priority. Check 2020 then reopened one dropped route. I had planned to present scope inflation as a finding of step 6; it is the record's finding.
- **Fourteen earlier exercises** ran on parts of this wall. Exercise 2 (row 878) says "the fresh pass re-derived the lane's idea list ... almost one for one, which I read as saturation of reformulations for this model". My fresh pass did the same.

### 5.4 What the fresh pass added, and what it only found again

**Found again (credit to the rows above):** C1 to C12, C14, C16; the toy; ranks 1, 2, 4, 5 and R4, R7; the three zones; the entrance near ten correlation lengths; the finite-subgroup narrowing.

**Added (all small, none checked):**
1. The one-inequality form of C13 (not marked new; search was partial).
2. A0, a bookkeeping gap: the lane's GOAL.md contract is still T0; the gap has no contract text there.
3. Rank 3 as an assumption about the work format, not about the mathematics. It is examined in step 6.

**What the comparison says about this exercise.** The record's map of the wall is the map I drew without it. I found no error in the map. So a result of this run, if any, must come from step 6 (the filters and verdicts) or step 8 (a test), not from a new description of the wall.

### 5.5 Addendum to step 5 (written 21:17, after more reads): two of my own conclusions corrected by the record

Rows read for this addendum (head and RESULT text): 1332, 1335 (Theorem T and its check), 1456 (Lemma TAIL), 1391, 1392 (the ultraviolet carry), 1009, 1010, 1011 (the two-dimensional architecture), 2257, 2262, 2140, 1697, 2128 to 2141 (index tails).

1. **C13 was too strong as I wrote it.** I wrote that the entrance length must be bounded by a constant times the asymptotic-freedom length, with no slack in the exponent. That is what `SeedSA` says literally. But the record has a second sufficient set with slack: Theorem T (row 1332, Claude Fable 5.2; checked line by line by gpt-6.2-astra, row 1335, "HOLDS AFTER CORRECTION"). It gives the first-passage seed from three inputs: (A1) the ultraviolet carry (UNIV-K) in rate form; (A2) a seed at every bare coupling above beta_w at a size at most C exp(c beta); (KER) one inequality on one pair of tori at beta_w; with the rate fit (A3): c below (3 pi^2/11)(1 + log(1/q)/(4 log L)) (row 1456, Lemma TAIL), "about 4.04 at q = L^-2". Hand recomputation here (not a pre-registered test; arithmetic only): 3 pi^2/11 = 2.6917; with q = L^-2 the factor is 3/2; 9 pi^2/22 = 4.0375. The asymptotic-freedom rate is 2.69. So a crude bound on the entrance size, within a power 3/2 of the true scale, is enough, given (A1). Mark: C13 corrected; the corrected content is the record's, not mine.
2. **C15 (P-c) was wrong as I wrote it.** I wrote that nothing is needed on the strong side. The record's reading is right: the strong side is where an entrance can be proved by a convergent expansion, so it is the landing place of any chain that follows the block flow (row 2194), and the class proved there is too narrow by its own check (row 2197: "a single-cell term can be at most about 10^-137").
3. **The two-dimensional precedent, which my fresh pass did not have.** OpenAI's posted, unrefereed preprints on the two-dimensional O(4) and O(3) models (read by rows 1009 and 1010, Claude Opus 5.5; I did not open the preprints) cross the band in two dimensions "by one step only": a mixing bound at every fixed bare coupling b with length C e^((4 pi - eta) b), from "a pinned-cell stiffness iteration whose hypothesis is a supremum over every cell, every boundary pin and every strength field", with a gain "from the bracket (commutator) term of a Ward identity" that "is zero for the abelian model"; the flow only carries the result across cutoffs (row 1011 brief text; marks are the record's). Theorem T is the four-dimensional transcription of that architecture. The port of the mechanism failed (rows 1011 to 1021; Theorem BH), because in four dimensions a supremum over pins is false: two pinned neighbouring hyperplanes carry the three-dimensional O(4) model, which orders (row 1013 Lemma SLAB; row 1072 Proposition CA-FAIL). The typical-boundary form was then tried at length (rows 1378 to 1599, 2128 to 2139) and stopped at the neutral shell covariance.
4. **(A1) is not in the account.** Row 1391: the two-cutoff comparison is "the assumed input E3" of the Sussman-Alpoge outline; "no matched-cutoff estimate is proved there". About forty rows (1391 to 1422, 1557 to 1596) worked on it; it is open.

So the record's exact price, which I adopt in place of C13 and C15: **the gap for this family follows from `SeedSA` directly, or from (A1) + (A2) + (KER) with slack 3/2 in the rate.** (A2) is the lattice problem that has been open since the 1970s, in a weakened rate form. (A1) is weak-coupling work of a known kind. (KER) is finite and far beyond exact computation (row 1326).

---

## Step 6: The discard tests and the methods set aside (started 21:18)

Sources: the digest (section 2), the obstruction inventory (64 obstructions, 2026-12-01), the band ledger, the rows read in step 5. I list families, not single rows. The inventory's 64 single obstructions are not repeated one by one; I give its sections. Rows 1 to 700 are at digest depth only. "Record verdict" is the record's word, with the check row. My verdict follows in 6d.

### 6a. Every method the record set aside (family level)

| # | Method family | Rows | Record verdict (who checked) |
|---|---|---|---|
| 1 | Local excitation, external field, upper-chain witnesses | 1-66 | counterexamples to LIFT and local removal (21, 38); nonlinear coercivity open |
| 2 | Heavy wall, seam, rarity, multi-jump | 30-60 | one-window obstruction (54); stopped |
| 3 | Existence side: T0 clauses, Balaban port, account port | 69-654 | conditional port with open leaves; not a gap method |
| 4 | Nontriviality and first-passage targets, gateway tree | 479-595 | open interfaces; large-field rounds paused |
| 5 | Small-coupling seed by polymer bounds | 655-730 | works below 1/12800, later below 0.816 (see 29); "order-one coupling remains crux" |
| 6 | Even thermal sums, a step for the neutral sector alone (ES, EV-STEP) | 731-770 | "ES-1 fails linearly" (751, check 753) |
| 7 | Loop equations and positivity bootstrap certificates | 714, 755, 761, 1496-1502, 2141, 2156, 2161 | no cross-volume content; "no consumer" (trigger R8 closed); "the centre-twisted sector solves every bounded local template" (2161) |
| 8 | Block criteria: worst-case, annealed, big-block | 836-852, 1854, 1889 | ceilings 0.775, 0.52, 0.5466 for the stated rules (checks 841, 1865, 1910) |
| 9 | Twist and vortex free energy; Tomboulis-Yaffe, Mack-Petkova; Migdal-Kadanoff comparison | 771-801, 1025, 1029, 2163 | missing sign in the crossing step (the Ito-Seiler gap); check 1675 counts these as real attacks that failed |
| 10 | Transfer, relative entropy, seam, K-flow | 771-997 | group-blind forms fail the twins |
| 11 | Motion in the coupling at fixed lattice: virial, level form, linear law, CLIMB | 708-720, 878, 1072, 1332, 1610-1646 | level form fails (1617-1619, three authors); CLIMB carries a seed up by at most 8.7e-9/n^4 (1332; check 1335) |
| 12 | Anisotropic bridges, face first | 1072, 1103 | no monotone bridge; CA-FAIL (check 1074, 1908, 1914: holds with corrections, "NOT a ceiling for the whole-block test") |
| 13 | Port of the two-dimensional pinned-cell iteration | 1007-1021 | Theorem BH: the direct port fails; supremum over pins false in four dimensions |
| 14 | Changes of frame, exact reformulations with a global symmetry | 1004, 1016 | "No frame change found here moves the wall" |
| 15 | Limit sets of the scale flow, rigidity, entropy forms | 1017, 1031 | no rigidity; "(BDD-Delta) ... no soft proof" |
| 16 | Quantum information, operator algebras, geometric analysis | 1032 | twelve fail, one wounded with no route |
| 17 | Invented selective mechanisms C1-C9 | 1013 | none survives |
| 18 | Neutral trace, whole-face likelihood | 998-1377 | "no row crossed the wall" (1378); 29 checks found restatements |
| 19 | Selective mechanism on typical fields, kinds K-I and K-II | 1378-1599 | no candidate passes; "no first lemma to attack in the band" (1386) |
| 20 | Verified computation of the seed | 1326 | decision NO; check 1331 narrows two blocks (cost bound covers state vectors only; signed Gaussian enclosures not blocked) |
| 21 | Computer-assisted block step at order-one coupling | 1418-1437 | finite; two implementations fail on cost and on their own error test; the ring response is "essentially null in 4D" (1429) |
| 22 | Step certificates on the weak side (K-II by count) | 1468-1470 | "closed on the record by count"; check 1675: "'ruled out by cost' overstate[s]"; scope corrected by check 2026 |
| 23 | Ultraviolet carry (UNIV-K), Theorem T, shrink the box | 916-925, 1332-1335, 1391-1422, 1557-1596 | Theorem T holds (1335); (A1), (A2) open |
| 24 | Purity, W-mix, information theory | 1600-1840 | the W-mix forms equal the seed (1602-1607) |
| 25 | Large-N ladders | 1720-1781 | "no bridge from large N to N = 2" (ARGUED; 1785 checked the proved pieces only) |
| 26 | Finite subgroups | 783, 800, 804, `gap-assume-opus` | tests only; 2I does not bind at order one |
| 27 | Curvature, Bochner, Bakry-Emery, log-Sobolev | 968, 1477, 1812, 1819 | stops at 17/9 or below (method only) |
| 28 | Frozen-exterior block gaps (WELL, CHIMNEY) | 1753-1789 | real obstruction to sup-form block gaps only (checks 1757, 1786; Lean) |
| 29 | Strong-side Kotecky-Preiss ladder on the bare weight | 1841-2188 | succeeded to 0.816009490 (2187); no consumer on the family |
| 30 | Effective-action Kotecky-Preiss class | 2194, 2197 | holds; entry of a blocked marginal open; tolerance 10^-137 |
| 31 | Explicit weak step: FLOOR ladder, STEP-1, W-par, CURV-L | 1751-1803, 1826-1832, 1841-1926, 2189 | one explicit step at y >= 2^(2^41) that does not return to its class; STEP-1 coefficient right (1831) but "no engine"; scopes corrected by checks 2023, 2026 |
| 32 | Stiff signed engine (BG-SD-FLOW) | 1835, 1851 | "dead", then "UNDECIDED, not dead" (audit 1907) |
| 33 | Middle architecture; one-face probes; exact-marginal entry | 1915-1964 | twins refute each sufficient set proposed |
| 34 | Typical exterior at the strong edge: Haar mean, flat-region price, annealed consumer | 2128-2139 | "ends at the neutral shell covariance (9): the same S2 wall" |
| 35 | Small-lattice inequality search | 1304, 1308, 2140 | Griffiths and association forms refuted (K1); five local survivors, unchecked |
| 36 | Committee probes F to U: cuts, collars, walls, E(r), N(r), pressure, clusters, low-energy complement, sparse Haar, cut hulls, the campaign | 2198-2352 | each ends at a named open inequality; last: node B (2350), "STAGE 2: NOT CERTIFIED" (2352) |
| 37 | Common limit of the two constructions; field content | 2202, 2208, 2231 | no bridge between the limits; the full field content is part of the problem |
| 38 | Tools from the Alpoge proofs (RH; Phase T) | 1481-1487, 1688-1697, 2341-2344 | no tool transfers |

Not set aside, for contrast: the consumer chain (rows 1652-1671, 2344, 2348), the propagation (2080, 2206), the strong endpoint and the class theorem. These are results.

### 6b. First principles on the blockage

**The blockage in one sentence.** Every method on file is of one of three kinds, and the entrance needs a fourth: (i) class-wide statements (reflection positivity, convexity, chessboard, doubling), which the twins also satisfy; (ii) statements that read the group and the dimension but are controlled by a small parameter (beta below 0.82, or inverse coupling above 2^2800); (iii) exact identities with no sign; the entrance needs (iv), a statement that reads the group and the dimension and holds with no small parameter.

What mathematics has of kind (iv), anywhere (literature marks: recalled unless a row is named):

| Kind (iv) tool | Where it works | Why it is not available for SU(2) in four dimensions (record) |
|---|---|---|
| Correlation inequalities (Griffiths, Ginibre, FKG) | abelian and ferromagnetic models | Ginibre step open for SU(2) (row 2257); Griffiths and association forms refuted on small tori (rows 1304, 1308, 2140) |
| Exact solution | two-dimensional gauge theory, integrable models | no exact block map (row 1010: "no analogue of the band step") |
| Large N | N to infinity, 1/N expansions | N = 2; "no bridge" (ARGUED, rows 1779, 1781) |
| A stiffness iteration with a bracket gain, uniform in pins | two-dimensional O(3), O(4) (OpenAI preprints, rows 1009, 1010; unrefereed) | the supremum over pins is false in four dimensions (CA-FAIL); the typical-field form has no closed class (rows 1378-1599, 2128-2139) |
| Rigorous computation | low-dimensional maps, hierarchical models, 2D tensor steps near trivial fixed points | no affordable representation of the exact four-dimensional block step (row 1418); no finite sufficient statement without (A1) and (A2) (row 1326) |
| Duality and Coulomb-gas methods | U(1) in three dimensions (Gopfert-Mack) | abelian |

This table is the wall seen from the method side. It agrees with row 1386 ("an exact carry with a sign ... (K-I) or a renormalization step at order-one effective coupling (K-II)"). I add nothing to it.

**Does the blockage come from the way the methods were tried?** I looked for three patterns.
- *Session length.* Most rows are single sessions of minutes to hours (row 1418: 28 min; row 2350: 58 min; row 1326: 42 min). A tool that needs weeks of building was started once (rows 1427 to 1437, the Haar gluing in Lean) and then left when its first signed coefficient came out null. This is a property of the work format. It does not create the wall: the wall is also where fifty years of work by hand stopped. But it does mean that the record's verdict on kind (iv) "rigorous computation" is a sizing verdict from short runs, not a failed build. Mark: reading.
- *Worst case in place of typical.* Found and corrected by the record itself (owner 2026-11-22; rows 1378, 2128).
- *Bare coupling in place of effective action.* Found and corrected by the record itself (owner 2026-12-05; row 2194).

### 6c. The discard tests, each in its valid logical form

A test refutes an argument when the argument's hypotheses hold in a model where its conclusion is false, and that falsity is a theorem. If the falsity is a belief or a number from simulation, the test is a constraint under that belief. If the model's status is open, the test is a price, not a refutation. A test binds only arguments, never methods, and never a lemma whose conclusion is true in the twin.

| Test | Fact behind it, and its status | Valid form | Kind | Range where it binds | Use in the record | My verdict |
|---|---|---|---|---|---|---|
| Weak 4D compact U(1) | massless phase: theorem for the Villain weight (Guth; Frohlich-Spencer; recalled, and row 1904: "for the VILLAIN action, not Wilson cosine"); Wilson cosine weight: simulation | an argument for the entrance whose every hypothesis holds for Villain U(1) at weak coupling is wrong | refutation for Villain-compatible arguments; constraint under a belief for arguments that use the Wilson cosine form | weak coupling only (above the U(1) transition near 1.01); at strong coupling U(1) has a gap, so the test is void there | gate G1 of the crux card; (t1) of row 1386; header G1' | valid in range. Scope note: it binds arguments. Applied to a method of enclosure or computation it is a soundness check (the certificate must fail on U(1) data), not a reason to drop the method. In row 1418 it was used beside two direct technical failures, so no verdict changes. |
| Weak 5D SU(2) | no entrance at weak coupling: belief and simulation (row 1386: "belief-grade premise") | as above | constraint under a belief | weak coupling in five dimensions | (t2) | valid as a routing rule; not a refutation. The record says so. |
| Coexistence twins (TWIN family; fourth twin) | constructed weights with a first-order transition (rows 1915, 1948; checks 1917, 1952: with corrections) | an argument that reads the weight only through group, dimension, reflection positivity, positive characters, one well and the quadratic form cannot give an entrance at every coupling | refutation (construction) | arguments that read only the listed properties | kill test for middle architectures | valid as reported; not re-derived. |
| Hidden spectator (a factor with c ground states adds 15 log c) | exact (C2; rows 1032, 2350) | an argument must read the whole state space | refutation | all | G1' header | valid; I re-derived it in step 3. |
| Massive free field passes | exact (my toy (b); row 2326) | a criterion that a massive free field fails is too strong to be the entrance | positive control on criteria | all | row 2329 (K1 for the complete-cut inequality) | valid. |
| Free photons fail | exact Gaussian computation (row 2262: "V = 25.1 and theta_0 = 0.0266 at every box size"; my follow-up to toy (a) agrees in kind) | a criterion that free photons pass is too weak | refutation of criteria | all | T2 of the committee tests | valid as reported; not re-derived (my toy (a) was badly posed). |
| SU(N >= 5) bulk transition; the mixed-action line K7 | simulation (row 1838, 1904) | an argument uniform in N, or valid on the mixed-action line, cannot give an entrance at every coupling | constraint under a belief | arguments uniform in N or in the action family | README of the ladders ("K7 rule") | valid as a constraint; exercise 3 (row 998) already marks K7 "belief-grade". |
| Finite subgroups Q8, 2T, 2I | deconfined above a freezing coupling: theorem in kind for finite groups at weak coupling (recalled); the freezing values 1.15, 2.15, 5.7 are simulation | an argument that holds for the subgroup above its freezing coupling is wrong | refutation above the freezing value | 2I binds only above about 5.7, so not in the core 2.2 to 2.5 | rows 783, 800, 804, re-judged by `gap-assume-opus` | valid in range; the record already narrowed it. |
| Would also prove the 2D O(N) gap (the filter of row 1003: "or it would also prove the open fixed-N gap of the 2D O(N) model, N at least 3") | at the time an open problem; now claimed by the OpenAI preprints (unrefereed) | none: "a price and a routing rule, never a refutation" (row 1003) | price | - | row 1002 filter, corrected by row 1003 | corrected by the record. With the preprints the filter is moot: a method that also proves the 2D gap is now what one wants. |
| "Equivalent is not progress" (rule 13 (d); blocklist G2) | a rule about the ledger | a restatement of the target does not reduce it | accounting rule | the yardstick | G2 | valid as accounting. Scope note: it says nothing about whether a restatement makes a tool applicable; the record keeps that open ("each equivalence needs its own check", row 1680). No case found where it removed a route with a live tool. |
| "No consumer" | a rule about the ledger | a result that no chain consumes moves no endpoint | accounting rule | all fixed-coupling results until (A1) or exact transport exists | trigger R8; the strong endpoint itself | valid. It follows that the whole strong endpoint has no consumer; the record says so (row 2194). |
| Kill kinds K1-K4 and one repair round (rule 13 (g)) | process | - | allocation rule | - | - | valid as allocation. It is not evidence about a route's truth; the record does not use it as such. |
| G1' (untried mechanism, falsifier named in the brief) | process | - | allocation rule | current-model proof briefs only; checks and new-model runs exempt | pause of row 2340 | valid as allocation. Its premise is that a mechanism "K3 on file" is exhausted for current models. For hand proofs this is a fair reading of 2350 rows. For builds (kind (iv) "rigorous computation", and the explicit weak step) it is untested: those were sized, not built. See 6d item B. |
| G3 (no uncalibrated physical side) | arithmetic (row 2336: s = 2 lies exp(Theta(2^1600)) below confinement) | - | hygiene | - | - | valid. |
| CA-FAIL (uniform mixing over all pinned exteriors fails above 4 G_3 = 1.0109) | Frohlich-Simon-Spencer long-range order for the pinned slab (cited; checks 1074, 1908, 1914) | an argument that needs mixing uniform over all exterior pins is wrong above 1.011 | refutation | sup-over-pins arguments only; "leaves cube-only conditions, invariant readouts and typical-boundary criteria open" (check 1331) | stop of the strong-edge local methods; kills the 2D port | valid in range, as the checks state it. |

**Hand recomputations of numbers that steer decisions** (floating point, guide only; done here because Neon's decision notes are "Not checked by another model"; first done inline; now reproduced by `scripts/recompute_steering_numbers.py`, step 8.3):
- Theorem T slack: 3 pi^2/11 = 2.6917; 9 pi^2/22 = 4.0376. Agrees with rows 1332, 1456.
- N(r) at aspect 512 over r sqrt(sigma) in [0.1, 5], with T_c/sqrt(sigma) = 0.709 (recalled): T/T_c from 7221 to 144. Agrees with "144-7219" in `cmteq-owner-decisions-neon.md` Q1.
- Onset of N(r) at aspect 512 in an ideal glueball-gas model (one scalar of mass 3.7 sqrt(sigma), recalled): r sqrt(sigma) about 3100, T about T_c/4.3. Agrees in size with "hundreds or thousands of string lengths" and with "T_c/4.6" of row 1832.
- Entrance of E(r): D a sqrt(sigma) = 2.81, 2.95, 2.93, 3.05 at beta = 2.2, 2.3, 2.4, 2.5 with D = 6, 8, 11, 16 and recalled string tensions 0.469, 0.369, 0.266, 0.1905. Agrees with "r sqrt(sigma) about 2.9" of row 2283.
None of these is a proof step. All four agree with the record.

### 6d. Every verdict judged again

Marks: "valid as reported; not re-derived" means I read the verdict and its check and found no reason to doubt it; I did not redo the proof.

| # (6a) | Verdict | Why |
|---|---|---|
| 1-4 | moot for the gap | existence side or older targets |
| 5, 29 | valid as results; valid only in range as progress | proved; no consumer on the family (the record's own reading) |
| 6 | valid as reported; not re-derived | check 753 |
| 7 | valid in range | proved content: local templates have no cross-volume content and are solved by the twisted sector (2161). It does not cover certificates that compare two volumes; none is known (761). |
| 8, 12, 28 | valid only in range | each ceiling is for a stated rule or for sup-form conditions; the checks say so (1865, 1910, 1914, 1757) |
| 9 | valid as reported; not re-derived | the missing step is the one Ito and Seiler named (recalled; row 2141 cites it) |
| 10, 14-18, 24 | valid as reported; not re-derived | |
| 11 | valid | CLIMB is the right arithmetic: with a derivative bound of order n^4 the total climb sums to a constant times n^-4. A linear law in place of n^4 would be kind (iv); none on file. (Corrected in step 8.1, third try: a bound with any positive power of n still sums to a constant; the form that carries is the logarithmic rate (VIR_K) of row 708.) |
| 13 | valid | Lemma SLAB is a short exact computation (two pinned hyperplanes give beta tr(U_x U_y^-1) on the links between them); with it the supremum hypothesis of the 2D proof is false in 4D above the 3D O(4) ordering point. I re-derived the slab reduction by hand; the ordering threshold is cited. |
| 19 | valid as a report of search; not a theorem | "no candidate found" is a statement about the search |
| 20 | valid in the narrowed form of check 1331 | the cost floor is for explicit state vectors only; the decisive reason is the other one: no statement on file is both finite and sufficient |
| 21 | valid for the two implementations tried; **too strong if read as "computation is closed"** | A. see below |
| 22 | corrected by the record (checks 1675, 2026) | |
| 23 | valid | Theorem T checked; (A1), (A2) open |
| 25 | too strong if read as a theorem; the record marks it ARGUED and the inventory flags it HIGH | no change from me |
| 26, 27 | valid in range | |
| 30 | valid; the check's own caveat is the important part | the class is too narrow by more than a hundred orders of magnitude for a real blocked action |
| 31 | valid in range after checks 2023, 2026 | "a new step may use the same map with another readout" (band ledger 5.2) |
| 32 | undecided (the record's corrected word) | |
| 33-36 | valid as reported; not re-derived | |
| 37 | valid; and it matters for scope (W-scope) | |
| 38 | valid as reported | |

**A. Rigorous computation (families 20-22).** What is established: (1) no finite statement is sufficient without (A1) and (A2) (row 1326 step 1, check 1331); (2) one tensor presentation with a scalar-radius certificate cannot hold its error over eight doublings (row 1418, inequality (2); check 1420); (3) one locally selective coefficient is null (rows 1425, 1429). What is not established: that no representation of the exact block step has a certificate that closes. Check 1675 says this in its own words. So the valid form of the verdict is: "closed for the presentations tried; no finite target exists yet". The reopen condition has two parts and both are named in the record: a finite sufficient statement ((A1) with a rate, then (KER)), and a representation with a contracting error. Neither is in sight. Nothing comes back from this correction except the wording.

**B. The pause (row 2340) and gate G1'.** The pause rests on "the brainstorm inventories contain no untried G1' candidate" (`cmtes-owner-decisions-neon.md` line 12). This exercise is one more pass over the same ground, with the attack files closed for the fresh steps. It is not independent: a model of this family wrote many of the rows. It found the record's map again and no untried mechanism (step 5.4). That is weak evidence for the premise of the pause, from a run that did not open the committee's reports until step 5. It is not a proof that no mechanism exists.

**C. A filter that I had expected to correct and did not.** I expected the twin gate to be used as a refutation where it is only a constraint. The record already carries the distinction (rows 998, 1003, 1680, 1904, the inventory, checks 2020, 2023, 2026). I found no current brief or decision that depends on the stronger reading.

**Result of step 6.** No discard test is false in its valid form. No verdict that steers a current decision is wrong. Two verdicts are too strong if read without their checks (21 and 25); the record's checks already say so. One of my own filters fell: my step-3 belief that the exact asymptotic-freedom rate is needed (C13) is too strong; Theorem T allows a factor 3/2.

### 6e. Addendum (written 22:22, at the end of the run): two families that 6a missed

The fourth try of step 8.1 ended at "Route Z" of the record. Route Z is not in the table of 6a, and neither is its companion "Route T". Both come from the first gap skeleton (row 676), which I had folded into families 5 and 11. The skill says that no set-aside method is skipped, so they are judged here. The table of 6a followed the record's obstruction inventory and the rows that I read in step 5; other early families (rows 655 to 730) may be folded in the same way.

| # | Method family | Rows | Record verdict (who checked) | Verdict in valid form (mine) |
|---|---|---|---|---|
| 39 | Route Z: zeros of the partition function in the complex coupling; a zero-free region (ZF_B) carries the strong-coupling seed along the real axis | 670, 676, 677, 681, 685 to 697, 978, 988 to 996, 1076, 1190, 1293, 1364, 1517 | Theorem A: no zero for \|Re β\| ≤ 1/10 and \|Im β\| ≤ 10^-7 on every box with free walls (row 677, Claude Fable 5.2; check 685, Claude Opus 5.5, "Checked line by line and HOLDS"). Proposition B of row 677: "no hypothesis in which the zero-free radius shrinks with the gap can cross the region of coupling of order one". Row 988 names the strip width 11/(6 pi). Row 1517: "Route Z complex couplings returns to Way 2" | Valid as reported; not derived again. Proposition B is a discard test with a stated range: it stops continuations whose radius is derived from the gap. It does not bear on a strip of fixed half-width, and the record has that form (row 988). A strip needs a mechanism at order-one coupling; none is on file. Step 8.1 (fourth try) adds one line: with the room of Theorem T a half-width above 11/(9π) would be enough. Nothing comes back. |
| 40 | Route T: thin torus with a twist, crux (AC') | 676, 678, 690, 691, 697, 859, 1005, 1273 | "(AC'-lat) is not proved and no counterexample is found; each of the three routes fails in three ways" (row 678, Claude Fable 5.2, "no other model has checked it") | Taken as reported; not derived again. The later twist rows are in family 9. |

After this I searched FINISH rows 655 and later for named routes ("Route X", "Way n", "K-I", "K-II") and compared the names with this file. Two more names were absent: Routes A and B of row 814 (an earlier exercise by gpt-6.2-astra; check 824 by Claude Opus 5.5: "HOLDS; nothing FAILS" for every checked statement). Route A ("finitely many scalar transfer moments cannot certify a gap") belongs to family 7. Route B (an exact Gaussian enlargement; "full-manifold positive curvature fails at every beta") and Route C of the same row (a Hessian certificate "for beta below 11/48") belong to family 27. Taken as reported; not derived again. A search by names finds only named routes, so this is not a proof that the family table is complete.

The result of step 6 does not change: I found no discard test that is false in its valid form.

---

## Step 7: Routes: generate, try to kill, rank (written 21:45)

`PROOF_SEARCH_GOVERNANCE.md` was read again before this step (all 126 lines).

### 7.0 Exact target contract (governance; the lane has no such text for the gap, see A0)

| Field | Content |
|---|---|
| Target statement | The Jaffe-Witten problem: for every compact simple group G, a quantum Yang-Mills theory on R^4 exists and has a mass gap. Working target of the lane: `SeedSA L M g₀ r` for one r ≥ 1 (step 1), which the kernel consumer turns into `HasMassGap` and `HasUniqueVacuum` for one scalar hierarchy of SU(2). |
| Quantifiers and domain | One r, fixed before the cutoffs; infinitely many cutoffs k; the same coupling on both tori; (L, M, g₀) of the fixed-observable limit. |
| Allowed premises | Definitions; the Sussman-Alpoge release as a Lean-built input; theorems proved in the lane; literature rebuilt in the lane. |
| Forbidden weakenings | A gap at one cutoff or one bare coupling with no consumer on the family; a statement on another family without its consumer; a guide or Monte Carlo as a proof step; a restatement counted as progress. |
| Required edge cases | Early cutoffs (finite prefix); odd and even sides; the electric sectors (the seed includes all eight). |
| Completion witness | A Lean proof of `SeedSA` (or of another estimate with a kernel-checked consumer), axioms as in row 2344. For the Clay text also: the same for the full local algebra and for every compact simple G (W-scope, W-group; row 2208). |
| Outcomes that do not count | "Equivalent to the seed"; a new strong endpoint in the bare coupling; a conditional theorem whose new premise is not proved or checked strictly weaker (rule 13 (d)). |

The contract is neutral: a checked proof that the seed fails for every r on the family would also end the search (step 1, "No-go"). Pass P6 below looks for one and finds no reason to expect it.

### 7.1 Sources of routes

(a) The ranked assumptions of step 4 (transfer from coarse lattices; the weak threshold; session-sized work; the electric part; scope). (b) Step 6 returned no tool: no discard test fell. (c) The form of the target with slack (Theorem T, step 5.5). (d) The "kind (iv)" list of 6b.

### 7.2 Passes

No subagents were allowed. Each pass is a separate pass by this model with a neutral brief. They are not independent of each other or of steps 3 to 6. Each brief is: the precise version of step 1, the assumptions table, and one sentence of scope. After each pass I searched the record for its return and give the match.

**P1. Brief: "State the weakest statement that carries an entrance from one cutoff to all later cutoffs."**
Return (dependency reduction). If the unit-scale effective theories of cutoffs K and K' ≥ K agree on a box of ℓ^4 unit cells up to an error ε(K, ℓ) in log Z, and the entrance holds at cutoff K_0 on box ℓ with margin above 17 ε(K_0, 2ℓ), then it holds at every later cutoff. With ε ≤ C ℓ^4 q^K (errors per unit volume; q = L^-2 for corrections of order a^2), the admissible box is ℓ ≤ c L^(K/2). So an entrance at one cutoff K_0, on a torus of at most c L^(3 K_0/2) lattice spacings, is enough.
Match: this is Theorem T (row 1332; check 1335) with (UNIV-K) of rows 916 to 925 and Lemma TAIL (row 1456). Found again; nothing added. The carry itself, (A1), was worked on by sixteen rows and then stopped by decision (row 1586; check 1596: "STOP the dedicated (A1) proof slot under Rule D1 (the decision HOLDS AFTER CORRECTION)"), until "(A2) or a band engine with a stated loss exponent has a method".
Physical sanity of the rate (recalled, not a proof): lattice artifacts of the Wilson action are of order a^2 up to powers of the coupling (Symanzik; Husung, Marquard and Sommer for the powers). So q = L^-2 is the natural value and the slack 3/2 is not an artefact.

**P2. Brief: "At one fixed bare coupling, what must be proved, in the weakest form the family can consume?"**
Return (exact missing obligation). Given P1: for one sufficiently large β (in practice for all β above the strong endpoint, because no method can single out one), an entrance at some D ≤ C e^(cβ) with c < 9π²/22 = 4.04. In the language of a running coupling: the inverse coupling at scale D must fall by at least (2/3) × 0.2575 = 0.172 per doubling of D on average, where 0.2575 = (11 log 2)/(3π²) is the one-loop value. In words: **prove two thirds of asymptotic freedom without perturbation theory, down to the confinement scale.** The seed at β ≤ 0.816 from the strong endpoint is the base point (KER) (reading of the yardstick text; I did not check that the Kotecky-Preiss statement gives Phi2 ≤ 1/100 at a named D).
Match: (A2) of Theorem T; "NOCRIT with a rate" (rows 708, 1332, 1517 to 1523); the running-coupling form is "(Sigma)" of rows 2214 section 5 and 2262 ("it has no proof of its infrared step"); the paramagnetic form is Route C-I of row 2047 and row 1526. Found again.
Tries made inside this pass, each stopped where the record stopped:
- *Monotonicity in β at fixed D* (Phi2 nondecreasing in β, that is plaquette mean larger on the smaller torus). It would make the entrance set an interval. It needs a Griffiths-type inequality. Record: node B of the campaign (row 2350), Lemma CLIMB (row 1332), small-torus refutations of Griffiths forms (rows 1304, 1308, 2140). No proof route.
- *A Ward identity for a continuous twist.* The two-dimensional proof differentiates in a global rotation of the pins. In a gauge theory a global rotation of a pin is a gauge transformation and costs nothing. The only twists that are not gauge transformations come from the centre, and for SU(2) the centre is Z_2: no derivative. Record: row 1011 ("Compact U(1) has the twist with zero gain, SU(2) has the bracket with no twist"), Lemma CEN+ (row 1016). Found again.
- *Borrow a continuous twist by enlarging the group* (U(2), or an adjoint Higgs field). The U(1) factor carries the stiffness and has no bracket; the limit of the adjoint Higgs family is compact U(1) (row 1004, Lemma GG). Argued here for U(2) in three lines; no gain.
- *The holonomy in the vacuum valley* (Luscher, van Baal; recalled). The crossing is the delocalisation of the eight holonomy sectors. The small-volume expansion stops near 0.7 fm; the entrance sits near 1.3 fm (D sqrt(sigma) = 2.9). Record: rows 656, 702, 1143, 1664 and the twenty toron rows. No rigorous handle.

**P3. Brief: "Can the crossing be a computation?"**
Return (exact missing obligations). Two inputs are missing, and each is a research problem: (i) a finite statement that is sufficient (needs (A1) with explicit constants and an explicit weak-coupling anchor; the anchor on file is at inverse coupling 2^(2^41), row 2189); (ii) a representation of the exact block map in which the error contracts. Record: rows 1326, 1331, 1394, 1418 to 1437, 1468 to 1470, 1675, 2015. Found again.

**P4. Outside lens (dynamical systems and validated numerics; the words "unstable manifold" and "heteroclinic" have 0 rows in FINISH.md and 2 library files).**
Object that changes: not a block step, but the whole flow line. The continuum theory is the one-dimensional unstable manifold of the Gaussian fixed point of the block map; the gap is the statement that this manifold ends in the basin of the high-temperature fixed point. Theorem type: a connecting orbit, proved a posteriori (Newton-Kantorovich on the whole orbit as one zero-finding problem; Lanford and Koch-Wittwer are the fixed-point case). Minimal toy: any finite-dimensional map with a marginally unstable fixed point and a sink.
Return (exact missing obligation, sharper than "a contracting representation"): a Banach space X of gauge-invariant block actions and an exact block map R on it with (1) R defined and differentiable on a neighbourhood of a numerical orbit S_0, ..., S_J; (2) a computable bound κ < 1 for DR(S_j) on a complement of the flow direction; (3) defects ‖R(S_j) - S_(j+1)‖ ≤ δ with δ/(1-κ) inside the Kotecky-Preiss class radius at j = J; (4) S_0 inside a proved local unstable manifold. Row 1418's inequality (2) is the statement that a scalar radius carried forward cannot do this; the a posteriori form does not carry a radius forward, so it is not covered by that inequality. But (1), (2) and (4) are exactly the two missing inputs of P3. What would falsify the lens: a proof that no local norm makes the irrelevant directions contract at order-one coupling. First artifact: a selective exact block map in finite dimension to try it on; none is known for gauge fields (Migdal-Kadanoff maps are not selective, row 1697).
Verdict of the lens: it sharpens the reopen condition of the computation route. It gives no route that can start.

**P5. Misframing pass. Brief: "Argue that the wall is misframed and name the question that replaces it."**
- MF-1. "The wall is posed on the family; the family hides a fixed-coupling problem." True, and the replacing question is P2's. This is Theorem T. On file.
- MF-2. "The band with two endpoints is the wrong picture; the strong endpoint is not on the family's path." The record says it ("the bare-beta endpoint is a proxy", row 2194; "The yardstick is stale", `cmtes-owner-decisions-neon.md` line 38). With (A1) the picture is consistent again: the band is where (A2) is needed. No misframing left.
- MF-3. "The wall is made by the work format: sessions of an hour look for one inequality; the missing things are builds." Evidence for: row durations (28, 42, 58 minutes); rule 13 (c) ends a line after two rounds; the triggers of the pause do not include "a capability was built". Evidence against, and it decides: each build on the list ((A1), the explicit weak step, the computed crossing) is useless without the core step or has an unsolved research problem at its centre (P3). The record made the same call for (A1) (row 1586). So the format does not make the wall. Verdict: fails as a misframing.
- MF-4. "The wall is only about the lattice; the continuum has no order-one bare coupling." The continuum statement has the same content (a theory defined at short distance by asymptotic freedom must be shown to be massive at long distance). No formulation on file or recalled removes the crossing. Verdict: fails.
- MF-5. "One inequality from Clay" overstates the position. After the seed the Clay text still asks for the full local algebra and every compact simple group (row 2208; C16). This is a correction to the plain description, not to the wall. On file.
Result of the pass: I could not make the case that the wall is misframed. The only replacing question that survives is the record's own (Theorem T).

**P6. Counterexample pass. Brief: "Could the seed be false on this family for every r?"**
Return (falsifier sought, none found). The ways it could fail are f1 to f4 of step 3. The family sets its scale by a renormalised response at a fixed level (I3), so the box r L^k is a fixed physical size if that response has a continuum limit, and then the seed is the statement that a large physical box is massive. The guides that I saw agree (entrance near D sqrt(sigma) = 2.9; rows 2283, 2302). I found no reason to expect a no-go. Mark: reading.

**P7. Scope pass. Brief: "List what the Clay text asks beyond the seed."**
Return (obligations). (i) Existence, with the Osterwalder-Schrader properties, for the local fields of all gauge-invariant polynomials in the curvature, with stress tensor and operator product expansion; the release exports one scalar hierarchy. (ii) Every compact simple G. The seed and PASS are statements about the full transfer matrix, so the gap part would serve further observables once they exist (argued, C12). Record: row 2208; row 2047's skeleton lists "UV-L1..L3 (Balaban/Sussman-Alpoge for general G, O(1) scale lock, the full observable algebra)" as open. Found again.

**Routes returned**

| Route | Family (object, mechanism, terminal obligation) | Assumption it drops or changes | What you would have to believe | First artifact | Cost | What it would change |
|---|---|---|---|---|---|---|
| R1 | bare Wilson Phi2(β, D); a scale-doubling decrement that reads group and dimension, with no small parameter; (A2): entrance at D ≤ C e^(cβ), c < 4.04, for β above 0.816 | H1 (work on the family's lattices); C13 in its strict form | a kind (iv) mechanism exists and can be found | the statement itself, in slack form (on file: Theorem T, Lemma TAIL) | unknown; no first test | with (A1): the seed |
| R2 | conditional layer and cell laws in typical exteriors; the bracket gain of the 2D proof with a field-built colour frame; a frame whose Jacobian cancels the signed defect (row 1141), then the neutral shell covariance (9) of row 2139 | worst case over pins | typical exteriors are rough enough to pay for a frame | on file: rows 1141, 2139 name the open statements | high; about 250 rows already | a mechanism for R1 |
| R3 | effective actions at the block scale; a renormalisation step with no small coupling; one step that maps a class into itself at order-one coupling | the polymer class with a small parameter | such a class exists | none on file (row 1386: "New input needed: an exact carry with a sign for a typical-field stiffness (K-I) or a renormalization step at order-one effective coupling (K-II)") | unknown | the crossing without (A1) |
| R4 | the whole flow line in a Banach space of actions; a posteriori validation of a connecting orbit; obligations (1) to (4) of P4 | F1 on paper (kernel cost); H2 | a computable exact block map with contracting error exists | a selective exact block map in finite dimension | very high; two research problems first | the crossing by computation |
| R5 | pairs of cutoffs at one physical box; the two-cutoff comparison; (A1*) of row 1391 with its 27 leaves (row 1586) | R2/H4 | the account's assumed input E3 can be proved with a rate | on file: restart rows `gap-univk-rar-allsides` (L23), then `gap-univk-geo-refiled` | high, known kind | makes every fixed-coupling result consumable; nothing alone |
| R6 | the weak-coupling step with explicit constants; (2189.12) "a positive, volume-independent decrement of the interacting long-wavelength Hessian" | B4/F7 | constants of the weak method can be made moderate | on file: row 2189 | very high | shrinks the weak part of the band; nothing in the core |
| R7 | the effective-action Kotecky-Preiss class; entry of a real blocked action | R4 of step 4 | a source hands over an action within 10^-137 per cell term | none; entry "contains the whole weak-to-strong crossover" (check 2197) | same as R3 | same as R3 |
| R8 | the neutral statement N(r) in place of the seed | R8/B5 | the neutral part is easier | none; same wall (rows 1161, 2281, 2337 Q1) | - | nothing |
| R9 | proving grounds off the path: 3D SU(2) through the 2D O(4) layer (Durhuus and Frohlich; rows 1139 to 1141); hierarchical models | F2 on paper | a mechanism shown in 3D or in a toy carries to 4D | on file: "mixing averaged over the actual Wilson backgrounds" (row 1139, OPEN) | medium | a worked example of a selective mechanism in a gauge theory; no band endpoint |
| R10 | the full local algebra and general G | A2, A3 | the release's method extends | none started | high, known kind | closes W-scope and W-group after the seed |
| R11 | the contract text for the gap (7.0) | A0 | - | 7.0 above | minutes | what "done" means; not the wall |
| R12 | wait for a trigger (row 2340) | - | a new model or paper brings the mechanism | - | none | - |

### 7.3 Outside view

Literature record of the lane reused: `library/lit-balaban.md` and `library/lit-large-field.md` were not opened (see header). For the route questions I used the record's reading rows and three live searches.

| Source | What it shows | Premises | Maps to the lane? | What does not map | Import risk | Read |
|---|---|---|---|---|---|---|
| OpenAI preprints on 2D O(4) and O(3) (2026-09-23, 2026-10-04; unrefereed) | a crossing of an asymptotically free band by a crude-rate mixing bound at every coupling | a global continuous symmetry; pins | architecture yes (Theorem T) | the mechanism: no continuous twist in SU(2) gauge theory; sup over pins false in 4D | unrefereed; the lane's knowledge of them is two reading rows | not opened by me; rows 1007 to 1010 read them |
| Durhuus and Frohlich, CMP 75 (1980) | gauge theory in d dimensions bounded by a sigma model in d-1, uniformly in a background | background-uniform decay | 3D: the layer is 2D O(4); 4D: the layer is 3D O(4), which orders | the uniform hypothesis fails at large coupling even in 2D layers (row 1139) | - | recalled; rows 825, 1139, 1140 read the hypotheses |
| Luscher; van Baal and Koller (small-volume expansion) | the spectrum in small boxes from a nine-dimensional quantum mechanics | perturbative reduction | describes the start of the crossing | not rigorous; stops near half the entrance size | - | recalled |
| Lanford; Koch and Wittwer; Kennedy and Rychkov; Ebel, Kennedy and Rychkov (arXiv 2506.03247) | computer-assisted renormalisation with no small parameter | hierarchical models, or 2D tensors near trivial fixed points | P3, P4 | no 4D gauge representation | - | recalled; rows 1394, 1418 read them |
| Symanzik; Husung, Marquard and Sommer | cutoff effects of order a^2 with logarithmic powers | perturbative | sanity of q = L^-2 in (A1) | not a proof | - | recalled |
| Gawedzki and Kupiainen, CMP 106 (1986); Ito | crossing in hierarchical O(N) models | hierarchical; large N or special structure | a crossing by hand exists in selective toys | not gauge, not Euclidean lattice | - | recalled; rows 688, 689, 736 read them |
| Jaffe and Witten, the problem description | the full scope | - | 7.0, P7 | - | - | recalled; row 2208 read it |

Live searches (2026-12-08, three queries on new 2026 results for the 4D mass gap, a 3D SU(2) area law, and follow-ups of the 2D proofs). Every hit that looked relevant is already in the record: arXiv 2611.38488 (3D U(1) Wilson area law; 2 library files), preprints.org 202611.1282 (4 FINISH rows), arXiv 2605.02156 (1 library file), arXiv 2509.03513 (1 row). No new item. The lane's daily scan is current as far as three searches can show.

### 7.4 Lenses

Used: dynamical systems (P4). Considered, one line each, with the record's rows (searches after the lens was named; the counts are in step 8):
- Probability and functional inequalities (stochastic localisation, spectral independence, log-Sobolev): need a ferromagnetic or convexity input; rows 968, 971, 1131. Empty for SU(2).
- Operator algebras, quantum information: row 1032 (twelve fail). Empty.
- Topology and index theory (instantons, theta, moduli): rows 1032, 1129. Constraints only.
- Symmetry and anomalies (higher-form symmetry, a-theorem): rows 745, 702, 1002. They constrain phases; they give no gap.
- Convexity and variational methods (Temple-type bounds, trial states): rows 757, 960; `gap-purity-mp-strategy-fable.md`. Lose the effect per mode.
- Number theory (the Alpoge tools): rows 1481 to 1487, 2341 to 2344. No transfer.
- Logic: each cutoff's entrance is a statement that a computation could confirm if true; the seed asks for infinitely many, so no finite certificate exists without a uniformity theorem. This is row 1326's first point. Nothing more.
- Semiclassics on a small circle (deformed Yang-Mills): rows 744, 1004, 1005. A different theory at the scale that matters.
- Hamiltonian geometry in 2+1 dimensions (Karabali, Kim and Nair): rows 688, 1101, 1111. No 3+1 analogue.

### 7.5 Reframes (the skill's list; one line each)

- Object against readout: the readout Phi2 is equivalent to spectral data of the box (Lemma E, row 2262). No room.
- Finite carrier against limiting family: P1. The family adds only (A1).
- Exact theorem, bounded theorem or no-go: a no-go for class-wide methods exists (the twins). No no-go for the target.
- Supplied model against content: the Wilson weight, the hypercubic lattice and SU(2) are supplied. Other weights were considered (rows on heat-kernel, positive-plaquette and mixed actions); none has a crossing.
- Local pattern against collective structure: every proved piece is local or class-wide; the missing piece is collective across scales (6b).
- Obstruction against missing input: the wall is a missing input, not an obstruction. Nothing on file says the seed is false or unprovable.
- Central sector against within-sector data: the electric part against the neutral part (R8). Same wall.
- The other pairs of the list (pre-record against recorded, selector against dial, value against availability, representation against observable) have no bite here; they are framework fixtures.

### 7.6 The kill pass (a separate pass by this model; not an independent referee)

| Route | Assumes the target? | Contradicts a checked result? | Tried? | Fails a valid-form test? | Breaks a rule? | Target-equivalent? | Verdict |
|---|---|---|---|---|---|---|---|
| R1 | no | no | as a statement yes; no mechanism has reached it | every class-wide mechanism does (twins, U(1)); a kind (iv) mechanism would not | no | yes, given (A1) | wounded: blocked-equivalent; gap = the mechanism |
| R2 | no | row 1141 (2): no field-built frame has diffusive cost; row 1139: the worst case orders | yes, at length | not in the typical form | no | unknown | wounded: no closed class; named gaps on file |
| R3 | no | no | no tool to try | - | no | yes (it is the core) | wounded: blocked-equivalent; no tool |
| R4 | no | row 1418 (2) for scalar radii only | sized, one build stopped | - | F1 sets the cost | no (stronger: it would give R3) | wounded: two research problems before a first test |
| R5 | no | no | sixteen rows; stopped by decision (rows 1586, 1596) | - | rule 13 (c) | no (weaker than the target; nothing alone) | survives as mathematics; stopped as allocation until R1 has a method |
| R6 | no | no | rows 1751 to 1926, 2189 | - | rule 13 (c) | no | wounded: threshold 2^(2^41); the step does not return to its class |
| R7 | no | check 2197 | yes | - | no | yes, to R3 | dead as a separate route |
| R8 | no | no | yes | - | no | yes (rows 1161, 2281) | dead as a separate route |
| R9 | no | no | partly (rows 1139 to 1141) | - | rule 13 ("Clay only"; allowed only as the falsifier inside a row) | no (off the path) | alive only as a falsifier |
| R10 | no | no | no | - | none; no consumer before the seed | no | survives; premature |
| R11 | - | - | not found | - | none | - | survives; not mathematics |
| R12 | - | - | in force | - | - | - | the default |

No route survives unwounded that could start a proof row today. This agrees with row 2350 ("I found no mechanism for B that the record has not tried") and with the pause.

### 7.7 Rank

Ranked by (what it changes if it works) / (what it costs to find out).

| Rank | Route | Family | Assumption challenged | What you would have to believe | Terminal obligation | Strength vs target | Kill verdict | Cost | First artifact | What it changes | Stop / reopen |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | R1 | fixed-coupling entrance with slack | the strict comparability of C13 | a mechanism of kind (iv) can be found by a new model or in new literature | entrance at D ≤ C e^(cβ), c < 4.04, β ≥ 0.816 | target-equivalent given (A1) | wounded | one crux run per new top model | the crux statement in slack form: "two thirds of the one-loop decrement" (Theorem T, row 1332; Lemma TAIL, row 1456) | the seed, with R5 | reopen for current models only on a named mechanism (gate G1') |
| 2 | R2 | typical-field stiffness with a frame | worst case over pins | typical exteriors pay for a frame | a frame whose Jacobian cancels the signed defect (row 1141); shell covariance (9) of row 2139 | unknown (a mechanism for R1) | wounded | high | on file; the smallest bounded form is the 2D O(4) layer in typical two-sided Wilson backgrounds at couplings 2.3 to 2.6 (rows 1139 to 1141), a GUIDE first (rule 12 (e)) | the only family with a physical reason to be selective | stop: a proof that typical frames cost more than the bracket gain |
| 3 | R5 | two-cutoff comparison | no transfer between cutoffs | E3 holds with a rate | (A1*) with its leaves; hardest (RAR) on all sides | weaker | survives, stopped | high, known kind | `gap-univk-rar-allsides` (row 1586) | makes R1 sufficient | reopen when R1 or R3 has a method (the record's own rule) |
| 4 | R4 | validated flow line | computation closed by cost | a contracting representation exists | P4 (1) to (4) | stronger | wounded | very high | a selective exact block map in finite dimension | the crossing by computation | reopen on a representation or on explicit weak constants |
| 5 | R6 | explicit weak step | port, do not redo | moderate constants are reachable | (2189.12) | weaker | wounded | very high | row 2189 | the weak part only | reopen with R4 |
| 6 | R10, R11 | scope | SU(2) and one scalar are Clay | - | full local algebra; every G | - | survive | R11: minutes | 7.0 | the definition of done | - |
| - | R3, R7, R8, R9, R12 | see 7.6 | | | | | | | | | |

Reading of the rank table: the first three are the record's own first three, and none of them has a first test that can run today on a current model. The registry is `APPROACH_REGISTRY.md` beside this file.

---

## Step 8: Real attempts (21:25 to 22:07, and one more try at 22:20; about 50 minutes of the 3 hours allowed)

**Registry search before the attempts.** `library/open-registry.md` (1,032 lines; grep only) holds none of the gap labels: 0 lines for NOCRIT, UNIV-K, SEED-FP, (KER), MONO-Delta, Jensen; its "(A1)", "(A2)" and "Theorem T" lines are other statements of the existence side. Row 1586 says the same ("no registry row owns any gap-univk label"). The gap statements live in FINISH rows. The matches for each attempt are named below.

**Why the attempts are few.** Step 7 left no route with a first test that can run. So I used the budget in three ways: (8.1) one sincere try to build a first lemma for the top route; (8.2) one pre-registered test of the premise that the search is saturated; (8.3) recomputation, by another path, of numbers and thresholds that steer decisions. I stopped after about 50 minutes and four tries because every try ended at a row of the record, and more tries of the same kind add nothing (`gap-purity-direction-fable.md`, `gap-purity-mp-strategy-fable.md` and row 2350 report the same experience; quotes in 8.2 and 7.6).

### 8.1 Attempt on R1: build one inequality with a sign that reads the group and has no small parameter

On the path of the target. Search first: FINISH rows for "Zwanziger", "Faddeev-Popov", "Coulomb gauge" were opened only after the construction below was written down in this session's reasoning.

*Construction (argued here).* Fix the minimal Coulomb gauge. The Faddeev-Popov operator M(U) is non-negative on the gauge-fixed region and is affine in the link variables. For a gauge-fixed law invariant under global colour rotations and lattice symmetries, the mean of M is a positive multiple u_0 of the lattice Laplacian. The map X ↦ X^-1 is operator convex on positive operators. So mean(M^-1) ≥ (u_0 (-Δ))^-1 off the constants, and by the operator Cauchy-Schwarz inequality mean(M^-1 (-Δ) M^-1) ≥ mean(M^-1)(-Δ) mean(M^-1). In words: the colour-Coulomb kernel is enhanced at every coupling. For U(1) the operator M does not depend on the field and both lines are equalities. So this is an inequality of kind (iv): exact, signed, parameter-free, zero for the abelian twin.

*Where it stops.* It bounds a gauge-fixed kernel from below. The known link to gauge-invariant quantities goes the wrong way: the colour-Coulomb potential is an upper bound for the static potential (Zwanziger, recalled), so enhancement is necessary for confinement and proves nothing about the box spectrum. A lower bound for the gap from the convexity of the gauge-fixed region (Payne and Weinberger; Andrews and Clutterbuck) needs a finite diameter in the kinetic metric and a convex potential; the magnetic energy is not convex and the diameter is infinite in the limit.

*Match in the record.* The construction is B9 of row 1032 (`library/gap-afield-b-max.md`, "Operator Jensen for the Faddeev-Popov operator ... the ghost propagator is enhanced at every coupling, an exact inequality ... Consumer. None found."), found again by the screening of row 1197 (`gap-mini-solve-g-fable.md`: "fifteen blind routes on the lane's map (among them the operator Jensen bound for the Faddeev-Popov operator, which is B9 of row 1032)") and listed in `gap-newmath-fable-max.md` ("consumer: none found (Zwanziger's inequality has the wrong direction)"). The stop is `gap-council-geom-fable.md` (e) ("It stops because it bounds gauge-fixed fields, not the spectrum") and `gap-purity-strategy-mine-fable.md` S11 ("dies on the dimension of the domain"). **Result: found again, same verdict, nothing added. The wall did not move.**

The other tries of this session are listed under pass P2 of step 7 (monotonicity in the coupling; a continuous twist; a borrowed twist; the holonomy valley). Each ended at a named row.

*Second try (argued here): a lower bound for the twist ratio by moving mass from the untwisted to the twisted ensemble.* By T3 and T4 as the crux text states them (T4 is argued, not checked), 1 + θ_j ≥ 8/Σ_v z_v, and the fold has weight 8 on the box j = 0. So the entrance needs Σ_v (1 - z_v) ≤ 8(1 - e^(-1/800)) < 1/100 on that box: every one of the eight twist ratios is above 0.99. Reflection positivity bounds z_v from above only. A lower bound needs a map from untwisted to twisted fields with small action cost and known Jacobian; then z ≥ exp(-mean cost + mean log Jacobian) by Jensen. For U(1) the map is a shift by a fixed spread-out flux: Jacobian 1, cost of order β π²/2 at every box size. That is the right answer for a massless phase and it never tends to 0. For SU(2) the same shift in a fixed colour direction pays, in addition, a mass term for the direction field, because a rough field has no covariantly constant colour direction (this is row 1141 (2), checked by row 1142). A direction built from the field changes the measure, and its Jacobian is the open item of row 1141. And even a perfect map of this kind gives a bound of Jensen type, which shows z ≥ 0.99 only when the mean cost is below about 1/100, that is only when the stiffness at the scale of the box is already of order 10^-3: the bound loses the entropy that makes the true ratio approach 1. Match in the record: Mack and Petkova's vortex bounds (rows 771 to 801; Corollary MP of row 1018); the frame obstruction (rows 1141, 1142). **Result: found again; the try ends at the same open item as route R2.**

*The U(2) remark of pass P2, written out (argued here; three lines).* (1) Write a link of U(2) = (U(1) × SU(2))/Z_2 as e^(iφ) V with V in SU(2). The fundamental Wilson term of a plaquette is cos(φ_p) tr(V_p). (2) A U(1) flux θ through a plane goes continuously from no twist (θ = 0) to the centre twist of the SU(2) factor (θ = π), so log Z(θ) has a derivative in θ. Its second derivative is the helicity modulus of the U(1) factor. The twist direction is central, so no commutator appears: the gain of the two-dimensional proof comes from generators that do not commute with the twist direction. At weak coupling the U(1) factor is a 4D photon, with a scale-invariant stiffness that does not decay (T15). (3) To return to SU(2) one must freeze the U(1) factor (a determinant term with a coefficient that tends to infinity). Then φ_p is 0 or π only, and the interpolation is gone. So the enlarged group gives a derivative with no gain, and the limit back loses the derivative. Record: the adjoint Higgs form is Lemma GG of row 1004; a "U(2) form of compact U(1)" is on file as a twin test (rows 1529, 1539). I did not find this three-line form; it adds no route.

*Third try (argued here, written 22:07): the carry as a differential inequality in the coupling.* Row 2283 gives ∂Phi2/∂β = 96 D^4 (P_D - P_2D), the finite-size shift of the mean plaquette. A carry in β at a fixed lattice needs a bound on this derivative.
(a) An absolute bound cannot carry. If |∂Phi2/∂β| ≤ K D^p, the room below the threshold is at most 1/100, so a step in β at size n is at most (1/100)/(K n^p). New room comes only from a doubling (T2). Along a doubling sequence the steps are at most (1/100)/(K (2^j D)^p), a convergent sum for every p > 0. Lemma CLIMB is the case p = 4.
(b) The form that carries is relative. Suppose ∂Phi2/∂β ≤ κ Phi2 log(1/Phi2) whenever Phi2 ≤ e^(-U_0). Put u = log(1/Phi2). Over a step δ in β, u loses at most the factor e^(-κδ). A doubling gives u ↦ 2u - log 70 (T2). So one doubling for each step δ = (1/κ) log(2 - (log 70)/U_1) keeps u ≥ U_1, for any U_1 ≥ max(U_0, log 100). The level U_1 is reached from the base inequality by finitely many doublings at the first coupling (u - log 70 doubles each time, starting from log(100/70)). The entrance size then grows like e^(cβ) with c = κ log 2 / log(2 - (log 70)/U_1), and c tends to κ for large U_1. With κ < 9π²/22 this gives (A2).
(c) Where the relative form can hold (a guide, not a proof). A level of the box that scales like a mass has -∂ log E/∂β = 3π²/11 = 2.69. An electric flux level σD scales like a² and has 5.38, above 4.04. So a level-by-level form is false as physics. The relative form can hold only below a threshold e^(-U_0) where mass-like levels dominate (U_0 of order 15 to 20 with the recalled ratio of the lightest mass to the root of the string tension, 3.7).
(d) Why signs do not give it. For a Hamiltonian H = g²K + V/g² with K, V ≥ 0, the Feynman-Hellmann relation gives, for the gap Δ of the first excited state, d log Δ/d log g² = 1 - 2 δV/(g² Δ) = 2 g² δK/Δ - 1, where δK and δV are the electric and magnetic excesses of that state over the vacuum. If both excesses were non-negative, |d log Δ/dβ| ≤ 1/β would follow, and the gap could fall only like a power of β. Asymptotic freedom needs a rate of order one. So δV is negative and large: the needed bound is on the size of a cancellation (the trace anomaly), not on a sign.
Match in the record: (b) is Theorem TR with (VIR_K) of row 708 ("if on one cube of side b the thermal quantity G falls along the coupling no faster than a logarithmic rate K ... then the strong-coupling seed at beta_0 is carried to a seed at beta_1"). (c) is Corollary LEV-FAIL of row 1619 in other words (the row says "the level hypothesis (LEV-down) of Theorem TR-down fails for every E > 1 on every box and every coupling pair"). (d) is row 1619 ("sign arguments reach only about 1/beta ... a supplier must bound the size of the magnetic and entropy deficit, not its sign"). Rows 710 and 711 looked for an identity (the sum rules of C. Michael, the trace anomaly); row 859 lists "bounded lattice beta function by Hellmann-Feynman (variant of NOCRIT)". **Result: (b), (c) and (d) are found again. (a) extends the arithmetic of Lemma CLIMB from the power 4 to any positive power; I did not find that stated, it is a negative remark, and it adds no route. The differential form of the open statement has been on file since row 708.**

*Fourth try (argued here, written 22:20; made after the first draft of step 9): analyticity in the coupling.* On a finite torus log Z is analytic in complex β wherever Z has no zero. Suppose that the partition functions of both tori have no zero in a fixed domain Ω of the complex β-plane, uniformly in the size, that Ω contains the real interval of interest and a disc where the strong-coupling expansion converges, and that |Phi2| is at most a constant times D^4 in Ω (the trivial size; in a slightly smaller domain this follows from the absence of zeros by the Borel-Caratheodory inequality). In the disc, |Phi2(β, D)| ≤ e^(-cD) (argued from a convergent polymer expansion; I did not check a named statement of the record for complex β). The two-constants theorem then gives |Phi2(β, D)| ≤ (C D^4)^(1-ω(β)) e^(-c ω(β) D), where ω(β) is the harmonic measure, seen from β, of the part of the boundary in the disc. So the entrance holds at every real β of Ω, at a size of order 1/ω(β) up to logarithms. For a strip of half-width h along the real axis, ω(β) falls like e^(-πβ/(2h)), so the entrance size grows at most like e^(πβ/(2h)). Two consequences. First, the true growth rate 3π²/11 forces zeros within π/(2 · 3π²/11) = 11/(6π) = 0.584 of the real axis at large β (a guide: it rests on the belief that the entrance size grows at the rate of asymptotic freedom, and on the strip as a model of the domain). Second, with the room of Theorem T, a zero-free strip of half-width above 11/(9π) = 0.389 would give (A2).
Match in the record: this is Route Z ("zeros for boxes with free walls, crux (ZF_B)", row 676; rows 677, 681, 690, 691, 697, 978, 988), and row 988 names "Route Z with its width 11/(6 pi)", the same number. The open item is the same: a zero-free region at order-one coupling, uniform in the box. I did not search whether the half-width 11/(9π) is stated; it is one line from Theorem T. **Result: found again, with the same constant.**

Four tries were made, each constructed before its search. All four are in the record. They were not pre-registered as a set, so this is a report, not a test.

### 8.2 Pre-registered test: does the record already hold the outside lenses this model can still generate?

Off the path of the target; it bears on the premise of the pause (row 2340).

- Pre-registration: `scripts/coverage_test_prereg.md`, written 21:40:47 EST, before any search for its 15 patterns. Reading fixed there: COVERAGE SUPPORTED if at least 12 of 15 items are on file; NOT SUPPORTED if 11 or fewer; every item not on file gets a route assessment.
- Run: `scripts/coverage_test.py` at 21:41; output `scripts/coverage_test.out`. A second, stricter search was run for items 7, 14 and 15 because their first patterns matched words in another sense ("Borel" sets; "variational" in other uses); it is `scripts/coverage_test_strict.py` with its output beside it (a dated follow-up, run at 21:42; it does not change the reading).
- Class covered: the 15 named items, FINISH.md rows and `library/**/*.md`, scored by reading the context line of the first hits. Nothing else.

| # | Lens | FINISH rows / library files (first pattern) | On file in the gap context? | Where |
|---|---|---|---|---|
| 1 | reflection positivity in diagonal planes | 3 / 39 | yes | rows 962, 963 ("lattice mirrors of Z^d have normals e_mu and e_mu +- e_nu only") |
| 2 | infrared bounds, Gaussian domination | 20 / 135 | yes | row 849 and the slab threshold |
| 3 | McBryan-Spencer complex translation | 1 / 20 | yes | row 1012; `gap-conv-in-law-check-opus.md` |
| 4 | Dobrushin-Shlosman conditions | 28 / 119 | yes | rows 685, 689, 690 |
| 5 | random surfaces, roughening | 5 / 30 | yes | rows 827, 838 ("a roughening ceiling near beta 1.9") |
| 6 | supersymmetric relatives | 4 / 30 | yes | rows 1004, 1005 |
| 7 | Temple-type and variational bounds | 0 / 9 (strict: 2 files) | yes | `gap-measured-vectors-max.md`; `gap-purity-mp-strategy-fable.md` ("per mode they lose the factor exp(ω/2T)"); rows 757, 960 |
| 8 | entanglement and entropic monotones | 7 / 33 | yes | rows 839, 1032, 1577 |
| 9 | hypercontractivity | 12 / 51 | yes | rows 747, 931, 939 |
| 10 | homogenization | 0 / 2 | yes, thin | one remark in `gap-skeleton-max.md` ("a proof would be a homogenization statement ... no method gives that") |
| 11 | trivializing and transport maps | 2 / 24 | yes | row 915; `gap-brainstorm2-max.md` item 19 ("Circular") |
| 12 | wavelets, finite-range decompositions, Federbush | 8 / 52 | yes | rows 688, 690 |
| 13 | Lieb-Robinson, quasi-adiabatic continuation | 10 / 31 | yes | rows 713, 745, 1032 |
| 14 | Morse theory, instanton moduli | 3 / 14 | yes | rows 1032, 1129 |
| 15 | resurgence, Borel summability | 18 / 285 (strict: 3 files) | yes, thin | `gap-fz-lit-luna.md`; `gap-purity-direction-fable.md` ("Borel or resurgence 0, 4") |

**Result: 15 of 15 on file (two of them thin). By the pre-registered reading: COVERAGE SUPPORTED.**

What this does and does not show (fixed in the pre-registration, repeated here). The list was written by Claude Fable 5.2, and models of this family wrote many of the rows. The result shows that the record covers what this family generates. It is not an independent check and it does not show that no mechanism exists. The record ran the same kind of count itself (`gap-purity-direction-fable.md`: "Every class I could name has a presence"; `gap-purity-mp-strategy-fable.md`: "No candidate of this row is new. The mining method, run closed-folder from 28 solved problems, reproduced statements that the lane already" held). So even this test is found again.

Not pre-registered, reported for completeness (these are the counts promised in 7.4). During steps 6 and 7, before the list above was written, I had searched 48 other terms inline. They are re-run as one script, `scripts/lens_search_counts.py` (output beside it, 22:00; the patterns were written again, so a count can differ a little from the first inline count). Result: 42 of 48 terms have FINISH rows; four more have library files only (heteroclinic or unstable manifold 0 rows, 2 files; perfect or fixed-point action 0, 7; Polyakov-loop potential 0, 4; Payne-Weinberger 0, 4); two have nothing, and both are names, not ideas ("Dyson-Wilson", "Hogreve"). Counts (FINISH rows; library files): Durhuus 10; 76. Karabali 1; 7. Singer 5; 40. Deformed Yang-Mills and adiabatic continuity 3; 46. Small volume 13; 114. Fradkin-Shenker and Osterwalder-Seiler 19; 149. Higgs 46; 176. Positive plaquette 3; 70. Heat-kernel action 1; 29. Stochastic localisation 3; 18. Polchinski 10; 69. a-theorem 2; 23. 3D gauge theory 9; 38. Lanford 2; 12. Interval arithmetic 18; 26. Gopfert 11; 53. Dimensional reduction 2; 14. Paramagnet 4; 43. Nielsen and Savvidy 6; 36. Background field 11; 121. Hierarchical 8; 77. Koch and Wittwer 2; 10. Gawedzki 12; 21. Kennedy and Rychkov 6; 34. Torons and twist eaters 20; 152. Helicity modulus and vortex free energy 10; 88. Closed class 9; 24. Lyapunov, c-theorem, monotone quantity 8; 64. Gradient flow 9; 71. Schrodinger functional and step scaling 11; 94. Finite-size scaling 1; 20. (G-SU2) and (FU-B) 4; 6. Two-sided 57; 393. Frameless 2; 16. One-form symmetry 4; 33. NOCRIT 12; 65. Zwanziger 3; 26. Faddeev-Popov 6; 50. Coulomb gauge 4; 23. Anti-screening 1; 12. Fundamental modular region 2; 5. Ghost 8; 60. A count is a number of rows or files with a match; it is not a reading. The readings I did make are the ones cited by row in steps 6 and 7.

No fresh adversarial check of this result ran (no subagents). The result is a positive count, not a no-go, so the skill's rule on negative conclusions does not bind; the limit above stands in its place.

### 8.3 Recomputation by another path (guides; not pre-registered; script `scripts/recompute_steering_numbers.py`, output beside it)

| Number in the record | Where it steers | My path | Result |
|---|---|---|---|
| rate bound "about 4.04" (rows 1332, 1456) | the price | 3π²/11 × 3/2 | 4.0376; agrees |
| "T/T_c = 144 to 7219" for N(r) at aspect 512 (row 2302; `library/cmteq-owner-decisions-neon.md` line 13) | row 2337 Q1 (neutral seed not run) | 512/(x × 0.709) | 144.4 to 7221; agrees |
| onset of N(r) at "hundreds or thousands of string lengths" (`cmteq-owner-decisions-neon.md` line 13); band end at "about T_c/4.6" and "about 2400/T_c" (`library/gap-band-tool-fable.md`, the note of row 1832) | same | ideal gas of one glueball | 3100 string lengths, T_c/4.3; agrees in size |
| entrance near D sqrt(sigma) = 2.9 (row 2283) | the yardstick's reading | D times the recalled string tension | 2.81, 2.95, 2.93, 3.05; agrees |
| local growth of the entrance size | whether the slack is enough in the crossover | log ratio of string tensions | 2.4, 3.3, 3.3 per unit β, below 4.04 |
| slab threshold 4 G_3 = 1.0109 (CA-FAIL) | the kill of the 2D port | infrared bound: order when β > N G_3(0), N = 4; G_3(0) by a midpoint sum (0.2519 at n = 160, approaching the Watson value 0.252731 from below) | 1.0109 with the Watson value; agrees |
| the slab is the 3D O(4) model (Lemma SLAB) | same | by hand: only plaquettes with two free links survive; (β/2) tr(U_x U_y^-1) = β s_x·s_y | agrees |
| a factor with c ground states adds 15 log c | the spectator test | C2 of step 3 | agrees |

Seven lines compare with the record (five numbers, the slab reduction and the rule of 15 log c). All seven agree. The line on the local growth of the entrance size is a guide number of my own; I did not look for it in the record. None is a proof step.

### 8.4 One short statement with a full proof (unchecked; bookkeeping; its content is on file)

**Proposition P (the seed as a dichotomy).** Write β_k for the family's coupling at cutoff k and ε_0 = 1/100, ε_(j+1) = 70 ε_j² (so ε_1 = 7/1000, ε_2 = 343/100000, and ε_j ≤ 1/100 for all j, because 70 ε² ≤ ε when ε ≤ 1/70). Exactly one of these holds.
(i) `SeedSA L M g₀ r` holds for some r ≥ 1. Then for every j ≥ 0 there are infinitely many k with Phi2(β_k, 2^j r L^k) ≤ ε_j. So the lower limit over k of the box function at the box 2^j r is at most ε_j, and ε_j tends to 0 doubly exponentially.
(ii) For every ℓ ≥ 1, Phi2(β_k, ℓ L^k) > 1/100 for all but finitely many k.
*Proof.* (ii) is the negation of "the entrance set of ℓ is infinite for some ℓ", by the definition of `SeedSA` (step 1). In case (i), take k in the entrance set of r, beyond the finite prefix where β_k > 0 and r L^k ≥ 3 may fail (the same finite-prefix fact that the kernel consumer uses; I did not re-derive it). T2 applies j times, because each bound ε_i is at most 1/100: Phi2(β_k, 2^j r L^k) ≤ ε_j. There are infinitely many such k. ∎
*Corollary.* If the limit F(ℓ) = lim_k Phi2(β_k, ℓ L^k) exists for every ℓ, the seed holds for some r if and only if F(ℓ) < 1/100 for some ℓ, and then F(2ℓ') ≤ 7/1000 for some ℓ'. (If F(ℓ) < 1/100 the entrance set of ℓ is cofinite. Conversely (i) with j = 1 gives F(2r) ≤ 7/1000.)
Mark: argued (skill mark); in the labels of the process appendix: PROVED here from T2 as the record states it, checked by no one. On file in substance: CRUX_STATEMENTS lines 58 to 60 give the form of a counterexample, which is (ii); C14 of my step 3 was found again in step 5; Theorem T is the quantitative form. What P says in plain words: **the box function at late cutoffs either stays above one percent at every physical box size, or comes arbitrarily close to zero at large box sizes. There is no middle case.** No rate appears in P. The rate condition of Theorem T comes from bounding the cutoff error of an extensive quantity by its volume (a reading: the crux text says of the release that it "bounds log I only extensively", T6, row 2338). I did not find the existence of the limit F in what I read, and I did not open the release (see header).
On the path of the target: yes, as bookkeeping. Did it move the wall: no. It is not claimed as an exact price.

### 8.5 Tests deferred, and what each waits on

- R1 (fixed-coupling entrance with slack): no test exists short of a mechanism. Waits on: a new top model, or a paper (the triggers of row 2340).
- R2 (typical-field stiffness): the smallest decisive item is a frame whose Jacobian cancels the signed defect (row 1141, "OPEN: a general field-dependent frame whose Jacobian cancels the signed defect"). Waits on: an idea; no input is missing.
- R4 (validated flow line): a selective exact block map in finite dimension. Waits on: a design that does not exist.
- R5 (two-cutoff carry): `gap-univk-rar-allsides`. Waits on: the record's own rule (row 1586), that is on R1.

### 8.6 Did step 8 move the wall?

No. Four tries on the path (8.1) each ended at a row of the record: rows 1032, 1141, 708 and 988. One pre-registered test off the path supports the premise of the pause, with the limit stated. Seven recomputations agree with the record, and one more guide number was computed. Proposition P is bookkeeping.

---

## Step 9: Report (written 22:11)

Marks: the skill's marks (argued, guide, reading, open) for statements of this run; "cited" for a statement of the record, with its row and with who checked it where I know it. Nothing here is checked by another model.

### 1. The wall, in plain words

We want to prove that the simplest theory of the strong nuclear force exists as an exact mathematical object, and that its lightest particle has a mass above zero. This is a Clay prize problem. Other people's computer-checked work gives the existence part, for one kind of measurement and one choice of the theory's symmetry group. Our own computer-checked theorem adds: the mass is above zero if one inequality holds (cited: rows 2344, 2348). The inequality is about a box of one fixed real-world size. It says that the box keeps behaving like a box filled with a heavy medium while the grid inside it is made finer and finer. We can prove such behaviour only when the force is very strong at the grid scale. We control the theory only when the force is extremely weak. The fixed box needs both ends joined across the middle, and no proved tool works there. Computer simulations say the inequality is true. They are not proofs.

The exercise corrects this picture in three places.

1. The record has already cut the missing inequality into smaller pieces. This was done in November and a second model checked it (cited: rows 1332, 1335). One piece carries the difficulty: on a grid of any fixed fineness, show that a box of some size already behaves like the heavy medium, and show that this size grows no faster than a stated rate as the grid gets finer. The stated rate is one and a half times the rate that physics predicts, so there is some room (cited; the factor was recomputed here, guide).
2. That piece contains a famous open problem by itself: the grid version of the theory has a positive mass at every strength of the force. No proof method is known in the middle range, where the force is neither weak nor strong. (Reading. The piece, as the record states it, runs over every strength above the proved strong range. A box that behaves like the heavy medium has a positive mass by the doubling lemma and the fold form, T2 and T3 of step 2. The family itself reads the piece only at very weak strengths, but no known method could treat those without the range in between.)
3. "One inequality away" describes our working target, not the whole prize. After the inequality, the prize text still asks for all local measurements and for every symmetry group of the allowed kind (cited: row 2208).

Analogy (marked as an analogy): bridge decks are built out from both banks, and a checked theorem says "if the decks meet, the bridge stands". The record already knows how long the missing span may be and what load it must carry. Nobody has a way to build it.

### 2. What the exercise found

- I rebuilt the picture of the wall from the definitions, with the attack files closed. It came out the same as the record's picture, with the same missing step (argued; comparison in step 5).
- I generated twelve routes in seven passes. One pass used a field outside the lane's vocabulary (validated numerics for dynamical systems). I then made four real tries at a first lemma for the top route. Every route that bears on the wall (R1 to R10) is already in the record: nine with the same stopping point, and one (the scope after the seed, R10) listed there and not started. Every try of step 8 ends at a row of the record (argued; the matching rows are cited in steps 7 and 8). The other two routes are a contract text (R11, drafted in 7.0, not adopted) and waiting (R12).
- I tried in earnest to argue that the wall is an artefact of how we set the problem up. I made five such arguments. None stands (argued).
- I put the record's fifteen main "this cannot work" tests in strict logical form, and I judged again the methods that were set aside (40 families; two of them I had missed and added at the end, step 6e). I found no test that is false in that form, and no verdict that steers a current decision and is wrong (argued; several verdicts were taken as reported and not derived again, as step 6d says line by line).
- One test had its reading fixed before it ran. I listed 15 further outside ideas and then searched the record. All 15 were already on file, two of them thinly. The fixed reading was "coverage supported" at 12 or more. This is not an independent result, because models of my family wrote many of the rows (guide).
- Seven items of the record that steer decisions (five numbers and two short statements) were computed again by another path. All seven agree (guide).

What changed since the exercise started: nothing about the wall. The record corrected two of my own fresh conclusions (I had thought the exact physical rate must be proved; a factor 3/2 of room is allowed). Step 8 corrected one remark of my step 6 (which kind of bound on the motion in the force strength can carry a result along). One short statement was written with a full proof (Proposition P, step 8.4). It is bookkeeping.

**This run produced a map only.** It earned none of the four results that the brief counts as success: no route with its first test run, no exact price of its own, no misframing, no corrected filter of the record.

### 3. Filters corrected

None (argued).

Three verdicts are right only inside their stated range. The record's own checks already say so, and nothing comes back from them.

- "Proof by rigorous computation is closed." This is right for the two set-ups that were tried. The deeper reason is a different one: no finite statement is known that would be enough (cited: check 1331; row 1418; check 1675).
- The comparison models that kill arguments are the same theory in five dimensions, the theory of light on a grid, and a purpose-built "twin" model. They kill every argument that cannot tell these models from ours. They say nothing about a computation that uses the exact numbers of our model (cited: steps 6c and 6d, note C).
- "The limit of many colours gives no bridge" is argued in the record, not proved (cited: the record marks it so).

One correction of my own: step 6 said that a bound on the motion in the force strength that grows only linearly with the box size would be enough to carry a result along. It would not: with any growth in the box size the steps add up to a finite total. The form that works is the one of row 708, a bound on the logarithmic rate (argued: step 8.1, third try).

### 4. Routes worth doing

At most three, as the skill asks. None is new: each is on file. I found no first test for any of them that can run today on a current model. The full rank table is in 7.7.

**R1. The entrance at a fixed coupling, with room.** Statement: for every bare coupling β above the strong endpoint, Phi2(β, D) ≤ 1/100 at some D ≤ C e^(cβ) with c below 9π²/22 = 4.04. In differential form: the logarithmic rate bound (VIR_K) of row 708 with a rate below 4.04. Given the two-cutoff carry (R5) this is equivalent in strength to the working target (reading of Theorem T; cited: rows 1332, 1335, 1456).
- What you would have to believe: a mechanism exists that has a sign, reads the group and the dimension, and has no small parameter; and a new model or a new paper can find it.
- Cost: one crux run for each new top model, which the pause already plans. Beyond that, unknown.
- First test: none exists short of a mechanism. First artifact: the crux statement in the form with room (on file: Theorem T, row 1332; Lemma TAIL, row 1456; Theorem TR, row 708).
- What it would change: with R5, the working target.

**R2. Stiffness of typical fields, with a colour frame built from the field.** Statement: a frame whose change of measure cancels the signed defect (cited: row 1141, OPEN), then the neutral shell covariance (9) of row 2139.
- What you would have to believe: typical fields are rough enough to pay for such a frame, so that the commutator gain of the two-dimensional proofs survives.
- Cost: high. About 250 rows are already on this family.
- First test: the smallest bounded form is the two-dimensional O(4) layer in typical two-sided Wilson backgrounds (rows 1139 to 1141), as a guide inside a row. It is off the four-dimensional path, so under rule 13 it can only be the falsifier of a row.
- What it would change: it is the only family on file with a physical reason to tell our model from the comparison models. It would be a mechanism for R1.

**R5. The two-cutoff carry.** Statement: (A1*) of row 1391 with its 27 open leaves (cited: row 1586).
- What you would have to believe: the assumed input E3 of the Sussman-Alpoge account can be proved with a rate.
- Cost: high, of a known kind.
- First artifact: the restart rows `gap-univk-rar-allsides` (L23), then `gap-univk-geo-refiled` (L26, L27), which row 1586 names. The record stopped this slot by decision until R1 has a method (cited: rows 1586, 1596). I do not propose to overturn that.
- What it would change: it makes any fixed-coupling result usable on the family. Alone it gives nothing.

### 5. What not to do next

- Do not run more exercises, direction rows or brainstorms on the whole wall with current models of this family. This run and the record's own counts return the same map (reading; cited: `gap-purity-direction-fable.md`, `gap-purity-mp-strategy-fable.md`, row 2350).
- Do not read the coverage result as "no mechanism exists". It shows what this family of models generates, nothing more (argued).
- Do not push the strong endpoint further in the bare coupling. It has no consumer on the family (cited: yardstick text, rows 2194, 2197; the owner's decision of 12-05 already says this).
- Do not start (A1) proof rows before the fixed-coupling step has a method, unless the owner wants the build for its own sake. That is an owner decision; the record's decision stands (cited: rows 1586, 1596).
- Do not treat the neutral statement N(r) as a separate, easier target. It is the same wall (cited: rows 1161, 2281, 2297).
- Do not port the two-dimensional proofs again in worst-case form. The worst case orders (cited: Lemma SLAB; the threshold 1.0109 was recomputed here, guide).
- Do not build on the operator-Jensen inequality for the gauge-fixed operator. It has no consumer (cited: B9 of row 1032; found again in step 8.1).
- Do not count a three-dimensional, hierarchical or toy result as progress (rule 13).

### 6. The exact price

This run found no exact price of its own.

The price on file is a sufficient set, not an equivalence: Theorem T of row 1332 (by Claude Fable 5.2; checked by gpt-6.2-astra in row 1335 with the verdict "HOLDS AFTER CORRECTION"). In plain words: the working target follows from (a) a carry between grids of different fineness, with a rate, and (b) the fixed-grid statement of R1, with (c) one starting inequality and (d) a flow bound from the account. (a) and (b) are open. (b) carries the difficulty.

The wall is a missing proof. It is not a missing premise and not a pending decision: no change of an axiom, a rule or a target on the table removes it (reading).

Proposition P (step 8.4; argued, unchecked) states the working target as a dichotomy: at late cutoffs the box function either stays above one percent at every physical box size, or comes arbitrarily close to zero at large box sizes. It is not a price.

### 7. Work items

**W1. Check request for the statements of this run** (first item, as the skill requires).

Brief, complete for a fresh session:

> You check statements written by Claude Fable 5.2 (`claude-fable-5-2`) in the wall exercise of FINISH row 2354. You must be a model that did not write them (the lane's settings name it). Check line by line. Do not repair. For each statement give HOLDS, HOLDS AFTER CORRECTION or FAILS, with the first failing line.
>
> Read: `ym4d-exercise-1208/fable/EXERCISE.md` steps 6c, 6d, 8 and 9; every file of `ym4d-exercise-1208/fable/scripts/`; `ym4d-exercise-1208/fable/APPROACH_REGISTRY.md`; `ym4d-cmteu-kernel-seed/GapChain/SeedStatement.lean` lines 26 to 37; `library/cmteu-kernel-seed.md` section 4; `ym4d-exercise-1208/CRUX_STATEMENTS.txt` lines 58 to 60; FINISH rows 676, 708, 988, 1032, 1141, 1142, 1332, 1335, 1456, 1586, 1596, 1619, 2283; `library/gap-afield-b-max.md` item B9.
>
> Statements. S1: Proposition P of step 8.4 and its corollary. S2: step 8.1, third try, parts (a) and (b), the arithmetic of the carry. S3: step 8.2, the score of each of the 15 items from `scripts/coverage_test.out` and `scripts/coverage_test_strict.out` (is the item "on file in the gap context" by the rule of `scripts/coverage_test_prereg.md`?). S4: step 8.1, each "found again" match (B9 of row 1032; rows 1141 and 1142; Theorem TR of row 708; row 1619; Route Z of rows 676 and 988): is the matched statement the same statement? S5: step 6d, "no discard test is false in its valid form": check three tests of your own choice from the table of 6c. S6: run `scripts/recompute_steering_numbers.py` again and compare with the record's numbers. S7: twenty row citations of `APPROACH_REGISTRY.md`, chosen at random: does the row say what the registry says?
>
> Test first: S1 (the hypotheses of the doubling lemma: β > 0, side at least 3, and the finite prefix); S2 (b) (the constant c = κ log 2 / log(2 - (log 70)/U_1)); S3 items 10 and 15, which I scored "thin".
>
> Stop rule: one pass through S1 to S7. No review of the review. A failed statement is recorded and the pass continues.
>
> Output: one file `CHECK.md` beside `EXERCISE.md` (the lead sets the final path), with who checked what.

**W2. A decision item for the owner, not a session.** The lane has no contract text for the gap (A0 of step 4; `GOAL.md` names the existence target). Step 7.0 drafts one. It is not adopted. It is not the wall. If it is adopted, the plain status line changes from "one inequality from the prize" to "one inequality from a mass gap for one family of measurements of SU(2); the prize text asks for more" (cited: row 2208).

**Not proposed, with reasons.**
- A crux brief for the next trigger. The committee sets the attack framework and the pause is in force (cited: row 2340). The statements a brief would use are on file (rows 708, 1332, 1456).
- A guide run of the two-dimensional layer in typical backgrounds (R2). It is off the four-dimensional path, it has no consumer, and under rules 12 (e) and 13 it belongs inside a row that the committee approves.
- The restart rows of the two-cutoff carry (R5). The record stopped them by decision.
- A build of the computation route (R4). Two research problems come before a first test (step 7, P4).
- A Lean formalisation of Proposition P. It has no consumer, and a module build costs memory on the Mini.
- A second exercise by this model. It would return this map.

### 8. Appendix

The tables are above in this file: the inventory (step 2), the conclusions (step 3), the assumptions table (step 4), the comparison (step 5), the 40 families and the 15 tests (step 6), the routes, the kill pass and the rank (step 7), the attempts (step 8). The approach registry is `APPROACH_REGISTRY.md` beside this file. The scripts and their outputs are in `scripts/`.

Assumptions most likely to be wrong (reading; from the ranking of step 4, after steps 5 to 8):
1. "One mechanism, found in a session, will cross the middle" (R5/F3/E4 of step 4). The record's history is the evidence against it. The alternative is a long build, and each build on file has a research problem at its centre (step 7, MF-3).
2. "SU(2) and one family of measurements are the prize problem" (A2/A3). This is wrong as a description, and the record knows it (row 2208).
3. "A statement in the worst case over boundary conditions is needed." The record has already moved to typical fields (R2).

Assumptions most expensive to be wrong (reading):
1. The existence base. The lane uses the Sussman-Alpoge release as a supplied, Lean-built input. I did not read it. The faithfulness of the consumer to the release's statement was checked by one model of another provider (row 2348).
2. The working target is true. The guides that I saw agree (entrance near 2.9 string lengths; rows 2283, 2302). If it failed on this family for every box size, the target would have to change (Proposition P, case (ii); CRUX_STATEMENTS lines 58 to 60).
3. Theorem T. The check of row 1335 says "HOLDS AFTER CORRECTION". I read the row text, not the note. The stop of the (A1) slot and the rank of R1 both rest on it.
4. The split of the fold into an electric and a neutral part (T4 of step 2) is argued and not checked by a second model, as the crux text says.

Literature proofs worth translating (reading; none is a proof step here; credit to the authors named):
- The two-dimensional O(4) and O(3) preprints (OpenAI, 2026; unrefereed). The lane has read them (rows 1007 to 1012). Their architecture is the one of Theorem T. Their mechanism does not carry over (rows 1011 to 1021).
- Durhuus and Frohlich (1980), from a gauge theory in d dimensions to a sigma model in d-1. Read by rows 825, 1139, 1140.
- Ito and Seiler on the missing step in Tomboulis's argument. Cited by row 2141; rows 1025, 1029 work on it.
- Gawedzki and Kupiainen (1986), a crossing by hand in a hierarchical model. Read by rows 688, 689, 736.
- Balaban's renormalisation group papers, through the Sussman-Alpoge account, for the two-cutoff carry (R5).
I did not re-read any of these in this run. The record's reading rows are the source.

RESULT: Map only; none of the four success results of the brief was earned. Proved here (argued; complete written proof; checked by no one): Proposition P, a dichotomy for `SeedSA` that follows from the kernel doubling lemma (bookkeeping; its content is on file, CRUX_STATEMENTS lines 58 to 60). Tests run: the toy of step 3 failed its pre-registered reading (a badly posed toy; guide); the pre-registered coverage test scored 15 of 15 further outside lenses already on file, reading COVERAGE SUPPORTED (guide; not independent of the record's authors). Failed: the ten routes that bear on the wall are already in the record and the four real tries ended at its rows (1032, 1141, 708, 988); the misframing pass found no misframing; no route can start a proof row today. Corrected: no discard test or verdict of the record; two of my own fresh conclusions (C13, C15) and one remark of my step 6. Open and unchanged: `SeedSA` for one r, whose sufficient set on file is Theorem T (row 1332, check 1335) with (A1) and (A2) open; the band endpoints (strong 0.816009490, checked; weak existential; no lemma inside the band); after the seed, the full local algebra and general G.
