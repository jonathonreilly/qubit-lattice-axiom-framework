# Brief: the wall exercise on the whole YM4D situation (FINISH rows 2354 and 2355)

Written by the team lead (Claude Opus 5.5), 2026-12-08, at the owner's request: "run a full exercise on the current situation (dont over focus the exercise, but do give the skill the situation and what we have done across 2352 rows)". Two runs of this brief go to two providers independently. Neither reads the other's output.

## Decisive outcome (what this run must return)

Run the exercise skill in `EXERCISE_SKILL.md` (a byte copy of `docs/ai_methodology/skills/exercise/SKILL.md` on `origin/main` at `8b11ae2bb95e`; step 7 also uses `PROOF_SEARCH_GOVERNANCE.md`, same revision) on the whole current situation, not on one residual. The run succeeds if it delivers at least one of the skill's four results:
- a route with its first test actually run, and the result recorded;
- an exact price: a proof or decisive checked evidence that the wall is equivalent to a named premise or one exact open statement;
- a misframing: checked evidence that the wall comes from a supplied model, method, reading or habit rather than from the target, with the question that replaces it;
- a corrected filter: a discard test or verdict shown false or too strong in its valid form, with what comes back and where.

If it delivers none, it says so plainly ("map only"). A clean negative is a valid result.

**Scope.** The wall is the whole situation: the gap between what is proved and the Clay problem. It is not one lemma. Treat the working target, the reduction chain, the family, the coupling regime, the formulation and the team's own filters and rules as things to question. Do not narrow early to a single residual. Narrow only when your own steps 3 to 6 show where the wall is.

## The situation (open now: statements only)

**Problem.** The Yang–Mills existence and mass gap problem as stated by Jaffe and Witten for the Clay Mathematics Institute. The team works first on SU(2): a Euclidean quantum Yang–Mills theory on R^4 with the Osterwalder–Schrader axioms, full O(4) symmetry, growth and clustering, and a positive Hamiltonian gap. A run may argue for a different target if it is a better path to the full problem.

**Current working target and its consumer.** These are checked statements.
- The seed E(r) on the Sussman–Alpöge (SA) family is a Lean Prop, `SeedSA`. The consumer theorem `GapChain.KernelSeed.su2_fixed_observable_gap_of_seed` gives SU(2) witnesses with a mass gap and a unique vacuum for the selected centred plaquette-energy scalar hierarchy.
- Statement and proof: `library/cmteu-kernel-seed.md` (row 2344) and `ym4d-cmteu-kernel-seed/GapChain/SeedStatement.lean`, `SeedConsumer.lean`.
- Faithfulness check: `library/cmteu-kernel-seed-check.md` (row 2348, OpenAI, verdict FAITHFUL; read its verdict lines).
- In prose: Haar measure on each SU(2) link of a periodic 4-torus, with weight prod_p exp(-beta(1 - Re tr U_p/2)). Z_beta(X) is the untwisted partition function. Phi_2(D; beta) = 16 log Z_beta(D^4) - log Z_beta((2D)^4). On the SA family (mesh a = L^-k, beta_k = betaAt(L,M,k,g0), `lean/gapchain/GapChain/Stage0.lean` line 151), the seed says: for one integer side r >= 1, fixed before the cutoffs, Phi_2(r L^k; beta_k) <= 1/100 for infinitely many k.
- Definitions: `lean/gapchain/GapChain/Wilson.lean`.

**Statements of results on file.** Read these statements only, not the attacks behind them. They are in the held crux text, `~/ym4d-lead/committee/S-opus/brief-crux.txt`, lines 1 to 133 (the target through the theories a proof must tell apart). That file is also copied into this folder as `CRUX_STATEMENTS.txt`. Their standings are as that text gives them: "checked" means a second model checked them, and everything else is argued.

**Endpoints today.**
- Strong: 0.816009490. This is rooted Kotecky–Preiss for the bare Wilson SU(2) measure, checked; see the "Yardstick" paragraph of `FINISH.md` (line 72).
- Weak: existential, with unit-scale inverse coupling y_F > 2^2800.
- No lemma has been proved inside the band.

**Where the team stands.**
- A model committee (charter `committee-snapshot/charter.txt` in this folder) has run phases A to U since 2026-12-05.
- It is paused under row 2340 until one of three triggers: a new top model, a mechanism that passes the G1' screen, or an owner change of target or gate.
- The last phase, U (rows 2342 to 2352), copied Alpöge's kernel-first way of working. It gave the Lean seed and consumer. Its campaign architecture's open node is the crossover width, and stage 2 was not certified (row 2352).

## Step 0 lists, made by the lead (the skill's "brief" form)

**Open now.**
- This brief.
- `CRUX_STATEMENTS.txt` (statements only).
- `library/cmteu-kernel-seed.md` (statement sections).
- The two Lean files named above.
- `lean/gapchain/GapChain/Wilson.lean` and `Stage0.lean`.
- `GOAL.md` (the contract and the computation rule).
- `FINISH.md` lines 1 to 80 (status and rules 12 and 13).
- Literature statements of results.

**Closed until step 5. Open every one of these at step 5, and call nothing "new" before that.**
- `ROW_INDEX.md` in this folder. It indexes every FINISH row from 1 to 2352: about 2,330 rows of `QUEUE_DONE.md` and `FINISH.md`, the first 260 and last 460 characters of each. A few row numbers have no row in that table format. A full row is read with `grep -n '^| N |' FINISH.md`.
- `library/prior/ym4d-exercise-1208-history.md`: a phase-by-phase history digest written by a cheap reading model (row 2353). It may still be in progress when you reach step 5. If it is absent or incomplete, use `ROW_INDEX.md` and the ledgers below directly, and say so.
- Ledgers of attacks and obstructions:
  - `library/cmtej-cruxledger-openai.md`, `library/cmtej-cruxledger-anthropic.md`
  - `library/gap-band-ledger-opus.md`
  - `library/gap-obstruction-inventory.md`, `library/gap-weakend-inventory-luna.md`
  - `library/gap-registry-after-checks-max.md`
  - `library/open-registry.md` (large: grep it)
- Earlier exercises on this wall and their checks: every `library/*exercise*.md`, plus `library/gap-outside-box-max.md`, `library/gap-afield-a-max.md`, `library/gap-afield-b-max.md`, `library/gap-invent-selective-max.md`, `library/gap-assume-opus.md` and `library/gap-wall-assume-max.md`, with their `-check-` files, and `agy-exercise/`.
- The committee's record, snapshot in `committee-snapshot/` in this folder (copied 2026-12-08 from the lead's committee folder, local paths masked):
  - `committee.log`, `charter.txt`
  - the members' reports `<phase>-opus/report.md` and `codex-<phase>/report.md`, with their indexes and held briefs
  - the Phase U notes `library/cmteu-*.md`
- Everything else in `library/`, `FINISH.md` rows, `parts/`, `gates/`, `checks/`.

## Working rules (group (f); question them on paper only, obey them in the run)

- **`GOAL.md`, "Computation only as a formal proof".** A computation is a proof step only when it is exact and checked by the Lean kernel. Monte Carlo and unchecked floating point guide or refute, never discharge.
- **FINISH rules 12 and 13** (`FINISH.md` lines 69 to 70), in full:
  - Clay only.
  - Sharp rows: one named inequality at a named coupling or scale, a cheap falsifier first, and a kill rule.
  - No bridge, wrapper or reformulation counted as progress unless its new input is proved or checked strictly weaker.
  - Kill kinds K1 to K4.
  - Obstructions we act on need a cross-provider check.
- **"Equivalent is not progress"** (`FINISH.md` Rules).
- **Owner, 2026-12-05.** The strong side is retargeted to effective-action Kotecky–Preiss, with no more bare-beta increments. A committee sets the attack framework.
- **Lean.** Kernel only, no `native_decide`, `#print axioms` after every theorem.

## Output

The skill's `--artifact` layout: `EXERCISE.md`, `SUMMARY.md`, `APPROACH_REGISTRY.md` and `scripts/`, in the folder your logistics footer names. Write each step to disk before thinking about the next. Use `--subagents 0` (context-isolated passes by you), unless your footer allows otherwise. The skill asks for one lens from outside the lane's vocabulary and one pass that argues the wall is misframed: do both. The step 9 report leads with plain language for the owner. End with the `RESULT:` line.

Budget for step 8 attempts and tests: up to 3 hours of the run. Whole run: at most 8 hours of wall time.
