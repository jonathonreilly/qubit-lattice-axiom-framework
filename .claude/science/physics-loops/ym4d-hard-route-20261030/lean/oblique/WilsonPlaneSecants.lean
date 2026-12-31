import WilsonPlaneShortfall

/-! Discrete convexity removes a power of the last index by
using the preceding dyadic point. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Curvature
open Fold Wave ObliqueWilson.Time.Dyadic

variable (f : ℕ → ℝ)

theorem end_slope (a b : ℕ) (h : a ≤ b)
    (conv : ∀ i, a < i → i ≤ b → 0 ≤ diff f i) :
    ((b:ℝ)-a) * (f b - f (b+1)) ≤ f a - f b := by
  induction b,h using Nat.le_induction with
  | base => simp
  | succ b hb ih =>
    have u := ih (fun i p q => conv i p (by omega))
    have d := conv (b+1) (by omega) le_rfl
    rw [diff,Nat.add_sub_cancel] at d
    have e : 0 ≤ (b:ℝ)-a := sub_nonneg.mpr (by exact_mod_cast hb)
    rw [Nat.cast_succ]
    linarith only [u,mul_nonneg e d,d]

theorem earlier_pair {a : ℕ} (pa : 4 ≤ a) (h : falls f (2*a+1))
    (conv : ∀ i, a < i → i ≤ 2*a → 0 ≤ diff f i) :
    edge f (2*a) ≤ 2359296 * (a:ℝ)^8 * f a := by
  let n := 2*a
  have b : 8 ≤ n := by unfold n; omega
  have ab : a ≤ n := by unfold n; omega
  have v := end_slope f a n ab conv
  have e : (n:ℝ) = 2*a := by simp [n]
  rw [show (n:ℝ)-a = a by linarith only [e]] at v
  have l := h.2 a n (by omega) ab (by unfold n; omega)
  have p := h.1.trans (h.2 n (n+1) (by omega) (by omega) le_rfl)
  have t := U_nn (show 4 ≤ n by omega)
  have g := rise (show 4 ≤ n by omega)
  have u := product_upper b
  have bound : (a:ℝ) * (U (n+1)-U n) ≤ 9 * U (n+1) := by
    have y : ((n:ℝ)+5) * (U (n+1)-U n) = 9 * U (n+1) := by
      simp only [U,H,Nat.cast_succ]
      ring
    rw [← y]
    exact mul_le_mul_of_nonneg_right (by linarith only [e,Nat.cast_nonneg (α:=ℝ) a])
      (sub_nonneg.mpr g)
  change edge f n ≤ _
  apply le_of_mul_le_mul_left _ (show (0:ℝ) < a by exact_mod_cast (show 0 < a by omega))
  have z : (a:ℝ) * edge f n ≤ 9 * U (n+1) * f a := by
    unfold edge
    linarith only [mul_le_mul_of_nonneg_right bound p,mul_le_mul_of_nonneg_left v t,
      mul_le_mul_of_nonneg_right g (sub_nonneg.mpr l),mul_nonneg t (sub_nonneg.mpr l)]
  rw [e] at u
  linarith only [z,mul_le_mul_of_nonneg_right u (p.trans l)]

#print axioms end_slope
#print axioms earlier_pair
end ObliqueWilson.Time.Curvature
