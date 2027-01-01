import ArmSupport

/-! Conditional test for a spectral interval in the original
translation representation. Support and a positive reference
are used only for necessity. -/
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

variable (L : Mesh) (X : Block L)
  (timing : Probe.LocalTime.Aligned L) (u : Tables p L X) (rev : Recovery.Symmetric L X)

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) (unique : T.UniqueVacuum) (b : Beyond T)
variable {net : VacuumNet T} {D : ℕ} {A : ℝ} (S : ShortDistance hE net D)
  (symm : S.Symmetric) (translation : S.Translations) (ha : 0 < A) (turns : S.Turn A)
  (bound : UpperHeat hE (S.op 0) (fun t => (p.u t).H)) (hd : 6 ≤ D)


include timing u rev unique b symm translation ha turns bound hd

theorem spectral_of_isolated (r : Radial p) (h : Isolated L X) : SpectralGap E := by
  obtain ⟨F,k,a,i,l,c⟩ := S.averaged unique symm bound
  let Q := thermal hE a i
  obtain ⟨J⟩ := sampled_rotation k translation Q unique b a l ha turns
  exact sampled_gap k translation Q unique b (gap_of_isolated p L X u timing rev J hd r c h)

theorem spectral_of_one (r : Radial p) (h : OneLag L X) : SpectralGap E :=
  spectral_of_isolated p L X timing u rev hE unique b S symm translation ha turns bound hd r
    (one_suffices L X h)

theorem alternatives (r : Radial p) (live : 0 < (p.u 1).V)
    (support : ∀ᵐ z ∂p.law.μ, p.law.E z ∈ energies hE) :
    (SpectralGap E ↔ Isolated L X) ∧ (SpectralGap E ↔ OneLag L X) := by
  have a : SpectralGap E → OneLag L X := by
    rintro ⟨⟨δ,hδ,e⟩,_⟩
    exact one_of_edge p L X u timing rev live hδ
      (support.mono fun _ hz => (clear_iff hE δ).mp e _ hz)
  have t := spectral_of_isolated p L X timing u rev hE unique b S symm translation ha turns bound hd r
  exact ⟨⟨fun g => one_suffices L X (a g),t⟩,⟨a,fun h => t (one_suffices L X h)⟩⟩

#print axioms spectral_of_isolated
#print axioms spectral_of_one
#print axioms alternatives
end Distant
end Arm
end ObliqueWilson.Time.Shear.Ward
