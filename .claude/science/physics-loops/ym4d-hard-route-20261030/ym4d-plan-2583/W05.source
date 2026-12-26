import Std

namespace Local

-- The occupied contribution at z=a/b after clearing b^(D*L^3).
-- Either count all coordinate lines globally, or raise the
-- single-slice multiplier to the time length and count its copies.
theorem line_count (D L a : Nat) :
    2^(L^3) * (2^(3*L^2) * a^(L^3))^D =
    2^(L^3 + (3*L^2)*D) * a^(L^3*D) := by
  rw [Nat.mul_pow, Nat.pow_add, Nat.pow_mul 2 (3*L^2) D, Nat.pow_mul a (L^3) D, Nat.mul_assoc]
#print axioms line_count

-- Multiplicity survives taking the square root of the excited weight.
theorem half_time (n a m : Nat) :
    (n * a^m)^2 = n * (n * a^(m*2)) := by
  rw [Nat.mul_pow, Nat.pow_mul, Nat.pow_two n, Nat.mul_assoc]
#print axioms half_time

-- A constant m by m block of entry weight u. After 1+k steps
-- each fixed diagonal entry is given by this path recurrence.
def diagonal (m u : Nat) : Nat → Nat
  | 0 => u
  | k+1 => m * u * diagonal m u k

theorem trace_block (m u k : Nat) :
    m * diagonal m u k = (m*u)^(k+1) := by
  induction k with
  | zero => simp [diagonal]
  | succ k ih =>
    rw [diagonal, Nat.pow_succ (m*u) (k+1), ← ih]
    ac_rfl
#print axioms trace_block

end Local
