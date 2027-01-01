import RecoveryPower

/-! The iterated square polynomial grows at most as fast as the
power it approximates above one. The error is quadratic at one. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery

theorem bend_error {x w : ℝ} (hx : 0 ≤ x) (xw : x ≤ w) (hw : 1 ≤ w) (n : ℕ) :
    0 ≤ (bend n).eval x ∧ (bend n).eval x ≤ w^(4^n:ℕ) ∧
    |(bend n).eval x - x^(4^n:ℕ)| ≤ ((4:ℝ)^n)^2 * w^(4^n:ℕ) * (x-1)^2 := by
  induction n with
  | zero =>
    simp only [bend,eval_X,pow_zero,pow_one,sub_self,abs_zero]
    exact ⟨hx,xw,by positivity⟩
  | succ n ih =>
    let d := (4:ℕ)^n
    let W := w^d
    have p : 1 ≤ W := one_le_pow₀ hw
    have wpos : 0 ≤ w := zero_le_one.trans hw
    have q : 0 ≤ W := zero_le_one.trans p
    have t := turn ih.1 ih.2.1 p
    rw [bend,eval_pow,eval_sub,eval_mul,eval_C,eval_one,pow_succ (4:ℕ),pow_mul,pow_mul]
    refine ⟨sq_nonneg _,?_,?_⟩
    · simpa only [sq_abs,← pow_mul,Nat.mul_assoc] using pow_le_pow_left₀ (abs_nonneg _) t 2
    have r : (x^d-1)^2 ≤ (d:ℝ)^2*W^2*(x-1)^2 := by
      have a := powers hx zero_le_one xw hw d
      rw [one_pow] at a
      have b := pow_le_pow_left₀ (abs_nonneg _)
        ((le_mul_of_one_le_right (abs_nonneg _) hw).trans a) 2
      rwa [sq_abs,mul_pow,mul_pow,sq_abs] at b
    have v := square_step ih.1 ih.2.1 (pow_nonneg hx d) (pow_le_pow_left₀ hx xw d) p
    refine v.trans ((add_le_add
      (mul_le_mul_of_nonneg_left ih.2.2 (by positivity))
      (mul_le_mul_of_nonneg_left r (by positivity))).trans ?_)
    have y := mul_le_mul_of_nonneg_left p (show 0 ≤ (4^n:ℝ)^2 * W^3 * (x-1)^2 by positivity)
    rw [show (d:ℝ) = 4^n by simp [d],pow_succ (4:ℝ)]
    change 4*W^2*((4^n:ℝ)^2*W*(x-1)^2)+2*W^2*((4^n:ℝ)^2*W^2*(x-1)^2) ≤
      (4^n*4:ℝ)^2*W^4*(x-1)^2
    linarith only [y,show 0 ≤ (4^n:ℝ)^2 * W^4 * (x-1)^2 by positivity]

#print axioms bend_error
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime
