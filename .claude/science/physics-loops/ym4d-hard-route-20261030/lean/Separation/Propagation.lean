import Mathlib

/-! Comparing propagation before and after weighted conditional
expectation. The assumptions are quadratic form inequalities on real
inner product spaces, without reference to the spectral theorem. -/
open scoped RealInnerProductSpace
namespace Separation
noncomputable section

variable {X Y : Type*} [NormedAddCommGroup X] [InnerProductSpace ℝ X]
  [NormedAddCommGroup Y] [InnerProductSpace ℝ Y]

/-- The second hypothesis holds for positive self-adjoint contractions
by x² ≤ x on the unit interval. -/
structure Step (P : X →ₗ[ℝ] X) : Prop where
  sym : ∀ x y, ⟪P x,y⟫ = ⟪x,P y⟫
  square : ∀ x, ‖P x‖^2 ≤ ⟪x,P x⟫
  contract : ∀ x, ‖P x‖ ≤ ‖x‖

def energy (P : X →ₗ[ℝ] X) (x : X) : ℝ := ‖x‖^2 - ⟪x,P x⟫

variable {P : X →ₗ[ℝ] X}

theorem Step.decrease (p : Step P) (x : X) : energy P (P x) ≤ energy P x := by
  have h : 0 ≤ ⟪x-P x,P (x-P x)⟫ :=
    (sq_nonneg _).trans (p.square _)
  rw [map_sub, inner_sub_left, inner_sub_right, inner_sub_right,
    ← p.sym x (P x), real_inner_self_eq_norm_sq] at h
  have e := sq_nonneg ‖x-P x‖
  rw [norm_sub_sq_real] at e
  unfold energy
  linarith

theorem Step.dissipate (p : Step P) (x : X) (l : ℕ) :
    (l:ℝ) * energy P ((P^l) x) + ‖(P^l) x‖^2 ≤ ‖x‖^2 := by
  induction l with
  | zero => simp
  | succ l ih =>
    rw [pow_succ', show (P * P^l) x = P ((P^l) x) from rfl, Nat.cast_succ]
    have h := mul_le_mul_of_nonneg_left (p.decrease ((P^l) x)) (Nat.cast_nonneg (α := ℝ) l)
    have s := (p.decrease ((P^l) x)).trans
      (show energy P ((P^l) x) ≤ ‖(P^l) x‖^2 - ‖P ((P^l) x)‖^2 from
        sub_le_sub_left (p.square _) _)
    linarith

theorem Step.shrink (p : Step P) (x : X) (l : ℕ) : ‖(P^l) x‖ ≤ ‖x‖ := by
  induction l with
  | zero => simp
  | succ l ih =>
    rw [pow_succ', show (P * P^l) x = P ((P^l) x) from rfl]
    exact (p.contract _).trans ih

/-- If L is the square-root weighted mean on retained observations,
the input 'loss' is the homogeneous form of the reconstruction bound. -/
theorem propagated (p : Step P) (L : X →ₗ[ℝ] Y) {a b : ℝ}
    (ha : 0 ≤ a) (hb : 0 ≤ b)
    (loss : ∀ x, ‖x‖^2 - ‖L x‖^2 ≤ a * energy P x + b * ‖x‖^2)
    (x : X) (l : ℕ) (hl : 0 < l) :
    ‖(P^l) x‖^2 - ‖L ((P^l) x)‖^2 ≤ (a/l+b)*‖x‖^2 := by
  have d : energy P ((P^l) x) ≤ ‖x‖^2 / l := by
    apply (le_div_iff₀ (by positivity : 0 < (l:ℝ))).mpr
    linarith [p.dissipate x l, sq_nonneg ‖(P^l) x‖]
  have s := pow_le_pow_left₀ (norm_nonneg _) (p.shrink x l) 2
  exact (loss _).trans ((add_le_add (mul_le_mul_of_nonneg_left d ha)
    (mul_le_mul_of_nonneg_left s hb)).trans_eq (by ring))

/-- A direct lower bound on the one-step energy of every centered
test when the retained operator has the stated contraction. -/
theorem fromRetained (p : Step P) (L : X →ₗ[ℝ] Y) {a b q : ℝ}
    (ha : 0 ≤ a) (hb : 0 ≤ b)
    (loss : ∀ x, ‖x‖^2 - ‖L x‖^2 ≤ a * energy P x + b * ‖x‖^2)
    (x : X) (l : ℕ) (hl : 0 < l)
    (reduced : ‖L ((P^l) x)‖^2 ≤ q * ‖x‖^2) :
    (1-q-a/l-b)*‖x‖^2 ≤ 2*l*energy P x := by
  have low (j : ℕ) (y : X) :
      ‖y‖^2 - ‖(P^j) y‖^2 ≤ 2*j*energy P y := by
    induction j generalizing y with
    | zero => simp
    | succ j ih =>
      rw [pow_succ P, show (P^j * P) y = (P^j) (P y) from rfl, Nat.cast_succ]
      have h := (ih (P y)).trans (mul_le_mul_of_nonneg_left (p.decrease y) (by positivity))
      have d : ‖y‖^2 - ‖P y‖^2 ≤ 2 * energy P y := by
        have e := sq_nonneg ‖y-P y‖
        rw [norm_sub_sq_real] at e
        unfold energy
        linarith
      linarith
  linarith [propagated p L ha hb loss x l hl, low l x]

#print axioms Step.decrease
#print axioms Step.dissipate
#print axioms propagated
#print axioms fromRetained
end
end Separation
