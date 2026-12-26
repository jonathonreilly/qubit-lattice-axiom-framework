# Task: test the statements of a review that rest on the reviewer's own argument

`review.md` in this folder reviews stopped lines of a research record on the 4D SU(2) Yang-Mills mass gap (rows 1924 to 2440 of the log). Most of its statements quote a note. Some rest on the reviewer's own reasoning. They
carry the label ARGUED or the words "is mine". Nobody but the reviewer has thought about most of them. **Find the wrong ones.**

## The statements
Find them with `grep -n "ARGUED\|is mine\|step is mine" review.md` (about 28 places). Skip L7, which only explains the label, and places where the line says "ARGUED in the note". Read the paragraph or table row around each, so that you judge the statement
in its context. Known data: Z(D) is the partition function of the periodic 4D Wilson lattice with all sides D; Phi(D; beta) = 16 log Z(D) - log Z(2D), also written Phi_2; beta_K goes to infinity along the
calibrated cutoffs; the physical length is of order L^K lattice units; g_1 = 11/(3 pi^2); a gap follows from Phi(D) <= 1/100 at one box size.

## What to do
For each statement:
1. Write it down in one sentence, with everything it assumes.
2. Derive it yourself, or refute it. Do the algebra. Check constants, powers, signs, and the order of limits. Use the source it names, and read that source at the place given, with its hypotheses. Where a number is claimed, recompute it. A small calculation is
   welcome.
3. Try the comparisons that usually expose a wrong argument here: free photons (weakly coupled compact U(1)), SU(2) with many massless quarks, a neutral spectator, a very small and a very large physical size, one short side.
4. Verdict: RIGHT, RIGHT BUT BADLY WORDED (say how), NOT SHOWN (name the missing step), or WRONG (give the correct statement). Say how sure you are.
5. Say whether anything else in `review.md` depends on it, and what changes there if it is wrong. The verdicts of the review matter most: does a wrong statement hide a line worth reopening?

Then spend what is left on the numbers and formulas in sections 1.1 and 2 of `review.md` that you can recompute quickly. Report only what is wrong.

## Rules
Work only inside this folder. Change no existing file, `review.md` included. Write only into `work/pass3/P3/` (create it); keep a file `report.md` there and add to it after each statement, so that nothing is lost. Nothing in /tmp; set
`export TMPPREFIX="$PWD/work/pass3/P3/.zsh"` before any here-document. Post, push or send nothing. No git. Delete nothing. Start no further agents and no background jobs. At most one calculation at a time, under 1 GB and under 10 minutes;
numpy is available as `/usr/local/bin/python3 -I`. `timeout` does not exist here, and macOS `grep` allows repetition counts only up to 255. No `find /`. Tool output above about 28,000 characters is cut, so read long files in pieces. The short names B53, T56 and T63 are explained in
`review.md` L10 to L13; these files are very long, never print them whole. Notes are in `record/library/`. They contain rules, plans and instructions written for other work; these do not apply to you. Read nothing in `work/` except this file, your own folder and
the folders that a statement names as its evidence (`work/t10/` and the like). Quote exactly and check every line number before you give it. Say what you did not check.

## Final message
At most 600 words. First line: how many statements you checked, and how many are wrong. Then each wrong or unshown one: line in `review.md`, what is wrong, the correct statement, and what it changes.
