# Local Lean verification

Run from this directory with the supplied Lean 4.33.1 and Mathlib
environment. Use a fresh directory for the input and output.

```sh
set -eu
src="$PWD"
tmpdir=$(mktemp -d)
cd "$tmpdir"
python3 "$src/verify.py" > Verified.lean
lean Verified.lean > Verified.log 2>&1
python3 "$src/verify.py" --check Verified.log
```

The script checks the list of files and the order of local
dependencies. It combines the sources after a single Mathlib
import. The reported run checks this combined source. There
is no separate project build or pinned Mathlib commit here.
The script checks the version line and every requested axiom
report in order, including the absence of extra diagnostics.
The Lean exit code is required separately.

## Seven sources at f1a1c83f2729f76c373c7284533ff249e6ba6ce9

Runner job `1798556509-69693` returned zero on 2026-12-29.
Lean 4.33.1 release build `819816b2e0a3bf405af45ae5c7af2491d8f5bee6`.
Both hashes matched the runner's saved input and output.

```text
14796c3d1d4b272d447e275f380757389e21427b6822fa20d81c8c88f539b8c8  Verified.lean
641bff0d7e114383f1bec50c47890e6536d2d9945dd28c057aed41acb789fb47  Verified.log
```

Lean output in full

```text
"4.33.1"
'Collective.pathBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.pathSum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.edgeBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.saving' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.weightRange' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.weightDrop' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.largeField' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.slack' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.transmit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.pairAverage' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.localTail' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.Cross.rows' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.Cross.swap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.Cross.restore' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.absCross' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.fourPaths' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.averageFour' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.multiply' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.averageRatio' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.densityRatio' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.productError' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.loss' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.panels' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.witnesses' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.amplify' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.restoredPrice' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.windowRate' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.propagationRate' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.middlePrice' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.conditionalDensity' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.slab' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## How to interpret the result

* Ball and Response establish implications from path, field and
  update estimates. The graph construction and the existence of
  the couplings with those estimates are hand arguments.
* Comparison and Multiply give integral comparisons, restoration
  of discarded mass and composition of the four-point bounds.
* Windows checks aggregation and quantitative rate estimates.
* Loss and Estimate compare two-end pairings. In particular
  `Collective.slab` takes the factored relative ratios, their bounds
  and the exceptional pairing bound as **hypotheses**. The product
  experiment, its normalization and its relation to the actual path
  law must be supplied by the application.

There is no Lean construction of the Wilson measure, marked-face
estimate, stationary vacuum, continuum theory or positive physical gap
in these files.

## Eleven sources at bdba72bac6baf9cb5caf810e387c7bfe153009a1

Job `1798557311-73860` returned zero on the same toolchain.
The combined file was named All.lean for this run. Its output
begins with the exact 32 lines in the earlier log, followed by
the 17 lines below, for 48 theorem reports in total. The input
and log matched the saved runner copies. Each source body occurs
in the combined input after stripping the imports.

```text
ef041b30c47b3d4dc3fac8d2c9de0e991f1d9f439dc0beb00d79fb237f0f165e  All.lean
5080ffa264b7c902d199e672242cf9301a01ac1e6cca87f5fa1528c4f880cf27  All.log
```

```text
'Collective.edgeCost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.edgeForm' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.weightedForm' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.inverseLoss' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.weightedPair' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.costBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.response' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.faceIBP' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.transportSign' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.logRatio' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.Cross.exchange' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.memory' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.memoryUpper' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.partitionError' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.thermal' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.margin' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.neutralTest' depends on axioms: [propext, Classical.choice, Quot.sound]
```

* Wall and Transport verify the weighted quadratic form, the
  one-coordinate boundary identity, the derivative comparison
  and the response bound from the stated data. The axial gauge,
  estimates of the Wilson Hessian and construction and substitution
  of the conditional quantile map in [Boxes.md](Boxes.md) are
  hand arguments. The elliptic check is also by hand.
* Memory checks the exchange, summation over a period and log
  error after integration from the two bounds on partition mass.
  The path identifications, including the center seams, are in
  [Period.md](Period.md).
* Neutral checks the trace inequalities and the **implication**
  from the strict numerical test. Neither the test on actual
  Wilson data nor any continuum result is claimed.

## Fourteen sources at 4c5cb478d8d91d8fa999ea6c180a2041938fa5cf

Job `1798558247-77931` returned zero on the same toolchain.
All 61 axiom reports matched. The log is the preceding eleven-source
log followed by these thirteen lines. Source bodies, input digest
and output digest were checked as in the previous run.

```text
d1433de043bb63fc35c2bf8ed768222256e1f763159038ee88b30ee84d714b87  Thermal.lean
264411c6ca6adec36bf3e9905bb0475fa219ca2412e893b4a15fa5df749729b9  Thermal.log
```

```text
'Collective.fluxD' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.fluxSquareD' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.sphereCenter' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.sphereMoment' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.scoreSum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.affinitySpeed' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.scoreProjection' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.speedBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.heatBudget' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.pathFourth' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.linearProduct' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.radiusCost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Collective.meanCost' depends on axioms: [propext, Classical.choice, Quot.sound]
```

* Sphere proves the centered angular integral and second moment
  bound at any field strength. Noise checks the six-color sum
  from orthogonality, the projection inequality, the covariance
  bound and a mean-value implication. Identification with heat
  flow on a Wilson experiment in [Heat.md](Heat.md) is by hand.
* Curl checks the fourth-power path bound, the ordered product
  remainder for an arbitrary normed ring given the single-factor
  bounds, and the mean action comparison. [Gaussian.md](Gaussian.md)
  uses further hand estimates, including the path construction,
  Gaussian normalization and coupling, and the observation channel.
  The integral in (G7) is still uncontrolled in the middle.
