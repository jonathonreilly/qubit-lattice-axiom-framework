import WilsonScreenEnvelope

/-!
The squared correlation after r averaging steps is bounded by a
decreasing function of r. Average the bound over a binomial law.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob

def meanStep (β : ℝ) := (1+3*(choose β).x)/4
def high (β : ℝ) (r : ℕ) := (1+3*((choose β).x^2)^r)/4
def peak (β : ℝ) (r : ℕ) := (meanStep β ^ 2)^r / high β r

theorem high_pos (r : ℕ) : 0 < high β r := by unfold high; positivity

theorem below_one : (choose β).x < 1 := by
  change 1 - 1/scale β < 1
  exact sub_lt_self _ (one_div_pos.mpr (scale_pos β))

theorem high_step (r : ℕ) : high β r * meanStep β ^ 2 < high β (r+1) := by
  let x := (choose β).x
  have u : 0 ≤ x := (choose β).pos
  have v : x < 1 := below_one β
  have h : (x^2)^r ≤ 1 := pow_le_one₀ (sq_nonneg _) (by nlinarith)
  have k : 0 ≤ meanStep β ^ 2 - x^2 := by
    change 0 ≤ ((1+3*x)/4)^2 - x^2
    nlinarith
  change (1+3*(x^2)^r)/4 * meanStep β ^ 2 < (1+3*(x^2)^(r+1))/4
  rw [pow_succ (x^2) r]
  have b : meanStep β ^ 2 < (1+3*x^2)/4 := by
    change ((1+3*x)/4)^2 < _
    nlinarith only [sq_pos_of_pos (sub_pos.mpr v)]
  linarith only [b,mul_le_mul_of_nonneg_right h k]

theorem peak_falls (r : ℕ) : peak β (r+1) < peak β r := by
  have m : 0 < meanStep β := by have := (choose β).pos; unfold meanStep; positivity
  rw [peak,peak,pow_succ,div_lt_div_iff₀ (high_pos _ _) (high_pos _ _),mul_assoc,mul_comm _ (high β r)]
  exact mul_lt_mul_of_pos_left (high_step β r) (by positivity)

def curve (β : ℝ) : ℕ → ℕ → ℝ
  | 0, r => peak β r
  | k+1, r => (33*curve β k r + 2*curve β k (r+1))/35

theorem falling (k r : ℕ) : curve β k (r+1) < curve β k r := by
  induction k generalizing r with
  | zero => exact peak_falls β r
  | succ k ih =>
    rw [curve,curve]
    linarith only [ih r,ih (r+1)]

theorem improves (k r : ℕ) : curve β (k+1) r < curve β k r := by
  rw [curve]
  linarith only [falling β k r]

def baseRate (β : ℝ) := (33+2*meanStep β^2)/35

theorem fast (k r : ℕ) :
    curve β k r ≤ 4*(meanStep β^2)^r * baseRate β^k := by
  induction k generalizing r with
  | zero =>
    rw [curve,peak,pow_zero,mul_one,div_le_iff₀ (high_pos _ _),high]
    nlinarith only [mul_nonneg (pow_nonneg (sq_nonneg (meanStep β)) r)
      (pow_nonneg (sq_nonneg (choose β).x) r)]
  | succ k ih =>
    rw [curve,pow_succ (baseRate β)]
    have a := ih (r+1)
    rw [pow_succ] at a
    conv_rhs => rhs; rhs; rw [baseRate]
    linarith only [ih r,a]

#print axioms high_step
#print axioms peak_falls
#print axioms falling
#print axioms improves
#print axioms fast
end ObliqueWilson.Response.Screen
