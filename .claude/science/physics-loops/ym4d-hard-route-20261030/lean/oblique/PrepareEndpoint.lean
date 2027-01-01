import PrepareUniform
import ChargeEndpoint

/-! Supply the uniform constant in the full spectral criterion from
weak locality. Construction of the local family, the matrix-element
identity and the dynamical Wilson estimate are still hypotheses. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation
open StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
open StressCharge.Wightman.Pulse
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {F : Corners E} {D : ℕ}

/-- The two prescribed columns of a time average obey the weak local
adjoint relation. There is no restriction on the speed of either
column and no quantitative comparison in this condition. -/
def LocalColumns (T : HermitianScalarTheory H) (F : Corners E) (D : ℕ) : Prop :=
  ∀ u, 0 < u → ∀ (i : Fin 3) (x w z : H), InBand E u x →
    Output T (component F i) D u x w →
    Output T (component F i) D u T.vacuum z → WeakPair T u x w z

include hE in
theorem estimate (unique : T.UniqueVacuum) (loc : LocalColumns T F D) :
    ∃ C : ℝ, 0 < C ∧ LocalEstimate T F D C := by
  obtain ⟨C,hc,q⟩ := uniform hE unique (chosenK D)
  exact ⟨C,hc,fun u hu i x w z hx f g => q u hu x w z hx.2 (loc u hu i x w z hx f g)⟩

#print axioms estimate
end StressCharge.Preparation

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

include I unique b hq hd growth iso loc ha turns curl g align in
theorem spectral_of_local_columns (h : TwoReadings L X q) : SpectralGap E := by
  obtain ⟨C,hc,k⟩ := estimate hE unique loc
  exact spectral_of_two_readings hE I unique b L X M P hq hd growth iso hc k ha
    turns curl g align h

#print axioms spectral_of_local_columns
end ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
