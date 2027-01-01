import Thermal.WordChange

namespace GapChain.Thermal
open Kernel Filter Topology
noncomputable section
variable {X I J : Type*} [TopologicalSpace X] [CompactSpace X]

theorem gram_product {A B : PairFn X} (ha : A ∈ closure {q | FiniteGram q})
    (hb : B ∈ closure {q | FiniteGram q}) : A*B ∈ closure {q | FiniteGram q} := by
  have h : (A,B) ∈ closure ({C | FiniteGram C} ×ˢ {D : PairFn X | FiniteGram D}) := by
    rw [closure_prod_eq]
    exact ⟨ha,hb⟩
  have hc : Continuous (fun p : PairFn X × PairFn X => p.1*p.2) := by fun_prop
  refine (isClosed_closure.preimage hc).closure_subset_iff.mpr ?_ h
  rintro ⟨C,D⟩ ⟨hC,hD⟩
  exact subset_closure (FiniteGram.mul hC hD)

variable [Fintype I] [Fintype J] [DecidableEq I] [DecidableEq J] [Nonempty J]

theorem word_gram_bound {a : ℝ} (ha : 0 < a) (v : I → J → C(X,ℝ))
    (c : (I → J) → ℝ) (f : C(X,ℝ)) (hf : ∀ x, readWord c (rawValue v x) = f x)
    (hc : ∀ x r, |readWord c (withChanges (rawValue v x) r)| ≤ 1)
    {K B : PairFn X} (hB : B ∈ closure {q | FiniteGram q})
    (hp : ∀ z, 0 ≤ K z) (he : K = B * wordWeight a v) :
    ∃ G ∈ closure {q | FiniteGram q}, ∀ x y, G (x,y) ≤
      ((1+Fintype.card J * a⁻¹)^Fintype.card I - 1 - (f x - f y)^2) * K (x,y) := by
  refine ⟨_,gram_product hB (wordForm_gram ha v c f),fun x y => ?_⟩
  have hh := charge_bound ha _ _ c (hc x) (hc y)
  rw [hf,hf] at hh
  rw [ContinuousMap.mul_apply,wordForm_eval a v c f hf,← mul_assoc,
    ← ContinuousMap.mul_apply,← he,mul_comm _ (K _)]
  apply mul_le_mul_of_nonneg_left _ (hp _)
  linarith only [hh]

#print axioms gram_product
#print axioms word_gram_bound
end
end GapChain.Thermal
