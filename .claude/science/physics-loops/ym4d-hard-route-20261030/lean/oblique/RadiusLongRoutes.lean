import RadiusActionRoute

/-! Union over every nearest-neighbor walk from one origin. A high average action along a long simple path is exponentially unlikely. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Board
open Columns
variable {B : ℕ}

def hotRoute (x : Site N) (k m : ℕ) (r : ℝ) := ⋃ w : Walk k, excess β x w m r

variable (x : Site N) (per : N = 2*B) (bp : 0 ≤ β) (side : β/2 ≤ 2^N)
include per bp side

theorem route_bound (k m : ℕ) {r : ℝ} (rp : 0 ≤ r) :
    (law G N β).real (hotRoute β x k m r) ≤ Real.exp (3*k - r*m) := by
  unfold hotRoute
  refine (measureReal_iUnion_fintype_le _).trans ?_
  refine (sum_le_sum (fun w _ => track_tail β x w per bp side m rp)).trans ?_
  rw [sum_const,card_univ,nsmul_eq_mul,sub_eq_add_neg,← neg_mul,Real.exp_add]
  exact mul_le_mul_of_nonneg_right (choices k) (Real.exp_pos _).le

theorem simple_average (k : ℕ) {r : ℝ} (rp : 0 ≤ r) :
    (law G N β).real (hotRoute β x k (k+1) (3+r)) ≤ Real.exp (-r*(k+1)) := by
  refine (route_bound β x per bp side k (k+1) (show 0 ≤ 3+r by linarith)).trans ?_
  rw [Real.exp_le_exp]
  push_cast
  linarith only

theorem hot_path (k : ℕ) {r : ℝ} (rp : 0 ≤ r) :
    (law G N β).real {U | ∃ w : Walk k, Set.InjOn (visit x w) ↑(range (k+1)) ∧
      ∀ i ∈ range (k+1), 32*(3503+r) ≤ β * localAction (visit x w i) U} ≤
      Real.exp (-r*(k+1)) := by
  refine (measureReal_mono ?_).trans (simple_average β x per bp side k rp)
  rintro U ⟨w,hw,a⟩
  apply Set.mem_iUnion.mpr
  refine ⟨w,(visits_all x w hw).ge,?_⟩
  have t (y : Site N) (hy : y ∈ track x w) :
      32*(3500+(3+r)) ≤ β * localAction y U := by
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hy
    linarith only [a i hi]
  have z := sum_le_sum t
  rw [sum_const,nsmul_eq_mul,mul_comm ((track x w).card:ℝ),← mul_sum] at z
  exact z

#print axioms route_bound
#print axioms simple_average
#print axioms hot_path
end Board
end ObliqueWilson.Time.Staple.Radius
