import Thermal.StripCost

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

def stripWeight (a b d : ℝ) : StripIndex R → ℝ
  | .inl _ => a
  | .inr (.inl _) => b
  | .inr (.inr _) => d

def rowSum (c : StripIndex R → StripIndex R → ℝ) (u : StripIndex R → ℝ)
    (i : StripIndex R) := ∑ j, c i j * u j

theorem strip_middle {β a b d r s : ℝ} {c : Edge R → Edge R → ℝ}
    (hb : 0 ≤ β) (ha : 0 ≤ a) (hc : ∀ i, ∑ j, c i j ≤ s)
    (h : (s + 12*β)*a + β*b + r*d ≤ a) (i : Edge R) :
    rowSum (stripCost β r c) (stripWeight a b d) (.inl i) ≤ a := by
  unfold rowSum
  simp only [Fintype.sum_sum_type,stripCost,stripWeight,ite_mul,zero_mul,
    Finset.sum_ite_eq,Finset.mem_univ,if_true,Fintype.sum_unique]
  rw [← Finset.sum_mul,Finset.sum_add_distrib,← Finset.mul_sum]
  have hu := add_le_add (hc i) (mul_le_mul_of_nonneg_left (shared_row i) hb)
  linarith only [h,mul_le_mul_of_nonneg_right hu ha]

theorem strip_end (β a b d r : ℝ) (c : Edge R → Edge R → ℝ) (i : Edge R) :
    rowSum (stripCost β r c) (stripWeight a b d) (.inr (.inl i)) = β*a := by
  simp [rowSum,Fintype.sum_sum_type,stripCost,stripWeight,ite_mul]

theorem strip_visible {a b : ℝ} (ha : 0 ≤ a)
    {e : StripIndex R → StripIndex R → ℝ} (he : ∀ i j, 0 ≤ e i j)
    (i : StripIndex R) :
    (∑ j, e i (.inr (.inl j))) * b ≤ rowSum e (stripWeight a b 0) i ∧
      e i (.inr (.inr ())) ≤ rowSum e (stripWeight a 0 1) i := by
  have hp : 0 ≤ ∑ j, e i (.inl j) * a :=
    Finset.sum_nonneg fun j _ => mul_nonneg (he ..) ha
  simp only [rowSum,Fintype.sum_sum_type,stripWeight,Fintype.sum_unique,
    mul_zero,mul_one,Finset.sum_const_zero,zero_add,add_zero,Finset.sum_mul]
  exact ⟨le_add_of_nonneg_left hp,le_add_of_nonneg_left hp⟩

theorem middle_valid {β a b d r s : ℝ} {c : Edge R → Edge R → ℝ}
    (hb : 0 ≤ β) (ha : 0 ≤ a) (hc : ∀ i, ∑ j, c i j ≤ s)
    (h : (s + 12*β)*a + β*b + r*d ≤ a) :
    ∀ k ∈ middleList R, rowSum (stripCost β r c) (stripWeight a b d) k ≤ stripWeight a b d k := by
  intro k hk
  obtain ⟨i,_,rfl⟩ := List.mem_map.mp hk
  exact strip_middle hb ha hc h i

#print axioms strip_middle
#print axioms strip_end
#print axioms strip_visible
#print axioms middle_valid
end
end GapChain.Thermal
