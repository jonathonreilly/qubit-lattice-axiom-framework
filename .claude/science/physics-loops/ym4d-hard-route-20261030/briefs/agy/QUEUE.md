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

## Q3 [open]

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

## Q4 [open]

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
