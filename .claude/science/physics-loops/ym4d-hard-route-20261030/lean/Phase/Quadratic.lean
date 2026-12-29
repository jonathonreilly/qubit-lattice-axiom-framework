import Mathlib

open Filter MeasureTheory
open scoped Topology

namespace Phase
noncomputable section

variable {I : Type*} [Fintype I]

def evalGram (A : I → I → ℂ) (z : I → ℂ) : ℝ :=
  (∑ i, ∑ j, star (z i) * (z j * A i j)).re

theorem gram_limit {A : ℕ → I → I → ℂ} {B : I → I → ℂ}
    (h : ∀ i j, Tendsto (fun n => A n i j) atTop (𝓝 (B i j)))
    {m : ℕ → ℕ} (hm : Tendsto m atTop atTop)
    {z : ℕ → I → ℂ} {x : I → ℂ} (hz : Tendsto z atTop (𝓝 x)) :
    Tendsto (fun n => evalGram (A (m n)) (z n)) atTop (𝓝 (evalGram B x)) := by
  suffices hh : Tendsto (fun n => ∑ i, ∑ j, star (z n i) * (z n j * A (m n) i j))
      atTop (𝓝 (∑ i, ∑ j, star (x i) * (x j * B i j))) from
    (Complex.continuous_re.tendsto _).comp hh
  apply tendsto_finsetSum
  intro i _
  apply tendsto_finsetSum
  intro j _
  have hx := tendsto_pi_nhds.mp hz
  exact (hx i).star.mul ((hx j).mul ((h i j).comp hm))

def corner (b : Bool) (z : Bool × I → ℂ) (i : I) := z (b,i)

def doubleGram (A : I → I → ℂ) (u : ℝ) (i j : Bool × I) : ℂ :=
  A i.2 j.2 * if i.1 = j.1 then (if i.1 then (u:ℂ) else 1) else 0

theorem double_form (A : I → I → ℂ) (u : ℝ) (z : Bool × I → ℂ) :
    evalGram (doubleGram A u) z =
      evalGram A (corner false z) + evalGram A (corner true z) * u := by
  simp only [evalGram,Fintype.sum_prod_type,Fintype.sum_bool,doubleGram,corner]
  simp only [Bool.false_eq_true,Bool.true_eq_false,if_true,if_false,mul_one,mul_zero,
    Finset.sum_const_zero,zero_add,add_zero,← mul_assoc,← Finset.sum_mul]
  rw [Complex.add_re,Complex.mul_re,Complex.ofReal_re,Complex.ofReal_im,mul_zero,sub_zero,add_comm]

theorem corner_ne {z : Bool × I → ℂ} (hz : z ≠ 0) :
    corner false z ≠ 0 ∨ corner true z ≠ 0 := by
  by_contra! hh
  apply hz
  funext ⟨b,i⟩
  cases b
  · exact congrFun hh.1 i
  · exact congrFun hh.2 i

#print axioms gram_limit
#print axioms double_form
#print axioms corner_ne
end
end Phase
