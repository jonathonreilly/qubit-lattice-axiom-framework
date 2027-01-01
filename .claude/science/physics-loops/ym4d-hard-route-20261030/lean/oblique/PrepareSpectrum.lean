import PrepareDips
import PrepareEndpoint

/-! Necessary estimates on ordinary Wilson lags, and spectral
consequences of two distinct ways of violating those estimates. -/
noncomputable section
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures OneLoopNotation
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
open Smear StressCharge.Wightman StressCharge.Wightman.Pulse StressCharge.Preparation

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {F : Corners E}
  (I : VacuumCharges T E F) (unique : T.UniqueVacuum) (b : Beyond T)
variable (L : Mesh) (X : Block L)
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α} (M : Momentum p) (P : Shape)
variable {D q : ℕ} {A : ℝ}
  (hq : 0 < q) (hd : q+5 ≤ D) (growth : PolynomialBound F D) (iso : Isotropic T F)
  (loc : LocalColumns T F D) (ha : 0 < A) (turns : Rotates T F D A)
  (curl : ∀ t, 0 < t → t^2 * Pulse.value hE F t = (p.u t).H)
  (g : Grids M P L X) (align : Aligned L)


include I unique b growth iso loc ha turns curl g align

include hq hd in
theorem spectral_of_failure (h : ¬ Persistent L X q) : SpectralGap E := by
  obtain ⟨C,hc,k⟩ := estimate hE unique loc
  let Q := thermal hE growth iso
  obtain ⟨Y⟩ := make_dynamics hE Q growth hc k ha turns
  apply unscale I Q unique b
  by_contra low
  exact h (persistent (restrictedRotation Q I unique b Y) hd curl M P L X hq low g align)

include hq hd in
theorem spectral_of_small_products (h : SmallProducts L X q) : SpectralGap E :=
  spectral_of_failure hE I unique b L X M P hq hd growth iso loc ha turns curl g align
    (SmallProducts.excludes L X h)

theorem spectral_of_dips (d : 6 ≤ D) (h : Dips L X) : SpectralGap E :=
  spectral_of_failure hE I unique b L X M P (q:=1) one_pos d growth iso loc ha
    turns curl g align (Dips.excludes L X h)

#print axioms spectral_of_failure
#print axioms spectral_of_small_products
#print axioms spectral_of_dips
end ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
