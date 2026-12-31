import WilsonShearLocal

/-! The corrected observable has a uniform second moment. Scale
the two fourth-moment estimates in opposite directions. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Ward
open Information Information.Junction Overlap.Two
local notation "R" => Time.reflect (G:=G) (N:=N) 0
variable {B : ℕ} (per : N = 2*B) (d : Step) (j : Fin 3) (i : Fin 4)

variable (b : i = 1 ∨ i = 3)

theorem score_split (hi : i ≠ 2) (per : N = 2*B) (U : Field G N) :
    Wall.arm β d j B i U + Wall.arm β d j B i (R U) = d.y * score β j i U := by
  have n : 2 ≤ N := by have := NeZero.pos N; omega
  rw [Wall.together β d j hi per,mul_sub,hom β d j i n]
  ring

include per b
theorem score_cost (bp : 1 ≤ β) :
    (∫ U : Field G N, (score β j i U)^4 / β^2 ∂law G N β) ≤ 921600 := by
  have hi : i ≠ 2 := by rcases b with rfl|rfl <;> decide
  obtain ⟨u,p,q⟩ := Wall.chosen β bp
  have k := Wall.force_bound β u j hi per p (by linarith) q.le
  have e (U : Field G N) : (score β j i U)^4 / β^2 = 6400 *
      (Wall.arm β u j B i U + Wall.arm β u j B i (R U))^4 := by
    rw [score_split β u j i hi per,div_eq_iff (by positivity : β^2 ≠ 0)]
    linear_combination -(score β j i U)^4 * congrArg (· ^ 2) q
  simp_rw [e]
  rw [integral_const_mul]
  linarith only [k]

theorem high (bp : 1 ≤ β) : Q β (corrected β j i N) ≤ 1036802 := by
  let μ := law G N β
  let Z := corrected β j i N
  let X (U : Field G N) := (score β j i U)^4 / β^2
  let Y (U : Field G N) := β^2 * mag j i N U ^ 4
  have a : Integrable X μ :=
    (((score_cont β j i).pow 4).div_const _).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have h : Integrable Y μ := Wall.int4 β (mag j i N).continuous
  have s (x y z : ℝ) (hz : |z| ≤ 1) :
      (x*y+z)*(x*y+z) ≤ x^4 / β^2 + y^4 * β^2 + 2 := by
    have k : z^2 ≤ 1 := by nlinarith only [abs_le.mp hz]
    rw [← sub_le_iff_le_add,← sub_le_iff_le_add,le_div_iff₀ (by positivity : 0 < β^2)]
    linarith only [sq_nonneg (x^2 - β^2*y^2),sq_nonneg (β*(x*y-z)),
      mul_le_mul_of_nonneg_left k (sq_nonneg β)]
  have e (U : Field G N) : Z U * Z U ≤ X U + Y U + 2 := by
    unfold Y
    rw [mul_comm (β^2)]
    exact s _ _ _ (slope_le j i U)
  have v : Integrable (fun U => X U + Y U) μ := a.add h
  have r := integral_mono (mul_int μ Z Z) (v.add (integrable_const 2)) (fun U => e U)
  simp only [Pi.add_apply] at r
  rw [integral_add v (integrable_const 2),integral_add a h,integral_const,probReal_univ,one_smul] at r
  have y : (∫ U, Y U ∂μ) ≤ 115200 := Wall.component_bound β j per (Or.inl rfl) b bp
  have x : (∫ U, X U ∂μ) ≤ 921600 := score_cost β per j i b bp
  exact r.trans (by linarith only [x,y])

theorem cost (bp : 0 ≤ β) : Q β (corrected β j i N) ≤ 1036802 := by
  rcases le_total 1 β with h|h
  · exact high β per j i b h
  let Z := corrected β j i N
  have n : 2 ≤ N := by have := NeZero.pos N; omega
  have a (U : Field G N) : |Z U| ≤ 161 := by
    have k := (Tangent.bounds unit j (by exact zero_lt_one) i 0 U n).1
    have t : |score β j i U| ≤ 160 := by
      have z : |Tangent.change unit j i 0 U true - Tangent.change unit j i 0 U false| ≤ 320 := by
        rw [abs_le]
        constructor <;> linarith only [abs_le.mp (k true),abs_le.mp (k false),show unit.y = 1 from rfl]
      rw [score,abs_div,abs_mul,abs_of_nonneg bp,abs_of_pos (by norm_num : (0:ℝ) < 2)]
      linarith only [mul_le_mul_of_nonneg_left z bp,h]
    apply (abs_add_le (score β j i U * mag j i N U) (slope j i N U)).trans
    rw [abs_mul]
    linarith only [mul_le_mul t (mag_le j i U) (abs_nonneg _) (by norm_num),slope_le j i U]
  have g (U) : Z U * Z U ≤ 1036802 := by nlinarith only [abs_le.mp (a U)]
  have v := integral_mono (mul_int (law G N β) Z Z) (integrable_const 1036802) g
  rw [integral_const,probReal_univ,one_smul] at v
  exact v

#print axioms score_cost
#print axioms cost
end Ward
end ObliqueWilson.Time.Shear
