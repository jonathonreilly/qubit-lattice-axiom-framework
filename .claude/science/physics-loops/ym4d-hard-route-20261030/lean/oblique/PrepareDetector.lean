import PrepareCayley

/-! Simultaneous bounded detection from an arbitrary finite family.
The bound only charges the adjoint columns, with no operator norm
factor. Write R for the inverse of 1 + ∑ Fᵢ Fᵢ*. -/

noncomputable section
open Filter Topology
open scoped InnerProductSpace
namespace StressCharge.Preparation

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
open ContinuousLinearMap
variable {ι : Type} [Fintype ι] (F : ι → Op H)

def gram : Op H := ∑ i, F i * adjoint (F i)

theorem gram_pair (x y : H) :
    ⟪gram F x,y⟫_ℂ = ∑ i, ⟪adjoint (F i) x,adjoint (F i) y⟫_ℂ := by
  simp only [gram,_root_.sum_apply,mul_apply_eq_comp,
    sum_inner,adjoint_inner_right]

theorem gram_herm : Herm (gram F) := by
  intro x y
  rw [gram_pair]
  simp only [gram,_root_.sum_apply,mul_apply_eq_comp,
    inner_sum,adjoint_inner_left]

omit [CompleteSpace H] in
theorem real_sq (x : H) : (⟪x,x⟫_ℂ).re = ‖x‖^2 := inner_self_eq_norm_sq (𝕜 := ℂ) x

theorem gram_cost (x : H) : (⟪gram F x,x⟫_ℂ).re = ∑ i, ‖adjoint (F i) x‖^2 := by
  simp only [gram_pair,Complex.re_sum,real_sq]

theorem gram_nonneg (x : H) : 0 ≤ (⟪gram F x,x⟫_ℂ).re := by
  rw [gram_cost]
  exact Finset.sum_nonneg fun _ _ => sq_nonneg _

theorem resolvent : ∃ R : Op H, (1 + gram F) * R = 1 ∧ R * (1 + gram F) = 1 := by
  have a : IsUnit (1 + gram F) := by
    apply ContinuousLinearMap.isUnit_of_forall_le_norm_inner_map _ (c := 1) (by norm_num)
    intro x
    refine le_trans ?_ (Complex.re_le_norm _)
    simp only [_root_.add_apply,one_apply_eq_self,inner_add_left,
      Complex.add_re,real_sq,NNReal.coe_one,mul_one]
    simpa using gram_nonneg F x
  obtain ⟨V,e⟩ := a
  rw [← e]
  exact ⟨↑V⁻¹,Units.mul_inv V,Units.inv_mul V⟩

variable {F} {R : Op H} (h : (1 + gram F) * R = 1)
include h

theorem resolve (x : H) : R x + gram F (R x) = x :=
  congrArg (fun A : Op H => A x) h

theorem residual (x : H) : (1 - R) x = gram F (R x) := by
  change x - R x = _
  exact sub_eq_of_eq_add' (resolve h x).symm

theorem residual_herm : Herm (1-R) := by
  intro x y
  have e : ⟪R x,y⟫_ℂ = ⟪x,R y⟫_ℂ := by
    calc
      _ = ⟪R x,R y + gram F (R y)⟫_ℂ := by rw [resolve h]
      _ = ⟪R x + gram F (R x),R y⟫_ℂ := by rw [inner_add_right,inner_add_left,gram_herm F _ _]
      _ = _ := by rw [resolve h]
  simp only [_root_.sub_apply,one_apply_eq_self,inner_sub_left,inner_sub_right,e]

theorem both_small (x : H) : ‖R x‖^2 + ‖(1-R) x‖^2 ≤ ‖x‖^2 := by
  rw [residual h]
  have e := norm_add_sq (𝕜 := ℂ) (gram F (R x)) (R x)
  rw [add_comm (gram F (R x)),resolve h] at e
  have m : 0 ≤ RCLike.re ⟪gram F (R x),R x⟫_ℂ := gram_nonneg F (R x)
  linarith

theorem residual_norm : ‖1-R‖ ≤ 1 ∧ ‖R‖ ≤ 1 := by
  constructor <;> apply ContinuousLinearMap.opNorm_le_bound _ zero_le_one <;> intro x <;>
    rw [one_mul] <;> nlinarith [both_small h x,sq_nonneg ‖R x‖,sq_nonneg ‖(1-R) x‖,
      norm_nonneg x]

theorem detector_price (x : H) :
    reading (1-R) x ≤ ∑ i, ‖adjoint (F i) x‖ ^ 2 := by
  let y := (1-R) x
  have a : y = gram F (R x) := residual h x
  have e : gram F x = y + gram F y := by
    change gram F x = y + gram F (x - R x)
    rw [map_sub,← a]
    abel
  have b : ⟪x,y⟫_ℂ = ⟪y,x⟫_ℂ := (residual_herm h x x).symm
  rw [← gram_cost,e,inner_add_left,gram_herm F y x,e,inner_add_right,
    ← gram_herm F y y]
  change (⟪x,y⟫_ℂ).re ≤ _
  rw [b,Complex.add_re,Complex.add_re]
  rw [real_sq]
  linarith [sq_nonneg ‖y‖,gram_nonneg F y]

theorem reject (i : ι) (x : H) : ‖R (F i x)‖ ≤ ‖x‖ := by
  let y := R (F i x)
  have e : (⟪F i x,y⟫_ℂ).re = ‖y‖^2 + ∑ j, ‖adjoint (F j) y‖^2 := by
    have k : F i x = y + gram F y := (resolve h _).symm
    rw [k,inner_add_left,Complex.add_re,gram_cost,real_sq]
  have a : ‖adjoint (F i) y‖^2 ≤ ∑ j, ‖adjoint (F j) y‖^2 :=
    Finset.single_le_sum (f := fun j => ‖adjoint (F j) y‖^2)
      (fun _ _ => sq_nonneg _) (Finset.mem_univ i)
  have b := (Complex.re_le_norm ⟪x,adjoint (F i) y⟫_ℂ).trans (norm_inner_le_norm _ _)
  rw [adjoint_inner_right,e] at b
  change ‖y‖ ≤ _
  nlinarith [sq_nonneg (‖x‖ - ‖adjoint (F i) y‖),norm_nonneg x]

#print axioms resolvent
#print axioms residual_herm
#print axioms residual_norm
#print axioms detector_price
#print axioms reject
end StressCharge.Preparation
