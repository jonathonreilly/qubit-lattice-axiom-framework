import RadiusRarePassage

/-! The sparse dyadic price for signed pairs on the complement of any negligible event is equivalent to the original finite Wilson condition. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Averages
open Drift

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh)


theorem kept_iff (g : Local p L) (live : 0 < (p.u 1).V) {Z : Deletions L}
    (h : Negligible L Z) (r : ℕ) :
    affordable r (remaining L Z) ↔ Occasional L (single L) r := by
  let w := fun n => (p.u 1).V / referenceSize L n
  let v := fun n => (p.u 1).V / unitLag L n (step L n)
  let a := fun j => (p.u (R j)).V
  have wp : ∀ᶠ n in atTop, 0 < w n := by
    obtain ⟨u,_,b⟩ := h
    filter_upwards [b] with n c
    exact div_pos live ((Real.exp_pos _).trans_le c.2.1)
  have vp : ∀ᶠ n in atTop, 0 < v n :=
    (raw_live p L g live).mono (fun n hn => div_pos live hn)
  have t (j : ℕ) : Tendsto (fun n => w n * remaining L Z n j) atTop (𝓝 (a j)) := by
    refine (kept_limit p L g live h j).congr' (.of_forall fun n => ?_)
    rw [scaledRead,← mul_div_assoc,← div_mul_eq_mul_div]
  have s (j : ℕ) : Tendsto (fun n => v n * readings L n j) atTop (𝓝 (a j)) :=
    raw_dyadic p L g live j
  have ha : 0 < a 0 := by simpa [a,R] using live
  rw [← price_eq]
  exact ⟨reprice ha wp vp t s,reprice ha vp wp s t⟩

#print axioms kept_iff
end Averages
end ObliqueWilson.Time.Staple.Radius
