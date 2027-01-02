namespace R2456

theorem magneticCopies (d b m : Int) (hd : d < 4*b*m) (hb : 0 ≤ b) :
     d*b ≤ 4*b^2*m := by
  have h := Int.mul_le_mul_of_nonneg_right (Int.le_of_lt hd) hb
  grind
#print axioms magneticCopies

theorem cylinderAngles (t b : Int) :
     (t+2*b)*(t-b)+(t-2*b)*(t+b) = 2*((t+b)*(t-b)-b^2) ∧
     (2*t+4*b)*2 = 4*t+8*b ∧
     (t+2*b)*t = t^2+2*b*t := by
  grind
#print axioms cylinderAngles

theorem meshMargins :
     1 * 16 < 4 * 8 ∧ 2 * 8 = 16 ∧ 4 * 4 = 16 ∧
     4 * 2 * 16 = 128 ∧ 4 * 8 + 8 = 5 * 8 ∧
     4 < 5 ∧ 5 < 6 ∧ 4 * 8 = 32 ∧ 8 < 32 ∧
     32 / 4 = 8 ∧ 2 * 2^3 = 16 := by decide
#print axioms meshMargins

theorem squaredSlitIdentity (t b : Int) :
    (t+b)*(t-b)-b^2 = t^2 - 2*b^2 := by
  grind
#print axioms squaredSlitIdentity

end R2456
