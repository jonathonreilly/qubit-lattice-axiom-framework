import ArmCalibration

/-! One finite row with a certified error bound implies a
specific empty open energy interval for the original measure.
The continuum comparison remains an input. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
namespace Arm

open Smear Probe Probe.LocalTime StressCharge Filter Topology
open Probe.LocalTime.Recovery
namespace Distant.Single
open Real Polynomial
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures OneLoopNotation
open StressCharge.Wightman StressCharge.Wightman.Pulse StressCharge.Preparation

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  {hE : T.IsEnergyMomentumMeasure E} {net : VacuumNet T} {D : ℕ}
  (S : ShortDistance hE net D) (tr : S.Translations) (unique : T.UniqueVacuum) (b : Beyond T)
  {A B C K : ℝ} {P s : ℕ}

variable (c : Calibrated p S tr unique b P B C)
include c

theorem interval {j : ℕ} {f : ℕ → ℝ} {ε : ℝ} (h : Test p P B C s j f ε) :
    E (Wightman.band (edge s)) = 0 ∧ SpectralGap E := by
  obtain ⟨F,k,Q,J,rfl,rfl,d⟩ := c
  have z : F.N (edge s) = 0 := low_zero p J d h
  have e := k.exclusion tr (edge_pos s) z
  exact ⟨e,⟨⟨edge s,edge_pos s,e⟩,excited_band hE (moves_of_beyond hE unique b)⟩⟩

theorem wilson {L : Mesh} {X : Block L} (h : Witness p L X P B C s) :
    E (Wightman.band (edge s)) = 0 ∧ SpectralGap E := by
  obtain ⟨_,_,_,_,_,a⟩ := h
  exact interval p S tr unique b c a

theorem positive_constants : 0 < B ∧ 0 < C := by
  obtain ⟨_,_,_,J,rfl,rfl,_⟩ := c
  exact ⟨J.initial,J.const_pos⟩

#print axioms interval
#print axioms wilson
#print axioms positive_constants
end Distant.Single
end Arm
end ObliqueWilson.Time.Shear.Ward
