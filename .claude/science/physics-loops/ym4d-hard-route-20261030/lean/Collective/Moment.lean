import Mathlib

/-! Cauchy extraction for a separate analytic function at each
moment order. The growth estimate is allowed an exponential cost
in the order. -/
open Real
namespace Collective
noncomputable section

theorem cauchyMoment (f : ℂ → ℂ) (r : ℕ) (hr : 0 < r)
    {D C v : ℝ} (hv : 0 < v)
    (d : Differentiable ℂ f)
    (growth : ∀ z : ℂ, ‖f z‖ ≤ D^(2*r) * exp (C*v*‖z‖^2)) :
    ‖iteratedDeriv (2*r) f 0‖ ≤ (4 * r * v * D^2 * exp C)^r := by
  let R := √((r:ℝ)/v)
  have hr' : 0 < (r:ℝ) := by exact_mod_cast hr
  have pos : 0 < R := by unfold R; positivity
  have radius : R^2 = (r:ℝ)/v := sq_sqrt (by positivity)
  have bound (z : ℂ) (hz : z ∈ Metric.sphere (0:ℂ) R) :
      ‖f z‖ ≤ D^(2*r) * exp C ^ r := by
    have h : ‖z‖ = R := by simpa [Metric.mem_sphere] using hz
    refine (growth z).trans_eq ?_
    rw [h, radius, show C*v*((r:ℝ)/v) = (r:ℝ)*C by field_simp, exp_nat_mul]
  have fac : ((2*r).factorial:ℝ) ≤ (2*(r:ℝ))^(2*r) := by
    exact_mod_cast Nat.factorial_le_pow (2*r)
  have cauchy := Complex.norm_iteratedDeriv_le_of_forall_mem_sphere_norm_le
    (2*r) pos d.diffContOnCl bound
  refine cauchy.trans ?_
  have hd : 0 ≤ D^(2*r) := by rw [pow_mul]; positivity
  refine (div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_right fac
    (show 0 ≤ D^(2*r)*exp C^r by positivity)) (by positivity)).trans_eq ?_
  rw [pow_mul, pow_mul, pow_mul, radius, ← mul_pow, ← mul_pow, ← div_pow]
  congr 1
  field_simp
  ring

#print axioms cauchyMoment
end
end Collective
