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

## Q2 [open]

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
- Proved obstructions to avoid:
  - Schatten-norm bounds, row 2009 (4).
  - Pointwise local score approximations that ignore winding loops, row 2009 (13).
  - A common pointwise curvature (Gamma_2) bound on invariant tests, row 2014 (8)-(12).
  - Kotecky-Preiss with separate six-cycle activities, row 2014 (13)-(16).
  - The frame-space hypotheses of rows 1992-2006, which fail by beta 1.19-1.35.
- Numerical guides (no proof weight) are rows 2008, 2010 and 2012. On adaptively searched ends, (2 abar_G)^2 is about 1e-4 at 51/50 and falls with the volume. It is at most 0.25 at 2.0 and about 0.55 at 2.3 on the 4^3 torus. The worst ends carry winding holonomies, and the worst test is the winding-loop sum.
- Row 2015 (`library/gap-gbntool-astra62.md`, if it exists) is designing a certified finite-volume tool for (a) in parallel. Take a different route, or finish theirs.

Solve it. Close it completely. Everything we have tried is in this folder: `FINISH.md`, `library/` and `lean/`.

Create the output file first and write your work into it as you go. Say which steps are fully proved and which are not, and cite sources exactly. Any computation used in a proof must be exact (rational or interval arithmetic), recorded so that it can be rerun, and Lean-checked where it is a proof step. We check Lean with Lean 4.36.0, using `import Init` or this repository's `lean/` only, and never `native_decide`. Do not call a file Lean-checked until we have run it. Monte Carlo is a guide only. Finish with a summary of what you achieved and what is still open, and a last line starting `RESULT:`.
