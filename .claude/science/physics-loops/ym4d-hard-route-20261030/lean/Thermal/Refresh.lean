import Mathlib

/-! Finite transfer which keeps a label with probability x
and otherwise draws from the uniform law. Counting measure. -/

namespace GapChain.Thermal
noncomputable section
open Matrix
variable {d : ℕ} {x : ℝ}

def refresh (d : ℕ) (x : ℝ) : Matrix (Fin (d+1)) (Fin (d+1)) ℝ :=
  Matrix.of fun i j => (if i=j then x else 0) + (1-x)/((d:ℝ)+1)

theorem refresh_entry (hx : 0 < x) (hu : x < 1) (i j : Fin (d+1)) :
    0 < refresh d x i j := by
  simp only [refresh,of_apply]
  have := sub_pos.mpr hu
  split <;> positivity

theorem refresh_symm (d : ℕ) (x : ℝ) : (refresh d x)ᵀ = refresh d x := by
  ext i j
  simp [refresh,eq_comm]

theorem refresh_sq (d : ℕ) (x : ℝ) : (refresh d x)^2 = refresh d (x^2) := by
  ext i j
  rw [sq,Matrix.mul_apply]
  simp only [refresh,of_apply,mul_add,add_mul,ite_mul,mul_ite,zero_mul,mul_zero,
    Finset.sum_add_distrib,Finset.sum_ite_eq,Finset.sum_ite_eq',Finset.mem_univ,if_true,
    Finset.sum_const,Finset.card_univ,Fintype.card_fin,nsmul_eq_mul,Nat.cast_add,Nat.cast_one]
  by_cases he : i=j <;> simp [he] <;> field_simp <;> ring

theorem refresh_pos (d : ℕ) (hx : 0 ≤ x) : (refresh d x).PosSemidef := by
  have hh := Matrix.posSemidef_conjTranspose_mul_self (refresh d (Real.sqrt x))
  rw [conjTranspose_eq_transpose_of_trivial,refresh_symm,← sq,refresh_sq,Real.sq_sqrt hx] at hh
  exact hh

theorem refresh_trace (d : ℕ) (x : ℝ) :
    (refresh d x).trace = 1 + (d:ℝ)*x := by
  simp [trace,refresh]
  field_simp
  ring

theorem refresh_four (d : ℕ) (x : ℝ) :
    (refresh d x)^4 = refresh d (x^4) := by
  rw [show 4=2*2 by decide,pow_mul,pow_mul,refresh_sq,refresh_sq]

theorem refresh_eight (d : ℕ) (x : ℝ) :
    (refresh d x)^8 = refresh d (x^8) := by
  rw [show 8=4*2 by decide,pow_mul,pow_mul,refresh_four,refresh_sq]

def refreshLaw (T : Matrix (Fin (d+1)) (Fin (d+1)) ℝ) (i j : Fin (d+1)) :=
  (T^2) i j ^ 2 / (T^4).trace

theorem refresh_marginal (d : ℕ) (x : ℝ) (i : Fin (d+1)) :
    (∑ j, refreshLaw (refresh d x) i j) = 1/((d:ℝ)+1) := by
  have he (j : Fin (d+1)) : ((refresh d x)^2) i j ^ 2 =
      ((refresh d x)^2) i j * ((refresh d x)^2) j i := by
    rw [refresh_sq,sq]
    exact congrArg (_ * ·) (congrArg (fun M => M j i) (refresh_symm d (x^2)))
  simp only [refreshLaw,← Finset.sum_div,he,← Matrix.mul_apply,← sq]
  change ((refresh d x ^ 2)^2) i i / (refresh d x ^ 4).trace = _
  rw [← pow_mul,show 2*2=4 by decide,refresh_four,refresh_trace]
  simp only [refresh,of_apply,if_true]
  field_simp
  ring

#print axioms refresh_entry
#print axioms refresh_symm
#print axioms refresh_sq
#print axioms refresh_pos
#print axioms refresh_trace
#print axioms refresh_four
#print axioms refresh_eight
#print axioms refresh_marginal
end
end GapChain.Thermal
