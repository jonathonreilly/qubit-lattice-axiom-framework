import RadiusEdge

/-! Conditional passage from pinned Wilson comparisons to the physical
spectrum, with all matching and continuum hypotheses retained. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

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

theorem spectral {q : ℝ} (pos : 0 < q) (lt : q < 1) (w : Tests L q) :
    SpectralGap E := by
  have live := positive_signal p hE unique b S symm translation ha turns bound one_pos
  have e := Radius.edge p L u timing live pos lt w
  have a := one_of_edge p L _ u timing (Circle.reversal L) live
    (neg_pos.mpr (Real.log_neg pos lt)) (e.mono fun _ h _ => h)
  exact spectral_of_eleven p L timing u hE unique b S symm translation ha turns bound
    (relax _ _ 11 a)

#print axioms spectral
end ObliqueWilson.Time.Staple.Radius
