import Line
import Tail

/-! A scalar comparison for the separated tests. This is a kernel
calculation. It makes no assumption that these are Wilson moments. -/

open Filter
open scoped Topology

namespace Excitation
noncomputable section

def sample (x : Fin 3 → ℝ) (k : ℕ) : ℝ :=
  1 / (((k:ℝ)+1)*(k+2) + (x 0 ^ 2 + x 1 ^ 2 + x 2 ^ 2)/4)

theorem sample_zero : sample 0 = slow := by
  ext k
  simp [sample,slow]

theorem sample_bound {a : ℤ → Fin 3 → ℝ} {D : ℝ} (hD : 0 < D) (ha : Spaced a D)
    {i j : ℤ} (hij : i ≠ j) (k : ℕ) :
    |sample (a j - a i) k| ≤ 4 * (D^2)⁻¹ * weight (j-i) := by
  let x := a j - a i
  have hn : 0 < |((j-i:ℤ):ℝ)| := abs_pos.mpr (by exact_mod_cast sub_ne_zero.mpr hij.symm)
  have he := pow_le_pow_left₀ (mul_nonneg hD.le hn.le) (ha i j) 2
  have hp := sq_pos_of_pos (mul_pos hD hn)
  let d := ((k:ℝ)+1)*(k+2) + (x 0 ^ 2 + x 1 ^ 2 + x 2 ^ 2)/4
  have hd : 0 < d := by unfold d; positivity
  have hl : (D * |((j-i:ℤ):ℝ)|)^2 ≤ 4 * d := by
    apply he.trans
    rw [sq_abs]
    change x 0 ^ 2 ≤ 4 * d
    unfold d
    nlinarith only [sq_nonneg (x 1),sq_nonneg (x 2),
      show 0 ≤ ((k:ℝ)+1)*(k+2) by positivity]
  change |1/d| ≤ _
  rw [abs_of_pos (by positivity : 0 < 1/d)]
  have hn' : 1/d ≤ 4/(D * |((j-i:ℤ):ℝ)|)^2 :=
    (div_le_div_iff₀ hd hp).mpr (by rwa [one_mul])
  simpa only [weight,mul_pow,sq_abs,div_eq_mul_inv,mul_inv,mul_assoc] using hn'

theorem sample_diff_bound {a : ℤ → Fin 3 → ℝ} {D : ℝ} (hD : 0 < D) (ha : Spaced a D)
    {i j : ℤ} (hij : i ≠ j) (k : ℕ) :
    |diff (sample (a j - a i)) k| ≤ 16 * (D^2)⁻¹ * weight (j-i) := by
  have h := sample_bound hD ha hij
  have h₀ := abs_le.mp (h k)
  have h₁ := abs_le.mp (h (k+1))
  have h₂ := abs_le.mp (h (k+2))
  unfold diff
  apply abs_le.mpr
  constructor <;> linarith

def sampleSum (a : ℤ → Fin 3 → ℝ) (s : Finset ℤ) (c : ℤ → ℂ) (k : ℕ) :=
  ∑ i ∈ s, ∑ j ∈ s, (star (c i) * c j).re * diff (sample (a j - a i)) k

theorem sample_gram {a : ℤ → Fin 3 → ℝ} {D : ℝ} (hD : 0 < D) (ha : Spaced a D)
    (s : Finset ℤ) (c : ℤ → ℂ) (k : ℕ) :
    |sampleSum a s c k - diff slow k * energy s c| ≤ 16 * (D^2)⁻¹ * cost * energy s c := by
  unfold sampleSum
  refine deviation s c _ (b := 16 * (D^2)⁻¹) (by positivity) (fun i => ?_) (fun i j hij => ?_)
  · rw [sub_self,sample_zero,mul_comm]
    have he : (star (c i) * c i).re = ‖c i‖ ^ 2 := by
      change ((starRingEnd ℂ) (c i) * c i).re = _
      rw [Complex.sq_norm,Complex.mul_re,Complex.conj_re,Complex.conj_im,Complex.normSq_apply]
      ring
    rw [he]
  · rw [abs_mul]
    have he := Complex.abs_re_le_norm (star (c i) * c j)
    rw [norm_mul,norm_star] at he
    apply le_trans (mul_le_mul he (sample_diff_bound hD ha hij k) (abs_nonneg _)
      (mul_nonneg (norm_nonneg _) (norm_nonneg _)))
    exact le_of_eq (by ring)

theorem sample_passes :
    ∃ D : ℝ, 0 < D ∧ ∀ a, Spaced a D → ∀ s c,
      energy s c / 8 ≤ sampleSum a s c 0 ∧
      sampleSum a s c 1 ≤ (3/5:ℝ) * sampleSum a s c 0 := by
  have ht : Tendsto (fun D : ℝ => 16 * (D^2)⁻¹ * cost) atTop (𝓝 0) := by
    have h : Tendsto (fun x : ℝ => x⁻¹) atTop (𝓝 0) := tendsto_inv_atTop_zero
    simpa [inv_pow] using (((h.pow 2).const_mul 16).mul_const cost)
  obtain ⟨D,hD,hb⟩ := ((eventually_gt_atTop 0).and
    (ht.eventually_lt_const (show (0:ℝ) < 1/16 by norm_num))).exists
  refine ⟨D,hD,fun a ha s c => ?_⟩
  have hn : 0 ≤ energy s c := Finset.sum_nonneg (fun _ _ => sq_nonneg _)
  have low := (abs_le.mp (sample_gram hD ha s c 0)).1
  have high := (abs_le.mp (sample_gram hD ha s c 1)).2
  norm_num [slow_diff] at low high
  have h := mul_le_mul_of_nonneg_right hb.le hn
  constructor <;> linarith

theorem sample_fails (a : ℤ → Fin 3 → ℝ) {r : ℝ} (hr : 0 < r) (hlt : r < 1) :
    ¬ RareBound (sampleSum a {0} (fun _ => 1)) r := by
  have he : sampleSum a {0} (fun _ => 1) = diff slow := by
    funext k
    simp [sampleSum,sample_zero]
  rw [he]
  exact slow_fails hr hlt

#print axioms sample_zero
#print axioms sample_bound
#print axioms sample_diff_bound
#print axioms sample_gram
#print axioms sample_passes
#print axioms sample_fails
end
end Excitation
