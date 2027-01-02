namespace R2456

theorem pairClearances :
    2 * 1 * 8 = 16 ∧ 2 < 8 ∧
    2 * 3 = 6 ∧ 5 * 3 = 15 ∧
    3 * 2 > 4 ∧ 5 * 2 > 4 ∧
    Nat.gcd 3 5 = 1 ∧ Nat.gcd 3 2 = 1 ∧ Nat.gcd 5 2 = 1 := by decide
#print axioms pairClearances

theorem spherePhaseBounds :
    1 + 1 = 2 ∧ 1 * 2 * 8 = 16 ∧ 2 * 2 = 4 ∧
    (2 : Nat) + 1 = 3 ∧ 3 < 4 ∧
    1 * 3 < 2 * 2 ∧ 2 * 3 < 3 * 3 ∧
    (2 : Nat) * 4 = 8 ∧ 8 < 16 := by decide
#print axioms spherePhaseBounds

theorem oddHeightOffset (k b : Nat) :
    (2*k+1)+b+k = k+b+(2*k+1) :=
  Eq.trans (Nat.add_comm ((2*k+1)+b) k)
    (Eq.trans (congrArg (Nat.add k) (Nat.add_comm (2*k+1) b))
              (Nat.add_assoc k b (2*k+1)).symm)
#print axioms oddHeightOffset

theorem twoNumerators (q r c : Nat) :
    q * c + 2 * (r * (c + (q + 2*r))) = (q + 2*r) * (c + 2*r) :=
  calc
    q*c + 2 * (r * (c + (q + 2*r)))
         = q*c + (2*r) * (c + (q + 2*r)) :=
           congrArg (Nat.add (q*c)) (Nat.mul_assoc 2 r (c+(q+2*r))).symm
    _ = q*c + ((2*r)*c + (2*r)*(q+2*r)) :=
           congrArg (Nat.add (q*c)) (Nat.mul_add (2*r) c (q+2*r))
    _ = q*c + (2*r)*c + (2*r)*(q+2*r) :=
           (Nat.add_assoc (q*c) ((2*r)*c) ((2*r)*(q+2*r))).symm
    _ = (q+2*r)*c + (2*r)*(q+2*r) :=
           congrArg (fun x => x + (2*r)*(q+2*r)) (Nat.add_mul q (2*r) c).symm
    _ = (q+2*r)*c + (q+2*r)*(2*r) :=
           congrArg (Nat.add ((q+2*r)*c)) (Nat.mul_comm (2*r) (q+2*r))
    _ = (q+2*r)*(c+2*r) := (Nat.mul_add (q+2*r) c (2*r)).symm
#print axioms twoNumerators

end R2456
