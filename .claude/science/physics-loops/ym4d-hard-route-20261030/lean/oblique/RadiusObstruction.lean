import RadiusExceptions

/-! Consequences of a missing physical gap under the matched
theory hypotheses. The first conclusion does not assume
polynomial visibility. Neither requires a quadratic return arc. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
open Sweep

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh)

open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures OneLoopNotation
open StressCharge.Wightman StressCharge.Wightman.Pulse StressCharge.Preparation

variable (timing : Shear.Probe.LocalTime.Aligned L) (u : Tables p L (Circle.localBlock L))
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) (unique : T.UniqueVacuum) (b : Beyond T)
variable {net : VacuumNet T} {D : ℕ} {A : ℝ} (S : ShortDistance hE net D)
  (symm : S.Symmetric) (translation : S.Translations) (ha : 0 < A) (turns : S.Turn A)
  (bound : UpperHeat hE (S.op 0) (fun t => (p.u t).H))

include timing u unique b symm translation ha turns bound

theorem obstruction (low : ¬ SpectralGap E) {C : ℝ} (nn : 0 ≤ C) :
    ∃ η : ℝ, 0 < η ∧ Rare L C η :=
  scarce L nn fun w => low
    (Radius.spectral p L timing u hE unique b S symm translation ha turns bound
      (rate_range nn).1 (rate_range nn).2 w)

theorem obstruction_visible (low : ¬ SpectralGap E) (vis : Binary.visible L)
    {C : ℝ} (cp : 0 < C) : ∃ η : ℝ, 0 < η ∧ ∃ d : ℕ, Exceptions L C η d := by
  obtain ⟨η,e,t⟩ := obstruction p L timing u hE unique b S symm translation ha turns bound low cp.le
  exact ⟨η,e,exceptions L cp e t vis⟩

#print axioms obstruction
#print axioms obstruction_visible
end Spatial
end ObliqueWilson.Time.Staple.Radius
