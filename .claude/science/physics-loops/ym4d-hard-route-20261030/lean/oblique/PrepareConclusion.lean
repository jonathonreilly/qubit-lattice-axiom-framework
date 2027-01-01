import PrepareSignal
import PrepareSpectrum

/-! The charge argument with vacuum estimates at the approximation
level. The net, the charge identities and the matching and decay of
Wilson data are still hypotheses. -/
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
variable {N : VacuumNet T} {D q : ℕ} {A t : ℝ} (S : ShortDistance hE N D)
  (ht : 0 < t) (mix : S.Mixed t) (rot : S.Symmetric) (ha : 0 < A)
  (charges : ∀ F, S.Converges F → Nonempty (VacuumCharges T E F) ∧ Rotates T F D A)
  (curl : ∀ r, 0 < r → Tendsto (fun n => r^2 * heat hE (S.op 0 n T.vacuum) r)
      atTop (𝓝 (p.u r).H))
  (g : Grids M P L X) (align : Aligned L)

include unique ht mix rot curl in
theorem point_data : ∃ F : Corners E, S.Converges F ∧ PolynomialBound F D ∧
    Isotropic T F ∧ LocalColumns T F D ∧
    ∀ r, 0 < r → r^2 * Pulse.value hE F r = (p.u r).H := by
  obtain ⟨F,c,a,l,i⟩ := S.limit unique ht mix
  refine ⟨F,c,a,i rot,l,fun r hr => ?_⟩
  exact tendsto_nhds_unique ((S.signal c a hr).const_mul (r^2)) (curl r hr)

include unique b ht mix rot ha charges curl g align in
theorem spectral_of_vacuum_tests (hq : 0 < q) (hd : q+5 ≤ D)
    (h : Dips L X ∨ SmallProducts L X q ∨ TwoReadings L X q) : SpectralGap E := by
  obtain ⟨F,c,a,i,l,k⟩ := point_data hE unique S ht mix rot curl
  obtain ⟨⟨I⟩,turns⟩ := charges F c
  rcases h with d|d|d
  · exact spectral_of_dips hE I unique b L X M P a i l ha turns k g align (by omega) d
  · exact spectral_of_small_products hE I unique b L X M P hq hd a i l ha turns k g align d
  · exact spectral_of_local_columns hE I unique b L X M P hq hd a i l ha turns k g align d

#print axioms point_data
#print axioms spectral_of_vacuum_tests
end ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
