import PrepareAxis
import PrepareCeiling

/-! A conditional criterion with no limiting field in the hypotheses.
The common continuum net, its approximants, translation, rotation,
diagonal upper bounds, and the Wilson inputs are still required. -/
noncomputable section
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures OneLoopNotation
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
open Smear StressCharge.Wightman StressCharge.Wightman.Pulse StressCharge.Preparation

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) (unique : T.UniqueVacuum) (b : Beyond T)
variable (L : Mesh) (X : Block L)
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α} (M : Momentum p) (P : Shape)

variable {N : VacuumNet T} {D q : ℕ} {A : ℝ} (S : ShortDistance hE N D)
  (sym : S.Symmetric) (translation : S.Translations) (ha : 0 < A) (turns : S.Turn A)
  (bound : UpperHeat hE (S.op 0) (upper p))
  (g : Grids M P L X) (align : Aligned L)

theorem gap_test {Z : Axis} (J : Rotation Z D)
    (curl : ∀ t, 0 < t → Z.signal t = (p.u t).H)
    (hq : 0 < q) (hd : q+5 ≤ D) (g : Grids M P L X) (align : Aligned L)
    (h : Dips L X ∨ SmallProducts L X q ∨ TwoReadings L X q) : Gap Z := by
  rcases h with d|d|d
  · by_contra neg
    exact Dips.excludes L X d (persistent J (q:=1) (by omega) curl M P L X one_pos neg g align)
  · by_contra neg
    exact SmallProducts.excludes L X d (persistent J hd curl M P L X hq neg g align)
  exact gap_of_two J hd curl M P L X hq g align d

include unique b sym translation ha turns bound g align in
theorem spectral_of_samples (hq : 0 < q) (hd : q+5 ≤ D)
    (h : Dips L X ∨ SmallProducts L X q ∨ TwoReadings L X q) : SpectralGap E := by
  obtain ⟨F,k,a,i,l,c⟩ := S.averaged unique sym bound
  let Q := thermal hE a i
  obtain ⟨s,e,u⟩ := auxiliary (p:=p) (f:=fun r => r^2 * Q.Q r)
    (fun r hr => ⟨mul_nonneg (sq_nonneg _) (Q.pos r hr),c r hr⟩)
  obtain ⟨M',g'⟩ := same_grids L X M P g e
  obtain ⟨J⟩ := sampled_rotation k translation Q unique b a l ha turns
  exact sampled_gap k translation Q unique b
    (gap_test L X M' P J u hq hd g' align h)

#print axioms gap_test
#print axioms spectral_of_samples
end ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
