import Thermal.Difference

/-! A small initial segment and a large endpoint force a positive derivative. -/

open Set
open scoped ContDiff

noncomputable section
namespace GapChain.Thermal

def level (k : ℕ) : ℝ := (1/16 : ℝ) ^ k

theorem level_pos (k : ℕ) : 0 < level k := by unfold level; positivity

theorem level_anti : StrictAnti level :=
  pow_right_strictAnti₀ (by norm_num) (by norm_num)

theorem mesh_rise {f : ℝ → ℝ} {x h : ℝ} {k : ℕ} (hk : 0 < k)
    (hs : ∀ i : ℕ, i ≤ k → |f (x + i * h)| ≤ level (2*k))
    (hb : level k ≤ f (x + ((2*k : ℕ) : ℝ) * h)) :
    ∃ j : ℕ, j ≤ k ∧ (1/128 : ℝ)^k < delta f h k (x + j * h) := by
  by_contra! hn
  have ht : ∀ j : ℕ, j + k ≤ 2*k →
      delta f h k (x + j * h) ≤ 2 ^ k * level (2*k) := by
    intro j hj
    refine (hn j (by omega)).trans ?_
    unfold level
    rw [pow_mul, ← mul_pow]
    norm_num
  have hu := propagate (level_pos _).le hs ht (2*k) 0 (by omega) (by omega)
  simp only [delta, pow_zero, one_mul] at hu
  have hm := hb.trans hu
  unfold level at hm
  rw [pow_mul, pow_mul, ← mul_pow] at hm
  exact (pow_lt_pow_left₀ (by norm_num) (by norm_num) hk.ne').not_ge hm

theorem peak {f : ℝ → ℝ} (hf : ContDiff ℝ ∞ f) {a b R : ℝ}
    (hab : a < b) (hr : b - a ≤ R) {k : ℕ} (hk : 0 < k)
    (hs : ∀ y ∈ Icc (a - (b-a)) a, |f y| ≤ level (2*k)) (hb : level k ≤ f b) :
    ∃ y ∈ Icc (a - (b-a)) b, ((k : ℝ) / (128*R))^k < iteratedDeriv k f y := by
  let x := a - (b-a)
  let h := (b-a) / (k : ℝ)
  have hk' : 0 < (k : ℝ) := by exact_mod_cast hk
  have hh : 0 < h := div_pos (sub_pos.mpr hab) hk'
  have hR : 0 < R := lt_of_lt_of_le (sub_pos.mpr hab) hr
  have he : (k : ℝ) * h = b-a := mul_div_cancel₀ _ hk'.ne'
  have hs' : ∀ i : ℕ, i ≤ k → |f (x + i * h)| ≤ level (2*k) := by
    intro i hi
    apply hs
    change x ≤ _ ∧ _ ≤ a
    have hi' : (i : ℝ) * h ≤ k * h :=
      mul_le_mul_of_nonneg_right (by exact_mod_cast hi) hh.le
    dsimp [x]
    constructor
    · exact le_add_of_nonneg_right (by positivity)
    · linarith
  have hent : x + ((2*k : ℕ) : ℝ) * h = b := by dsimp [x]; push_cast; linarith
  obtain ⟨j, hj, hd⟩ := mesh_rise hk hs' (hent.symm ▸ hb : level k ≤ f (x + ((2*k : ℕ) : ℝ) * h))
  obtain ⟨y, ⟨hy, hy'⟩, hv⟩ := delta_value hf hh k (x + j * h)
  have hj' : (j : ℝ) * h ≤ k * h :=
    mul_le_mul_of_nonneg_right (by exact_mod_cast hj) hh.le
  refine ⟨y, ⟨(le_add_of_nonneg_right (by positivity)).trans hy, ?_⟩, ?_⟩
  · dsimp [x] at hy'
    linarith
  rw [hv] at hd
  apply lt_of_mul_lt_mul_left _ (pow_pos hh k).le
  rw [← mul_pow]
  apply lt_of_le_of_lt _ hd
  apply pow_le_pow_left₀ (by positivity)
  rw [← mul_div_assoc, mul_comm h, he, div_le_div_iff₀ (by positivity) (by norm_num)]
  linarith

#print axioms level_pos
#print axioms level_anti
#print axioms mesh_rise
#print axioms peak

end GapChain.Thermal
end
