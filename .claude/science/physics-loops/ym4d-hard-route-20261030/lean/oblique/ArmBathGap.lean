import ArmSchedule

/-! A finite, prescribed number of conditional integrations for
each lag and mesh. The remaining bound is on the full resulting
second moment. The update time has no physical interpretation. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Bath
variable (D : Region N)

open Smear Probe Probe.LocalTime StressCharge Filter
open Probe.LocalTime.Recovery
open Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures OneLoopNotation
open StressCharge.Wightman StressCharge.Wightman.Pulse StressCharge.Preparation

variable (L : Mesh)
  (timing : Probe.LocalTime.Aligned L) (u : Tables p L (Circle.localBlock L))

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) (unique : T.UniqueVacuum) (b : Beyond T)
variable {net : VacuumNet T} {degree : ℕ} {A : ℝ} (S : ShortDistance hE net degree)
  (symm : S.Symmetric) (translation : S.Translations) (ha : 0 < A) (turns : S.Turn A)
  (bound : UpperHeat hE (S.op 0) (fun t => (p.u t).H)) {r : ℕ} (hr : 1 ≤ r) (hd : r+5 ≤ degree)

include timing u unique b symm translation ha turns bound hr hd

theorem spectral_of_schedule (h : Scheduled L r) : SpectralGap E :=
  spectral_of_lag p L _ timing u (Circle.reversal L) hE unique b S symm translation
    ha turns bound hr hd (lag_of_mix L (mix_of_schedule L h))

theorem gap_iff_schedule (live : 0 < (p.u 1).V)
    (support : ∀ᵐ z ∂p.law.μ, p.law.E z ∈ energies hE) :
    SpectralGap E ↔ Scheduled L r := by
  obtain ⟨_,_,e⟩ := Raw.fixed L p u timing live 0
  have a : ∀ᶠ n in atTop, 0 < readings L n 0 := e.mono fun _ h => h.1
  exact (gap_iff_lag p L _ timing u (Circle.reversal L) hE unique b S symm translation
    ha turns bound hr hd live support).trans (schedule_iff L a).symm

#print axioms spectral_of_schedule
#print axioms gap_iff_schedule
end Bath
end Arm
end ObliqueWilson.Time.Shear.Ward
