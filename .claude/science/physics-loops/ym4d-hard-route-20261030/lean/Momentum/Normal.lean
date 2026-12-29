import Blocks
import Application

/-! Each spatial mean is normal, giving a quantitative approximation
for arbitrary coefficients at stride N. -/

open Filter
open scoped Topology InnerProductSpace NNReal CStarAlgebra
open Excitation

namespace Momentum
noncomputable section
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    {U V : ℤ → E →L[ℂ] E}

theorem commute_mean {T : E →L[ℂ] E} (h : ∀ i, Commute (U i) T) (N : ℕ) :
    Commute (mean U N) T := by
  show mean U N * T = T * mean U N
  simp only [mean,smul_mul_assoc,mul_smul_comm,Finset.sum_mul,Finset.mul_sum,fun i => (h i).eq]

theorem norm_dual (hd : ∀ i x y, ⟪U i x,y⟫_ℂ = ⟪x,V i y⟫_ℂ)
    (hc : ∀ i j, Commute (U i) (V j)) (N : ℕ) (x : E) :
    ‖mean V N x‖ = ‖mean U N x‖ := by
  have cm : Commute (mean U N) (mean V N) :=
    commute_mean (fun i => (commute_mean (fun j => (hc i j).symm) N).symm) N
  have he : mean U N (mean V N x) = mean V N (mean U N x) :=
    congrArg (fun T : E →L[ℂ] E => T x) cm.eq
  have hv : ⟪mean V N x,mean V N x⟫_ℂ = ⟪mean U N (mean V N x),x⟫_ℂ :=
    (mean_dual hd N _ _).symm
  have hz := congrArg (starRingEnd ℂ) hv
  simp only [inner_conj_symm] at hz
  rw [he,← mean_dual hd N x (mean U N x)] at hz
  apply (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).mp
  rw [← inner_self_eq_norm_sq (𝕜 := ℂ),← inner_self_eq_norm_sq (𝕜 := ℂ),hz]

variable [CompleteSpace E]

theorem array_error (hd : ∀ i x y, ⟪U i x,y⟫_ℂ = ⟪x,V i y⟫_ℂ)
    (hc : ∀ i j, Commute (U i) (V j)) {y : ℤ → E}
    (hy : ∀ i j, U j (y i) = y (i+j)) {K : ℝ}
    (h : ∀ s c, ‖combo y s c‖^2 ≤ K * energy s c)
    {N : ℕ} (hn : 0 < N) (s : Finset ℤ) (c : ℤ → ℂ) :
    let v := stride N y s c
    ‖v - cut (window U V N) v‖^2 ≤ 4 * (K / N) * energy s c := by
  intro v
  have hm : ‖mean U N v‖^2 ≤ K / N * energy s c := spread_norm hy h hn s c
  apply (pow_le_pow_left₀ (norm_nonneg _) (cut_error (symmetric_window hd N) v) 2).trans
  change ‖v - (v - (mean U N v + mean V N v))‖^2 ≤ _
  rw [sub_sub_cancel]
  apply (pow_le_pow_left₀ (norm_nonneg _) (norm_add_le _ _) 2).trans
  rw [norm_dual hd hc]
  linarith only [hm]

omit [CompleteSpace E] [InnerProductSpace ℂ E] in
theorem cut_lower {v w : E} {b : ℝ} (hv : 2 * b ≤ ‖v‖^2)
    (hw : ‖v - w‖^2 ≤ b / 2) : b / 2 ≤ ‖w‖^2 := by
  have h := norm_sub_le w (w-v)
  rw [sub_sub_cancel,norm_sub_rev w v] at h
  have hh := pow_le_pow_left₀ (norm_nonneg _) h 2
  linarith only [hh,hv,hw,sq_nonneg (‖w‖ - ‖v-w‖)]

#print axioms commute_mean
#print axioms norm_dual
#print axioms array_error
#print axioms cut_lower
end
end Momentum
