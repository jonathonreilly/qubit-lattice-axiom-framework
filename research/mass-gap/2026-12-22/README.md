# Yang–Mills mass gap: working record, 22 December 2026

**The mass gap is not proved here.** This folder is the state of an open attempt at the
Yang–Mills existence and mass gap problem that [Jaffe and Witten](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)
pose for every compact simple gauge group. No axiom of this repository enters.
Nothing here has an audit status or any other standing in this repository.

AI models wrote the notes and the reviews, under a human owner. No review by an
outside mathematician is recorded. Words such as "proved", "holds" and "checked" in
the copied files are their authors' words at the time. A review or a Lean run
covers what its own report says and no more. **Read each note with the
[scope notes](SCOPE_NOTES.md) and any available reviews.** The scope notes list the limits of the main
results and the statements that a later review withdrew.

## The open step

Take SU(2) lattice gauge theory on a periodic box of side *D* ≥ 3, with product Haar
probability on the links and one factor exp[−β(1 − Re tr *U*ₚ/2)] for each plaquette.
Let *Z* be its partition function, without twist, and let

```math
\Phi_2(D;\beta) = 16 \log Z(D^4) - \log Z((2D)^4).
```

One sufficient route to a gap comes down to one estimate, called the **seed**. Along the
coupling trajectory of the Sussman–Alpöge construction, with the box side a fixed multiple
of its blocking length, Φ₂ has to be at most 1/100 for infinitely many cutoffs. The record
holds no proof and no refutation of it. The seed is not shown to be necessary.

## Reported results

| Result | Recorded evidence | Where |
|---|---|---|
| **The seed gives a gap, on a sufficient route.** At one coupling β > 0, Φ₂(D) ≤ 1/100 implies Φ₂(2D) ≤ 70 Φ₂(D)². Given the Sussman–Alpöge inputs, the seed then produces some witnesses, on a selected subsequence, with a gap and a unique vacuum in the space of their action-density observable. It says nothing about every limit, or about all fields | A Lean 4.33.1 kernel run with standard axioms for the cited theorems, and a second model's rebuild and comparison of the statements. It builds on the Sussman–Alpöge release, which was not verified here | [note](library/cmteu-kernel-seed.md), [review](library/cmteu-kernel-seed-check.md), [definitions](ym4d-cmteu-kernel-seed/GapChain/SeedStatement.lean), theorems in [SeedContraction](ym4d-cmteu-kernel-seed/GapChain/SeedContraction.lean) and [SeedConsumer](ym4d-cmteu-kernel-seed/GapChain/SeedConsumer.lean), [source of the reduction](library/cmte-pressure-opus.md) |
| **Strong coupling.** The connected logarithm of the forest-gauge gas of the bare Wilson measure converges absolutely for real \|β\| ≤ 0.816009490, on four-dimensional tori with all periods even and at least 26 | A chain of written proofs. Each review covers the new steps and takes earlier ones as inputs. Specified tables and price inequalities ran in the Lean 4.36.0 kernel. The geometry, the count conversions and the convergence argument are written steps | [last step](library/gap-walk85c-repair-astra62.md), [review](library/gap-walk85c-repair-check-opus.md), [replay](ym4d-walk85c-repair/replay.py) |
| **The seed bound at strong coupling.** Given the walk inputs of rows 2165, 2186 and 2194, \|Φ₂\| < 1/1000 for each fixed bare coupling 0 ≤ β ≤ 0.8165 and every even *D* ≥ 10⁹ | Reported on 18 December with one written review. Not copied here: see [rows 2495 and 2496 of the log](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/9b0d9e49863e95236a8e7fd1b0413b89adc4d650/.claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md#L2603-L2604) | log |
| **Strong coupling, effective actions.** The connected logarithm also converges absolutely for the effective actions specified in section 2 of the scope notes. No blocked action is shown to be in the class | A written proof with one review; specified arithmetic in Lean | [note](library/gap-effkp-astra62.md), [review](library/gap-effkp-check-opus.md) |

None of these reaches the continuum limit, which needs β to grow without bound. For the
renormalization step of the Sussman–Alpöge release, the notes find an explicit
*necessary* floor: the inverse square coupling of the selected witnesses is above 2²⁸⁰⁰
([note](library/lean-step-side-read-opus.md), [review](library/lean-step-side-read-check-astra62.md)).
They give no explicit sufficient threshold. For the seed, no estimate here connects the two
sides. Row 2495 reports bounds up to β = 19/20, but only for the electric sector and
Wilson loops.

## What was tried in December

Several runs tested parts of conditional routes for SU(2). They assume stated parts of
OpenAI's Yang–Mills release of 4 November 2026, and sometimes more. They do not identify
that construction with the seed trajectory above. The estimates obtained still leave the
required uniform physical bounds open. "Open" means that the run gave neither a proof nor a
refutation. [SCOPE_NOTES.md](SCOPE_NOTES.md) summarizes the targets and points to their statements.

| Plan | Target, in short | Reported outcome |
|---|---|---|
| [2498](library/next-plan-astra63.md) | A: how often a scaled thermal pressure difference is large. B: one uniform deficit over all finite positive windows | [A](library/plan-A-astra63-check.md) and [B](library/plan-B-astra63-check.md) open |
| 2498 | F: loss of a signal read at fixed noise strength | [Open](library/plan-F-reopened-astra63-check.md); its [one repair](library/plan-repair-F-fable-check.md) failed |
| 2498 | S: comparison of two finite-order definitions | [Reported at each finite order](library/plan-S-astra63-check.md), with one step argued only and one part left open. No estimate on the gap |
| [2514](library/next-plan-2514-astra63.md) | R, T: two tests on stress correlations, crossed and trace | [R](library/plan-2514-R-astra63-check.md) and [T](library/plan-2514-T-astra63-check.md) open; the [repair of T](library/plan-2514-repair-T-fable-check.md) failed. [S⁺](library/plan-2514-S-plus-astra63-check.md) reports two identities at each finite order |
| [2524](library/next-plan-2524-astra63.md) | I: a gain on a projected three-point reading. D: a dip at low energy | [I](library/plan-2524-I-astra63-check.md) and [D](library/plan-2524-D-astra63-check.md) open. [U](library/plan-2524-U-astra63-check.md) reports a zero at finite order, relative to inputs that were not replayed |
| [2533](library/next-plan-2533-astra63.md) | J: a sign at short times. H: summed angular losses. M: a positive rise within a bounded number of time doublings per window | [J](library/plan-2533-J-astra63-check.md) reported under stated assumptions, for sufficiently short times only; [H](library/plan-2533-H-astra63-check.md) and [M](library/plan-2533-M-astra63-check.md) open |
| [2545](library/next-plan-2545-astra63.md) | V, K, S: occupation, cost and retention of a prepared fluctuation | [V](library/plan-2545-V-astra63-check.md), [K](library/plan-2545-K-astra63-check.md) and [S](library/plan-2545-S-astra63-check.md) open |
| [2553](library/next-plan-2553-astra63.md) | A: bounded signed cost on a positive fraction of radii | [Open](library/plan-2553-A-astra63-check.md); its partner B was not sent |
| [2558](library/next-plan-2558-astra63.md) | I, J: response of one link and its multiplicity, on the same windows | [I](library/plan-2558-I-astra63-check.md) and [J](library/plan-2558-J-astra63-check.md) open |
| [2564](library/next-plan-2564-astra63.md) | S: a comparison of work on overlapping time intervals | [Open](library/plan-2564-S-astra63-check.md); one upper estimate diverges as the mesh goes to zero. A proposed counterexample from small instantons [does not refute it](library/plan-2564-section-I-astra63-check.md) |

Each run listed has a paired written report by a model that did not write it. The depth of
these reports varies, and some leave entries without a verdict.

## Where to start

1. [The target](library/cmtev-contract-r8.md), section 0: the project's reading of the problem, with
   its own added proof rules. Two models reviewed it as a completion test
   ([first](library/cmtev-contract-r8-check-astra.md), [second](library/cmtev-contract-r8-check-grok.md)).
2. [The skeleton](library/cmtev-skeleton-r1.md): a route map of 9 December. The target above replaces its section 0.
   Read it with its last [recheck](library/cmtev-skeleton-recheck.md).
3. [The obstruction inventory](library/gap-obstruction-inventory.md) (1 December) and the
   [test registry](library/test-registry.md): partial lists of leads. They hold uncertain, narrowed and
   unreviewed entries. A stopped run or a failed search does not exclude a method.
4. The table above, for the later work.

## The strong-coupling chain

[Forest](library/gap-forest-astra62.md) ([review](library/gap-forest-check-opus.md)),
[inner](library/gap-inner-astra62.md) ([review](library/gap-inner-check-opus.md)),
[0.800053](library/gap-walk45-lean-astra62.md) ([review](library/gap-walk45-lean-check-opus.md)),
[0.808825](library/gap-e85-repair-astra62.md) ([review](library/gap-e85-check-opus.md)),
[0.812812](library/gap-walk85b-repair-astra62.md) ([review](library/gap-walk85b-repair-check-opus.md)),
[0.816009](library/gap-walk85c-repair-astra62.md) ([review](library/gap-walk85c-repair-check-opus.md)).
This is a selection. Some of these reviews skip cases and say so.

## Verification still owed

- The written parts of the strong-coupling proof are not in Lean.
- The December plan results have no separate Lean files here. Their reports describe finite
  checks, including bookkeeping and examples.
- The Lean files and scripts are copies. They were not run again for this snapshot, and no
  proof was reviewed again.
- The seed files need the Sussman–Alpöge release and the rest of the `GapChain` library to build.
- [SCOPE_NOTES.md](SCOPE_NOTES.md) ends with the statements to check before other work builds on them.

## The full record

This folder holds 172 files, byte for byte as they stand in the
[working branch at `9b0d9e4986`](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/tree/9b0d9e49863e95236a8e7fd1b0413b89adc4d650/.claude/science/physics-loops/ym4d-hard-route-20261030)
([live branch](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/tree/claude/ym4d-hard-route/.claude/science/physics-loops/ym4d-hard-route-20261030),
[draft pull request](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10132)).
[SHA256SUMS.txt](SHA256SUMS.txt) lists their hashes. This README, SCOPE_NOTES.md and `.gitattributes`
are not part of that copy. "Row" numbers point to the log `FINISH.md` there, which indexes
the work by row, sometimes under a later file name. Old relative links, scratch files and
local downloads named in the notes need not resolve, here or there.

Left out: plan 2569 and later, which had no completed review at that commit.
The [November snapshot](../README.md) is the earlier record.

## Sources and credits

- The renormalization group on which the ultraviolet side rests is Tadeusz Bałaban's.
- The seed result builds on the Lean release and account of Ethan Sussman and Levent Alpöge
  (release `3932084a9b82`), who credit Claude and Codex as authors of their text.
- The later routes use OpenAI's Yang–Mills releases of October and 4 November 2026.
- Some references in the notes are recollections or leads. Treat a value without a source as an
  assumption.
- Authors and reviewers include Claude Opus 5.5 and 5.6, Claude Fable 5.2, GPT-6, GPT-6.2 and 6.3
  Astra, and Grok 4.7. Consult the author and review rows in `FINISH.md` where recorded.
- Some files open with an "expert prompt" named after a mathematician. A model wrote it. No
  authorship or endorsement by the people named is implied.

## Plan files

- [next-plan-2514-astra63](library/next-plan-2514-astra63.md)
- [next-plan-2514-astra63-check](library/next-plan-2514-astra63-check.md)
- [next-plan-2524-astra63](library/next-plan-2524-astra63.md)
- [next-plan-2524-astra63-check](library/next-plan-2524-astra63-check.md)
- [next-plan-2533-astra63](library/next-plan-2533-astra63.md)
- [next-plan-2533-astra63-check](library/next-plan-2533-astra63-check.md)
- [next-plan-2545-astra63](library/next-plan-2545-astra63.md)
- [next-plan-2545-astra63-check](library/next-plan-2545-astra63-check.md)
- [next-plan-2553-astra63](library/next-plan-2553-astra63.md)
- [next-plan-2553-astra63-check](library/next-plan-2553-astra63-check.md)
- [next-plan-2558-astra63](library/next-plan-2558-astra63.md)
- [next-plan-2558-astra63-check](library/next-plan-2558-astra63-check.md)
- [next-plan-2564-astra63](library/next-plan-2564-astra63.md)
- [next-plan-2564-astra63-check](library/next-plan-2564-astra63-check.md)
- [next-plan-astra63](library/next-plan-astra63.md)
- [next-plan-astra63-check](library/next-plan-astra63-check.md)
- [plan-2514-R-astra63](library/plan-2514-R-astra63.md)
- [plan-2514-R-astra63-check](library/plan-2514-R-astra63-check.md)
- [plan-2514-S-plus-astra63](library/plan-2514-S-plus-astra63.md)
- [plan-2514-S-plus-astra63-check](library/plan-2514-S-plus-astra63-check.md)
- [plan-2514-T-astra63](library/plan-2514-T-astra63.md)
- [plan-2514-T-astra63-check](library/plan-2514-T-astra63-check.md)
- [plan-2514-repair-T-fable](library/plan-2514-repair-T-fable.md)
- [plan-2514-repair-T-fable-check](library/plan-2514-repair-T-fable-check.md)
- [plan-2524-D-astra63](library/plan-2524-D-astra63.md)
- [plan-2524-D-astra63-check](library/plan-2524-D-astra63-check.md)
- [plan-2524-I-astra63](library/plan-2524-I-astra63.md)
- [plan-2524-I-astra63-check](library/plan-2524-I-astra63-check.md)
- [plan-2524-U-astra63](library/plan-2524-U-astra63.md)
- [plan-2524-U-astra63-check](library/plan-2524-U-astra63-check.md)
- [plan-2533-H-astra63](library/plan-2533-H-astra63.md)
- [plan-2533-H-astra63-check](library/plan-2533-H-astra63-check.md)
- [plan-2533-J-astra63](library/plan-2533-J-astra63.md)
- [plan-2533-J-astra63-check](library/plan-2533-J-astra63-check.md)
- [plan-2533-M-astra63](library/plan-2533-M-astra63.md)
- [plan-2533-M-astra63-check](library/plan-2533-M-astra63-check.md)
- [plan-2545-K-astra63](library/plan-2545-K-astra63.md)
- [plan-2545-K-astra63-check](library/plan-2545-K-astra63-check.md)
- [plan-2545-S-astra63](library/plan-2545-S-astra63.md)
- [plan-2545-S-astra63-check](library/plan-2545-S-astra63-check.md)
- [plan-2545-V-astra63](library/plan-2545-V-astra63.md)
- [plan-2545-V-astra63-check](library/plan-2545-V-astra63-check.md)
- [plan-2553-A-astra63](library/plan-2553-A-astra63.md)
- [plan-2553-A-astra63-check](library/plan-2553-A-astra63-check.md)
- [plan-2553-U1-check](library/plan-2553-U1-check.md)
- [plan-2558-I-astra63](library/plan-2558-I-astra63.md)
- [plan-2558-I-astra63-check](library/plan-2558-I-astra63-check.md)
- [plan-2558-J-astra63](library/plan-2558-J-astra63.md)
- [plan-2558-J-astra63-check](library/plan-2558-J-astra63-check.md)
- [plan-2564-S-astra63](library/plan-2564-S-astra63.md)
- [plan-2564-S-astra63-check](library/plan-2564-S-astra63-check.md)
- [plan-2564-section-I-astra63-check](library/plan-2564-section-I-astra63-check.md)
- [plan-A-astra63](library/plan-A-astra63.md)
- [plan-A-astra63-check](library/plan-A-astra63-check.md)
- [plan-B-astra63](library/plan-B-astra63.md)
- [plan-B-astra63-check](library/plan-B-astra63-check.md)
- [plan-F-astra63](library/plan-F-astra63.md)
- [plan-F-astra63-check](library/plan-F-astra63-check.md)
- [plan-F-reopened-astra63](library/plan-F-reopened-astra63.md)
- [plan-F-reopened-astra63-check](library/plan-F-reopened-astra63-check.md)
- [plan-S-astra63](library/plan-S-astra63.md)
- [plan-S-astra63-check](library/plan-S-astra63-check.md)
- [plan-repair-F-fable](library/plan-repair-F-fable.md)
- [plan-repair-F-fable-check](library/plan-repair-F-fable-check.md)
