# Lean receipt: carbon/SquareBlockStrongEdge.lean (row 1845)

Run by the lead on the Mac mini, 2026-11-29T14:07:15Z (date -u), Lean 4.36.0 (the lane toolchain), file unchanged from Carbon's output plus one appended line `#print axioms Carbon.SquareBlockStrongEdge.square_block_404_passes`.

- First run with `lean -j1 -M 4000`: FAILED, "(kernel) excessive memory consumption detected" (peak footprint 3.86 GB).
- Second run with `lean -j1 -M 6000` (the lane's 6 GB footprint cap; 67% memory free at start): rc = 0, peak footprint 5.29 GB.
- Output: `'Carbon.SquareBlockStrongEdge.square_block_404_passes' depends on axioms: [propext, Classical.choice, Quot.sound]`.
- Tactic: `decide +kernel` (kernel reduction; no `native_decide`, no `sorry`, no `ofReduceBool`).

What this checks: the 28-link block Q_{2x2} and its 124 event links, admissibility of every certificate tree, and the integer inequality totalWeightedResponse < 28 * 1000 * scaleS at beta = 101/250. What it does not check: the hand analysis of Step 5 that turns this integer inequality into the contraction alpha(Q_{2x2}; beta) < 1 and into clustering, the Langevin gap and the seed. That analysis needs its own check.
