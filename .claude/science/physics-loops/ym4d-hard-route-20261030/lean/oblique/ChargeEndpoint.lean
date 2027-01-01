import ChargeRate

/-! The two-reading criterion on the full energy-momentum measure.
Failure of a spectral gap forces eventual strict lower bounds,
with the scale chosen before refinement. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures OneLoopNotation
namespace ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
open Smear StressCharge.Wightman StressCharge.Wightman.Pulse

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {F : Corners E}
  (I : VacuumCharges T E F) (unique : T.UniqueVacuum) (b : Beyond T)
variable (L : Mesh) (X : Block L)
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α} (M : Momentum p) (P : Shape)
variable {D q : ℕ} {C A : ℝ}
  (hq : 0 < q) (hd : q+5 ≤ D) (growth : PolynomialBound F D) (iso : Isotropic T F)
  (hc : 0 < C) (loc : LocalEstimate T F D C) (ha : 0 < A) (turns : Rotates T F D A)
  (curl : ∀ t, 0 < t → t^2 * Pulse.value hE F t = (p.u t).H)
  (g : Grids M P L X) (align : Aligned L)

include I unique b hq hd growth iso hc loc ha turns curl g align

theorem spectral_of_two_readings (h : TwoReadings L X q) : SpectralGap E := by
  let Q := thermal hE growth iso
  obtain ⟨Y⟩ := make_dynamics hE Q growth hc loc ha turns
  exact unscale I Q unique b
    (gap_of_two (restrictedRotation Q I unique b Y) hd curl M P L X hq g align h)

theorem lower_of_gapless (low : ¬SpectralGap E) (B : ℝ) (hB : 0 < B) :
    ∀ᶠ k in atTop, ∀ᶠ n in atTop, B * lag L X n 1 <
      load q (k+1) * lag L X n (2^(k+1)+1) := by
  by_contra! h
  exact low (spectral_of_two_readings hE I unique b L X M P hq hd growth iso hc loc ha
    turns curl g align ⟨B,hB,h⟩)

#print axioms spectral_of_two_readings
#print axioms lower_of_gapless
end ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
