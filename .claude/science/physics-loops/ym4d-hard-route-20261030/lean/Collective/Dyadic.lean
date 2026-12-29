import Mathlib

/-! Pair a sequence with diffusive block sums against one with
diffusive increments. Use the Hilbert space of square-integrable
random vectors to bound the signed mean, with arbitrary dependence. -/
open Finset
open scoped RealInnerProductSpace
namespace Collective
noncomputable section

def segment {E : Type*} [AddCommMonoid E] (g : ℕ → E) (a m : ℕ) :=
  ∑ i ∈ range m, g (a+i)

theorem segmentSplit {E : Type*} [AddCommMonoid E] (g : ℕ → E) (a m : ℕ) :
    segment g a (m+m) = segment g a m + segment g (a+m) m := by
  simp only [segment, sum_range_add, add_assoc]

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

theorem pairingCost (x y : V) {A t : ℝ} (ha : 0 ≤ A) (ht : 0 ≤ t)
    (hx : ‖x‖^2 ≤ t) (hy : ‖y‖^2 ≤ A^2*t) :
    |⟪x, y⟫| ≤ A*t := by
  rw [← Real.norm_eq_abs]
  refine (norm_inner_le_norm x y).trans ?_
  have sq : (‖x‖*‖y‖)^2 ≤ (A*t)^2 := by
    rw [mul_pow]
    exact (mul_le_mul hx hy (sq_nonneg _) ht).trans_eq (by ring)
  exact le_of_sq_le_sq sq (mul_nonneg ha ht)

/-- Each bisection replaces the base value on the right half.
The only new cost is the right block paired with the change in
base value. -/
theorem dyadicChange (g q : ℕ → V) (N : ℕ) {A : ℝ} (ha : 0 ≤ A)
    (sums : ∀ i m, i+m ≤ N → ‖segment g i m‖^2 ≤ (m:ℝ))
    (inc : ∀ i m, i+m < N → ‖q (i+m) - q i‖^2 ≤ A^2*(m:ℝ))
    (k a : ℕ) (fits : a+2^k ≤ N) :
    |segment (fun i => ⟪g i, q i⟫) a (2^k) - ⟪segment g a (2^k), q a⟫| ≤
      k * A * (2:ℝ)^k / 2 := by
  induction k generalizing a with
  | zero => simp [segment]
  | succ k ih =>
    let m : ℕ := 2^k
    have split : (2:ℕ)^(k+1) = m+m := by rw [pow_succ, mul_two]
    rw [split] at fits ⊢
    have pm : 0 < m := by unfold m; positivity
    have l := ih a (by change a+m ≤ N; omega)
    have r := ih (a+m) (by change a+m+m ≤ N; omega)
    have c := pairingCost (segment g (a+m) m) (q (a+m) - q a) ha
      (by positivity : (0:ℝ) ≤ m) (sums _ _ (by omega)) (inc _ _ (by omega))
    rw [inner_sub_right] at c
    rw [segmentSplit, segmentSplit, inner_add_left, abs_le, pow_succ]
    rw [abs_le] at l r c
    push_cast
    have cast : (m:ℝ) = 2^k := by simp [m]
    rw [cast] at c
    dsimp [m] at *
    constructor <;> linarith only [l.1,l.2,r.1,r.2,c.1,c.2]

/-- The full length-b sum with b = 2^k. In the application A is
of order √b and the squared size of the first value is O(b²). -/
theorem dyadicPairing (g q : ℕ → V) (k : ℕ) {A : ℝ} (ha : 0 ≤ A)
    (sums : ∀ i m, i+m ≤ 2^k → ‖segment g i m‖^2 ≤ (m:ℝ))
    (inc : ∀ i m, i+m < 2^k → ‖q (i+m) - q i‖^2 ≤ A^2*(m:ℝ))
    (base : ‖q 0‖^2 ≤ A^2*(2:ℝ)^k) :
    |∑ i ∈ range (2^k), ⟪g i, q i⟫| ≤ (1+(k:ℝ)/2) * A * (2:ℝ)^k := by
  have first : ‖segment g 0 (2^k)‖^2 ≤ (2:ℝ)^k := by
    simpa using sums 0 (2^k) (by simp)
  have h := pairingCost _ _ ha (by positivity) first base
  have d := dyadicChange g q (2^k) ha sums inc k 0 (by simp)
  rw [abs_le] at h d ⊢
  simp only [segment, zero_add] at h d
  constructor <;> linarith only [h.1,h.2,d.1,d.2]

#print axioms segmentSplit
#print axioms pairingCost
#print axioms dyadicChange
#print axioms dyadicPairing
end
end Collective
