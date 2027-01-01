import ArmTrialRange

/-! Reduction for the SU(2) clover on the given meshes. A single
residual bound at isolated dyadic heights suffices under the
stated matching and continuum hypotheses. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

open Smear Probe Probe.LocalTime StressCharge Filter
open Probe.LocalTime.Recovery
namespace Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures OneLoopNotation
open StressCharge.Wightman StressCharge.Wightman.Pulse StressCharge.Preparation

variable (L : Mesh)
  (timing : Probe.LocalTime.Aligned L) (u : Tables p L (Circle.localBlock L))

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) (unique : T.UniqueVacuum) (b : Beyond T)
variable {net : VacuumNet T} {D : ℕ} {A : ℝ} (S : ShortDistance hE net D)
  (symm : S.Symmetric) (translation : S.Translations) (ha : 0 < A) (turns : S.Turn A)
  (bound : UpperHeat hE (S.op 0) (fun t => (p.u t).H)) {r : ℕ} (hr : 1 ≤ r) (hd : r+5 ≤ D)

include timing u unique b symm translation ha turns bound hr hd

theorem spectral_of_trials (h : Trials L r) : SpectralGap E :=
  spectral_of_lag p L _ timing u (Circle.reversal L) hE unique b S symm translation
    ha turns bound hr hd ((trials_iff L r).mp h)

theorem gap_iff_trials (live : 0 < (p.u 1).V)
    (support : ∀ᵐ z ∂p.law.μ, p.law.E z ∈ energies hE) :
    SpectralGap E ↔ Trials L r :=
  (gap_iff_lag p L _ timing u (Circle.reversal L) hE unique b S symm translation
    ha turns bound hr hd live support).trans (trials_iff L r).symm

#print axioms spectral_of_trials
#print axioms gap_iff_trials
end Distant
end Arm
end ObliqueWilson.Time.Shear.Ward
