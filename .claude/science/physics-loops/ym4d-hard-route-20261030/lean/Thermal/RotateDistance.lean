import Thermal.Travel
import Thermal.RotateSpread

namespace GapChain.Thermal
open Wilson
noncomputable section
/-- A cap used for the initial extrapolation. -/
def rotateSmall (p : ℕ) (x : SU2) := ((2:ℝ)^p)^2 * (1-halfTrace x) ≤ 2

theorem rotate_lipschitz {x y : SU2} {p : ℕ}
    (h : ((2:ℝ)^p)^2 * loss x y ≤ 2) (a : SU2) :
    loss a y ≤ loss a x + 6/(2:ℝ)^p := by
  let t := (2:ℝ)^p
  have ht : 1 ≤ t := one_le_pow₀ (by norm_num)
  have hx := halfTrace_le_one (centerMinus*(a*x⁻¹))
  rw [halfTrace_centerMinus] at hx
  have hh : loss a x ≤ 2 := by unfold loss; linarith
  have hn : 0 ≤ loss x y := sub_nonneg.mpr (halfTrace_le_one _)
  rw [← sub_le_iff_le_add',le_div_iff₀ (by positivity)]
  change (loss a y - loss a x)*t ≤ 6
  change t^2 * loss x y ≤ 2 at h
  have hb : t * loss x y ≤ t^2 * loss x y :=
    mul_le_mul_of_nonneg_right (by nlinarith) hn
  linarith only [loss_path t a x y,hh,h,hb]

theorem rotate_mul_loss (g a b : SU2) : loss (g*a*b) (g*b) = 1 - halfTrace a := by
  unfold loss
  rw [show g*a*b*(g*b)⁻¹ = g*a*g⁻¹ by group,halfTrace_conjugate]

theorem rotate_near_support {I : Type} [DecidableEq I] {p d : ℕ} {x : I → SU2}
    (h : RotateNear p d x) :
    ∃ s : Finset I, s.card ≤ d ∧ (∀ i, i ∉ s → x i = 1) ∧ ∀ i, rotateSmall p (x i) := by
  induction h with
  | start =>
    have he : halfTrace 1 = 1 := by simpa using align_self 1
    exact ⟨∅,by simp,fun _ _ => rfl,fun i => by simp [rotateSmall,he]⟩
  | stay _ ih =>
    obtain ⟨s,hc,hs,hh⟩ := ih
    exact ⟨s,by omega,hs,hh⟩
  | step j u _ hu ih =>
    obtain ⟨s,hc,hs,hh⟩ := ih
    refine ⟨insert j s,(Finset.card_insert_le ..).trans (by omega),?_,?_⟩
    · intro i hi
      simp only [Finset.mem_insert,not_or] at hi
      rw [Function.update_of_ne hi.1,hs _ hi.2]
    intro i
    by_cases hij : i = j
    · subst i
      rwa [Function.update_self]
    rw [Function.update_of_ne hij]
    exact hh i

#print axioms rotate_lipschitz
#print axioms rotate_mul_loss
#print axioms rotate_near_support
end
end GapChain.Thermal
