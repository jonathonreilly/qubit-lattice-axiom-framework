import Thermal.LiftBlockWindow

namespace GapChain.Thermal
open Wilson
noncomputable section
variable {N : Sides} {β : ℝ} {k : ℕ} {A : Plaquettes N} {f : C(Config N,ℝ)}

theorem local_block_le (β : ℝ) (k : ℕ) (A : Plaquettes N) (f : C(Config N,ℝ)) (U V : Config N) :
    localBlock β k A f U ≤ upperBlock β k A f (pasteBlock k A U V) := by
  have h := (blockValues β k A f U).norm_coe_le_norm V
  rw [Real.norm_eq_abs] at h
  have he : 1 - upperBlock β k A f (pasteBlock k A U V) ≤ ‖blockValues β k A f U‖ :=
    (le_max_right (0:ℝ) _).trans ((le_abs_self _).trans h)
  unfold localBlock
  linarith only [he]

theorem local_block_ge {a : ℝ} (ha : a ≤ 1) {U : Config N}
    (h : ∀ V, a ≤ upperBlock β k A f (pasteBlock k A U V)) :
    a ≤ localBlock β k A f U := by
  unfold localBlock
  apply le_sub_iff_add_le.mpr
  rw [add_comm,← le_sub_iff_add_le]
  apply ((blockValues β k A f U).norm_le (sub_nonneg.mpr ha)).mpr
  intro V
  rw [Real.norm_eq_abs]
  change |max 0 (1 - upperBlock β k A f (pasteBlock k A U V))| ≤ _
  rw [abs_of_nonneg (le_max_left _ _)]
  exact max_le (sub_nonneg.mpr ha) (sub_le_sub_left (h V) 1)

theorem block_mean_bound (β : ℝ) {g : Config N → ℝ} (hg : ∀ X, |g X| ≤ 1) (U : Config N) :
    |liftMean β g U| ≤ 1 := by
  rw [liftMean,abs_div,abs_of_pos (lift_mass_pos β U),div_le_iff₀ (lift_mass_pos β U),one_mul]
  refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun c _ => ?_)
  have h : 0 < density β (liftBy c U) := Real.exp_pos _
  rw [abs_mul,abs_of_pos h]
  exact mul_le_of_le_one_right h.le (hg _)

theorem local_block_bound (β : ℝ) (k : ℕ) (A : Plaquettes N) (hf : ∀ X, |f X| ≤ 1)
    (U : Config N) : |localBlock β k A f U| ≤ 1 := by
  refine abs_le.mpr ⟨local_block_ge (by norm_num) (fun V => ?_),
    sub_le_self _ (norm_nonneg _)⟩
  exact ((abs_le.mp (block_mean_bound β hf (pasteBlock k A U V))).1).trans
    (le_add_of_nonneg_right (div_nonneg (block_bound_nonneg ..) (by norm_num)))

theorem local_block_error (hb : 64 ≤ β) (hk : 0 < k) (hn : ∀ i, k ≤ N i)
    (hf : seesBlock A f) (hf' : ∀ X, |f X| ≤ 1) (U : Config N) :
    |liftMean β f U - localBlock β k A f U| ≤ blockBound β k A U / 2 := by
  have hh : liftMean β f U - blockBound β k A U / 2 ≤ localBlock β k A f U := by
    apply local_block_ge ((sub_le_self _ (div_nonneg (block_bound_nonneg ..) (by norm_num))).trans
      (abs_le.mp (block_mean_bound β hf' U)).2)
    intro V
    have ht := block_compare hb hk hn hf hf' (g := fun _ => 1) (fun _ _ _ => rfl)
      (fun _ => by norm_num) (paste_match k A U V)
    have ho : liftMean β (fun _ => 1) U = 1 := by
      simp only [liftMean,mul_one]
      exact div_self (lift_mass_pos β U).ne'
    simp only [ho,mul_one] at ht
    unfold upperBlock blockBound
    linarith only [(abs_le.mp ht).2]
  have ht := local_block_le β k A f U U
  rw [show pasteBlock k A U U = U by funext e; simp [pasteBlock],upperBlock] at ht
  exact abs_le.mpr ⟨by linarith only [ht],by linarith only [hh]⟩

#print axioms local_block_le
#print axioms local_block_ge
#print axioms block_mean_bound
#print axioms local_block_bound
#print axioms local_block_error
end
end GapChain.Thermal
