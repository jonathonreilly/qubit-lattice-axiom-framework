import RadiusWallContrast

/-! Bound the remainder after extracting the signed trace part, with its exact coupling dependence. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Surface
open Overlap.Two Ward LinkMirror

variable (U : Field G N) (j : Fin 3) (i : Fin 4) (hn : 2 ≤ N)
  (bp : 0 ≤ β) (b : i = 1 ∨ i = 3)

omit [NeZero N] in
theorem magnetic (b : i = 1 ∨ i = 3) :
    |mag j i N U| ≤ defect U ∧ |mag j i N (Ward.mirror i U)| ≤ defect U := by
  simp only [Ward.mag,ContinuousMap.coe_mk,Wall.component,Wall.impulse,reversed_trace i b,
    Bool.not_false,Bool.not_true,abs_le]
  constructor <;> constructor <;>
    linarith only [abs_le.mp (small_im U i true true b j),abs_le.mp (small_im U i true false b j),
      abs_le.mp (small_im U i false true b j),abs_le.mp (small_im U i false false b j)]

include hn bp
theorem ray_control :
    |ray β j i N U - slope j i N U| ≤ 162 * β * |mag j i N U| := by
  have k := (Tangent.bounds Ward.unit j (by exact zero_lt_one) i 0 U hn).1
  have t : |Ward.score β j i U| ≤ 160*β := by
    have z : |Tangent.change Ward.unit j i 0 U true - Tangent.change Ward.unit j i 0 U false| ≤ 320 := by
      rw [abs_le]
      constructor <;> linarith only [abs_le.mp (k true),abs_le.mp (k false),show Ward.unit.y = 1 from rfl]
    rw [Ward.score,abs_div,abs_mul,abs_of_nonneg bp,abs_of_pos (by norm_num : (0:ℝ) < 2)]
    linarith only [mul_le_mul_of_nonneg_left z bp]
  have v : |Wall.impulse j 2 i true U| ≤ 2 :=
    ((abs_sub _ _).trans (add_le_add (Response.bound _ _) (Response.bound _ _))).trans_eq
      (by norm_num)
  rw [ray_value,add_sub_cancel_right,abs_mul]
  apply mul_le_mul_of_nonneg_right _ (abs_nonneg _)
  apply (abs_add_le _ _).trans
  rw [abs_mul,abs_of_nonneg bp]
  linarith only [t,mul_le_mul_of_nonneg_left v bp]

include b in
theorem both_control :
    |both β j i N U - (splitAt i true U + splitAt i false U)/4| ≤
      324 * β * defect U := by
  have a : i ≠ 0 := by rcases b with rfl|rfl <;> decide
  obtain ⟨h,g⟩ := magnetic U j i b
  have k := (ray_control β U j i hn bp).trans (mul_le_mul_of_nonneg_left h (by positivity))
  have r := (ray_control β (Ward.mirror i U) j i hn bp).trans
    (mul_le_mul_of_nonneg_left g (by positivity))
  rw [slope_trace j i hn a] at k
  rw [slope_back j i hn b] at r
  rw [both_value,abs_le]
  constructor <;> linarith only [abs_le.mp k,abs_le.mp r]

#print axioms magnetic
#print axioms ray_control
#print axioms both_control
end Surface
end ObliqueWilson.Time.Staple.Radius
