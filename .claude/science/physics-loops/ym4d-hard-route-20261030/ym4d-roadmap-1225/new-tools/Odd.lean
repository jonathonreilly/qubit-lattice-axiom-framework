import Std
namespace Odd

-- Scaling of the Bernoulli estimate in the odd-period test.
theorem tail (n p m : Nat) (hp : (2*n)*p ≤ m) :
    2*(2*n^2)*p^2 ≤ m^2 := by
  have h : ((2*n)*p)^2 ≤ m^2 := by
    rw [Nat.pow_two, Nat.pow_two]
    exact Nat.mul_le_mul hp hp
  rw [Nat.mul_pow, Nat.mul_pow] at h
  rw [← Nat.mul_assoc 2 2]
  exact h
#print axioms tail

theorem periods (s j : Nat) (hs : 0 < s) :
    (2*j+1)*s ≠ 2*s := by
  intro he
  have hc := Nat.eq_of_mul_eq_mul_right hs he
  omega
#print axioms periods
end Odd
