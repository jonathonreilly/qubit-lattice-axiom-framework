namespace R2456.RadialCost

theorem diagonal (z x y : Int) :
    (2*z - x - y)^2 + (2*x - z - y)^2 + (2*y - x - z)^2 =
         3*((z-x)^2+(z-y)^2+(x-y)^2) ∧
    3*z - (x+y+z) = 2*z-x-y := by grind
#print axioms diagonal

theorem normalizations :
    (3:Nat)^2=9 ∧ 2^2+1^2+1^2=2*3 ∧
    6+2=8 ∧ 8-6=2 ∧ 2*2=4 := by decide
#print axioms normalizations

theorem formIdentity (a b s : Int) :
    (a-b)^2 * s = a^2*s+b^2*s-2*a*b*s := by grind
#print axioms formIdentity

theorem twoEnds (x y : Int) :
   x^2-y^2 = (x-y)*(x+y) ∧ 2*x*2*y = 4*x*y := by grind
#print axioms twoEnds

end R2456.RadialCost
