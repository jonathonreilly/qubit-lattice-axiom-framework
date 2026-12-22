# Yang–Mills mass gap: working record, 22 December 2026

**The mass gap is not proved here.** This is the state of an open attempt at the
Yang–Mills existence and mass gap problem as [Jaffe and Witten](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)
state it. It holds what is proved, what is open and what failed. No axiom of
this repository enters, and nothing here has an audit status.

The proofs and checks were written by AI models under a human owner. Almost all of
them are written mathematics that one other model has checked. No outside
mathematician has reviewed them.

## The open step

Take SU(2) lattice gauge theory with the Wilson action on a periodic box of side
*D*. Let *Z* be its partition function without twist, and let

```math
\Phi_2(D;\beta) = 16 \log Z(D^4) - \log Z((2D)^4).
```

Everything in the scalar route comes down to one statement, called the **seed**:
at one fixed physical box size, Φ₂ is at most 1/100 for infinitely many lattice
spacings along the continuum trajectory. Nobody here has proved it, and nobody
has refuted it.

## What is established

| Result | How it is verified | Where |
|---|---|---|
| **The seed gives a gap.** Doubling the box squares the defect, up to a constant: if Φ₂(D) ≤ 1/100, then Φ₂(2D) ≤ 70 Φ₂(D)². So the seed gives a positive gap and a unique vacuum for the fixed-observable SU(2) limit | Lean 4.33.1 kernel, standard axioms only. A second model rebuilt it and compared the statements with the prose. It builds inside the Sussman–Alpöge Lean release. That release is an input, not verified here | [note](library/cmteu-kernel-seed.md), [check](library/cmteu-kernel-seed-check.md), [Lean](ym4d-cmteu-kernel-seed/GapChain/SeedStatement.lean), [source of the reduction](library/cmte-pressure-opus.md) |
| **Strong coupling.** The cluster expansion converges for the bare Wilson SU(2) measure at every real coupling with \|β\| ≤ 0.816009490, on every four-dimensional torus with even periods of at least 26 | Written proof checked line by line by a second model. The arithmetic is in the Lean 4.36.0 kernel. The lattice geometry and the convergence argument are written steps, not Lean | [last step](library/gap-walk85c-repair-astra62.md), [check](library/gap-walk85c-repair-check-opus.md), [replay](ym4d-walk85c-repair/replay.py) |
| **Strong coupling, effective actions.** The same kind of bound for a class of effective actions, with very small tolerances | Written proof with one check; arithmetic in Lean | [note](library/gap-effkp-astra62.md), [check](library/gap-effkp-check-opus.md) |

These are lattice statements at strong coupling, or an implication. The continuum
limit needs weak coupling. On that side there is no explicit bound: the stated
floor conditions of the renormalization step in the Sussman–Alpöge release need
an inverse coupling above 2²⁸⁰⁰ ([note](library/lean-step-side-read-opus.md),
[check](library/lean-step-side-read-check-astra62.md)). **No bound of this
kind, and no seed estimate, is proved here at any coupling between the two
sides**, and the strong end has not moved since
5 December 2026.

## What was tried in December

Each plan named an estimate that would give the gap, then one run tried to prove it.
Each result had one check by a model that did not write it. "Open" means neither
proved nor refuted.

| Plan | Target | Where it stopped |
|---|---|---|
| [2498](library/next-plan-astra63.md) | A: how often the box pressure is large. B: escape from finite positive pressure ranges | [A](library/plan-A-astra63-check.md) and [B](library/plan-B-astra63-check.md) open |
| 2498 | F: loss of a signal read at fixed noise strength | [Open](library/plan-F-reopened-astra63-check.md); the [one repair](library/plan-repair-F-fable-check.md) failed |
| 2498 | S: comparison of finite-order definitions | [Proved at every finite order](library/plan-S-astra63-check.md). It is not an estimate on the gap |
| [2514](library/next-plan-2514-astra63.md) | R, T: stress correlations at rest | [R](library/plan-2514-R-astra63-check.md) and [T](library/plan-2514-T-astra63-check.md) open; the [repair of T](library/plan-2514-repair-T-fable-check.md) failed. The companion finite-order statement [S⁺](library/plan-2514-S-plus-astra63-check.md) holds |
| [2524](library/next-plan-2524-astra63.md) | I, D: a hole in the spectrum of the curl of momentum density | [I](library/plan-2524-I-astra63-check.md) and [D](library/plan-2524-D-astra63-check.md) open. The finite-order statement [U](library/plan-2524-U-astra63-check.md) holds relative to its base |
| [2533](library/next-plan-2533-astra63.md) | J, H, M: sign at short times, hole and entry | [J](library/plan-2533-J-astra63-check.md) holds conditionally, at short times only; [H](library/plan-2533-H-astra63-check.md) and [M](library/plan-2533-M-astra63-check.md) open |
| [2545](library/next-plan-2545-astra63.md) | V, K, S: spatial cost of a prepared fluctuation | [V](library/plan-2545-V-astra63-check.md), [K](library/plan-2545-K-astra63-check.md) and [S](library/plan-2545-S-astra63-check.md) open |
| [2553](library/next-plan-2553-astra63.md) | A: overlap summed over scales | [Open](library/plan-2553-A-astra63-check.md); the unpaid scales remain |
| [2558](library/next-plan-2558-astra63.md) | I, J: response of one link and its multiplicity | [I](library/plan-2558-I-astra63-check.md) and [J](library/plan-2558-J-astra63-check.md) open |
| [2564](library/next-plan-2564-astra63.md) | S: work on overlapping time intervals | [Open](library/plan-2564-S-astra63-check.md); the proved upper bound diverges as the mesh goes to zero. A proposed counterexample from small instantons [does not refute it](library/plan-2564-section-I-astra63-check.md) |

A plan whose estimates are equivalent to the gap, or that only restates it, does not
count as progress here. The checks of the last plans point to a common weakness: the
estimates that were proved do not use what separates a massive phase from a
massless one.

## Where to start

1. [The target](library/cmtev-contract-r8.md), section 0: what a full solution must contain.
   Two models checked it ([first](library/cmtev-contract-r8-check-astra.md), [second](library/cmtev-contract-r8-check-grok.md)).
2. [The skeleton](library/cmtev-skeleton-r1.md): every statement the route needs, with its state.
   Its own section 0 is replaced by the target above. The corrections of its last [recheck](library/cmtev-skeleton-recheck.md) are applied.
3. [The obstruction inventory](library/gap-obstruction-inventory.md) and the
   [test registry](library/test-registry.md): what rules out which method, and how far each test reaches.
4. The table above, for the current attack.

## How to read these files

- **Read each note with its check.** Some corrections stand only in the check file.
  Words such as "proved", "holds" and "checked" are the authors' own at the time of writing.
- **Arguments that a checker adds are not checked.** The check files mark them.
- **Many results are conditional.** Those that name the "November statements" assume
  theorems of a public Yang–Mills Lean release that were not verified here.
- **Some files open with an "expert prompt" named after a mathematician.** A model
  wrote it as a style guide. That person did not write, see or endorse it.
- **Older notes can carry corrected statements.** The strong-coupling chain runs in this order:
  [forest](library/gap-forest-astra62.md) ([check](library/gap-forest-check-opus.md)),
  [inner](library/gap-inner-astra62.md) ([check](library/gap-inner-check-opus.md)),
  [0.8088](library/gap-e85-repair-astra62.md) ([check](library/gap-e85-check-opus.md)),
  [0.8128](library/gap-walk85b-repair-astra62.md) ([check](library/gap-walk85b-repair-check-opus.md)),
  [0.8160](library/gap-walk85c-repair-astra62.md) ([check](library/gap-walk85c-repair-check-opus.md)).

## Verification still owed

- The written parts of the strong-coupling proof are not in Lean.
- The plan results have one written check each. Their Lean files cover finite algebra
  only; most are in the full record, not in this folder.
- The Lean files and scripts here are copies. They were not run again for this snapshot.
- The seed files need the Sussman–Alpöge release and the rest of the `GapChain` library to build.

## The full record

This folder holds 172 files, byte for byte as they stand in the working branch
[`claude/ym4d-hard-route`](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/tree/claude/ym4d-hard-route/.claude/science/physics-loops/ym4d-hard-route-20261030)
at `9b0d9e4986` ([draft pull request](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10132)).
[SHA256SUMS.txt](SHA256SUMS.txt) lists their hashes. This README is a guide and not part of that copy.
"Row" numbers point to the log `FINISH.md` in that branch, which has an entry for
every run, including those not copied here. Paths such as `library/…` and
`ym4d-…/` resolve there when a file is not in this folder.

Not included: work still running or not yet checked on 22 December 2026 (plan 2569 and later).
The [November snapshot](../README.md) next to this folder is the earlier record.

## Credits

The ultraviolet side rests on Tadeusz Bałaban's renormalization group. The seed
result is built on the Lean release and account of Ethan Sussman and Levent
Alpöge, who credit Claude and Codex as authors of their text. The files cite the
other papers they use. Authors and checkers are Claude Opus 5.5 and 5.6, Claude
Fable 5.2, GPT-6.2 and 6.3 Astra, and Grok 4.7; file names or first lines say
which. The Lean and Python files belong to the notes that name their folders.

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
