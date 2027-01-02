/- Arithmetic accompanying the finite Wilson estimates, row 2456.
   No analytic input is encoded or certified by these statements. -/
namespace R2456

theorem staple_room : (3:Nat) * 2 < 8 ∧ 2 * 3 < 3 * 3 ∧
    (2 * (2*12-6) + 12) * 2 < 2 * (2*12-6) * 3 := by decide
#print axioms staple_room

theorem rank_balance : (4:Nat)*2 + 1 = 9 ∧ 4*3-3 = 9 ∧
    4 * 1 < 100 ∧ 9 < 3*4 := by decide
#print axioms rank_balance

theorem short_scale : (1:Nat)*42 < 100 ∧ 4*42 < 2*100 ∧
    4*25 = 100 ∧ 2*25 > 42 := by decide
#print axioms short_scale

theorem short_errors :
    (19:Nat)*4 < 2*42 ∧ (4+4)*2 < 42 ∧ 11 < 42 ∧
    13*2 < 42 ∧ 22 < 42 ∧ 4*2 < 42 := by decide
#print axioms short_errors

theorem gauge_degrees : (4:Nat)*3 - 3 = 9 ∧ 3+9 = 12 ∧
    (3*3 - 3) = 2*3 ∧ 3*(4-1) = 9 := by decide
#print axioms gauge_degrees

theorem fourier_orders : (5:Nat) > 4 ∧ 5-1=4 ∧ 4*4=16 := by decide
#print axioms fourier_orders

theorem half_turn : (2:Nat) * 2 = 4 ∧ 2*2*2=8 ∧
    2*2*2*3 = 4*6 ∧ 6-3=3 ∧ 2*3 = 6 := by decide
#print axioms half_turn

theorem cap_cost : (3:Nat)*2 = 6 ∧ 3*8-2*2*3 = 4*3 ∧
    2*3-3*2 = 0 := by decide
#print axioms cap_cost

theorem shell_tail : (1:Nat) + (1+1)^2 = 5 ∧ 2*5=10 ∧ 10+1=11 := by decide
#print axioms shell_tail

theorem harmonic_fraction (l:Nat) : l+1 ≤ 4*(l/4+1) := by omega
#print axioms harmonic_fraction

theorem quotient_count (w h a:Nat) (hw:3≤w) (hh:3≤h) (ha:1≤a) :
    2*a*(2*w*h + 1) + (a-1) + a*(2*w*h-1) =
    3*(2*w*h*a) + 2*a - 1 := by
  have h0 : 1 ≤ 2*w*h := Nat.le_trans (by decide : (1:Nat) ≤ 2*3*3)
    (Nat.mul_le_mul (Nat.mul_le_mul_left 2 hw) hh)
  generalize 2*w*h = p at *
  have hap : a ≤ a*p := by simpa using Nat.mul_le_mul_left a h0
  rw [Nat.mul_sub, Nat.mul_one, Nat.mul_add, Nat.mul_one, Nat.mul_comm p a,
      Nat.mul_assoc 2 a p]
  omega
#print axioms quotient_count

end R2456
