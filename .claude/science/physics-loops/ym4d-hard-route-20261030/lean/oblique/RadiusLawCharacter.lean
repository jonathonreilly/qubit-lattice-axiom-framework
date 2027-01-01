import RadiusLawRoots

/-! All extreme kernels are powers of a number in the unit interval. The base zero represents an instantaneous contribution. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law

open Real

theorem character {f : ℝ → ℝ} (p : f ∈ family.extremePoints ℝ) {x : ℝ} (hx : 0 ≤ x) :
    f x = (f 1)^x := by
  have q := (mem_extremePoints.mp p).1.1
  rcases hx.eq_or_lt with e|e
  · rw [← e,Real.rpow_zero,(mem_extremePoints.mp p).1.2]
  rcases (q.range 1).1.eq_or_lt with z|z
  · rw [zero_one p z.symm e,← z,Real.zero_rpow e.ne']
  have c (n : ℕ) : (↑⌈(n:ℝ)*x⌉₊ : ℝ) ≤ n*x+1 := (Nat.ceil_lt_add_one (by positivity)).le
  have d := (q.range 1).2
  apply le_antisymm
  · refine compare_pow z (rpow_nonneg z.le _) fun n => ?_
    rw [← powers p hx,← mult p (by positivity) one_pos.le,
      ← rpow_mul_natCast z.le,mul_comm x]
    apply (mono q (Nat.cast_nonneg _) (c n)).trans
    rw [integers p,← rpow_natCast]
    exact rpow_le_rpow_of_exponent_ge z d (Nat.le_ceil _)
  refine compare_pow z (q.range _).1 fun n => ?_
  rw [← rpow_mul_natCast z.le,mul_comm x,← powers p hx]
  apply le_trans _ (mono q (by positivity) (Nat.le_ceil _))
  rw [integers p,← rpow_natCast]
  have a := rpow_le_rpow_of_exponent_ge z d (c n)
  rw [rpow_add z,rpow_one] at a
  exact a

#print axioms character
end ObliqueWilson.Time.Staple.Radius.Channel.Law
