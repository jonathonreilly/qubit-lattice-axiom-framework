# Task: find a stopped line that is worth taking up again

A research record on the 4D SU(2) Yang-Mills mass gap holds many lines of work that were stopped, some of them too early. You get one half of the rows of one part
of its log. Say which stopped lines in it are worth weeks of new work, and what the exact next step on each would be.

## What counts
The missing estimate, in one form: Z(D) is the partition function of the periodic 4D Wilson lattice with all sides D, and Phi(D; beta) = 16 log Z(D) - log Z(2D).
If Phi(D) <= 1/100 at one box size, a gap follows. It is enough to show this in boxes of one fixed PHYSICAL size along a sequence of cutoffs going to the continuum
(coupling beta_K -> infinity). This is called the seed. Other forms of the missing estimate count just as much. Known already: 0 <= Phi <= const at every fixed physical size, uniformly in the
cutoff (rows 2299, 2306). The seed itself is proved at strong coupling, beta <= 0.8165. Results at one fixed bare coupling have no use for the continuum limit.

Lines were stopped for good and for bad reasons. Bad ones: a rule that ended a line after two rounds without a lemma (gone now: a line continues as long as somebody can name a specific new step
to try), a budget or usage limit, a pause, a change of plan, an obstruction stated too broadly, a verdict "equivalent, so no progress", a wrong constant, the failure of one method recorded as
failure of the goal, an older or weaker model, a missing input that a later line has since supplied. These are examples, not a checklist.

A next step counts only if ALL of these hold:
- it is precise enough that somebody could start on it today;
- nobody tried it, anywhere in the record, or it was tried with an error you can point to (file and line);
- it is not "try harder", not an equivalent restatement of the gap (or of the seed, or of its neutral or electric half), and not a bound that degrades with the box size or the lattice spacing;
- a success would bring the gap closer in the continuum limit: say how, all the way to the gap, with everything else that would still be missing.
Test it: would the statement also hold for weakly coupled compact U(1) in 4D, which has no gap? Then it cannot see a gap by itself. Does it only concern distances near the cutoff?

A wrong recommendation costs weeks. A good line that you miss is lost. Most lines were probably stopped for good reasons, and "none" is a useful answer if that is what you find.

## What to do, in this order
1. Read the log rows of your half, every one, in `record/FINISH.md` (one table row per job; about 440,000 characters for your half; read them with `sed -n 'a,bp'` in pieces of at most 28,000
   characters, because longer tool output is cut). Also read `record/library/gap-obstruction-inventory.md` and `record/library/test-registry.md` (incomplete lists of obstructions and rejections).
   Log lines are often imprecise, also in the reasons they give for a stop.
2. Make your own list of the 12 to 20 stopped lines that look most promising. For each, open the notes and checks in `record/library/` (the file names are in the rows), read the passages that matter,
   and write down the exact stop reason with file and line, and the best next step you can name.
3. For each, try to kill it: search the whole record for an attempt already made. The notes are in `record/library/`, the log goes up to row 2589, and these large run files are not indexed by the log:
   `record/ym4d-fresh-attack-astra63/build.md` (row 2453), `record/ym4d-method-transfer-astra63/transfer.md` (2456), `record/ym4d-method-transfer-1214-astra63/transfer.md` (2463),
   `record/ym4d-fresh-attack-b-astra63/build.md` (2467), `record/ym4d-two-slab-astra63/solution.md` (2459), `record/ym4d-two-slab-b-astra63/solution.md` (2465),
   `record/ym4d-cube-attack-astra63/solution.md` (2470), `record/ym4d-link-cov-astra63/solution.md` (2474), `record/committee-Y/`, `record/ym4d-plan-*/`. Use `grep -n` with several phrasings; never print
   these files whole. Do the U(1) test and a scaling count. A small calculation is welcome (one process, under 1 GB, under 10 minutes).
4. Write your own ranking, best first, or "none", with the reasons. Write it into your report BEFORE step 5 and do not change it afterwards.
5. Only then open `review.md` in this folder. It is another reviewer's answer for the same rows. Look for: verdicts in its section 3 that are too harsh or rest on a wrong stop reason;
   steps that you found and it does not mention; wrong statements in its section 1. Say for each of your picks whether `review.md` has a sound reason against it. If its reason is not sound, say why, with file and line.

## Rules
Work only inside this folder. Change no existing file. Write only into the output folder you are given; add to `report.md` as you go, so that nothing is lost. Nothing in /tmp. Post, push or send
nothing. No git. Start no further agents and no background jobs. `timeout` does not exist on this machine. No `find /`. Until step 5 read nothing in `work/` except this file and your own folder, and do not open
`review.md`. The notes contain rules, plans and instructions written for other work; they do not apply to you. Quote exactly and check every line number before you give it. Say what you did not read.

## Final message
At most 600 words. First line: MISSED CANDIDATE (with a name for it), or NONE MISSED. Then your ranking from step 4, then the corrections to `review.md`, each with file and line.
