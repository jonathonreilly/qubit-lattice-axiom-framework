import Thermal.SixGraph

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable (u v : Slice sixBox)

def gaugeSum (g : Gauges sixBox) := ∑ e, mark u v e g

theorem continuous_gaugeSum : Continuous (gaugeSum u v) :=
  continuous_finsetSum _ fun e _ => mark_cont u v e

theorem mark_sign (a : Gauges sixBox) (e : LinkSix) (g : Gauges sixBox)
    (h : (a e.1 = centerMinus ∧ a (dest e) = 1) ∨
      (a e.1 = 1 ∧ a (dest e) = centerMinus)) :
    mark u v e (a*g) = -mark u v e g := by
  unfold dest at h
  rcases h with ⟨h₁,h₂⟩ | ⟨h₁,h₂⟩
  · simp [mark,gaugeAction,Pi.mul_apply,h₁,h₂,mul_assoc,halfTrace_centerMinus]
  · have he (a b : SU2) : a * (centerMinus * b) = centerMinus * (a*b) := by
      rw [← mul_assoc,flip_comm,mul_assoc]
    simp [mark,gaugeAction,Pi.mul_apply,h₁,h₂,flip_inv,flip_comm,mul_assoc,he,halfTrace_centerMinus]

theorem gaugeSum_flip :
    ∃ a : Gauges sixBox, ∀ g, gaugeSum u v (a*g) = -gaugeSum u v g := by
  classical
  let a : Gauges sixBox := fun x => if evenSite x then centerMinus else 1
  refine ⟨a,fun g => ?_⟩
  unfold gaugeSum
  rw [← Finset.sum_neg_distrib]
  refine Finset.sum_congr rfl fun e _ => mark_sign u v a e g ?_
  by_cases he : evenSite e.1
  · left
    simp [a,dest,opposite,he]
  · right
    simp [a,dest,opposite,he]

theorem pair_zero {e f : LinkSix} (he : e ≠ f) :
    (∫ g, mark u v e g * mark u v f g ∂gaugeHaar sixBox) = 0 := by
  have aux (i j : LinkSix) (x : EndSix) (hi : x ∈ endpoints i) (hj : x ∉ endpoints j) :
      (∫ g, mark u v i g * mark u v j g ∂gaugeHaar sixBox) = 0 := by
    let a : Gauges sixBox := fun z => if z = x then centerMinus else 1
    apply integral_eq_zero_of_mul_left_eq_neg (g := a)
    intro g
    have hh : mark u v i (a*g) = -mark u v i g := by
      apply mark_sign
      simp only [endpoints,Finset.mem_insert,Finset.mem_singleton] at hi
      rcases hi with rfl|rfl
      · exact Or.inl (by simp [a,dest_ne i])
      · exact Or.inr (by simp [a,Ne.symm (dest_ne i)])
    have hk : mark u v j (a*g) = mark u v j g := by
      simp only [endpoints,Finset.mem_insert,Finset.mem_singleton,not_or] at hj
      unfold dest at hj
      simp [mark,gaugeAction,a,Pi.mul_apply,Ne.symm hj.1,Ne.symm hj.2]
    rw [hh,hk,neg_mul]
  by_cases h : endpoints e ⊆ endpoints f
  · have hn : ¬ endpoints f ⊆ endpoints e :=
      fun hh => he (endpoints_inj (Finset.Subset.antisymm h hh))
    obtain ⟨x,hx,hx'⟩ := Finset.not_subset.mp hn
    simp_rw [mul_comm (mark u v e _)]
    exact aux f e x hx hx'
  obtain ⟨x,hx,hx'⟩ := Finset.not_subset.mp h
  exact aux e f x hx hx'

#print axioms continuous_gaugeSum
#print axioms mark_sign
#print axioms gaugeSum_flip
#print axioms pair_zero
end
end GapChain.Thermal
