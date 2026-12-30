# Spatial tests for the scalar SU(2) limit

Research status is unchecked pending independent review. The positive
mass problem is open. See the [work log](../../parts/gap--paired-array.md)
and [target](../../library/cmtev-contract-r8.md#01-done-the-clay-contract).
This uses the same calibrated sequences, canonical phase space and
[imported construction](../gapchain/RECEIPT-final.md) as [SpatialRank](../SpatialRank/README.md).

## Two copies with a common starting age

[Paired.su2](Wilson.lean) gives a consequence of any strict inequality
`0 < r < q`. Here q is the [best squared one-step contraction](../Phase/Optimum.lean)
among the scalar components. A component with a positive gap exists
exactly when q < 1.

Write d(k) for the squared norm of T(k)(1−T(2))[X]. The defect at
factor r is d(k+1) − r d(k). A Wilson reading applies the same
operation to the second difference of the four raw time samples.
Ages index half the separation between a test and its reflection.

* [Square](Square.lean) chooses a probe X with positive defect in
  every component at age zero, using Phase.below in the final assembly.
  Apply 1−T(2) to the probe. At infinite separation the reflected
  product energy is d². The second difference of d² has a positive
  defect at factor r² at a common age k. This additional time
  difference is needed for the product test.
* [Rows](Rows.lean) and [Products](Products.lean) control the complex
  matrix for all translates on any finite subset of the three-dimensional
  grid. The off-diagonal modulus after taking the product limit costs
  at most a constant times distance to the power −4. This is summable.
  The row estimate controls every Euclidean unit coefficient vector.
* [Window](Window.lean) returns to a finite separation with a strict
  margin at the four ages k through k+3. The scaled defect is
  nondecreasing, which propagates the margin to every later age.
* [Wilson](Wilson.lean) integrates over components and passes to the
  calibrated tori at each fixed later age. The error is uniform over
  the entire coefficient sphere, including vectors chosen after the
  cutoff.

In `Arrays A F (r^2)`, the probe, k, margin c > 0 and minimum mesh
precede the finite grid. For each grid, every sufficiently large
relative displacement works in every phase and on every unit
coefficient vector. The defect at k+t exceeds c (r²)^t. The Wilson
cutoff can depend on t. The displacement may depend on the grid,
so a bound at fixed spatial support per site would require more work.

## Replay

Run `python3 -B verify.py NEW_DIRECTORY` here with the lab Lean runner
and a fresh output directory. The script checks the SpatialRank source
digest, concatenates the local proof sources, saves Check.lean and
Check.log there, and applies [Phase.check](../Phase/verify.py) to all
expected axiom reports. The runner supplies compiled Mathlib and YM4.
The check does not rebuild those libraries or certify that the
scalar model meets the full Yang–Mills specification.
