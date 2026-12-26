import Std
namespace Bits

-- T_n in units of 1/m. At d = 2*n-1, q_d ≤ 2 T_n.
theorem cutoff (n : Nat) (h : 1 ≤ n) : (2*n-1)+1 = 2*n := by omega
#print axioms cutoff

-- The mass bound h from the retained modes obeys
-- h^2 ≤ 8*(d+1)*(residual + label)*m, in units of 1/m.
theorem price (d m h u v : Nat)
    (hu : 3136*(d+1)*u ≤ m) (hv : 3136*(d+1)*v ≤ m)
    (hh : h^2 ≤ 8*(d+1)*(u+v)*m) : 14*h ≤ m := by
  have he : 196*(8*(d+1)*(u+v)) ≤ m := by
    have hx : 196*(8*(d+1)*(u+v))*2 = 3136*(d+1)*u + 3136*(d+1)*v := by grind
    omega
  have hs : (14*h)^2 ≤ m^2 := by
    rw [Nat.mul_pow, Nat.pow_two m, show 14^2 = 196 from rfl]
    apply Nat.le_trans (Nat.mul_le_mul_left 196 hh)
    rw [← Nat.mul_assoc]
    exact Nat.mul_le_mul_right m he
  apply Decidable.byContradiction
  intro hn
  have hg := Nat.mul_self_lt_mul_self (Nat.lt_of_not_ge hn)
  rw [Nat.pow_two, Nat.pow_two] at hs
  omega
#print axioms price

theorem seed (m t q h p : Nat)
    (ht : 56*t ≤ m) (hq : q ≤ 2*t) (hh : 14*h ≤ m)
    (hs : m ≤ p + 2*q + h) : 6*m ≤ 7*p := by omega
#print axioms seed
end Bits
