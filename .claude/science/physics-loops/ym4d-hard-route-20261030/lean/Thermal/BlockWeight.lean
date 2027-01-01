import Thermal.BlockExit

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box} {I : Type*} [Fintype I] [DecidableEq I] {β : ℝ}

theorem site_block_rows (hv : R.Valid) (hb : 0 ≤ β) (s t : ℕ) (x z : Slice R)
    (p : Vertex R → I) {c : I → I → ℝ}
    (h : cutCosts (byStart p) (sliceBridge β s t x z) c)
    (a : I) (ha : ∃ y, p y = a) (hm : missesPlane p a) :
    2*β ≤ ∑ b ∈ Finset.univ.erase a, c a b := by
  obtain ⟨i,he,hi⟩ := block_exit p a ha hm
  rw [← he]
  exact cut_row hv hb s t x z h i hi

theorem site_block_weight (hv : R.Valid) (hb : 0 ≤ β) (s t : ℕ) (x z : Slice R)
    (p : Vertex R → I) (hp : Function.Surjective p) (hm : ∀ a, missesPlane p a)
    {c : I → I → ℝ} (h : cutCosts (byStart p) (sliceBridge β s t x z) c)
    (u : I → ℝ) (hu : ∀ i, 0 < u i) :
    ∃ a, 2*β*u a ≤ ∑ b ∈ Finset.univ.erase a, c a b * u b := by
  obtain ⟨v⟩ := has_vertex hv
  obtain ⟨a,_,ha⟩ := Finset.exists_min_image Finset.univ u ⟨p v,Finset.mem_univ _⟩
  have he := site_block_rows hv hb s t x z p h a (hp a) (hm a)
  refine ⟨a,(mul_le_mul_of_nonneg_right he (hu a).le).trans ?_⟩
  rw [Finset.sum_mul]
  refine Finset.sum_le_sum fun b hmem => mul_le_mul_of_nonneg_left (ha b (Finset.mem_univ _)) ?_
  obtain ⟨i,hi,_⟩ := block_exit p a (hp a) (hm a)
  have hn : b ≠ byStart p i := by rw [hi]; exact (Finset.mem_erase.mp hmem).1
  have h₀ := h i b hn 1 1 (fun _ _ => rfl)
  rw [hi] at h₀
  linarith only [h₀]

#print axioms site_block_rows
#print axioms site_block_weight
end
end GapChain.Thermal
