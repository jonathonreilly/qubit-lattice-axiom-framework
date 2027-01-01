import RadiusNoiseSum

/-! A uniform lower bound for the covariance on one even temporal line of the off-diagonal Wilson clover and its even susceptibility. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Noise
open Columns

variable {B : ℕ} (hn : 8 ≤ N) (per : N = 2*B) (bp : 0 ≤ β)

theorem translated (c : ℕ → ℝ) :
    Q β (train B c (center N)) = Q β (train B c (clover N)) := by
  have e : train B c (center N) = slide 2 4 (train B c (clover N)) := by
    simp only [train,atIndex,center,map_sum,map_smul,← slide_add,add_comm (4:ZMod N)]
  rw [e]
  exact invariant β _ _ _

include hn per bp

theorem time_floor (c : ℕ → ℝ) :
    floorCost * (∑ i ∈ range B, c i^2) ≤
      (max 1 β)^2 * Q β (∑ i ∈ range B, c i • slide 2 (2*(i:ZMod N)) (clover N)) := by
  have a : floorCost ≤ (max 1 β)^2 * Q β (error β hn) :=
    center_cost β hn (forecast_around β hn) bp
  have k := train_lower β hn per c
  rw [translated] at k
  rw [mul_comm floorCost]
  exact (mul_le_mul_of_nonneg_left a (sum_nonneg (fun _ _ => sq_nonneg _))).trans
    ((mul_left_comm _ _ _).le.trans (mul_le_mul_of_nonneg_left k (sq_nonneg _)))

theorem susceptibility :
    floorCost ≤ (max 1 β)^2 * chi β B 2 (clover N) := by
  have a := time_floor β hn per bp (fun _ => 1)
  simp only [one_smul,one_pow,sum_const,card_range,nsmul_eq_mul,mul_one] at a
  rw [chi,as_sum,← mul_div_assoc,le_div_iff₀ (by exact_mod_cast (show 0 < B by omega))]
  exact a

#print axioms translated
#print axioms time_floor
#print axioms susceptibility
end Noise
end ObliqueWilson.Time.Staple.Radius
