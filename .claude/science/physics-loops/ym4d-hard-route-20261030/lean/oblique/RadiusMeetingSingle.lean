import RadiusMeetingSharp

/-! One late comparison on arbitrarily fine meshes for every requested minimum separation. Physical conclusions remain conditional on the continuum and matching hypotheses. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Channel
open Shear.Smear Shear.Probe Shear.Probe.LocalTime Filter Topology
variable (L : Mesh)

open StressCharge Real
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures OneLoopNotation
open StressCharge.Wightman StressCharge.Wightman.Pulse StressCharge.Preparation

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) (unique : T.UniqueVacuum) (b : Beyond T)
variable {net : VacuumNet T} {D : ℕ} {A : ℝ} (S : ShortDistance hE net D)
  (symm : S.Symmetric) (translation : S.Translations) (ha : 0 < A) (turns : S.Turn A)
  (bound : UpperHeat hE (S.op 0) (fun t => (p.u t).H))

include unique b symm translation ha turns bound


variable (g : Averages.Local p L)
include g

theorem spectral_of_drop {m : ℝ} (mp : 0 < m) (test : late L m id) : SpectralGap E :=
  spectrum_of_measured p hE unique b S symm translation ha turns bound mp
    (edge_of_drop L p g (fun _ h =>
      positive_signal p hE unique b S symm translation ha turns bound h) mp.le test)

theorem single (support : ∀ᵐ z ∂p.law.μ, p.law.E z ∈ energies hE) :
    SpectralGap E ↔ ∃ m, 0 < m ∧ late L m id := by
  constructor
  · rintro ⟨⟨δ,hδ,e⟩,_⟩
    have d := no_atom p (m:=δ) (support.mono fun _ hz => (clear_iff hE δ).mp e _ hz)
    exact ⟨_,half_pos hδ,(sharp L p g (fun _ h =>
      positive_signal p hE unique b S symm translation ha turns bound h) hδ).mp d _
        (half_pos hδ) (half_lt_self hδ)⟩
  rintro ⟨m,h,d⟩
  exact spectral_of_drop L p hE unique b S symm translation ha turns bound g h d

#print axioms spectral_of_drop
#print axioms single
end Channel
end ObliqueWilson.Time.Staple.Radius
