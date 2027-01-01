import RadiusPressurePoint

/-! A doubling estimate for the scalar partition integral, uniform for all nonnegative couplings. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Line
open Overlap.Two Tube

attribute [local instance] haar_prob

theorem translated (x : G.Carrier) : Integrable (fun t => oneWeight β (x*t)) (haar G) :=
  finite_one ((oneWeight_cont β).comp (continuous_const.mul continuous_id))

theorem twin_integral (d : Response.Step) :
    (∫ t, ∑ i, twin β d i t ∂haar G) = 6 * I β := by
  have c (i : Fin 3) (_ : i ∈ univ) : Integrable (twin β d i) (haar G) :=
    (translated β _).add (translated β _)
  have e (i : Fin 3) : (∫ t, twin β d i t ∂haar G) = I β + I β := by
    unfold twin
    rw [integral_add (translated β _) (translated β _),left_one,left_one]
  rw [integral_finsetSum _ c]
  simp_rw [e]
  rw [Fin.sum_univ_three]
  ring

theorem pressure_one (bp : 0 ≤ β) :
    (∫ t, β * defect t * oneWeight β t ∂haar G) ≤ 97 * I β := by
  have c : Integrable (fun t => β * defect t * oneWeight β t) (haar G) :=
    finite_one ((continuous_const.mul (continuous_const.sub ct)).mul (oneWeight_cont β))
  rcases le_total 1 β with big|small
  · obtain ⟨d,a,b⟩ := pressure_step β big
    have i : Integrable (fun t => ∑ j, twin β d j t) (haar G) :=
      integrable_finsetSum _ (fun j _ => (translated β _).add (translated β _))
    have h := integral_mono c ((i.const_mul _).add (translated β _)) (pressure_point β bp d a b)
    simp only [Pi.add_apply] at h
    rw [integral_add (i.const_mul _) (translated β _),integral_const_mul,
      twin_integral,left_one] at h
    linarith
  have h : ∀ t, β * defect t * oneWeight β t ≤ 97 * oneWeight β t := by
    intro t
    exact mul_le_mul_of_nonneg_right
      ((mul_le_mul small (defect_bound t).2 (defect_bound t).1 one_pos.le).trans (by norm_num))
        (Real.exp_pos _).le
  rw [I,← integral_const_mul]
  exact integral_mono c ((finite_one (oneWeight_cont β)).const_mul _) h

theorem double_I (bp : 0 ≤ β) :
    I β ≤ Real.exp 97 * I (2*β) := by
  let ν := haar G
  let f := fun t => β * defect t * oneWeight β t
  have c : Integrable f ν :=
    finite_one ((continuous_const.mul (continuous_const.sub ct)).mul (oneWeight_cont β))
  have i := finite_one (oneWeight_cont β)
  have j := finite_one (oneWeight_cont (2*β))
  have e (t) : 98 * oneWeight β t - f t ≤ Real.exp 97 * oneWeight (2*β) t := by
    have h := mul_le_mul_of_nonneg_right (Real.add_one_le_exp (97-β*defect t))
      (show 0 ≤ oneWeight β t from (Real.exp_pos _).le)
    have w : Real.exp (97-β*defect t) * oneWeight β t = Real.exp 97 * oneWeight (2*β) t := by
      rw [oneWeight,oneWeight,← Real.exp_add,← Real.exp_add]
      congr 1
      ring
    rw [w] at h
    unfold f
    linarith only [h]
  have u := integral_mono ((i.const_mul _).sub c) (j.const_mul _) e
  simp only [Pi.sub_apply] at u
  rw [integral_sub (i.const_mul _) c,integral_const_mul,integral_const_mul] at u
  have a := pressure_one β bp
  unfold f at u
  unfold I at a ⊢
  linarith only [u,a]


#print axioms twin_integral
#print axioms pressure_one
#print axioms double_I
end Line
end ObliqueWilson.Time.Staple.Radius
