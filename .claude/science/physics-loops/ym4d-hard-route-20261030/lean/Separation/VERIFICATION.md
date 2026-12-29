# Lean verification for Separation

Proof revision `564977a6591dc66ccac100467a3bf30b3d767c6c`. Research build on 2026-12-29,
job `1798554435-57965`, return code zero. The full set of 21 local sources
passed as one file. There are 60 axiom reports. The run used
Lean 4.33.1 with the supplied Mathlib image. The nearby
[gap-chain receipt](../gapchain/RECEIPT-final.md#L31) records
Mathlib `0df444a360eaa60ab8c11dca51a86af692955474` for its fixture.
The runner did not expose a separately verifiable Mathlib revision
for this job. No Yang–Mills release is imported here.

The [spectral note](README.md) and the [Wilson note](Wilson.md)
state the hypotheses and identify the hand arguments. The build
establishes these formal implications.

* `noRate`, `accelerated` and `sampled` compare finite and infinite
  Fourier sums under the specified reflected tests, convergence,
  uniform bound and spectral assumptions where used.
* `regulated` assumes VT, the stress measure bounds, finite correlation
  inputs and (2). It gives a lower bound on every positive value in
  the supplied spectrum. It provides no instance of (2) for a physical
  family and does not construct that spectrum.
* `matched` proves (8) given radial monotonicity, the angular identity,
  the shear comparison and convergence. The positive shell argument
  for these assumptions is outside the formal proof.
* `redraw` treats normalized exponential tilts with cap mass,
  support, centering and integrability hypotheses. `passRisk` and
  `coupled` verify the fibre and joint bounds entering (5). The
  finite Wilson disintegration and repeated-mark bounds are hand
  arguments. `fromRetained` proves (7) given a positive step in the
  stated sense, a reconstruction estimate and the reduced contraction
  for the test vector.

There is no formal proof here of the Yang–Mills mass gap.

## Reproduction

Run from this directory with Lean and Mathlib on the search path.
The supplied runner uses a flat queue. The script checks the import
order, combines sources replacing the listed local imports, adds
the version query and checks all printed axiom lists. This checks
the combined proof. It does not test a separate build of each module.

```sh
set -eu
src=$(pwd)
scratch=$(mktemp -d)
cd "$scratch"
python3 "$src/bundle.py" > Verified.lean
lean Verified.lean > Verified.log 2>&1
python3 "$src/bundle.py" --check-log Verified.log
```

* Combined source SHA-256 `0743de27b8bf54596e3e89919f34f013c58adf5c27dd61f26833144e0c52a924`
* Output SHA-256 `962ff967daf8fde15b35af946d7a57b373fd8731f20e22103d897f27c2c3a3c3`

## Complete output

```text
"4.33.1"
'Separation.frequency' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.Mirrors.tail' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.noRate' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.hole_fixed' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.fromSquares' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.movingLimit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.hole_full' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.accelerated' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.fastLimit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.Polar.rate' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.polarOfReflection' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.spinWeight' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.momentumWeight' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.sharp' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.primitive' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.aliasBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.smallCorner' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.largeCorner' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.oneScale' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.finiteUpper' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.finiteTest' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.peakIdentity' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.peak_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.peak_lower' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.density_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.local_lower' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.sampled' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.upper_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.regulated' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.common' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.price_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.density_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.overlap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.pairRisk' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.averageRisk' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.redraw' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.five' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.budget' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.oneRatio' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.normalizedRatio' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.secondMoment' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.maskSum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.accepted' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.passRisk' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.flagBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.maskBudget' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.rejection' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.coupled' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.splitMean' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.rare' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.powerCost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.Step.decrease' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.Step.dissipate' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.propagated' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.fromRetained' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.matched' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.spin_ratio' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.alt_box' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.resolve' depends on axioms: [propext, Classical.choice, Quot.sound]
'Separation.rotated' depends on axioms: [propext, Classical.choice, Quot.sound]
```
