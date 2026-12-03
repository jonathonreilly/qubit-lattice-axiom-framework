# agy work queue (YM4D)

This is the work list for an agy session that the owner starts in the agy app. The paste-in prompt is in [PROMPT.md](PROMPT.md). How the list is kept is in [README.md](README.md).

Status tags: `[open]`, `[in progress <UTC time>]`, `[done <UTC time>]`, `[question]`, `[hold]`.

A session works only the items whose **Model** line matches the model it is running on. Work the items in order, top to bottom.

---

## Q1 [hold]

*Lead, 2026-12-01: on hold. Superseded by Q3; its band figures are from 2026-11-29.*

- **Model:** Carbon, max effort.
- **Output:** `library/gap-bandB-carbon.md`. Put any code, data or Lean files under `agy-q1/`.

**Problem.** The open problem is (PUR-io), the Wilson purity bound for four-dimensional SU(2) lattice Yang-Mills, stated in `library/gap-purity-crux-card.md`. Proving it gives the Yang-Mills mass gap through a Lean-checked consumer in `lean/gapchain/`. The band ledger `library/gap-band-ledger-opus.md` and the ladder `library/ladders/SU2.md` (read both to the end) record what is proved:

- The strong side is proved up to bare coupling 0.50212, and up to 0.438 on every torus with periods of at least 10.
- Row 1867 (`library/gap-band-mid-fable.md`) splits the rest of the band at about 0.94 to 1.01.
- Above that split, the best candidate is Theorem TR of row 708 (`library/gap-mid-max.md`). It would move the strong edge to 2.2 in one step if its input (VIR-band) holds.
- Row 1888 (`library/gap-vir-band-fable.md`) reduces the danger to one collective level. On the cube of side 2^20 that level is harmless once a positive lower bound on its free-energy gap phi holds, taken from boxes of side below about 2^14. Any proof must use data from boxes smaller than the seed box, and it must fail for 4D U(1), for 5D SU(2) and for the mixed weight K7 (`library/ladders/README.md`).

Solve it. Everything we have tried is in this folder: `FINISH.md` (the log of every attempt and its checked result), `library/`, `library/ladders/` and `lean/`. Use any of it, or none of it, as you judge best.

Create the output file first and write your work into it as you go, one step at a time. Say which steps are fully proved and which are not, and cite sources exactly. Any computation used in a proof must be exact (rational or interval arithmetic) and recorded so that it can be rerun. Finish with a summary of what you achieved and what is still open, and a last line starting `RESULT:`.

---

## Q2 [hold]

*Lead, 2026-12-01: on hold so that Neon takes Q4 first (owner request). Re-check row 2023 (`library/gap-obscheck-weak-astra62.md`) found that "STEP-1 is not an engine" was never proved (row 1860 has no STEP-1 kill test), so this item is live again: the lead will set it to `[open]` when Q4 is done.*

- **Model:** Neon, max effort.
- **Output:** `library/gap-step1-core-neon.md`. Put any code under `agy-q2/`.

**Problem.** Uniform STEP-1 is the signed, uniform-in-cutoff one-loop step on the box coupling of 4D SU(2) Wilson theory along the calibrated trajectory. It blocks the weak-coupling side of (PUR-io) (`library/gap-purity-crux-card.md`).

- The coefficient 11/(8 pi^2) is proved as g -> 0 at a fixed box (rows 1826 and 1827, check 1831).
- The uniform version is open. Its open term is the one in row 1830 (`library/gap-step1-uniform-astra62.md`).
- The checks of rows 1875 and 1884 (`library/gap-step1-carbon-check-opus.md`, `library/gap-iaem-carbon-check-opus.md`) show that the reformulations (IAEM) and (PCAE) are not simpler than this term.
- Closing it needs, among other things, two-sided bounds on the large-field history sums. The cited construction bounds those sums only from above.

Solve it: prove row 1830's open term, or show it is false and find what replaces it. Everything we have tried is in this folder (`FINISH.md`, `library/`, `library/ladders/`, `lean/`). Use any of it, or none of it.

Create the output file first and write your work into it as you go. Say which steps are fully proved and which are not, and cite sources exactly. Any computation used in a proof must be exact and recorded so that it can be rerun. Finish with a summary and a last line starting `RESULT:`.

---

## Q3 [done 2026-12-01T18:16Z]

*Lead: the Carbon session stopped on Google's quota after writing library/gap-gbn-carbon.md and agy-q3/ (uncommitted); the lead copied them to claude/ym4d-hard-route as FINISH row 2040.*

- **Model:** Carbon, max effort.
- **Output:** `library/gap-gbn-carbon.md`. Put any code, data or Lean files under `agy-q3/`.

**Before you start.** Run `git fetch origin claude/ym4d-hard-route` and merge it into this branch, so that you have `FINISH.md` through row 2018. Your last run is row 2016 (`library/gap-crux-carbon3.md`). Its two cross-provider checks, rows 2017 and 2018, are running; read their files if they exist.

**Problem.** Prove hypothesis (a) of Theorem G-BN at one rational coupling beta_1 > 1011/1000, uniformly in the torus and in the end pair. Aim as high in beta_1 as your method reaches.

- Theorem G-BN is row 2005 (`library/gap-crux-after-bn-fable.md`, Sections 4 and 5), checked by row 2007. Hypothesis (a) is abar_G < 1/2. Here abar_G is the supremum, over end pairs (x, y) and smooth gauge-invariant f, of |Cov(f, s_x)| / (E|grad f|^2)^(1/2) under the bridge law nubar_(x,y). That is the three-dimensional SU(2) Wilson law at beta with both end slices integrated over the gauge group. s_x is the induced score.
- Row 2009 (`library/gap-gbn-astra62.md`, checked by row 2013) proved that (a) alone suffices. It implies the base condition, and it gives exponential clustering in time of every gauge-invariant slice observable in every Gibbs limit of the tori whose four periods are all even and at least n_0, with the time period going to infinity. So (a) at beta_1 is (M-1r) at beta_1, and it moves the lower band endpoint to beta_1.
- Row 2009 also reduces (a) at 51/50 to criterion (12): an invariant Poincare gap of the bridge law of at least 1 and a remainder of at most 1/4. On invariant functions the gap is 12 at zero coupling.
- Obstructions on file. Checked (row 2013), so avoid them:
  - Schatten-norm bounds, row 2009 (4).
  - Pointwise local score approximations that ignore winding loops, row 2009 (13).
- Unchecked (check row 2020 is running; you may challenge them; each excludes only its exact class):
  - A common pointwise curvature (Gamma_2) bound on invariant tests, row 2014 (8)-(12).
  - Kotecky-Preiss with separate six-cycle activities, row 2014 (13)-(16).
  - The frame-space hypotheses of rows 1992-2006, which fail by beta 1.19-1.35.
- Numerical guides (no proof weight) are rows 2008, 2010 and 2012. On adaptively searched ends, (2 abar_G)^2 is about 1e-4 at 51/50 and falls with the volume. It is at most 0.25 at 2.0 and about 0.55 at 2.3 on the 4^3 torus. The worst ends carry winding holonomies, and the worst test is the winding-loop sum.
- Row 2015 (`library/gap-gbntool-astra62.md`, if it exists) is designing a certified finite-volume tool for (a) in parallel. Take a different route, or finish theirs.

Solve it. Close it completely. Everything we have tried is in this folder: `FINISH.md`, `library/` and `lean/`.

Create the output file first and write your work into it as you go. Say which steps are fully proved and which are not, and cite sources exactly. Any computation used in a proof must be exact (rational or interval arithmetic), recorded so that it can be rerun, and Lean-checked where it is a proof step. We check Lean with Lean 4.36.0, using `import Init` or this repository's `lean/` only, and never `native_decide`. Do not call a file Lean-checked until we have run it. Monte Carlo is a guide only. Finish with a summary of what you achieved and what is still open, and a last line starting `RESULT:`.

---

## Q4 [done 2026-12-01T21:11Z]

- **Model:** Neon, highest thinking (max effort).
- **Output:** `library/gap-approach-eval-neon.md`. Put any code or data under `agy-q4/`.

**Before you start.** Run `git fetch origin claude/ym4d-hard-route` and merge it into this branch, so that you have `FINISH.md` through row 2018 or later.

**Task (owner's request).** Evaluate our approach. Confirm or refute it. The approach has two parts: raising the floor and lowering the ceiling of the open band of couplings for four-dimensional SU(2) lattice Yang-Mills. The target is the crux (PUR-io), with (CUB-SEED) and calibrated ExpClusters, in `library/gap-purity-crux-card.md`. Read the card first. The band and its two endpoints are recorded in `library/gap-band-ledger-opus.md` (read it to the end) and `library/ladders/SU2.md`.

- **Raising the floor (strong side).** This side has two lines.
  - The first is block-cover certificates for the Wilson weight and for effective actions. The proved wide-scope endpoint is 0.4838 (check 1981). Carbon's row 2016 (`library/gap-crux-carbon3.md`, under check in rows 2017 and 2018) claims 0.4920, and 1/2 on larger tori.
  - The second is the temporal-gauge slice chain, rows 1992-2015. Read each row's RESULT line in `FINISH.md` and these notes in full: `library/gap-ec-fable.md`, `library/gap-bntyp-fable.md`, `library/gap-crux-after-bn-fable.md` and `library/gap-gbn-astra62.md`, with their checks. The frame-space hypotheses (BN') and (TN) stop near beta 1.2-1.35, for the reason given by Proposition F2 of row 1995. The gauge-invariant Theorem G-BN of row 2005 needs one input, hypothesis (a). Row 2009 shows that (a) gives (M-1r) in every Gibbs limit. Monte Carlo guides (rows 2008, 2010 and 2012) show large room up to beta about 2.3. Every standard tool tried on (a) fails with a proved obstruction (rows 2009 and 2014). Row 2015 is designing a new certified tool, and Carbon's queue item Q3 attacks (a).
- **Lowering the ceiling (weak side).** The ceiling is y_F > 2^2800, from the Sussman-Alpoge account of Balaban's method. Read the ledger's weak-side sections, rows 1672 and 1940, the (W) step on the card, uniform STEP-1 (rows 1826-1884 and Q2 above), and CURV-L (rows 1922 and 1926).

**Questions to answer, each with your reasons and exact citations:**

1. Is the floor-raising approach on the path to a full solution? In particular, row 2005 Section 2.2 says a decay statement for the Wilson weight at one beta near 1 is an exit only if it survives the change of action along the scale chain. Is a proof of (a) at beta_1 (that is, (M-1r) at beta_1) worth what it costs, and what must accompany it?
2. Is the gauge-invariant chain (Theorem G-BN, criterion (12) of row 2009) the right tool to push the floor, or is there a better one? Is (a) likely true where the guides say, and what is the best way to prove it?
3. Is our ceiling-lowering approach sound? What is the most promising way to get any explicit weak endpoint below 2^2800, and to meet the strong side?
4. Do the two sides fit together into a proof of the crux, the way the card and the ledger describe? What is missing between them, and what would you do differently?
5. Give a ranked plan: the next three rows you would run, and why each moves us most toward the full solution.

You may also prove things if a short proof settles a question. Label each statement PROVED, CITED, ARGUED or GUESSED. Any computation used in a proof must be exact and recorded so that it can be rerun. Do not call anything Lean-checked unless we have run it. Create the output file first and write your work into it as you go. Finish with a summary of your verdict on each part, and a last line starting `RESULT:`.

---

## Q5 [done 2026-12-01T20:45Z]

- **Model:** Carbon, max effort.
- **Output:** `library/gap-crux-sketch-carbon.md`. Put any code, data or Lean under `ym4d-crux-sketch-carbon/`.

**Before you start.** Run `git fetch origin claude/ym4d-hard-route` and merge it into this branch.

Proof skeleton for the Yang-Mills Millennium problem, independent draft. The owner (2026-12-01) asked every advanced model for a max-reasoning pass at a proof skeleton, to be combined afterwards, and asked that you get a lot of leeway. Other models write their own drafts; do not read any other library/gap-crux-sketch-*.md file. Paths are relative to the lane folder .claude/science/physics-loops/ym4d-hard-route-20261030. Never write absolute home paths into any file.

The target is the Clay Millennium Prize problem 'Yang-Mills existence and mass gap', as stated by Jaffe and Witten: for any compact simple gauge group G, prove that a non-trivial quantum Yang-Mills theory exists on four-dimensional Euclidean/Minkowski space-time (satisfying the Osterwalder-Schrader or Wightman axioms, or axioms at least as strong) and has a mass gap Delta > 0. The target is the whole problem, not any sub-problem this lane happens to be working on. For orientation only: this lane's current route works with SU(2) on the lattice; GOAL.md and library/t0-skeleton.md state the existence target it uses (OS axioms with O(4), growth and clustering), and library/gap-purity-crux-card.md states the lane's current bottleneck, (PUR-io), whose kernel-checked Lean consumer (lean/gapchain/GapChain/Offset.lean L701) gives an SU(2) mass gap on the asymptotically free trajectory. That route, its sub-targets and its framing are ours, not the problem's: use them, change them, or replace them, and say how your skeleton reaches the full statement (existence with the axioms, Euclidean invariance and reconstruction, the mass gap, and every compact simple G or how the SU(2) case extends).

What we want from you: your best skeleton of how the problem could actually be solved - in the spirit of the Sussman-Alpoge sketch of their Yang-Mills account (library/sa-index/README.md) - a tree of exact statements down to leaves, each leaf marked proved (with where), cited, or open, and the open leaves made as small, concrete and independent as you can. Structure it however you judge best. You may restructure from first principles, ignore the lane's past framing, propose new mathematics, or argue that some part of the current approach is wrong. Say what you think the real difficulty is.

We want independent approaches: develop your own line, not a summary of ours. You may review our work to date and the state of the published literature (Balaban; the Sussman-Alpoge account; constructive field theory, rigorous renormalisation group, functional inequalities, gauge-theory probability, and anything else you find relevant) to decide what is already known and where the real gap is. If you fetch papers, read them from a fresh empty directory outside the repository and never commit them. Useful material in this lane, to use or ignore as you judge: the crux card; the band ledger library/gap-band-ledger-opus.md; FINISH.md (about 2000 rows; its RESULT lines record every attempt and check - grep it rather than reading it whole; rule 12 near the top says how we treat checks, obstructions and Monte Carlo guides); older skeletons library/gap-skeleton-final.md, gap-crux-skeleton-max.md, gap-univk-skeleton.md; today's rows 1984-2042 (strong endpoint now 123/250 on the wide family; temporal-gauge tools G-BN, MET and the drift theorem; Theorem CUB's cubic-defect step on the weak side, rows 2032/2035); the obstruction scopes in library/gap-citation-pass-opus.md and gap-obscheck-*.md.

Only a few hard rules: label claims PROVED, CITED, ARGUED or GUESSED; nothing recalled or numerical is load-bearing; a statement equivalent to the target or to an open input is not progress, so say when a step only restates; use an obstruction only at its checked scope; a Monte Carlo result is a guide, never a proof step. Credit prior rows by number, Ethan Sussman and Levent Alpoge (with Claude and Codex) for their account, and Balaban for his papers. Your output file is library/gap-crux-sketch-carbon.md; put any code, data or Lean under ym4d-crux-sketch-carbon/. Create the output file first and add to it as you go. End with a line starting RESULT:.


---

## Q6 [done 2026-12-01T21:21Z]

- **Model:** Neon, max effort (xhigh).
- **Output:** `library/gap-crux-sketch-neon.md`. Put any code, data or Lean under `ym4d-crux-sketch-neon/`.

**Before you start.** Run `git fetch origin claude/ym4d-hard-route` and merge it into this branch.

Proof skeleton for the Yang-Mills Millennium problem, independent draft. The owner (2026-12-01) asked every advanced model for a max-reasoning pass at a proof skeleton, to be combined afterwards, and asked that you get a lot of leeway. Other models write their own drafts; do not read any other library/gap-crux-sketch-*.md file. Paths are relative to the lane folder .claude/science/physics-loops/ym4d-hard-route-20261030. Never write absolute home paths into any file.

The target is the Clay Millennium Prize problem 'Yang-Mills existence and mass gap', as stated by Jaffe and Witten: for any compact simple gauge group G, prove that a non-trivial quantum Yang-Mills theory exists on four-dimensional Euclidean/Minkowski space-time (satisfying the Osterwalder-Schrader or Wightman axioms, or axioms at least as strong) and has a mass gap Delta > 0. The target is the whole problem, not any sub-problem this lane happens to be working on. For orientation only: this lane's current route works with SU(2) on the lattice; GOAL.md and library/t0-skeleton.md state the existence target it uses (OS axioms with O(4), growth and clustering), and library/gap-purity-crux-card.md states the lane's current bottleneck, (PUR-io), whose kernel-checked Lean consumer (lean/gapchain/GapChain/Offset.lean L701) gives an SU(2) mass gap on the asymptotically free trajectory. That route, its sub-targets and its framing are ours, not the problem's: use them, change them, or replace them, and say how your skeleton reaches the full statement (existence with the axioms, Euclidean invariance and reconstruction, the mass gap, and every compact simple G or how the SU(2) case extends).

What we want from you: your best skeleton of how the problem could actually be solved - in the spirit of the Sussman-Alpoge sketch of their Yang-Mills account (library/sa-index/README.md) - a tree of exact statements down to leaves, each leaf marked proved (with where), cited, or open, and the open leaves made as small, concrete and independent as you can. Structure it however you judge best. You may restructure from first principles, ignore the lane's past framing, propose new mathematics, or argue that some part of the current approach is wrong. Say what you think the real difficulty is.

We want independent approaches: develop your own line, not a summary of ours. You may review our work to date and the state of the published literature (Balaban; the Sussman-Alpoge account; constructive field theory, rigorous renormalisation group, functional inequalities, gauge-theory probability, and anything else you find relevant) to decide what is already known and where the real gap is. If you fetch papers, read them from a fresh empty directory outside the repository and never commit them. Useful material in this lane, to use or ignore as you judge: the crux card; the band ledger library/gap-band-ledger-opus.md; FINISH.md (about 2000 rows; its RESULT lines record every attempt and check - grep it rather than reading it whole; rule 12 near the top says how we treat checks, obstructions and Monte Carlo guides); older skeletons library/gap-skeleton-final.md, gap-crux-skeleton-max.md, gap-univk-skeleton.md; today's rows 1984-2042 (strong endpoint now 123/250 on the wide family; temporal-gauge tools G-BN, MET and the drift theorem; Theorem CUB's cubic-defect step on the weak side, rows 2032/2035); the obstruction scopes in library/gap-citation-pass-opus.md and gap-obscheck-*.md.

Only a few hard rules: label claims PROVED, CITED, ARGUED or GUESSED; nothing recalled or numerical is load-bearing; a statement equivalent to the target or to an open input is not progress, so say when a step only restates; use an obstruction only at its checked scope; a Monte Carlo result is a guide, never a proof step. Credit prior rows by number, Ethan Sussman and Levent Alpoge (with Claude and Codex) for their account, and Balaban for his papers. Your output file is library/gap-crux-sketch-neon.md; put any code, data or Lean under ym4d-crux-sketch-neon/. Create the output file first and add to it as you go. End with a line starting RESULT:.

## Q7 [done 2026-12-02T00:00Z]

- **Model:** Carbon.
- **Output:** `library/gap-p4-slab-carbon.md`. Put any code, data or Lean under `ym4d-p4-slab-carbon/`.

**Before you start.** Run `git fetch origin claude/ym4d-hard-route` and merge it into this branch (never rebase).

FINISH row 2068. The engine gain P4 of the Yang-Mills crux, independent attack. Paths are relative to the lane folder .claude/science/physics-loops/ym4d-hard-route-20261030. Never write absolute home paths into any file; do not save raw sample arrays. A Codex session works the same target independently (row 2067); do not read library/gap-p4-slab-astra62.md.

Target, the Clay problem: existence and a mass gap for four-dimensional quantum Yang-Mills with any compact simple group. Our frozen proof tree is library/gap-crux-skeleton-combined.md (row 2048; read section 0a first, it overrides the body; then sections 3.7, 3.8, 4.5, 4.6 and 8). The whole problem now turns on one order-one estimate across the band of scales between weak-coupling control and an infrared exit. In form A (M3-A with the ultraviolet leg M2b) that estimate is a scale-stepping monotone whose net gain per logarithmic scale exceeds (2/3) g_1 (g_1 the one-loop rate) after every loss of the step, uniformly on the calibrated trajectory. The engine leaf is M5-P, P4.

Where we stand. Row 2064 (library/gap-net-screen-astra62.md; GUIDE, unchecked; its Lean diagnostics replayed by the lead) fixed a dressed class: a stack of time slabs, keeping on each interface the tangential boundary data in a transverse pass band D_h = h^(-1) D and integrating everything else, repeated at spacing Lh. At Gaussian order its net step is exactly g_1 log L in the bulk (the seam terms cancel under dilation in four dimensions), and with ordinary pinned outer walls it keeps more than 35/44 of g_1 log L. So the Gaussian margin over (2/3) g_1 is g_1/3 in the bulk and more than (17/132) g_1 log L per step at finite walls. Row 2060 (library/gap-engine-screen-astra62.md) shows that projected score variances are not the net response; use the net, change-of-variables-invariant quantity. Row 2064's 'Interpretation' section lists what a finite-coupling proof must supply: a bound on the full conditional boundary action on the Wilson traces actually reached (rough backgrounds, mixing between transverse momenta, a conditional law that need not factor); closure of the class under the step (P1), its start (P3), the seed tolerance and admissible side fixed in advance (C12), and the exit (M4), unless the monotone is the cubic defect Phi itself.

Solve it: prove P4 for this class, or for a class of your own that you show is at least as good, at order-one coupling on the calibrated trajectory for SU(2) (general-group formulas where they cost nothing): a net gain per step above (2/3) g_1 log L with an explicit margin, uniform in the cutoff, with every loss of the step paid, and say how it feeds the consumer (Theorem CUB / ExpClusters through the cubic defect, or the stated exit). You choose the method; build the tool you need if none exists. If you cannot close it, prove the strongest exact part, state the missing lemma with its quantifiers, and say why your method stops there. A counterexample to a stated form is a result for that form only; keep obstruction work under about 20% unless the obstruction is the deliverable. A statement equivalent to the target or to an open input is not progress: say so when a step only restates.

Process rules: nothing recalled or numerical is load-bearing; prove every constraint you rely on; every computation in a proof exact or certified, recorded under your scripts folder, and Lean-checked where it is a proof step (Lean 4.36.0, Init only, never native_decide; annotate binder types so that elaboration cannot change them; the lead replays); a Monte Carlo result is a guide, never a proof step. Numeric lock for runs over a minute; BLAS threads 1. Credit prior rows by number, Ethan Sussman and Levent Alpoge (with Claude and Codex) for their account, Balaban for his papers, and Luscher, Narayanan, Weisz and Wolff for the Schrodinger functional. Write the output file first and add to it as you go. Labels PROVED, CITED, ARGUED, GUESSED. End with a summary and a line starting RESULT:. Write about 80% toward ASD-STE100.

## Q8 [done 2026-12-02T01:45Z]

- **Model:** Carbon.
- **Output:** `library/gap-p4-band-carbon.md`. Put any code, data or Lean under `ym4d-p4-band-carbon/`.

**Before you start.** Run `git fetch origin claude/ym4d-hard-route` and merge it into this branch (never rebase).

FINISH row 2078. The engine gain P4 of the Yang-Mills crux, round 3, independent attack. Paths are relative to the lane folder .claude/science/physics-loops/ym4d-hard-route-20261030. Never write absolute home paths into any file; do not save raw sample arrays. A Codex session works the same target independently (row 2077); do not read library/gap-p4-band-astra62.md.

Target, the Clay problem: existence and a mass gap for four-dimensional quantum Yang-Mills with any compact simple group. Our frozen proof tree is library/gap-crux-skeleton-combined.md (row 2048; read section 0a first, it overrides the body; then sections 3.8, 4.5, 4.6 and 8). The whole problem turns on one order-one estimate across the band of scales; in form A it is the engine gain P4: a propagated stiffness ceiling must drop by more than (2/3) g_1 log L per scale step, every loss paid, uniformly on the calibrated trajectory (g_1 the one-loop rate, 11/(3 pi^2) in SU(2) Wilson units).

Where we stand (read in full what you build on). Row 2064 (library/gap-net-screen-astra62.md): the dressed slab class, Gaussian net step g_1 log L. Row 2067 (library/gap-p4-slab-astra62.md): a one-link-circle gain, the prefix and Fisher bounds (5a)/(5b), the bare-ceiling saving, the reflected identity (4), and P4 stated exactly as its (7). Row 2068 (library/gap-p4-slab-carbon.md, agy Carbon; under check in row 2074, so its Proposition 2.1 on Weyl-conjugate walls is unchecked and you may challenge it): an anchored Gaussian-channel tower, the step identity Theorem 3.1, the L = 2 parity Theorem 3.2, the conditional consumer bridge Theorem 4.1. Row 2071 (library/gap-p4-iter-astra62.md): the pinwise projection identity (1)-(2) carries a RUNNING ceiling; with full faces kept until released, (D) and (E) lower a running full-face ceiling by G_d = c_A(b) d (M_d^2 - 1)/(6A) per doubling at every rough pin, which gives at least (3/4) g_1 log 2 per step only on the prefix d <= c (log N_t / log log N_t)^2 at a fixed microscopic strength b in a compact interval (its (C2), (F), (F1)); slowly growing b by (F3). Its 'What is still required' section states the gap: by this route each released section needs information I >= 32 d (Delta + l_step), proportional to the height d, while (C2) certifies only order (log N_t / log log N_t)^2; on the band, d runs up to exponentially many lattice spacings and b = beta_K grows like K. Row 2072 (library/gap-exit-astra62.md; under check in row 2076, unchecked) notes that a slab stiffness bounds only the nonsinglet wall fraction (by 2H), so the exit may need a second ingredient for neutral states; you may address this if your monotone can.

Solve it: prove P4 on the calibrated band, i.e. extend row 2071's iterable running-ceiling gain to heights d through the whole band and to strengths b = beta_K along the calibrated trajectory with a net rate above (2/3) g_1 and an explicit margin; for example by a section-information lower bound that grows with d at physical scale, or by another part of the Hessian that pays the discount, or by a better monotone you show the consumer can use. If you cannot close it, prove the strongest exactly stated part and give the missing lemma with its quantifiers and why your method stops there. A counterexample to a stated form is a result for that form only; keep obstruction work under about 20%. A statement equivalent to the target or to an open input is not progress: say when a step only restates.

Process rules: nothing recalled or numerical is load-bearing; prove every constraint you rely on; every computation in a proof exact or certified, recorded under your scripts folder, and Lean-checked where it is a proof step (Lean 4.36.0, Init only, never native_decide; annotate binder types so that elaboration cannot change them; the lead replays); a Monte Carlo result is a guide, never a proof step. Numeric lock for runs over a minute; BLAS threads 1. Credit prior rows by number, Ethan Sussman and Levent Alpoge (with Claude and Codex) for their account, Balaban for his papers, and Luscher, Narayanan, Weisz and Wolff for the Schrodinger functional. Write the output file first and add to it as you go. Labels PROVED, CITED, ARGUED, GUESSED. End with a summary and a line starting RESULT:. Write about 80% toward ASD-STE100.

## Q9 [done 2026-12-02T02:38Z]

- **Model:** Carbon.
- **Output:** `library/gap-p4-1w-carbon.md`. Put any code, data or Lean under `ym4d-p4-1w-carbon/`.

**Before you start.** Run `git fetch origin claude/ym4d-hard-route` and merge it into this branch (never rebase).

FINISH row 2083. Engine round 4 on the one-wall monotone, with an exit that covers the neutral sector. Paths are relative to the lane folder .claude/science/physics-loops/ym4d-hard-route-20261030. Never write absolute home paths into any file; do not save raw sample arrays.

Target, the Clay problem: existence and a mass gap for four-dimensional quantum Yang-Mills with any compact simple group. Our frozen proof tree is library/gap-crux-skeleton-combined.md (row 2048). Read sections 0a and 0b first (they override the body), then 3.8, 4.5, 4.6 and 8. The consumer is Theorem CUB (ym4d-term/GapChain/CubicSeed.lean, rows 1930/1932).

Where we stand (read in full what you build on). Your row 2078 (library/gap-p4-band-carbon.md; a targeted Codex check, row 2082, runs in parallel, so treat its claims as unchecked) proposed the one-wall stiffness H_1w on a fixed periodic box as the engine monotone: H_1w = 2 H_2w, a bare start H_1w(a) <= beta, the exact L-slab sewing identity (3.6), a zero-wall-loss Gaussian step, and stated the open Lemma P4-1W-BAND (6.1) with three stopping methods (6.2). Section 0b of the skeleton records two checked steering results: S1 (Weyl-conjugate walls; one moving wall is the right design) and S2 (check 2076: a monotone determined only by normalized wall-response data, such as a stiffness, cannot give a universal cubic exit, because neutral wall states carry zero Casimir; form A needs a monotone that measures neutral data, for example the cubic defect Phi itself, or an action-specific neutral-charged relation for pure Wilson). Row 2079 (library/gap-uvfix-astra62.md) replaced the fixed-side carry by its weaker input (10) after one exit. Rows 2067, 2071, 2077 (Astra) give engine tools on internal-plane classes whose starts are too high. A Codex row (2080, library/gap-phi-engine-astra62.md when it appears; do not read it) attacks an engine on Phi itself.

Solve it: prove Lemma P4-1W-BAND on the calibrated band (net gain above (2/3) g_1 log L per step, every loss paid, uniform in the cutoff), and make the exit cover the neutral sector, either by a pure-Wilson relation between the neutral and charged sectors of the slab transfer, or by replacing H_1w with a monotone that also measures neutral data while keeping its bare start and full Gaussian slope. If you cannot close it, prove the strongest exactly stated part and give the missing lemma with its quantifiers and why your method stops there. A counterexample to a stated form is a result for that form only; keep obstruction work under about 20%. A statement equivalent to the target or to an open input is not progress: say when a step only restates.

Process rules: nothing recalled or numerical is load-bearing; prove every constraint you rely on; every computation in a proof exact or certified, recorded under your scripts folder, and Lean-checked where it is a proof step (Lean 4.36.0, Init only, never native_decide; annotate binder types; never write the characters slash-hyphen or hyphen-slash inside a comment, since Lean reads them as comment delimiters; the lead replays). A Monte Carlo result is a guide, never a proof step. Credit prior rows by number, Ethan Sussman and Levent Alpoge (with Claude and Codex) for their account, Balaban for his papers, and Luscher, Narayanan, Weisz and Wolff for the Schrodinger functional. Create the output file first and add to it as you go. Labels PROVED, CITED, ARGUED, GUESSED. End with a summary and a line starting RESULT:.

## Q10 [done 2026-12-02T03:11Z]

- **Model:** Neon, max effort (xhigh).
- **Output:** `library/gap-next-neon.md`.

FINISH row 2085. Strategy consult; independent answer. The brief follows in full.

Strategy consult, 2026-12-02 (FINISH rows 2084-2088): one independent answer per model. Paths are relative to the lane folder .claude/science/physics-loops/ym4d-hard-route-20261030. Never write absolute home paths into any file. Do not read any other library/gap-next-*.md file; we want independent answers.

The owner's question: given the status below, what should we do next?

The target is the Clay Millennium problem 'Yang-Mills existence and mass gap' (Jaffe-Witten): for any compact simple gauge group, a non-trivial quantum Yang-Mills theory on four-dimensional space-time satisfying the Wightman or Osterwalder-Schrader axioms, with a mass gap. The lane works the SU(2) lattice route. Credit Ethan Sussman and Levent Alpoge (with Claude and Codex) for their account and Lean release, Balaban for his papers, and the OpenAI and yang-mills-group authors for their public Lean claim.

The owner's yardstick, which the lead adopted today: progress counts only if a band endpoint moves or a lemma is proved inside the order-one band. The band is the range of bare couplings where neither weak-coupling control nor a strong-coupling (gap) proof is available.
- Strong endpoint (gap proved at fixed coupling, on stated families): 0.438 a week ago, 0.492 now (123/250, rows 2016/2017, Lean certificates replayed).
- Weak endpoint: only an existential y_F > 2^2800; unchanged.
- Lemmas proved inside the band: none, this week or before.

Assets on file (read the sources, not this summary, before relying on any of them): the release's SU(2) existence with the OS axioms (replay row 1455); three kernel-checked consumers that turn one finite-volume estimate into the SU(2) gap and a unique vacuum (ExpClusters, rows 1679/1681/1691; Theorem CUB on the cubic defect, ym4d-term/GapChain/CubicSeed.lean, rows 1930/1932; (PUR-io), lean/gapchain/GapChain/Offset.lean); OpenAI's public all-group existence at component level with no gap (row 2062, library/gap-e2-read-luna.md); the band ledger library/gap-band-ledger-opus.md.

What the lane did this week (FINISH.md rows 1984-2083; grep it; RESULT text is in each row): a combined proof skeleton from five models, checked and frozen with binding corrections (library/gap-crux-skeleton-combined.md, sections 0a and 0b); engine attacks on slab stiffness monotones (rows 2060, 2064, 2067, 2071, 2077: real tools, but gains only at fixed coupling strength or from starts far above the bare coupling); a check (row 2076) showing that a stiffness monotone cannot by itself give the cubic exit because neutral wall states carry zero Casimir; Carbon's one-wall stiffness (row 2078, under check); an ultraviolet leg reduced to one pressure 'no oscillation across cutoffs' input (rows 2065, 2070, 2075, 2079); form L (rows 2066, 2069, 2073) reduced to a loop estimate; checks 2074 and 2076. Running now: an engine on the cubic defect itself (row 2080), the pressure input (row 2081), the check of row 2078 (row 2082), Carbon's one-wall round 4 (row 2083). The owner noted that the lead had reported 'the problem narrowed' for a week while the yardstick barely moved.

Resources: Codex models (gpt-6.2-astra for proofs, cheaper ones for reading), Claude models (Fable 5.2, Opus 5.5), Gemini agy models (Carbon, Neon, one session at a time); Lean 4.36.0 on a Mac mini (16 GB) for kernel replays of exact computations; a laptop. Rules: nothing recalled or numerical is load-bearing; Monte Carlo is a guide only; exact or Lean-checked computation is allowed as a proof step.

Answer, from your own judgment (you may read anything in the lane, the account and the literature):
1. Should the lane continue on this problem at its current rate, change course, scale down, or stop? Say why, with your honest estimate of whether this approach can reach the target, and what the realistic best outcome is.
2. If it continues: the single direction most likely to move a band endpoint or prove a first lemma inside the band within about 20 runs; why that direction and not the others; the first three runs, each with its deliverable and a kill criterion.
3. What the lane is doing wrong in method or process, if anything.
4. Any better use of these resources for the same goal or a nearby goal worth doing (for example a publishable intermediate result), with its value stated.

Label claims PROVED, CITED, ARGUED or GUESSED. Keep it under about 2000 words. Write the output file first and add to it as you go. End with a line starting RESULT: that gives your recommendation in one sentence.

## Q11 [done 2026-12-02T02:50Z]

- **Model:** Carbon.
- **Output:** `library/gap-next-carbon.md`.

FINISH row 2086. Strategy consult; independent answer. The brief follows in full.

Strategy consult, 2026-12-02 (FINISH rows 2084-2088): one independent answer per model. Paths are relative to the lane folder .claude/science/physics-loops/ym4d-hard-route-20261030. Never write absolute home paths into any file. Do not read any other library/gap-next-*.md file; we want independent answers.

The owner's question: given the status below, what should we do next?

The target is the Clay Millennium problem 'Yang-Mills existence and mass gap' (Jaffe-Witten): for any compact simple gauge group, a non-trivial quantum Yang-Mills theory on four-dimensional space-time satisfying the Wightman or Osterwalder-Schrader axioms, with a mass gap. The lane works the SU(2) lattice route. Credit Ethan Sussman and Levent Alpoge (with Claude and Codex) for their account and Lean release, Balaban for his papers, and the OpenAI and yang-mills-group authors for their public Lean claim.

The owner's yardstick, which the lead adopted today: progress counts only if a band endpoint moves or a lemma is proved inside the order-one band. The band is the range of bare couplings where neither weak-coupling control nor a strong-coupling (gap) proof is available.
- Strong endpoint (gap proved at fixed coupling, on stated families): 0.438 a week ago, 0.492 now (123/250, rows 2016/2017, Lean certificates replayed).
- Weak endpoint: only an existential y_F > 2^2800; unchanged.
- Lemmas proved inside the band: none, this week or before.

Assets on file (read the sources, not this summary, before relying on any of them): the release's SU(2) existence with the OS axioms (replay row 1455); three kernel-checked consumers that turn one finite-volume estimate into the SU(2) gap and a unique vacuum (ExpClusters, rows 1679/1681/1691; Theorem CUB on the cubic defect, ym4d-term/GapChain/CubicSeed.lean, rows 1930/1932; (PUR-io), lean/gapchain/GapChain/Offset.lean); OpenAI's public all-group existence at component level with no gap (row 2062, library/gap-e2-read-luna.md); the band ledger library/gap-band-ledger-opus.md.

What the lane did this week (FINISH.md rows 1984-2083; grep it; RESULT text is in each row): a combined proof skeleton from five models, checked and frozen with binding corrections (library/gap-crux-skeleton-combined.md, sections 0a and 0b); engine attacks on slab stiffness monotones (rows 2060, 2064, 2067, 2071, 2077: real tools, but gains only at fixed coupling strength or from starts far above the bare coupling); a check (row 2076) showing that a stiffness monotone cannot by itself give the cubic exit because neutral wall states carry zero Casimir; Carbon's one-wall stiffness (row 2078, under check); an ultraviolet leg reduced to one pressure 'no oscillation across cutoffs' input (rows 2065, 2070, 2075, 2079); form L (rows 2066, 2069, 2073) reduced to a loop estimate; checks 2074 and 2076. Running now: an engine on the cubic defect itself (row 2080), the pressure input (row 2081), the check of row 2078 (row 2082), Carbon's one-wall round 4 (row 2083). The owner noted that the lead had reported 'the problem narrowed' for a week while the yardstick barely moved.

Resources: Codex models (gpt-6.2-astra for proofs, cheaper ones for reading), Claude models (Fable 5.2, Opus 5.5), Gemini agy models (Carbon, Neon, one session at a time); Lean 4.36.0 on a Mac mini (16 GB) for kernel replays of exact computations; a laptop. Rules: nothing recalled or numerical is load-bearing; Monte Carlo is a guide only; exact or Lean-checked computation is allowed as a proof step.

Answer, from your own judgment (you may read anything in the lane, the account and the literature):
1. Should the lane continue on this problem at its current rate, change course, scale down, or stop? Say why, with your honest estimate of whether this approach can reach the target, and what the realistic best outcome is.
2. If it continues: the single direction most likely to move a band endpoint or prove a first lemma inside the band within about 20 runs; why that direction and not the others; the first three runs, each with its deliverable and a kill criterion.
3. What the lane is doing wrong in method or process, if anything.
4. Any better use of these resources for the same goal or a nearby goal worth doing (for example a publishable intermediate result), with its value stated.

Label claims PROVED, CITED, ARGUED or GUESSED. Keep it under about 2000 words. Write the output file first and add to it as you go. End with a line starting RESULT: that gives your recommendation in one sentence.

## Q12 [done 2026-12-02T18:17Z]

- **Model:** Carbon.
- **Output:** `library/gap-cells-carbon.md`. Put any code, data or Lean under `ym4d-cells-carbon/`.

**Before you start.** Run `git fetch origin claude/ym4d-hard-route` and merge it into this branch (never rebase).

FINISH row 2092. Paths are relative to the lane folder .claude/science/physics-loops/ym4d-hard-route-20261030. Never write absolute home paths into any file; do not save raw sample arrays.

Target: the Clay Yang-Mills problem (the only goal; FINISH rule 13). The yardstick (FINISH, line under rule 13): strong endpoint 123/250 = 0.492 on the wide family (1/2 with planar periods >= 14), rows 2016/2017; weak endpoint existential; no lemma inside the band. Your strategy answer (row 2086, library/gap-next-carbon.md, section 2) proposed moving the strong endpoint into the band with exact SU(2) character-moment certificates on 3D or 4D cells instead of worst-case chord bounds. Read rows 2016/2017 (library/gap-crux-carbon3.md and its check library/gap-crux-carbon3-check-a-astra62.md), the ceilings in the band ledger library/gap-band-ledger-opus.md section 2.3 and Proposition CEIL (row 836, 0.775 for worst-case vertex blocks), and Neon's caution in library/gap-next-neon.md (a move counts only past 0.52, on a larger family, or with a larger effective-action ball).

The named inequality: a volume-uniform gap criterion (the seed of Theorem S, or the block-cover contraction of row 2016, or the effective-action exit ball of rows 1912/1916) proved for 4D SU(2) Wilson on all even tori with periods at least a stated n_0 <= 16, at a stated rational beta_1 >= 27/50 = 0.54, by a 3D or 4D cell cover that integrates internal links with exact SU(2) character or polynomial moments.
Falsifier first: an exact rational prototype (Python fractions) of your cell contraction at beta in {27/50, 14/25, 3/5, 13/20}, criteria fixed before the run; if no prototype certifies contraction at 27/50 within 4 GB and 10 minutes single-threaded, stop and report the binding term (kill rule). Otherwise prove the criterion at the largest beta the prototype supports, with every load-bearing inequality as an exact certificate in Lean (the lead replays on the Mac mini; keep files within 16 GB and a few hours of replay), and state exactly which statements the kernel checks.

Process rules: nothing recalled or numerical is load-bearing; a Monte Carlo result is a guide, never a proof step; Lean 4.36.0, Init only, never native_decide, annotate binder types, never write slash-hyphen or hyphen-slash inside a comment. Credit prior rows by number, Ethan Sussman and Levent Alpoge (with Claude and Codex), and Balaban. Create the output file first and add to it as you go. Labels PROVED, CITED, ARGUED, GUESSED. End with a line starting RESULT: that states the certified beta_1 (or the kill) and its exact scope.

## Q13 [done 2026-12-02T19:14Z]

- **Model:** Neon, max effort (xhigh).
- **Output:** `library/gap-newmech-neon.md`. Put any code, data or Lean under `ym4d-newmech-neon/`.

**Before you start.** Run `git fetch origin claude/ym4d-hard-route` and merge it into this branch (never rebase).

FINISH row 2105. Paths are relative to the lane folder .claude/science/physics-loops/ym4d-hard-route-20261030. Never write absolute home paths into any file; do not save raw sample arrays.

Target: the Clay Yang-Mills problem (the only goal; FINISH rule 13). Yardstick: strong endpoint 0.492 (rows 2016/2017), weak endpoint existential (above 2^2800), no gap lemma inside the band. One wall has now stopped four independent lines: the NEUTRAL sector (gauge-invariant excitations with no electric flux through a cut, the glueball-type states) together with the physical vacuum subtraction. See section 0b S2 of library/gap-crux-skeleton-combined.md and check 2076 (a stiffness sees only nonsinglet wall states), row 2098 (library/gap-ecut-time-astra62.md: the cut-by-cut conversion stops at the neutral return (4)), row 2102 (library/gap-ecut-multicut-astra62.md: conditional electric bounds fail across cuts), and row 2100 (library/gap-neutral-seed-astra62.md: at beta = 4/5 the certified neutral upper bound stays above the seed threshold because of the vacuum subtraction at the empty cut and returns that change occupied tiles). The checked tool from this week is the one-cut electric-component bound at beta = 4/5 (rows 2096, 2097; checks 2099, 2101: total below 31/200 by colour averaging, the exact Haar vertex projector and closed strands). Mechanisms already tried are listed in the skeleton and in rows 2060-2102; do not repeat them.

Task: find mechanisms that control the NEUTRAL sector, and test each at once. For each candidate (three to six): (a) name it and say why it reads the non-abelian four-dimensional structure (it must fail or give nothing for 4D U(1) and 5D SU(2)); (b) state ONE named inequality, at a named coupling in [1/2, 5/2], on a named finite family, that bounds neutral excited weight relative to the physical vacuum (for example a seed S(h, 2h) < 1/5041, a vacuum-subtracted return, or a neutral transfer gap) and would feed Theorem S, ExpClusters or row 2017's consumer; (c) run an exact or certified falsifier on the smallest decidable cases with criteria fixed before the run (Monte Carlo only as a labelled guide). Drop candidates that fail or that restate a known open input (say which). For the best survivor write the first proof attempt and stop at the first step you cannot prove. Kill rule: if no candidate survives its falsifier, report the numbers; do not reformulate tried mechanisms. A Codex session works the same task independently (row 2103); do not read library/gap-newmech2-astra62.md.

Process rules: nothing recalled or numerical is load-bearing; a Monte Carlo result is a guide, never a proof step; Lean 4.36.0, Init only, never native_decide, annotate binder types, never write slash-hyphen or hyphen-slash inside a comment; say exactly which statement the kernel checks. Credit prior rows by number, Ethan Sussman and Levent Alpoge (with Claude and Codex), and Balaban. Create the output file first and add to it as you go. Labels PROVED, CITED, ARGUED, GUESSED. End with a line starting RESULT:.

**Added by the lead before this item started (2026-12-02).** Read first: row 2104's survey `library/gap-neutral-lit-luna.md`, in particular Hao Shen, arXiv:2611.39042 (anisotropic replica switching with exact 2D tree integration: exponential plaquette-trace decay in d >= 4 with paired planes at arbitrary coupling and cross couplings small). A Codex row (2106) tests whether that method reaches isotropic beta = 1/2; do not read its output. Your mechanisms may build on Shen's method or go elsewhere.

## Q14 [done 2026-12-02T20:25Z]

- **Model:** Carbon, high effort.
- **Output:** `library/gap-seed1-carbon.md`. Put any code, data or Lean under `ym4d-seed1-carbon/`.

**Before you start.** Run `git fetch origin claude/ym4d-hard-route` and merge it into this branch (never rebase).

FINISH row 2110. Paths are relative to the lane folder .claude/science/physics-loops/ym4d-hard-route-20261030. Never write absolute home paths into any file; do not save raw sample arrays.

Target: the Clay Yang-Mills problem (the only goal; FINISH rule 13). Yardstick: strong endpoint 123/250 = 0.492 (rows 2016/2017), weak endpoint existential (above 2^2800), no gap lemma inside the band. A gap lemma at beta = 1 would be the first lemma inside the band.

Solve it. The named inequality: for 4D SU(2) Wilson at beta = 1, there are integers q >= 256 and even n >= 4 with cubicDefect 1 q n = q^4 log Z(n^4) - log Z((q n)^4) <= (q - 1)/81, the hypothesis of neutralPhysicalSeed_of_cubic in ym4d-term/GapChain/CubicSeed.lean (line 154). Section "What the checked consumers give" of library/gap-seed1-astra62.md (row 2108) quotes what this gives at one fixed coupling (a lattice gap m >= 3/(50 a) on large spatial cubes, a = q n); you may read that section and its falsifier result, but bring a different method.

The hard part is the neutral sector (gauge-invariant excitations with no electric flux, glueball type) together with the vacuum subtraction: section 0b S2 of library/gap-crux-skeleton-combined.md (binding, with section 0a C1-C18). These lines are ended; do not repeat them: one-wall stiffness (rows 2078/2083/2090), typical-field (2095), the time-link conversion (2098/2102), the 4/5 neutral seed (2100), the neutral mechanisms IC, FS, PC (2103), REP-SWAP, SCHUR-LOOP, DECIM-4C, SHEET-2D (2105), Shen's anisotropic replica switching (2106), your own slab cells (2092: check 2107 found the S^3 Wick coefficient must be 1/(2^d (d+1)!), not 1/(4^d (d+1)!), and the tenth moment 21/512 beats a 2^(-d) vertex price), and the marked-plaquette one-link update (2108: exact Walsh norm (115 R(2b) - 4 R(4b) - 9 R(6b))/32 exceeds 1 above b = 0.7734). SF-SHEET (2105) is under check in row 2109; do not work on it. Say in one paragraph, before you compute, what new mathematics lets your method reach an order-one coupling.

Falsifier first, criteria fixed in writing before you compute: evaluate your method's key quantity exactly or with certified bounds on the smallest torus where it is defined, at beta in {1/2, 4/5, 1}; it must hold at 1/2; state in advance what value at 1 kills it. Kill rule: if it fails at beta = 1 on the smallest torus, stop and report the binding step and the largest beta where it holds. Check every normalisation (Haar moments, Bessel ratios, character dimensions) against an exact small case before you rely on it.

Process rules: prove the named inequality or report exactly where it fails; no bridge, wrapper or reformulation output; nothing recalled or numerical is load-bearing; a Monte Carlo result is a guide, never a proof step; Lean 4.36.0, Init only, never native_decide, annotate binder types, never write slash-hyphen or hyphen-slash inside a comment; say exactly which statement the kernel checks; keep any Lean file small (each theorem must check in under 4 GB). Credit prior rows by number, Ethan Sussman and Levent Alpoge (with Claude and Codex), and Balaban. Create the output file first and add to it as you go. Labels PROVED, CITED, ARGUED, GUESSED. End with a line starting RESULT:.

## Q15 [stopped 2026-12-03T05:58Z: agy quota reached; partial output committed by the lead]

- **Model:** Carbon, high effort.
- **Output:** `library/gap-decim-carbon.md`. Put any code, data or Lean under `ym4d-decim-carbon/`.

**Before you start.** Run `git fetch origin claude/ym4d-hard-route` and merge it into this branch (never rebase).

FINISH row 2121. Paths are relative to the lane folder .claude/science/physics-loops/ym4d-hard-route-20261030. Never write absolute home paths into any file; do not save raw sample arrays.

Target: the Clay Yang-Mills problem (FINISH rule 13). Yardstick (2026-12-03): strong endpoint 7/10 for bare Wilson SU(2) on every 4D torus with all periods even and >= 6, every plaquette sign (full Kotecky-Preiss, rows 2116-2119, checked by Claude Opus); weak endpoint existential; no gap lemma inside the band.

This is a REPAIR round (FINISH rule 13 (g)) of row 2120 (library/gap-seed1c-astra62.md, kind K3). Read first: library/gap-sfsheet-repair-astra62.md and library/gap-walks-push-astra62.md (the method), library/gap-sfsheet-repair-check-opus.md and library/gap-walks-push-check-opus.md (their checks), and row 2120. The checked tool: select the pair of link colours (Neon's 4-colouring) containing a root link; conditional on the other pair, every plaquette joins two selected links, and the exact Haar integral over the selected links becomes closed non-backtracking walks on a 6-regular graph G with weight 4 (beta/4)^|l| (centre parity at the unselected links removes most short walks). Row 2120 proved that any single-step version stops below beta_* = 0.8222 (5 I_2 = I_1): the integrated walk traces grow as 5^m.

Solve it. Named inequality: at beta = 1, the cubic seed hypothesis cubicDefect 1 q n <= (q - 1)/81 for some q >= 256 and even n >= 4 (ym4d-term/GapChain/CubicSeed.lean line 154), or full Kotecky-Preiss at beta = 1 on a stated torus family (check 2119 item 6 shows how full KP gives the seed at a fixed coupling). The repair to attempt: use the exact two-colour integration as a DECIMATION. Compute exactly what it leaves on the complementary pair of colours (an effective weight on those links), bound that effective interaction, and show that the remaining model is in a regime where the walk method, or another proved criterion, applies at beta = 1 (repeat the step if needed). Say in one paragraph, before computing, why the effective model is better than the original.

Falsifier first, criteria fixed in writing before you compute: compute the effective interaction exactly on the smallest torus where it is defined (or its leading terms with certified tail bounds) at beta in {7/10, 4/5, 1}; the scheme must pass at 7/10; state in advance what value at 1 kills it. Kill rule: if it fails at 1, stop, report the binding step, the largest beta where it holds, and the kill kind (K1-K4).

Process rules: before relying on any normalisation (Haar moments, Bessel ratios, character dimensions, pairing counts) check it against an exact known value (for example the second moment of one coordinate on S^3 is 1/4, the tenth 21/512, and one fundamental cube gives 4 r_1^6); a check that two of your own programs agree is not a check that either is right; nothing recalled or numerical is load-bearing; a Monte Carlo result is a guide, never a proof step; Lean 4.36.0, Init only, never native_decide, annotate binder types, never write slash-hyphen or hyphen-slash inside a comment, never start a line with a minus sign as a continuation, include #print axioms for every theorem; keep each theorem under 4 GB; say exactly which statement the kernel checks. Credit prior rows by number, Codex (rows 2116, 2118, 2120), Neon (row 2105), Ethan Sussman and Levent Alpoge (with Claude and Codex), and Balaban. Create the output file first and add to it as you go. Labels PROVED, CITED, ARGUED, GUESSED. End with a line starting RESULT:.
