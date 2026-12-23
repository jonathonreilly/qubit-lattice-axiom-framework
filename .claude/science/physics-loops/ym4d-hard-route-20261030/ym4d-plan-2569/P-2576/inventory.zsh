#!/bin/zsh
# Run from the root of the staged job. All digests refer to local copies.
set -eu
set -o pipefail
L=.claude/science/physics-loops/ym4d-hard-route-20261030
B=$L/library
R=_releases/OpenAI-YM-20261104/lean
N=$R/YangMills
Y=$R/YM
W=ym4d-P-2576
files=(
  $L/FINISH.md $L/ym4d-plan-2569/briefs/P-corrected.txt
  $B/next-plan-2569-astra63.md $B/next-plan-2569-astra63-check.md
  $B/plan-2569-E-astra63.md $B/plan-2569-E-astra63-check.md
  $B/cmtej-mixed-growth.md $B/cmtek-checkmixedgrowth.md
  $B/next-plan-2514-astra63.md $B/next-plan-2514-astra63-check.md
  $B/plan-2514-repair-T-fable-check.md
  $B/plan-2524-I-astra63.md $B/plan-2524-I-astra63-check.md
  $L/ym4d-fresh-attack-astra63/build.md
  _astra-thread/research/mass-gap/ym4d-20261215/parts/detect.md
  $L/ym4d-plan-2569/E-2574/preflight.zsh
  $L/ym4d-plan-2569/Iteration.lean $L/ym4d-plan-2569/Rows.lean
  $N/WilsonProof/PublishedLattice.lean $N/WilsonProof/Construction.lean
  $N/WilsonProof/NativeSupport/ContinuumConstruction/PreElectedPublication.lean
  $N/WilsonProof/Hierarchy.lean
  $N/WilsonProof/NativeSupport/CorrelationMatching/Construction/PhysicalHierarchy.lean
  $N/PerturbativeMatching.lean $N/VolumeLimit.lean $N/Existence.lean
  $N/CorrelationHierarchy.lean $N/VacuumReconstruction.lean
  $N/StressTensor.lean $N/Wightman.lean $N/WilsonLattice.lean
  $N/CutoffTrajectory.lean $N/FiniteVolume.lean $N/Phases.lean $N/LatticeFields.lean
  $Y/Integration/WilsonGraphPaperCorrelations.lean
  $Y/OPE/Eye/Views.lean $Y/Euclid/Lift.lean $Y/Euclid/Words.lean
  $Y/Spec/Closed.lean $Y/Phase/Mixture.lean $Y/EveryPhase/Pack.lean
  $Y/OS/Slabs.lean $Y/OS/Schwinger.lean $Y/Space/Configurations.lean
)
shasum -a 256 "${files[@]}" > "$W/sources.sha256"
wc -l "$W/sources.sha256"
