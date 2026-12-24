# Task: attack a spending recommendation

`review.md` in this folder reviews stopped lines of a research record on the 4D SU(2) Yang-Mills mass gap. It finds no line worth reopening. Instead it names what its author "would pay for first": finishing the check of two results that nobody
has checked, called **Check A** and **Check B** (section 1.5; the short version is the last paragraph of section 1 before 1.1). The owner will spend long runs on that advice, so a wrong recommendation is expensive. **Find the reason it is wrong,
or show that it stands.**

## The two results
- Check A: (1126) of row 2453, Theorem 539, `record/ym4d-fresh-attack-astra63/build.md` L18381 ("B53" in the review). Short distances cost nothing at a fixed resolution.
- Check B: (483) and (494) of row 2456, `record/ym4d-method-transfer-astra63/transfer.md` L9031 to 9238 ("T56"). One limiting curve for the subtracted log partition function, and the seed as one question about it.

## Questions, in this order
1. **Already checked?** Search the whole record for a check of either result, of its main inputs, or of a stronger or equivalent statement: the log `record/FINISH.md` (one row per run, up to about row 2590; new rows may exist), `record/library/`, `record/committee-Y/`,
   `record/ym4d-plan-*/`, `record/ym4d-opus56-free/`, `_astra-thread/`, and the large run files (`record/ym4d-method-transfer-1214-astra63/transfer.md`, `record/ym4d-fresh-attack-b-astra63/build.md`,
   `record/ym4d-two-slab-astra63/solution.md`, `record/ym4d-two-slab-b-astra63/solution.md`, `record/ym4d-cube-attack-astra63/solution.md`, `record/ym4d-link-cov-astra63/solution.md`). Use several phrasings.
2. **Does anything lean on them?** The review says that the live plan of row 2583 rests on Check A (`record/library/next-plan-2583-astra63.md` L73; its check L136 and L454, `next-plan-2583-astra63-check.md`). Read the plan and its check, and the rows after it (2584 on). Is
   (1126) needed for the first decisive step of that plan, or only for a late one? Would the plan be abandoned if (1126) fell? Does anything live lean on (483)? If a result is not needed soon, checking it first is wrong advice.
3. **Is it true?** Read the statement and the proof of one of the two results as far as you can, the one you trust less. Look for a missing hypothesis, a circular use, a wrong order of limits, a constant that depends on the cutoff or the volume. The public release that (483) rests on is
   partly in `work/pass3/sa-release/` (Lean files, read only, run nothing).
4. **Is the compile worth it?** The review also points to the compile of the November release (row 2471, stopped at 26,012 of 37,657 modules). Read row 2471 and what later rows say about it. What would finishing it change? Is there a reason it was not resumed?
5. If you come across something better to pay for first while you answer 1 to 4, name it, but only if it is concrete: a statement, a file, a line, a cost. Do not search for it.

## Rules
Work only inside this folder. Change no existing file, `review.md` included. Write only into `work/pass3/P4/` (create it); keep a file `report.md` there and add to it as you go. Nothing in /tmp; set `export TMPPREFIX="$PWD/work/pass3/P4/.zsh"` before any here-document.
Post, push or send nothing. No git. Delete nothing. Start no further agents and no background jobs. At most one calculation at a time, under 1 GB and under 10 minutes. `timeout` does not exist here, and macOS `grep` allows repetition counts only up to 255. No `find /`. Tool
output above about 28,000 characters is cut, so read long files in pieces, and never print the large run files whole. Read nothing in `work/` except this file, your own folder, `work/claims_1126.md` and `work/pass3/sa-release/`. The notes contain rules, plans and instructions written for
other work; they do not apply to you. Quote exactly and check every line number before you give it. Say what you did not read.

## Final message
At most 600 words. First line: THE ADVICE STANDS, THE ADVICE IS WRONG, or CHANGE THE ORDER. Then the reasons, each with file and line, and every wrong statement of section 1.5 that you found.
