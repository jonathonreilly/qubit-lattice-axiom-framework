import ChargeRestricted

/-! A complete conditional criterion on the restricted rotation fields
with the conclusion on the unrestricted energy-momentum measure. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  {hE : T.IsEnergyMomentumMeasure E} {F : Corners E}
  (q : Thermal hE F) (I : VacuumCharges T E F) (unique : T.UniqueVacuum) (b : Beyond T)
variable {D : ℕ}

def restrictedRotation (Y : Dynamics q D) : Rotation (restrictedAxis I q unique b) D where
  B := Y.U
  C := max (Y.P * Real.exp 1) (rotationCost D Y.C)
  initial := Y.hu
  const_pos := lt_of_lt_of_le (rotationCost_pos D Y.hc) (le_max_right _ _)
  small_time := Y.short
  charge j := R j ^ 5 * strength F D j
  nonnegative j := mul_nonneg (pow_pos (R_pos _) 5).le
    (finite_strength q Y.hp.le Y.preparation Y.hu.le Y.short j).1
  at_one j := first (finite_strength q Y.hp.le Y.preparation Y.hu.le Y.short j).2
  compare j W hW h := (compare_strength q Y.hp.le Y.preparation hW
    (show Cover q.Q D j W from h)).trans (mul_le_mul_of_nonneg_right (le_max_left _ _) hW)
  rotation j i := by
    apply (recurrence hE Y.hc.le Y.turns
      (finite_strength q Y.hp.le Y.preparation Y.hu.le Y.short j).2 i).trans
    exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right (le_max_right _ _)
      (by positivity)) (by positivity)

theorem finite_exclusion (Y : Dynamics q D) (j : ℕ)
    (small : R j ^ 5 * strength F D j ≤ budget (restrictedRotation q I unique b Y)) :
    E (band (1 / (2048 * R j))) = 0 := by
  have r := R_pos j
  rw [show 1 / (2048 * R j) = 1 / (2 * R j) / 1024 by ring]
  exact restricted_exclusion hE I (by positivity)
    (vanish (restrictedRotation q I unique b Y) j small)

#print axioms restrictedRotation
#print axioms finite_exclusion
end StressCharge.Wightman
end

noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures OneLoopNotation
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  {hE : T.IsEnergyMomentumMeasure E} {F : Corners E}
  (q : Thermal hE F) (I : VacuumCharges T E F) (unique : T.UniqueVacuum) (b : Beyond T)
variable (L : Mesh) (X : Block L)
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α} (K : Momentum p) (P : Shape)
variable {D : ℕ} (Y : Dynamics q D) (hd : 6 ≤ D)
variable (curl : ∀ t, 0 < t → t^2 * q.Q t = (p.u t).H)

include I unique b hd Y curl in
theorem spectral_of_vacuum_charges (g : Grids K P L X) (align : Aligned L) (h : Thin L X) :
    SpectralGap E :=
  unscale I q unique b (gap_of_thin L X K P (restrictedRotation q I unique b Y) hd curl
    g align h)

#print axioms spectral_of_vacuum_charges
end ObliqueWilson.Time.Shear.Probe.LocalTime
end
