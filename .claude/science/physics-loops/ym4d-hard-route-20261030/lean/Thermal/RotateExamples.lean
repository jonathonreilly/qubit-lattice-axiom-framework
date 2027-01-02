import Thermal.RotateCover

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {A : Type} {V n l : ℕ} {t : Finset A} {w : A → List (RotateIndex V × Bool)}

/-- An unbounded family of words can share a single marked link. -/
theorem rotate_common (i : RotateIndex V) (hi : ∀ a ∈ t, i ∈ (w a).map Prod.fst) :
    RotateCover 1 t w := by
  exact ⟨{i},fun _ => 1,by simp,fun a ha => by rw [Finset.sum_singleton,if_pos (hi a ha)]⟩

/-- Each word uses exactly l of the marks. Links outside the marks
do not enter the estimate. -/
theorem rotate_regular {s : Finset (RotateIndex V)} (hl : 0 < l)
    (hc : s.card ≤ n*l)
    (hk : ∀ a ∈ t, (s.filter fun i => i ∈ (w a).map Prod.fst).card = l) :
    RotateCover n t w := by
  have hp : (0:ℝ) < l := by exact_mod_cast hl
  refine ⟨s,fun _ => 1/l,?_,fun a ha => ?_⟩
  · rw [Finset.sum_const,nsmul_eq_mul,abs_of_pos (by positivity),← mul_div_assoc,
      mul_one,div_le_iff₀ hp]
    exact_mod_cast hc
  rw [← Finset.sum_filter,Finset.sum_const,hk a ha,nsmul_eq_mul,mul_one_div,div_self hp.ne']

theorem rotate_uniform {s : Finset (RotateIndex V)} (hl : 0 < l)
    (hc : s.card ≤ n*l) (hn : ∀ a ∈ t, ((w a).map Prod.fst).Nodup)
    (hd : ∀ a ∈ t, (w a).length = l)
    (hs : ∀ a ∈ t, ∀ i ∈ (w a).map Prod.fst, i ∈ s) :
    RotateCover n t w := by
  refine rotate_regular hl hc (fun a ha => ?_)
  have he : (s.filter fun i => i ∈ (w a).map Prod.fst) = ((w a).map Prod.fst).toFinset := by
    ext i
    simp only [Finset.mem_filter,List.mem_toFinset,and_iff_right_iff_imp]
    exact hs a ha i
  rw [he,List.toFinset_card_of_nodup (hn a ha),List.length_map,hd a ha]

#print axioms rotate_common
#print axioms rotate_regular
#print axioms rotate_uniform
end
end GapChain.Thermal
