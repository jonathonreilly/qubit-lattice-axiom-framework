import WilsonShearLocalTime

/-! Error for both increasing and decreasing transfer modes. The
factor w on the left saves one power for composition. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery

theorem powers {a b w : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (aw : a ≤ w) (bw : b ≤ w)
    (n : ℕ) : |a^n-b^n| * w ≤ n * w^n * |a-b| := by
  have hw := ha.trans aw
  induction n with
  | zero => simp
  | succ n ih =>
    have e : a^(n+1)-b^(n+1) = (a^n-b^n)*a+b^n*(a-b) := by ring
    rw [e]
    apply (mul_le_mul_of_nonneg_right (abs_add_le _ _) hw).trans
    rw [abs_mul,abs_mul,abs_of_nonneg ha,abs_of_nonneg (pow_nonneg hb _)]
    have p := mul_le_mul ih aw ha (by positivity)
    have q := mul_le_mul_of_nonneg_right (pow_le_pow_left₀ hb bw n)
      (show 0 ≤ |a-b| * w by positivity)
    rw [Nat.cast_succ,pow_succ]
    linarith only [p,q]

theorem turn {u w : ℝ} (a : 0 ≤ u) (b : u ≤ w) (h : 1 ≤ w) : |2*u-1| ≤ w^2 := by
  rw [abs_le]
  constructor <;> nlinarith [sq_nonneg (w-1)]

theorem square_step {u v w : ℝ} (a : 0 ≤ u) (b : u ≤ w) (c : 0 ≤ v) (d : v ≤ w)
    (h : 1 ≤ w) :
    |(2*u-1)^2-v^4| ≤ 4*w^2*|u-v| + 2*w^2*(v-1)^2 := by
  have t : |2*u-1+v^2| ≤ 2*w^2 := by
    apply (abs_add_le _ _).trans
    rw [abs_of_nonneg (sq_nonneg v)]
    linarith only [turn a b h, pow_le_pow_left₀ c d 2]
  rw [show (2*u-1)^2-v^4 = (2*(u-v)-(v-1)^2)*(2*u-1+v^2) by ring,abs_mul]
  have r := abs_sub (2*(u-v)) ((v-1)^2)
  rw [abs_mul,abs_of_pos (by norm_num : (0:ℝ) < 2),abs_of_nonneg (sq_nonneg (v-1))] at r
  apply (mul_le_mul r t (abs_nonneg _) (by positivity)).trans
  exact le_of_eq (by ring)

#print axioms powers
#print axioms square_step
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime
