lead: anthropic/claude-fable-5-2/medium mac-mini-worker
lease_until: 2026-12-02T00:10Z

# Hypothesis (a) of Theorem G-BN at one beta_1 > 1011/1000: second-provider attack (row 2011)

Provenance: Claude Fable 5.2, medium effort, Mac mini worker, checkout pinned at commit 44cac7ffd, started 2026-12-01T12:10Z (from `date -u`). One session. No subagents. This is working state; it is not an audit and it grants no status.

Labels: PROVED (argument written here, not yet checked by another provider), CITED (a row or a paper, with its place), ARGUED (reasoning with a named missing step), GUESSED.

## 0. Plan (written before the reading)

1. Read the target: Theorem G-BN (row 2005, `library/gap-crux-after-bn-fable.md` Section 4) and its check (row 2007).
2. Read row 2009 (`library/gap-gbn-astra62.md`), its check, and rows 2012-2018 if their files are in the checkout; record its method, so that this row takes a different route.
3. Repo search: `library/open-core.md`, FINISH rows, `lean/`.
4. Choose the attack and write it step by step.

Sections are appended as each step ends.

## 1. Reading log and matches (CITED)

Read in full: the queue row 2011; GOAL.md; FINISH.md rules (L52-L82, L299-L352); row 2005 (`gap-crux-after-bn-fable.md`, all); row 2009 (`gap-gbn-astra62.md`, all). Read at the row line and RESULT line: rows 1992, 1994, 1995, 1999, 2002, 2006, 2007, 2008, 2010, 2012, 2013, 2014, 2016. Row 2015 (`gap-gbntool-astra62`, design of a finite condition) runs in parallel; its file is not in this checkout.

What is on file for hypothesis (a), so that this row does not repeat it:

| Item | Row | Status |
|---|---|---|
| (a) implies (b); (a) gives every Gibbs limit | 2009 (1), (2); check 2013 | PROVED, checked |
| abar_G = beta^4/128 + O(beta^5) at fixed torus | 2009 (8) | PROVED, checked |
| Sufficient: gap of the bridge law >= 1 and remainder M <= 1/4 | 2009 (12) | open inputs |
| Sufficient: link-resampling inequality with constant 3/5 | 2009 (15) | open input |
| No Schatten-p bound; no pointwise local score remainder | 2009 (4), (13) | PROVED, checked |
| No common pointwise curvature bound at 51/50; no Kotecky-Preiss bound with absolute six-cycle activities at beta >= 1011/1000 | 2014 | PROVED (author only) |
| GUIDE: (2 abar_G)^2 about 7e-5 at 51/50, falling with volume; NO ROOM at 3.00 on one 4^3 pair | 2008, 2010, 2012 | numerical, no proof weight |

Reading of the number 1011/1000 (ARGUED; used for direction only). 4 G_3 = 1.01092 (row 2016 item (1)) is the infrared bound for the critical coupling of the O(4) model on Z^3 with weight exp(beta n.n'). The relative frame h of the two ends in a flat middle slice is that model. So above 1011/1000 the frame field is ordered at some configurations, and every estimate that takes a worst case over the middle slice fails. The invariant constant abar_G does not read the frame. Its size at 51/50 is about beta^4/128 = 0.0085, against the threshold 1/2.
