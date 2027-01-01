import RadiusTraceFactors

/-! A polynomial test in the law with selected couplings suppressed gives a lower bound in the original form. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Seam
open LinkMirror Overlap.Two

variable {B : ℕ} {D F : Fn N} {ι : Type} [Fintype ι] (X : ι → Fn N)
  (u : ∀ i, Upper B (X i))

variable {X} {n : ℕ} {C : ℝ} {P : Fn N}

include u
theorem Price.power (p : Price B X n C P) (k : ℕ) :
    Price B X (n*k) (C^k) (fun U => P U ^ k) := by
  induction k with
  | zero =>
    simp only [mul_zero,pow_zero]
    exact scalar _ (by norm_num)
  | succ k ih =>
    simp_rw [Nat.mul_succ,pow_succ]
    exact Price.mul u ih p

theorem Price.reflected (p : Price B X n C P) (z : RP B D) (bp : 0 ≤ β) (a : Upper B F) :
    TraceApprox.coeff β n * moment D (fun U => P U * F U)^2 ≤
      total D * C * energy (Seam.extend β X D) F := by
  have c := coeff_pos β bp n
  have s := z.cs (p.upper.mul a)
  have w := p.bound _ z _ a
  have e := extend_ge β X u z bp a n
  refine (mul_le_mul_of_nonneg_left (s.trans (mul_le_mul_of_nonneg_left w z.mass)) c).trans ?_
  exact le_trans (le_of_eq (by ring))
    (mul_le_mul_of_nonneg_left e (mul_nonneg z.mass p.pos))

omit u in
theorem factorial_price {d : ℕ} (h : d ≤ 16) (bp : 0 ≤ β) (b : β ≤ 1) :
    β^16 ≤ (Nat.factorial 16:ℝ) * TraceApprox.coeff β d := by
  have a : (d.factorial:ℝ) ≤ (Nat.factorial 16:ℝ) := by
    exact_mod_cast Nat.factorial_le h
  have s := mul_le_mul_of_nonneg_right a (coeff_pos β bp d)
  rw [TraceApprox.coeff,mul_div_cancel₀ _ (by positivity)] at s
  exact (pow_le_pow_of_le_one bp b h).trans s

theorem price_cap (p : Price B X n C P) (z : RP B D) (bp : 0 ≤ β) (b : β ≤ 1)
    (a : Upper B F) (h : n ≤ 16) :
    β^16 * moment D (fun U => P U * F U)^2 ≤
      (Nat.factorial 16:ℝ) * (total D * C * energy (Seam.extend β X D) F) := by
  refine (mul_le_mul_of_nonneg_right (factorial_price β h bp b) (sq_nonneg _)).trans ?_
  rw [mul_assoc]
  exact mul_le_mul_of_nonneg_left (Price.reflected β u p z bp a) (by positivity)

#print axioms Price.power
#print axioms Price.reflected
#print axioms factorial_price
#print axioms price_cap
end Seam
end ObliqueWilson.Time.Staple.Radius
