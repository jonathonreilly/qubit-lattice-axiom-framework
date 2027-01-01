import ArmNecessary

/-! The original signed mean condition can be tested with
site-pair resamplings at the original period. The theorem still
requires continuum data, matching and quantitative witnesses. -/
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
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures OneLoopNotation
open StressCharge.Wightman StressCharge.Wightman.Pulse StressCharge.Preparation

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (timing : Probe.LocalTime.Aligned L) (u : Tables p L (Circle.localBlock L))

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) (unique : T.UniqueVacuum) (b : Beyond T)
variable {net : VacuumNet T} {D : ℕ} {A : ℝ} (S : ShortDistance hE net D)
  (symm : S.Symmetric) (translation : S.Translations) (ha : 0 < A) (turns : S.Turn A)
  (bound : UpperHeat hE (S.op 0) (fun t => (p.u t).H)) (hd : 6 ≤ D)

include timing u unique b symm translation ha turns bound hd in
theorem spectral_of_resampling (r : Radial p) (h : Resampling L) : SpectralGap E :=
  spectral_of_mean p L (Circle.localBlock L) u timing (Circle.reversal L)
    hE unique b S symm translation ha turns bound hd r ((resampling_iff L).mp h)

#print axioms spectral_of_resampling
end Arm
end ObliqueWilson.Time.Shear.Ward
