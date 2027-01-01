import Thermal.GaussianShift

namespace GapChain.Thermal
open Kernel Set
noncomputable section
variable {X I : Type*} [TopologicalSpace X] [CompactSpace X] [Fintype I] [DecidableEq I]

def correction (h : ℝ) (t : C(X, ℝ)) : C(X, ℝ) :=
  ⟨fun x => Real.exp (-h*t x - h^2/2),by fun_prop⟩

def shiftKernel (h : ℝ) (t : I → C(X, ℝ)) (j : I) :=
  copyDiff (correction h (t j)) (NormedSpace.exp (liftedScore h t j))

theorem shiftKernel_gram (h : ℝ) (t : I → C(X, ℝ)) (j : I) :
    shiftKernel h t j ∈ closure {p | FiniteGram p} :=
  copyDiff_gram _ (FiniteGram.sum _ _ fun i _ =>
    FiniteGram.atom (liftedCoord h t j i)).exp_mem_closure

theorem shiftKernel_eq (h : ℝ) (t : I → C(X, ℝ)) (j : I) (x y : X) :
    shiftKernel h t j (x,y) = Real.exp (coordDot t x y) *
      (2 - Real.exp (h*(t j x - t j y) - h^2/2) - Real.exp (h*(t j y - t j x) - h^2/2)) := by
  have ev (z) : NormedSpace.exp (liftedScore h t j) z = Real.exp (liftedScore h t j z) := by
    rw [Real.exp_eq_exp_ℝ]
    exact NormedSpace.map_exp (ContinuousMap.evalAlgHom ℝ ℝ z) (continuous_eval_const _) _
  unfold shiftKernel
  rw [copyDiff_apply]
  simp only [ev,liftedScore_apply,correction,ContinuousMap.coe_mk, Fin.val_zero,
    Fin.val_one, Nat.cast_zero,Nat.cast_one,mul_one,zero_mul,mul_zero,add_zero,zero_add]
  rw [mul_sub,mul_sub,mul_comm (Real.exp _) 2]
  simp only [← Real.exp_add]
  ring_nf

theorem exp_slope (z : ℝ) (hz : 0 ≤ z) : 2*z ≤ Real.exp z - Real.exp (-z) := by
  let f (x : ℝ) := Real.exp x - Real.exp (-x) - 2*x
  have hd (x : ℝ) : HasDerivAt f (Real.exp x - Real.exp (-x) * (-1) - 2) x := by
    simpa [f] using! ((Real.hasDerivAt_exp x).sub
      (hasDerivAt_id' x).neg.exp).sub ((hasDerivAt_id' x).const_mul 2)
  have hm : Monotone f := by
    apply monotone_of_hasDerivAt_nonneg hd
    intro x
    have he := sq_nonneg (Real.exp x - 1)
    apply nonneg_of_mul_nonneg_right _ (Real.exp_pos x)
    linarith only [he, show Real.exp (-x)*Real.exp x = 1 by
      rw [← Real.exp_add,neg_add_cancel,Real.exp_zero]]
  have hh := hm hz
  simp only [f,neg_zero,Real.exp_zero,mul_zero,sub_self] at hh
  linarith

theorem square_exp_add (d : ℝ) : 2 + d^2 ≤ Real.exp d + Real.exp (-d) := by
  have aux (z : ℝ) (hz : 0 ≤ z) : 2 + z^2 ≤ Real.exp z + Real.exp (-z) := by
    have hh := pow_le_pow_left₀ (by positivity) (exp_slope (z/2) (by positivity)) 2
    rw [sub_sq, sq (Real.exp _),sq (Real.exp _),mul_assoc 2,← Real.exp_add,← Real.exp_add,
      ← Real.exp_add,add_halves,add_neg_cancel,← neg_add,add_halves,Real.exp_zero] at hh
    linarith
  rcases le_total 0 d with hd|hd
  · exact aux d hd
  · simpa only [neg_neg,neg_sq,add_comm] using aux (-d) (by linarith)

theorem shiftKernel_bound (h : ℝ) (t : I → C(X, ℝ)) (j : I) (x y : X) :
    h^2 * Real.exp (-(h^2/2)) * ((t j x - t j y)^2 * Real.exp (coordDot t x y)) ≤
      h^2 * Real.exp (coordDot t x y) - shiftKernel h t j (x,y) := by
  have hh := square_exp_add (h*(t j x - t j y))
  rw [← mul_neg,neg_sub] at hh
  rw [shiftKernel_eq,sub_eq_add_neg (h*_ ) (h^2/2),sub_eq_add_neg (h*_ ) (h^2/2),
    Real.exp_add,Real.exp_add]
  have he := Real.add_one_le_exp (-(h^2/2))
  linarith only [mul_le_mul_of_nonneg_right hh
    (mul_pos (Real.exp_pos (coordDot t x y)) (Real.exp_pos (-(h^2/2)))).le,
    mul_le_mul_of_nonneg_right he (Real.exp_pos (coordDot t x y)).le]

#print axioms shiftKernel_gram
#print axioms shiftKernel_eq
#print axioms exp_slope
#print axioms square_exp_add
#print axioms shiftKernel_bound
end
end GapChain.Thermal
