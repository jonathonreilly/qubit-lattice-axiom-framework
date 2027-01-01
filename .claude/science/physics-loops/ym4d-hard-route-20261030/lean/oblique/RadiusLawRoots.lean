import RadiusLawExtreme

/-! Compare powers via the integer time between nt and nt+1. This comparison avoids assuming that the extreme kernels are continuous at time zero. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law

theorem compare_pow {x y a : ℝ} (ha : 0 < a) (hy : 0 ≤ y) (e : ∀ n : ℕ, x^n*a ≤ y^n) :
    x ≤ y := by
  by_contra! d
  have w := e 1
  rw [pow_one,pow_one] at w
  have py := (mul_pos (hy.trans_lt d) ha).trans_le w
  obtain ⟨n,v⟩ := pow_unbounded_of_one_lt (1/a) ((one_lt_div py).mpr d)
  rw [div_pow,lt_div_iff₀ (pow_pos py n),div_mul_eq_mul_div,one_mul,div_lt_iff₀ ha] at v
  exact v.not_ge (e n)

variable {f : ℝ → ℝ} (p : f ∈ family.extremePoints ℝ)
include p

theorem powers {x : ℝ} (hx : 0 ≤ x) (n : ℕ) : f ((n:ℝ)*x) = (f x)^n := by
  induction n with
  | zero => simpa using (mem_extremePoints.mp p).1.2
  | succ n ih =>
    rw [Nat.cast_succ,add_mul,one_mul,mult p (by positivity) hx,ih,pow_succ]

theorem integers (n : ℕ) : f n = (f 1)^n := by simpa using powers p one_pos.le n

theorem zero_one (z : f 1 = 0) {x : ℝ} (hx : 0 < x) : f x = 0 := by
  have q := (mem_extremePoints.mp p).1.1
  obtain ⟨n,r⟩ := exists_nat_gt (1/x)
  have d := mono q one_pos.le ((div_lt_iff₀ hx).mp r).le
  rw [powers p hx.le,z] at d
  exact le_antisymm (le_of_not_gt fun b => d.not_gt (pow_pos b n)) (q.range _).1

#print axioms compare_pow
#print axioms powers
#print axioms integers
#print axioms zero_one
end ObliqueWilson.Time.Staple.Radius.Channel.Law
