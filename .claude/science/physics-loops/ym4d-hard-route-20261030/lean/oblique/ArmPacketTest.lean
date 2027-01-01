import ArmFit

/-! One Wilson residual at one refinement with one filtered
comparison error. Necessity uses spectral support and matched
tables. Sufficiency gives an explicit empty energy interval. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
namespace Arm

open Smear Probe Probe.LocalTime StressCharge Filter Topology
open Probe.LocalTime.Recovery
namespace Distant.Single.Packet
open Real Polynomial
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures OneLoopNotation
open StressCharge.Wightman StressCharge.Wightman.Pulse StressCharge.Preparation

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  {hE : T.IsEnergyMomentumMeasure E} {net : VacuumNet T} {D : ℕ}
  (S : ShortDistance hE net D) (tr : S.Translations) (unique : T.UniqueVacuum) (b : Beyond T)
  {A B C K : ℝ} {P s : ℕ}

variable (L : Mesh) (X : Block L)

theorem exclude (c : Calibrated p S tr unique b P B C) (w : Check p L X P B C s) :
    E (Wightman.band (edge s)) = 0 ∧ SpectralGap E := by
  obtain ⟨F,k,Q,J,rfl,rfl,d⟩ := c
  obtain ⟨r,i,h⟩ := valid p L X w
  have z : F.N (edge s) = 0 := Single.clear p J d h le_rfl le_rfl
  have e := k.exclusion tr (edge_pos s) z
  exact ⟨e,⟨⟨edge s,edge_pos s,e⟩,excited_band hE (moves_of_beyond hE unique b)⟩⟩

variable (tables : Tables p L X) (support : ∀ᵐ z ∂p.law.μ, p.law.E z ∈ energies hE)
include tables support

theorem iff_check (live : 0 < (p.u 1).V) (c : Calibrated p S tr unique b P B C)
    (degree : 7 ≤ P) : SpectralGap E ↔ ∃ s, Check p L X P B C s := by
  constructor
  · rintro ⟨⟨δ,hd,e⟩,_⟩
    have hc := (positive_constants p S tr unique b c).2
    have g := support.mono fun _ hz => (clear_iff hE δ).mp e _ hz
    obtain ⟨i,U,Z,a,v,m⟩ := (slack p degree hc hd g B).exists
    exact ⟨2*i,fit p tables live m a.le v⟩
  rintro ⟨s,w⟩
  exact (exclude p S tr unique b L X c w).2

theorem packet_test (sym : S.Symmetric) (ha : 0 < A) (turn : S.Turn A)
    (upper : UpperHeat hE (S.op 0) (fun t => (p.u t).H)) :
    (∃ B C, Calibrated p S tr unique b (D+11) B C) ∧
    ∀ B C, Calibrated p S tr unique b (D+11) B C →
      (SpectralGap E ↔ ∃ s, Check p L X (D+11) B C s) := by
  have e := positive_signal p hE unique b S sym tr ha turn upper one_pos
  exact ⟨calibrate p S tr unique b sym ha turn upper,
    fun _ _ c => iff_check p S tr unique b L X tables support e c (by omega)⟩

#print axioms exclude
#print axioms iff_check
#print axioms packet_test
end Distant.Single.Packet
end Arm
end ObliqueWilson.Time.Shear.Ward
