import ArmAttain

/-! With the supported physical law and matched short rows,
one passing finite row is necessary and sufficient. The converse
needs no rate of convergence as the grid changes. -/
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

variable (L : Mesh) (X : Block L) (tables : Tables p L X)
  (support : ∀ᵐ z ∂p.law.μ, p.law.E z ∈ energies hE)

include tables support

theorem complete (c : Calibrated p S tr unique b P B C) (degree : 7 ≤ P)
    (gap : SpectralGap E) : ∀ᶠ i in atTop, Witness p L X P B C (2*i) := by
  obtain ⟨⟨δ,hd,e⟩,_⟩ := gap
  have hc := (positive_constants p S tr unique b c).2
  have g := support.mono fun _ hz => (clear_iff hE δ).mp e _ hz
  filter_upwards [slack p degree hc hd g B] with i h
  obtain ⟨U,Z,a,v,m⟩ := h
  exact attainable p tables m a v

theorem iff_witness (c : Calibrated p S tr unique b P B C) (degree : 7 ≤ P) :
    SpectralGap E ↔ ∃ s, Witness p L X P B C s := by
  constructor
  · intro gap
    obtain ⟨i,h⟩ := (complete p S tr unique b L X tables support c degree gap).exists
    exact ⟨2*i,h⟩
  · rintro ⟨s,h⟩
    exact (wilson p S tr unique b c h).2

theorem finite_test (sym : S.Symmetric) (ha : 0 < A) (turn : S.Turn A)
    (upper : UpperHeat hE (S.op 0) (fun t => (p.u t).H)) :
    (∃ B C, Calibrated p S tr unique b (D+11) B C) ∧
    ∀ B C, Calibrated p S tr unique b (D+11) B C →
      (SpectralGap E ↔ ∃ s, Witness p L X (D+11) B C s) :=
  ⟨calibrate p S tr unique b sym ha turn upper,
    fun _ _ c => iff_witness p S tr unique b L X tables support c (by omega)⟩

#print axioms complete
#print axioms iff_witness
#print axioms finite_test
end Distant.Single
end Arm
end ObliqueWilson.Time.Shear.Ward
