import ArmSpatialMean

/-! Conditional conclusion for the given energy-momentum measure.
All lattice comparisons refer to one sequence of periodic Wilson
measures. Existence of the continuum data remains a separate task. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

open Smear Probe Probe.LocalTime StressCharge Filter
open Probe.LocalTime.Recovery
variable (L : Mesh)
open Topology
variable (q : ℕ → ℕ) (w : Wide L q) (bp : ∀ᶠ n in atTop, 1 ≤ L.β n)
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures OneLoopNotation
open StressCharge.Wightman StressCharge.Wightman.Pulse StressCharge.Preparation

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (timing : Probe.LocalTime.Aligned L) (u : PlaneTables L q p)

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) (unique : T.UniqueVacuum) (b : Beyond T)
variable {net : VacuumNet T} {D : ℕ} {A : ℝ} (S : ShortDistance hE net D)
  (symm : S.Symmetric) (translation : S.Translations) (ha : 0 < A) (turns : S.Turn A)
  (bound : UpperHeat hE (S.op 0) (fun t => (p.u t).H)) (hd : 6 ≤ D)

include w bp timing u unique b symm translation ha turns bound hd in
theorem spectral_of_spatial (r : Radial p) (h : SpatialMean L q) : SpectralGap E := by
  obtain ⟨F,k,a,i,l,c⟩ := S.averaged unique symm bound
  let Q := thermal hE a i
  obtain ⟨J⟩ := sampled_rotation k translation Q unique b a l ha turns
  exact sampled_gap k translation Q unique b (gap_of_spatial L q w bp p timing u h J hd r c)

#print axioms spectral_of_spatial
end Arm
end ObliqueWilson.Time.Shear.Ward
