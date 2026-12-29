import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

/-!
# Cyclic strings in the omitted direction

One step is any permutation. We use no parity or independence assumption.
The estimate holds pointwise, before integration in the Wilson measure.
-/

noncomputable section
namespace WilsonStrings

open Finset

private theorem square_sum (f : ℕ → ℝ) (k : ℕ) :
    (∑ j ∈ range k, f j)^2 ≤ k * ∑ j ∈ range k, (f j)^2 := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [sum_range_succ, sum_range_succ, Nat.cast_succ]
    by_cases hk : k = 0
    · simp [hk]
    have kp : 0 < (k : ℝ) := by exact_mod_cast Nat.pos_of_ne_zero hk
    apply le_of_mul_le_mul_left _ kp
    linear_combination ((k : ℝ) + 1) * ih + sq_nonneg ((∑ j ∈ range k, f j) - k * f k)

variable {I : Type*} [Fintype I] (σ : Equiv.Perm I) (b D : I → ℝ)

def jumps : ℝ := ∑ i, (b i - b (σ i))^2

theorem telescope (k : ℕ) :
    ∑ i, (b i - b ((σ ^ k) i))^2 ≤ (k : ℝ)^2 * jumps σ b := by
  have tel (i : I) (n : ℕ) : (∑ j ∈ range n, (b ((σ ^ j) i) - b (σ ((σ ^ j) i)))) =
      b i - b ((σ ^ n) i) := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [sum_range_succ, ih, pow_succ', Equiv.Perm.mul_apply]
      ring
  calc
    _ ≤ ∑ i, (k : ℝ) * ∑ j ∈ range k, (b ((σ ^ j) i) - b (σ ((σ ^ j) i)))^2 := by
      apply sum_le_sum
      intro i _
      rw [← tel]
      exact square_sum (fun j => b ((σ ^ j) i) - b (σ ((σ ^ j) i))) k
    _ = k * ∑ _j ∈ range k, jumps σ b := by
      rw [← mul_sum, sum_comm]
      congr 1
      apply sum_congr rfl
      intro j _
      exact Equiv.sum_comp (σ ^ j) (fun i => (b i - b (σ i))^2)
    _ = _ := by rw [sum_const, card_range, nsmul_eq_mul]; ring

private theorem step (x y d : ℝ) (lo : 0 ≤ d) (hi : d ≤ 2) :
    d * x^2 ≤ 2 * (d * y^2) + 4 * (x-y)^2 := by
  linear_combination d * sq_nonneg (x - 2*y) + 2 * (x-y)^2 * hi

theorem string_bound (l : ℕ) (hl : 0 < l) (δ : ℝ)
    (lo : ∀ i, 0 ≤ D i) (hi : ∀ i, D i ≤ 2)
    (small : ∀ i, (∑ k ∈ range l, D ((σ ^ k).symm i)) ≤ l * δ) :
    ∑ i, D i * (b i)^2 ≤ 2 * δ * (∑ i, (b i)^2) + 4 * (l : ℝ)^2 * jumps σ b := by
  have jp : 0 ≤ jumps σ b := sum_nonneg fun _ _ => sq_nonneg _
  have one (k : ℕ) (hk : k ∈ range l) :
      ∑ i, D i * (b i)^2 ≤
      2 * (∑ i, D ((σ ^ k).symm i) * (b i)^2) + 4 * (l : ℝ)^2 * jumps σ b := by
    have order : (k : ℝ) ≤ (l : ℝ) := by exact_mod_cast (mem_range.mp hk).le
    have h := (telescope σ b k).trans <| mul_le_mul_of_nonneg_right
      ((sq_le_sq₀ (by positivity) (by positivity)).mpr order) jp
    have h' := sum_le_sum (s := univ) fun i _ =>
      step (b i) (b ((σ ^ k) i)) (D i) (lo i) (hi i)
    rw [sum_add_distrib, ← mul_sum, ← mul_sum] at h'
    have change : (∑ i, D i * b ((σ ^ k) i)^2) =
        ∑ i, D ((σ ^ k).symm i) * (b i)^2 :=
      Fintype.sum_equiv (σ ^ k) _ _ fun i => by simp
    rw [change] at h'
    linarith only [h, h']
  have total := sum_le_sum one
  rw [sum_const, card_range, nsmul_eq_mul, sum_add_distrib, sum_const,
    card_range, nsmul_eq_mul, ← mul_sum, sum_comm] at total
  have avg : (∑ i, ∑ k ∈ range l, D ((σ ^ k).symm i) * b i ^ 2) ≤
      l * δ * ∑ i, b i ^ 2 := by
    rw [mul_sum]
    refine sum_le_sum fun i _ => ?_
    rw [← sum_mul]
    exact mul_le_mul_of_nonneg_right (small i) (sq_nonneg _)
  apply le_of_mul_le_mul_left _ (show 0 < (l : ℝ) by exact_mod_cast hl)
  linarith only [total, avg]

section Signs
variable {L : Type*} [Fintype L] [DecidableEq L]

def sign (s : Bool) : ℝ := if s then 1 else -1

private def flip (j : L) (s : L → Bool) : L → Bool :=
  fun k => if k = j then !(s k) else s k

private theorem cancel (j k : L) (h : k ≠ j) :
    ∑ s : L → Bool, sign (s j) * sign (s k) = 0 := by
  have hinv : Function.Involutive (flip j) := by
    intro s
    funext t
    by_cases ht : t = j <;> simp [flip, ht]
  let e : Equiv.Perm (L → Bool) := ⟨flip j, flip j, hinv, hinv⟩
  have r := Equiv.sum_comp e (fun s => sign (s j) * sign (s k))
  have neg (s : L → Bool) : sign ((e s) j) * sign ((e s) k) =
      -(sign (s j) * sign (s k)) := by
    change sign (flip j s j) * sign (flip j s k) = _
    simp only [flip, if_neg h]
    cases s j <;> cases s k <;> simp [sign]
  simp_rw [neg, sum_neg_distrib] at r
  linarith only [r]

/-- The signed form on layers is nonnegative for every choice of signs.
Here w j includes the factor 2β from the off-diagonal Hessian pairing. -/
theorem sign_bound (next : L → L) (ne : ∀ j, next j ≠ j)
    (w : L → ℝ) (Q : ℝ)
    (energy : ∀ s : L → Bool,
      0 ≤ Q - ∑ j, w j + ∑ j, sign (s j) * sign (s (next j)) * w j) :
    ∑ j, w j ≤ Q := by
  have h := sum_nonneg (s := univ) fun s _ => energy s
  rw [sum_add_distrib, sum_const, card_univ, nsmul_eq_mul, sum_comm] at h
  have vanish (j : L) :
      ∑ s : L → Bool, sign (s j) * sign (s (next j)) * w j = 0 := by
    rw [← sum_mul, cancel j (next j) (ne j), zero_mul]
  simp_rw [vanish, sum_const_zero, add_zero] at h
  exact sub_nonneg.mp (nonneg_of_mul_nonneg_right h (by positivity))

end Signs

#print axioms telescope
#print axioms string_bound
#print axioms sign_bound

end WilsonStrings
