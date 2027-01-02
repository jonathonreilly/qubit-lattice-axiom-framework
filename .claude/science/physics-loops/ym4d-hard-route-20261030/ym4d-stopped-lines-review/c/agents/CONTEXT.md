# Context for a reader of the record (read this first)

Working folder: `(SSD)/Mac Storage/Work/Codex/ym4d/review-c`. The record is in `record/` (read only). Write only the one output file you are given, in `work/agents/`. Do not change anything else, do not post or send anything, do not run git, no web access is needed. Keep any calculation to one small process.

## The question
The record is two months of work on the Yang-Mills mass gap (4D lattice SU(2), Wilson action, beta = 4/g^2). Many lines of work were stopped. The job is to find lines that were stopped for a wrong reason and for which a specific, untried next step exists. Finding none is a useful answer. Most stops were probably right. Do not be generous, and do not be dismissive: open the note and check.

## How to read the record
- `record/FINISH.md` is the log, one table row per job, very long lines. Use `python3 work/res.py 2500 1521 1522 | head -c 28000` (from the working folder) to print the result part of rows, with the line number `[L...]`.
- Notes and checks are in `record/library/` (some in `record/library/prior/`). The file name is usually the job name plus `.md`. A check has `-check-` in its name. Checks outrank notes, and notes outrank log lines. Log lines are often imprecise, including the reasons they give for a stop.
- Tool output above about 30 KB is not shown; use `head -c 28000`, `sed -n`, `grep -n`.
- `record/library/test-registry.md` and `record/library/gap-obstruction-inventory.md` list some known rejections. Both are incomplete.
- Rows run to about 2590. Always grep later rows and notes to see whether a step was tried later.

## What counts as a step worth taking
1. It is specific enough to start today: an inequality, a construction or a finite test, not "try harder".
2. The record shows that nobody tried it, or that it was tried with an error you can point to (file and line).
3. It is not an equivalent restatement of the gap, and not a bound that gets worse with the box size or the lattice spacing.
4. If it worked it would help towards the gap along a route you can name. Say what would still be missing.

## Facts that later rows supplied (a line may have been waiting for one of these)
- End point, Lean-checked: it is enough to have neutral purity at least 457/625, or 16 log Z(D) - log Z(2D) at most about 1/100, in boxes of ONE fixed physical size along infinitely many cutoffs (rows 1670, 1676, 1679, 1930, 1932). Flux sectors are not needed for the gap clause (rows 1183, 1232).
- Strong coupling is proved for beta up to 0.816 (rows 2186, 2187); an effective-action version up to 0.44 (rows 1912, 1916).
- A gap on R^2 x T^2 with twist and a small torus, uniform in the cutoff (rows 2453, 2570b, the second unchecked).
- Computer-assisted proof steps were forbidden until 20 November (row 1328 is the first under the new rule) and are allowed since, at about 10^15 operations.
- The rule that ended a line after two rounds without a lemma is gone.

## Tests that kill many ideas
- Compact U(1) in 4D has no gap at weak coupling: a step that never uses that SU(2) is non-abelian fails there.
- A neutral spectator (a second, massless factor that the step does not see), five dimensions, finite subgroups, and Theorem TWIN (rows 1915, 1917: a similar one-well SU(2) weight has a first-order transition, so a proof must read a number of the Wilson weight).
- At weak coupling the gap is about exp(-2.69 beta) in lattice units, so an estimate with a loss per scale fails unless the loss is summable.
