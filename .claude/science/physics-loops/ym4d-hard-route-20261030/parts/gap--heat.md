# A vacuum measurement and the cost of waiting

OpenAI Codex, attempt on astra/mass-gap-mini, base ffcbeae54.
Started 2026-12-29 UTC. No user deadline. This file is the working log.
Research only. No endpoint or audit change.

## State of attack

The target is clause (G) in the same phase as (E), (F) and (S) of
[library/cmtev-contract-r8.md](../library/cmtev-contract-r8.md), for every group there.
An SU(2) stress estimate alone would leave the other groups and the identification clauses open.

- 12:24 UTC. The single local origin branch matched HEAD. The sparse clone lacks main,
  ai/execution and the lab scripts. Methodology read from a local copy checked against
  the blobs at the base. The Lean wrapper serializes jobs on 4.33.1. No PR or external post.
- 12:25. The old fixed observable route assumes MNeutralAll in lean/gapchain.
  [The account map](../library/port-map.md) F1 and the outline index at 31871–31882
  separate this gap from reconstruction. I found no licensed gap input there.
  Rows 2733 and 2734 already treat the 13/7 threshold on paper. A late sign still
  needs a dynamical argument. I will leave those shared assignments in place.
- 12:27. Moves the estimate in [2576 §8](../library/plan-2569-P-astra63.md).
  The earlier maximum M and the positive measurement y enter through A = 1 + log(M/y).
  Aim for log(T/t) of order the cube root of A in (8.1), uniformly in row length.
  The previous bound uses the square root. First try a disk of complex translations
  reaching a sphere of radius s at heat height s. Test the local inverse on the sphere.
  A mean energy bound of order d/s should then allow radius s/√(1+d), with d the
  previous drop in log norm. The earlier argument needs s/(1+d).
  Check first that a constant nonzero normalized Maxwell signal survives and that
  the new bound cannot erase a single abrupt drop or use a changing vacuum.
  If the sphere costs an extra power in the continuation, redo the disk and retain
  the actual exponent. Next try to remove the delay and seek the small reading itself.

## Obligations

- gap: small infrared reading for one fixed physical Yang–Mills phase → gap criterion.
- unchecked: the translated disk and the energy estimate together → control of excited states.
- unchecked by another provider: formal descent with explicit inputs → quantitative delay.
- unchecked: release realization, local inverse and row comparison from 2576 §§1–6,
  and the lower bound in the gapless case from row 2569 → physical interpretation.

No fitted values, new physical axioms, TOE primitives or supersymmetric identities used.
I searched the local library, FINISH, open lists and the two long transfer files for
earlier heights, analytic disks, delay, shallow dips and local detectors.
The spatial step draws on [VT Lemma 2](../library/opus56-free-e.md)
and [CCLIII.1](../ym4d-method-transfer-astra63/transfer.md).
No claim of an exhaustive search. No cross-provider check of this attempt yet.

## 12:34 UTC · The sphere and the disk

The Maxwell control admits a constant normalized y. The dyadic estimate
charges an isolated jump to a geometric sum and does not require a bound on
consecutive ratios. [The proof](../library/heat-delay.md) gives (1) on paper.
The spatial step costs u² times the mean energy in heat units. This permits
u of order the inverse square root of the last drop. The six maps preserve
a lower bound on the imaginary height outside the measured arc.

- unchecked: inverse, local sphere estimate and translated disk → SphereDisk.
- unchecked by another provider, kernel checked: SphereDisk with decreasing
  nonnegative z and B ≥ 1 → the explicit cubic cost and delay.
  The separate cube-root calculation in the note checks the rate on paper.
- gap: show a dip exceeding the new allowance, or control the high-energy cost
  without a waiting factor, in the same physical phase.

Lean 4.33.1 (819816b2e0a3), installed Mathlib fixture. Run
`lean lean/heat/HeatDelay.lean` here. After correcting noncomputable
declarations and rewrites the compiler exited zero. Full local diagnostics
are in `/tmp/ym4d-heat-2576-logs/heat{1,2,3}.txt`. The first two failed.
The final output follows.

```text
'HeatDelay.optimize' depends on axioms: [propext, Classical.choice, Quot.sound]
'HeatDelay.large_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'HeatDelay.cost' depends on axioms: [propext, Classical.choice, Quot.sound]
'HeatDelay.delay' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Next I will try to control the measurement at a single physical spacing.
The earlier charge argument (transfer (1796)) uses a compactly supported
time filter. Its high-frequency cost needs a separate test.
