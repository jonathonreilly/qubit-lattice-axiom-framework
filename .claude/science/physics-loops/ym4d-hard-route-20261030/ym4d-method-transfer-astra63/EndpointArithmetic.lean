namespace R2456

-- Compare exponents after clearing the indicated denominators.
theorem detectorDegrees (j : Nat) :
    2 + 2*j = 2*(j+1) ∧ 2 + 2*j + 1 = 3 + 2*j := by omega
#print axioms detectorDegrees
theorem capPower (n : Nat) :
    2*(2*n + 1) + 1 = 4*n + 3 ∧ 2*2+1=5 := by omega
#print axioms capPower
theorem nearPower (a d e : Int) :
    ((-1 + d + 4*a) + 2*e) + 4*a = -1 + d + 8*a + 2*e := by omega
#print axioms nearPower
theorem farPower (a : Int) : 2*a+(2-8)*a = -4*a := by omega
#print axioms farPower
theorem realVolume : (2:Int)-8+2 = -4 ∧ (2:Int)*(-2)+1 = -3 ∧
    (2:Int)*2-1=3 ∧ (1:Int)+1-8+2 = -4 := by decide
#print axioms realVolume
theorem boostedLeading (z d : Int) :
    -4*z + 4*(z+d) = 4*d ∧ (z+d)-(d-z) = 2*z ∧
    (z+d)+(d-z)=2*d := by omega
#print axioms boostedLeading
theorem movingVolume (s h z : Int) :
    2*s-s + (2*h-2*z) - 8*(h-z) + 2*(h-z) + (h-s-z)
    = 4*z - 3*h - z := by omega
#print axioms movingVolume
theorem slotVolume (nZ Z u v : Int) :
    -2*nZ-2*Z+2*u+2*v+3*(Z-u)+3*(Z-v) =
    4*Z-2*nZ-u-v := by omega
#print axioms slotVolume
theorem inverseMargins (k a b : Nat) (hk : 1<k) (ha : 2*b+4<a) :
    0<k-1 ∧ 4+2*b<a := by omega
#print axioms inverseMargins
end R2456
