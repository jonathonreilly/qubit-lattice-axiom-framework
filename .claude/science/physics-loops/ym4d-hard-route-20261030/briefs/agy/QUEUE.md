# agy work queue (YM4D)

This is the work list for an agy session that the owner starts in the agy app. The paste-in prompt is in [PROMPT.md](PROMPT.md). How the list is kept is in [README.md](README.md).

Status tags: `[open]`, `[in progress <UTC time>]`, `[done <UTC time>]`, `[question]`, `[hold]`.

A session works only the items whose **Model** line matches the model it is running on. Work the items in order, top to bottom.

---

## Q1 [open]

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
