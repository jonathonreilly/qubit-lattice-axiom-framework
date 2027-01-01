import RadiusPrice

/-! On a mesh with room for quadratic return distances and a
polynomially visible reference, failure of the physical gap would
give additive observables with a large variance relative to
their total resampling cost. All continuum assumptions are retained. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Sweep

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

variable (vis : Binary.visible L)
    (room : ∀ᶠ n in atTop, 2*(Shear.Probe.step L n*Shear.Probe.step L n) ≤ L.B n+1)
include vis room

theorem gap {C : ℝ} (nn : 0 ≤ C) (w : Condition L C) : SpectralGap E :=
  Radius.spectral p L timing u hE unique b S symm translation ha turns bound
    (rate_range nn).1 (rate_range nn).2 (tests L nn vis room w)

theorem witness (low : ¬ SpectralGap E) {C : ℝ} (nn : 0 ≤ C) :
    ∃ η : ℝ, 0 < η ∧ ∀ᶠ n in atTop,
      let s := Shear.Probe.step L n
      ∃ d < s, ∃ v : ℕ → Obs G (side L n),
        let y := 3+(L.B n+1+d*s)
        (∀ i ∈ range s, (wallsAt (side L n) 3 (y+(i+1))).reads (v i)) ∧
        (∀ i ∈ range s, ∀ U, |v i U| ≤ 1) ∧
        (s:ℝ)^2 * (C * (∑ i ∈ range s, innovation (L.β n) (y+(i+1)) (v i)) +
          η * unitLag L n s) < spread (L.β n) 3 (∑ i ∈ range s, v i) := by
  have a : ¬ Condition L C := fun w => low
    (gap p L timing u hE unique b S symm translation ha turns bound vis room nn w)
  unfold Condition at a
  push Not at a
  obtain ⟨η,k,h⟩ := a
  refine ⟨η,k,?_⟩
  filter_upwards [h] with n g
  unfold Strips Budget at g
  push Not at g
  exact g

#print axioms gap
#print axioms witness
end Sweep
end ObliqueWilson.Time.Staple.Radius
