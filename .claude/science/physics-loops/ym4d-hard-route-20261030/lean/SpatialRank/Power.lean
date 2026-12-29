import Mathlib

/-! A recurrence for the energy after n spatial differences and t time
steps. All four inequalities are linear in the energies. -/

open Filter Module
open scoped Topology InnerProductSpace ComplexConjugate

namespace SpatialRank
noncomputable section

structure Estimates (C : ℝ) (e : ℕ → ℕ → ℝ) : Prop where
  pos : ∀ n t, 0 ≤ e n t
  falls : ∀ n t, e n (t+1) ≤ e n t
  convex : ∀ n, 2 * e (n+1) 0 ≤ e n 0 + e (n+2) 0
  loss : ∀ n t, e (n+1) t ≤ C * (e n t - e n (t+1))

variable {e : ℕ → ℕ → ℝ} {C : ℝ}

theorem order_mono (h : Estimates C e) (hi : e 0 0 ≤ e 1 0) :
    Monotone (fun n => e n 0) := by
  apply monotone_nat_of_le_succ
  intro n
  induction n with
  | zero => exact hi
  | succ n ih =>
    change e n 0 ≤ e (n+1) 0 at ih
    change e (n+1) 0 ≤ e (n+2) 0
    linarith only [ih,h.convex n]

theorem single_block (h : Estimates C e) (n t b : ℕ) :
    b * e (n+1) (t+b) ≤ C * (e n t - e n (t+b)) := by
  induction b with
  | zero => simp
  | succ b ih =>
    rw [Nat.cast_succ,← Nat.add_assoc t b 1,add_mul,one_mul]
    have hl := h.falls (n+1) (t+b)
    linarith only [ih,hl,mul_le_mul_of_nonneg_left hl (Nat.cast_nonneg b : (0:ℝ) ≤ b),
      h.loss n (t+b)]

theorem blocks (h : Estimates C e) (hc : 0 ≤ C) (n b k : ℕ) :
    (b:ℝ)^k * e (n+k) (b*k) ≤ C^k * e n 0 := by
  induction k with
  | zero => simp
  | succ k ih =>
    have hl := single_block h (n+k) (b*k) b
    rw [Nat.add_succ,Nat.mul_succ,pow_succ,mul_assoc]
    calc
      _ ≤ (b:ℝ)^k * (C * e (n+k) (b*k)) := by
        apply mul_le_mul_of_nonneg_left _ (by positivity)
        exact hl.trans (mul_le_mul_of_nonneg_left (sub_le_self _ (h.pos _ _)) hc)
      _ = C * ((b:ℝ)^k * e (n+k) (b*k)) := by ring
      _ ≤ _ := by rw [pow_succ' C,mul_assoc]; exact mul_le_mul_of_nonneg_left ih hc

theorem powers (h : Estimates C e) (hc : 0 ≤ C) (hi : e 0 0 ≤ e 1 0)
    {k n : ℕ} (hk : k ≤ n) (b : ℕ) :
    (b:ℝ)^k * e n (b*k) ≤ C^k * e n 0 := by
  have hl := blocks h hc (n-k) b k
  rw [Nat.sub_add_cancel hk] at hl
  exact hl.trans (mul_le_mul_of_nonneg_left (order_mono h hi (Nat.sub_le n k)) (by positivity))

theorem geometric (h : Estimates C e) (hc : 0 < C) (hi : e 0 0 ≤ e 1 0)
    {k n : ℕ} (hk : k ≤ n) {b : ℕ} (hb : (b:ℝ) = 4 * C) :
    (4:ℝ)^k * e n (b*k) ≤ e n 0 := by
  have he := powers h hc.le hi hk b
  rw [hb,mul_comm (4:ℝ),mul_pow,mul_assoc] at he
  exact le_of_mul_le_mul_left he (pow_pos hc _)

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

theorem spatial_convex (x y z : E) (hy : ‖y‖ = ‖x‖) (hu : ‖z‖ = ‖y‖)
    (hz : ‖y-z‖ = ‖x-y‖) :
    2 * ‖x-y‖^2 ≤ ‖x‖^2 + ‖(x-y)-(y-z)‖^2 := by
  have he : ‖(x-y)+(y-z)‖^2 = ‖x-z‖^2 := by rw [sub_add_sub_cancel]
  have h := parallelogram_law_with_norm ℂ (x-y) (y-z)
  rw [he,hz] at h
  have hh := sq_nonneg ‖(x-y)+z‖
  rw [norm_add_sq (𝕜 := ℂ),inner_sub_left] at hh
  have hr := congrArg (fun t : ℝ => t^2) hz
  simp only [norm_sub_sq (𝕜 := ℂ),hu,hy,map_sub] at hr h hh ⊢
  linarith only [hr,h,hh]

#print axioms order_mono
#print axioms single_block
#print axioms blocks
#print axioms powers
#print axioms geometric
#print axioms spatial_convex
end
end SpatialRank
