import ChargeThermal

/-! The shear criterion with heat and preparation derived. Polynomial
growth and equal vacuum norms are at finite cutoffs. The local pulse
estimate and the two weak symmetries remain input. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman.Pulse

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {F : Corners E} {A : Layer E}
  {u V : ℝ} {x : H} {j D : ℕ}

variable {C L : ℝ}

theorem make_dynamics (q : Thermal hE F) (p : PolynomialBound F D)
    (hc : 0 < C) (loc : LocalEstimate T F D C)
    (hl : 0 < L) (turns : Rotates T F D L) : Nonempty (Dynamics q D) := by
  obtain ⟨U,hu,s⟩ := short_time hE p q
  have := cost_pos D
  exact ⟨⟨U,(8*C*cost D)^2,L,hu,by positivity,hl,s,prepared hE p hc.le loc,turns⟩⟩

#print axioms make_dynamics
end StressCharge.Wightman.Pulse
end

noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures OneLoopNotation
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear StressCharge.Wightman StressCharge.Wightman.Pulse

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {F : Corners E}
  (I : VacuumCharges T E F) (unique : T.UniqueVacuum) (b : Beyond T)
variable (L : Mesh) (X : Block L)
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α} (K : Momentum p) (P : Shape)
variable {D : ℕ} {C A : ℝ}

include I unique b in
theorem spectral_of_point_corners (hd : 6 ≤ D) (growth : PolynomialBound F D)
    (iso : Isotropic T F) (hc : 0 < C) (loc : LocalEstimate T F D C)
    (ha : 0 < A) (turns : Rotates T F D A)
    (curl : ∀ t, 0 < t → t^2 * Pulse.value hE F t = (p.u t).H)
    (g : Grids K P L X) (align : Aligned L) (h : Thin L X) :
    SpectralGap E := by
  let q := thermal hE growth iso
  obtain ⟨Y⟩ := make_dynamics hE q growth hc loc ha turns
  exact spectral_of_vacuum_charges q I unique b L X K P Y hd curl g align h

#print axioms spectral_of_point_corners
end ObliqueWilson.Time.Shear.Probe.LocalTime
end
