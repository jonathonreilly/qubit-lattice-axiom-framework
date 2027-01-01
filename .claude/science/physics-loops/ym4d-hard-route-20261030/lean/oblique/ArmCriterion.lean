import ArmPhysicalScale
import ArmBathGap

/-! Joint conclusion for the prescribed finite calculations.
A common bound on the entire updated second moment remains an
input. Only the converse uses physical support of the measured law. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

open Smear Probe Probe.LocalTime StressCharge Filter Topology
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
  (bound : UpperHeat hE (S.op 0) (fun t => (p.u t).H))

include timing u unique b symm translation ha turns bound

open Bath

theorem spectral_of_updates (h : Scheduled L (D+6)) : SpectralGap E :=
  spectral_of_sparse_lag p L _ timing u (Circle.reversal L) hE unique b S symm translation
    ha turns bound (by omega) le_rfl (lag_of_mix L (mix_of_schedule L h))

theorem equivalence
    (support : ∀ᵐ z ∂p.law.μ, p.law.E z ∈ energies hE) :
    (SpectralGap E ↔ Occasional L (Circle.localBlock L) 11) ∧
    (SpectralGap E ↔ Scheduled L (D+6)) := by
  have live := positive_signal p hE unique b S symm translation ha turns bound one_pos
  have a := reference p L u hE unique b S symm translation ha turns bound
  have v := Reserve.degree_floor S unique b symm translation ha turns bound
  have h (r : ℕ) (hr : 1 ≤ r) (hd : r ≤ D+6) :=
    gap_iff_sparse_lag p L _ timing u (Circle.reversal L) hE unique b S symm translation
      ha turns bound hr hd live support
  have e : ∀ᶠ n in atTop, 0 < readings L n 0 := by simpa only [readings,pow_zero] using a
  exact ⟨h 11 (by decide) (by omega), (h (D+6) (by omega) le_rfl).trans (schedule_iff L e).symm⟩

#print axioms spectral_of_updates
#print axioms equivalence
end Distant
end Arm
end ObliqueWilson.Time.Shear.Ward
