import RadiusPinProduct

/-! Allow either chosen direction in the Wilson change of variables. The product of opposite likelihood ratios is bounded below. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Pin
open Overlap.Two Tangent Spatial.Spin Information.Junction Columns

variable (d : Step) (i : Fin 3) (x : Site N) (a : Fin 4)

def turn (s : Bool) : Field G N → Field G N := changeLinks (moveLeg d i a s) x
def factor (s : Bool) := Junction.relative ct β (moveLeg d i a s) x

omit [NeZero N] in
theorem turn_cont (s : Bool) : Continuous (turn d i x a s) := change_cont _ _

theorem factor_pos (s : Bool) (U : Field G N) : 0 < factor β d i x a s U := by
  rw [factor,weight_ratio]
  exact Real.exp_pos _

theorem factor_product (bp : 0 ≤ β) (dy : 0 < d.y) (fit : 80 * β * d.y^2 ≤ 1)
    (hn : 2 ≤ N) (U : Field G N) (s : Bool) :
    1/9 ≤ factor β d i x a s U * factor β d i x a (!s) U := by
  have e : 1/9 ≤ Real.exp (-2) := by
    rw [Real.exp_neg,← one_div,show (2:ℝ)=1+1 by norm_num,Real.exp_add]
    apply one_div_le_one_div_of_le (by positivity)
    nlinarith only [Real.exp_one_lt_d9,Real.exp_pos 1]
  rw [factor,factor,weight_ratio,weight_ratio,← Real.exp_add,← mul_add]
  apply e.trans
  apply Real.exp_le_exp.mpr
  have h := (abs_le.mp (Tangent.bounds d i dy a x U hn).2).1
  cases s <;> simp only [Bool.not_true,Bool.not_false] <;>
    linarith only [mul_le_mul_of_nonneg_left h bp,fit]

theorem factor_pay (bp : 0 ≤ β) (dy : 0 < d.y) (fit : 80 * β * d.y^2 ≤ 1)
    (hn : 2 ≤ N) (U : Field G N) (s : Bool) {t : ℝ} (tp : 0 < t) :
    1 ≤ 9*t * factor β d i x a s U + (1/t) * factor β d i x a (!s) U := by
  have k := factor_product β d i x a bp dy fit hn U s
  let l := 9*t * factor β d i x a s U
  let r := (1/t) * factor β d i x a (!s) U
  have p : 0 < l := mul_pos (by positivity) (factor_pos _ _ _ _ _ _ _)
  have q : 0 < r := mul_pos (by positivity) (factor_pos _ _ _ _ _ _ _)
  have b : 1 ≤ l*r := by
    unfold l r
    rw [mul_mul_mul_comm,mul_one_div, mul_div_cancel_right₀ _ tp.ne']
    linarith only [k]
  change 1 ≤ l+r
  nlinarith only [b,sq_nonneg (l-r),p,q]


#print axioms turn_cont
#print axioms factor_pos
#print axioms factor_product
#print axioms factor_pay
end Pin
end ObliqueWilson.Time.Staple.Radius
